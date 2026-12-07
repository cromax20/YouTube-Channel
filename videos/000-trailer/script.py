"""Channel trailer (~40 s) — shown to non-subscribers on the channel home page."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine"))
from build import Video  # noqa: E402
from draw import *  # noqa: E402,F401,F403

V = Video("Welcome to Mind Doodles", voice="am_puck", speed=1.08, music_seed=1)
s = V.s

s("Why do you replay embarrassing moments at 3 AM?",
  lambda c: (sleeper(c, 760, face="shocked", zzz=False), clock(c, (1450, 380), 110, 3, 0), effects(c, "exclaim", (700, 400))))
s("Why can't you start the one thing you really need to do?",
  lambda c: (couch(c, 800), figure(c, 740, GROUND - 60, pose="sit_phone", face="guilty", item="phone", shadow=False),
             monster(c, (1400, 560), 1.2)))
s("And why does your brain treat future you like a total stranger?",
  lambda c: (figure(c, 700, pose="stand", face="neutral"), figure(c, 1220, pose="wave", face="happy", facing=-1, ink=(70, 110, 200)),
             effects(c, "questions", (960, 420))))
s("This is Mind Doodles. Every week, we take one weird thing your brain does, and explain it with real science and simple stick figures.",
  lambda c: (figure(c, 560, pose="wave", face="excited", s=1.6), bigtext(c, "MIND DOODLES", 380, 130, "ink"),
             brain(c, (1300, 640), 0.9), bulb(c, (1650, 560), 0.8)))
s("No jargon. No lectures. Just the psychology of being human, and what you can actually do with it.",
  lambda c: (checklist(c, (760, 540), ["Real studies", "Simple drawings", "Useful tips"], checks=["v", "v", "v"], s=1.1),
             figure(c, 1400, pose="cheer", face="excited", facing=-1)))
s("Overthinking, procrastination, habits, confidence, relationships, motivation. If your brain does it, we doodle it.",
  lambda c: (sticky(c, (420, 330), "Overthinking", "rose", 52, 340, 160), sticky(c, (960, 300), "Habits", "mint", 52, 300, 160),
             sticky(c, (1500, 330), "Confidence", "sky", 52, 340, 160), sticky(c, (620, 620), "Motivation", "peach", 52, 340, 160),
             sticky(c, (1300, 640), "Relationships", "lilac", 52, 360, 160)))
s("Subscribe, and let's figure out your brain together.",
  lambda c: (figure(c, 960, pose="point_up", face="excited", s=1.5), label(c, (960, 220), "SUBSCRIBE", size=90, fill="red", tc="white")),
  pause=1.2)


def thumb(c):
    c.rect((0, 0, W, H), fill="yellow", outline=None)
    figure(c, 520, 1000, s=2.2, pose="wave", face="excited")
    c.text((1180, 430), "MIND", 230, "bold", c="white", stroke=12, stroke_c=INK)
    c.text((1180, 660), "DOODLES", 200, "bold", c="white", stroke=12, stroke_c=INK)


V.thumbnail = thumb
V.meta = dict(titles=["Welcome to Mind Doodles"], description="Psychology explained with stick figures. New video every week.",
              tags=["psychology", "mind doodles"], settings=[], pinned_comment="")
