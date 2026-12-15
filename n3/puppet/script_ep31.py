"""Puppet EP.31 — 回転ずしで大失敗！？ (Claude's script in Ye's style). Rio washes his hands with the tea water and eats another guest's order; twist: he said うん、うん to treating Mio. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import math, os, wave
import numpy as np
OUT = "puppet_ep31.mp4"
MUSIC = None
BG = {"two": ("rm_bg_kitchen.png", 3), "cu": ("rm_bg_kitchen.png", 7), "scenes": {"sh": "rm_bg_kitchen.png", "rm": "pp_bg_room.png", "st": "pp_bg_park.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် ဆူရှီဆိုင်က<br>ဒီခလုတ်ကို နှိပ်လိုက်ရင်…? 😱🍣"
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
def _plate(x, y, top, sc=1.0, rim="#d8362a"):
    """one plate with two pieces of sushi"""
    s = "<g transform='translate(%.1f %.1f) scale(%.3f)'><ellipse cx='0' cy='14' rx='78' ry='22' fill='%s' %s/><ellipse cx='0' cy='11' rx='58' ry='14' fill='#fff'/>" % (x, y, sc, rim, LN)
    for dx in (-26, 26):
        s += ("<rect x='%d' y='-10' width='46' height='22' rx='10' fill='#fffdf6' %s/><rect x='%d' y='-20' width='56' height='17' rx='8' fill='%s' %s/>"
              % (dx - 23, LN, dx - 28, top, LN))
    return s + "</g>"
def lane(lt, t):
    """the conveyor belt along the bottom"""
    s = "<rect x='-20' y='528' width='1120' height='90' fill='#4a4f5c' %s/><path d='M -20 540 H 1100' stroke='#8a90a0' stroke-width='6'/>" % LN
    cols = ("#ff8a5c", "#ffd23f", "#e8463c", "#ff8a5c", "#f6a5b5")
    for i in range(7):
        k = int((t * 70 + i * 190) // 1330)
        x = (t * 70 + i * 190) % 1330 - 120
        s += _plate(x, 562, cols[(i + k) % 5])
    return s
def _pop(lt, x=890, y=260):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))
def tap(lt, t):
    """the hot water tap on the counter"""
    s = _pop(lt, 890, 290) + "<rect x='-130' y='-140' width='260' height='270' rx='18' fill='#f4f1ea' %s/>" % LN
    s += "<text x='0' y='-92' font-size='40' fill='#d8362a' %s>熱湯　♨</text>" % JF
    s += "<circle cx='0' cy='-20' r='50' fill='#20232c' %s/><text x='0' y='-6' font-size='38' fill='#fff' %s>押</text>" % (LN, JF)
    s += "<rect x='-22' y='40' width='44' height='26' rx='5' fill='#aab0bd' %s/>" % LN
    for i in range(3):
        d = (t * 1.3 + i / 3) % 1
        s += "<path d='M %d %.0f q 14 -16 0 -32 q -14 -16 0 -32' stroke='#fff' stroke-width='9' fill='none' stroke-linecap='round' opacity='%.2f'/>" % (-40 + i * 40, 130 - d * 40, 1 - d)
    return s + "</g>"
def towel(lt, t):
    s = _pop(lt, 890, 310) + "<rect x='-120' y='-50' width='240' height='100' rx='48' fill='#fff' %s/><path d='M -60 -50 q 26 50 0 100 M 60 -50 q 26 50 0 100' stroke='#9fc8ee' stroke-width='8' fill='none'/>" % LN
    return s + "<text x='0' y='108' font-size='40' fill='#222' stroke='#fff' stroke-width='8' paint-order='stroke' %s>おしぼり</text></g>" % JF
def tablet(lt, t):
    s = _pop(lt, 890, 270) + "<rect x='-150' y='-135' width='300' height='260' rx='20' fill='#2f3440' %s/><rect x='-130' y='-115' width='260' height='220' rx='8' fill='#fff'/>" % LN
    s += "<text x='0' y='-72' font-size='34' fill='#333' %s>ご注文</text>" % JF
    for i, (nm, c) in enumerate((("まぐろ", "#e8463c"), ("サーモン", "#ff8a5c"), ("たまご", "#ffd23f"))):
        y = -50 + i * 46
        s += "<rect x='-112' y='%d' width='224' height='38' rx='10' fill='%s'/><text x='0' y='%d' font-size='27' fill='#222' %s>%s</text>" % (y, c, y + 29, JF, nm)
    return s + "</g>"
def order_plate(lt, t):
    """another guest's order arriving on the upper lane"""
    x = 1200 - min(1, lt / .9) * 310
    s = "<g transform='translate(%.0f 250)'><rect x='-135' y='48' width='270' height='24' rx='10' fill='#aab0bd' %s/>" % (x, LN)
    s += _plate(0, 22, "#ff8a5c", 1.35, "#3a7bd5")
    return s + "<rect x='-80' y='-100' width='160' height='62' rx='14' fill='#ffe45c' %s/><text x='0' y='-56' font-size='38' fill='#222' %s>3番 様</text></g>" % (LN, JF)
def back_no(lt, t):
    s = _pop(lt, 890, 280) + _plate(0, 30, "#ff8a5c", 1.3, "#3a7bd5")
    return s + "<circle cx='0' cy='0' r='135' fill='none' stroke='#d8362a' stroke-width='18'/><path d='M -96 -96 L 96 96' stroke='#d8362a' stroke-width='18'/></g>"
def stack(n, label=""):
    def draw(lt, t):
        s = _pop(lt, 890, 330)
        for i in range(n):
            s += "<ellipse cx='0' cy='%d' rx='92' ry='20' fill='%s' %s/>" % (60 - i * 22, "#3a7bd5" if i % 2 else "#d8362a", LN)
        if label:
            s += "<text x='0' y='%d' font-size='44' fill='#222' stroke='#fff' stroke-width='9' paint-order='stroke' %s>%s</text>" % (60 - n * 22 - 26, JF, label)
        return s + "</g>"
    return draw
def otoro(lt, t):
    s = _pop(lt, 890, 260) + "<rect x='-150' y='-135' width='300' height='260' rx='20' fill='#2f3440' %s/><rect x='-130' y='-115' width='260' height='220' rx='8' fill='#fff'/>" % LN
    s += "<text x='0' y='-62' font-size='40' fill='#333' %s>一番高いの</text>" % JF + _plate(0, -6, "#f6a5b5", 1.0, "#c9a227")
    return s + "<text x='0' y='82' font-size='42' fill='#d8362a' %s>× たくさん</text></g>" % JF
def cup(lt, t):
    s = _pop(lt, 890, 310) + "<path d='M -62 -60 h 124 l -12 130 h -100 z' fill='#7fae7a' %s/><ellipse cx='0' cy='-60' rx='62' ry='14' fill='#c8dc8a' %s/>" % (LN, LN)
    for i in range(3):
        d = (t * .9 + i / 3) % 1
        s += "<path d='M %d %.0f q 12 -14 0 -28 q -12 -14 0 -28' stroke='#fff' stroke-width='8' fill='none' stroke-linecap='round' opacity='%.2f'/>" % (-30 + i * 30, -82 - d * 30, 1 - d)
    return s + "</g>"
def shop(*props):
    """the belt plus any props"""
    def draw(lt, t):
        return "".join(p(lt, t) for p in props) + lane(lt, t)
    return draw
def V(n, who, **k):
    return dict(who=who, v="t31_" + n, gain=G("t31_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("rm" if who == M else "st"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def RC(n, jp, mm, ex, prop=(), **k):   # Rio close-up in the sushi shop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg="sh", ex={R: ex}, svg=shop(*prop), **k)
def ST(n, jp, mm, ex, prop=(), **k):   # shop staff
    return V(n, D, shot="dad", jp=jp, mm=mm, bg="sh", ex={D: ex}, svg=shop(*prop), **k)
def NR(mm, bg, ex, dur=1.8, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, prop=(), **k):    # Rio + Mio together, in person only
    return V(n, who, shot="two", jp=jp, mm=mm, bg="sh", ex={R: r, M: m}, svg=shop(*prop), **k)
def burn(**k):
    return RC("00", "あちちちち！！", "ပူ ပူ ပူ!!!", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=(tap,), sfx="don", zoom=(1.35, 1.05), **k)
EP = [
    # cold open: the trouble first
    burn(),
    NR("မိနစ် ၁၀ အရင်က… Mio ဆီက ဖုန်းလာတယ်။", "st", dict(smile=.8), pose={R: "phone_ear"}, sfx="ring"),
    PH("01", M, "リオ、今日《きょう》は回転《かいてん》ずしに行《い》くんでしょ？", "Rio၊ ဒီနေ့ kaiten-zushi (လည်နေတဲ့ ဆူရှီဆိုင်) သွားမှာဆို?", dict(smile=.7, tilt=-4)),
    PH("02", M, "黒《くろ》いボタンは、お茶《ちゃ》のお湯《ゆ》だから、気《き》をつけてね。", "ခလုတ်အနက်က လက်ဖက်ရည်ဖျော်ဖို့ ရေနွေးနော်၊ သတိထား။", dict(smile=.3, brow=.8, tilt=-3)),
    PH("03", M, "あと、今日《きょう》は、リオのおごりで、いいよね？", "ပြီးတော့ ဒီနေ့ Rio ဒကာခံမယ်နော်?", dict(happy=.8, smile=1, tilt=6)),
    PH("04", R, "うん、いいよ、いいよ！", "အင်း ရပါတယ်၊ ရပါတယ်!", dict(smile=1, shut=1, nod=5)),
    NR("(ဘာမှ နားမထောင်ခဲ့ဘူး…)", "st", dict(HAP), sfx="twinkle"),
    RC("05", "わあ！ おすしが、回《まわ》ってる！", "ဝါး! ဆူရှီတွေ လည်နေတာပဲ!", dict(eye=1.3, brow=.8, smile=1, spark=1, look=-.5), sfx="chime"),
    RC("06", "まず、手《て》を洗《あら》おう。これかな？", "အရင်ဆုံး လက်ဆေးမယ်။ ဒါလား?", dict(smile=.9, look=.7, brow=.4), prop=(tap,), post=.2),
    burn(),
    NR("ရေနွေးပူနဲ့ လက်ဆေးလိုက်တယ်… ♨️", "sh", dict(SAD, tears=1), sfx="fall", svg=shop(tap)),
    ST("07", "お客様《きゃくさま》！ それは、お茶《ちゃ》のお湯《ゆ》です！", "Customer ခင်ဗျာ! အဲ့ဒါ လက်ဖက်ရည်အတွက် ရေနွေးပါ!", dict(eye=1.3, brow=1, worry=.6, smile=0), prop=(tap,)),
    ST("08", "手《て》は、おしぼりで拭《ふ》いてください。", "လက်ကို oshibori (ပုဝါစိုလေး) နဲ့ သုတ်ပါ။", dict(smile=.8, nod=3), prop=(towel,)),
    ST("09", "コップにお茶《ちゃ》の粉《こな》を入《い》れて、お湯《ゆ》を入《い》れてください。", "ခွက်ထဲ လက်ဖက်ခြောက်မှုန့် ထည့်ပြီးမှ ရေနွေး ထည့်ပါ။", dict(smile=.7, tilt=-3), prop=(cup,)),
    RC("10", "すみません……。[これは何《なん》ですか]？", "Sorry ပါ… ဒါကရော ဘာလဲခင်ဗျ?", dict(SAD, look=.6), prop=(tablet,)),
    ST("11", "注文《ちゅうもん》のタッチパネルです。ここで注文《ちゅうもん》できますよ。", "Order မှာတဲ့ touch screen ပါ။ ဒီကနေ မှာလို့ရပါတယ်။", dict(smile=.9, nod=3), prop=(tablet,)),
    NR("ဒါပေမဲ့… ဗိုက်က သိပ်ဆာနေပြီ 🤤", "sh", dict(smile=.8, eye=1.15), sfx="boing", svg=shop()),
    RC("12", "あっ、サーモンが来《き》た！ いただきま〜す！", "ဟာ၊ Salmon လာပြီ! စားလိုက်ပြီနော်~!", dict(HAP, bounce=.6), prop=(order_plate,), sfx="twinkle"),
    ST("13", "あ！ それは、ほかのお客様《きゃくさま》の注文《ちゅうもん》です！", "ဟာ! အဲ့ဒါ တခြား customer မှာထားတာပါ!", dict(eye=1.3, brow=1, worry=.8, smile=0, shake=.4), sfx="don"),
    RC("14", "えっ！？ [すみません、まちがえました]！", "ဟင်!? တောင်းပန်ပါတယ်၊ မှားယူမိသွားလို့!", dict(SHOCK, mouth=.5)),
    ST("15", "注文《ちゅうもん》のお皿《さら》には、番号《ばんごう》があります。よく見《み》てくださいね。", "မှာထားတဲ့ ပန်းကန်မှာ ခုံနံပါတ် ပါတယ်။ သေချာကြည့်ပါနော်။", dict(smile=.6, nod=3), prop=(order_plate,)),
    RC("16", "じゃあ、このお皿《さら》は、戻《もど》します！", "ဒါဆို ဒီပန်းကန်ကို ပြန်တင်လိုက်မယ်!", dict(smile=.7, brow=.6, sweat=1, look=-.7)),
    ST("17", "だめです！ [取《と》ったお皿《さら》は、戻《もど》さないでください]！", "မရပါဘူး! ယူပြီးသား ပန်းကန်ကို ပြန်မတင်ပါနဲ့!", dict(eye=1.25, brow=1, worry=.4, smile=0), prop=(back_no,), sfx="buzz"),
    NR("ကိုယ်စားလိုက်ရတယ်… ပြီးတော့ ထပ်စားတယ် 🍣🍣🍣", "sh", dict(HAP), sfx="twinkle", svg=shop(stack(5))),
    RC("18", "ふう、おいしかった！ [お会計《かいけい》をおねがいします]！", "ဟူး၊ ကောင်းလိုက်တာ! ငွေရှင်းပါမယ်ခင်ဗျာ!", dict(HAP), prop=(stack(6),)),
    ST("19", "はい。お皿《さら》の数《かず》を数《かぞ》えますね。六皿《ろくさら》です。", "ဟုတ်ကဲ့။ ပန်းကန်အရေအတွက် ရေတွက်ပါမယ်။ ၆ ချပ်ပါ။", dict(smile=.9, nod=3), prop=(stack(6, "6皿"),)),
    RC("20", "六皿《ろくさら》なら、安《やす》い！ よかった〜。", "၆ ချပ်ဆို ဈေးသက်သာတယ်! တော်ပါသေးရဲ့~", dict(smile=1, shut=1, nod=4), prop=(stack(6, "6皿"),)),
    # the twist
    two("21", M, "おまたせ〜！ もう、おなかすいた〜！", "လာပြီနော်~! ဗိုက်ဆာလှပြီ!", dict(eye=1.25, brow=.8, look=.7, smile=.3), dict(happy=1, smile=1, look=-.4), prop=(stack(6, "6皿"),), enter={M: (1250, .9)}, sfx="chime"),
    two("22", R, "えっ、ミオも来《き》たの！？", "ဟင်၊ Mio လည်း လာတာလား!?", dict(SHOCK, look=.7), dict(smile=.8, look=-.6, tilt=5)),
    two("23", M, "今日《きょう》はリオのおごりでしょ？ 一番《いちばん》高《たか》いの、食《た》べよう！", "ဒီနေ့ Rio ဒကာခံမှာဆို? ဈေးအကြီးဆုံးဟာ စားကြမယ်!", dict(eye=1.3, brow=1, sweat=1, smile=0, look=.7), dict(spark=1, smile=1, happy=1, look=-.5), prop=(otoro,)),
    two("24", R, "だれが、そんなこと言《い》ったの！？", "ဘယ်သူက အဲ့လိုပြောလို့လဲ!?", dict(SHOCK, mouth=.6, shake=.8), dict(smile=.5, brow=.5, look=-.7), prop=(otoro,)),
    two("25", M, "電話《でんわ》で「いいよ」って言《い》ったじゃん。", "ဖုန်းထဲမှာ “ရပါတယ်” လို့ ပြောခဲ့တယ်လေ။", dict(eye=1.2, brow=.7, smile=0, sweat=1, look=.6), dict(smile=.7, brow=.9, tilt=-6, look=-.7), prop=(otoro,), sfx="don"),
    dict(RC("26", "（心《こころ》の声《こえ》）ぜんぜん、聞《き》いてなかった……。", "(စိတ်ထဲက) လုံးဝ နားမထောင်ခဲ့ဘူး…", dict(SAD)), inner=1),
    V("27", M, shot="mio", jp="じゃあ、一番《いちばん》高《たか》いの、たくさん注文《ちゅうもん》！", mm="ဒါဆို ဈေးအကြီးဆုံးဟာ အများကြီး မှာလိုက်ပြီ!", bg="sh", ex={M: dict(happy=1, smile=1, spark=1, tilt=-8)}, svg=shop(otoro), sfx="beep", post=.0),
    dict(RC("28", "待《ま》って〜〜〜！！", "နေဦး~~~!!", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=(otoro,), zoom=(1.35, 1.1)), gap=.1),
    NR("ခဏအကြာ… ပန်းကန်တွေ တောင်လိုပုံသွားတယ် 😇", "sh", dict(SAD), dur=2.2, sfx="fall", svg=shop(stack(12, "16皿"))),
    RC("29", "ぼくは……お茶《ちゃ》だけで、おなかいっぱいです。", "ကျွန်တော်ကတော့… ရေနွေးကြမ်းနဲ့တင် ဗိုက်ပြည့်ပါပြီ။", dict(SAD, smile=.3, tears=1), prop=(cup,), post=.6),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော kaiten-zushi စားဖူးလား? 👇<br>1 = စားဖူးတယ်　2 = မစားဖူးသေးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("回転《かいてん》ずしで使《つか》う言葉《ことば》！",
         [("これは何《なん》ですか", "ဒါ ဘာလဲခင်ဗျ 🤔"),
          ("すみません、まちがえました", "တောင်းပန်ပါတယ်၊ မှားသွားလို့ 🙏"),
          ("取《と》ったお皿《さら》は戻《もど》さないでください", "ယူပြီးသား ပန်းကန် ပြန်မတင်ပါနဲ့ 🚫"),
          ("お会計《かいけい》をおねがいします", "ငွေရှင်းပါမယ် 💴")])
