"""Puppet EP.39 — ポイントカードで大失敗！？ (Claude's script in Ye's style). Rio refuses the point card, then makes 12 cards, then moves them to a phone app and buys things just to use points. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep39.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "sh": "kb_bg_in.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ပွိုင့်ကတ် ၁၂ ကတ်တောင် လုပ်မိလို့<br>ပိုက်ဆံအိတ် ပေါက်တော့မယ်!? 💳😱"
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
    s = _pop(lt, 890, 330)
    for i, c in enumerate(("#f7c6d0", "#cfe9f7", "#d9f0c8", "#ffe9a8", "#e3d4f5", "#ffd2a8")):
        s += "<rect x='%d' y='%d' width='116' height='74' rx='9' fill='%s' %s/>" % (-125 + (i % 2) * 134, -105 + (i // 2) * 88, c, LN)
    return s + "<text y='-135' font-size='48' fill='#d8362a' %s>カード 12まい</text></g>" % JF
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
    dict(RC("00", "えええ〜！？ さいふが、カードで いっぱい〜！？", "ဟာ~!? ပိုက်ဆံအိတ်ထဲမှာ ကတ်တွေချည်းပဲ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=wallet, sfx="buzz", zoom=(1.35, 1.05), bg="rm")),
    NR("တစ်ရက်… ဆိုင်မှာ ဈေးဝယ်နေတုန်း 🛒", "sh", dict(smile=.8, look=.7), svg=bags, sfx="step"),
    ST("01", "ポイントカードは、お持《も》ちですか？", "ပွိုင့်ကတ် ပါလားခင်ဗျာ?", dict(smile=.6, nod=3)),
    RC("02", "ポイントカード？ いいえ、ありません。 いりません。", "ပွိုင့်ကတ်? ဟင့်အင်း၊ မရှိဘူး။ မလိုပါဘူး။", dict(smile=.8, look=.6, nod=3), bg="sh"),
    ST("03", "つくると、ポイントが たまって、安《やす》くなりますよ。", "လုပ်ထားရင် ပွိုင့်စုမိပြီး ဈေးသက်သာသွားမယ်နော်။", dict(smile=.5, tilt=-3)),
    RC("04", "いいです、いいです！ だいじょうぶです！", "ရတယ် ရတယ်! မလိုပါဘူး!", dict(smile=1, brow=.5, look=.6, nod=4), bg="sh"),
    NR("အိမ်ပြန်ရောက်တော့… 🏠", "rm", dict(smile=.8, look=.7), svg=bags, sfx="step"),
    two("05", M, "リオ、ポイントカード、つくらなかったの？ もったいないよ。", "Rio၊ ပွိုင့်ကတ် မလုပ်ခဲ့ဘူးလား? နှမြောစရာကြီး။", dict(smile=.5, look=.6), dict(smile=.4, brow=.6, look=-.6, tilt=-3)),
    two("06", R, "ポイントって、なに？", "ပွိုင့်ဆိုတာ ဘာလဲ?", dict(smile=.5, brow=.8, look=.6), dict(smile=.4, look=-.6)),
    two("07", M, "かうたびに、ポイントが たまるの。 そして、つぎは ポイントで やすく かえるよ。", "ပစ္စည်းဝယ်တိုင်း ပွိုင့်စုမိတယ်။ နောက်တစ်ခါကျ အဲဒီပွိုင့်နဲ့ ဈေးသက်သက်သာသာ ဝယ်လို့ရတယ်။", dict(smile=.5, look=.6), dict(smile=.6, brow=.5, look=-.6, nod=3), svg=points),
    two("08", R, "えっ！？ それ、おとくだね！ ぼくも つくる！", "ဟင်!? အဲဒါ တန်တာပေါ့! ငါလည်း လုပ်မယ်!", dict(smile=1, brow=.8, spark=1, look=.6, nod=4), dict(smile=.4, look=-.6), sfx="twinkle"),
    NR("နောက်နေ့ကစပြီး… ရောက်သမျှဆိုင်မှာ ကတ်လုပ်တော့တယ် 💳💳💳", "sh", dict(smile=1, spark=1, look=.7), svg=cards, sfx="boing", dur=2.0),
    two("09", M, "リオ、さいふが すごく あついよ。 カード、なんまい あるの？", "Rio၊ ပိုက်ဆံအိတ်က အထူကြီးပဲ။ ကတ် ဘယ်နှကတ်တောင် ရှိတာလဲ?", dict(smile=.4, look=.6), dict(eye=1.1, brow=.8, smile=.3, look=-.6, tilt=-4), svg=wallet),
    two("10", R, "じゅうにまい！ ぜんぶの おみせで つくったよ！", "၁၂ ကတ်! ဆိုင်တိုင်းမှာ လုပ်ခဲ့တာ!", dict(HAP, shut=0, mouth=.6, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, shake=.4), svg=cards, sfx="boing"),
    two("11", M, "えっ！？ そんなに！？", "ဟင်!? အဲလောက်တောင်!?", dict(smile=.3, look=.6), dict(SHOCK, look=-.6, tilt=-6), sfx="buzz"),
    NR("ပိုက်ဆံရှင်းတော့… နောက်မှာ လူတန်းရှည်ကြီး 😰", "sh", dict(SHOCK, look=.6, shake=.4), svg=line, sfx="step", dur=1.7),
    ST("12", "ポイントカードを、おねがいします。", "ပွိုင့်ကတ်လေး ပေးပါခင်ဗျာ။", dict(smile=.5, nod=3)),
    RC("13", "ええと……。 これじゃない……。 これも ちがう……。", "အဲ… ဒါမဟုတ်ဘူး… ဒါလည်း မဟုတ်ဘူး…", dict(SHOCK, mouth=.5, look=.6, shake=.6), bg="sh", prop=cards, sfx="buzz"),
    ST("14", "お客《きゃく》さん、うしろに 人《ひと》が ならんでいますよ。", "နောက်မှာ လူတွေ တန်းစီစောင့်နေတယ်နော်။", dict(smile=.3, tilt=-3), prop=line),
    RC("15", "すみません！ ちょっと、まってください〜！", "တောင်းပန်ပါတယ်! ခဏလေး စောင့်ပေးပါ~!", dict(SHOCK, mouth=.9, shake=1, tears=1), bg="sh", sfx="don"),
    NR("အိမ်ပြန်ရောက်တော့… မောလိုက်တာ 😮‍💨", "rm", dict(SAD, look=.7), svg=wallet, sfx="fall", dur=1.6),
    two("16", R, "ポイントカード、おおすぎて、ぜんぜん つかえない〜。", "ပွိုင့်ကတ်တွေ များလွန်းလို့ လုံးဝ သုံးမရတော့ဘူး~။", dict(SAD, mouth=.4, look=.6), dict(smile=.4, look=-.6), svg=wallet),
    two("17", M, "スマホの アプリに、まとめられるよ。 みて。", "ဖုန်း app တစ်ခုထဲမှာ စုထားလို့ရတယ်။ ဒီမှာကြည့်။", dict(smile=.5, look=.6), dict(smile=.7, brow=.5, look=-.6, nod=3), svg=phone, sfx="chime"),
    two("18", R, "すごい！ カードが、ぜんぶ スマホに はいった！", "မိုက်တယ်! ကတ်တွေအကုန် ဖုန်းထဲ ရောက်သွားပြီ!", dict(HAP, shut=0, mouth=.6, look=.6), dict(smile=.4, look=-.6), svg=phone, sfx="twinkle"),
    NR("နောက်နေ့… ဖုန်းထဲက ပွိုင့်ကတ်ကို ပြတယ် 📱", "sh", dict(smile=.9, look=.7), svg=phone, sfx="step", dur=1.5),
    RC("19", "ポイントカード、これで おねがいします！", "ပွိုင့်ကတ်၊ ဒါလေးနဲ့ လုပ်ပေးပါ!", dict(smile=1, brow=.6, look=.6, nod=4), bg="sh", prop=phone),
    ST("20", "はい。 ポイントが、せんえんぶん たまっていますよ。", "ဟုတ်ကဲ့။ ယန်း ၁၀၀၀ ဖိုး ပွိုင့် စုမိနေပါပြီ။", dict(smile=.7, nod=3), prop=points, sfx="chime"),
    RC("21", "ほんとう！？ じゃあ、これも、これも、これも かいます！", "တကယ်လား!? ဒါဆို ဒါရော၊ ဒါရော၊ ဒါရော ဝယ်မယ်!", dict(HAP, shut=0, mouth=.7, look=.6, brow=1), bg="sh", prop=bags, sfx="twinkle"),
    NR("အိမ်ပြန်ရောက်တော့… ပစ္စည်းတွေ တစ်ပုံကြီး 🛍", "rm", dict(smile=.8, look=.7), svg=bags, sfx="step", dur=1.6),
    two("22", M, "リオ、こんなに かって、どうするの？ いらない ものも あるよ。", "Rio၊ ဒီလောက်အများကြီး ဝယ်လာပြီး ဘာလုပ်မလို့လဲ? မလိုတာတွေလည်း ပါနေတယ်။", dict(smile=.4, look=.6), dict(eye=1.1, brow=.8, smile=.3, look=-.6, tilt=-4), svg=bags),
    two("23", R, "だって、ポイントが もったいなくて……。", "ပွိုင့်တွေကို မသုံးရမှာ နှမြောလို့ပါ…", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), svg=points),
    two("24", M, "ポイントを つかうために かうのは、へんだよ！", "ပွိုင့်သုံးချင်လို့ ပစ္စည်းဝယ်တာက မဟုတ်သေးဘူးလေ!", dict(smile=.3, look=.6), dict(smile=.4, brow=1, look=-.6, tilt=-5, shake=.3), sfx="don"),
    dict(RC("25", "（心《こころ》の声《こえ》）……でも、やすかった……。", "(စိတ်ထဲက) …ဒါပေမဲ့ ဈေးတော့ သက်သာတယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=bags), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းမှာရော ပွိုင့်ကတ် ဘယ်နှကတ်ရှိလဲ? 👇<br>1 = ၃ ကတ်အထိ　2 = ၄ ကတ်နဲ့အထက်", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("ポイントカードで使《つか》う言葉《ことば》！",
         [("ポイントカード", "ပွိုင့်ကတ် 💳"),
          ("ポイントが たまる", "ပွိုင့်စုမိတယ် ⭐"),
          ("アプリに まとめる", "app တစ်ခုထဲ စုထားတယ် 📱"),
          ("もったいない", "နှမြောစရာ 😢")])
