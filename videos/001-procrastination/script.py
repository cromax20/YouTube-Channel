"""Video 001 — Why You Procrastinate (It's Not Laziness)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine"))
from build import Video  # noqa: E402
from draw import *  # noqa: E402,F401,F403

V = Video("Why You Procrastinate (It's Not Laziness)", voice="am_puck", speed=1.08, music_seed=0)
s = V.s

# Max = our recurring stick-figure hero (plain, round head).
# Future Max = blue ink + small grey hair bun? -> uses ink="blue".
FUT = dict(ink=(70, 110, 200))


def max_desk(c, face="bored", pose="sit_type", screen="blue", x=760, items=("coffee",)):
    desk(c, x + 200, items=items, screen=screen)
    chair(c, x - 10)
    figure(c, x, pose=pose, face=face)


# =====================================================================
V.chapter("Intro")
# =====================================================================
s("It's 11 PM. You have a deadline tomorrow morning. You've known about it for two weeks.",
  lambda c: (max_desk(c, face="worried", pose="sit_type"), clock(c, (1550, 330), 110, 11, 0),
             caption(c, "11:00 PM", "red")))
s("And instead of working on it, you just watched a forty-minute video about how they make pencils.",
  lambda c: (couch(c, 700), figure(c, 640, GROUND - 60, pose="sit_phone", face="happy", item="phone", shadow=False),
             tv(c, 1350, 470, text="HOW PENCILS ARE MADE", screen="teal"), draw_item(c, "pencil", (1580, 640), 2.2, 1)))
s("You're not stupid. You know exactly what you should be doing. So why can't you just... start?",
  lambda c: (figure(c, 960, pose="shrug", face="frustrated", s=1.6), effects(c, "questions", (1200, 380), 1.2)))
s("Most people blame it on laziness, or bad time management, or a lack of willpower.",
  lambda c: (checklist(c, (960, 560), ["Laziness?", "Bad time management?", "No willpower?"], s=1.2),
             caption(c, "THE USUAL SUSPECTS")))
s("But decades of psychology research point to something very different.",
  lambda c: (books(c, 560, GROUND, 1.6), figure(c, 1050, pose="present", face="happy", item="magnifier", acc="glasses"),
             effects(c, "sparkles", (1400, 380), 1.2)))
s("Procrastination isn't a time problem. It's an emotion problem.",
  lambda c: (bigtext(c, "NOT A TIME PROBLEM", 330, 100, "gray"), xmark(c, (1600, 330), 55),
             bigtext(c, "AN EMOTION PROBLEM", 640, 120, "red"), heart(c, (960, 860), 120, "red")),
  motion="punch")
s("In this video, we'll look at what's actually happening inside your brain when you put things off,",
  lambda c: (brain(c, (960, 470), 1.6), caption(c, "WHAT'S GOING ON IN HERE?")))
s("why your brain treats your future self like a complete stranger,",
  lambda c: (figure(c, 620, pose="stand", face="neutral"), figure(c, 1300, pose="wave", face="happy", facing=-1, **FUT),
             label(c, (620, 380), "Present you"), label(c, (1300, 380), "Future you", fill="sky"), effects(c, "question", (960, 520)))),
s("and the science-backed strategies that actually help you get things done. Some of them are surprisingly simple.",
  lambda c: (checklist(c, (700, 560), ["Forgive yourself", "Shrink the task", "If-then plans", "Remove friction"],
                       checks=["v", "v", "v", "v"]), figure(c, 1400, pose="cheer", face="excited")))
s("And stick around for strategy number one, because it's the exact opposite of what most people do, and it's backed by a surprisingly clever study.",
  lambda c: (number_badge(c, (700, 480), 1, 150), effects(c, "question", (960, 380), 1.4), figure(c, 1250, pose="point", face="smug", facing=-1)))
s("So, let's meet the real reason you procrastinate.",
  lambda c: (monster(c, (1250, 560), 1.4), figure(c, 600, pose="scared", face="scared"), effects(c, "exclaim", (600, 330))))

# =====================================================================
V.chapter("1. It's not laziness")
# =====================================================================
s("Part one. It's not laziness.",
  lambda c: section_card(c, 1, "It's not laziness", "What procrastination really is"), motion="in", pause=0.6)
s("Here's a simple question. If procrastination were just laziness, why do procrastinators often work so hard on everything except the one thing they're avoiding?",
  lambda c: (figure(c, 500, pose="lift", face="determined", item=None), draw_item(c, "dumbbell", (500, 470), 1.8, 1),
             figure(c, 960, pose="hold", face="happy", item="coffee"),
             figure(c, 1420, pose="hold", face="happy", item="book", facing=-1),
             caption(c, "BUSY... BUT NOT ON THE RIGHT THING")))
s("Suddenly, cleaning the kitchen looks fascinating. Organizing your sock drawer feels urgent.",
  lambda c: (figure(c, 700, pose="hold", face="excited", item="paper"), effects(c, "sparkles", (1000, 420), 1.3),
             label(c, (1300, 500), "Clean the kitchen", fill="mint"), label(c, (1300, 620), "Sort socks", fill="mint"),
             label(c, (1300, 740), "The actual task", fill="rose")))
s("Lazy people don't do that. Lazy people just don't do anything.",
  lambda c: (couch(c, 960), figure(c, 900, GROUND - 60, pose="sit_slump", face="content", shadow=False),
             effects(c, "zzz", (1050, 400)), caption(c, "ACTUAL LAZINESS")))
s("Psychologist Tim Pychyl, who has studied procrastination for over twenty-five years, describes it very differently.",
  lambda c: (figure(c, 760, pose="present", face="happy", acc={"glasses": True, "tie": "blue"}),
             chart(c, (1060, 300, 1600, 700), "up", "blue"), caption(c, "25+ YEARS OF RESEARCH")),
  speak="Psychologist Tim Pitchill, who has studied procrastination for over twenty-five years, describes it very differently.")
s("Procrastination, he says, is the voluntary delay of an intended action, despite knowing that you'll be worse off for the delay.",
  lambda c: quote(c, "The voluntary delay of an intended action, despite knowing you'll be worse off for the delay."))
s("Notice the key part. You know you'll be worse off. And you do it anyway.",
  lambda c: (figure(c, 960, pose="facepalm", face="guilty", s=1.6), caption(c, "...AND YOU DO IT ANYWAY", "red")))
s("That's what makes procrastination so strange. It's not a lack of information. It's a kind of self-sabotage.",
  lambda c: (figure(c, 700, pose="push", face="determined"), figure(c, 1080, pose="push", face="determined", facing=-1),
             caption(c, "YOU VS. YOU")))
s("So what's going on? The answer researchers keep coming back to is mood.",
  lambda c: (figure(c, 760, pose="think", face="thinking"), bubble(c, (950, 220, 1550, 520), "", tail=(860, 600), kind="thought"),
             heart(c, (1250, 370), 120, "red")))
V.mark("short1_start")
s("When you think about a task that feels boring, confusing, or threatening, it creates a small wave of negative emotion.",
  lambda c: (max_desk(c, face="worried", pose="sit_think", screen="red"), cloud(c, (980, 220), 1.0, "gray", rain=True)))
s("Maybe it's anxiety about doing it badly. Maybe it's boredom. Maybe it's that heavy feeling of not knowing where to begin.",
  lambda c: (label(c, (420, 300), "Anxiety", fill="rose", size=56), label(c, (960, 260), "Boredom", fill="lightgray", size=56),
             label(c, (1500, 300), "Where do I even start?", fill="lilac", size=50),
             figure(c, 960, pose="sad", face="stressed", s=1.5)))
s("And your brain has a very quick fix for that bad feeling. Avoid the task, and the feeling goes away.",
  lambda c: (figure(c, 620, pose="run", face="scared", facing=-1), paper_monster(c, 1250)), motion="left")
s("Open your phone, scroll for a bit, and instantly you feel better.",
  lambda c: (figure(c, 700, pose="phone", face="love", item="phone"), phone_big(c, (1250, 520), 1.1, notif=9),
             effects(c, "hearts", (980, 330))))
s("Researchers Fuschia Sirois and Tim Pychyl call this short-term mood repair. You're trading your future well-being for a quick hit of relief right now.",
  lambda c: (scale_balance(c, (960, 560), 1.2, tilt=-14, left="NOW", right="LATER"), caption(c, "SHORT-TERM MOOD REPAIR")),
  speak="Researchers Fuschia Sirois and Tim Pitchill call this short-term mood repair. You're trading your future well-being for a quick hit of relief right now.")
s("And here's the trap: that relief rewards the avoidance. Your brain learns that running away from the task feels good.",
  lambda c: (arrow(c, (560, 700), (960, 300), "red", curve=0.3), arrow(c, (1360, 300), (1360, 700), "red", curve=0.3),
             arrow(c, (1360, 760), (560, 760), "red", curve=0.0),
             label(c, (560, 760), "Bad feeling", fill="rose"), label(c, (960, 260), "Avoid task", fill="lilac"),
             label(c, (1360, 260), "Relief!", fill="mint"), label(c, (1360, 760), "Brain learns", fill="yellow"),
             caption(c, "THE AVOIDANCE LOOP")))
s("So the next time you face that task, the urge to avoid it is even stronger.",
  lambda c: (monster(c, (1150, 500), 1.9), figure(c, 520, pose="sad", face="worried")))
V.mark("short1_end")
s("This is also why perfectionists are often big procrastinators. If anything less than perfect feels like failure, then every task carries a threat.",
  lambda c: (figure(c, 700, pose="hold", face="anxious", item="paper", acc="glasses"), paper_grade(c, (1250, 520), "A+"),
             caption(c, "THE PERFECTIONISM TRAP")))
s("And as long as you never really start, nobody can judge the result. Not even you. Procrastination becomes a shield.",
  lambda c: (figure(c, 960, pose="scared", face="worried", s=1.4), shield(c, (960, 560)), arrow(c, (380, 400), (720, 480), "red"),
             label(c, (380, 330), "Judgment", fill="rose")))
s("It's a lot easier to tell yourself 'I could have done great if I'd had more time' than to try your best and risk finding out it wasn't enough.",
  lambda c: (figure(c, 760, pose="shrug", face="smug"), bubble(c, (860, 200, 1560, 440), "I work better under pressure!", tail=(860, 540), size=58)))
s("In other words, procrastination is not a character flaw. It's an emotional coping strategy. A bad one, but a very human one.",
  lambda c: (figure(c, 960, pose="hips", face="happy", s=1.5), heart(c, (960, 300), 90, "pink"),
             caption(c, "NOT A CHARACTER FLAW")))

# =====================================================================
V.chapter("2. The tug of war in your brain")
# =====================================================================
s("Part two. The tug of war inside your brain.",
  lambda c: section_card(c, 2, "The tug of war in your brain", "Why 'later' always wins", color="sky"), motion="in", pause=0.6)
s("To understand why that quick escape is so tempting, it helps to picture your brain as two teams pulling on the same rope.",
  lambda c: (rope_scene(c)))
s("This is a simplified picture, but it's a useful one.",
  lambda c: (figure(c, 960, pose="present", face="happy", acc="glasses"), sticky(c, (1450, 400), "Simplified model!", "yellow")))
s("On one side, you have the older, faster parts of your brain, often called the limbic system. They care about one thing: how do I feel right now?",
  lambda c: (brain(c, (960, 520), 1.6, lit="back"), label(c, (500, 300), "Limbic system", fill="rose", size=52),
             arrow(c, (620, 340), (880, 520), "red"), caption(c, "FEEL GOOD NOW")))
s("Is this pleasant? Is this threatening? Can I escape it? These reactions are automatic and incredibly fast.",
  lambda c: (monster(c, (700, 560), 1.2, fill="red", face="happy"), bubble(c, (950, 300, 1600, 560), "Ew, homework. RUN!", tail=(820, 450), size=60)))
s("On the other side, you have the prefrontal cortex, the area right behind your forehead. It handles planning, long-term goals, and self-control.",
  lambda c: (brain(c, (960, 520), 1.6, lit="front"), label(c, (1450, 280), "Prefrontal cortex", fill="sky", size=52),
             arrow(c, (1400, 330), (1150, 450), "blue"), caption(c, "PLAN FOR LATER")))
s("It's the part of you that knows the essay matters, that the gym is good for you, and that taxes don't file themselves.",
  lambda c: (figure(c, 700, pose="point_up", face="determined", acc={"glasses": True, "tie": "blue"}),
             checklist(c, (1300, 540), ["Essay", "Gym", "Taxes"], title="The plan")))
s("But here's the problem. The prefrontal cortex is slow, effortful, and it gets tired.",
  lambda c: (battery(c, (960, 500), 0.15, 2.2), figure(c, 960, pose="tired", face="tired", s=1.0) if False else None,
             caption(c, "SLOW. EFFORTFUL. GETS TIRED.")))
s("When you're stressed, exhausted, or hungry, it loses a lot of its grip.",
  lambda c: (figure(c, 700, pose="tired", face="tired"), effects(c, "zzz", (800, 380)), clock(c, (1250, 420), 100, 23, 45),
             label(c, (1250, 620), "Stressed + tired + hungry", fill="rose")))
s("And the feelings team is always there, always fast, always offering a shortcut.",
  lambda c: (monster(c, (1250, 540), 1.4, face="smug"), bubble(c, (1300, 150, 1800, 380), "Just one more video...", tail=(1250, 400), size=52),
             figure(c, 600, pose="phone", face="bored", item="phone")))
s("And modern life makes this fight brutally unfair. Your phone is designed by some of the smartest people on the planet to be as easy and rewarding to pick up as possible.",
  lambda c: (phone_big(c, (1250, 520), 1.2, notif=99), figure(c, 620, pose="phone", face="love", item="phone"), effects(c, "sparkles", (1450, 250))))
s("Every swipe might bring something new. A message, a like, a funny video. Psychologists call this a variable reward, the same principle that makes slot machines so hard to walk away from.",
  lambda c: (slot_machine(c, (700, 520)), arrow(c, (950, 520), (1150, 520), "ink"), phone_big(c, (1400, 520), 0.9, notif=7),
             caption(c, "VARIABLE REWARDS")))
s("Compared to that, a spreadsheet doesn't stand a chance.",
  lambda c: (sticky(c, (700, 480), "Spreadsheet.xlsx", "lightgray", size=56, w=420, h=240), vs(c, (1000, 480)),
             phone_big(c, (1300, 500), 0.8, notif=42)))
s("This is also why procrastination feels so irrational from the inside. You genuinely want to do the task. But wanting isn't the same as feeling like it.",
  lambda c: (figure(c, 960, pose="shrug", face="worried", s=1.4), label(c, (520, 430), "I WANT to", fill="mint", size=58),
             label(c, (1400, 430), "I don't FEEL like it", fill="rose", size=58)))
s("And in the moment, feelings usually win.",
  lambda c: (rope_scene(c, winner="left")), motion="punch")

# =====================================================================
V.chapter("3. Future you is a stranger")
# =====================================================================
s("Part three. Your future self is a stranger.",
  lambda c: section_card(c, 3, "Future you is a stranger", "The strangest finding in this video", color="lilac"), motion="in", pause=0.6)
V.mark("short2_start")
s("When you put something off, who exactly do you think is going to deal with it?",
  lambda c: (figure(c, 760, pose="think", face="thinking"), bubble(c, (1000, 200, 1600, 480), "Someone will do it...", tail=(860, 560), kind="thought", size=56)))
s("Future you. Tomorrow-you. Monday-you. That person, we assume, will be more motivated, more organized, and full of energy.",
  lambda c: (figure(c, 1150, pose="cheer", face="excited", acc="crown", **FUT), effects(c, "sparkles", (1400, 330), 1.4),
             label(c, (1150, 260), "Monday Me", fill="sky", size=56), figure(c, 560, pose="sit_slump", face="content") if False else
             figure(c, 560, pose="relaxed", face="smug")))
s("Here's what's fascinating. In a brain-imaging study, psychologist Hal Hershfield and his colleagues asked people to think about themselves now, themselves ten years from now, and other people.",
  lambda c: (figure(c, 640, pose="present", face="happy", acc={"glasses": True}), brain_scan(c, 1250),
             caption(c, "BRAIN-IMAGING STUDY")))
s("When people thought about their future selves, their brain activity looked less like thinking about themselves, and more like thinking about a stranger.",
  lambda c: (figure(c, 560, pose="stand", face="neutral"), label(c, (560, 360), "Me", fill="white"),
             figure(c, 960, pose="stand", face="neutral", **FUT), label(c, (960, 360), "Future me", fill="sky"),
             figure(c, 1360, pose="stand", face="neutral", acc="tophat", facing=-1), label(c, (1360, 330), "A stranger", fill="lightgray"),
             arrow(c, (1050, 460), (1260, 460), "red", curve=-0.3), effects(c, "exclaim", (1160, 360), 0.7)))
s("Think about what that means. When you procrastinate, you're basically handing your problems to someone else. Someone you don't feel very connected to.",
  lambda c: (figure(c, 620, pose="hold", face="smug", item="paper"), arrow(c, (760, 560), (1100, 560), "ink"),
             figure(c, 1300, pose="stand", face="shocked", facing=-1, **FUT), caption(c, "\"HERE, YOU DEAL WITH IT\"")))
s("And it's easy to dump work on a stranger.",
  lambda c: (figure(c, 1300, pose="tired", face="stressed", facing=-1, **FUT), paper_pile(c, 1300), figure(c, 560, pose="wave", face="happy")))
V.mark("short2_end")
s("In other studies, Hershfield showed people realistic, age-progressed images of their own faces. After seeing their older selves, people chose to put more money into retirement savings.",
  lambda c: (mirror(c, (700, 480), 1.2), figure(c, 700, GROUND - 260, s=0.7, pose="stand", face="happy", acc={"glasses": True}, **FUT, shadow=False),
             money_stack(c, (1300, 700), 1.6, 5), arrow(c, (950, 480), (1150, 560), "green"), caption(c, "MEET YOUR OLDER SELF")))
s("When future you feels real and close, you treat them better.",
  lambda c: (figure(c, 760, pose="wave", face="happy"), figure(c, 1160, pose="wave", face="happy", facing=-1, **FUT),
             effects(c, "hearts", (960, 380))))
s("Which means one of the best weapons against procrastination is simply making your future self feel more vivid. We'll come back to that.",
  lambda c: (sticky(c, (960, 480), "Make future you feel REAL", "mint", size=60, w=620, h=300)))

# =====================================================================
V.chapter("4. The procrastination equation")
# =====================================================================
s("Part four. The procrastination equation.",
  lambda c: section_card(c, 4, "The procrastination equation", "Yes, there's actual math", color="mint"), motion="in", pause=0.6)
s("Psychologist Piers Steel reviewed hundreds of studies on procrastination and summed up what drives it in a single formula.",
  lambda c: (books(c, 600, GROUND, 1.8, ("red", "blue", "green", "orange", "purple", "teal")), books(c, 760, GROUND, 1.4),
             figure(c, 1200, pose="present", face="happy", acc={"glasses": True})))
s("It's called Temporal Motivation Theory. Don't worry, it's simpler than it sounds.",
  lambda c: (bigtext(c, "TEMPORAL MOTIVATION THEORY", 420, 90), figure(c, 960, GROUND, s=1.0, pose="shrug", face="happy")))
s("Your motivation to do a task equals how confident you are that you'll succeed, times how much you value the reward, divided by your impulsiveness times the delay before you get the reward.",
  lambda c: equation(c))
s("Let's break that down. On top: expectancy and value. If you believe you can do it, and the reward matters to you, motivation goes up.",
  lambda c: (equation(c, hl="top"), figure(c, 1600, pose="cheer", face="excited", s=1.0)))
s("On the bottom: impulsiveness and delay. If you're easily distracted, and the reward is far away, motivation drops.",
  lambda c: (equation(c, hl="bottom"), figure(c, 1600, pose="sad", face="sad", s=1.0)))
s("Delay is the sneaky one. A reward in three months barely registers. A reward in three seconds is almost irresistible.",
  lambda c: (calendar(c, (520, 450), 1.4, "90 days", "LATER"), label(c, (520, 660), "Barely felt", fill="lightgray"),
             phone_big(c, (1400, 480), 0.9, notif=3), label(c, (1400, 760), "3 seconds away!", fill="rose")))
s("This is exactly why the night before a deadline, you suddenly become a productivity machine. The delay shrinks to zero, and motivation shoots up.",
  lambda c: (chart(c, (360, 260, 1100, 760), "spike", "red"), label(c, (730, 810), "days until the deadline", fill="white", size=36),
             figure(c, 1450, pose="sit_type", face="determined") if False else max_desk(c, face="determined", x=1380, items=())),
  motion="right")
s("There's another sneaky bias at play here, called the planning fallacy. We consistently underestimate how long things will take, even when we've been wrong many times before.",
  lambda c: (label(c, (560, 380), "My estimate: 2 hours", fill="mint", size=54), label(c, (1360, 380), "Reality: 2 days", fill="rose", size=54),
             figure(c, 960, pose="facepalm", face="guilty"), caption(c, "THE PLANNING FALLACY")))
s("In one well-known study, students predicted when they'd finish their thesis. Their average best guess was about a month away. Fewer than a third actually finished in time.",
  lambda c: (calendar(c, (600, 460), 1.4, "~34 days", "GUESS", header="green"), calendar(c, (1300, 460), 1.4, "~56 days", "REALITY"),
             arrow(c, (760, 460), (1140, 460), "red"), figure(c, 960, GROUND, s=1.0, pose="sad", face="worried", acc="grad")))
s("So 'I've got plenty of time' feels true right up until it suddenly isn't.",
  lambda c: (hourglass(c, (960, 480), 1.6), figure(c, 1400, pose="scared", face="shocked", facing=-1), effects(c, "exclaim", (1400, 330))))
s("It's also why procrastination is so common. Studies suggest that up to eighty to ninety-five percent of college students procrastinate, and around one in five adults are chronic procrastinators.",
  lambda c: (crowd(c, 10, 2), caption(c, "1 IN 5 ADULTS = CHRONIC")))
s("And it's nothing new. Around 2,700 years ago, the Greek poet Hesiod was already warning people not to put off their work until tomorrow and the day after.",
  lambda c: (figure(c, 760, pose="point_up", face="determined", acc="crown"), paper_scroll(c, (1300, 480), "Don't put it off until tomorrow!"),
             caption(c, "~700 BC")))
s("Ancient philosophers even had a word for acting against your own better judgment: akrasia. Humans have been fighting this battle for a very, very long time.",
  lambda c: (bigtext(c, "AKRASIA", 330, 150, "purple"), figure(c, 760, pose="shrug", face="worried", s=1.1), figure(c, 1160, pose="facepalm", face="guilty", s=1.1, acc="crown", facing=-1)),
  speak="Ancient philosophers even had a word for acting against your own better judgment: ah-crazy-ah. Humans have been fighting this battle for a very, very long time.")
s("You're definitely not alone.",
  lambda c: (crowd(c, 5, None, faces=("happy", "laugh", "happy", "content", "happy")), effects(c, "hearts", (960, 300))))
s("The good news is that the equation also tells us exactly what to fix. Increase confidence. Increase value. Reduce impulsiveness. Shrink the delay.",
  lambda c: (checklist(c, (760, 540), ["More confidence", "More value", "Less impulsiveness", "Shorter delay"], checks=["v"] * 4, title="The fix"),
             figure(c, 1400, pose="point", face="happy", facing=-1)))

# =====================================================================
V.chapter("5. What triggers it")
# =====================================================================
s("Part five. The seven triggers.",
  lambda c: section_card(c, 5, "The 7 triggers", "Which tasks we avoid the most", color="peach"), motion="in", pause=0.6)
s("Not every task makes us procrastinate. According to Pychyl, there are seven characteristics that make a task much more likely to be avoided.",
  lambda c: (figure(c, 960, pose="present", face="happy", s=1.4), number_badge(c, (1450, 400), 7, 110)),
  speak="Not every task makes us procrastinate. According to Pitchill, there are seven characteristics that make a task much more likely to be avoided.")
TRIG = ["Boring", "Frustrating", "Difficult", "Ambiguous", "Unstructured", "Not rewarding", "No meaning"]
s("We avoid tasks that are boring, frustrating, or difficult.",
  lambda c: triggers(c, 3))
s("We avoid tasks that are ambiguous, where we're not quite sure what we're supposed to do, and tasks that are unstructured, with no clear first step.",
  lambda c: triggers(c, 5))
s("And we avoid tasks that aren't rewarding in themselves, or that lack personal meaning.",
  lambda c: triggers(c, 7))
s("Now think about the task you're avoiding right now. How many boxes does it tick?",
  lambda c: (figure(c, 600, pose="think", face="thinking"), checklist(c, (1250, 540), TRIG[:5], checks=["v", None, "v", "v", "v"], s=0.9)))
s("Probably a lot. Something like 'write the report' is difficult, unclear, and has no obvious starting point. It's practically designed to be avoided.",
  lambda c: (sticky(c, (960, 430), "WRITE THE REPORT", "rose", size=64, w=640, h=280), monster(c, (1500, 700), 0.8),
             figure(c, 420, pose="scared", face="scared")))
s("The fix is often not to try harder, but to change the task itself, so it ticks fewer boxes. We'll get to exactly how in a moment.",
  lambda c: (figure(c, 760, pose="hold", face="happy", item="pencil"), sticky(c, (1300, 330), "Open the doc", "mint", size=48, w=360, h=160),
             sticky(c, (1300, 560), "Write 3 bullet points", "mint", size=48, w=360, h=180)))

# =====================================================================
V.chapter("6. The real cost")
# =====================================================================
s("Part six. The real cost of putting things off.",
  lambda c: section_card(c, 6, "The real cost", "It's more than missed deadlines", color="rose"), motion="in", pause=0.6)
s("You might think procrastination is harmless. After all, the work usually gets done eventually.",
  lambda c: (figure(c, 960, pose="shrug", face="smug", s=1.4), check(c, (1350, 400), 60)))
s("But in a classic study, psychologists Dianne Tice and Roy Baumeister followed college students across a semester.",
  lambda c: (calendar(c, (600, 450), 1.4, "SEPT", "START"), arrow(c, (760, 450), (1160, 450), "ink"), calendar(c, (1320, 450), 1.4, "DEC", "END"),
             figure(c, 960, GROUND, s=1.0, pose="walk", face="happy", acc="grad")))
s("Early on, the procrastinators were actually doing great. Less stress, fewer symptoms of illness. They were enjoying themselves.",
  lambda c: (sun(c, (1500, 260), 70), figure(c, 700, pose="cheer", face="excited", acc="grad"), figure(c, 1100, pose="hold", face="happy", item="pizza", facing=-1),
             caption(c, "EARLY SEMESTER")))
s("But by the end of the semester, everything flipped. They had more stress, more illness, and lower grades than the students who started early.",
  lambda c: (cloud(c, (960, 250), 1.2, "gray", storm=True), figure(c, 700, pose="sad", face="sad", acc="grad"),
             paper_grade(c, (1250, 560), "D-"), caption(c, "END OF SEMESTER", "red")))
s("Procrastination doesn't remove the stress. It just delays it, and usually adds interest.",
  lambda c: (scale_balance(c, (960, 560), 1.2, tilt=14, left="Now: 😌" if False else "Relief", right="Stress+")))
s("Other research by Fuschia Sirois has linked chronic procrastination with higher stress, worse sleep, and even a higher risk of health problems like hypertension and heart disease, partly because procrastinators also tend to delay things like doctor's visits and exercise.",
  lambda c: (heart(c, (600, 500), 220, "red"), effects(c, "lightning", (600, 500), 1.5), calendar(c, (1250, 470), 1.3, "Doctor", "SOMEDAY", header="gray"),
             caption(c, "STRESS. SLEEP. HEALTH.")))
s("There's even a modern version that steals your sleep. Researchers call it bedtime procrastination.",
  lambda c: (sleeper(c, 760, face="tired", zzz=False), clock(c, (1450, 330), 110, 1, 30), phone_big(c, (1450, 660), 0.55, notif=5),
             caption(c, "BEDTIME PROCRASTINATION")))
s("You're exhausted, you know you should sleep, but you stay up scrolling anyway, because it's the only time of the day that feels like yours.",
  lambda c: (figure(c, 760, pose="phone", face="tired", item="phone"), moon(c, (1350, 300)), effects(c, "dots", (1100, 520))))
s("And of course, tomorrow you're more tired, your prefrontal cortex is weaker, and the whole cycle gets even easier to repeat.",
  lambda c: (arrow(c, (560, 420), (1360, 420), "red", curve=0.25), arrow(c, (1360, 640), (560, 640), "red", curve=0.25),
             label(c, (560, 530), "Less sleep", fill="lilac", size=54), label(c, (1360, 530), "More procrastination", fill="rose", size=54),
             caption(c, "THE TIRED LOOP")))
s("And then there's the emotional cost. The guilt. That constant background hum of 'I should be doing something.'",
  lambda c: (couch(c, 960), figure(c, 900, GROUND - 60, pose="sit_phone", face="guilty", item="phone", shadow=False),
             bubble(c, (1150, 160, 1750, 400), "I should be working...", tail=(1000, 450), kind="thought", size=52)))
s("Even your free time stops feeling free. You're not really resting. You're just hiding.",
  lambda c: (figure(c, 960, pose="sad", face="worried", s=1.4), monster(c, (1450, 520), 0.9, face="smug"),
             caption(c, "NOT RESTING. HIDING.")))
s("Which brings us to the most surprising part. How do you actually break the cycle?",
  lambda c: (figure(c, 960, pose="point_up", face="determined", s=1.5), bulb(c, (1400, 320), 1.0)))

# =====================================================================
V.chapter("7. How to actually stop")
# =====================================================================
s("Part seven. Seven strategies that actually work.",
  lambda c: section_card(c, 7, "How to actually stop", "7 strategies backed by research", color="yellow"), motion="in", pause=0.6)

# ---- 1 forgiveness
V.mark("short3_start")
s("Strategy number one. Forgive yourself. Seriously.",
  lambda c: (number_badge(c, (300, 220), 1, 90), bigtext(c, "FORGIVE YOURSELF", 220, 100),
             figure(c, 960, pose="stand", face="content", s=1.5), heart(c, (960, 430), 90, "pink")))
s("It sounds too soft to work. Most of us think we need to be hard on ourselves to get moving.",
  lambda c: (figure(c, 700, pose="point", face="angry", acc="cap"), figure(c, 1200, pose="sad", face="sad", facing=-1),
             bubble(c, (300, 160, 900, 380), "You're so lazy!", tail=(680, 480), size=60)))
s("But in a study at Carleton University, researchers tracked students before two midterm exams.",
  lambda c: (calendar(c, (700, 450), 1.4, "EXAM 1"), calendar(c, (1250, 450), 1.4, "EXAM 2", header="blue"),
             figure(c, 960, GROUND, s=1.0, pose="hold", face="worried", item="book", acc="grad")))
s("The students who had forgiven themselves for procrastinating on the first exam procrastinated less when studying for the second one.",
  lambda c: (figure(c, 700, pose="cheer", face="happy", acc="grad"), heart(c, (700, 300), 70, "pink"),
             chart(c, (1000, 300, 1600, 760), bars=[(9, "red"), (5, "green")]), label(c, (1150, 800), "Before", size=36), label(c, (1450, 800), "After", size=36)))
s("Why? Because guilt and shame are negative emotions, and negative emotions are exactly what we try to escape by procrastinating.",
  lambda c: (cloud(c, (960, 300), 1.2, "gray", rain=True), figure(c, 960, pose="run", face="scared", facing=-1), caption(c, "GUILT = MORE AVOIDANCE")))
s("Beating yourself up just feeds the loop. Self-compassion breaks it.",
  lambda c: (figure(c, 760, pose="wave", face="happy"), bubble(c, (950, 220, 1650, 460), "OK, that happened. Let's try again.", tail=(820, 540), size=52)))
V.mark("short3_end")

# ---- 2 shrink
s("Strategy number two. Shrink the first step until it's almost embarrassing.",
  lambda c: (number_badge(c, (300, 220), 2, 90), bigtext(c, "SHRINK THE FIRST STEP", 220, 95),
             stairs(c, 600, steps=5), figure(c, 660, GROUND - 70, pose="walk", face="happy")))
s("Remember, unstructured and ambiguous tasks are procrastination magnets. So don't put 'write the essay' on your list.",
  lambda c: (sticky(c, (960, 480), "Write the essay", "rose", size=64, w=560, h=260), xmark(c, (960, 480), 150)))
s("Put 'open the document and write one bad sentence.'",
  lambda c: (sticky(c, (960, 480), "Open the doc + write ONE bad sentence", "mint", size=58, w=640, h=300), check(c, (1400, 330), 60)))
s("The goal isn't to finish. The goal is to start, because starting is where most of the emotional resistance lives.",
  lambda c: (mountain(c, 1350), figure(c, 520, pose="walk", face="determined"), label(c, (520, 330), "Hardest part: step 1", fill="yellow")))
s("Once you're moving, things almost always feel easier than you expected. Most of the dread lives in the anticipation, not in the work itself.",
  lambda c: (monster(c, (560, 540), 1.5), arrow(c, (820, 540), (1150, 540), "ink"), monster(c, (1400, 640), 0.45, face="sad"),
             caption(c, "THE DREAD SHRINKS")))
s("A popular version of this is the five-minute rule. Tell yourself you'll work for just five minutes. You're allowed to stop after that.",
  lambda c: (clock(c, (650, 470), 160, 12, 5), max_desk(c, face="happy", x=1150, items=())))
s("Usually, you won't want to.",
  lambda c: (max_desk(c, face="excited", x=760), effects(c, "sparkles", (1250, 300), 1.3)))

# ---- 3 if-then
s("Strategy number three. Use if-then plans.",
  lambda c: (number_badge(c, (300, 220), 3, 90), bigtext(c, "IF-THEN PLANS", 220, 100),
             signpost(c, 960, left="IF...", right="THEN...")))
s("Psychologist Peter Gollwitzer calls these implementation intentions. Instead of a vague goal like 'I'll study more,' you decide exactly when, where, and how.",
  lambda c: (sticky(c, (600, 480), "I'll study more", "lightgray", size=56, w=440, h=220), xmark(c, (600, 480), 90),
             sticky(c, (1300, 480), "IF it's 7 PM, THEN I sit at my desk and open chapter 3", "mint", size=48, w=600, h=320)))
s("If it's 7 PM, then I sit at my desk and open chapter three. If I finish lunch, then I answer that one email.",
  lambda c: (clock(c, (500, 420), 120, 7, 0), arrow(c, (660, 420), (900, 420), "ink"), max_desk(c, face="determined", x=1250, items=("books",))))
s("A large analysis of 94 studies found that if-then plans had a medium to large effect on actually reaching goals.",
  lambda c: (chart(c, (500, 260, 1420, 780), bars=[(4, "gray"), (8, "green")]), label(c, (730, 820), "Vague goal", size=38),
             label(c, (1190, 820), "If-then plan", size=38), caption(c, "94 STUDIES")))
s("They work even better for your obstacles. If I feel the urge to check my phone, then I put it in a drawer and take one deep breath. You're planning for the moment the monster shows up.",
  lambda c: (figure(c, 620, pose="stop", face="determined"), monster(c, (1100, 560), 0.9, face="sad"), arrow(c, (1260, 520), (1450, 620), "ink"),
             desk(c, 1550, laptop=False), phone_big(c, (1550, 640), 0.3)))
s("They work because they take the decision out of the moment. When 7 PM arrives, you're not negotiating with yourself. You've already decided.",
  lambda c: (figure(c, 760, pose="stop", face="determined"), monster(c, (1300, 560), 1.0, face="sad"),
             bubble(c, (400, 150, 1000, 360), "Already decided.", tail=(760, 440), size=60)))

# ---- 4 friction
s("Strategy number four. Make distractions harder, and work easier.",
  lambda c: (number_badge(c, (300, 220), 4, 90), bigtext(c, "ADD FRICTION", 220, 100),
             phone_big(c, (700, 560), 0.9, notif=12), lock(c, (1250, 600), 1.5)))
s("Your brain is lazy in a very specific way. It takes the path of least resistance.",
  lambda c: (signpost(c, 960, left="Hard way", right="Easy way"), figure(c, 1350, pose="walk", face="happy")))
s("So put your phone in another room. Log out of the apps that eat your evenings. Use a website blocker during work hours.",
  lambda c: (door(c, 1350), phone_big(c, (1350, 300), 0.4), arrow(c, (900, 400), (1220, 330), "red", curve=-0.2),
             figure(c, 700, pose="point", face="determined")))
s("And do the opposite for the work. Leave the book open on your desk. Lay out your gym clothes the night before.",
  lambda c: (desk(c, 650, laptop=False, items=("books",)), draw_item(c, "book", (600, 690), 2.0, 1),
             figure(c, 1300, pose="hold", face="happy", item="dumbbell"), effects(c, "sparkles", (1500, 350))))
s("Some people even keep a separate 'work only' spot. A specific desk, a library, a coffee shop. Over time, your brain starts linking that place with focus.",
  lambda c: (desk(c, 1150, items=("coffee", "books")), chair(c, 940), figure(c, 950, pose="sit_type", face="determined"),
             label(c, (1150, 300), "Work zone", fill="yellow", size=56)))
s("Even twenty seconds of extra effort can be enough to tip the balance.",
  lambda c: (scale_balance(c, (960, 560), 1.2, tilt=-12, left="Work", right="Phone"), caption(c, "+20 SECONDS")))

# ---- 5 temptation bundling
s("Strategy number five. Bundle the boring with the fun.",
  lambda c: (number_badge(c, (300, 220), 5, 90), bigtext(c, "TEMPTATION BUNDLING", 220, 95),
             gift(c, (1250, 560), 1.2), figure(c, 700, pose="hold", face="excited", item="dumbbell")))
s("Behavioral scientist Katy Milkman tested something she calls temptation bundling.",
  lambda c: (figure(c, 960, pose="present", face="happy", acc={"long_hair": "brown", "glasses": True}), effects(c, "sparkles", (1250, 400)), caption(c, "TEMPTATION BUNDLING")))
s("In her study, people could only listen to addictive audiobooks they loved while at the gym. They ended up going to the gym significantly more often.",
  lambda c: (figure(c, 760, pose="run", face="excited", acc="headphones"), effects(c, "notes", (900, 330)),
             effects(c, "motion", (650, 600)), chart(c, (1150, 320, 1650, 760), "up", "green")))
s("The idea is simple. Pair something you should do with something you want to do. Your favorite podcast only while cleaning. Your favorite coffee only while working on that project.",
  lambda c: (label(c, (560, 400), "Should do", fill="lightgray", size=56), effects(c, "dots", (960, 400)),
             label(c, (1360, 400), "Want to do", fill="mint", size=56), figure(c, 960, pose="hold", face="happy", item="coffee")))

# ---- 6 future self
s("Strategy number six. Make future you feel real.",
  lambda c: (number_badge(c, (300, 220), 6, 90), bigtext(c, "MEET FUTURE YOU", 220, 100),
             figure(c, 760, pose="wave", face="happy"), figure(c, 1160, pose="wave", face="happy", facing=-1, **FUT)))
s("Remember the stranger problem? You can fight it directly.",
  lambda c: (figure(c, 960, pose="stand", face="neutral", s=1.3, **FUT), effects(c, "question", (1150, 380))))
s("Before you put something off, picture tomorrow morning in detail. Not the vague future. The real one. You, waking up, remembering the task you didn't do.",
  lambda c: (sleeper(c, 760, face="worried", zzz=False), alarm(c, (1450, 380), 90, 7, 0), effects(c, "exclaim", (1450, 230))))
s("Some people write a short letter to their future self. Others just ask one simple question.",
  lambda c: (figure(c, 760, pose="hold", face="happy", item="paper"), label(c, (1250, 400), "Dear Future Me...", fill="cream", size=56)))
s("Will future me thank me for this, or be annoyed with me?",
  lambda c: (figure(c, 620, pose="cheer", face="excited", **FUT), figure(c, 1300, pose="hips", face="angry", facing=-1, **FUT),
             vs(c, (960, 500))))
s("That small shift turns 'someone else's problem' back into your problem. And you're much kinder to yourself than to a stranger.",
  lambda c: (figure(c, 760, pose="hold", face="happy", item="gift" if False else "heart"), figure(c, 1160, pose="cheer", face="love", facing=-1, **FUT)))

# ---- 7 deadlines & timeboxing
s("Strategy number seven. Create your own deadlines, and work in short bursts.",
  lambda c: (number_badge(c, (300, 220), 7, 90), bigtext(c, "MINI DEADLINES", 220, 100),
             tomato_timer(c, (960, 560), 1.4)))
s("In one experiment, Dan Ariely and Klaus Wertenbroch gave students proofreading tasks with different deadline setups.",
  lambda c: (figure(c, 560, pose="present", face="happy", acc={"glasses": True}), paper_pile(c, 1250), caption(c, "THE DEADLINE EXPERIMENT")))
s("Those with one single final deadline did the worst. Those with evenly spaced deadlines did the best.",
  lambda c: (timeline_bar(c, 360, [1.0], "red", "One final deadline"), timeline_bar(c, 640, [0.25, 0.5, 0.75, 1.0], "green", "Evenly spaced deadlines"),
             caption(c, "SPACED DEADLINES WIN")))
s("Since the delay in our equation kills motivation, mini-deadlines bring the reward closer.",
  lambda c: (equation(c, hl="delay"),))
s("Pair that with something like the Pomodoro technique: twenty-five minutes of focused work, then a five-minute break.",
  lambda c: (tomato_timer(c, (650, 520), 1.6), arrow(c, (900, 520), (1150, 520), "ink"), coffee_break(c, 1400)))
s("A fixed burst is far less intimidating than an open-ended afternoon of 'working on it.'",
  lambda c: (sticky(c, (620, 480), "25 min", "mint", size=80, w=360, h=240), sticky(c, (1300, 480), "All afternoon?!", "rose", size=64, w=420, h=240),
             vs(c, (960, 480))))

# =====================================================================
s("And here's a bonus one. Reconnect the task to something you actually care about.",
  lambda c: (bigtext(c, "BONUS: FIND THE WHY", 220, 95), heart(c, (960, 560), 200, "red"), effects(c, "sparkles", (1200, 420), 1.4)))
s("Remember, tasks with no personal meaning are procrastination magnets. 'Do the tax form' is boring. 'Do the tax form so I can stop worrying about it and enjoy my weekend' is a reason.",
  lambda c: (sticky(c, (600, 480), "Do the tax form", "lightgray", size=56, w=420, h=240), arrow(c, (840, 480), (1060, 480), "ink"),
             sticky(c, (1330, 480), "...so I can enjoy my weekend, guilt-free", "mint", size=50, w=480, h=300)))
s("You don't need to love the task. You just need to see the line between the task and something you love.",
  lambda c: (figure(c, 560, pose="hold", face="neutral", item="paper"), c.stroke([(700, 560), (1220, 560)], 8, "red"),
             figure(c, 1360, pose="cheer", face="excited", facing=-1), sun(c, (1360, 260), 60)))
s("Before we wrap up, let's bust one last myth. A lot of people say, 'But I work better under pressure.'",
  lambda c: (figure(c, 760, pose="hips", face="smug", acc="cap"), bubble(c, (860, 200, 1560, 440), "I work better under pressure!", tail=(860, 540), size=58),
             caption(c, "MYTH?")))
s("Research mostly disagrees. Across many studies, procrastination is linked to slightly worse performance, not better.",
  lambda c: (chart(c, (460, 260, 1460, 780), "down", "red"), caption(c, "MOSTLY... NO")))
s("Pressure makes you feel productive because you're finally working. But you lose the time you'd normally use to rethink, revise, and catch your mistakes.",
  lambda c: (max_desk(c, face="stressed", x=700, items=("papers",)), clock(c, (1450, 380), 110, 11, 55), label(c, (1450, 620), "No time to check", fill="rose")))
V.chapter("Recap & final thoughts")
# =====================================================================
s("Let's recap.",
  lambda c: (figure(c, 960, pose="present", face="happy", s=1.4), caption(c, "RECAP")), pause=0.5)
s("Procrastination isn't laziness. It's your brain trying to escape a bad feeling.",
  lambda c: (figure(c, 620, pose="run", face="scared", facing=-1), cloud(c, (1250, 400), 1.0, "gray", rain=True)))
s("The fast, feelings part of your brain wins against the slow, planning part, especially when you're tired and the reward is far away.",
  lambda c: (rope_scene(c, winner="left")))
s("And you treat your future self like a stranger, so dumping work on them feels oddly okay.",
  lambda c: (figure(c, 620, pose="hold", face="smug", item="paper"), figure(c, 1300, pose="stand", face="shocked", facing=-1, **FUT)))
s("To fight back: forgive yourself, shrink the first step, make if-then plans, add friction to distractions, bundle tasks with treats, make future you feel real, and set mini deadlines.",
  lambda c: (checklist(c, (960, 560), ["Forgive yourself", "Shrink step one", "If-then plans", "Add friction", "Bundle with treats",
                                       "Meet future you", "Mini deadlines"], checks=["v"] * 7, s=0.85)))
s("One important note. If procrastination is seriously affecting your life, and it comes with constant low mood, anxiety, or trouble focusing on almost everything, it can be linked to things like depression, anxiety, or ADHD. Talking to a doctor or therapist is a sign of strength, not weakness.",
  lambda c: (figure(c, 700, pose="sad", face="worried"), figure(c, 1200, pose="present", face="happy", facing=-1, acc={"glasses": True, "tie": "teal"}),
             heart(c, (960, 330), 80, "pink"), caption(c, "YOU DON'T HAVE TO DO IT ALONE")))
s("And finally, here's a challenge. Pick the one task you've been avoiding the longest. Right after this video, give it just five minutes.",
  lambda c: (figure(c, 760, pose="point", face="determined"), clock(c, (1300, 480), 140, 12, 5), caption(c, "5-MINUTE CHALLENGE", bg="yellow")))
s("Tell me in the comments what it is. Writing it down makes it real, and future you will thank you.",
  lambda c: (comment_box(c), figure(c, 1500, pose="wave", face="happy", facing=-1, **FUT)))
s("If you found this useful, subscribe for more videos on why your brain does the strange things it does. See you in the next one.",
  lambda c: (figure(c, 960, pose="wave", face="excited", s=1.5), subscribe_btn(c, (960, 220))), pause=1.2)


# =====================================================================
#  Script-specific composite drawings
# =====================================================================
def paper_monster(c, x):
    sticky(c, (x, 420), "THE TASK", "rose", size=60, w=380, h=260)
    for sx in (-1, 1):
        c.circle((x + sx * 70, 380), 24, fill="white", outline=INK, w=4)
        c.circle((x + sx * 70 - 8, 384), 10, fill=INK, outline=None)
    c.stroke([(x - 40, 480), (x, 460), (x + 40, 480)], 6, INK)
    for sx in (-1, 1):
        c.stroke([(x + sx * 80, 550), (x + sx * 100, GROUND)], 7, INK)


def rope_scene(c, winner=None):
    c.stroke([(260, 640), (1660, 640)], 10, "brown")
    off = -90 if winner == "left" else 0
    monster(c, (300 + off, 600), 1.0, fill="red", face="smug" if winner == "left" else "happy")
    label(c, (300 + off, 330), "Feel good NOW", fill="rose", size=46)
    figure(c, 1560 + off, pose="push", face="frustrated" if winner == "left" else "determined", facing=-1,
           acc={"glasses": True, "tie": "blue"})
    label(c, (1560 + off, 330), "Plan for LATER", fill="sky", size=46)
    c.stroke([(960 + off, 600), (960 + off, 690)], 8, "red")
    if winner:
        effects(c, "motion", (1200, 640))


def paper_scroll(c, xy, text):
    x, y = xy
    c.rect((x - 260, y - 200, x + 260, y + 200), fill="cream", outline=INK, w=6, r=10)
    for sy in (-1, 1):
        c.rect((x - 290, y + sy * 200 - 22, x + 290, y + sy * 200 + 22), fill="peach", outline=INK, w=5, r=22)
    c.text((x, y), text, 56, "hand", maxw=440)


def moon(c, xy, r=80):
    x, y = xy
    c.circle((x, y), r, fill="yellow", outline=INK, w=5)
    c.circle((x + r * 0.45, y - r * 0.25), r * 0.85, fill="paper", outline=None)
    star(c, (x - 160, y + 40), 22)
    star(c, (x + 140, y + 120), 16)


def shield(c, xy):
    x, y = xy
    c.poly([(x - 150, y - 160), (x + 150, y - 160), (x + 150, y), (x, y + 170), (x - 150, y)], fill=(170, 200, 240), outline=INK, w=7)
    c.text((x, y - 20), "LATER", 64, "bold", c="white", stroke=5, stroke_c=INK)


def slot_machine(c, xy):
    x, y = xy
    c.rect((x - 190, y - 220, x + 190, y + 220), fill="red", outline=INK, w=6, r=24)
    c.rect((x - 150, y - 140, x + 150, y + 10), fill="white", outline=INK, w=5, r=10)
    for i, sym in enumerate(("7", "7", "?")):
        c.text((x - 100 + i * 100, y - 65), sym, 90, "bold", c="orange" if sym == "?" else "red")
    c.stroke([(x + 190, y - 60), (x + 250, y - 60), (x + 250, y - 200)], 10, INK)
    c.circle((x + 250, y - 215), 26, fill="yellow", outline=INK, w=5)
    c.rect((x - 110, y + 70, x + 110, y + 150), fill=INK, outline=INK, w=4, r=8)


def brain_scan(c, x):
    c.rect((x - 260, 260, x + 260, 760), fill=INK, outline=INK, w=5, r=30)
    c.ellipse((x - 180, 330, x + 180, 690), fill=(40, 60, 110), outline=(120, 190, 250), w=5)
    brain(c, (x, 500), 0.8, fill=(120, 190, 250))
    c.circle((x + 50, 450), 30, fill="yellow", outline=None)


def paper_pile(c, x):
    for i in range(6):
        c.rect((x - 110 + (i % 2) * 14, GROUND - 40 - i * 30, x + 110 + (i % 2) * 14, GROUND - 10 - i * 30), fill="white", outline=INK, w=4, r=3)


def equation(c, hl=None):
    top_c = "yellow" if hl == "top" else "white"
    bot_c = "yellow" if hl == "bottom" else "white"
    c.text((330, 540), "Motivation", 80, "bold")
    c.text((600, 540), "=", 90, "bold")
    label(c, (980, 420), "Expectancy × Value", size=62, fill=top_c)
    c.stroke([(680, 540), (1290, 540)], 8, INK)
    if hl == "delay":
        label(c, (980, 660), "Impulsiveness × ", size=62, fill="white")
        label(c, (1240, 660), "Delay", size=62, fill="yellow")
        arrow(c, (1240, 860), (1240, 730), "red")
        c.text((1240, 900), "make it smaller!", 44, "hand", c="red")
    else:
        label(c, (980, 660), "Impulsiveness × Delay", size=62, fill=bot_c)
    if hl is None:
        caption(c, "TEMPORAL MOTIVATION THEORY", size=64)


def triggers(c, n):
    caption(c, "THE 7 TRIGGERS")
    cols = ["peach", "rose", "lilac", "sky", "mint", "cream", "lightgray"]
    for i, t in enumerate(TRIG):
        x = 300 + (i % 4) * 440
        y = 340 + (i // 4) * 300
        if i < n:
            sticky(c, (x + (220 if i >= 4 else 0), y), t, cols[i], size=54, w=360, h=200)
        else:
            c.rect((x + (220 if i >= 4 else 0) - 180, y - 100, x + (220 if i >= 4 else 0) + 180, y + 100), fill=None, outline="lightgray", w=4, r=6)
    figure(c, 1700, pose="point", face="thinking", s=0.9, facing=-1) if n < 7 else None


def crowd(c, n, highlight=2, faces=None):
    xs = [180 + i * (1560 / max(1, n - 1)) for i in range(n)]
    for i, x in enumerate(xs):
        f = faces[i % len(faces)] if faces else ("guilty" if i == highlight or (highlight and i % 5 == highlight) else "worried")
        ink = "red" if (highlight is not None and i % 5 == highlight) else INK
        figure(c, x, GROUND, s=0.95 if n > 6 else 1.2, pose="phone" if (faces is None and i % 2) else "stand", face=f,
               item="phone" if (faces is None and i % 2) else None, ink=ink,
               acc=[None, "cap", {"long_hair": "orange"}, "glasses", {"bun": True}][i % 5])


def paper_grade(c, xy, grade):
    x, y = xy
    c.rect((x - 150, y - 200, x + 150, y + 200), fill="white", outline=INK, w=5, r=6)
    for i in range(6):
        c.stroke([(x - 110, y - 120 + i * 50), (x + 110, y - 120 + i * 50)], 3, "lightgray")
    c.circle((x + 60, y - 100), 80, fill=None, outline="red", w=7)
    c.text((x + 60, y - 100), grade, 90, "bold", c="red")


def timeline_bar(c, y, marks, color, text):
    c.stroke([(300, y), (1620, y)], 8, INK)
    for m in marks:
        xx = 300 + 1320 * m
        c.circle((xx, y), 26, fill=color, outline=INK, w=5)
    c.text((960, y + 80), text, 50, "hand")


def coffee_break(c, x):
    figure(c, x, pose="hold", face="content", item="coffee")
    label(c, (x, 330), "5 min break", fill="cream")


def comment_box(c):
    c.rect((200, 300, 1250, 700), fill="white", outline=INK, w=5, r=24)
    c.circle((300, 400), 50, fill="sky", outline=INK, w=4)
    c.text((640, 400), "The task I'm avoiding is...", 52, "hand", align="left") if False else c.text((720, 400), "The task I'm avoiding is...", 52, "hand")
    c.rect((260, 490, 1190, 640), fill="cream", outline=INK, w=3, r=12)
    c.text((725, 565), "_ _ _ _ _ _ _ _ _ _", 60, "hand", c="gray")


def subscribe_btn(c, xy):
    x, y = xy
    c.rect((x - 260, y - 70, x + 260, y + 70), fill="red", outline=INK, w=6, r=24)
    c.text((x, y + 2), "SUBSCRIBE", 80, "bold", c="white")
    draw_item(c, "bulb", (x + 330, y + 60), 1.4, 1)


# =====================================================================
#  Thumbnail
# =====================================================================
def thumb(c):
    c.rect((0, 0, W, H), fill="yellow", outline=None)
    c.circle((1350, 560), 470, fill=(255, 226, 120), outline=None)
    monster(c, (1500, 520), 2.1, face="smug")
    figure(c, 820, 1060, s=2.4, pose="phone", face="guilty", item="phone")
    c.text((470, 230), "WHY YOU", 170, "bold", c="white", stroke=12, stroke_c=INK)
    c.text((470, 420), "CAN'T", 200, "bold", c="red", stroke=12, stroke_c=INK)
    c.text((470, 610), "START", 200, "bold", c="white", stroke=12, stroke_c=INK)


V.thumbnail = thumb

# =====================================================================
#  Shorts (cut from this video)
# =====================================================================
V.short("Procrastination isn't laziness", "short1_start", "short1_end", hook_text="Procrastination is NOT laziness")
V.short("Your brain thinks future you is a stranger", "short2_start", "short2_end", hook_text="Your brain thinks future you is a STRANGER")
V.short("The weird trick that stops procrastination", "short3_start", "short3_end", hook_text="This weird trick stops procrastination")

# =====================================================================
#  Upload metadata
# =====================================================================
V.meta = dict(
    titles=[
        "Why You Procrastinate (It's Not Laziness)",
        "Why Your Brain Keeps Saying \"Later\" — The Psychology of Procrastination",
        "The Real Reason You Can't Start (And 7 Ways to Fix It)",
    ],
    description=(
        "Why do we put things off even when we KNOW it will hurt us later? It's not laziness — "
        "it's your brain trying to escape a bad feeling. In this animated video, we break down the "
        "psychology of procrastination: short-term mood repair, the tug of war between the limbic system "
        "and the prefrontal cortex, why your brain treats future you like a stranger, the procrastination "
        "equation (Temporal Motivation Theory), the 7 triggers, the real cost — and 7 research-backed "
        "strategies to finally stop.\n\n"
        "👉 Your challenge: pick the task you've avoided the longest and give it 5 minutes right after this video. "
        "Tell me in the comments what it is!"
    ),
    sources=[
        "Steel, P. (2007). The nature of procrastination: A meta-analytic and theoretical review. Psychological Bulletin.",
        "Sirois, F. & Pychyl, T. (2013). Procrastination and the priority of short-term mood regulation. Social and Personality Psychology Compass.",
        "Ersner-Hershfield, H. et al. (2009). Saving for the future self: Neural measures of future self-continuity. SCAN.",
        "Hershfield, H. et al. (2011). Increasing saving behavior through age-progressed renderings of the future self. Journal of Marketing Research.",
        "Tice, D. & Baumeister, R. (1997). Longitudinal study of procrastination, performance, stress, and health. Psychological Science.",
        "Sirois, F. (2015). Is procrastination a vulnerability factor for hypertension and cardiovascular disease? Journal of Behavioral Medicine.",
        "Wohl, M., Pychyl, T. & Bennett, S. (2010). I forgive myself, now I can study. Personality and Individual Differences.",
        "Gollwitzer, P. & Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis. Advances in Experimental Social Psychology.",
        "Milkman, K., Minson, J. & Volpp, K. (2014). Holding the Hunger Games hostage at the gym. Management Science.",
        "Ariely, D. & Wertenbroch, K. (2002). Procrastination, deadlines, and performance. Psychological Science.",
    ],
    footer=(
        "This video is for educational purposes and is not medical advice. If procrastination is seriously "
        "affecting your life, consider talking to a doctor or a licensed therapist.\n\n"
        "Narration voice is AI-generated. Script researched and written for this channel; all illustrations are original."
    ),
    hashtags=["#psychology", "#procrastination", "#selfimprovement"],
    tags=["procrastination", "why do i procrastinate", "psychology of procrastination", "how to stop procrastinating",
          "procrastination explained", "productivity", "motivation", "self improvement", "psychology facts",
          "future self", "temporal motivation theory", "animated psychology", "brain", "habits", "focus"],
    settings=[
        "Category: Education",
        "Language: English · Captions: upload the .en.srt file (Subtitles → Upload file → With timing)",
        "Altered or synthetic content: NO (cartoon illustrations, nothing realistic) — but the description discloses the AI voice",
        "Made for kids: NO (target audience is adults / teens; 'kids' setting kills comments & recommendations)",
        "Chapters are in the description (first timestamp 0:00)",
        "End screen (last 20 s): 'Best for viewer' video + Subscribe button",
        "Thumbnail: thumbnail.png (1280x720). Use 'Test & Compare' with an alternative once you have 2-3 videos",
        "Publish time: Tue–Thu, ~14:00–16:00 US Eastern (= 20:00–22:00 Paris)",
    ],
    pinned_comment=(
        "What's the ONE task you've been avoiding the longest? Write it below 👇 and come back to tell us when "
        "you've done your 5 minutes. (Future you says thanks.)"
    ),
)
