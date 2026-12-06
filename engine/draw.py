"""Stick-figure doodle drawing engine.

Everything is drawn procedurally with Pillow at 2x resolution (supersampling)
then downscaled, which gives clean anti-aliased "marker" lines.
Coordinates are always expressed in 1920x1080 space.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "..", "assets", "fonts")
SS = 2
W, H = 1920, 1080
INK = (34, 34, 42)
PAPER = (252, 249, 242)
GROUND = 880

PALETTE = {
    "red": (235, 87, 87), "orange": (242, 153, 74), "yellow": (247, 201, 72),
    "green": (102, 187, 106), "teal": (64, 180, 170), "blue": (80, 140, 228),
    "purple": (150, 105, 215), "pink": (240, 128, 170), "gray": (168, 168, 176),
    "lightgray": (225, 223, 218), "brown": (156, 106, 72), "white": (255, 255, 255),
    "ink": INK, "paper": PAPER, "cream": (255, 244, 214), "sky": (214, 234, 250),
    "mint": (214, 242, 226), "rose": (252, 222, 226), "lilac": (234, 224, 250),
    "peach": (255, 228, 204), "darkblue": (40, 60, 110), "skin": (255, 255, 255),
}


def col(c):
    if c is None:
        return None
    if isinstance(c, tuple):
        return c
    if c.startswith("#"):
        return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    return PALETTE[c]


_fonts = {}
FONT_FILES = {"hand": "PatrickHand.woff", "bold": "LuckiestGuy.woff2"}


def font(name, size):
    key = (name, int(size))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(os.path.join(FONT_DIR, FONT_FILES[name]), int(size * SS))
    return _fonts[key]


def _v(a, l):
    r = math.radians(a)
    return (math.sin(r) * l, math.cos(r) * l)


def _add(p, q, k=1.0):
    return (p[0] + q[0] * k, p[1] + q[1] * k)


class Canvas:
    def __init__(self, bg="paper", w=W, h=H):
        self.w, self.h = w, h
        self.img = Image.new("RGB", (w * SS, h * SS), col(bg))
        self.d = ImageDraw.Draw(self.img)

    # ---- primitives -------------------------------------------------
    def S(self, p):
        return (p[0] * SS, p[1] * SS)

    def stroke(self, pts, w=6, c=INK, caps=True):
        c = col(c)
        sp = [self.S(p) for p in pts]
        if len(sp) >= 2:
            self.d.line(sp, fill=c, width=max(1, int(w * SS)), joint="curve")
        if caps:
            r = w * SS / 2
            for p in (sp[0], sp[-1]):
                self.d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=c)

    def circle(self, c, r, fill=None, outline=INK, w=5):
        x, y = c
        self.ellipse((x - r, y - r, x + r, y + r), fill, outline, w)

    def ellipse(self, box, fill=None, outline=INK, w=5):
        b = [v * SS for v in box]
        self.d.ellipse(b, fill=col(fill), outline=col(outline) if outline else None,
                       width=int(w * SS) if outline else 0)

    def rect(self, box, fill=None, outline=INK, w=5, r=0):
        b = [v * SS for v in box]
        self.d.rounded_rectangle(b, radius=r * SS, fill=col(fill),
                                 outline=col(outline) if outline else None,
                                 width=int(w * SS) if outline else 0)

    def poly(self, pts, fill=None, outline=INK, w=5):
        sp = [self.S(p) for p in pts]
        if fill:
            self.d.polygon(sp, fill=col(fill))
        if outline:
            self.stroke(list(pts) + [pts[0], pts[1]], w, outline, caps=False)

    def arc(self, box, start, end, w=5, c=INK):
        b = [v * SS for v in box]
        self.d.arc(b, start, end, fill=col(c), width=int(w * SS))

    def chord(self, box, start, end, fill=INK):
        b = [v * SS for v in box]
        self.d.chord(b, start, end, fill=col(fill))

    def bezier(self, p0, p1, p2, w=5, c=INK, n=30):
        pts = []
        for i in range(n + 1):
            t = i / n
            pts.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                        (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
        self.stroke(pts, w, c)
        return pts

    def wrap(self, s, size, fnt, maxw):
        f = font(fnt, size)
        out = []
        for para in str(s).split("\n"):
            words, line = para.split(" "), ""
            for wd in words:
                t = (line + " " + wd).strip()
                if maxw and f.getlength(t) / SS > maxw and line:
                    out.append(line)
                    line = wd
                else:
                    line = t
            out.append(line)
        return out

    def text(self, xy, s, size=48, fnt="hand", c=INK, maxw=None, align="center",
             stroke=0, stroke_c="white", spacing=1.08, valign="middle"):
        f = font(fnt, size)
        lines = self.wrap(s, size, fnt, maxw)
        lh = size * spacing
        total = lh * len(lines)
        x, y = xy
        y0 = y - total / 2 if valign == "middle" else (y if valign == "top" else y - total)
        anchor = {"center": "mm", "left": "lm", "right": "rm"}[align]
        for i, ln in enumerate(lines):
            yy = y0 + lh * (i + 0.5)
            self.d.text(self.S((x, yy)), ln, font=f, fill=col(c), anchor=anchor,
                        stroke_width=int(stroke * SS), stroke_fill=col(stroke_c))
        return total

    def text_width(self, s, size, fnt="hand"):
        return font(fnt, size).getlength(s) / SS

    def paste(self, other, xy):
        self.img.paste(other.img, (int(xy[0] * SS), int(xy[1] * SS)))

    def final(self):
        return self.img.resize((self.w, self.h), Image.LANCZOS)


# =====================================================================
#  CHARACTER
# =====================================================================
SEG = dict(head=36, neck=9, torso=92, ua=46, fa=44, th=54, sh=52)

# angles in degrees, measured from "straight down", positive = toward screen-right.
# poses are authored for a figure FACING RIGHT. "f" = front arm/leg (screen right),
# "b" = back arm/leg. Each limb = (upper angle, lower angle).
POSES = {
    "stand":     dict(b=(-14, -8), f=(14, 8), bl=(-11, -11), fl=(11, 11)),
    "relaxed":   dict(b=(-8, -2), f=(8, 2), bl=(-9, -9), fl=(9, 9)),
    "wave":      dict(b=(-14, -8), f=(115, 160), bl=(-11, -11), fl=(11, 11)),
    "point":     dict(b=(-14, -6), f=(92, 92), bl=(-11, -11), fl=(11, 11)),
    "point_up":  dict(b=(-14, -6), f=(150, 178), bl=(-11, -11), fl=(11, 11)),
    "present":   dict(b=(-14, -6), f=(55, 105), bl=(-11, -11), fl=(11, 11)),
    "think":     dict(b=(-30, 75), f=(70, 190), bl=(-10, -10), fl=(10, 10), tilt=8),
    "shrug":     dict(b=(-55, -150), f=(55, 150), bl=(-11, -11), fl=(11, 11)),
    "cheer":     dict(b=(-128, -150), f=(128, 150), bl=(-14, -14), fl=(14, 14)),
    "fist":      dict(b=(-14, -6), f=(140, 172), bl=(-12, -12), fl=(12, 12)),
    "sad":       dict(b=(-4, -1), f=(4, 1), bl=(-7, -7), fl=(7, 7), lean=6, tilt=22),
    "facepalm":  dict(b=(-14, -6), f=(120, 221), bl=(-11, -11), fl=(11, 11), tilt=12),
    "hips":      dict(b=(-48, 40), f=(48, -40), bl=(-14, -14), fl=(14, 14)),
    "walk":      dict(b=(28, 55), f=(-28, -12), bl=(-26, -8), fl=(26, 30), lean=4),
    "run":       dict(b=(-55, 25), f=(70, 150), bl=(-50, -5), fl=(60, -15), lean=16),
    "phone":     dict(b=(-12, -6), f=(25, 150), bl=(-10, -10), fl=(10, 10), tilt=22),
    "hold":      dict(b=(-14, -6), f=(40, 120), bl=(-11, -11), fl=(11, 11)),
    "holdup":    dict(b=(-14, -6), f=(160, 178), bl=(-11, -11), fl=(11, 11)),
    "scared":    dict(b=(-60, -175), f=(60, 175), bl=(-16, -2), fl=(16, 2), lean=-6),
    "jump":      dict(b=(-128, -150), f=(128, 150), bl=(-40, 10), fl=(40, -10)),
    "tired":     dict(b=(10, 15), f=(18, 22), bl=(-8, -8), fl=(8, 8), lean=20, tilt=25),
    "arms_out":  dict(b=(-85, -95), f=(85, 95), bl=(-12, -12), fl=(12, 12)),
    "stop":      dict(b=(-14, -6), f=(85, 170), bl=(-12, -12), fl=(12, 12)),
    "sit":       dict(b=(-10, 20), f=(15, 40), bl=(86, 2), fl=(92, 6), seat=True),
    "sit_type":  dict(b=(25, 95), f=(35, 100), bl=(86, 2), fl=(92, 6), seat=True, lean=6),
    "sit_phone": dict(b=(-5, 30), f=(25, 150), bl=(86, 2), fl=(92, 6), seat=True, tilt=22),
    "sit_slump": dict(b=(30, 60), f=(40, 70), bl=(84, 10), fl=(90, 14), seat=True, lean=-18, tilt=-10),
    "sit_think": dict(b=(15, 70), f=(70, 190), bl=(86, 2), fl=(92, 6), seat=True, tilt=8),
    "sit_head":  dict(b=(60, 170), f=(70, 175), bl=(86, 2), fl=(92, 6), seat=True, lean=22, tilt=30),
    "lie":       dict(b=(-10, -5), f=(10, 5), bl=(-4, -4), fl=(4, 4)),
    "kneel":     dict(b=(-10, -5), f=(10, 5), bl=(85, 0), fl=(-30, 90), lean=0),
    "lift":      dict(b=(-165, -175), f=(165, 175), bl=(-22, -8), fl=(22, 8)),
    "push":      dict(b=(80, 95), f=(88, 100), bl=(-40, -40), fl=(25, 5), lean=28),
    "climb":     dict(b=(-160, -175), f=(120, 160), bl=(-20, 40), fl=(60, 10)),
    "meditate":  dict(b=(-40, 40), f=(40, -40), bl=(80, -80), fl=(-80, 80), seat=True),
}


def figure(cv, x, y=GROUND, s=1.35, pose="stand", face="happy", facing=1, look=None,
           acc=None, item=None, item_text="", ink=INK, shadow=True, rot=0,
           anchor="feet", headfill="white", shirt=None):
    """Draw the stick figure. Returns dict of key points (head, hands...)."""
    p = POSES[pose]
    ink = col(ink)
    b, f, bl, fl = p["b"], p["f"], p["bl"], p["fl"]
    lean, tilt = p.get("lean", 0), p.get("tilt", 0)

    hip = (0.0, 0.0)
    up = (math.sin(math.radians(lean)), -math.cos(math.radians(lean)))
    neck = _add(hip, up, SEG["torso"])
    shoulder = _add(hip, up, SEG["torso"] * 0.86)
    hdir = (math.sin(math.radians(lean + tilt)), -math.cos(math.radians(lean + tilt)))
    head = _add(neck, hdir, SEG["neck"] + SEG["head"])

    def limb(start, ang, l1, l2):
        j = _add(start, _v(ang[0], l1))
        e = _add(j, _v(ang[1], l2))
        return start, j, e

    arm_b = limb(shoulder, b, SEG["ua"], SEG["fa"])
    arm_f = limb(shoulder, f, SEG["ua"], SEG["fa"])
    leg_b = limb(hip, bl, SEG["th"], SEG["sh"])
    leg_f = limb(hip, fl, SEG["th"], SEG["sh"])

    pts = dict(hip=hip, neck=neck, head=head, shoulder=shoulder,
               arm_b=arm_b, arm_f=arm_f, leg_b=leg_b, leg_f=leg_f)

    # transform: mirror, rotate, scale, translate
    def T(q):
        qx, qy = q
        qx *= facing
        if rot:
            r = math.radians(rot)
            qx, qy = qx * math.cos(r) - qy * math.sin(r), qx * math.sin(r) + qy * math.cos(r)
        return (qx * s, qy * s)

    tp = {k: (tuple(T(q) for q in v) if isinstance(v[0], tuple) else T(v)) for k, v in pts.items()}
    if anchor == "feet":
        lowest = max(tp["leg_b"][2][1], tp["leg_f"][2][1], tp["leg_b"][1][1], tp["leg_f"][1][1])
        if p.get("seat"):
            lowest = max(tp["leg_b"][2][1], tp["leg_f"][2][1])
        off = (x, y - lowest - 4 * s)
    else:
        off = (x, y)

    def O(q):
        return (q[0] + off[0], q[1] + off[1])

    tp = {k: (tuple(O(q) for q in v) if isinstance(v[0], tuple) else O(v)) for k, v in tp.items()}
    lw = 7.5 * s / 1.35
    hr = SEG["head"] * s

    if shadow and anchor == "feet" and not rot:
        fx = (tp["leg_b"][2][0] + tp["leg_f"][2][0]) / 2
        cv.ellipse((fx - 62 * s, y - 9 * s, fx + 62 * s, y + 9 * s), fill=(228, 224, 214), outline=None)

    # limbs
    for leg in ("leg_b", "leg_f"):
        cv.stroke(list(tp[leg]), lw, ink)
        # little foot
        ft = tp[leg][2]
        fd = facing if not rot else 0
        if fd:
            cv.stroke([ft, (ft[0] + fd * 13 * s / 1.35, ft[1])], lw, ink)
    cv.stroke([tp["hip"], tp["neck"], tp["head"]], lw, ink)
    if shirt:
        # a colored shirt: thick rounded torso band
        cv.stroke([_lerp(tp["hip"], tp["neck"], 0.05), _lerp(tp["hip"], tp["neck"], 0.85)], lw * 3.2, shirt)
    if acc and "tie" in acc:
        a, bb = _lerp(tp["neck"], tp["hip"], 0.12), _lerp(tp["neck"], tp["hip"], 0.55)
        cv.poly([a, (bb[0] - 9 * s / 1.35, bb[1] - 6), (bb[0], bb[1] + 10), (bb[0] + 9 * s / 1.35, bb[1] - 6)],
                fill=acc.get("tie") if isinstance(acc, dict) else "red", outline=ink, w=3)
    for arm in ("arm_b", "arm_f"):
        cv.stroke(list(tp[arm]), lw, ink)
        cv.circle(tp[arm][2], lw * 0.95, fill=ink, outline=None)

    # head
    acc = acc or {}
    if isinstance(acc, str):
        acc = {acc: True}
    _hair_back(cv, tp["head"], hr, acc, ink)
    cv.circle(tp["head"], hr, fill=headfill, outline=ink, w=lw * 0.9)
    lk = facing if look is None else look
    draw_face(cv, tp["head"], hr, face, lk, ink)
    _accessories(cv, tp["head"], hr, acc, ink, facing, lw)

    hand = tp["arm_f"][2]
    if item:
        draw_item(cv, item, hand, s, facing, item_text)
    tp["hand"] = hand
    tp["hand_b"] = tp["arm_b"][2]
    tp["top"] = (tp["head"][0], tp["head"][1] - hr)
    tp["hr"] = hr
    return tp


def _lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def draw_face(cv, hc, r, expr, look, ink=INK):
    cx, cy = hc
    ex = look * 0.2 * r
    ey = cy - 0.08 * r
    dx = 0.3 * r
    er = 0.105 * r
    lw = max(3, r * 0.1)
    L, R = (cx + ex - dx, ey), (cx + ex + dx, ey)
    mx, my = cx + ex * 0.8, cy + 0.4 * r

    # eyes
    if expr in ("sleep", "content", "laugh"):
        for e in (L, R):
            if expr == "laugh":
                cv.stroke([(e[0] - er * 1.3, e[1] + er * 0.4), (e[0], e[1] - er * 0.8), (e[0] + er * 1.3, e[1] + er * 0.4)], lw, ink)
            else:
                cv.arc((e[0] - er * 1.4, e[1] - er * 1.6, e[0] + er * 1.4, e[1] + er * 0.8), 20, 160, lw, ink)
    elif expr == "dizzy":
        for e in (L, R):
            k = er * 1.2
            cv.stroke([(e[0] - k, e[1] - k), (e[0] + k, e[1] + k)], lw, ink)
            cv.stroke([(e[0] + k, e[1] - k), (e[0] - k, e[1] + k)], lw, ink)
    elif expr == "love":
        for e in (L, R):
            heart(cv, (e[0], e[1] + er * 0.3), er * 2.6, "red", outline=None)
    elif expr in ("surprised", "scared", "shocked"):
        for e in (L, R):
            cv.circle(e, er * 2.0, fill="white", outline=ink, w=lw * 0.7)
            cv.circle((e[0] + look * er * 0.5, e[1]), er * 0.95, fill=ink, outline=None)
    elif expr == "tired" or expr == "bored":
        for e in (L, R):
            cv.circle((e[0], e[1] + er * 0.4), er, fill=ink, outline=None)
            cv.stroke([(e[0] - er * 1.8, e[1] - er * 0.2), (e[0] + er * 1.8, e[1] - er * 0.2)], lw * 0.9, ink)
    elif expr == "thinking":
        for e in (L, R):
            cv.circle((e[0] + look * er * 0.4, e[1] - er * 0.6), er, fill=ink, outline=None)
    else:
        for e in (L, R):
            cv.circle(e, er, fill=ink, outline=None)

    # brows
    by = ey - 0.33 * r
    bw = 0.18 * r
    if expr in ("angry", "determined", "frustrated"):
        cv.stroke([(L[0] - bw, by - 0.08 * r), (L[0] + bw, by + 0.06 * r)], lw, ink)
        cv.stroke([(R[0] + bw, by - 0.08 * r), (R[0] - bw, by + 0.06 * r)], lw, ink)
    elif expr in ("worried", "sad", "scared", "guilty", "stressed", "anxious"):
        cv.stroke([(L[0] - bw, by + 0.05 * r), (L[0] + bw, by - 0.08 * r)], lw, ink)
        cv.stroke([(R[0] + bw, by + 0.05 * r), (R[0] - bw, by - 0.08 * r)], lw, ink)
    elif expr in ("surprised", "shocked"):
        cv.arc((L[0] - bw, by - 0.18 * r, L[0] + bw, by + 0.05 * r), 200, 340, lw, ink)
        cv.arc((R[0] - bw, by - 0.18 * r, R[0] + bw, by + 0.05 * r), 200, 340, lw, ink)
    elif expr in ("thinking", "smug", "skeptical"):
        cv.stroke([(R[0] - bw, by - 0.1 * r), (R[0] + bw, by - 0.14 * r)], lw, ink)

    # mouth
    mw = 0.26 * r
    if expr in ("happy", "content", "love", "proud"):
        cv.arc((mx - mw, my - mw * 0.9, mx + mw, my + mw * 0.7), 15, 165, lw, ink)
    elif expr in ("excited", "laugh", "cheer"):
        cv.chord((mx - mw * 1.15, my - mw * 0.9, mx + mw * 1.15, my + mw * 1.0), 0, 180, ink)
        cv.chord((mx - mw * 0.6, my + mw * 0.25, mx + mw * 0.6, my + mw * 1.0), 180, 360, "red")
    elif expr in ("sad", "guilty"):
        cv.arc((mx - mw, my - 0.02 * r, mx + mw, my + mw * 1.4), 200, 340, lw, ink)
    elif expr in ("angry", "frustrated"):
        cv.arc((mx - mw, my, mx + mw, my + mw * 1.2), 205, 335, lw, ink)
    elif expr in ("surprised", "scared", "shocked"):
        cv.ellipse((mx - mw * 0.45, my - mw * 0.35, mx + mw * 0.45, my + mw * 0.75), fill=ink, outline=None)
    elif expr in ("worried", "stressed", "anxious", "dizzy"):
        pts = [(mx - mw + i * mw / 4, my + (5 if i % 2 else -1) * r / 80) for i in range(9)]
        cv.stroke(pts, lw * 0.9, ink)
    elif expr in ("smug", "skeptical"):
        cv.stroke([(mx - mw * 0.8, my + 0.05 * r), (mx + mw * 0.8, my - 0.08 * r)], lw, ink)
    elif expr == "determined":
        cv.stroke([(mx - mw * 0.8, my + 0.04 * r), (mx + mw * 0.8, my + 0.04 * r)], lw, ink)
    elif expr == "sleep":
        cv.circle((mx, my + 0.04 * r), mw * 0.3, fill=None, outline=ink, w=lw * 0.7)
    elif expr in ("tired", "bored", "thinking"):
        cv.stroke([(mx - mw * 0.55 + (mw * 0.25 if expr == "thinking" else 0), my + 0.05 * r),
                   (mx + mw * 0.55, my + 0.05 * r)], lw, ink)
    else:  # neutral
        cv.stroke([(mx - mw * 0.6, my + 0.04 * r), (mx + mw * 0.6, my + 0.04 * r)], lw, ink)

    # extra marks
    if expr in ("stressed", "anxious", "worried", "guilty"):
        sweat(cv, (cx + r * 0.95, cy - r * 0.55), r * 0.32)
    if expr == "love" or expr == "proud":
        pass


def _hair_back(cv, hc, r, acc, ink):
    if acc.get("long_hair"):
        c = col(acc.get("hair_color", "brown")) if isinstance(acc.get("long_hair"), bool) else col(acc["long_hair"])
        cv.rect((hc[0] - r * 1.18, hc[1] - r * 0.6, hc[0] + r * 1.18, hc[1] + r * 1.35), fill=c, outline=ink, w=r * 0.1, r=r * 0.5)


def _accessories(cv, hc, r, acc, ink, facing, lw):
    cx, cy = hc
    if acc.get("long_hair"):
        c = col(acc["long_hair"]) if not isinstance(acc["long_hair"], bool) else col("brown")
        cv.chord((cx - r * 1.08, cy - r * 1.12, cx + r * 1.08, cy + r * 0.4), 180, 360, c)
        cv.arc((cx - r * 1.04, cy - r * 1.06, cx + r * 1.04, cy + r * 0.9), 185, 355, r * 0.09, ink)
    if acc.get("spiky"):
        c = col(acc["spiky"]) if not isinstance(acc["spiky"], bool) else INK
        pts = []
        for i in range(7):
            a = math.radians(200 + i * 23.3)
            rr = r * (1.0 if i % 2 == 0 else 1.32)
            pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
        pts = [(cx - r * 0.95, cy - r * 0.2)] + pts + [(cx + r * 0.95, cy - r * 0.2)]
        cv.poly(pts, fill=c, outline=ink, w=r * 0.08)
    if acc.get("bun"):
        c = col(acc["bun"]) if not isinstance(acc["bun"], bool) else col("brown")
        cv.circle((cx, cy - r * 1.18), r * 0.38, fill=c, outline=ink, w=r * 0.08)
        cv.chord((cx - r * 1.02, cy - r * 1.04, cx + r * 1.02, cy + r * 0.5), 180, 360, c)
        cv.arc((cx - r * 1.02, cy - r * 1.02, cx + r * 1.02, cy + r * 1.02), 180, 360, r * 0.09, ink)
    if acc.get("cap"):
        c = col(acc["cap"]) if not isinstance(acc["cap"], bool) else col("red")
        cv.chord((cx - r * 1.02, cy - r * 1.08, cx + r * 1.02, cy + r * 0.5), 180, 360, c)
        cv.arc((cx - r * 1.02, cy - r * 1.06, cx + r * 1.02, cy + r * 0.5), 180, 360, r * 0.08, ink)
        cv.rect((cx + facing * r * 0.2 - (r * 0.9 if facing < 0 else 0), cy - r * 0.32,
                 cx + facing * r * 0.2 + (r * 0.9 if facing > 0 else 0), cy - r * 0.18), fill=c, outline=ink, w=r * 0.07, r=4)
    if acc.get("glasses"):
        for sx in (-1, 1):
            cv.circle((cx + facing * 0.2 * r + sx * 0.3 * r, cy - 0.08 * r), r * 0.22, fill=None, outline=ink, w=r * 0.07)
        cv.stroke([(cx + facing * 0.2 * r - 0.08 * r, cy - 0.1 * r), (cx + facing * 0.2 * r + 0.08 * r, cy - 0.1 * r)], r * 0.07, ink)
    if acc.get("tophat"):
        c = col(acc["tophat"]) if not isinstance(acc["tophat"], bool) else INK
        cv.rect((cx - r * 0.65, cy - r * 1.9, cx + r * 0.65, cy - r * 0.85), fill=c, outline=ink, w=r * 0.07, r=3)
        cv.rect((cx - r * 1.0, cy - r * 0.98, cx + r * 1.0, cy - r * 0.82), fill=c, outline=ink, w=r * 0.07, r=3)
    if acc.get("crown"):
        pts = [(cx - r * 0.6, cy - r * 0.85), (cx - r * 0.7, cy - r * 1.5), (cx - r * 0.3, cy - r * 1.15),
               (cx, cy - r * 1.6), (cx + r * 0.3, cy - r * 1.15), (cx + r * 0.7, cy - r * 1.5), (cx + r * 0.6, cy - r * 0.85)]
        cv.poly(pts, fill="yellow", outline=ink, w=r * 0.07)
    if acc.get("halo"):
        cv.ellipse((cx - r * 0.75, cy - r * 1.55, cx + r * 0.75, cy - r * 1.25), fill=None, outline="yellow", w=r * 0.14)
    if acc.get("horns"):
        for sx in (-1, 1):
            cv.poly([(cx + sx * r * 0.45, cy - r * 0.85), (cx + sx * r * 0.85, cy - r * 1.45), (cx + sx * r * 0.8, cy - r * 0.6)],
                    fill="red", outline=ink, w=r * 0.07)
    if acc.get("headphones"):
        cv.arc((cx - r * 1.1, cy - r * 1.2, cx + r * 1.1, cy + r * 0.9), 190, 350, r * 0.14, ink)
        for sx in (-1, 1):
            cv.rect((cx + sx * r * 1.08 - r * 0.18, cy - r * 0.3, cx + sx * r * 1.08 + r * 0.18, cy + r * 0.25), fill="red", outline=ink, w=r * 0.07, r=6)
    if acc.get("grad"):
        cv.poly([(cx - r * 1.1, cy - r * 1.0), (cx, cy - r * 1.4), (cx + r * 1.1, cy - r * 1.0), (cx, cy - r * 0.62)], fill=INK, outline=ink, w=3)
        cv.stroke([(cx + r * 0.6, cy - r * 1.0), (cx + r * 0.75, cy - r * 0.45)], r * 0.07, "yellow")


# =====================================================================
#  SMALL EFFECTS
# =====================================================================
def heart(cv, c, size, fill="red", outline=INK, w=4):
    x, y = c
    s = size
    pts = []
    for i in range(60):
        t = i / 60 * 2 * math.pi
        hx = 16 * math.sin(t) ** 3
        hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((x + hx * s / 32, y - hy * s / 32))
    cv.poly(pts, fill=fill, outline=outline, w=w)


def sweat(cv, c, s):
    x, y = c
    pts = [(x, y - s)] + [(x + math.cos(math.radians(a)) * s * 0.55, y + s * 0.25 + math.sin(math.radians(a)) * s * 0.55)
                          for a in range(-20, 210, 15)]
    cv.poly(pts, fill=(140, 200, 245), outline=INK, w=max(2, s * 0.15))


def star(cv, c, r, fill="yellow", outline=INK, w=4, n=5):
    x, y = c
    pts = []
    for i in range(n * 2):
        a = math.radians(-90 + i * 180 / n)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    cv.poly(pts, fill=fill, outline=outline, w=w)


def sparkle(cv, c, r, fill="yellow"):
    x, y = c
    pts = []
    for i in range(8):
        a = math.radians(-90 + i * 45)
        rr = r if i % 2 == 0 else r * 0.25
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    cv.poly(pts, fill=fill, outline=INK, w=3)


# =====================================================================
#  HELD ITEMS
# =====================================================================
def draw_item(cv, kind, hand, s, facing, text=""):
    x, y = hand
    k = s / 1.35
    if kind == "phone":
        cv.rect((x - 16 * k, y - 34 * k, x + 16 * k, y + 20 * k), fill=INK, outline=INK, w=4, r=6 * k)
        cv.rect((x - 11 * k, y - 28 * k, x + 11 * k, y + 12 * k), fill=(120, 190, 250), outline=None, r=3 * k)
    elif kind == "coffee":
        cv.rect((x - 18 * k, y - 26 * k, x + 18 * k, y + 16 * k), fill="white", outline=INK, w=4, r=4)
        cv.rect((x - 18 * k, y - 14 * k, x + 18 * k, y + 2 * k), fill="brown", outline=INK, w=4)
        for i in (-8, 6):
            cv.bezier((x + i * k, y - 34 * k), (x + (i + 10) * k, y - 46 * k), (x + i * k, y - 60 * k), 3, "gray")
    elif kind == "book":
        cv.rect((x - 30 * k, y - 40 * k, x + 30 * k, y + 8 * k), fill="blue", outline=INK, w=4, r=4)
        cv.stroke([(x, y - 40 * k), (x, y + 8 * k)], 3, INK)
    elif kind == "sign":
        cv.stroke([(x, y + 10 * k), (x, y - 120 * k)], 6 * k, "brown")
        bw = max(120, cv.text_width(text, 40 * k) / 2 + 24) * k if text else 120 * k
        cv.rect((x - bw, y - 220 * k, x + bw, y - 110 * k), fill="white", outline=INK, w=5, r=8)
        cv.text((x, y - 165 * k), text, 40 * k, "hand", maxw=bw * 2 - 20)
    elif kind == "money":
        cv.rect((x - 34 * k, y - 20 * k, x + 34 * k, y + 14 * k), fill=(140, 205, 140), outline=INK, w=4, r=4)
        cv.text((x, y - 3 * k), "$", 30 * k, "bold", c=(50, 120, 60))
    elif kind == "balloon":
        cv.bezier((x, y), (x + 20 * k, y - 60 * k), (x, y - 120 * k), 3, INK)
        cv.ellipse((x - 34 * k, y - 196 * k, x + 34 * k, y - 116 * k), fill="red", outline=INK, w=4)
    elif kind == "pencil":
        cv.poly([(x - 6 * k, y - 50 * k), (x + 6 * k, y - 50 * k), (x + 6 * k, y + 10 * k), (x, y + 24 * k), (x - 6 * k, y + 10 * k)],
                fill="yellow", outline=INK, w=3)
    elif kind == "magnifier":
        cv.stroke([(x, y), (x + facing * 26 * k, y - 26 * k)], 9 * k, "brown")
        cv.circle((x + facing * 50 * k, y - 50 * k), 32 * k, fill=(220, 238, 255), outline=INK, w=6 * k)
    elif kind == "trophy":
        trophy(cv, (x, y - 40 * k), 0.7 * k)
    elif kind == "flag":
        cv.stroke([(x, y + 20 * k), (x, y - 150 * k)], 5 * k, INK)
        cv.poly([(x, y - 150 * k), (x + facing * 90 * k, y - 125 * k), (x, y - 100 * k)], fill="red", outline=INK, w=4)
    elif kind == "controller":
        cv.rect((x - 40 * k, y - 22 * k, x + 40 * k, y + 16 * k), fill="gray", outline=INK, w=4, r=16 * k)
        cv.circle((x + 18 * k, y - 4 * k), 6 * k, fill="red", outline=None)
        cv.stroke([(x - 26 * k, y - 4 * k), (x - 10 * k, y - 4 * k)], 4, INK)
        cv.stroke([(x - 18 * k, y - 12 * k), (x - 18 * k, y + 4 * k)], 4, INK)
    elif kind == "paper":
        cv.rect((x - 26 * k, y - 70 * k, x + 26 * k, y), fill="white", outline=INK, w=4, r=3)
        for i in range(4):
            cv.stroke([(x - 16 * k, y - (58 - i * 14) * k), (x + 16 * k, y - (58 - i * 14) * k)], 2.5, "gray")
    elif kind == "dumbbell":
        cv.stroke([(x - 40 * k, y), (x + 40 * k, y)], 7 * k, "gray")
        for sx in (-1, 1):
            cv.rect((x + sx * 40 * k - 10 * k, y - 22 * k, x + sx * 40 * k + 10 * k, y + 22 * k), fill=INK, outline=INK, w=2, r=3)
    elif kind == "pizza":
        cv.poly([(x - 30 * k, y - 30 * k), (x + 30 * k, y - 30 * k), (x, y + 30 * k)], fill="yellow", outline=INK, w=4)
        cv.stroke([(x - 32 * k, y - 32 * k), (x + 32 * k, y - 32 * k)], 9 * k, "brown")
        for p in ((x - 8 * k, y - 14 * k), (x + 9 * k, y - 8 * k)):
            cv.circle(p, 6 * k, fill="red", outline=None)
    elif kind == "megaphone":
        cv.poly([(x, y - 10 * k), (x + facing * 60 * k, y - 40 * k), (x + facing * 60 * k, y + 20 * k), (x, y + 6 * k)], fill="red", outline=INK, w=4)
    elif kind == "remote":
        cv.rect((x - 10 * k, y - 40 * k, x + 10 * k, y + 14 * k), fill=INK, outline=INK, w=2, r=4)
        cv.circle((x, y - 28 * k), 4 * k, fill="red", outline=None)
    elif kind == "clock":
        clock(cv, (x, y - 30 * k), 34 * k)
    elif kind == "bulb":
        bulb(cv, (x, y - 50 * k), 0.6 * k, on=True)
    elif kind == "heart":
        heart(cv, (x, y - 20 * k), 50 * k)


# =====================================================================
#  PROPS
# =====================================================================
def clock(cv, c, r, h=10, m=10, fill="white"):
    x, y = c
    cv.circle(c, r, fill=fill, outline=INK, w=max(3, r * 0.09))
    for i in range(12):
        a = math.radians(i * 30)
        cv.stroke([(x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78),
                   (x + math.sin(a) * r * 0.88, y - math.cos(a) * r * 0.88)], max(2, r * 0.05), INK)
    ha = math.radians((h % 12 + m / 60) * 30)
    ma = math.radians(m * 6)
    cv.stroke([c, (x + math.sin(ha) * r * 0.45, y - math.cos(ha) * r * 0.45)], max(3, r * 0.08), INK)
    cv.stroke([c, (x + math.sin(ma) * r * 0.7, y - math.cos(ma) * r * 0.7)], max(3, r * 0.06), "red")
    cv.circle(c, r * 0.06, fill=INK, outline=None)


def alarm(cv, c, r, h=7, m=0):
    x, y = c
    for sx in (-1, 1):
        cv.circle((x + sx * r * 0.7, y - r * 0.85), r * 0.32, fill="red", outline=INK, w=4)
        cv.stroke([(x + sx * r * 0.6, y + r * 0.8), (x + sx * r * 0.85, y + r * 1.1)], 6, INK)
    clock(cv, c, r, h, m)


def bulb(cv, c, s=1.0, on=True):
    x, y = c
    if on:
        for i in range(8):
            a = math.radians(i * 45 - 90)
            if 45 < (i * 45) % 360 < 135:
                continue
            cv.stroke([(x + math.cos(a) * 85 * s, y + math.sin(a) * 85 * s), (x + math.cos(a) * 115 * s, y + math.sin(a) * 115 * s)], 6 * s + 2, "orange")
    cv.circle((x, y), 62 * s, fill="yellow" if on else "lightgray", outline=INK, w=5)
    cv.rect((x - 28 * s, y + 50 * s, x + 28 * s, y + 95 * s), fill="gray", outline=INK, w=5, r=6)
    cv.stroke([(x - 28 * s, y + 66 * s), (x + 28 * s, y + 66 * s)], 4, INK)
    cv.stroke([(x - 28 * s, y + 80 * s), (x + 28 * s, y + 80 * s)], 4, INK)


def brain(cv, c, s=1.0, fill="pink", lit=None):
    x, y = c
    cv.ellipse((x - 150 * s, y - 105 * s, x + 150 * s, y + 100 * s), fill=fill, outline=INK, w=6)
    # lobes / folds
    cv.stroke([(x, y - 100 * s), (x, y + 95 * s)], 5, INK)
    for sx in (-1, 1):
        cv.bezier((x + sx * 30 * s, y - 60 * s), (x + sx * 90 * s, y - 90 * s), (x + sx * 120 * s, y - 30 * s), 4, INK)
        cv.bezier((x + sx * 25 * s, y), (x + sx * 70 * s, y - 30 * s), (x + sx * 125 * s, y + 20 * s), 4, INK)
        cv.bezier((x + sx * 35 * s, y + 55 * s), (x + sx * 80 * s, y + 30 * s), (x + sx * 110 * s, y + 70 * s), 4, INK)
    cv.rect((x + 20 * s, y + 85 * s, x + 60 * s, y + 150 * s), fill=fill, outline=INK, w=5, r=12)
    if lit == "front":
        cv.ellipse((x + 50 * s, y - 80 * s, x + 145 * s, y + 10 * s), fill=(120, 190, 250), outline=INK, w=4)
    if lit == "back":
        cv.ellipse((x - 70 * s, y + 10 * s, x + 10 * s, y + 70 * s), fill="red", outline=INK, w=4)


def trophy(cv, c, s=1.0):
    x, y = c
    for sx in (-1, 1):
        cv.arc((x + sx * 55 * s - 32 * s, y - 50 * s, x + sx * 55 * s + 32 * s, y + 10 * s), 0, 360, 6 * s + 1, INK)
    cv.poly([(x - 55 * s, y - 60 * s), (x + 55 * s, y - 60 * s), (x + 40 * s, y + 10 * s), (x + 12 * s, y + 30 * s),
             (x + 12 * s, y + 60 * s), (x - 12 * s, y + 60 * s), (x - 12 * s, y + 30 * s), (x - 40 * s, y + 10 * s)],
            fill="yellow", outline=INK, w=5)
    cv.rect((x - 40 * s, y + 58 * s, x + 40 * s, y + 82 * s), fill="brown", outline=INK, w=5, r=4)
    star(cv, (x, y - 18 * s), 18 * s, "orange", w=3)


def desk(cv, x, y=GROUND, w=380, laptop=True, screen="blue", items=(), s=1.35):
    top = y - 115 * s
    cv.rect((x - w / 2, top, x + w / 2, top + 22), fill="brown", outline=INK, w=5, r=4)
    for sx in (-1, 1):
        cv.rect((x + sx * (w / 2 - 30) - 9, top + 20, x + sx * (w / 2 - 30) + 9, y), fill="brown", outline=INK, w=5)
    if laptop:
        lx = x - 30
        cv.poly([(lx - 85, top - 128), (lx + 85, top - 128), (lx + 95, top - 4), (lx - 95, top - 4)], fill="gray", outline=INK, w=5)
        cv.rect((lx - 72, top - 116, lx + 72, top - 16), fill=screen, outline=None, r=4)
        cv.rect((lx - 115, top - 8, lx + 115, top + 2), fill="gray", outline=INK, w=4, r=3)
    for it in items:
        if it == "coffee":
            draw_item(cv, "coffee", (x + w / 2 - 55, top - 18), 1.35, 1)
        if it == "papers":
            for i in range(3):
                cv.rect((x + 70 + i * 6, top - 12 - i * 10, x + 150 + i * 6, top - 2 - i * 10), fill="white", outline=INK, w=3)
        if it == "books":
            books(cv, x + w / 2 - 70, top, 0.6)
    return top


def chair(cv, x, y=GROUND, facing=1, s=1.35):
    seat = y - 58 * s + 4
    cv.rect((x - 55, seat - 6, x + 55, seat + 12), fill="red", outline=INK, w=5, r=5)
    bx = x - facing * 55
    cv.rect((bx - 10, seat - 150, bx + 10, seat + 6), fill="red", outline=INK, w=5, r=5)
    for sx in (-1, 1):
        cv.stroke([(x + sx * 40, seat + 12), (x + sx * 46, y)], 7, INK)


def couch(cv, x, y=GROUND, w=420, c="teal"):
    cv.rect((x - w / 2, y - 210, x + w / 2, y - 110), fill=c, outline=INK, w=5, r=20)
    cv.rect((x - w / 2 + 20, y - 130, x + w / 2 - 20, y - 60), fill=c, outline=INK, w=5, r=14)
    for sx in (-1, 1):
        cv.rect((x + sx * w / 2 - 40, y - 160, x + sx * w / 2 + 40, y - 50), fill=c, outline=INK, w=5, r=20)
        cv.stroke([(x + sx * (w / 2 - 20), y - 50), (x + sx * (w / 2 - 20), y)], 8, INK)
    return y - 125


def tv(cv, x, y, w=300, h=190, screen="blue", text=None, icon=None):
    cv.rect((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=INK, outline=INK, w=5, r=12)
    cv.rect((x - w / 2 + 14, y - h / 2 + 14, x + w / 2 - 14, y + h / 2 - 14), fill=screen, outline=None, r=6)
    cv.stroke([(x - 40, y + h / 2), (x - 60, y + h / 2 + 40)], 6, INK)
    cv.stroke([(x + 40, y + h / 2), (x + 60, y + h / 2 + 40)], 6, INK)
    if text:
        cv.text((x, y), text, 44, "bold", c="white", maxw=w - 40)


def bed(cv, x, y=GROUND, w=520):
    cv.rect((x - w / 2, y - 120, x + w / 2, y - 60), fill="blue", outline=INK, w=5, r=10)
    cv.rect((x - w / 2 - 10, y - 230, x - w / 2 + 25, y), fill="brown", outline=INK, w=5, r=6)
    cv.rect((x + w / 2 - 25, y - 160, x + w / 2 + 10, y), fill="brown", outline=INK, w=5, r=6)
    cv.rect((x - w / 2 + 30, y - 160, x - w / 2 + 140, y - 118), fill="white", outline=INK, w=5, r=18)
    return y - 120


def blanket(cv, x, y, w=420):
    cv.rect((x - w / 2 + 80, y - 140, x + w / 2 - 10, y - 70), fill="yellow", outline=INK, w=5, r=18)


def books(cv, x, y, s=1.0, colors=("red", "blue", "green", "orange")):
    yy = y
    for i, c in enumerate(colors):
        h = 26 * s
        off = (i % 2) * 10 * s
        cv.rect((x - 70 * s + off, yy - h, x + 70 * s + off, yy), fill=c, outline=INK, w=4, r=3)
        yy -= h


def calendar(cv, c, s=1.0, text="MON", sub="", fill="white", header="red"):
    x, y = c
    w, h = 150 * s, 160 * s
    cv.rect((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=fill, outline=INK, w=5, r=10)
    cv.rect((x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 45 * s), fill=header, outline=INK, w=5, r=10)
    for sx in (-1, 1):
        cv.stroke([(x + sx * 38 * s, y - h / 2 - 16 * s), (x + sx * 38 * s, y - h / 2 + 12 * s)], 7 * s, INK)
    cv.text((x, y - h / 2 + 24 * s), sub, 28 * s, "bold", c="white")
    cv.text((x, y + 22 * s), text, 52 * s, "bold", maxw=w - 10)


def chart(cv, box, kind="up", color="green", bars=None):
    x0, y0, x1, y1 = box
    cv.rect(box, fill="white", outline=INK, w=5, r=10)
    pad = 30
    cv.stroke([(x0 + pad, y0 + pad), (x0 + pad, y1 - pad), (x1 - pad, y1 - pad)], 5, INK)
    if bars:
        n = len(bars)
        bw = (x1 - x0 - pad * 2 - 20) / n
        mx = max(v for v, *_ in bars)
        for i, b in enumerate(bars):
            v = b[0]
            c = b[1] if len(b) > 1 else color
            bx = x0 + pad + 15 + i * bw
            top = y1 - pad - (y1 - y0 - pad * 2 - 30) * v / mx
            cv.rect((bx + bw * 0.15, top, bx + bw * 0.85, y1 - pad), fill=c, outline=INK, w=4, r=4)
            if len(b) > 2:
                cv.text((bx + bw / 2, y1 - pad + 0), "", 10)
        return
    xs = [x0 + pad + 15 + i * (x1 - x0 - pad * 2 - 30) / 5 for i in range(6)]
    if kind == "up":
        ys = [0.15, 0.3, 0.25, 0.5, 0.65, 0.92]
    elif kind == "down":
        ys = [0.9, 0.75, 0.8, 0.5, 0.35, 0.1]
    elif kind == "spike":
        ys = [0.1, 0.12, 0.15, 0.2, 0.35, 0.95]
    else:
        ys = [0.5, 0.55, 0.45, 0.52, 0.48, 0.5]
    hgt = y1 - y0 - pad * 2 - 30
    pts = [(xs[i], y1 - pad - 10 - ys[i] * hgt) for i in range(6)]
    cv.stroke(pts, 7, color)
    for p in pts:
        cv.circle(p, 7, fill=color, outline=INK, w=3)


def arrow(cv, a, b, color=INK, w=8, head=28, curve=0):
    if curve:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = b[0] - a[0], b[1] - a[1]
        ctrl = (mx - dy * curve, my + dx * curve)
        pts = cv.bezier(a, ctrl, b, w, color)
        p0 = pts[-4]
    else:
        cv.stroke([a, b], w, color)
        p0 = a
    ang = math.atan2(b[1] - p0[1], b[0] - p0[0])
    l = (b[0] - math.cos(ang - 0.5) * head, b[1] - math.sin(ang - 0.5) * head)
    r = (b[0] - math.cos(ang + 0.5) * head, b[1] - math.sin(ang + 0.5) * head)
    cv.poly([b, l, r], fill=color, outline=color, w=w * 0.6)


def bubble(cv, box, text="", tail=None, kind="speech", size=46, fill="white", fnt="hand", tc=INK):
    x0, y0, x1, y1 = box
    if kind == "thought":
        cv.ellipse(box, fill=fill, outline=INK, w=5)
        # puffs on outline
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
        for i in range(14):
            a = 2 * math.pi * i / 14
            px, py = cx + math.cos(a) * rx * 0.93, cy + math.sin(a) * ry * 0.93
            cv.circle((px, py), min(rx, ry) * 0.22, fill=fill, outline=INK, w=5)
        cv.ellipse((x0 + rx * 0.1, y0 + ry * 0.12, x1 - rx * 0.1, y1 - ry * 0.12), fill=fill, outline=None)
        if tail:
            tx, ty = tail
            for i, k in enumerate((0.55, 0.75, 0.92)):
                px = cx + (tx - cx) * k
                py = cy + ry * 0.9 + (ty - cy - ry * 0.9) * k
                cv.circle((px, py), 16 - i * 4, fill=fill, outline=INK, w=4)
    else:
        if tail:
            tx, ty = tail
            cx = min(max(tx, x0 + 60), x1 - 60)
            by = y1 if ty > y1 else y0
            cv.poly([(cx - 26, by), (cx + 26, by), (tx, ty)], fill=fill, outline=INK, w=5)
        cv.rect(box, fill=fill, outline=INK, w=5, r=30)
        if tail:
            tx, ty = tail
            cx = min(max(tx, x0 + 60), x1 - 60)
            by = y1 if ty > y1 else y0
            cv.poly([(cx - 21, by + (-4 if by == y1 else 4)), (cx + 21, by + (-4 if by == y1 else 4)),
                     (tx + (0 if True else 0), ty + (-9 if by == y1 else 9))], fill=fill, outline=None)
    if text:
        cv.text(((x0 + x1) / 2, (y0 + y1) / 2), text, size, fnt, c=tc, maxw=(x1 - x0) * 0.82)


def checklist(cv, c, items, checks=None, s=1.0, title=None):
    x, y = c
    n = len(items)
    w = 520 * s
    hh = 70 * s
    top = y - (n * hh + (70 * s if title else 0)) / 2 - 30 * s
    h = n * hh + (70 * s if title else 0) + 60 * s
    cv.rect((x - w / 2, top, x + w / 2, top + h), fill="white", outline=INK, w=5, r=14)
    yy = top + 30 * s
    if title:
        cv.text((x, yy + 25 * s), title, 46 * s, "bold")
        yy += 70 * s
    for i, it in enumerate(items):
        cy = yy + hh * i + hh / 2
        bx = x - w / 2 + 40 * s
        cv.rect((bx, cy - 20 * s, bx + 40 * s, cy + 20 * s), fill="white", outline=INK, w=4, r=6)
        st = checks[i] if checks else None
        if st:
            if st == "x":
                cv.stroke([(bx + 6 * s, cy - 14 * s), (bx + 34 * s, cy + 14 * s)], 6, "red")
                cv.stroke([(bx + 34 * s, cy - 14 * s), (bx + 6 * s, cy + 14 * s)], 6, "red")
            else:
                cv.stroke([(bx + 6 * s, cy), (bx + 18 * s, cy + 14 * s), (bx + 42 * s, cy - 22 * s)], 7, "green")
        cv.text((bx + 64 * s, cy), it, 42 * s, "hand", align="left")


def cloud(cv, c, s=1.0, fill="white", rain=False, storm=False):
    x, y = c
    if rain or storm:
        for i in range(5):
            rx = x - 80 * s + i * 40 * s
            cv.stroke([(rx, y + 60 * s), (rx - 12 * s, y + 100 * s)], 5, "blue")
    if storm:
        cv.poly([(x + 10 * s, y + 40 * s), (x - 25 * s, y + 110 * s), (x + 5 * s, y + 105 * s), (x - 15 * s, y + 170 * s),
                 (x + 45 * s, y + 85 * s), (x + 15 * s, y + 90 * s), (x + 35 * s, y + 40 * s)], fill="yellow", outline=INK, w=4)
    for (dx, dy, r) in ((-70, 10, 50), (-20, -25, 65), (45, -5, 55), (90, 20, 40), (10, 25, 55)):
        cv.circle((x + dx * s, y + dy * s), r * s, fill=fill, outline=INK, w=5)
    for (dx, dy, r) in ((-70, 10, 44), (-20, -25, 59), (45, -5, 49), (90, 20, 34), (10, 25, 49)):
        cv.circle((x + dx * s, y + dy * s), r * s, fill=fill, outline=None)


def sun(cv, c, r=60):
    x, y = c
    for i in range(12):
        a = math.radians(i * 30)
        cv.stroke([(x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3), (x + math.cos(a) * r * 1.65, y + math.sin(a) * r * 1.65)], 6, "orange")
    cv.circle(c, r, fill="yellow", outline=INK, w=5)


def tree(cv, x, y=GROUND, s=1.0):
    cv.rect((x - 18 * s, y - 160 * s, x + 18 * s, y), fill="brown", outline=INK, w=5)
    for (dx, dy, r) in ((-50, -190, 70), (50, -190, 70), (0, -250, 80)):
        cv.circle((x + dx * s, y + dy * s), r * s, fill="green", outline=INK, w=5)
    for (dx, dy, r) in ((-50, -190, 64), (50, -190, 64), (0, -250, 74)):
        cv.circle((x + dx * s, y + dy * s), r * s, fill="green", outline=None)


def mountain(cv, x, y=GROUND, s=1.0, flag=True):
    cv.poly([(x - 330 * s, y), (x, y - 460 * s), (x + 330 * s, y)], fill=(180, 170, 160), outline=INK, w=6)
    cv.poly([(x - 85 * s, y - 342 * s), (x, y - 460 * s), (x + 85 * s, y - 342 * s), (x + 30 * s, y - 360 * s), (x, y - 330 * s),
             (x - 35 * s, y - 360 * s)], fill="white", outline=INK, w=5)
    if flag:
        cv.stroke([(x, y - 460 * s), (x, y - 560 * s)], 5, INK)
        cv.poly([(x, y - 560 * s), (x + 70 * s, y - 540 * s), (x, y - 520 * s)], fill="red", outline=INK, w=4)


def stairs(cv, x0, y=GROUND, steps=5, sw=110, sh=70, fill="lightgray"):
    for i in range(steps):
        cv.rect((x0 + i * sw, y - (i + 1) * sh, x0 + (i + 1) * sw + 2, y), fill=fill, outline=INK, w=5)


def battery(cv, c, level=0.2, s=1.0, horizontal=True):
    x, y = c
    w, h = 200 * s, 100 * s
    c2 = "red" if level < 0.3 else ("yellow" if level < 0.6 else "green")
    cv.rect((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill="white", outline=INK, w=6, r=12)
    cv.rect((x + w / 2, y - h / 5, x + w / 2 + 20 * s, y + h / 5), fill=INK, outline=INK, w=3, r=4)
    if level > 0:
        cv.rect((x - w / 2 + 12, y - h / 2 + 12, x - w / 2 + 12 + (w - 24) * level, y + h / 2 - 12), fill=c2, outline=None, r=6)


def hourglass(cv, c, s=1.0):
    x, y = c
    cv.rect((x - 70 * s, y - 120 * s, x + 70 * s, y - 100 * s), fill="brown", outline=INK, w=5, r=4)
    cv.rect((x - 70 * s, y + 100 * s, x + 70 * s, y + 120 * s), fill="brown", outline=INK, w=5, r=4)
    cv.poly([(x - 55 * s, y - 100 * s), (x + 55 * s, y - 100 * s), (x + 8 * s, y), (x + 55 * s, y + 100 * s), (x - 55 * s, y + 100 * s), (x - 8 * s, y)],
            fill=(220, 238, 255), outline=INK, w=5)
    cv.poly([(x - 30 * s, y - 50 * s), (x + 30 * s, y - 50 * s), (x, y - 8 * s)], fill="yellow", outline=None)
    cv.poly([(x - 50 * s, y + 96 * s), (x + 50 * s, y + 96 * s), (x, y + 50 * s)], fill="yellow", outline=None)
    cv.stroke([(x, y - 5 * s), (x, y + 60 * s)], 3, "orange")


def target(cv, c, r=110, hit=True):
    for i, cc in enumerate(("red", "white", "red", "white", "red")):
        cv.circle(c, r * (1 - i * 0.19), fill=cc, outline=INK, w=4)
    if hit:
        x, y = c
        cv.stroke([(x, y), (x + r * 1.1, y - r * 0.9)], 7, "brown")
        cv.poly([(x + r * 1.1, y - r * 0.9), (x + r * 1.35, y - r * 0.95), (x + r * 1.15, y - r * 1.2)], fill="green", outline=INK, w=3)


def scale_balance(cv, c, s=1.0, tilt=0, left="", right=""):
    x, y = c
    cv.stroke([(x, y - 200 * s), (x, y + 120 * s)], 9, INK)
    cv.rect((x - 80 * s, y + 110 * s, x + 80 * s, y + 135 * s), fill="brown", outline=INK, w=5, r=4)
    a = math.radians(tilt)
    L = (x - 200 * s * math.cos(a), y - 200 * s - 200 * s * math.sin(a))
    R = (x + 200 * s * math.cos(a), y - 200 * s + 200 * s * math.sin(a))
    cv.stroke([L, R], 8, INK)
    cv.circle((x, y - 200 * s), 12, fill="yellow", outline=INK, w=4)
    for P, t in ((L, left), (R, right)):
        cv.stroke([P, (P[0] - 60 * s, P[1] + 110 * s)], 3, INK)
        cv.stroke([P, (P[0] + 60 * s, P[1] + 110 * s)], 3, INK)
        cv.chord((P[0] - 80 * s, P[1] + 70 * s, P[0] + 80 * s, P[1] + 150 * s), 0, 180, "yellow")
        cv.arc((P[0] - 80 * s, P[1] + 70 * s, P[0] + 80 * s, P[1] + 150 * s), 0, 180, 5, INK)
        cv.stroke([(P[0] - 80 * s, P[1] + 110 * s), (P[0] + 80 * s, P[1] + 110 * s)], 5, INK)
        if t:
            cv.text((P[0], P[1] + 40 * s), t, 40 * s, "bold")


def monster(cv, c, s=1.0, fill="purple", face="smug"):
    """The cute 'procrastination monster' blob."""
    x, y = c
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        r = 1 + 0.06 * math.sin(a * 5)
        px = x + math.cos(a) * 120 * s * r
        py = y + math.sin(a) * 135 * s * r - (0 if math.sin(a) < 0 else -math.sin(a) * 10 * s)
        pts.append((px, py))
    cv.poly(pts, fill=fill, outline=INK, w=6)
    for sx in (-1, 1):
        cv.poly([(x + sx * 50 * s, y - 115 * s), (x + sx * 75 * s, y - 175 * s), (x + sx * 90 * s, y - 95 * s)], fill=fill, outline=INK, w=5)
    for sx in (-1, 1):
        cv.circle((x + sx * 42 * s, y - 30 * s), 30 * s, fill="white", outline=INK, w=5)
        cv.circle((x + sx * 42 * s + 6 * s, y - 26 * s), 13 * s, fill=INK, outline=None)
    if face == "smug":
        cv.stroke([(x - 75 * s, y - 75 * s), (x - 15 * s, y - 60 * s)], 6, INK)
        cv.stroke([(x + 75 * s, y - 75 * s), (x + 15 * s, y - 60 * s)], 6, INK)
        cv.chord((x - 60 * s, y + 10 * s, x + 60 * s, y + 80 * s), 0, 180, INK)
        for tx in (-30, 0, 30):
            cv.poly([(x + (tx - 10) * s, y + 44 * s), (x + (tx + 10) * s, y + 44 * s), (x + tx * s, y + 62 * s)], fill="white", outline=None)
    elif face == "sad":
        cv.arc((x - 40 * s, y + 30 * s, x + 40 * s, y + 80 * s), 200, 340, 6, INK)
    else:
        cv.arc((x - 50 * s, y + 0 * s, x + 50 * s, y + 60 * s), 20, 160, 6, INK)
    for sx in (-1, 1):
        cv.stroke([(x + sx * 45 * s, y + 130 * s), (x + sx * 50 * s, y + 165 * s)], 9, INK)


def phone_big(cv, c, s=1.0, apps=True, notif=0, screen=(120, 190, 250)):
    x, y = c
    cv.rect((x - 110 * s, y - 210 * s, x + 110 * s, y + 210 * s), fill=INK, outline=INK, w=5, r=30 * s)
    cv.rect((x - 95 * s, y - 180 * s, x + 95 * s, y + 180 * s), fill=screen, outline=None, r=14 * s)
    if apps:
        cols = ["red", "green", "yellow", "purple", "orange", "pink", "teal", "blue", "white"]
        for i in range(9):
            ax = x - 60 * s + (i % 3) * 60 * s
            ay = y - 130 * s + (i // 3) * 70 * s
            cv.rect((ax - 22 * s, ay - 22 * s, ax + 22 * s, ay + 22 * s), fill=cols[i], outline=INK, w=3, r=8 * s)
    if notif:
        cv.circle((x + 105 * s, y - 205 * s), 34 * s, fill="red", outline=INK, w=4)
        cv.text((x + 105 * s, y - 207 * s), str(notif), 40 * s, "bold", c="white")


def money_stack(cv, c, s=1.0, n=4):
    x, y = c
    for i in range(n):
        cv.rect((x - 90 * s, y - (i + 1) * 30 * s, x + 90 * s, y - i * 30 * s), fill=(140, 205, 140), outline=INK, w=4, r=4)
    cv.circle((x, y - n * 30 * s + 15 * s), 12 * s, fill=(100, 170, 100), outline=INK, w=3)


def gift(cv, c, s=1.0, fill="red"):
    x, y = c
    cv.rect((x - 80 * s, y - 70 * s, x + 80 * s, y + 70 * s), fill=fill, outline=INK, w=5, r=6)
    cv.rect((x - 92 * s, y - 100 * s, x + 92 * s, y - 60 * s), fill=fill, outline=INK, w=5, r=6)
    cv.rect((x - 14 * s, y - 100 * s, x + 14 * s, y + 70 * s), fill="yellow", outline=INK, w=4)
    for sx in (-1, 1):
        cv.ellipse((x + sx * 45 * s - 35 * s, y - 140 * s, x + sx * 45 * s + 35 * s, y - 100 * s), fill="yellow", outline=INK, w=4)


def door(cv, x, y=GROUND, fill="brown", open_=False):
    cv.rect((x - 90, y - 330, x + 90, y), fill=(60, 50, 50) if open_ else fill, outline=INK, w=6, r=6)
    if open_:
        cv.poly([(x - 90, y - 330), (x - 10, y - 300), (x - 10, y + 10), (x - 90, y)], fill=fill, outline=INK, w=6)
    else:
        cv.circle((x + 55, y - 160), 10, fill="yellow", outline=INK, w=3)


def fire(cv, c, s=1.0):
    x, y = c
    cv.poly([(x - 60 * s, y), (x - 70 * s, y - 70 * s), (x - 35 * s, y - 50 * s), (x - 20 * s, y - 140 * s), (x + 10 * s, y - 80 * s),
             (x + 40 * s, y - 120 * s), (x + 70 * s, y - 50 * s), (x + 60 * s, y)], fill="orange", outline=INK, w=5)
    cv.poly([(x - 30 * s, y), (x - 25 * s, y - 50 * s), (x, y - 80 * s), (x + 30 * s, y - 50 * s), (x + 30 * s, y)], fill="yellow", outline=None)


def gear(cv, c, r=80, fill="gray"):
    x, y = c
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        rr = r * (1.0 if (i // 3) % 2 == 0 else 0.8)
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    cv.poly(pts, fill=fill, outline=INK, w=5)
    cv.circle(c, r * 0.3, fill="paper", outline=INK, w=5)


def lock(cv, c, s=1.0, open_=False):
    x, y = c
    if open_:
        cv.arc((x - 50 * s, y - 150 * s, x + 50 * s, y - 50 * s), 180, 330, 14 * s, INK)
    else:
        cv.arc((x - 50 * s, y - 120 * s, x + 50 * s, y - 20 * s), 180, 360, 14 * s, INK)
        cv.stroke([(x - 50 * s, y - 70 * s), (x - 50 * s, y - 20 * s)], 14 * s, INK)
        cv.stroke([(x + 50 * s, y - 70 * s), (x + 50 * s, y - 20 * s)], 14 * s, INK)
    cv.rect((x - 75 * s, y - 40 * s, x + 75 * s, y + 80 * s), fill="yellow", outline=INK, w=6, r=12)
    cv.circle((x, y + 15 * s), 14 * s, fill=INK, outline=None)


def puzzle(cv, c, s=1.0, fill="blue"):
    x, y = c
    cv.rect((x - 70 * s, y - 70 * s, x + 70 * s, y + 70 * s), fill=fill, outline=INK, w=5, r=6)
    cv.circle((x + 70 * s, y), 25 * s, fill=fill, outline=INK, w=5)
    cv.circle((x, y - 70 * s), 25 * s, fill=fill, outline=INK, w=5)
    cv.rect((x - 66 * s, y - 66 * s, x + 66 * s, y + 66 * s), fill=fill, outline=None)
    cv.circle((x + 66 * s, y), 20 * s, fill=fill, outline=None)
    cv.circle((x, y - 66 * s), 20 * s, fill=fill, outline=None)


def mirror(cv, c, s=1.0):
    x, y = c
    cv.ellipse((x - 120 * s, y - 180 * s, x + 120 * s, y + 180 * s), fill="brown", outline=INK, w=5)
    cv.ellipse((x - 100 * s, y - 160 * s, x + 100 * s, y + 160 * s), fill=(214, 234, 250), outline=INK, w=4)
    cv.stroke([(x - 50 * s, y - 100 * s), (x - 10 * s, y - 140 * s)], 6, "white")


def signpost(cv, x, y=GROUND, left="", right=""):
    cv.rect((x - 10, y - 330, x + 10, y), fill="brown", outline=INK, w=5)
    cv.poly([(x - 10, y - 320), (x - 230, y - 320), (x - 270, y - 280), (x - 230, y - 240), (x - 10, y - 240)], fill="yellow", outline=INK, w=5)
    cv.poly([(x + 10, y - 220), (x + 230, y - 220), (x + 270, y - 180), (x + 230, y - 140), (x + 10, y - 140)], fill="teal", outline=INK, w=5)
    cv.text((x - 130, y - 280), left, 42, "bold", maxw=220)
    cv.text((x + 130, y - 180), right, 42, "bold", maxw=220)


def tomato_timer(cv, c, s=1.0):
    x, y = c
    cv.circle((x, y), 100 * s, fill="red", outline=INK, w=6)
    cv.poly([(x - 40 * s, y - 95 * s), (x, y - 80 * s), (x + 40 * s, y - 95 * s), (x + 15 * s, y - 110 * s), (x, y - 130 * s), (x - 15 * s, y - 110 * s)],
            fill="green", outline=INK, w=4)
    cv.text((x, y + 10 * s), "25:00", 50 * s, "bold", c="white")


def number_badge(cv, c, n, r=70, fill="yellow"):
    cv.circle(c, r, fill=fill, outline=INK, w=6)
    cv.text((c[0], c[1] + r * 0.06), str(n), r * 1.15, "bold")


def xmark(cv, c, r=60, color="red", w=16):
    x, y = c
    cv.stroke([(x - r, y - r), (x + r, y + r)], w, color)
    cv.stroke([(x + r, y - r), (x - r, y + r)], w, color)


def check(cv, c, r=60, color="green", w=16):
    x, y = c
    cv.stroke([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], w, color)


def effects(cv, kind, c, s=1.0):
    x, y = c
    if kind == "question":
        cv.text((x, y), "?", 110 * s, "bold", c="orange", stroke=4, stroke_c=INK)
    elif kind == "questions":
        for dx, dy, k in ((-50, 10, 0.8), (20, -30, 1.1), (80, 20, 0.7)):
            cv.text((x + dx * s, y + dy * s), "?", 100 * s * k, "bold", c="orange", stroke=4, stroke_c=INK)
    elif kind == "exclaim":
        cv.text((x, y), "!", 120 * s, "bold", c="red", stroke=4, stroke_c=INK)
    elif kind == "zzz":
        for i, k in enumerate((0.6, 0.8, 1.0)):
            cv.text((x + i * 45 * s, y - i * 50 * s), "z", 70 * s * k, "bold", c="blue", stroke=3, stroke_c=INK)
    elif kind == "sparkles":
        for dx, dy, k in ((-60, 0, 1), (50, -50, 0.7), (60, 50, 0.5)):
            sparkle(cv, (x + dx * s, y + dy * s), 35 * s * k)
    elif kind == "hearts":
        for dx, dy, k in ((-40, 0, 1), (40, -50, 0.7), (60, 40, 0.5)):
            heart(cv, (x + dx * s, y + dy * s), 60 * s * k)
    elif kind == "anger":
        for i in range(4):
            a = math.radians(45 + i * 90)
            cv.bezier((x + math.cos(a) * 12 * s, y + math.sin(a) * 30 * s), (x, y), (x + math.cos(a) * 30 * s, y + math.sin(a) * 12 * s), 7, "red")
    elif kind == "motion":
        for i in range(3):
            cv.stroke([(x - 120 * s, y + i * 35 * s - 35 * s), (x - 40 * s, y + i * 35 * s - 35 * s)], 6, "gray")
    elif kind == "shine":
        for i in range(8):
            a = math.radians(i * 45)
            cv.stroke([(x + math.cos(a) * 30 * s, y + math.sin(a) * 30 * s), (x + math.cos(a) * 55 * s, y + math.sin(a) * 55 * s)], 6, "yellow")
    elif kind == "notes":
        for dx, dy in ((0, 0), (60, -40)):
            cv.circle((x + dx * s, y + dy * s), 14 * s, fill=INK, outline=None)
            cv.stroke([(x + dx * s + 12 * s, y + dy * s), (x + dx * s + 12 * s, y + dy * s - 60 * s)], 5, INK)
    elif kind == "steam":
        for dx in (-30, 0, 30):
            cv.bezier((x + dx * s, y), (x + (dx + 25) * s, y - 40 * s), (x + dx * s, y - 80 * s), 6, "gray")
    elif kind == "dots":
        for i in range(3):
            cv.circle((x + i * 40 * s - 40 * s, y), 10 * s, fill=INK, outline=None)
    elif kind == "lightning":
        cv.poly([(x + 10 * s, y - 60 * s), (x - 25 * s, y + 10 * s), (x + 5 * s, y + 5 * s), (x - 15 * s, y + 70 * s),
                 (x + 45 * s, y - 15 * s), (x + 15 * s, y - 10 * s), (x + 35 * s, y - 60 * s)], fill="yellow", outline=INK, w=4)


# =====================================================================
#  LAYOUT HELPERS (used by scripts)
# =====================================================================
def caption(cv, text, color="ink", y=95, size=76, bg=None):
    """Big hand-lettered keyword at the top of the frame."""
    if bg:
        w = cv.text_width(text, size, "bold") + 80
        cv.rect((W / 2 - w / 2, y - size * 0.75, W / 2 + w / 2, y + size * 0.75), fill=bg, outline=INK, w=5, r=22)
    cv.text((W / 2, y + 4), text, size, "bold", c=color, maxw=1700)


def label(cv, c, text, size=44, fill="white", tc=INK, pad=24, fnt="hand", r=16, rot=None):
    w = cv.text_width(text, size, fnt) + pad * 2
    h = size * 1.35
    x, y = c
    cv.rect((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=fill, outline=INK, w=4, r=r)
    cv.text((x, y), text, size, fnt, c=tc)


def sticky(cv, c, text, fill="yellow", size=44, w=300, h=220):
    x, y = c
    cv.rect((x - w / 2 + 8, y - h / 2 + 8, x + w / 2 + 8, y + h / 2 + 8), fill=(0, 0, 0, 40) if False else (220, 214, 200), outline=None, r=6)
    cv.rect((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=fill, outline=INK, w=4, r=6)
    cv.text((x, y), text, size, "hand", maxw=w - 30)


def section_card(cv, num, title, sub="", color="yellow"):
    """Chapter title card."""
    cv.rect((0, 0, W, H), fill=color, outline=None)
    number_badge(cv, (W / 2, 330), num, r=120, fill="white")
    cv.text((W / 2, 600), title, 110, "bold", maxw=1600)
    if sub:
        cv.text((W / 2, 760), sub, 58, "hand", maxw=1500)


def sleeper(cv, bx, y=GROUND, face="sleep", s=1.35, zzz=True):
    top = bed(cv, bx, y)
    figure(cv, bx + 20, top - 16, s=s, pose="lie", face=face, rot=-90, anchor="hip", shadow=False)
    blanket(cv, bx, y - 12)
    if zzz:
        effects(cv, "zzz", (bx - 150, top - 160))


def vs(cv, c, size=90):
    cv.circle(c, size * 0.75, fill="red", outline=INK, w=6)
    cv.text((c[0], c[1] + 5), "VS", size * 0.7, "bold", c="white")


def bigtext(cv, text, y=H / 2, size=120, color="ink", maxw=1600, fnt="bold"):
    cv.text((W / 2, y), text, size, fnt, c=color, maxw=maxw)


def quote(cv, text, who="", size=66):
    cv.text((W / 2 - 700, 260), "\u201c", 260, "bold", c="orange")
    cv.text((W / 2, H / 2 - 30), text, size, "hand", maxw=1400)
    if who:
        cv.text((W / 2, H / 2 + 230), "\u2014 " + who, 48, "hand", c="gray")
