"""Puppet EP.39 — ポイントカードで大失敗！？ (Claude's script in Ye's style). Rio refuses the point card, then makes 12 cards, then moves them to a phone app and buys things just to use points. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep39.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "sh": "kb_bg_in.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ပိုင့်ကတ် ၁၂ ကတ် လုပ်မိပြီး<br>ပိုက်ဆံအိတ် ပေါက်မတတ်!? 💳😱"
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
def math_sin(v):
    return float(np.sin(v))
def _pop(lt, x=890, y=290):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))

def wallet(lt, t):
    s = _pop(lt, 890, 300)
    for i, (c, a) in enumerate((("#f7c6d0", -24), ("#cfe9f7", -12), ("#d9f0c8", 0), ("#ffe9a8", 12), ("#e3d4f5", 24))):
        s += "<g transform='rotate(%d 0 40)'><rect x='-70' y='-120' width='140' height='90' rx='10' fill='%s' %s/><rect x='-55' y='-100' width='60' height='10' rx='4' fill='#ffffff' fill-opacity='.7'/></g>" % (a, c, LN)
    s += "<rect x='-130' y='-30' width='260' height='170' rx='22' fill='#a8683a' %s/><rect x='-110' y='-10' width='220' height='20' rx='6' fill='#c98a58'/><circle cx='90' cy='70' r='16' fill='#f2c14e' %s/>" % (LN, LN)
    return s + "</g>"
def cards(lt, t):
    s = _pop(lt, 890, 300)
    for i, c in enumerate(("#f7c6d0", "#cfe9f7", "#d9f0c8", "#ffe9a8", "#e3d4f5", "#ffd2a8")):
        s += "<rect x='%d' y='%d' width='120' height='76' rx='9' fill='%s' %s/>" % (-190 + (i % 3) * 130, -100 + (i // 3) * 90, c, LN)
    return s + "<text y='-125' font-size='52' fill='#d8362a' %s>カード じゅうにまい</text></g>" % JF
def phone(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-85' y='-150' width='170' height='300' rx='26' fill='#2f3a46' %s/><rect x='-70' y='-125' width='140' height='250' rx='12' fill='#ffffff'/>" % LN
    for i, c in enumerate(("#f7c6d0", "#cfe9f7", "#d9f0c8", "#ffe9a8", "#e3d4f5", "#ffd2a8")):
        s += "<rect x='%d' y='%d' width='56' height='36' rx='6' fill='%s' stroke='#3b2a24' stroke-width='2'/>" % (-62 + (i % 2) * 66, -112 + (i // 2) * 46, c)
    s += "<text y='60' font-size='34' fill='#d8362a' %s>ポイント</text><text y='100' font-size='30' fill='#3b2a24' %s>ぜんぶ ここ</text>" % (JF, JF)
    return s + "</g>"
def points(lt, t):
    s = _pop(lt, 890, 300) + "<circle r='110' fill='#ffd84d' %s/><circle r='88' fill='none' stroke='#e0a800' stroke-width='6'/>" % LN
    s += "<text y='-5' font-size='88' fill='#d8362a' %s>1000</text><text y='55' font-size='40' fill='#3b2a24' %s>ポイント</text>" % (JF, JF)
    return s + "</g>"
def line(lt, t):
    s = _pop(lt, 890, 300)
    for i in range(4):
        s += "<circle cx='%d' cy='-60' r='26' fill='#f2d3b3' %s/><rect x='%d' y='-34' width='44' height='90' rx='16' fill='#9fb8d6' %s/>" % (-120 + i * 80, LN, -142 + i * 80, LN)
    return s + "<text y='-120' font-size='46' fill='#d8362a' %s>うしろに 人</text></g>" % JF
def bags(lt, t):
    s = _pop(lt, 890, 300)
    for i, c in enumerate(("#f7c6d0", "#cfe9f7", "#ffe9a8")):
        s += "<path d='M%d 20 L%d 150 L%d 150 L%d 20 Z' fill='%s' %s/><path d='M%d 20 Q%d -30 %d 20' fill='none' stroke='#3b2a24' stroke-width='6'/>" % (-150 + i * 105, -160 + i * 105, -50 + i * 105, -50 + i * 105, c, LN, -130 + i * 105, -100 + i * 105, -70 + i * 105)
    return s + "</g>"
def V(n, who, **k):
    return dict(who=who, v="t39_" + n, gain=G("t39_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="sh", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    dict(RC("00", "えええ〜！？ さいふが、カードで いっぱい〜！？", "ဟာာ~!? ပိုက်ဆံအိတ်ထဲ ကတ်တွေ ပြည့်နေပြီ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=wallet, sfx="buzz", zoom=(1.35, 1.05), bg="rm")),
    NR("စတိုးဆိုင်မှာ ဈေးဝယ်တဲ့နေ့… 🛒", "sh", dict(smile=.8, look=.7), svg=bags, sfx="step"),
    ST("01", "ポイントカードは、お持《も》ちですか？", "ပိုင့်ကတ် ပါလားရှင့်?", dict(smile=.6, nod=3)),
    RC("02", "ポイントカード？ いいえ、ありません。 いりません。", "ပိုင့်ကတ်? မရှိပါဘူး။ မလိုပါဘူး။", dict(smile=.8, look=.6, nod=3), bg="sh"),
    ST("03", "つくると、ポイントが たまって、安《やす》くなりますよ。", "လုပ်ရင် ပိုင့်စုမိပြီး ဈေးသက်သာမယ်နော်။", dict(smile=.5, tilt=-3)),
    RC("04", "いいです、いいです！ だいじょうぶです！", "ရပါတယ် ရပါတယ်! အဆင်ပြေပါတယ်!", dict(smile=1, brow=.5, look=.6, nod=4), bg="sh"),
    NR("အိမ်ပြန်ရောက်တော့… 🏠", "rm", dict(smile=.8, look=.7), svg=bags, sfx="step"),
    two("05", M, "リオ、ポイントカード、つくらなかったの？ もったいないよ。", "Rio၊ ပိုင့်ကတ် မလုပ်ခဲ့ဘူးလား? နှမြောစရာကြီး။", dict(smile=.5, look=.6), dict(smile=.4, brow=.6, look=-.6, tilt=-3)),
    two("06", R, "ポイントって、なに？", "ပိုင့်ဆိုတာ ဘာလဲ?", dict(smile=.5, brow=.8, look=.6), dict(smile=.4, look=-.6)),
    two("07", M, "かうたびに、ポイントが たまるの。 そして、つぎは ポイントで やすく かえるよ。", "ဝယ်တိုင်း ပိုင့်စုမိတယ်။ နောက်တစ်ခါ ပိုင့်နဲ့ ဈေးသက်သာအောင် ဝယ်လို့ရတယ်။", dict(smile=.5, look=.6), dict(smile=.6, brow=.5, look=-.6, nod=3), svg=points),
    two("08", R, "えっ！？ それ、おとくだね！ ぼくも つくる！", "ဟင်!? အဲဒါ အမြတ်ပဲနော်! ငါလည်း လုပ်မယ်!", dict(smile=1, brow=.8, spark=1, look=.6, nod=4), dict(smile=.4, look=-.6), sfx="twinkle"),
    NR("နောက်တစ်ရက်… ဆိုင်တိုင်းမှာ ကတ်လုပ်တယ် 💳💳💳", "sh", dict(smile=1, spark=1, look=.7), svg=cards, sfx="boing", dur=2.0),
    two("09", M, "リオ、さいふが すごく あついよ。 カード、なんまい あるの？", "Rio၊ ပိုက်ဆံအိတ် အရမ်းထူနေတယ်။ ကတ် ဘယ်နှစ်ကတ်လဲ?", dict(smile=.4, look=.6), dict(eye=1.1, brow=.8, smile=.3, look=-.6, tilt=-4), svg=wallet),
    two("10", R, "じゅうにまい！ ぜんぶの おみせで つくったよ！", "၁၂ ကတ်! ဆိုင်အားလုံးမှာ လုပ်ထားတာ!", dict(HAP, shut=0, mouth=.6, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, shake=.4), svg=cards, sfx="boing"),
    two("11", M, "えっ！？ そんなに！？", "ဟင်!? အဲလောက်ကြီး!?", dict(smile=.3, look=.6), dict(SHOCK, look=-.6, tilt=-6), sfx="buzz"),
    NR("ပိုက်ဆံရှင်းတဲ့အချိန်… နောက်မှာ လူတန်းကြီး 😰", "sh", dict(SHOCK, look=.6, shake=.4), svg=line, sfx="step", dur=1.7),
    ST("12", "ポイントカードを、おねがいします。", "ပိုင့်ကတ် ပေးပါရှင့်။", dict(smile=.5, nod=3)),
    RC("13", "ええと……。 これじゃない……。 これも ちがう……。", "အင်းလေ… ဒါမဟုတ်ဘူး… ဒါလည်း မဟုတ်ဘူး…", dict(SHOCK, mouth=.5, look=.6, shake=.6), bg="sh", prop=cards, sfx="buzz"),
    ST("14", "お客《きゃく》さん、うしろに 人《ひと》が ならんでいますよ。", "ဧည့်သည်ရေ၊ နောက်မှာ လူတန်းစီနေတယ်နော်။", dict(smile=.3, tilt=-3), prop=line),
    RC("15", "すみません！ ちょっと、まってください〜！", "ဆောရီးပါ! ခဏလေး စောင့်ပေးပါ~!", dict(SHOCK, mouth=.9, shake=1, tears=1), bg="sh", sfx="don"),
    NR("အိမ်ပြန်ရောက်တော့… ပင်ပန်းလိုက်တာ 😮‍💨", "rm", dict(SAD, look=.7), svg=wallet, sfx="fall", dur=1.6),
    two("16", R, "ポイントカード、おおすぎて、ぜんぜん つかえない〜。", "ပိုင့်ကတ် များလွန်းလို့ လုံးဝ သုံးမရဘူး~။", dict(SAD, mouth=.4, look=.6), dict(smile=.4, look=-.6), svg=wallet),
    two("17", M, "スマホの アプリに、まとめられるよ。 みて。", "ဖုန်း app ထဲမှာ စုထားလို့ရတယ်။ ကြည့်။", dict(smile=.5, look=.6), dict(smile=.7, brow=.5, look=-.6, nod=3), svg=phone, sfx="chime"),
    two("18", R, "すごい！ カードが、ぜんぶ スマホに はいった！", "တယ်ဟုတ်လား! ကတ်တွေ အကုန် ဖုန်းထဲ ဝင်သွားပြီ!", dict(HAP, shut=0, mouth=.6, look=.6), dict(smile=.4, look=-.6), svg=phone, sfx="twinkle"),
    NR("နောက်တစ်ရက်… ဖုန်းနဲ့ ပိုင့်ကတ် ပြတယ် 📱", "sh", dict(smile=.9, look=.7), svg=phone, sfx="step", dur=1.5),
    RC("19", "ポイントカード、これで おねがいします！", "ပိုင့်ကတ် ဒီဟာနဲ့ ပါ!", dict(smile=1, brow=.6, look=.6, nod=4), bg="sh", prop=phone),
    ST("20", "はい。 ポイントが、せんえんぶん たまっていますよ。", "ဟုတ်ကဲ့။ ပိုင့် ယန်း ၁၀၀၀ စာ စုမိနေပါတယ်။", dict(smile=.7, nod=3), prop=points, sfx="chime"),
    RC("21", "ほんとう！？ じゃあ、これも、これも、これも かいます！", "တကယ်!? ဒါဆို ဒါလည်း ဒါလည်း ဒါလည်း ဝယ်မယ်!", dict(HAP, shut=0, mouth=.7, look=.6, brow=1), bg="sh", prop=bags, sfx="twinkle"),
    NR("အိမ်ပြန်ရောက်တော့… ပစ္စည်းတွေ အများကြီး 🛍", "rm", dict(smile=.8, look=.7), svg=bags, sfx="step", dur=1.6),
    two("22", M, "リオ、こんなに かって、どうするの？ いらない ものも あるよ。", "Rio၊ ဒီလောက်ဝယ်ပြီး ဘာလုပ်မလဲ? မလိုတာတွေလည်း ပါတယ်။", dict(smile=.4, look=.6), dict(eye=1.1, brow=.8, smile=.3, look=-.6, tilt=-4), svg=bags),
    two("23", R, "だって、ポイントが もったいなくて……。", "ဒါပေမဲ့ ပိုင့်က နှမြောစရာကြီးလေ…", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), svg=points),
    two("24", M, "ポイントを つかうために かうのは、へんだよ！", "ပိုင့်သုံးဖို့ ဝယ်တာက ထူးဆန်းတယ်နော်!", dict(smile=.3, look=.6), dict(smile=.4, brow=1, look=-.6, tilt=-5, shake=.3), sfx="don"),
    dict(RC("25", "（心《こころ》の声《こえ》）……でも、やすかった……。", "(စိတ်ထဲက) …ဒါပေမဲ့ ဈေးတော့ သက်သာတယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=bags), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းမှာ ပိုင့်ကတ် ဘယ်နှစ်ကတ်ရှိလဲ? 👇<br>1 = ၁–၃ ကတ်　2 = ၄ ကတ်ထက် များတယ်", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("ポイントカードで使う言葉！",
         [("ポイントカード", "ပိုင့်ကတ် 💳"),
          ("ポイントが たまる", "ပိုင့် စုမိတယ် ⭐"),
          ("アプリに まとめる", "app ထဲ စုထားတယ် 📱"),
          ("もったいない", "နှမြောစရာ 😢")])
