"""Puppet EP.49 — 給料明細 手取り (1/2). BIG layout, MUSIC=None. General only: taxes/insurance may be deducted, differs by employer; check your payslip."""
import os, wave
import numpy as np
OUT = "puppet_ep49.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "လခ ¥100,000 မျှော်တာ… ¥83,000 ပဲ ရတယ် 😱"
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

def slip(lt, t, amt="¥83,000"):
    s = _pop(lt, 860, 300) + "<rect x='-110' y='-130' width='220' height='260' rx='10' fill='#fffdf5' %s/>" % LN
    s += "<text y='-92' font-size='24' fill='#3b2a24' %s>給料明細</text>" % JF
    s += "<rect x='-84' y='-68' width='168' height='8' rx='3' fill='#d9d2c3'/><rect x='-84' y='-46' width='168' height='8' rx='3' fill='#d9d2c3'/><rect x='-84' y='-24' width='120' height='8' rx='3' fill='#d9d2c3'/>"
    s += "<text y='40' font-size='22' fill='#3b2a24' %s>手取り</text><text y='88' font-size='38' fill='#d8362a' %s>%s</text></g>" % (JF, JF, amt)
    return s
def slip100(lt, t):
    return slip(lt, t, "¥100,000")
def V(n, who, **k):
    return dict(who=who, v="t49_" + n, gain=G("t49_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def MC(n, jp, mm, rx, mx, **k):
    return V(n, M, shot="two", bg="rm", jp=jp, mm=mm, ex={R: rx, M: mx}, **k)
NRX = {R: dict(smile=.8, look=.7)}
EP = [
    RC("00", "えっ！？ 八万三千円《はちまんさんぜんえん》<br>だけ！？", "ဟင်!? ¥83,000 ပဲ!?", dict(SHOCK, mouth=.3), prop=slip, sfx="buzz", sfxv=.6, zoom=(1.3, 1.0), bg="st"),
    MC("01", "それは、[手取《てど》り]だよ。", "အဲ့ဒါ လက်ထဲ ရတဲ့ငွေ၊ [手取り] လေ။", dict(look=.6, worry=.5, sweat=1), dict(smile=.6, look=-.6, tilt=-4)),
    dict(dur=1.0, shot="rio", jp="", mm="Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", bg="rm", ex=NRX, sfx="step"),
    dict(dur=1.0, shot="rio", jp="", mm="လခထုတ်တဲ့ နေ့…", bg="of", ex=NRX, sfx="step"),
    RC("02", "今日《きょう》は、給料日《きゅうりょうび》！", "ဒီနေ့ လခထုတ်တဲ့နေ့! 🎉", dict(HAP, shut=0), bg="of"),
    RC("03", "十万円《じゅうまんえん》、もらえる！<br>何《なに》を買《か》おう？", "၁ သိန်း ရမယ်! ဘာဝယ်ရမလဲနော်?", dict(HAP, shut=0), prop=slip100, bg="of"),
    RC("15", "新《あたら》しいくつも、買《か》いたい！", "ဖိနပ်အသစ်လည်း ဝယ်ချင်တယ်!", dict(HAP, shut=0), bg="of"),
    RC("04", "あれ？ 八万三千円《はちまんさんぜんえん》<br>しか、ない……。", "ဟင်? ¥83,000 ပဲ ရှိတယ်…", dict(SHOCK, shake=1, look=.4), prop=slip, bg="st", sfx="gata"),
    RC("05", "お店《みせ》が、まちがえた！", "ဆိုင်က မှားပေးလိုက်တာ!", dict(worry=.8, look=.5, brow=.6, eye=1.1, sweat=1), bg="st"),
    MC("06", "この紙《かみ》、見《み》た？<br>給料明細《きゅうりょうめいさい》だよ。", "ဒီစာရွက် ကြည့်ပြီးပြီလား? 給料明細 လေ။", dict(look=.6, worry=.5, sweat=1), dict(smile=.5, look=-.6, tilt=-4)),
    RC("07", "見《み》てない……。<br>字《じ》が、いっぱい。", "မကြည့်ဘူး… စာတွေ များလိုက်တာ။", dict(SAD, look=.8), sfx="boing"),
    MC("08", "ここ、見《み》て。<br>[引《ひ》かれる]お金《かね》が、あるよ。", "ဒီမှာကြည့်။ [ဖြတ်ခံရ]တဲ့ ငွေတွေ ရှိတယ်။", dict(look=.6, worry=.4, sweat=1), dict(smile=.8, look=-.6, tilt=-4, nod=3)),
    RC("09", "引《ひ》かれる……？ 何《なに》が？", "ဖြတ်တာ…? ဘာတွေလဲ?", dict(worry=.8, look=.6, brow=.6, eye=1.1)),
    MC("10", "税金《ぜいきん》や、保険《ほけん》が<br>引《ひ》かれることが、あるよ。", "အခွန်နဲ့ အာမခံကြေး တွေ ဖြတ်တာ ရှိတတ်တယ်။", dict(look=.6, smile=.3, sweat=1), dict(smile=.5, look=-.6, tilt=-4)),
    RC("11", "えっ！？ 知《し》らなかった！", "ဟင်!? မသိခဲ့ဘူး!", dict(SHOCK, shake=1, look=.3), sfx="gata"),
    MC("12", "十万円《じゅうまんえん》から、引《ひ》かれて、<br>八万三千円《はちまんさんぜんえん》。", "၁ သိန်းကနေ ဖြတ်ပြီး ¥83,000 ဖြစ်သွားတာ။", dict(look=.6, worry=.4, sweat=1), dict(smile=.7, look=-.6, tilt=-4, nod=3)),
    RC("16", "じゃあ、お店《みせ》は、<br>まちがえてない……。", "ဒါဆို ဆိုင်က မမှားဘူးပေါ့…", dict(SAD, look=.8, smile=.2), sfx="boing"),
    RC("13", "次《つぎ》から、給料明細《きゅうりょうめいさい》を<br>見《み》る！", "နောက်ကနေ 給料明細 ကို ကြည့်မယ်!", dict(HAP), sfx="chime", sfxv=.5),
    MC("14", "会社《かいしゃ》で、ちがうよ。<br>紙《かみ》を、見《み》てね。", "ကုမ္ပဏီပေါ်မူတည်ပြီး ကွာတယ်နော်။ စာရွက်ကို ကြည့်ပါ။", dict(blush=1, sweat=1, look=.6, smile=.4), dict(smile=.8, look=-.6, tilt=-4), post=.4),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော လခစာရွက် ကြည့်ဖူးလား? 👇<br>1 = ကြည့်ဖူး　2 = မကြည့်ဖူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("給料明細《きゅうりょうめいさい》",
         [("手取《てど》り", "လက်ထဲ ရတဲ့ငွေ"),
          ("引《ひ》かれる", "ဖြတ်ခံရသည်"),
          ("税金《ぜいきん》", "အခွန်"),
          ("保険《ほけん》", "အာမခံကြေး"),
          ("会社《かいしゃ》で、ちがう", "ကုမ္ပဏီပေါ်မူတည်ပြီး ကွာသည်")])
