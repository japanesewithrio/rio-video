"""Puppet EP.28 — コインランドリーで大失敗！？ (Claude's script in Ye's style). Rio dries Mio's hand-knit sweater. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep28.mp4"
MUSIC = None
BG = {"two": ("cl_bg_laundry.png", 3), "cu": ("cl_bg_laundry.png", 7), "scenes": {"cl": "cl_bg_laundry.png", "rm": "pp_bg_room.png", "mr": "pp_bg_cafe.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် အဝတ်လျှော်ဆိုင်မှာ<br>အနွေးထည်ကို အခြောက်ခံလိုက်ရင်…? 😱🧶"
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
def _sweater(x, y, sc, name=True):
    """Mio's hand-knit red sweater, name stitched on the front"""
    s = "<g transform='translate(%.0f %.0f) scale(%.3f)'>" % (x, y, sc)
    s += "<path d='M -50 -100 L -100 -84 L -170 30 L -126 56 L -84 -6 L -86 110 L 86 110 L 84 -6 L 126 56 L 170 30 L 100 -84 L 50 -100 Q 0 -64 -50 -100 Z' fill='#e05a6d' %s/>" % LN
    s += "<path d='M -86 88 H 86 M -50 -100 Q 0 -64 50 -100' stroke='#ffd9df' stroke-width='9' fill='none'/>"
    if name:
        s += "<text x='0' y='34' font-size='52' fill='#fff' %s>リオ♡</text>" % JF
    return s + "</g>"
def sweater(big):
    def draw(lt, t):
        k = min(1, lt / .3)
        return _sweater(890, 270, (1.0 if big else .48) * (.5 + .5 * k))
    return draw
def machine(title, sub):
    """washer / dryer with the laundry turning inside"""
    def draw(lt, t):
        s = "<rect x='775' y='70' width='275' height='370' rx='22' fill='#eef2f5' %s/>" % LN
        s += "<rect x='795' y='88' width='235' height='68' rx='10' fill='#2f3a52'/><text x='912' y='134' font-size='34' fill='#ffd23f' %s>%s %s</text>" % (JF, title, sub)
        s += "<circle cx='912' cy='292' r='112' fill='#9fb0bc' %s/><circle cx='912' cy='292' r='86' fill='#d6ecfa'/>" % LN
        s += "<g transform='rotate(%.0f 912 292)'>%s</g>" % ((t * 300) % 360, _sweater(912, 300, .36, False))
        return s
    return draw
def tag(lt, t):
    """care label: tumble-dry symbol crossed out"""
    k = min(1, lt / .3)
    return ("<g transform='translate(890 270) rotate(6) scale(%.2f)'><rect x='-110' y='-160' width='220' height='320' rx='12' fill='#fff' %s/>"
            "<circle cx='0' cy='-132' r='11' fill='#bbb'/><text x='0' y='-78' font-size='34' fill='#333' %s>ウール100%%</text>"
            "<rect x='-62' y='-40' width='124' height='124' fill='none' stroke='#222' stroke-width='9'/><circle cx='0' cy='22' r='46' fill='none' stroke='#222' stroke-width='9'/>"
            "<path d='M -72 -50 L 72 94 M 72 -50 L -72 94' stroke='#d8362a' stroke-width='13'/><text x='0' y='134' font-size='34' fill='#d8362a' %s>乾燥機 ✕</text></g>") % (.4 + .6 * k, LN, JF, JF)
def _dog(x, y, sc, wear, t):
    s = "<g transform='translate(%.0f %.0f) scale(%.3f)'>" % (x, y, sc)
    s += "<path d='M 80 40 Q 150 %.0f 132 -30' stroke='#d9a25c' stroke-width='30' fill='none' stroke-linecap='round'/>" % (20 + 14 * np.sin(t * 9))
    for lx in (-62, -22, 30, 66):
        s += "<rect x='%d' y='70' width='30' height='75' rx='14' fill='#d9a25c' %s/>" % (lx, LN)
    s += "<ellipse cx='10' cy='60' rx='98' ry='62' fill='#e8b673' %s/>" % LN
    if wear:
        s += "<path d='M -70 16 Q 10 -12 88 18 L 92 100 Q 10 130 -72 100 Z' fill='#e05a6d' %s/><path d='M -70 90 Q 10 118 90 90' stroke='#ffd9df' stroke-width='9' fill='none'/>" % LN
        s += "<text x='14' y='74' font-size='50' fill='#fff' %s>リオ♡</text>" % JF
    s += "<circle cx='-72' cy='-30' r='68' fill='#e8b673' %s/>" % LN
    s += "<path d='M -130 -54 L -126 -126 L -84 -94 Z M -14 -54 L -18 -126 L -60 -94 Z' fill='#d9a25c' %s/>" % LN
    s += "<circle cx='-96' cy='-40' r='9' fill='#2a1a14'/><circle cx='-48' cy='-40' r='9' fill='#2a1a14'/>"
    s += "<ellipse cx='-72' cy='-6' rx='34' ry='26' fill='#fdf1dc'/><ellipse cx='-72' cy='-16' rx='13' ry='9' fill='#2a1a14'/>"
    s += "<path d='M -86 2 q 14 14 28 0' stroke='#2a1a14' stroke-width='5' fill='none'/>"
    return s + "</g>"
def dog(wear, x=915, y=400, sc=.9):
    def draw(lt, t):
        return _dog(x, y, sc * (.6 + .4 * min(1, lt / .3)), wear, t)
    return draw
def V(n, who, **k):
    return dict(who=who, v="t28_" + n, gain=G("t28_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("mr" if who == M else "rm"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def RC(n, jp, mm, ex, bg="cl", **k):   # Rio close-up
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def OJ(n, jp, mm, ex, **k):            # laundry owner close-up
    return V(n, D, shot="dad", jp=jp, mm=mm, bg="cl", ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.8, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, **k):    # Rio + Mio together, in person only
    return V(n, who, shot="two", jp=jp, mm=mm, bg="cl", ex={R: r, M: m}, **k)
EP = [
    # cold open: the trouble first
    RC("00", "セーターが、[ちいさい]！！", "အနွေးထည် သေးသွားပြီ!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05), svg=sweater(False)),
    NR("၂ နာရီ အရင်က… Rio က Mio ဆီ ဖုန်းဆက်တယ်။", "rm", dict(smile=.8), pose={R: "phone_ear"}, sfx="ring"),
    PH("01", R, "ミオ！ 雨《あめ》だから、[コインランドリー]に行《い》くね！", "Mio! မိုးရွာနေလို့ အဝတ်လျှော်ဆိုင် သွားမယ်နော်!", dict(smile=.9, brow=.6)),
    PH("02", M, "わたしが編《あ》んだセーターも、洗《あら》うの？", "ငါ ထိုးပေးထားတဲ့ အနွေးထည်ကိုပါ လျှော်မှာလား?", dict(smile=.7, brow=.7, tilt=4)),
    PH("03", R, "うん！ 大事《だいじ》な服《ふく》だからね！", "အင်း! အရေးကြီးတဲ့ အင်္ကျီလေ!", dict(HAP)),
    PH("04", M, "[乾燥機《かんそうき》には入《い》れないで]ね。名前《なまえ》も入《い》れたんだから。", "အခြောက်ခံစက်ထဲ မထည့်နဲ့နော်။ နာမည်တောင် ထိုးထားတာ။", dict(smile=.5, brow=.6, tilt=-3)),
    PH("05", R, "はいはい、大丈夫《だいじょうぶ》！", "အေးပါ အေးပါ၊ စိတ်ချ!", dict(smile=1, shut=1, nod=4)),
    NR("အဝတ်လျှော်ဆိုင် ရောက်ပြီ။ 🧺", "cl", dict(smile=.9, spark=.5), sfx="chime"),
    RC("06", "すみません、[使《つか》い方《かた》を教《おし》えてください]。", "တစ်ဆိတ်လောက်၊ သုံးနည်း သင်ပေးပါဦး။", dict(smile=.6, brow=.6)),
    OJ("07", "服《ふく》を入《い》れて、百円玉《ひゃくえんだま》を入《い》れてください。", "အဝတ်ထည့်ပြီး ၁၀၀ ယန်းစေ့ ထည့်ပါ။", dict(smile=.8, nod=3), svg=machine("洗濯", "400円")),
    RC("28", "あっ、百円玉《ひゃくえんだま》がない！", "အာ၊ ၁၀၀ ယန်းစေ့ မရှိဘူး!", dict(SHOCK, mouth=.4)),
    OJ("29", "[両替機《りょうがえき》]は、あそこですよ。", "ပိုက်ဆံအကြွေလဲစက်က ဟိုမှာပါ။", dict(smile=.9, tilt=4)),
    RC("08", "[あと何分《なんぷん》]ですか？", "ဘယ်နှမိနစ် ကျန်သေးလဲ?", dict(smile=.5, look=.5), svg=machine("洗濯", "30分"), sfx="beep"),
    OJ("09", "まだ、始《はじ》まったばかりですよ。", "အခုမှ စတာလေ။", dict(smile=.6, sweat=1, tilt=-3), svg=machine("洗濯", "30分")),
    NR("မိနစ် ၃၀ ကြာပြီးနောက်…", "cl", dict(shut=1, smile=.6, nod=6), sfx="twinkle", svg=machine("洗濯", "0分")),
    dict(RC("10", "（心《こころ》の声《こえ》）よし、次《つぎ》は乾燥機《かんそうき》だ！", "(စိတ်ထဲက) ကဲ… နောက်တစ်ဆင့်က အခြောက်ခံစက်!", dict(smile=.9, brow=.8, spark=.6), svg=sweater(True)), inner=1),
    OJ("11", "お兄《にい》さん、そのセーターの[タグを見《み》て]ください。", "ညီလေး၊ အဲဒီအနွေးထည်ရဲ့ တံဆိပ်စလေး ကြည့်ပါဦး။", dict(eye=1.15, brow=.8, smile=.2, worry=.4), svg=tag),
    RC("12", "バツが、一《ひと》つだけ！ 大丈夫《だいじょうぶ》！", "ကြက်ခြေခတ် တစ်ခုတည်းပဲ! ရပါတယ်!", dict(HAP), svg=tag),
    RC("13", "長《なが》く回《まわ》せば、もっと[ふわふわ]になる！", "ကြာကြာလှည့်လေ ပိုပွလေပဲ!", dict(smile=1, spark=1, brow=.8), svg=machine("乾燥", "60分"), sfx="beep"),
    NR("၁ နာရီ ကြာပြီးနောက်…", "cl", dict(smile=.8, look=.6), sfx="chime", svg=machine("乾燥", "0分")),
    RC("00", "セーターが、[ちいさい]！！", "အနွေးထည် သေးသွားပြီ!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05), svg=sweater(False)),
    RC("14", "[ちぢんじゃった]……！", "ကျုံ့သွားပြီ…!", dict(SAD, tears=1), svg=sweater(False), sfx="fall"),
    OJ("15", "ウールは、ちぢみますからね。", "သိုးမွေးက ကျုံ့တတ်တယ်လေ။", dict(smile=.3, worry=.6, tilt=4)),
    RC("16", "[元《もと》にもどりますか]？", "မူလအတိုင်း ပြန်ဖြစ်နိုင်မလား?", dict(SAD, eye=1.15, brow=.8), svg=sweater(False)),
    OJ("17", "……むりですね。", "…မဖြစ်နိုင်တော့ဘူး။", dict(shut=1, smile=0, brow=-.1), post=.5),
    RC("30", "ミオが編《あ》んでくれたのに……。どうしよう。", "Mio က ထိုးပေးထားတာကို… ဘယ်လိုလုပ်ရပါ့။", dict(SAD, lookup=-.6), svg=sweater(False), post=.4),
    NR("အဲဒီအချိန်မှာ Mio ဆီက ဖုန်းလာတယ်။ 📱", "cl", dict(SHOCK), sfx="ring", pose={R: "phone_ear"}),
    PH("18", M, "セーター、どう？ 今《いま》、そっちに行《い》くね！", "အနွေးထည် ဘယ်လိုလဲ? အခု အဲဒီကို လာခဲ့မယ်နော်!", dict(HAP)),
    PH("19", R, "えっ！ 今《いま》！？ だ、大事《だいじ》にしてるよ！", "ဟာ! အခု!? တ… တန်ဖိုးထားပြီး သိမ်းထားပါတယ်!", dict(SHOCK), bg="cl"),
    RC("20", "すみません、その犬《いぬ》、[寒《さむ》そうですね]！", "တစ်ဆိတ်လောက်၊ အဲဒီခွေးလေး ချမ်းနေပုံပဲနော်!", dict(smile=.8, brow=.6, sweat=1), svg=dog(False), sfx="boing"),
    OJ("21", "ポチですか？ ……おお、ぴったりだ！", "Pochi လား? …အိုး၊ ကွက်တိပဲ!", dict(happy=1, smile=1, bounce=.5), svg=dog(True), sfx="chime"),
    two("22", M, "おまたせ！ あっ、かわいいワンちゃん！", "စောင့်ရတာ ကြာသွားလား! ဟယ်၊ ချစ်စရာ ခွေးလေး!", dict(smile=.7, sweat=1, look=.5), dict(happy=1, smile=1), svg=dog(True, 540, 455, .62), enter={M: (1250, .8)}),
    two("23", M, "……あれ？ セーターに「リオ」って書《か》いてある。", "…ဟင်? အနွေးထည်ပေါ်မှာ “Rio” လို့ ရေးထားတယ်။", dict(SHOCK), dict(smile=0, brow=.7, eye=1.15, lookup=-.6, tilt=-5), svg=dog(True, 540, 455, .62), sfx="don"),
    RC("24", "こ、この犬《いぬ》の名前《なまえ》も、[リオ]なんです！", "ဒ… ဒီခွေးရဲ့ နာမည်ကလည်း Rio ပါ!", dict(smile=.6, sweat=1, worry=.8, brow=.8, shake=.3), svg=dog(True)),
    OJ("25", "いいえ、この子《こ》は、ポチです。", "မဟုတ်ပါဘူး၊ ဒီကောင်လေးက Pochi ပါ။", dict(smile=.5, shut=1), svg=dog(True), post=.5, sfx="step"),
    V("26", M, shot="mio", jp="リオ〜？", mm="Rio ရေ~?", bg="cl", ex={M: dict(smile=1, shut=1, brow=-.1, tilt=-7)}, post=.4, zoom=(1.3, 1.1)),
    dict(RC("27", "……ワン！", "…ဝုတ်!", dict(SAD, tears=1, smile=.6, nod=8), sfx="boing"), post=.8),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော လျှော်ရင်း အင်္ကျီ ကျုံ့သွားဖူးလား? 👇<br>1 = ဖူးတယ်　2 = မဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("コインランドリーで使《つか》う言葉《ことば》！",
         [("使《つか》い方《かた》を教《おし》えてください", "သုံးနည်း သင်ပေးပါ 🧺"),
          ("あと何分《なんぷん》ですか", "ဘယ်နှမိနစ် ကျန်သေးလဲ ⏱️"),
          ("乾燥機《かんそうき》に入《い》れないで", "အခြောက်ခံစက်ထဲ မထည့်နဲ့ 🚫"),
          ("ちぢんじゃった", "ကျုံ့သွားပြီ 🧶")])
