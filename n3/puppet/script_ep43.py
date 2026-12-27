"""Puppet EP.43 — 電気代 (Ye topic list 12/23, shorter format; follow-up to ブレーカー EP.30). Rio leaves the heater on, bill ¥30,000. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep43.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဒီလ မီးခ ယန်း ၃၀,၀၀၀ တောင်! 😱"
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
def heater(lt, t, on=True):
    k = .6 + .4 * min(1, lt / .3)
    s = "<g transform='translate(890 300) scale(%.2f)'><rect x='-90' y='-90' width='180' height='170' rx='20' fill='#f4f1ea' %s/>" % (k, LN)
    for i in range(4):
        s += "<rect x='%d' y='-60' width='22' height='110' rx='11' fill='%s'/>" % (-62 + i * 42, "#ff7a3c" if on else "#bbb")
    s += "<text y='-112' font-size='38' fill='#3b2a24' %s>ヒーター</text><rect x='-50' y='56' width='100' height='14' rx='7' fill='#3b2a24'/>" % JF
    return s + "</g>"
def heater_off(lt, t):
    return heater(lt, t, False)
def yen(lt, t):
    k = .5 + .5 * min(1, lt / .3)
    return ("<g transform='translate(890 300) scale(%.2f)'><rect x='-150' y='-110' width='300' height='200' rx='14' fill='#fff' %s/>"
            "<text y='-56' font-size='38' fill='#3b2a24' %s>電気代</text><text y='28' font-size='68' fill='#d8362a' %s>¥30,000</text></g>") % (k, LN, JF, JF)
def mail(lt, t):
    k = .5 + .5 * min(1, lt / .3)
    return ("<g transform='translate(890 300) scale(%.2f)'><rect x='-130' y='-80' width='260' height='170' rx='12' fill='#fff' %s/>"
            "<path d='M-130 -80 L0 20 L130 -80' fill='none' %s/><text y='-100' font-size='34' fill='#3b2a24' %s>✉ 電気会社</text></g>") % (k, LN, LN, JF)
def wallet(lt, t):
    k = .5 + .5 * min(1, lt / .3)
    return ("<g transform='translate(890 300) scale(%.2f)'><rect x='-120' y='-70' width='240' height='160' rx='24' fill='#8a5a3c' %s/>"
            "<circle cx='80' cy='10' r='18' fill='#f4d35e' %s/><text y='-96' font-size='56' fill='#3b2a24' %s>🥶</text></g>") % (k, LN, LN, JF)
COLD = dict(shake=.6, worry=.5, smile=0, pale=.3)
def V(n, who, **k):
    return dict(who=who, v="t43_" + n, gain=G("t43_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def MC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, M, shot="mio", jp=jp, mm=mm, bg=bg, ex={M: ex}, **k)
def NR(mm, bg, ex, dur=1.0, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    dict(RC("00", "電気代《でんきだい》が、三万円《さんまんえん》！？", "မီးခ ယန်း ၃၀,၀၀၀ တောင်!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=yen, sfx="buzz", zoom=(1.35, 1.05))),
    MC("01", "リオ、[ヒーターを つけっぱなしは、だめだよ]。", "Rio ရေ၊ 「ヒーターを つけっぱなし」 မလုပ်နဲ့နော်။", dict(smile=.4, brow=.7, look=.3, tilt=-3), prop=heater, sfx="don"),
    NR("Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", "rm", dict(smile=.8, look=.7), svg=heater, sfx="step"),
    NR("ပြီးခဲ့တဲ့လ… ❄️", "nt", dict(smile=.3, look=.7, worry=.3), svg=heater_off, sfx="step"),
    RC("02", "今日《きょう》は さむい！ ヒーターを つけよう。", "ဒီနေ့ အေးလိုက်တာ! ဟီတာ ဖွင့်မယ်။", dict(COLD, mouth=.5, look=.6), bg="nt", prop=heater_off),
    RC("03", "出《で》かけるけど、かえった とき あったかい ほうが いいな。 [つけたまま]で いこう！", "ထွက်သွားမှာပေမဲ့ ပြန်လာတဲ့အခါ နွေးနေရင် ကောင်းတယ်။ ဖွင့်ထားခဲ့မယ်!", dict(HAP, shut=0, mouth=.5, look=.6), bg="rm", prop=heater, sfx="twinkle"),
    NR("တစ်လ ကြာတော့… ✉️", "rm", dict(smile=.5, look=.7, worry=.3), svg=mail, sfx="step"),
    RC("04", "ゆうびんだ。 電気会社《でんきがいしゃ》から だ。", "စာလာတယ်။ မီးကုမ္ပဏီက။", dict(smile=.5, look=.6, brow=.5), bg="rm", prop=mail),
    RC("05", "いつもは 五千円《ごせんえん》なのに……。 今月《こんげつ》は、三万円《さんまんえん》……！？", "ပုံမှန်က ယန်း ၅,၀၀၀ ပဲ… ဒီလက ၃၀,၀၀၀ တောင်…!?", dict(SHOCK, mouth=.6, look=.6), bg="rm", prop=yen, sfx="gata"),
    NR("Mio ရောက်လာတယ်… 🚪", "rm", dict(smile=.5, look=.7, worry=.3), svg=yen, sfx="step"),
    two("06", M, "リオ、顔《かお》が まっ青《さお》だよ。 どうしたの？", "Rio ရေ၊ မျက်နှာ ဖြူနေတာပဲ။ ဘာဖြစ်လို့လဲ?", dict(SAD, look=.6), dict(smile=.3, brow=.7, look=-.6, tilt=-3), svg=yen),
    two("07", R, "電気代《でんきだい》が 三万円《さんまんえん》……。 どうして……？", "မီးခ ၃၀,၀၀၀ ပါ… ဘာကြောင့်လဲ…?", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), svg=yen),
    two("08", M, "ヒーター、出《で》かける ときも つけてた でしょ？", "ထွက်သွားတဲ့အချိန်တောင် ဟီတာ ဖွင့်ထားတယ် မလား?", dict(SAD, look=.6, smile=.2), dict(smile=.3, brow=.8, look=-.6, tilt=-3), svg=heater),
    two("09", R, "はい……。 あったかい ほうが いいと おもって……。", "ဟုတ်တယ်… နွေးနေရင် ကောင်းမယ် ထင်လို့…", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), svg=heater),
    two("12", M, "ヒーターは、電気《でんき》を たくさん つかうんだよ。", "ဟီတာက မီးအများကြီး စားတာနော်။", dict(SAD, look=.6, smile=.2), dict(smile=.4, brow=.8, look=-.6, nod=3), svg=heater),
    two("13", R, "えっ、そうなの！？ しらなかった……！", "ဟင်၊ ဟုတ်လား!? မသိခဲ့ဘူး…!", dict(SHOCK, mouth=.6, look=.6), dict(smile=.3, look=-.6), svg=heater, sfx="gata"),
    two("10", M, "出《で》かける ときは、[ヒーターを 消《け》して]ね。 タイマーも べんりだよ。", "ထွက်ရင်တော့ 「ヒーターを 消して」နော်။ တိုင်မာ သုံးရင်လည်း အဆင်ပြေတယ်။", dict(SAD, look=.6, smile=.2), dict(smile=.5, brow=.8, look=-.6, nod=3), svg=heater_off),
    dict(RC("11", "ヒーターは あったかい けど、さいふが さむい……。", "ဟီတာက နွေးပေမဲ့ ပိုက်ဆံအိတ်က အေးနေပြီ…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=wallet), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော အိမ်ထွက်ရင် ဟီတာ ပိတ်ခဲ့လား? 👇<br>1 = အမြဲပိတ်တယ်　2 = တခါတလေ မေ့တယ်", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("電気代",
         [("つけっぱなし", "ဖွင့်ထားလျက် (မပိတ်ဘဲ) 🔥"),
          ("ヒーターを 消《け》して", "ဟီတာ ပိတ်ပါ 🙅"),
          ("電気代《でんきだい》", "မီးခ 💡"),
          ("タイマー", "အချိန်သတ်မှတ်စက် ⏰")])
