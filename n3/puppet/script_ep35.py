"""Puppet EP.35 — 初詣で大失敗！？ (Claude's script in Ye's style). Rio drinks the temizu water, throws a 500-yen coin as osaisen, then claps at a temple (お寺); twist: next shrine he only has 5 yen left for the omikuji. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep35.mp4"
MUSIC = None
BG = {"two": ("pp_bg_park_autumn.png", 3), "cu": ("pp_bg_park_autumn.png", 7), "scenes": {"sj": "pp_bg_park_autumn.png", "tp": "pp_bg_park.png", "rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် 初詣 မှာ ပူဇော်ငွေ<br>၅၀၀ ယန်း ထည့်လိုက်မိတယ်!? 😱⛩️"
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
def saisen(lt, t):
    s = _pop(lt, 890, 310) + "<rect x='-150' y='-20' width='300' height='170' rx='14' fill='#b77f4e' %s/><rect x='-120' y='5' width='240' height='36' rx='8' fill='#3b2a24'/>" % LN
    for i in range(-3, 4):
        s += "<path d='M %d 45 V 148' stroke='#8d5a30' stroke-width='6'/>" % (i * 40)
    y = -150 + min(1, lt / .6) * 130
    s += "<g transform='translate(0 %.0f) rotate(%.0f)'><circle r='52' fill='#d9d9de' %s/><circle r='36' fill='none' stroke='#9a9aa5' stroke-width='5'/><text y='16' font-size='42' fill='#555' %s>500</text></g>" % (y, lt * 360, LN, JF)
    return s + "<text x='0' y='-175' font-size='56' fill='#d8362a' stroke='#fff' stroke-width='9' paint-order='stroke' %s>お賽銭</text></g>" % JF
def coin5(lt, t):
    s = _pop(lt, 890, 300) + "<circle r='120' fill='#e8b830' %s/><circle r='26' fill='#fff' %s/>" % (LN, LN)
    s += "<text y='-52' font-size='54' fill='#6b4226' %s>五円</text><text y='88' font-size='54' fill='#6b4226' %s>ご縁</text>" % (JF, JF)
    return s + "</g>"
def temizu(lt, t):
    s = _pop(lt, 890, 310) + "<rect x='-150' y='20' width='300' height='130' rx='20' fill='#9aa3a8' %s/><ellipse cx='0' cy='20' rx='150' ry='38' fill='#6ec1e4' %s/>" % (LN, LN)
    s += "<path d='M -80 -20 L 110 -140' stroke='#b77f4e' stroke-width='18' stroke-linecap='round'/><ellipse cx='-90' cy='-14' rx='46' ry='20' fill='#b77f4e' %s/>" % LN
    return s + "<text x='0' y='-175' font-size='56' fill='#2a7de1' stroke='#fff' stroke-width='9' paint-order='stroke' %s>手と口だけ</text></g>" % JF
def reihai(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-170' y='-170' width='340' height='340' rx='26' fill='#fffdf4' %s/>" % LN
    for i, (a, c) in enumerate((("二礼", "#2a7de1"), ("二拍手", "#d8362a"), ("一礼", "#2a7de1"))):
        s += "<text y='%d' font-size='76' fill='%s' %s>%s</text>" % (-70 + i * 100, c, JF, a)
    return s + "</g>"
def tera(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-170' y='-170' width='340' height='340' rx='26' fill='#fffdf4' %s/>" % LN
    s += "<text y='-30' font-size='100' fill='#222' %s>お寺</text>" % JF
    s += "<text y='110' font-size='86' fill='#d8362a' %s>拍手✕</text>" % JF
    return s + "</g>"
def omikuji(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-90' y='-180' width='180' height='360' rx='12' fill='#fffdf4' %s/><rect x='-90' y='-180' width='180' height='70' rx='12' fill='#d8362a' %s/>" % (LN, LN)
    s += "<text y='-128' font-size='46' fill='#fff' %s>おみくじ</text><text y='30' font-size='150' fill='#222' %s>?</text>" % (JF, JF)
    return s + "<text y='140' font-size='60' fill='#d8362a' %s>百円</text></g>" % JF
def torii(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-40' width='36' height='220' fill='#d8362a' %s/><rect x='114' y='-40' width='36' height='220' fill='#d8362a' %s/>" % (LN, LN)
    s += "<path d='M -200 -85 Q 0 -60 200 -85 L 185 -125 Q 0 -95 -185 -125 Z' fill='#222' %s/><rect x='-165' y='-30' width='330' height='28' fill='#d8362a' %s/>" % (LN, LN)
    return s + "</g>"
def math_sin(v):
    return float(np.sin(v))
def V(n, who, **k):
    return dict(who=who, v="t35_" + n, gain=G("t35_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="sj", **k):   # Rio close-up
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="sj", **k):   # the shrine / temple staff ojisan
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="sj", **k):    # Rio + Mio together, in person
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
def cold_open(**k):
    return RC("00", "えええ〜！？ 五百円《ごひゃくえん》、入《い》れちゃった〜！？", "ဟာာ~!? ယန်း ၅၀၀ ထည့်လိုက်မိပြီ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=saisen, sfx="buzz", zoom=(1.35, 1.05), **k)
EP = [
    cold_open(),
    NR("ဇန်နဝါရီ ၁ ရက်… Mio နဲ့အတူ 初詣 သွားတယ် ⛩️", "sj", dict(smile=.8, look=.6), svg=torii, sfx="chime"),
    two("01", M, "あけまして、おめでとう！ 今年《ことし》も、よろしくね。", "နှစ်သစ်မင်္ဂလာပါ! ဒီနှစ်လည်း အဆင်ပြေပါစေနော်။", dict(smile=.8, look=.6), dict(happy=1, smile=1, look=-.6)),
    two("02", R, "あけまして、おめでとう！ 初詣《はつもうで》、楽《たの》しみ！", "နှစ်သစ်မင်္ဂလာပါ! 初詣 သွားရမှာ ပျော်တယ်!", dict(smile=1, brow=.5, look=.6), dict(smile=.6, look=-.6)),
    two("03", M, "でもね、お参《まい》りの前《まえ》に、ひとこと……", "ဒါပေမဲ့နော်၊ ဘုရားမဖူးခင် စကားတစ်ခွန်း…", dict(smile=.3, look=.6), dict(smile=.3, brow=.8, look=-.6, tilt=-3)),
    NR("(Rio က စကားမဆုံးခင် ပြေးသွားပြန်ပြီ…) ရေကန်လေး တွေ့တယ် 💧", "sj", dict(HAP), svg=temizu, sfx="step"),
    RC("04", "わあ、お水《みず》だ！ のどが、かわいてたんだ。", "ဝူး ရေပါလား! ရေငတ်နေတာ။", dict(HAP, shut=0), prop=temizu),
    ST("05", "あっ、飲《の》まないでください！ 手《て》と口《くち》を、洗《あら》うだけです。", "ဟာ မသောက်ပါနဲ့! လက်နဲ့ ပါးစပ် ဆေးရုံပါ။", dict(eye=1.3, brow=1, worry=.6, smile=0, shake=.5), prop=temizu, sfx="don"),
    RC("06", "えっ、もう飲《の》んじゃった……。", "ဟင်၊ သောက်ပြီးသွားပြီ…", dict(SAD, look=.6), prop=temizu, sfx="boing"),
    NR("ပြီးတော့ ပူဇော်ငွေ ထည့်တဲ့ အကွက်ရှေ့ ရောက်လာတယ်… 🪙", "sj", dict(smile=.6, look=.7), svg=saisen, sfx="twinkle"),
    RC("07", "お願《ねが》いは、大《おお》きいから、五百円《ごひゃくえん》！ えいっ！", "ဆုတောင်းတာ ကြီးတော့ ၅၀၀ ယန်း! ဟေ့!", dict(HAP, shut=0, bounce=.6), prop=saisen, sfx="twinkle"),
    two("08", M, "えっ！？ 五円《ごえん》で、いいんだよ！", "ဟင်!? ၅ ယန်းနဲ့တောင် ရတာပါ!", dict(smile=.5, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, tilt=-6, shake=.4), sfx="don"),
    two("09", M, "五円《ごえん》は、「ご縁《えん》がありますように」っていう意味《いみ》だよ。", "၅ ယန်း (ご縁) က “ကံကောင်းမှု ဆုံစည်းမှု ရှိပါစေ” ဆိုတဲ့ အဓိပ္ပာယ်ပါ။", dict(smile=.5, look=.6), dict(smile=.7, look=-.6, tilt=-4), svg=coin5),
    two("10", R, "五百円《ごひゃくえん》なら、ご縁《えん》は百倍《ひゃくばい》？", "၅၀၀ ယန်းဆို ご縁 အဆ ၁၀၀ ရမလား?", dict(smile=.5, brow=.8, look=.7, tilt=-6), dict(smile=.4, look=-.6), svg=coin5),
    two("11", M, "そうは、ならないよ……。", "အဲလို မဖြစ်ဘူးနော်…", dict(SAD, look=.6), dict(smile=.2, brow=.6, look=-.7, tilt=-5), sfx="don"),
    two("12", M, "お参《まい》りは、二回《にかい》おじぎして、二回《にかい》手《て》をたたいて、もう一回《いっかい》おじぎだよ。", "ဦးချ ၂ ကြိမ်၊ လက်ခုပ် ၂ ကြိမ်၊ ပြီးရင် ဦးချ ၁ ကြိမ် ထပ်ချရတယ်။", dict(smile=.5, look=.6), dict(smile=.8, look=-.6), svg=reihai),
    RC("13", "はい！ 二回《にかい》、二回《にかい》、一回《いっかい》！", "ဟုတ်! ၂ ကြိမ်၊ ၂ ကြိမ်၊ ၁ ကြိမ်!", dict(HAP, shut=0), prop=reihai, pose={R: "clap"}, sfx="twinkle"),
    NR("နောက်တစ်နေ့… တခြားနေရာမှာ ဘုရားကျောင်းကြီး တွေ့တယ် 🔔", "tp", dict(smile=.8, look=.6), sfx="chime"),
    RC("14", "ここも、お参《まい》りだ！ さっきと、同《おな》じ！", "ဒီမှာလည်း ဘုရားဖူးရမယ်! ခုနကအတိုင်းပဲ!", dict(HAP, shut=0), bg="tp"),
    NR("အားပါးတရ လက်ခုပ်တီးလိုက်တယ်…", "tp", dict(HAP, shut=0, bounce=.8), pose={R: "clap"}, sfx="don", dur=1.6, quake=1),
    ST("15", "あの……お寺《てら》では、拍手《はくしゅ》は、しません。", "ဟိုလေ… お寺 မှာ လက်ခုပ် မတီးပါဘူး။", dict(smile=.5, brow=.6, tilt=-4), prop=tera, bg="tp"),
    ST("16", "静《しず》かに、手《て》を合《あ》わせるだけです。", "တိတ်တိတ်လေး လက်အုပ်ချီရုံပါ။", dict(smile=.8, nod=3), prop=tera, bg="tp"),
    RC("17", "えっ！？ じゃあ、さっきの願《ねが》いは、どこに届《とど》いたの〜！？", "ဟင်!? ဒါဆို ခုနက ဆုတောင်းက ဘယ်ကို ရောက်သွားတာလဲ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), bg="tp", sfx="buzz", zoom=(1.3, 1.05)),
    two("18", M, "神社《じんじゃ》は、拍手《はくしゅ》。お寺《てら》は、静《しず》か。おぼえてね。", "神社 မှာ လက်ခုပ်၊ お寺 မှာ တိတ်တိတ်။ မှတ်ထားနော်။", dict(SAD, look=.6), dict(smile=.5, look=-.6, tilt=-4), bg="tp", svg=tera, sfx="chime"),
    two("19", R, "先《さき》に言《い》ってよ〜！", "ကြိုပြောပါလား~!", dict(SAD, mouth=.5, look=.6), dict(smile=.5, look=-.6), bg="tp"),
    two("20", M, "言《い》おうとしたよ！ 神社《じんじゃ》に行《い》く前《まえ》も！", "ပြောမလို့ပဲ! 神社 မသွားခင်ကလည်း!", dict(SAD, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, tilt=-6, shake=.4), bg="tp", sfx="don"),
    NR("နောက်တစ်ပတ်… နောက်ထပ် 神社 တစ်ခု ⛩️", "sj", dict(smile=1, brow=.6), svg=torii, dur=1.5),
    RC("21", "今度《こんど》は、ちゃんとできた！ 五円《ごえん》も、入《い》れたよ！", "ဒီတစ်ခေါက်တော့ မှန်အောင်လုပ်နိုင်ပြီ! ၅ ယန်းလည်း ထည့်ထားတယ်!", dict(smile=1, brow=.7, nod=3), pose={R: "thumb"}, prop=coin5),
    ST("22", "おみくじは、一回《いっかい》、百円《ひゃくえん》です。", "おみくじ တစ်ကြိမ် ၁၀၀ ယန်းပါ။", dict(smile=.8, nod=3), prop=omikuji, sfx="chime"),
    RC("23", "えっ。……五円《ごえん》しか、ない。", "ဟင်။ …၅ ယန်းပဲ ကျန်တော့တယ်။", dict(SHOCK, mouth=.4, look=.6), prop=omikuji, sfx="don"),
    dict(RC("24", "（心《こころ》の声《こえ》）……さっきの五百円《ごひゃくえん》が、あれば……。", "(စိတ်ထဲက) …ခုနက ၅၀၀ ယန်းသာ ရှိရင်…", dict(SAD), prop=omikuji), inner=1, sfx="fall", post=.7),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော 初詣 သွားဖူးလား? 👇<br>1 = သွားဖူးတယ်　2 = မသွားဖူးသေးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("初詣《はつもうで》で使《つか》う言葉《ことば》！",
         [("初詣《はつもうで》に行《い》こう", "နှစ်သစ်ကူး ဘုရားဖူးသွားမယ် ⛩️"),
          ("手《て》と口《くち》を洗《あら》う", "လက်နဲ့ ပါးစပ် ဆေးပါ 💧"),
          ("二礼《にれい》二拍手《にはくしゅ》一礼《いちれい》", "ဦးချ ၂ လက်ခုပ် ၂ ဦးချ ၁ 🙏"),
          ("お寺《てら》は、拍手《はくしゅ》しない", "お寺 မှာ လက်ခုပ် မတီးပါ 🔔")])
