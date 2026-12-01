"""Puppet EP.17 — 駅で ICカード！ (Ye 12/1: movie-style, Japanese-real station; run toward camera, face expression + animation focus)."""
import os, wave
import numpy as np
OUT = "puppet_ep17.mp4"
MUSIC = "n3/snd/out/bgm_carefree.mp3"
BG = {"two": ("stn_plat.png", 0), "cu": ("stn_plat.png", 0), "scenes": {"plat": "stn_plat.png", "miss": "stn_miss.png", "next": "stn_next.png", "gate": "stn_gate.png", "mach": "stn_mach.png", "gone": "stn_gone.png", "st": "pp_bg_street_autumn.png", "tr": "pp_bg_train.png"}}
FULL = {"rio": "casual", "mio": "casual"}
FULL_FIT = (314, .25)
SWAY = 0
HOOK = "ဂျပန်မှာ ရထားစီးမယ်ဆိုပြီး<br>IC ကတ်ထဲ ပိုက်ဆံမလောက်ရင်…? 😱"
R, M, S = "rio", "mio", "mio"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
def V(n, who, **k):
    return dict(who=who, v="t17_" + n, gain=G("t17_" + n), **k)
SHOCK = dict(eye=1.35, brow=1, worry=1, sweat=1, smile=0, wavy=1, shake=.5, pale=.3, wide=.8)
SAD = dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, pale=.4, brow=.3)
HAP = dict(happy=1, smile=1, spark=1, bounce=.6, brow=.5, eye=1.15)
G1 = dict(shot="two", bg="gate", fit=(162, .40), pos={"rio": 420, "mio": 930}, staff=True)
EP = [
    # 1 Mio on the phone (train bg)
    dict(V("01", "mio", shot="mio", bg="tr", jp="リオ、[八時二分《はちじにふん》の電車《でんしゃ》]だよ！ 遅《おく》れないでね！", mm="Rio ရေ၊ 8 နာရီ 2 မိနစ် ရထားနော်! မနောက်ကျနဲ့!", ex={M: dict(smile=.9, brow=.5, tilt=-4, eye=1.1)}, pose={M: "phone_ear"})),
    # 2 Rio runs toward the camera down the road
    dict(V("02", "rio", shot="run", bg="st", dur=5.4, stop=3.7, jp="やばい！ 電車《でんしゃ》に、[遅《おく》れる]！", mm="ဒုက္ခပါပဲ! ရထားမမီတော့ဘူး!", sfx="runsteps", sfxv=1, ex={R: dict(mouth=.7)})),
    # 3 gate: tap -> beep, then red flap + buzz
    dict(shot="two", **{k: v for k, v in G1.items() if k != "shot"}, dur=1.3, jp="", mm="IC ကတ်ကို တို့လိုက်တယ်…", sfx="beep", sfxat=.5, ex={R: dict(eye=1.1, brow=.5, smile=.5, nod=3, lookup=.3), M: dict(smile=.3)}, pose={R: "point"}),
    dict(V("03", "rio", **G1, jp="えっ！？ ドアが、閉《し》まった！", mm="ဟင်!? တံခါးကြီး ပိတ်သွားပြီ!", sfx="buzz", ex={R: SHOCK, M: dict(smile=.3)}, quake=.6)),
    dict(V("04", "mio", **G1, jp="[残高《ざんだか》が、足《た》りません]。チャージを、お願《ねが》いします。", mm="လက်ကျန်ငွေ မလောက်ပါဘူး။ ငွေဖြည့်ပေးပါ။", ex={R: dict(eye=1.1, brow=.8, worry=.7, sweat=1, smile=0, nod=2), M: dict(smile=.5, brow=.2, eye=1)}, pose={M: "point"}, pos={"rio": 420, "mio": 930})),
    dict(V("05", "rio", **G1, jp="[チャージは、どこですか]？", mm="ငွေဖြည့်တာလား!? ဘယ်မှာလဲ?", ex={R: dict(eye=1.25, brow=1, worry=.7, sweat=1, smile=0, look=.6, shake=.3), M: dict(smile=.5)})),
    dict(V("06", "mio", **G1, jp="あちらの、[精算機《せいさんき》]です。", mm="ဟိုဘက်က ငွေရှင်းစက်မှာပါ။", ex={R: dict(eye=1.1, worry=.6, sweat=1, smile=0, look=.8), M: dict(smile=.7, brow=.3, tilt=3, look=-.2)}, pose={M: "point"})),
    # 4 charge machine
    dict(V("07", "rio", shot="two", bg="mach", fit=(160, .42), pos={"rio": 440}, nomio=True, jp="えっと……[二千円《にせんえん》]！ お願《ねが》いします！", mm="အင်း… 2,000 ယန်! ကျေးဇူးပြုပြီး!", ex={R: dict(eye=1.15, brow=.8, worry=.5, sweat=1, smile=.2, look=.7)}, end={R: dict(eye=1.2, brow=.5, worry=.1, smile=.6, look=.7)}, pose={R: "point"}, sfx="beep", sfxat=1.6, post=.6)),
    dict(V("08", "rio", shot="two", bg="mach", fit=(160, .42), pos={"rio": 440}, nomio=True, jp="できた！ [急《いそ》ごう]！", mm="ရပြီ! အမြန်သွားမယ်!", ex={R: dict(shut=1, smile=1, spark=1, nod=5, brow=.7, bounce=.8)})),
    # 5 platform: melody, announcement, Rio dashes in
    dict(shot="two", bg="plat", fit=(314, .25), pos={"rio": 430}, nomio=True, notes=True, dur=3.2, jp="", mm="ရထားထွက်မယ့် သီချင်း ♪ (発車メロディ)", sfx="melody", enter={"rio": (-120, 1.2)}, ex={R: dict(eye=1.2, brow=.9, worry=.5, sweat=1, smile=0, mouth=.6, wide=.7, look=.6)}),
    dict(V("09", "mio", shot="two", bg="plat", fit=(314, .25), pos={"rio": 430}, nomio=True, notes=True, jp="ご注意《ちゅうい》ください。[駆《か》け込《こ》み乗車《じょうしゃ》]は、危《あぶ》ないので、おやめください。", mm="သတိပြုပါ။ ရထားပေါ် ပြေးတက်တာ အန္တရာယ်ရှိလို့ မလုပ်ပါနဲ့။", ex={R: dict(eye=1.3, brow=1, worry=.8, sweat=1, smile=0, shake=.4, look=.6)}, sfxv=.9)),
    dict(V("10", "rio", shot="two", bg="plat", fit=(314, .25), pos={"rio": 430}, nomio=True, notes=True, jp="待《ま》って！ 待《ま》って！ 乗《の》ります！", mm="ခဏစောင့်! ခဏစောင့်! စီးမယ်!", ex={R: dict(eye=1.35, brow=1, worry=1, sweat=1, smile=0, shake=.6, wavy=1, mouth=.9)}, pose={R: "wave"}, sfx="doors", sfxat=.8, quake=.3)),
    # 6 missed: train departs with Mio waving in the window
    dict(V("11", "mio", shot="two", bg="miss", fit=(314, .25), pos={"rio": 680}, nomio=True, win=(175, 290, 140, 62, .2), depart=(1.2, 1.9), jp="リオ！ [次《つぎ》の電車《でんしゃ》]で、来《き》てね！", mm="Rio! နောက်ရထားနဲ့ လာခဲ့နော်!", sfx="leave", sfxat=.9, ex={R: dict(eye=.9, brow=.9, worry=1, sweat=1, smile=0, mouth=.4, wide=.5, look=-.6), M: dict(smile=1, brow=.5, eye=1.1, tilt=-4, mouth=.6)}, pose={M: "wave"}, post=1.2)),
    dict(V("12", "rio", shot="two", bg="gone", fit=(314, .25), pos={"rio": 540}, nomio=True, jp="あー……[乗《の》り遅《おく》れた]……。", mm="အာ… ရထားလွတ်သွားပြီ…။", ex={R: dict(SAD, mouth=.3, look=-.5)}, end={R: dict(SAD, droop=1, tilt=5, nod=5, bow=.5)}, post=.5)),
    # 7 reading the board
    dict(V("13", "rio", shot="two", bg="next", fit=(314, .25), pos={"rio": 400}, nomio=True, jp="[次《つぎ》の電車《でんしゃ》は、何分《なんぷん》ですか]……あ、三分後《さんぷんご》！ 早《はや》い！", mm="နောက်ရထား ဘယ်နစ်မိနစ်လဲ… ဟာ၊ ၃ မိနစ်ပဲ! မြန်လိုက်တာ!", ex={R: dict(eye=.95, brow=.4, worry=.5, smile=0, lookup=1, look=.6)}, end={R: dict(eye=1.3, brow=1, worry=0, smile=.9, spark=1, bounce=.6, lookup=1, look=.6)})),
    dict(V("14", "mio", shot="mio", bg="tr", jp="リオ、東京《とうきょう》の電車《でんしゃ》は、すぐ来《く》るよ。[急《いそ》がなくても、大丈夫《だいじょうぶ》]！", mm="Rio ရေ၊ တိုကျိုရထားက မကြာခင်လာတာပဲ။ မလောလည်း ရတယ်!", ex={M: dict(smile=.9, brow=.5, tilt=-4, eye=1.1)}, pose={M: "phone_ear"})),
    dict(V("15", "rio", shot="two", bg="next", fit=(314, .25), pos={"rio": 400}, nomio=True, notes=False, jp="そうか……。[急《いそ》がなくて、いいんだ]。", mm="ဟုတ်သားပဲ… မလောလည်း ရတာပဲနော်။", ex={R: dict(SAD, droop=.5, worry=.4, eye=.9, mouth=.2)}, end={R: dict(eye=1.1, brow=.3, smile=.7, blush=.3, droop=0, tilt=-3)}, post=.3)),
    dict(V("16", "rio", shot="two", bg="next", fit=(314, .25), pos={"rio": 400}, nomio=True, jp="でも、[駆《か》け込《こ》み乗車《じょうしゃ》]は、もうしません！", mm="ဒါပေမဲ့ ရထားပေါ် ပြေးတက်တာတော့ နောက်ထပ် မလုပ်တော့ဘူး!", ex={R: dict(shut=1, smile=1, nod=5, brow=.7)}, pose={R: "thumb"})),
    dict(shot="two", bg="next", fit=(314, .25), pos={"rio": 400}, nomio=True, dur=3.0, jp="", mm="ရထားလာပြီ! 🚃", sfx="arrive", ex={R: dict(HAP, look=.6)}, pose={R: "wave"}),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", bg="next", fit=(128, .44), outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={"rio": dict(happy=1, smile=1, look=.6), "mio": dict(happy=1, smile=1, look=-.6)}, pose={"rio": "wave", "mio": "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", bg="next", fit=(128, .44), follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={"rio": dict(happy=1, smile=1, look=.6), "mio": dict(happy=1, smile=1, look=-.6)}, pose={"rio": "wave", "mio": "wave"}, post=1.0),
]
RECAP = ("駅《えき》で使《つか》う言葉《ことば》！",
         [("残高《ざんだか》が、足《た》りません", "လက်ကျန်ငွေ မလောက်ပါဘူး"),
          ("チャージは、どこですか", "ငွေဖြည့်တာ ဘယ်မှာလဲ"),
          ("次《つぎ》の電車《でんしゃ》は、何分《なんぷん》ですか", "နောက်ရထား ဘယ်နစ်မိနစ်လဲ"),
          ("駆《か》け込《こ》み乗車《じょうしゃ》は、危《あぶ》ない", "ရထားပေါ် ပြေးတက်တာ အန္တရာယ်ရှိတယ်")])
