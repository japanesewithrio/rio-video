"""Puppet EP.34 — 居酒屋で大失敗！？ (Claude's script in Ye's style). Rio thinks お通し is a free service; twist: next time he refuses it and pays a seat charge. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep34.mp4"
MUSIC = None
BG = {"two": ("se_bg_izakaya.png", 3), "cu": ("se_bg_izakaya.png", 7), "scenes": {"iz": "se_bg_izakaya.png", "rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် 居酒屋 မှာ မမှာထားဘဲ<br>ပိုက်ဆံ ၄၀၀ ယန်း ကောက်တယ်!? 😱🏮"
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
def receipt(lt, t):
    s = _pop(lt, 890, 290) + "<path d='M -130 -190 H 130 V 190 l -22 -16 l -22 16 l -22 -16 l -21 16 l -21 -16 l -22 16 l -22 -16 l -22 16 l -22 -16 l -14 12 Z' fill='#fffdf4' %s/>" % LN
    s += "<text x='0' y='-140' font-size='42' fill='#222' %s>お会計</text>" % JF
    for i, (a, b) in enumerate((("ウーロン茶", "300"), ("生ビール", "600"), ("からあげ", "500"))):
        s += "<text x='-105' y='%d' font-size='30' fill='#444' %s text-anchor='start' style='text-anchor:start'>%s</text><text x='110' y='%d' font-size='30' fill='#444' %s style='text-anchor:end'>%s</text>" % (-85 + i * 42, JF, a, -85 + i * 42, JF, b)
    s += "<rect x='-120' y='55' width='240' height='62' rx='10' fill='#ffe3e0' stroke='#d8362a' stroke-width='5'/>"
    s += "<text x='-105' y='99' font-size='38' fill='#d8362a' %s style='text-anchor:start'>お通し</text><text x='110' y='99' font-size='38' fill='#d8362a' %s style='text-anchor:end'>400</text>" % (JF, JF)
    return s + "<text x='0' y='170' font-size='44' fill='#222' %s>？？</text></g>" % JF
def otoshi(lt, t):
    s = _pop(lt, 890, 330) + "<ellipse cx='0' cy='60' rx='130' ry='38' fill='#fff' %s/><path d='M -100 40 Q 0 160 100 40 Z' fill='#f5f0e6' %s/>" % (LN, LN)
    for i, (x, y) in enumerate(((-50, 20), (0, 10), (50, 22), (-20, -10), (28, -8))):
        s += "<ellipse cx='%d' cy='%d' rx='30' ry='17' fill='#6fb35a' %s transform='rotate(%d %d %d)'/>" % (x, y, LN, (-25, 10, 30, -10, 20)[i], x, y)
    return s + "<text x='0' y='-80' font-size='70' fill='#f2b233' stroke='#3b2a24' stroke-width='4' paint-order='stroke' %s>お通し</text></g>" % JF
def seat(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-120' y='-30' width='240' height='40' rx='10' fill='#b77f4e' %s/><rect x='-100' y='10' width='28' height='130' fill='#8d5a30' %s/><rect x='72' y='10' width='28' height='130' fill='#8d5a30' %s/>" % (LN, LN, LN)
    return s + "<text x='0' y='-80' font-size='84' fill='#d8362a' stroke='#fff' stroke-width='10' paint-order='stroke' %s>¥500</text></g>" % JF
def V(n, who, **k):
    return dict(who=who, v="t34_" + n, gain=G("t34_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="iz", **k):   # Rio close-up
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="iz", **k):   # the izakaya ojisan
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, **k):    # Rio + Mio together, in person
    return V(n, who, shot="two", jp=jp, mm=mm, bg="iz", ex={R: r, M: m}, **k)
def cold_open(**k):
    return RC("00", "えええ〜！？ 頼《たの》んでないのに、四百円《よんひゃくえん》〜！？", "ဟာာ~!? မမှာထားဘူးလေ၊ ယန်း ၄၀၀ ပါနေတယ်~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=receipt, sfx="buzz", zoom=(1.35, 1.05), **k)
EP = [
    cold_open(),
    NR("နာရီဝက်အကြာက… Mio နဲ့အတူ 居酒屋 ကို လာတယ် 🏮", "iz", dict(smile=.8, look=.6), sfx="chime"),
    two("01", M, "ここ、私《わたし》のお気《き》に入《い》りの居酒屋《いざかや》だよ。", "ဒီဆိုင်က ငါ အကြိုက်ဆုံး izakaya ပဲ။", dict(smile=.8, look=.6), dict(happy=1, smile=1, look=-.6)),
    two("02", R, "居酒屋《いざかや》？ ぼく、今日《きょう》は、お水《みず》だけでいい！", "Izakaya? ငါ ဒီနေ့ ရေပဲ သောက်မယ်!", dict(smile=1, brow=.5, look=.6), dict(smile=.6, look=-.6)),
    two("03", M, "でもね、入《はい》る前《まえ》に、ひとこと……", "ဒါပေမဲ့နော်၊ မဝင်ခင် စကားတစ်ခွန်း…", dict(smile=.3, look=.6), dict(smile=.3, brow=.8, look=-.6, tilt=-3)),
    ST("04", "いらっしゃいませ〜！ 二人《ふたり》ですか？", "ကြိုဆိုပါတယ်~! နှစ်ယောက်လား?", dict(smile=.9, nod=3), sfx="chime"),
    RC("05", "はい！ 二人《ふたり》です！", "ဟုတ်ကဲ့! နှစ်ယောက်ပါ!", dict(HAP, shut=0)),
    NR("ထိုင်လိုက်တာနဲ့ ပန်းကန်ပြားလေး ရောက်လာတယ်… 🥜", "iz", dict(smile=.6, look=.7), svg=otoshi, sfx="twinkle"),
    ST("06", "はい、お通《とお》しです。", "ဒီမှာ ၊ otoshi ပါ။", dict(smile=.9, nod=2), prop=otoshi),
    RC("07", "これ、サービスですか！？ ありがとうございます！ いただきます！", "ဒါ service လား!? ကျေးဇူးတင်ပါတယ်! စားပါပြီ!", dict(HAP), prop=otoshi, sfx="twinkle"),
    two("08", M, "……まあ、いいか。", "…ကဲ ပါပေစေတော့။", dict(HAP), dict(smile=.4, brow=.6, look=-.6, tilt=-5), svg=otoshi),
    RC("09", "すみません。[ウーロン茶《ちゃ》を、ください]。", "Sorry ပါ။ Oolong tea တစ်ခွက် ပေးပါ။", dict(smile=.8, look=.6, nod=2)),
    two("10", M, "私《わたし》は、生《なま》ビールで。", "ငါက draft beer ပေါ့။", dict(smile=.5, look=.6), dict(happy=1, smile=1, look=-.6)),
    NR("Rio က ဆက်တိုက် မှာတယ်… 🍗🍟🍙", "iz", dict(HAP), sfx="chime"),
    RC("11", "すみません！ からあげと、ポテトと、おにぎり、お願《ねが》いします！", "Sorry ပါ! ကြက်ကြော်၊ အာလူးကြော်၊ ဆန်လုံးပါ ပေးပါ!", dict(HAP, shut=0, bounce=.6), sfx="twinkle"),
    RC("12", "お通《とお》し、おいしい！ [おかわり、お願《ねが》いします]！", "Otoshi ကောင်းတယ်! ထပ်ပေးပါဦး!", dict(HAP), prop=otoshi),
    ST("13", "お通《とお》しは、一人《ひとり》一回《いっかい》だけです。", "Otoshi က တစ်ယောက် တစ်ခါပဲပါ။", dict(smile=.6, brow=.6, tilt=-4), sfx="don"),
    RC("14", "えっ。サービスなのに、ケチだなあ。", "ဟင်၊ service ဆိုပြီး ကပ်စီးနည်းတယ်နော်။", dict(SAD, look=.6), sfx="boing"),
    NR("ပွဲပြီးတော့… 🧾", "iz", dict(smile=.4), dur=1.4),
    RC("15", "すみません。[お会計《かいけい》、お願《ねが》いします]。", "Sorry ပါ။ ငွေရှင်းမယ်။", dict(smile=.8, look=.6, nod=2)),
    ST("16", "はい。二千九百円《にせんきゅうひゃくえん》です。", "ဟုတ်ကဲ့။ ယန်း ၂,၉၀၀ ပါ။", dict(smile=.9, nod=3)),
    RC("17", "あれ？ ここに、お通《とお》し、四百円《よんひゃくえん》って、書《か》いてある。", "ဟင်? ဒီမှာ otoshi ၄၀၀ ယန်း ဆိုပြီး ရေးထားတယ်။", dict(SHOCK, mouth=.4, look=.6), prop=receipt, sfx="don"),
    ST("18", "お通《とお》しは、席代《せきだい》みたいなものです。頼《たの》んでなくても、お金《かね》がかかります。", "Otoshi က ထိုင်ခုငွေလိုမျိုးပါ။ မမှာလည်း ငွေကျပါတယ်။", dict(smile=.6, brow=.5, tilt=-4), prop=receipt),
    RC("19", "えええ〜！？ サービスじゃなかったの〜！？", "ဟာာ~!? Service မဟုတ်ဘူးလား~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=receipt, sfx="buzz", zoom=(1.3, 1.05)),
    two("20", M, "だから言《い》ったでしょ。入《はい》る前《まえ》に、ひとこと……", "ပြောပြီးသားလေ။ မဝင်ခင် စကားတစ်ခွန်း…", dict(SHOCK, mouth=.4, look=.6), dict(smile=.4, brow=.7, look=-.6, tilt=-5)),
    two("21", M, "「[お通《とお》しなしで、お願《ねが》いします]」って言《い》えば、なしにできる店《みせ》もあるよ。", "“Otoshi မပါဘဲ ပေးပါ” လို့ပြောရင် မယူတဲ့ဆိုင်လည်း ရှိတယ်။", dict(SAD, look=.6), dict(smile=.5, look=-.6, tilt=-4), sfx="chime"),
    two("22", R, "先《さき》に言《い》ってよ〜！", "ကြိုပြောပါလား~!", dict(SAD, mouth=.5, look=.6), dict(smile=.5, look=-.6)),
    two("23", M, "言《い》おうとしたよ！ リオが、聞《き》かなかったの！", "ပြောမလို့ပဲ! Rio က မနားထောင်တာ!", dict(SAD, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, tilt=-6, shake=.4), sfx="don"),
    NR("နောက်တစ်ပတ်… တခြား 居酒屋 မှာ 🏮", "iz", dict(smile=1, brow=.6), dur=1.5),
    RC("24", "すみません。[お通《とお》しなしで、お願《ねが》いします]！", "Sorry ပါ။ Otoshi မပါဘဲ ပေးပါ!", dict(smile=1, brow=.7, nod=3), pose={R: "thumb"}),
    ST("25", "はい、かしこまりました。", "ဟုတ်ကဲ့၊ ရပါပြီ။", dict(smile=.9, nod=3)),
    ST("26", "席料《せきりょう》が、五百円《ごひゃくえん》です。", "ထိုင်ခု ယန်း ၅၀၀ ပါ။", dict(smile=.5, brow=.5, tilt=-4), prop=seat, sfx="don"),
    dict(RC("27", "（心《こころ》の声《こえ》）……お通《とお》し、食《た》べればよかった……。", "(စိတ်ထဲက) …otoshi စားလိုက်ရရင် ကောင်းမှာ…", dict(SAD), prop=seat), inner=1, sfx="fall", post=.7),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော 居酒屋 သွားဖူးလား? 👇<br>1 = သွားဖူးတယ်　2 = မသွားဖူးသေးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("居酒屋《いざかや》で使《つか》う言葉《ことば》！",
         [("お通《とお》しなしで、お願《ねが》いします", "Otoshi မပါဘဲ ပေးပါ 🏮"),
          ("おかわり、お願《ねが》いします", "ထပ်ပေးပါ 🍺"),
          ("お会計《かいけい》、お願《ねが》いします", "ငွေရှင်းမယ် 🧾"),
          ("席代《せきだい》", "ထိုင်ခု 💴")])
