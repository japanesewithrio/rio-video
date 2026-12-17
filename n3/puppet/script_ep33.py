"""Puppet EP.33 — 銭湯で大失敗！？ (Claude's script in Ye's style). Rio can't tell 男 from 女 and jumps into the bath unwashed; twist: the heater was only unplugged, so he unplugs it again. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep33.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"sh": "se_bg_lobby.png", "ba": "se_bg_bath.png", "rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် 銭湯 (ရေချိုးခန်း) မှာ<br>ယောက်ျားခန်း ဘယ်ဘက်လဲ!? 😱♨️"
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

def _pop(lt, x=890, y=290):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))
def noren(lt, t):
    s = _pop(lt, 890, 300)
    for x, k in ((-160, "男"), (10, "女")):
        s += "<rect x='%d' y='-190' width='150' height='330' rx='14' fill='#2f6f5e' %s/><text x='%d' y='20' font-size='125' fill='#fff' %s>%s</text>" % (x, LN, x + 75, JF, k)
    return s + "<text x='0' y='215' font-size='90' fill='#d8362a' stroke='#fff' stroke-width='10' paint-order='stroke' %s>？？</text></g>" % JF
def kanji(lt, t):
    s = _pop(lt, 890, 290) + "<rect x='-165' y='-185' width='330' height='380' rx='26' fill='#fffdf4' %s/>" % LN
    s += "<text x='0' y='20' font-size='215' fill='#222' %s>男</text>" % JF
    return s + "<text x='0' y='140' font-size='46' fill='#2a7de1' %s>田 ＋ 力</text></g>" % JF
def temp(lt, t):
    s = _pop(lt, 890, 290) + "<rect x='-155' y='-150' width='310' height='270' rx='28' fill='#22242c' %s/>" % LN
    s += "<text x='0' y='50' font-size='145' fill='#ff5a4f' opacity='%.2f' %s>42°</text>" % (.6 + .4 * abs(math_sin(t * 6)), JF)
    return s + "<text x='0' y='190' font-size='42' fill='#222' stroke='#fff' stroke-width='9' paint-order='stroke' %s>お湯の温度</text></g>" % JF
def cold(lt, t):
    s = _pop(lt, 890, 290) + "<rect x='-155' y='-150' width='310' height='270' rx='28' fill='#22242c' %s/>" % LN
    s += "<text x='0' y='50' font-size='145' fill='#69b7ff' %s>18°</text>" % JF
    return s + "<text x='0' y='190' font-size='42' fill='#222' stroke='#fff' stroke-width='9' paint-order='stroke' %s>20分後……</text></g>" % JF
def towel(lt, t):
    s = _pop(lt, 890, 310) + "<path d='M -150 0 q 75 -40 150 0 t 150 0 V 150 H -150 Z' fill='#7fd0e0' %s/>" % LN
    s += "<rect x='-100' y='-100' width='200' height='160' rx='20' fill='#fff' %s transform='rotate(-9)'/><path d='M -80 -30 H 70' stroke='#e0607e' stroke-width='14' transform='rotate(-9)'/>" % LN
    return s + "<text x='0' y='-145' font-size='105' fill='#d8362a' stroke='#fff' stroke-width='10' paint-order='stroke' %s>✕</text></g>" % JF
def soap(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-130' y='20' width='260' height='140' rx='60' fill='#ffc2d4' %s/>" % LN
    for i, (x, y, r) in enumerate(((-90, -60, 55), (20, -130, 75), (110, -40, 48), (-10, -10, 40))):
        s += "<circle cx='%d' cy='%.0f' r='%d' fill='#eaf7ff' opacity='.9' %s/>" % (x, y + 9 * math_sin(t * 3 + i), r, LN)
    return s + "</g>"
def milk(lt, t):
    s = _pop(lt, 890, 300) + "<path d='M -55 -190 H 55 V -130 C 55 -100 100 -90 100 -40 V 150 Q 100 180 70 180 H -70 Q -100 180 -100 150 V -40 C -100 -90 -55 -100 -55 -130 Z' fill='#c99a72' %s/>" % LN
    s += "<rect x='-100' y='0' width='200' height='95' fill='#fffdf4' %s/><text x='0' y='64' font-size='42' fill='#6b4226' %s>コーヒー</text></g>" % (LN, JF)
    return s
def plug(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-160' y='-190' width='150' height='210' rx='20' fill='#e9ecf2' %s/><circle cx='-110' cy='-90' r='14' fill='#3b2a24'/><circle cx='-60' cy='-90' r='14' fill='#3b2a24'/>" % LN
    s += "<path d='M 150 190 C 150 40 -20 210 -10 90' fill='none' stroke='#3b2a24' stroke-width='14' stroke-linecap='round'/><rect x='-55' y='10' width='95' height='85' rx='18' fill='#f2b233' %s/><path d='M -30 10 V -38 M 15 10 V -38' stroke='#3b2a24' stroke-width='13' stroke-linecap='round'/>" % LN
    return s + "<text x='40' y='-115' font-size='100' fill='#d8362a' stroke='#fff' stroke-width='10' paint-order='stroke' %s>！</text></g>" % JF
def plug2(lt, t):     # two-shot: between Rio and Mio
    return "<g transform='translate(540 250) scale(.52) translate(-890 -300)'>" + plug(lt, t) + "</g>"
def heater(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-140' y='-170' width='280' height='330' rx='30' fill='#b9c4d0' %s/><rect x='-105' y='-125' width='210' height='200' rx='18' fill='#4a4e5c' %s/>" % (LN, LN)
    s += "<text x='0' y='20' font-size='130' fill='#8fd3ff' %s>❄</text>" % JF
    return s + "<text x='0' y='222' font-size='46' fill='#222' stroke='#fff' stroke-width='9' paint-order='stroke' %s>ヒーター</text></g>" % JF
def math_sin(v):
    return float(np.sin(v))
def V(n, who, **k):
    return dict(who=who, v="t33_" + n, gain=G("t33_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("rm" if who == M else "st"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def RC(n, jp, mm, ex, prop=None, bg="ba", **k):   # Rio close-up
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="ba", **k):   # the bathhouse ojisan
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, **k):    # Rio + Mio together, in person only, at home
    return V(n, who, shot="two", jp=jp, mm=mm, bg="rm", ex={R: r, M: m}, **k)
def cold_open(**k):
    return RC("00", "えええ〜！？ どっちが男《おとこ》なの〜！？", "ဟာာ~!? ဘယ်ဟာက ယောက်ျားခန်းလဲ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=noren, bg="sh", sfx="buzz", zoom=(1.35, 1.05), **k)
EP = [
    cold_open(),
    NR("နာရီဝက် အရင်က… အိမ်က heater မပူတော့ဘူး။", "rm", dict(SAD), svg=heater, sfx="fall"),
    PH("01", R, "ミオ〜、ヒーターがつかないよ。寒《さむ》くて死《し》にそう……", "Mio~ heater မရဘူး။ အေးလွန်းလို့ သေတော့မယ်…", dict(SAD), bg="rm", sfx="ring"),
    PH("02", M, "じゃあ、銭湯《せんとう》に行《い》ったら？ 大《おお》きいお風呂《ふろ》だよ。", "ဒါဆို sento သွားပါလား။ အများသုံး ရေချိုးခန်းကြီးလေ။", dict(smile=.8, tilt=-4)),
    PH("03", M, "でもね、入《はい》る前《まえ》に、ちゃんと……", "ဒါပေမဲ့နော်၊ ရေကန်ထဲ မဝင်ခင် သေချာ…", dict(smile=.3, brow=.8, tilt=-3)),
    PH("04", R, "大《おお》きいお風呂《ふろ》！？ 今《いま》すぐ行《い》く！", "ရေချိုးကန်ကြီး!? အခုပဲ သွားမယ်!", dict(HAP, shut=0), bg="rm", post=.1),
    NR("(စကားဆုံးအောင် နားမထောင်ပြန်ဘူး…)", "st", dict(HAP), sfx="step"),
    cold_open(),
    RC("05", "すみません。[男湯《おとこゆ》はどっちですか]？", "Sorry ပါ။ ယောက်ျားခန်း ဘယ်ဘက်လဲခင်ဗျ?", dict(SAD, look=.6), prop=noren, bg="sh"),
    ST("06", "こっちですよ。「男《おとこ》」は、下《した》に「力《ちから》」がある方《ほう》です。", "ဒီဘက်ပါ။ “ယောက်ျား” က အောက်မှာ 力 (ခွန်အား) ပါတဲ့ကန်ဂျီပါ။", dict(smile=.9, nod=3), prop=kanji, bg="sh", sfx="chime"),
    RC("07", "なるほど！ じゃあ、力《ちから》がないぼくは……女湯《おんなゆ》？", "ဪ! ဒါဆို ခွန်အားမရှိတဲ့ ကျွန်တော်က… မိန်းမခန်းလား?", dict(smile=.4, brow=.8, look=.7, tilt=-6), prop=kanji, bg="sh"),
    ST("08", "ちがいます。", "မဟုတ်ပါဘူး။", dict(smile=.1, brow=.8), bg="sh", sfx="don"),
    RC("09", "よし、お風呂《ふろ》だ〜！ とうっ！", "ကဲ ရေချိုးမယ်~! ဟေး!", dict(HAP, bounce=1), sfx="twinkle"),
    NR("ဒိုင်း!! 💦 (အဝင်ဝကနေ ကန်ထဲ တန်းခုန်ချ)", "ba", dict(HAP, bounce=.6), dur=1.6, sfx="gata", quake=1),
    ST("10", "お客様《きゃくさま》！ [先《さき》に体《からだ》を洗《あら》ってください]！", "Customer! အရင် ကိုယ်ကို ဆေးပြီးမှ ဝင်ပါ!", dict(eye=1.3, brow=1, worry=.6, smile=0, shake=.5), prop=soap, sfx="don"),
    RC("11", "すみません！ 洗《あら》ってきました。ピカピカです！", "တောင်းပန်ပါတယ်! ဆေးပြီးပါပြီ။ ပြောင်လက်နေပြီ!", dict(HAP, shut=0), prop=soap),
    ST("12", "それから、[タオルは、お湯《ゆ》に入《い》れないでください]。", "ပြီးတော့ တဘက်ကို ရေပူထဲ မထည့်ပါနဲ့။", dict(smile=.7, brow=.6, tilt=-4), prop=towel),
    RC("13", "えっ、タオルさんも寒《さむ》いのに……", "ဟင်၊ တဘက်လေးလည်း ချမ်းနေတာကို…", dict(SAD), prop=towel, sfx="boing"),
    RC("14", "じゃあ、ぼくだけ入《はい》ります。……あつっ！ あつい、あつい、あつい！", "ဒါဆို ကျွန်တော်ပဲ ဝင်မယ်။ …ပူတယ်! ပူ၊ ပူ၊ ပူတယ်!", dict(SHOCK, mouth=.9, shake=1, bounce=.8), prop=temp, sfx="buzz", zoom=(1.3, 1.05)),
    RC("15", "すみません、[水《みず》を入《い》れてもいいですか]？", "Sorry ပါ၊ ရေအေး နည်းနည်း ထည့်လို့ရမလားခင်ဗျ?", dict(SAD, look=.6), prop=temp),
    ST("16", "少《すこ》しならいいですよ。少《すこ》しだけね。", "နည်းနည်းဆို ရပါတယ်။ နည်းနည်းပဲနော်။", dict(smile=.9, nod=3), prop=temp),
    NR("Rio ရဲ့ “နည်းနည်း” က မိနစ် ၂၀ ကြာတယ်…", "ba", dict(HAP), svg=cold, sfx="fall"),
    ST("17", "お客様《きゃくさま》……これはもう、プールです。", "Customer ခင်ဗျ… ဒါ ရေကူးကန် ဖြစ်သွားပါပြီ။", dict(droop=.8, smile=0, pale=.5, shake=.6, worry=.8), prop=cold, sfx="don"),
    NR("နောက်ဆုံးတော့ အားလုံး နွေးသွားပြီး… ♨️", "sh", dict(HAP), dur=1.5, svg=milk, sfx="chime"),
    RC("18", "ぷは〜！ お風呂《ふろ》のあとのコーヒー牛乳《ぎゅうにゅう》、最高《さいこう》〜！", "ဟူး~! ရေချိုးပြီး coffee milk သောက်ရတာ အကောင်းဆုံးပဲ~!", dict(HAP), prop=milk, bg="sh"),
    NR("အိမ်ပြန်ရောက်တော့… 🏠", "rm", dict(smile=1, spark=1), dur=1.5),
    # the twist
    two("19", M, "おかえり〜。リオ、ヒーター、直《なお》しておいたよ。", "ပြန်လာပြီလား~။ Rio၊ heater ပြင်ထားပေးပြီနော်။", dict(smile=1, look=.6), dict(happy=1, smile=1, look=-.6), sfx="chime"),
    two("20", R, "ほんとに！？ どこが壊《こわ》れてたの？", "တကယ်!? ဘယ်နေရာ ပျက်နေတာလဲ?", dict(eye=1.2, brow=.8, smile=.6, look=.6), dict(smile=.7, look=-.6, tilt=4)),
    two("21", M, "コンセントが、抜《ぬ》けてた。", "Plug က ပြုတ်နေတာ။", dict(smile=.4, look=.6), dict(eye=.9, brow=.3, smile=.2, look=-.7, tilt=-5), svg=plug2, sfx="don"),
    two("22", R, "……それだけ？", "…ဒါပဲလား?", dict(SHOCK, mouth=.4), dict(smile=.6, look=-.7), svg=plug2),
    two("23", M, "それだけ。これで、もう銭湯《せんとう》に行《い》かなくていいね。", "ဒါပဲ။ ဒါဆို sento သွားစရာ မလိုတော့ဘူးနော်။", dict(smile=.2, look=.6), dict(happy=1, smile=1, look=-.6, tilt=5)),
    dict(RC("24", "（心《こころ》の声《こえ》）……コーヒー牛乳《ぎゅうにゅう》……。", "(စိတ်ထဲက) …coffee milk လေး…", dict(SAD)), inner=1, bg="rm", sfx="fall"),
    NR("နောက်တစ်နေ့ ညမှာ…", "rm", dict(smile=.3), dur=1.5),
    PH("25", R, "ミオ〜、大変《たいへん》だよ。ヒーターがつかないんだ。", "Mio~ ဒုက္ခပဲ။ Heater မရပြန်ဘူး။", dict(smile=1, look=.5, brow=.6), bg="rm", sfx="ring"),
    PH("26", M, "……リオ。今《いま》、手《て》に何《なに》を持《も》ってるの？", "…Rio။ အခု လက်ထဲမှာ ဘာကိုင်ထားလဲ?", dict(eye=.9, brow=.7, smile=.3, tilt=-6)),
    RC("27", "……コンセント。", "…Plug။", dict(SHOCK, mouth=.4, smile=.5), prop=plug, bg="rm", sfx="don", post=.7),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော 銭湯 သွားဖူးလား? 👇<br>1 = သွားဖူးတယ်　2 = ရှက်သေးတယ်", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("銭湯《せんとう》で使《つか》う言葉《ことば》！",
         [("男湯《おとこゆ》はどっちですか", "ယောက်ျားခန်း ဘယ်ဘက်လဲ 🚹"),
          ("先《さき》に体《からだ》を洗《あら》ってください", "အရင် ကိုယ်ကို ဆေးပါ 🧼"),
          ("タオルは、お湯《ゆ》に入《い》れないでください", "တဘက်ကို ရေပူထဲ မထည့်ပါနဲ့ 🧖"),
          ("水《みず》を入《い》れてもいいですか", "ရေအေး ထည့်လို့ရမလား 💧")])
