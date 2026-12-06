#!/usr/bin/env python3
"""Build a full YouTube video (+ thumbnail, subtitles, metadata, Shorts) from a script.

Usage:
    python engine/build.py videos/001-procrastination            # everything
    python engine/build.py videos/001-procrastination --preview  # only contact sheet of images
    python engine/build.py videos/001-procrastination --only shorts
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import soundfile as sf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import draw  # noqa: E402
from music import make_bed  # noqa: E402

FPS = 30
SR = 24000
MODEL_DIR = os.path.expanduser("~/.cache/mind-doodles")
MODEL_URLS = {
    "kokoro-v1.0.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx",
    "voices-v1.0.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin",
}


# =====================================================================
#  Script model
# =====================================================================
class Video:
    def __init__(self, title, voice="af_heart", speed=1.0, music_seed=0, bg="paper"):
        self.title = title
        self.voice = voice
        self.speed = speed
        self.music_seed = music_seed
        self.bg = bg
        self.scenes = []
        self.chapters = []
        self.marks = {}
        self.shorts = []
        self.meta = {}
        self.thumbnail = None

    def chapter(self, name):
        self.chapters.append((len(self.scenes), name))

    def mark(self, name):
        self.marks[name] = len(self.scenes)

    def s(self, text, draw_fn=None, speak=None, bg=None, motion=None, pause=0.28):
        """One scene = one image + its narration."""
        self.scenes.append(dict(text=text.strip(), speak=(speak or text).strip(), draw=draw_fn,
                                bg=bg or self.bg, motion=motion, pause=pause))

    def short(self, title, start, end, hook_text=None):
        self.shorts.append(dict(title=title, start=start, end=end, hook=hook_text or title))


# =====================================================================
#  TTS
# =====================================================================
_kokoro = None


def tts_engine():
    global _kokoro
    if _kokoro is None:
        os.makedirs(MODEL_DIR, exist_ok=True)
        for fn, url in MODEL_URLS.items():
            p = os.path.join(MODEL_DIR, fn)
            if not os.path.exists(p):
                print("downloading", fn)
                urllib.request.urlretrieve(url, p)
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(os.path.join(MODEL_DIR, "kokoro-v1.0.onnx"), os.path.join(MODEL_DIR, "voices-v1.0.bin"))
    return _kokoro


def trim_silence(a, thr=0.012, keep=0.04):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    k = int(keep * SR)
    return a[max(0, idx[0] - k): min(len(a), idx[-1] + k)]


def voice_style(spec):
    """'am_michael' or a blend like 'am_michael:0.55+am_fenrir:0.45'."""
    if "+" not in spec and ":" not in spec:
        return spec
    k = tts_engine()
    total = None
    for part in spec.split("+"):
        name, w = (part.split(":") + ["1"])[:2]
        v = k.get_voice_style(name) * float(w)
        total = v if total is None else total + v
    return total


def synth(text, voice, speed, path):
    if os.path.exists(path):
        a, _ = sf.read(path, dtype="float32")
        return a
    k = tts_engine()
    a, sr = k.create(text, voice=voice_style(voice), speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    assert sr == SR
    a = trim_silence(np.asarray(a, dtype=np.float32))
    sf.write(path, a, SR)
    return a


# =====================================================================
#  Rendering helpers
# =====================================================================
def render_image(scene, path_full, path_small=None):
    cv = draw.Canvas(bg=scene["bg"])
    if scene["draw"]:
        scene["draw"](cv)
    img = autoframe(cv.img, draw.col(scene["bg"])) if scene.get("autoframe", True) else cv.img
    cv.img = img
    img.save(path_full, compress_level=1)          # 3840x2160 for smooth zooms
    if path_small:
        cv.final().save(path_small)


def autoframe(img, bg, fill=0.86, max_zoom=1.55):
    """Virtual camera: crop around the drawn content so it fills the frame (16:9)."""
    from PIL import ImageChops
    w, h = img.size
    small = img.resize((w // 8, h // 8))
    diff = ImageChops.difference(small, Image.new("RGB", small.size, bg)).convert("L").point(lambda v: 255 if v > 24 else 0)
    bb = diff.getbbox()
    if not bb:
        return img
    x0, y0, x1, y1 = [v * 8 for v in bb]
    cw, ch = (x1 - x0) / fill, (y1 - y0) / fill
    cw = max(cw, ch * 16 / 9, w / max_zoom)
    ch = cw * 9 / 16
    if cw >= w * 0.97:
        return img
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    left = min(max(cx - cw / 2, 0), w - cw)
    top = min(max(cy - ch / 2, 0), h - ch)
    return img.crop((int(left), int(top), int(left + cw), int(top + ch))).resize((w, h), Image.LANCZOS)


MOTIONS = ["in", "right", "in", "out", "left", "in"]


POP = 9          # frames of the "pop-in" at each new image
DRIFT = 0.075    # zoom gained over a shot (noticeable, not sleepy)
CUT_AFTER = 5.2  # seconds: longer scenes get a mid-scene punch-in cut


def zoom_expr(kind, n, cut=None, seed=0):
    """Dynamic camera: quick ease-out pop at the start, steady drift, optional punch-in cut."""
    pop = f"0.11*pow(1-min(on/{POP},1),3)"
    if kind == "static":
        return "1", "0", "0"
    A = cut or n
    if kind == "out":
        zA = f"1.0+{DRIFT}*(1-on/{A})+{pop}"
    elif kind == "punch":
        zA = f"1.0+0.14*on/{A}+{pop}"
    else:
        zA = f"1.0+{DRIFT}*on/{A}+{pop}"
    fxA = {"left": f"0.5+0.06*(1-on/{A})-0.03", "right": f"0.5-0.03+0.06*on/{A}"}.get(kind, "0.5")
    if cut:
        fx = (0.44, 0.56, 0.5)[seed % 3]
        zB = f"1.17+0.05*(on-{cut})/{n - cut}"
        z = f"if(lt(on,{cut}),{zA},{zB})"
        fxe = f"if(lt(on,{cut}),{fxA},{fx})"
        fye = f"if(lt(on,{cut}),0.5,0.54)"
    else:
        z, fxe, fye = zA, fxA, "0.5"
    zz = f"({z})"  # use the same expression (zoompan's 'zoom' lags one frame on frame 0)
    x = f"max(0,min(iw-iw/{zz},({fxe})*iw-iw/{zz}/2))"
    y = f"max(0,min(ih-ih/{zz},({fye})*ih-ih/{zz}/2))"
    return z, x, y


def whoosh(dur=0.28):
    """Soft transition swoosh made from filtered noise (original, no licensing)."""
    rng = np.random.default_rng(7)
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    # sweep a simple resonant low-pass upward
    out = np.zeros(n)
    y1 = 0.0
    for i in range(n):
        a = 0.02 + 0.25 * t[i]
        y1 += a * (noise[i] - y1)
        out[i] = y1
    env = np.sin(np.pi * t) ** 2
    out = out * env
    return (out / (np.max(np.abs(out)) + 1e-9)).astype(np.float32)


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        print(" ".join(cmd))
        print(r.stderr[-3000:])
        raise SystemExit("ffmpeg failed")


def make_clip(img, n, motion, out, cut=None, seed=0):
    z, x, y = zoom_expr(motion, n, cut, seed)
    # zoompan ignores x/y on its very first output frame -> render one extra frame and drop it
    z, x, y = (e.replace("on", "(on-1)") for e in (z, x, y))
    vf = (f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s=1920x1080:fps={FPS},"
          f"trim=start_frame=1,setpts=PTS-STARTPTS,format=yuv420p")
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS), "-i", img, "-vf", vf,
         "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-tune", "animation",
         "-g", "60", "-r", str(FPS), out])


def chunk_caption(text, max_words=9, max_chars=52):
    sents = re.split(r"(?<=[.!?])\s+", text.strip())
    chunks = []
    for s in sents:
        words, cur = s.split(), []
        for w in words:
            if cur and (len(cur) >= max_words or len(" ".join(cur + [w])) > max_chars):
                chunks.append(" ".join(cur))
                cur = []
            cur.append(w)
        if cur:
            chunks.append(" ".join(cur))
    return [c for c in chunks if c]


def ts(t, sep=","):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int((s % 1) * 1000):03d}"


def yt_ts(t):
    m, s = divmod(int(t), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


# =====================================================================
#  Main build
# =====================================================================
def load_script(folder):
    spec = importlib.util.spec_from_file_location("script", os.path.join(folder, "script.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.V


def build(folder, preview=False, only=None, jobs=4, limit=None):
    V = load_script(folder)
    slug = os.path.basename(os.path.normpath(folder))
    if limit:  # quick sample of the first N scenes
        V.scenes = V.scenes[:limit]
        V.chapters = [c for c in V.chapters if c[0] < limit]
        V.shorts = []
        slug += "-sample"
    bd = os.path.join(folder, "build")
    out = os.path.join(folder, "output")
    for d in ("audio", "img", "small", "clips"):
        os.makedirs(os.path.join(bd, d), exist_ok=True)
    os.makedirs(out, exist_ok=True)
    N = len(V.scenes)
    print(f"{N} scenes, {sum(len(s['speak'].split()) for s in V.scenes)} words")

    # ---------- images --------------------------------------------------
    def img_job(i):
        sc = V.scenes[i]
        render_image(sc, os.path.join(bd, "img", f"{i:03d}.png"), os.path.join(bd, "small", f"{i:03d}.png"))
    with ThreadPoolExecutor(jobs) as ex:
        list(ex.map(img_job, range(N)))
    print("images done")
    contact_sheet(bd, N, os.path.join(out, "contact_sheet.jpg"))
    if V.thumbnail:
        cv = draw.Canvas(bg="paper")
        V.thumbnail(cv)
        cv.final().resize((1280, 720), Image.LANCZOS).save(os.path.join(out, "thumbnail.png"))
    if preview:
        return

    # ---------- audio ---------------------------------------------------
    clips_audio = []
    for i, sc in enumerate(V.scenes):
        h = hashlib.sha1(f"{V.voice}|{V.speed}|{sc['speak']}".encode()).hexdigest()[:12]
        a = synth(sc["speak"], V.voice, V.speed, os.path.join(bd, "audio", f"{h}.wav"))
        clips_audio.append(a)
        if i % 20 == 0:
            print(f"tts {i}/{N}")
    # frame-exact durations
    lead = 0.35
    timeline, voice = [], []
    t = 0.0
    for i, (sc, a) in enumerate(zip(V.scenes, clips_audio)):
        pre = lead if i == 0 else 0.0
        dur = pre + len(a) / SR + sc["pause"]
        n = max(int(round(dur * FPS)), 12)
        dur = n / FPS
        seg = np.zeros(int(round(dur * SR)), dtype=np.float32)
        st = int(pre * SR)
        seg[st:st + len(a)] = a[: len(seg) - st]
        voice.append(seg)
        timeline.append(dict(start=t, dur=dur, n=n, speech_start=t + pre, speech_dur=len(a) / SR))
        t += dur
    total = t
    voice = np.concatenate(voice)
    print(f"duration {total/60:.1f} min")
    sf.write(os.path.join(bd, "voice.wav"), voice, SR)

    # music bed, mixed low under the voice
    bed = make_bed(total, seed=V.music_seed)
    bed = np.pad(bed, (0, max(0, len(voice) - len(bed))))[: len(voice)]
    sfx = np.zeros_like(voice)
    wh = whoosh()
    for tl in timeline[1:]:
        st = int(tl["start"] * SR) - len(wh) // 2
        if st > 0:
            sfx[st:st + len(wh)] += wh[: len(sfx) - st]
    mix = voice / (np.max(np.abs(voice)) + 1e-9) * 0.9 + bed * 0.075 + sfx * 0.05
    sf.write(os.path.join(bd, "mix.wav"), mix.astype(np.float32), SR)

    # ---------- subtitles + chapters -----------------------------------
    write_srt(V, timeline, os.path.join(out, f"{slug}.en.srt"))
    chapters = [(timeline[i]["start"] if i < N else total, name) for i, name in V.chapters]
    if chapters and chapters[0][0] > 0:
        chapters[0] = (0.0, chapters[0][1])
    write_metadata(V, chapters, total, os.path.join(out, "upload.md"))
    json.dump(dict(timeline=timeline, chapters=chapters), open(os.path.join(bd, "timeline.json"), "w"), indent=1)

    if only != "shorts":
        # ---------- video clips ------------------------------------------
        chapter_idx = {i for i, _ in V.chapters}

        def clip_job(i):
            sc = V.scenes[i]
            motion = sc["motion"] or MOTIONS[i % len(MOTIONS)]
            p = os.path.join(bd, "clips", f"{i:03d}.mp4")
            n = timeline[i]["n"]
            cut = int(n * 0.52) if (n / FPS > CUT_AFTER and motion not in ("punch", "static")) else None
            make_clip(os.path.join(bd, "img", f"{i:03d}.png"), n, motion, p, cut, i)
        with ThreadPoolExecutor(jobs) as ex:
            for k, _ in enumerate(ex.map(clip_job, range(N))):
                if k % 20 == 0:
                    print(f"clip {k}/{N}")
        with open(os.path.join(bd, "concat.txt"), "w") as f:
            for i in range(N):
                f.write(f"file 'clips/{i:03d}.mp4'\n")
        final = os.path.join(out, f"{slug}.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(bd, "concat.txt"),
             "-i", os.path.join(bd, "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", "-shortest", final])
        print("final:", final)

    # ---------- shorts ------------------------------------------------
    for k, sh in enumerate(V.shorts):
        build_short(V, sh, k, timeline, clips_audio, bd, out, slug)


def contact_sheet(bd, N, path, cols=8):
    th = (320, 180)
    rows = (N + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (th[0] + 8) + 8, rows * (th[1] + 8) + 8), (60, 60, 60))
    for i in range(N):
        im = Image.open(os.path.join(bd, "small", f"{i:03d}.png")).resize(th, Image.LANCZOS)
        sheet.paste(im, (8 + (i % cols) * (th[0] + 8), 8 + (i // cols) * (th[1] + 8)))
    sheet.save(path, quality=85)


def write_srt(V, timeline, path):
    lines, k = [], 1
    for sc, tl in zip(V.scenes, timeline):
        chunks = chunk_caption(sc["text"])
        total_c = sum(len(c) for c in chunks) or 1
        t = tl["speech_start"]
        for c in chunks:
            d = tl["speech_dur"] * len(c) / total_c
            lines.append(f"{k}\n{ts(t)} --> {ts(t + d)}\n{c}\n")
            k += 1
            t += d
    open(path, "w").write("\n".join(lines))


def write_metadata(V, chapters, total, path):
    m = V.meta
    desc = [m.get("description", "").strip(), ""]
    if chapters:
        desc.append("⏱️ Chapters")
        for t, name in chapters:
            desc.append(f"{yt_ts(t)} {name}")
        desc.append("")
    if m.get("sources"):
        desc.append("📚 Sources & further reading")
        desc += [f"• {s}" for s in m["sources"]]
        desc.append("")
    desc.append(m.get("footer", "").strip())
    if m.get("hashtags"):
        desc.append("")
        desc.append(" ".join(m["hashtags"]))
    body = "\n".join(desc).strip()
    md = [f"# Upload kit — {V.title}", "", f"Duration: {yt_ts(total)}", "",
          "## Title (use #1, A/B test the others with YouTube 'Test & Compare')"]
    md += [f"{i+1}. {t}" for i, t in enumerate(m.get("titles", [V.title]))]
    md += ["", "## Description (copy/paste)", "", "```", body, "```", "",
           "## Tags", "", "```", ", ".join(m.get("tags", [])), "```", "",
           "## Settings", ""]
    md += [f"- {x}" for x in m.get("settings", [])]
    md += ["", "## Pinned comment", "", "```", m.get("pinned_comment", ""), "```", ""]
    open(path, "w").write("\n".join(md))


# =====================================================================
#  Shorts (vertical 1080x1920, burned-in captions)
# =====================================================================
def build_short(V, sh, k, timeline, clips_audio, bd, out, slug):
    i0, i1 = V.marks[sh["start"]], V.marks[sh["end"]]
    sdir = os.path.join(bd, f"short{k}")
    os.makedirs(sdir, exist_ok=True)
    frames, auds = [], []
    outro = "Watch the full video on the channel."
    oa = synth(outro, V.voice, V.speed, os.path.join(bd, "audio", "outro_" + hashlib.sha1((V.voice + outro).encode()).hexdigest()[:8] + ".wav"))
    items = [(i, V.scenes[i]["text"], clips_audio[i]) for i in range(i0, i1)] + [(None, outro, oa)]
    fi = 0
    for i, text, a in items:
        chunks = chunk_caption(text, max_words=4, max_chars=24)
        tot = sum(len(c) for c in chunks) or 1
        seg_len = len(a) / SR + 0.12
        scene_img = Image.open(os.path.join(bd, "small", f"{i:03d}.png")) if i is not None else None
        for c in chunks:
            d = seg_len * len(c) / tot
            cv = draw.Canvas(bg="paper", w=1080, h=1920)
            cv.rect((0, 0, 1080, 1920), fill="yellow" if k % 2 == 0 else "sky", outline=None)
            cv.text((540, 250), sh["hook"], 84, "bold", maxw=960)
            if scene_img is not None:
                im = scene_img.resize((1040, 585), Image.LANCZOS)
                cv.rect((14, 520, 1066, 1117), fill="white", outline=draw.INK, w=6, r=24)
                cv.img.paste(im.resize((1040 * draw.SS, 585 * draw.SS), Image.LANCZOS), (20 * draw.SS, 526 * draw.SS))
            else:
                draw.figure(cv, 540, 1080, s=1.6, pose="point_up", face="excited")
                cv.text((540, 640), "FULL VIDEO ON THE CHANNEL", 80, "bold", maxw=900, c="red")
            cv.text((540, 1400), c, 96, "bold", c="white", stroke=9, stroke_c=draw.INK, maxw=980)
            cv.text((540, 1800), "@MindDoodles", 44, "hand", c=draw.INK)
            p = os.path.join(sdir, f"{fi:04d}.png")
            cv.final().save(p)
            frames.append((p, d))
            fi += 1
        auds.append(np.concatenate([a, np.zeros(int(0.12 * SR), dtype=np.float32)]))
    audio = np.concatenate(auds)
    sf.write(os.path.join(sdir, "a.wav"), audio / (np.max(np.abs(audio)) + 1e-9) * 0.9, SR)
    with open(os.path.join(sdir, "list.txt"), "w") as f:
        for p, d in frames:
            f.write(f"file '{os.path.basename(p)}'\nduration {d:.3f}\n")
        f.write(f"file '{os.path.basename(frames[-1][0])}'\n")
    dst = os.path.join(out, f"short{k+1}-{re.sub('[^a-z0-9]+', '-', sh['title'].lower()).strip('-')}.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(sdir, "list.txt"),
         "-i", os.path.join(sdir, "a.wav"), "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "20", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:a", "aac", "-b:a", "160k",
         "-shortest", "-movflags", "+faststart", dst])
    print(f"short: {dst} ({len(audio)/SR:.1f}s)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--only", choices=["shorts"])
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--limit", type=int, help="only render the first N scenes (quick sample)")
    a = ap.parse_args()
    build(a.folder, a.preview, a.only, a.jobs, a.limit)
