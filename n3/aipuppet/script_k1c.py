"""AI-art puppet EP.1 — コンビニで困らない！"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "chibi"))
from script_k1b import *
import script_k1b as K
OUT = "ai_k1.mp4"
CHAR_H = {"rio": 820, "mio": 800, "clerk": 900}
FEET = {"out": 1640, "in": 1780}
SUB_Y = 200; SUB_TOP = 1; ICON_XY = (880, 880)
COUNTER = (730, 1330, 1080, 1920)
HAND = ("mio", 110, -330)
SWITCH = "B_door.s+0.8"
TRACKS = {
    "out": {"rio": [("0", -300), ("L1.e+0.2", 470), ("B_door.s", 470), ("B_door.s+0.8", 640)],
            "mio": [("0", -620), ("L2.s", 790), ("B_door.s", 790), ("B_door.s+0.8", 700)]},
    "in": {"rio": [("0", -300), ("B_in.s", -300), ("B_in.s+1.8", 430), ("B_pick.e", 430), ("B_walk.e", 270), ("B_out.s", 270), ("B_out.e", -320)],
           "mio": [("0", -480), ("B_in.s", -480), ("B_in.s+1.9", 200), ("B_pick.e", 200), ("B_walk.e", 560), ("B_out.s", 560), ("B_out.e", -320)],
           "clerk": [("0", 905)]},
}
ITEMS_ANIM = [
    dict(img="bento", scene="in", show=("B_pick.s", "B_bag.s+0.9"),
         kf=[("B_pick.s", ("abs", 110, 1300)), ("B_pick.s+0.8", HAND), ("L7.s+0.1", HAND), ("L7.s+0.8", ("abs", 930, 1300)),
             ("B_micro.s", ("abs", 930, 1300)), ("B_micro.s+0.5", ("abs", 960, 1230)), ("B_micro.s+1.5", ("abs", 960, 1230)), ("B_micro.s+2.0", ("abs", 930, 1300)), ("B_bag.s", ("abs", 930, 1300))]),
    dict(img="bag", scene="in", show=("B_bag.s", "99999"), kf=[("B_bag.s", ("abs", 930, 1300)), ("B_bag.s+1.0", HAND)]),
]
FX = [("B_micro.s+1.55", 0.9, "chin", 960, 1110)]
