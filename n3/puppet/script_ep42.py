"""Puppet EP.42 — 大丈夫です part 2 (Ye topic list 12/23, shorter format). Rio says 大丈夫です to the doctor and gets no medicine (part 1 = EP.18 konbini). AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep42.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဆေးခန်းမှာ 「大丈夫です」လို့ ပြောမိတာ… ဆေးမရဘူး 😱"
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
def pill(lt, t):
    s = _pop(lt, 890, 300)
    s += "<rect x='-110' y='-30' width='220' height='80' rx='40' fill='#ffffff' %s/><path d='M0 -30 h70 a40 40 0 0 1 0 80 h-70 z' fill='#e8553f' %s/>" % (LN, LN)
    return s + "<text y='-70' font-size='40' fill='#3b2a24' %s>💊 お薬</text></g>" % JF
def nopill(lt, t):
    s = pill(lt, t)[:-4]
    return s + "<line x1='-130' y1='-60' x2='130' y2='80' stroke='#d8362a' stroke-width='14' stroke-linecap='round'/></g>"
def sign(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-90' width='300' height='160' rx='16' fill='#ffffff' %s/><rect x='-150' y='-90' width='300' height='50' rx='16' fill='#2f9e6a' %s/>" % (LN, LN)
    s += "<text y='-52' font-size='34' fill='#ffffff' %s>内科 クリニック</text><path d='M-20 -20 h40 v30 h30 v40 h-30 v30 h-40 v-30 h-30 v-40 h30 z' fill='#d8362a'/>" % JF
    return s + "</g>"
def thermo(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-30' y='-140' width='60' height='220' rx='30' fill='#ffffff' %s/><circle cx='0' cy='90' r='44' fill='#d8362a' %s/><rect x='-10' y='-20' width='20' height='110' fill='#d8362a'/>" % (LN, LN)
    return s + "<text x='110' y='-20' font-size='46' fill='#d8362a' %s>38°C</text></g>" % JF
def say(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-170' y='-80' width='340' height='130' rx='24' fill='#ffffff' %s/><path d='M-30 50 l-20 40 l60 -40 z' fill='#ffffff' %s/>" % (LN, LN)
    return s + "<text y='-10' font-size='48' fill='#3b2a24' %s>大丈夫です</text><text y='28' font-size='26' fill='#8a7a72' %s>≠ お願いします</text></g>" % (JF, JF)
def V(n, who, **k):
    return dict(who=who, v="t42_" + n, gain=G("t42_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="st", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.0, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    dict(RC("00", "えええ〜！？ くすりが、もらえないの〜！？", "ဟာာ~!? ဆေး မရဘူးလား~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=nopill, sfx="buzz", zoom=(1.35, 1.05), bg="of")),
    ST("01", "リオさん、[「大丈夫《だいじょうぶ》です」は、「いりません」の 意味《いみ》に なりますよ]。", "Rio ခင်ဗျာ၊ 「大丈夫です」ဆိုတာ 'မလိုပါဘူး' ဆိုတဲ့ အဓိပ္ပာယ် ဖြစ်သွားတယ်နော်။", dict(smile=.4, tilt=-3), prop=say, bg="of", sfx="don"),
    NR("Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", "rm", dict(smile=.8, look=.7), svg=pill, sfx="step"),
    NR("ဒီနေ့ မနက်… 🤒", "rm", dict(smile=.8, look=.7), svg=thermo, sfx="step"),
    RC("02", "頭《あたま》が いたい……。 熱《ねつ》も ある……。 病院《びょういん》に いこう。", "ခေါင်းကိုက်တယ်… အဖျားလည်း ရှိတယ်… ဆေးခန်း သွားမယ်။", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=thermo),
    NR("ဆေးခန်းမှာ… 🏥", "of", dict(smile=.5, look=.7, worry=.3), svg=sign, sfx="step"),
    ST("03", "どうしましたか？ 熱《ねつ》は、何度《なんど》ですか？", "ဘာဖြစ်လို့လဲခင်ဗျာ? အဖျား ဘယ်လောက်ရှိလဲ?", dict(smile=.4, tilt=-3), bg="of", prop=sign),
    RC("04", "三十八度《さんじゅうはちど》です。 頭《あたま》も いたいです。", "၃၈ ဒီဂရီပါ။ ခေါင်းလည်း ကိုက်တယ်။", dict(SAD, mouth=.4, look=.6, smile=.2), bg="of", prop=thermo),
    ST("04b", "のどは いたく ないですか？ せきは？", "လည်ချောင်း မကိုက်ဘူးလား? ချောင်းဆိုးလား?", dict(smile=.4, tilt=-3), bg="of", prop=thermo),
    RC("04c", "のども 少《すこ》し いたいです。 せきは ないです。", "လည်ချောင်းလည်း နည်းနည်း ကိုက်တယ်။ ချောင်း မဆိုးဘူး။", dict(SAD, mouth=.4, look=.6, smile=.2), bg="of", prop=sign),
    ST("05", "かぜですね。 お薬《くすり》を 出《だ》しましょうか？", "အအေးပတ်တာပါ။ ဆေး ထုတ်ပေးရမလား?", dict(smile=.4, nod=3), bg="of", prop=pill),
    RC("06", "[大丈夫《だいじょうぶ》です]！", "ရပါတယ်!", dict(HAP, shut=0, mouth=.6, look=.6), bg="of", prop=say, sfx="twinkle"),
    ST("07", "わかりました。 お薬《くすり》は、なしで。 お大事《だいじ》に。", "ဟုတ်ကဲ့ပါခင်ဗျာ။ ဆေးမပါဘဲနော်။ ကျန်းမာပါစေ။", dict(smile=.4, tilt=-3), bg="of", prop=nopill),
    RC("08", "ありがとうございました……。 ……あれ？", "ကျေးဇူးတင်ပါတယ်… …ဟင်?", dict(smile=.5, brow=.6, look=.6, worry=.4), bg="of", prop=nopill, sfx="gata"),
    NR("အိမ်ပြန်ရောက်တော့… 🏠", "rm", dict(smile=.5, look=.7, worry=.3), svg=nopill, sfx="step"),
    two("09", M, "リオ、病院《びょういん》 どうだった？ くすり、もらった？", "Rio ရေ၊ ဆေးခန်း ဘယ်လိုလဲ? ဆေး ရခဲ့လား?", dict(SAD, look=.6), dict(smile=.4, brow=.6, look=-.6, tilt=-3), svg=pill),
    two("10", R, "「大丈夫《だいじょうぶ》です」って いったら、くすりは なしに なった……。", "「大丈夫です」လို့ ပြောလိုက်တော့ ဆေးမပါတော့ဘူး…", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), svg=say),
    two("11", M, "お薬《くすり》が ほしい ときは、[「お薬《くすり》を お願《ねが》いします」]だよ。", "ဆေးလိုချင်ရင်တော့ 「お薬をお願いします」လို့ ပြောရတာနော်။", dict(SAD, look=.6, smile=.2), dict(smile=.5, brow=.8, look=-.6, nod=3), svg=pill),
    dict(RC("12", "……大丈夫《だいじょうぶ》は、ほんとうに むずかしい……。", "…「大丈夫」က တကယ်ခက်တယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=say), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော 「大丈夫です」လို့ ပြောပြီး နောင်တရဖူးလား? 👇<br>1 = ရဖူးတယ်　2 = မရဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("大丈夫です part 2",
         [("大丈夫です", "မလိုပါဘူး ဆိုတဲ့ အဓိပ္ပာယ်ပါ 🙅"),
          ("お薬《くすり》を お願《ねが》いします", "ဆေးပေးပါ 💊"),
          ("熱《ねつ》が あります", "အဖျားရှိပါတယ် 🤒"),
          ("病院《びょういん》", "ဆေးရုံ/ဆေးခန်း 🏥")])
