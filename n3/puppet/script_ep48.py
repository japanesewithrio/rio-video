"""Puppet EP.48 — ATM 夜の手数料 (1/1). BIG layout, MUSIC=None. Source: Mizuho ATM fee page (holiday 23:00-24:00 = ¥220, daytime ¥110; differs by bank)."""
import os, wave
import numpy as np
OUT = "puppet_ep48.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "၁ လ ၁ ည ၁၁ နာရီခွဲ ATM ထုတ်တာ… ¥220 ကျသွားတယ် 😱"
BIG = True
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
SHOCK = dict(eye=1.3, brow=1, worry=.8, sweat=1, smile=0, wavy=1, shake=.5, pale=.3)
SAD = dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, pale=.4, brow=.3)
HAP = dict(shut=1, smile=1, spark=1, nod=5, brow=.6)
LN = "stroke='#3b2a24' stroke-width='4' stroke-linejoin='round'"
JF = "font-family='Noto Sans CJK JP,Round' font-weight='bold' text-anchor='middle'"
def _pop(lt, x=890, y=290):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))


LNX = LN
def atm(lt, t):
    s = _pop(lt, 850, 300) + "<rect x='-90' y='-120' width='180' height='240' rx='22' fill='#dfe6ea' %s/><rect x='-70' y='-96' width='140' height='96' rx='6' fill='#e8f4fb' %s/>" % (LN, LN)
    return s + "<text y='-52' font-size='22' fill='#3b2a24' %s>出金</text><text y='-12' font-size='30' fill='#2a6fd0' %s>¥1,000</text><rect x='-50' y='30' width='100' height='14' rx='4' fill='#3b2a24'/></g>" % (JF, JF)
def fee(lt, t):
    s = _pop(lt, 860, 300) + "<rect x='-120' y='-70' width='240' height='140' rx='12' fill='#fff7cf' %s/>" % LN
    return s + "<text y='-16' font-size='30' fill='#3b2a24' %s>手数料</text><text y='36' font-size='40' fill='#d8362a' %s>¥220</text></g>" % (JF, JF)
def V(n, who, **k):
    return dict(who=who, v="t48_" + n, gain=G("t48_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def MC(n, jp, mm, rx, mx, **k):
    return V(n, M, shot="two", bg="rm", jp=jp, mm=mm, ex={R: rx, M: mx}, **k)
NRX = {R: dict(smile=.8, look=.7)}
EP = [
    RC("00", "えっ！？ 手数料《てすうりょう》が、<br>二百二十円《にひゃくにじゅうえん》！？", "ဟင်!? ဝန်ဆောင်ခက ၂၂၀ ယန်း!?", dict(SHOCK, mouth=.3), prop=fee, sfx="buzz", sfxv=.6, zoom=(1.3, 1.0), bg="st"),
    MC("01", "夜《よる》は、[手数料《てすうりょう》]が<br>かかるよ。", "ညဘက်ဆို ဝန်ဆောင်ခ ကျတတ်တယ်နော်။", dict(look=.6, worry=.5, sweat=1), dict(smile=.6, look=-.6, tilt=-4)),
    dict(dur=1.0, shot="rio", jp="", mm="Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", bg="rm", ex=NRX, sfx="step"),
    dict(dur=1.0, shot="rio", jp="", mm="နှစ်သစ်ကူး ည…", bg="nt", ex=NRX, sfx="step"),
    RC("14", "お正月《しょうがつ》だ！<br>友《とも》だちと、たくさん遊《あそ》んだ。", "နှစ်သစ်ကူးပဲ! သူငယ်ချင်းတွေနဲ့ အများကြီး ဆော့ခဲ့တယ်။", dict(HAP, shut=0), bg="nt"),
    RC("02", "あっ、現金《げんきん》が、ない。", "အာ… ငွေသား မရှိဘူး။", dict(worry=.8, look=.5, brow=.6, eye=1.1), bg="nt"),
    RC("03", "夜《よる》の十一時半《じゅういちじはん》。<br>ATMに行《い》こう。", "ည ၁၁ နာရီခွဲပြီ။ ATM သွားမယ်။", dict(smile=.4, sweat=.5, look=.6, brow=.3), bg="st"),
    RC("04", "千円《せんえん》だけ、おろそう。", "၁ ထောင်ပဲ ထုတ်မယ်။", dict(smile=.5, look=.6, brow=.2), prop=atm, bg="st"),
    RC("05", "あれ？ 手数料《てすうりょう》、<br>二百二十円《にひゃくにじゅうえん》……！", "ဟင်? ဝန်ဆောင်ခ ၂၂၀ ယန်း…!", dict(SHOCK, shake=1, look=.4), prop=fee, bg="st", sfx="gata"),
    RC("06", "でも、お金《かね》が、ない。<br>しかたない……。", "ဒါပေမဲ့ ပိုက်ဆံ မရှိဘူး။ ဘာလုပ်ရမလဲ…", dict(SAD, look=.8), bg="st", sfx="boing", post=.4),
    MC("07", "リオくん、おろす時間《じかん》、<br>見《み》た？", "Rio ရေ၊ ထုတ်တဲ့ အချိန် ကြည့်ခဲ့လား?", dict(look=.6, worry=.5, sweat=1), dict(smile=.3, look=-.6, tilt=-4)),
    RC("08", "見《み》てない……。 千円《せんえん》なのに、<br>千二百二十円《せんにひゃくにじゅうえん》……。", "မကြည့်ခဲ့ဘူး… ၁ ထောင်ထုတ်တာ ၁,၂၂၀ ယန်း ပြုတ်သွားတယ်…", dict(SAD, look=.8), sfx="boing"),
    MC("09", "昼《ひる》のほうが、[安《やす》い]よ。", "နေ့ဘက်က ပိုသက်သာတယ်။", dict(look=.6, worry=.4, sweat=1), dict(smile=.8, look=-.6, tilt=-4, nod=3)),
    RC("10", "じゃあ、次《つぎ》は、昼《ひる》におろす！", "ဒါဆို နောက်တစ်ခါ နေ့ဘက် ထုတ်မယ်!", dict(HAP), sfx="chime", sfxv=.5),
    MC("11", "お正月《しょうがつ》は、昼《ひる》も<br>百十円《ひゃくじゅうえん》、かかるかも。", "နှစ်သစ်ကူးမှာတော့ နေ့ဘက်လည်း ၁၁၀ ယန်း ကျနိုင်တယ်။", dict(look=.6, smile=.3, sweat=1), dict(smile=.5, look=-.6, tilt=-4)),
    RC("12", "えっ！？ じゃあ、<br>どうすればいいの！？", "ဟင်!? ဒါဆို ဘယ်လိုလုပ်ရမလဲ!?", dict(SHOCK, shake=1, look=.3), sfx="gata"),
    MC("13", "[手数料《てすうりょう》]を見《み》てから、押《お》してね。<br>銀行《ぎんこう》で、ちがうよ。", "ဝန်ဆောင်ခ ကြည့်ပြီးမှ နှိပ်နော်။ ဘဏ်ပေါ်မူတည်ပြီး ကွာတယ်။", dict(blush=1, sweat=1, look=.6, smile=.4), dict(smile=.8, look=-.6, tilt=-4), post=.4),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော ညဘက် ATM သုံးဖူးလား? 👇<br>1 = သုံးဖူး　2 = မသုံးဖူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("ATMの手数料《てすうりょう》",
         [("手数料《てすうりょう》", "ဝန်ဆောင်ခ"),
          ("現金《げんきん》", "ငွေသား"),
          ("おろす", "ငွေထုတ်သည်"),
          ("時間《じかん》", "အချိန်"),
          ("銀行《ぎんこう》で、ちがう", "ဘဏ်ပေါ်မူတည်ပြီး ကွာသည်")])
