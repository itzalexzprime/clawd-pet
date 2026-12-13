"""The table of emotions. Each tuple is a loop; its length divides TICKS."""
from dataclasses import dataclass

TICKS = 8


@dataclass(frozen=True)
class Look:
    eyes: tuple = ("normal",)           # style per step; (left, right) allowed
    step: tuple = (0,)                  # leg frame
    arms: tuple = ((0, 0),)             # (left, right) arm offset
    shake: tuple = (0,)                 # sideways
    bob: tuple = (0, 0, 0, 0, 1, 1, 1, 1)   # negative jumps, positive squashes
    gaze: tuple = ((0, 0),)
    sitting: bool = False
    blush: bool = False
    tint: tuple = ()                    # body colour per step
    extras: tuple = ()                  # (icon, x, y, dx, dy) drifting over 4 steps
    worn: tuple = ()                    # (icon, x, y) that moves with the body


BLINK = ("normal",) * 6 + ("blink", "normal")
HOP = (0, -2, -4, -2, 0, 1, 0, 0)
BOUNCE = (0, -2, 0, -2)
WALK = (1, 0, 2, 0)
KICK = (1, 2)
TREMBLE = (-1, 1)
SWAY = (-2, -1, 0, 1, 2, 1, 0, -1)
FLAIL = ((-6, 2), (2, -6))
TYPING = ((3, 5), (5, 3))
CHEER = ((-6, -6), (-6, -6), (-2, -2), (-2, -2))
RED = (232, 84, 70, 255)
PINK = (228, 106, 84, 255)
ICY = (170, 150, 185, 255)
FROST = (150, 165, 205, 255)

LOOKS = {
    "idle": Look(BLINK),
    "walk": Look(BLINK, step=WALK, bob=(0, 1), arms=((0, 0), (-1, 1), (0, 0), (1, -1))),
    "run": Look(step=KICK, bob=(0, -2), arms=((-3, 2), (2, -3)),
                extras=(("drop", 60, 16, 1, 2), ("puff", 2, 46, -1, -1))),
    "chase": Look(("wide",), step=KICK, bob=(0, -2), arms=((-6, -6), (-4, -4)),
                  extras=(("bang", 60, 10, 0, -1), ("puff", 2, 46, -1, -1))),
    "sit": Look(BLINK, sitting=True, gaze=((0, 0),) * 4 + ((-2, 0),) * 2 + ((2, 0),) * 2),
    "sleep": Look(("closed",), sitting=True, bob=(0, 0, 0, 0, 2, 2, 2, 2),
                  extras=(("zed", 50, 18, 2, -3), ("zed", 56, 12, 2, -3))),
    "sleepy": Look(("half", "half", "blink", "blink"), arms=((0, 0), (-3, -3), (-6, -6), (-7, -7),
                   (-7, -7), (-5, -5), (-2, -2), (0, 0)), extras=(("zed", 54, 12, 1, -2),),
                   worn=()),
    "happy": Look(("joy",), bob=HOP, blush=True, arms=((0, 0), (-2, -2), (-5, -5), (-2, -2))),
    "joy": Look(("squint",), bob=BOUNCE, arms=((-6, -6), (-1, -1)),
                extras=(("star", 4, 16, -1, -2), ("star", 58, 16, 1, -2))),
    "love": Look(("heart",), blush=True, bob=BOUNCE,
                 extras=(("heart", 4, 24, 0, -5), ("heart", 58, 20, 0, -4), ("heart", 30, 12, 0, -3))),
    "excited": Look(("star",), bob=HOP, arms=CHEER, step=KICK,
                    extras=(("star", 4, 14, 0, -3), ("star", 58, 12, 0, -3))),
    "proud": Look(("joy",), arms=((-5, 0), (-6, 0)), extras=(("star", 56, 16, 1, -2),)),
    "cool": Look(bob=(0, 0, 1, 1), arms=((0, -4), (0, -4), (0, -6), (0, -4)), shake=SWAY,
                 extras=(("note", 60, 14, 1, -2),), worn=(("glasses", 11, 7),)),
    "shy": Look(("half", "half", "closed", "half"), blush=True, sitting=True,
                gaze=((-2, 1), (-2, 1), (-1, 1), (-2, 1)), shake=(0, 0, -1, -1),
                extras=(("heart", 58, 26, 0, -2),)),
    "wave": Look(("joy",), arms=((0, -8), (0, -6), (0, -2), (0, -6)), bob=(0, -1)),
    "curious": Look(("wide",), gaze=((-3, 0),) * 4 + ((3, 0),) * 4, shake=(-1,) * 4 + (1,) * 4,
                    extras=(("question", 57, 12, 0, -1),)),
    "thinking": Look(gaze=((2, -2), (2, -2), (-2, -2), (-2, -2)), arms=((0, 0), (0, -2)),
                     extras=(("dot_b", 52, 20, 0, 0), ("dot_b", 56, 15, 1, -1),
                             ("question", 60, 4, 0, -1))),
    "bored": Look(("half",) * 6 + ("blink", "blink"), sitting=True,
                  gaze=((2, 0),) * 4 + ((-2, 0),) * 4, extras=(("puff", 56, 36, 2, 0),)),
    "suspicious": Look(("half",), gaze=((-3, 0), (-3, 0), (0, 0), (0, 0), (3, 0), (3, 0), (0, 0), (0, 0))),
    "sad": Look(("sad",), sitting=True, gaze=((0, 1),), extras=(("tear", 50, 32, 0, 3),)),
    "cry": Look(("sad",), sitting=True, shake=(0, 0, -1, 1),
                extras=(("tear", 20, 33, 0, 4), ("tear", 46, 33, 0, 4), ("drop", 8, 40, -2, 2),
                        ("drop", 56, 40, 2, 2))),
    "angry": Look(("angry",), shake=TREMBLE, tint=(PINK, PINK, RED, RED),
                  extras=(("anger", 57, 14, 0, -1), ("anger", 6, 18, 0, -1))),
    "surprised": Look(("wide",), arms=((-6, -6), (-4, -4)), bob=HOP, extras=(("bang", 60, 12, 0, -2),)),
    "held": Look(BLINK, step=KICK, arms=((2, 2), (3, 3)), shake=SWAY),
    "scared": Look(("wide",), step=KICK, shake=TREMBLE, gaze=((-2, 0),) * 2 + ((2, 0),) * 2,
                   extras=(("drop", 8, 20, 0, 2), ("drop", 57, 18, 0, 2))),
    "panic": Look(("squint",), step=KICK, arms=FLAIL, shake=(-2, 2),
                  extras=(("tear", 18, 32, -3, 2), ("tear", 49, 32, 3, 2), ("bang", 33, 10, 0, -2))),
    "fall": Look(("wide",), arms=((-8, -8), (-6, -6)), step=KICK,
                 extras=(("puff", 8, 14, 0, -3), ("puff", 52, 10, 0, -3))),
    "dizzy": Look(("x",), shake=SWAY, extras=(("star", 14, 12, 8, 1), ("star", 46, 14, -8, -1))),
    "sick": Look(("closed",) * 4 + ("squint",) * 2 + ("closed",) * 2, bob=(0, 0, 0, 0, -3, 1, 0, 0),
                 extras=(("puff", 56, 30, 3, 0), ("drop", 57, 36, 3, 2))),
    "hungry": Look(("sad",), arms=((3, 3), (4, 2), (3, 3), (2, 4)), gaze=((2, -2),) * 4 + ((0, 1),) * 4,
                   extras=(("cookie", 52, 8, 0, 1), ("dot_y", 8, 16, 0, -1))),
    "eat": Look(("joy",), blush=True, bob=(0, 1), arms=((4, 4), (5, 5)),
                extras=(("dot_y", 26, 42, -2, 2), ("dot_y", 40, 42, 2, 2))),
    "code": Look(BLINK, arms=TYPING, gaze=((-1, 2), (0, 2), (1, 2), (0, 2)),
                 extras=(("tag", 2, 18, 0, -3), ("brace", 60, 22, 0, -4)), worn=(("laptop", 12, 23),)),
    "dance": Look(("joy",), step=WALK, shake=(-4, -2, 0, 2, 4, 2, 0, -2), bob=BOUNCE,
                  arms=((-7, 2), (0, 0), (2, -7), (0, 0)),
                  extras=(("note", 4, 18, 1, -3), ("note", 58, 16, -1, -3))),
    "laugh": Look(("squint",), bob=(0, -3), shake=TREMBLE, arms=((2, 2), (-2, -2)), blush=True,
                  extras=(("dot_b", 14, 30, -3, -1), ("dot_b", 52, 30, 3, -1)),
                  worn=(("open", 19, 14),)),
    "wink": Look((("normal", "normal"),) * 2 + (("normal", "joy"),) * 5 + (("normal", "normal"),),
                 arms=((0, 0), (0, -3), (0, -6), (0, -6)), blush=True, extras=(("star", 56, 18, 1, -2),)),
    "confused": Look((("wide", "half"),) * 4 + (("half", "wide"),) * 4, shake=(-2,) * 4 + (2,) * 4,
                     extras=(("question", 6, 12, 0, -1), ("question", 56, 10, 0, -1))),
    "nervous": Look(BLINK, gaze=((-3, 0), (3, 0)), arms=((4, 4), (3, 5)), shake=(0, 0, 1, 1),
                    extras=(("drop", 57, 20, 0, 3), ("drop", 9, 26, 0, 3))),
    "determined": Look(("angry",), arms=((0, -7), (0, -3)), bob=(0, 1),
                       extras=(("star", 58, 14, 1, -2),), worn=(("band", 4, 1), ("knot", 39, 0))),
    "mischief": Look((("half", "half"),) * 4 + (("half", "joy"),) * 4, arms=((-2, 4), (4, -2)),
                     shake=SWAY, gaze=((2, 0),) * 4 + ((-2, 0),) * 4, worn=(("smirk", 20, 15),)),
    "relaxed": Look(("closed",), sitting=True, shake=SWAY, blush=True,
                    extras=(("note", 56, 22, 1, -3), ("note", 4, 26, -1, -3))),
    "cold": Look(("closed",), shake=TREMBLE, tint=(ICY, FROST), arms=((3, 3), (4, 4)),
                 extras=(("snow", 6, 8, 1, 6), ("snow", 30, 4, -1, 4), ("snow", 56, 10, -1, 6))),
    "hot": Look(("half",), tint=(PINK, RED), bob=(0, 0, 1, 1), arms=((3, 3),),
                extras=(("sun", 56, 4, 0, 0), ("drop", 10, 24, 0, 3), ("drop", 55, 28, 0, 3)),
                worn=(("oh", 20, 15),)),
    "party": Look(("joy",), bob=HOP, arms=CHEER, step=WALK,
                  extras=(("dot_r", 6, 6, 1, 5), ("dot_y", 18, 2, -1, 6), ("dot_b", 46, 4, 1, 5),
                          ("dot_e", 58, 8, -1, 6)), worn=(("hat", 17, -8),)),
    "sing": Look(("closed",), shake=SWAY, arms=((-3, 0), (0, -3)),
                 extras=(("note", 8, 24, -2, -4), ("note", 54, 22, 2, -4)),
                 worn=(("open", 19, 14),)),
    "read": Look(BLINK, sitting=True, arms=((5, 5),), gaze=((-3, 2), (-1, 2), (1, 2), (3, 2)),
                 worn=(("book", 12, 19),), extras=(("dot_b", 56, 20, 0, -2),)),
    "game": Look(("normal",) * 5 + ("wide",) * 2 + ("normal",), arms=((4, 5), (5, 4)),
                 shake=(0, 0, 0, 0, -2, 2, -1, 0), worn=(("pad", 14, 19),),
                 extras=(("bang", 60, 14, 0, -2), ("star", 4, 18, -1, -2))),
    "idea": Look(("wide",) * 3 + ("joy",) * 5, arms=((0, 0), (0, -4), (0, -8), (0, -8)), bob=HOP,
                 extras=(("bulb", 31, 8, 0, -1), ("dot_y", 22, 10, -2, -1), ("dot_y", 44, 10, 2, -1))),
    "rage": Look(("angry",), shake=(-2, 2), tint=(RED,), step=KICK, arms=((-4, -4), (3, 3)),
                 extras=(("puff", 8, 16, -2, -3), ("puff", 52, 14, 2, -3), ("anger", 33, 10, 0, -2)),
                 worn=(("open", 19, 14),)),
    "drink": Look(bob=(0, 0, 1, 1, 0, 0, -1, -1), extras=(("puff", 50, 12, 1, -3),)),
    "search": Look(shake=(-3, -2, 0, 2, 3, 2, 0, -2), bob=(0, 1),
                   extras=(("question", 4, 12, 0, -2),)),
}
PROPS = {"drink": "mug", "search": "magnifier"}
NAMES = tuple(LOOKS)
