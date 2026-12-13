"""Puppet EP.29 — 放置自転車で大失敗！？ (Claude's script in Ye's style). Rio parks by the station "just five minutes"; twist: Mio's bike is in the storage yard too. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep29.mp4"
MUSIC = None
BG = {"two": ("bk_bg_yard.png", 3), "cu": ("bk_bg_yard.png", 7), "scenes": {"st": "bk_bg_station.png", "yd": "bk_bg_yard.png", "rm": "pp_bg_room.png", "mr": "pp_bg_cafe.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် ဘူတာရှေ့မှာ<br>စက်ဘီး ၅ မိနစ်ပဲ ရပ်ထားရင်…? 😱🚲"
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
def _bike(x, y, sc, col, tag=""):
    s = ("<g transform='translate(%.0f %.0f) scale(%.3f)' fill='none' stroke-linecap='round'>"
         "<circle cx='-90' cy='0' r='62' stroke='#2f3340' stroke-width='13'/><circle cx='90' cy='0' r='62' stroke='#2f3340' stroke-width='13'/>"
         "<path d='M -90 0 L -30 -78 L 56 -78 L 10 0 Z M -30 -78 L 10 0 M 56 -78 L 90 0 M 56 -78 L 46 -122 L 80 -128 M -30 -78 L -40 -108 M -60 -112 H -16' stroke='%s' stroke-width='14'/>"
         "<rect x='66' y='-118' width='66' height='42' fill='#e9e2d2' stroke='#3b2a24' stroke-width='5'/>") % (x, y, sc, col)
    if tag:
        s += "<rect x='-62' y='-60' width='124' height='52' rx='10' fill='#fff' stroke='#3b2a24' stroke-width='4'/><text x='0' y='-21' font-size='36' fill='#d6336c' %s>%s</text>" % (JF, tag)
    return s + "</g>"
def pink_bike(x=885, y=360, sc=1.0):
    def draw(lt, t):
        return _bike(x, y, sc * (.6 + .4 * min(1, lt / .3)), "#ff6fa0", "ミオ♡")
    return draw
def my_bike(lt, t):
    return _bike(890, 360, .6 + .4 * min(1, lt / .3), "#3a7bd5", "リオ")
def empty(lt, t):
    """where the bike was: dashed outline and a big question mark"""
    k = min(1, lt / .3)
    return ("<g transform='translate(890 300) scale(%.2f)'><g fill='none' stroke='#d8362a' stroke-width='8' stroke-dasharray='18 14'><circle cx='-80' cy='40' r='56'/><circle cx='80' cy='40' r='56'/></g>"
            "<text x='0' y='-40' font-size='150' fill='#d8362a' %s>?</text></g>") % (.5 + .5 * k, JF)
def notice(lt, t):
    k = min(1, lt / .3)
    return ("<g transform='translate(890 280) rotate(-5) scale(%.2f)'><rect x='-140' y='-150' width='280' height='300' rx='12' fill='#ffe45c' %s/>"
            "<text x='0' y='-84' font-size='44' fill='#d8362a' %s>お知らせ</text><text x='0' y='-10' font-size='34' fill='#222' %s>放置自転車を</text>"
            "<text x='0' y='40' font-size='34' fill='#222' %s>撤去しました</text><text x='0' y='112' font-size='30' fill='#222' %s>→ 自転車保管所</text></g>") % (.4 + .6 * k, LN, JF, JF, JF, JF)
def taiyaki(lt, t):
    k = min(1, lt / .3); s = "<g transform='translate(890 300) scale(%.2f)'>" % (.5 + .5 * k)
    for dx, dy, r in ((-40, -60, -18), (40, -70, 14)):
        s += "<g transform='translate(%d %d) rotate(%d)'><path d='M -76 0 Q -20 -62 44 -18 L 84 -44 L 78 0 L 84 44 L 44 18 Q -20 62 -76 0 Z' fill='#d99a4a' %s/><circle cx='-42' cy='-10' r='7' fill='#3b2a24'/></g>" % (dx, dy, r, LN)
    return s + "<path d='M -100 -30 H 100 L 82 120 H -82 Z' fill='#f7efe0' %s/><text x='0' y='60' font-size='40' fill='#8a4a20' %s>たい焼き</text></g>" % (LN, JF)
def fee(lt, t):
    k = min(1, lt / .3)
    return ("<g transform='translate(890 260) scale(%.2f)'><rect x='-135' y='-110' width='270' height='220' rx='16' fill='#fff' %s/>"
            "<text x='0' y='-48' font-size='34' fill='#333' %s>撤去保管料</text><text x='0' y='40' font-size='68' fill='#d8362a' %s>5,000円</text>"
            "<text x='0' y='88' font-size='24' fill='#777' %s>※地域でちがいます</text></g>") % (.4 + .6 * k, LN, JF, JF, JF)
def V(n, who, **k):
    return dict(who=who, v="t29_" + n, gain=G("t29_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("mr" if who == M else "rm"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def RC(n, jp, mm, ex, bg="st", **k):   # Rio close-up
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def OJ(n, jp, mm, ex, bg="st", **k):   # station staff / yard staff close-up
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.8, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, **k):    # Rio + Mio together, in person only
    return V(n, who, shot="two", jp=jp, mm=mm, bg="yd", ex={R: r, M: m}, **k)
EP = [
    # cold open: the trouble first
    RC("00", "ぼくの自転車《じてんしゃ》が、ない！！", "ငါ့စက်ဘီး မရှိတော့ဘူး!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05), svg=empty),
    NR("မိနစ် ၄၀ အရင်က… Mio ဆီက ဖုန်းလာတယ်။", "rm", dict(smile=.8), pose={R: "phone_ear"}, sfx="ring"),
    PH("01", M, "ねえ、駅《えき》に行《い》くなら、たい焼《や》き買《か》ってきて！", "ဟေး၊ ဘူတာဘက် သွားရင် Taiyaki ဝယ်ခဲ့ပေး!", dict(HAP)),
    PH("02", R, "いいよ！ 自転車《じてんしゃ》で、すぐ行《い》くね！", "ရတယ်! စက်ဘီးနဲ့ ခဏလေး သွားလိုက်မယ်!", dict(smile=1, brow=.6, nod=3)),
    PH("03", M, "駅《えき》の前《まえ》に、[止《と》めちゃだめ]だよ。ぜったいだよ！", "ဘူတာရှေ့မှာ မရပ်ရဘူးနော်။ လုံးဝပဲ!", dict(smile=.3, brow=.8, tilt=-3)),
    PH("04", R, "はいはい、大丈夫《だいじょうぶ》！", "အေးပါ အေးပါ၊ စိတ်ချ!", dict(smile=1, shut=1, nod=4)),
    NR("ဘူတာ ရောက်ပြီ။ 🚉", "st", dict(smile=.9, spark=.5), sfx="chime"),
    RC("05", "すみません、[駐輪場《ちゅうりんじょう》はどこですか]？", "တစ်ဆိတ်လောက်၊ စက်ဘီးရပ်နားရာ ဘယ်မှာလဲ?", dict(smile=.6, brow=.6)),
    OJ("06", "あのビルのうらです。歩《ある》いて三分《さんぷん》ですよ。", "ဟို အဆောက်အအုံ နောက်မှာပါ။ လမ်းလျှောက် ၃ မိနစ်ပါ။", dict(smile=.8, nod=3)),
    dict(RC("07", "（心《こころ》の声《こえ》）三分《さんぷん》！？ 遠《とお》いなあ……。", "(စိတ်ထဲက) ၃ မိနစ်!? ဝေးလိုက်တာ…", dict(worry=.6, sweat=1, look=.6, smile=0)), inner=1),
    dict(RC("08", "（心《こころ》の声《こえ》）五分《ごふん》だけなら、ここでいいよね！", "(စိတ်ထဲက) ၅ မိနစ်ပဲဆို ဒီမှာ ရပ်လည်း ရပါတယ်!", dict(HAP), svg=my_bike), inner=1),
    NR("Taiyaki ဆိုင်မှာ လူတန်းအရှည်ကြီး…<br>မိနစ် ၃၀ ကြာသွားတယ်။ 🐟", "st", dict(smile=.6, shut=1, nod=6), sfx="twinkle", svg=taiyaki, dur=2.4),
    RC("09", "やった！ 焼《や》きたてだ！", "ရပြီ! ပူပူနွေးနွေးလေး!", dict(happy=1, smile=1, bounce=.5), svg=taiyaki),
    RC("00", "ぼくの自転車《じてんしゃ》が、ない！！", "ငါ့စက်ဘီး မရှိတော့ဘူး!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05), svg=empty),
    OJ("10", "お兄《にい》さん、どうしました？", "ညီလေး၊ ဘာဖြစ်လို့လဲ?", dict(eye=1.1, brow=.6, smile=.3, tilt=4)),
    RC("11", "[自転車《じてんしゃ》がなくなりました]！ ぬすまれました！", "စက်ဘီး ပျောက်သွားပါပြီ! အခိုးခံရပါပြီ!", dict(SHOCK, mouth=.6), svg=empty),
    OJ("12", "いいえ、このはり紙《がみ》を見《み》てください。", "မဟုတ်ဘူး၊ ဒီကပ်ထားတဲ့ စာရွက်ကို ကြည့်ပါ။", dict(smile=.3, nod=3), svg=notice),
    RC("13", "「てっきょ」……？ って、何《なん》ですか？", "“Tekkyo”…? ဆိုတာ ဘာလဲဟင်?", dict(worry=.7, brow=.8, tilt=8, smile=0, sweat=1), svg=notice),
    OJ("14", "持《も》っていった、という意味《いみ》です。[保管所《ほかんじょ》]にありますよ。", "သိမ်းသွားပြီလို့ ပြောတာ။ သိမ်းဆည်းထားတဲ့နေရာမှာ ရှိပါတယ်။", dict(smile=.6, tilt=-3), svg=notice),
    NR("အဲဒီအချိန် Mio ဆီက ဖုန်းထပ်လာတယ်။ 📱", "st", dict(SHOCK), sfx="ring", pose={R: "phone_ear"}),
    PH("15", M, "たい焼《や》き、まだ〜？", "Taiyaki မရသေးဘူးလား~?", dict(smile=.7, tilt=-6, brow=.4)),
    PH("16", R, "い、今《いま》！ まだ、ならんでるよ！", "အ… အခု! တန်းစီနေတုန်းပါ!", dict(SHOCK, wavy=1), bg="st"),
    NR("စက်ဘီး သိမ်းဆည်းရာနေရာ 🚲", "yd", dict(SAD), sfx="fall"),
    RC("17", "すみません、自転車《じてんしゃ》を[返《かえ》してもらえますか]。", "တစ်ဆိတ်လောက်၊ စက်ဘီး ပြန်ပေးလို့ ရမလား?", dict(SAD, smile=.3), bg="yd"),
    OJ("18", "自転車《じてんしゃ》のキーと、[身分証明書《みぶんしょうめいしょ》]はありますか？", "စက်ဘီးသော့နဲ့ ID ကတ် ပါလား?", dict(smile=.6, brow=.5), bg="yd"),
    RC("19", "はい、持《も》っています！", "ဟုတ်ကဲ့၊ ပါပါတယ်!", dict(smile=.8, brow=.6, nod=4), bg="yd"),
    OJ("20", "では、五千円《ごせんえん》です。", "ဒါဆို ယန်း ၅၀၀၀ ပါ။ (မြို့နယ်အလိုက် ကွာတယ်)", dict(smile=.9, shut=1), bg="yd", svg=fee, post=.3),
    RC("21", "ご、五千円《ごせんえん》！？ たい焼《や》きより高《たか》い！", "ငါ… ငါးထောင်!? Taiyaki ထက်တောင် ဈေးကြီးတယ်!", dict(SHOCK, tears=1, mouth=.6), bg="yd", svg=fee, sfx="don"),
    RC("22", "あれ？ このピンクの自転車《じてんしゃ》……。", "ဟင်? ဒီ ပန်းရောင် စက်ဘီးလေးက…", dict(eye=1.15, brow=.8, look=.7, smile=0), bg="yd", svg=pink_bike(), sfx="twinkle"),
    OJ("23", "それは、きのうの自転車《じてんしゃ》ですよ。", "အဲဒါက မနေ့က သိမ်းလာတဲ့ စက်ဘီးပါ။", dict(smile=.7, tilt=4), bg="yd", svg=pink_bike()),
    two("24", M, "すみません、自転車《じてんしゃ》を返《かえ》して……あっ！", "တစ်ဆိတ်လောက်၊ စက်ဘီး ပြန်ပေး… အာ!", dict(eye=1.3, brow=.9, look=.6, smile=0), dict(smile=.7, look=-.3), svg=pink_bike(545, 500, .55), enter={M: (1250, .9)}),
    two("25", R, "ミオ！？ これ、ミオの自転車《じてんしゃ》？", "Mio!? ဒါ Mio ရဲ့ စက်ဘီးလား?", dict(eye=1.25, brow=1, look=.7, smile=.2), dict(SHOCK, look=-.7), svg=pink_bike(545, 500, .55), sfx="don"),
    two("26", R, "「ぜったいだよ」って言《い》ったの、だれかな〜？", "“လုံးဝနော်” လို့ ပြောခဲ့တာ ဘယ်သူပါလိမ့်~?", dict(smile=1, brow=-.1, look=.7, tilt=-6), dict(sweat=1, worry=.8, smile=.2, lookup=-.5), svg=pink_bike(545, 500, .55)),
    V("27", M, shot="mio", jp="ご……五分《ごふん》だけだったの！", mm="ငါ… ငါက ၅ မိနစ်ပဲ ရပ်တာပါ!", bg="yd", ex={M: dict(shut=1, blush=1.2, sweat=1, worry=.7, smile=.3, shake=.3)}, sfx="boing"),
    OJ("28", "はい、二人《ふたり》で、一万円《いちまんえん》です。", "ကဲ၊ နှစ်ယောက်ပေါင်း ယန်း ၁၀၀၀၀ ပါ။", dict(smile=1, shut=1, nod=4), bg="yd", post=.4, sfx="chime"),
    V("29", M, shot="mio", jp="リオ、おねがい♡", mm="Rio ရေ… ကူညီပါဦးနော် ♡", bg="yd", ex={M: dict(happy=1, smile=1, blush=1, tilt=-9)}, sfx="heart", zoom=(1.3, 1.1)),
    dict(RC("30", "ええ〜〜〜！？", "ဟာ~~~!?", dict(SHOCK, mouth=.9, shake=1), bg="yd", sfx="fall"), post=.8),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော စက်ဘီး အသိမ်းခံရဖူးလား? 👇<br>1 = ဖူးတယ်　2 = မဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("自転車《じてんしゃ》で使《つか》う言葉《ことば》！",
         [("駐輪場《ちゅうりんじょう》はどこですか", "စက်ဘီးရပ်နားရာ ဘယ်မှာလဲ 🅿️"),
          ("止《と》めちゃだめ", "မရပ်ရဘူး 🚫"),
          ("自転車《じてんしゃ》がなくなりました", "စက်ဘီး ပျောက်သွားပါပြီ 🚲"),
          ("返《かえ》してもらえますか", "ပြန်ပေးလို့ ရမလား 🙏")])
