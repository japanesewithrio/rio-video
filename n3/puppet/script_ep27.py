"""Puppet EP.27 — バスの整理券で大失敗！？ (Claude's script in Ye's style). Rio waits for number 5 to be called. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep27.mp4"
MUSIC = None
BG = {"two": ("bs_bg_in.png", 3), "cu": ("bs_bg_in.png", 7), "scenes": {"bi": "bs_bg_in.png", "bp": "bs_bg_stop.png", "cn": "bs_bg_end.png", "bk": "of_bg_office.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် ဘတ်စ်ကားမှာ<br>နံပါတ် ခေါ်မှာကို စောင့်နေရင်…? 😱🚌"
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
def ticket(lt, t):
    """the numbered fare ticket, popping up beside Rio"""
    k = min(1, lt / .3)
    return ("<g transform='translate(850 300) rotate(-7) scale(%.2f)'><rect x='-105' y='-130' width='210' height='260' rx='14' fill='#fffbe8' %s/>"
            "<text x='0' y='-72' font-size='40' fill='#333' %s>整理券</text><text x='0' y='80' font-size='150' fill='#c0392b' %s>5</text></g>") % (.4 + .6 * k, LN, JF, JF)
def board(i0, i1):
    """fare board at the front of the bus: the price under number 5 goes up"""
    def draw(lt, t):
        i = i0 + int(max(0, min(i1 - i0, (lt - 1.2) / 1.1))) if i1 > i0 else i0
        price = ("200", "300", "480", "720", "980")[i]
        s = "<rect x='760' y='80' width='290' height='230' rx='16' fill='#1f2430' %s/>" % LN
        s += "<text x='905' y='128' font-size='34' fill='#fff' %s>運賃表</text>" % JF
        s += "<rect x='780' y='148' width='250' height='140' rx='10' fill='#2f3a52'/>"
        s += "<text x='830' y='238' font-size='62' fill='#ffd23f' %s>5</text><text x='950' y='238' font-size='56' fill='#ff7a6a' %s>%s円</text>" % (JF, JF, price)
        return s
    return draw
def button(lit):
    """the stop button"""
    def draw(lt, t):
        on = lit and (lit == 2 or lt > .35)
        s = "<rect x='800' y='150' width='210' height='250' rx='26' fill='#f2c200' %s/>" % LN
        s += "<circle cx='905' cy='250' r='66' fill='%s' %s/>" % ("#ff3b2f" if on else "#a8554f", LN)
        if on:
            s += "<circle cx='905' cy='250' r='%.0f' fill='none' stroke='#ff3b2f' stroke-width='10' opacity='.5'/>" % (82 + 10 * abs(np.sin(t * 6)))
        s += "<text x='905' y='372' font-size='34' fill='#333' %s>%s</text>" % (JF, "次、止まります" if on else "降車ボタン")
        return s
    return draw
def note(txt, col):
    def draw(lt, t):
        return ("<g transform='translate(860 340) rotate(-8)'><rect x='-130' y='-66' width='260' height='132' rx='12' fill='%s' %s/>"
                "<circle cx='0' cy='0' r='46' fill='#fff' opacity='.55'/><text x='0' y='16' font-size='46' fill='#333' %s>%s</text></g>") % (col, LN, JF, txt)
    return draw
def zzz(lt, t):
    s = "".join("<text x='%d' y='%.0f' font-size='%d' fill='#3b5bb8' %s opacity='%.2f'>Z</text>" % (700 + i * 70, 250 - i * 60 - 12 * np.sin(t * 3 + i), 54 + i * 18, JF, max(0, min(1, (lt - .3 * i) / .3))) for i in range(3))
    return s + ticket(9, t)
def V(n, who, **k):
    return dict(who=who, v="t27_" + n, gain=G("t27_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("nt" if who == M else "rm"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def BUS(n, who, jp, mm, r, p, bg="bi", **k):   # Rio + driver
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, staff=True, ex={R: r, M: p}, **k)
def RC(n, jp, mm, ex, bg="bi", **k):   # Rio close-up
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def NR(mm, bg, ex, dur=1.8, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
EP = [
    # cold open: the trouble first
    RC("00", "バスが、[止《と》まらない]！！", "ဘတ်စ်ကား မရပ်ဘူး!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05)),
    NR("မိနစ် ၃၀ အရင်က… Rio က Mio ဆီ ဖုန်းဆက်တယ်။", "rm", dict(smile=.8), pose={R: "phone_ear"}, sfx="ring"),
    PH("01", R, "ミオ！ 今日《きょう》は、一人《ひとり》でバスに乗《の》る！", "Mio! ဒီနေ့ ဘတ်စ်ကား တစ်ယောက်တည်း စီးမယ်!", dict(smile=.9, brow=.6, spark=.4)),
    PH("02", M, "すごい！ そっちのバスは、後《うし》ろから乗《の》って、[整理券《せいりけん》]を取《と》ってね。", "တော်လိုက်တာ! အဲဒီဘက်က ဘတ်စ်က နောက်ပေါက်ကတက်ပြီး နံပါတ်လက်မှတ် (整理券) ယူရတယ်နော်။", dict(smile=.7, tilt=3)),
    PH("03", R, "せいりけん？ 大丈夫《だいじょうぶ》、大丈夫《だいじょうぶ》！", "せいりけん? ရတယ် ရတယ်!", dict(HAP)),
    PH("04", M, "降《お》りるときは、[ボタンを押《お》して]ね。", "ဆင်းချင်ရင် ခလုတ်နှိပ်ရတယ်နော်။", dict(smile=.5, brow=.6, tilt=-3)),
    PH("05", R, "はいはーい！", "အေးပါ အေးပါ!", dict(smile=1, shut=1, nod=4)),
    NR("ဘတ်စ်ကား ရောက်လာပြီ။ 🚌", "bp", dict(smile=.9, spark=.5), sfx="chime"),
    BUS("06", M, "お客《きゃく》さん、[後《うし》ろから]乗《の》ってください。", "ဧည့်သည်ရေ၊ နောက်ပေါက်ကနေ တက်ပေးပါ။", dict(eye=1.2, brow=.8, smile=.2), dict(smile=.6, tilt=-3), bg="bp"),
    RC("07", "あっ、すみません！", "အာ၊ တောင်းပန်ပါတယ်!", dict(smile=.4, sweat=1, worry=.5), bg="bp"),
    RC("08", "整理券《せいりけん》……あった！ [五番《ごばん》]！", "နံပါတ်လက်မှတ်… တွေ့ပြီ! နံပါတ် ၅!", dict(smile=1, spark=.8, brow=.6, look=.6), svg=ticket, sfx="beep"),
    dict(RC("09", "（心《こころ》の声《こえ》）五番《ごばん》が呼《よ》ばれるまで、待《ま》つんだな。", "(စိတ်ထဲက) နံပါတ် ၅ ခေါ်တဲ့အထိ စောင့်ရမှာပေါ့။", dict(smile=.7, brow=.7, lookup=.8, tilt=4), svg=ticket), inner=1),
    RC("10", "あれ？ 五番《ごばん》のお金《かね》が、どんどん増《ふ》えてる！", "ဟင်? နံပါတ် ၅ ရဲ့ ပိုက်ဆံက တက်တက်လာနေတယ်!", dict(eye=1.2, brow=.9, smile=.1, look=.8, sweat=1), svg=board(0, 3)),
    NR("Rio က နံပါတ်ခေါ်မှာကို စောင့်ရင်း… 💤", "bi", dict(shut=1, smile=.6, nod=8, tilt=7), dur=2.2, svg=zzz, sfx="twinkle"),
    BUS("11", M, "次《つぎ》は、さくら大学《だいがく》前《まえ》です。", "နောက်မှတ်တိုင်က ဆာကူရာ တက္ကသိုလ်ရှေ့ပါ။", dict(shut=1, smile=.5, nod=7, tilt=6), dict(smile=.4)),
    RC("12", "むにゃ……。五番《ごばん》は、まだかな……。", "အင်း… ၅ မခေါ်သေးဘူးလား…", dict(shut=1, smile=.7, nod=9, tilt=8), svg=zzz),
    NR("မျက်လုံးဖွင့်လိုက်တော့… တက္ကသိုလ်ကို ကျော်သွားပြီ 😨", "bi", dict(eye=1.35, brow=1, smile=0, wavy=1, pale=.4), dur=2.2, sfx="fall"),
    RC("00", "バスが、[止《と》まらない]！！", "ဘတ်စ်ကား မရပ်ဘူး!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05)),
    BUS("13", M, "お客《きゃく》さん、降《お》りる人《ひと》は、[ボタンを押《お》してください]。", "ဧည့်သည်ရေ၊ ဆင်းမယ့်သူက ခလုတ်နှိပ်ပေးရပါတယ်။", dict(SHOCK), dict(smile=.4, brow=.7, tilt=4), svg=button(0)),
    BUS("14", R, "でも、五番《ごばん》は、まだ呼《よ》ばれていません！", "ဒါပေမဲ့ နံပါတ် ၅ မခေါ်ရသေးဘူးလေ!", dict(brow=.9, eye=1.2, mouth=.6, worry=.5), dict(smile=.3, brow=.8)),
    BUS("15", M, "……整理券《せいりけん》は、呼《よ》びません。", "…နံပါတ်လက်မှတ်ကို မခေါ်ပါဘူး။", dict(SAD, eye=1.2), dict(smile=0, eye=.75, brow=-.1), post=.5),
    RC("16", "じゃあ……[次《つぎ》、降《お》ります]！", "ဒါဆို… နောက်မှတ်တိုင် ဆင်းပါမယ်!", dict(brow=.8, eye=1.15, smile=.3, sweat=1), svg=button(1), sfx="chime", pose={R: "point"}),
    NR("ဒါပေမဲ့ နောက်မှတ်တိုင်က… နောက်ဆုံးဂိတ် (終点) ဖြစ်နေတယ်။", "bi", dict(SAD), dur=2.4),
    BUS("17", M, "終点《しゅうてん》です。九百八十円《きゅうひゃくはちじゅうえん》です。", "နောက်ဆုံးဂိတ်ပါ။ ၉၈၀ ယန်း ကျပါတယ်။", dict(SAD), dict(smile=.8, tilt=-3), svg=board(4, 4)),
    BUS("18", R, "[一万円《いちまんえん》]で、いいですか？", "ယန်း ၁ သောင်းတန်နဲ့ ရမလား?", dict(smile=.5, brow=.6, sweat=1), dict(smile=.3), svg=note("10000", "#c9b28a")),
    BUS("19c", M, "すみません、[両替《りょうがえ》]は千円札《せんえんさつ》だけなんです。", "တောင်းပန်ပါတယ်၊ ငွေစက္ကူဆိုရင် ၁၀၀၀ တန်ပဲ အကြွေလဲလို့ ရပါတယ်။", dict(SHOCK), dict(smile=.2, worry=.7), svg=note("10000", "#c9b28a")),
    RC("20", "ええっ！ ……あ、ポケットに[千円《せんえん》]あった！", "ဟာ!… အာ၊ အိတ်ကပ်ထဲမှာ ၁၀၀၀ တန် ရှိသေးတယ်!", dict(smile=.9, spark=.8, brow=.8), svg=note("1000", "#bcd6e8"), sfx="boing"),
    NR("ဘတ်စ်ပေါ်က ဆင်းပြီး Mio ဆီ ဖုန်းဆက်တယ်။", "cn", dict(SAD), pose={R: "phone_ear"}, sfx="ring"),
    PH("21", R, "ミオ……。ここ、どこ……？", "Mio… ဒါ ဘယ်နေရာလဲ…?", dict(SAD, mouth=.2), bg="cn"),
    PH("22", M, "えっ？ 何《なに》が見《み》える？", "ဟင်? ဘာတွေ မြင်ရလဲ?", dict(eye=1.15, brow=.7, smile=.3, tilt=4)),
    PH("23", R, "山《やま》と……[牛《うし》]。", "တောင်ရယ်… နွားရယ်။", dict(SAD, look=-.7), bg="cn"),
    PH("24", M, "牛《うし》！？ どうしてボタンを押《お》さなかったの！？", "နွား!? ခလုတ် ဘာလို့ မနှိပ်ခဲ့တာလဲ!?", dict(eye=1.3, brow=1, smile=.1, shake=.4)),
    PH("25", R, "番号《ばんごう》が呼《よ》ばれるのを、待《ま》ってた……。", "နံပါတ် ခေါ်မှာကို စောင့်နေတာ…", dict(SAD, blush=.6, look=.5), bg="cn"),
    PH("26", M, "整理券《せいりけん》は、[お金《かね》がわかる紙《かみ》]だよ。", "整理券 ဆိုတာ ဘယ်လောက်ပေးရမလဲ သိဖို့ စာရွက်ပါဟ။", dict(smile=.6, brow=.4, sweat=1, tilt=-4)),
    NR("နောက်နေ့… ဘဏ်မှာ 🏦", "bk", dict(smile=.3, look=.4), svg=note("5番", "#fffbe8"), dur=2.0, sfx="step"),
    V("27", D, shot="dad", jp="[番号札《ばんごうふだ》]、五番《ごばん》のお客《きゃく》さま〜。", mm="နံပါတ် ၅ ဧည့်သည်ကြီးခင်ဗျာ~", bg="bk", ex={D: dict(smile=.8, nod=4)}, sfx="chime"),
    RC("28", "よ……[呼《よ》ばれた]！！ 五番《ごばん》が、呼《よ》ばれた！！", "ခေါ်… ခေါ်ပြီ!! နံပါတ် ၅ ကို ခေါ်ပြီ!!", dict(tears=1, smile=1, mouth=.7, spark=1, brow=.9, bounce=.8), bg="bk", sfx="don", zoom=(1.3, 1.05), svg=note("5番", "#fffbe8")),
    V("29", D, shot="dad", jp="お、お客《きゃく》さま、泣《な》かないでください……。", mm="ဧ… ဧည့်သည်ကြီး၊ မငိုပါနဲ့ဗျာ…", bg="bk", ex={D: dict(eye=1.2, brow=.9, smile=.2, sweat=1, worry=.7)}),
    PH("30", R, "ミオ！ 今日《きょう》は、ちゃんと呼《よ》んでもらえたよ！", "Mio! ဒီနေ့တော့ သေချာ ခေါ်ပေးတယ်ဟ!", dict(HAP, tears=1), bg="bk"),
    dict(PH("31", M, "そこは[銀行《ぎんこう》]だからね！", "အဲဒါ ဘဏ်မို့လို့လေ!", dict(happy=1, smile=1, tilt=-6, bounce=.6, sweat=1)), post=.5),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော ဘတ်စ်ကားမှာ မှတ်တိုင် ကျော်ဖူးလား? 👇<br>1 = ဖူးတယ်　2 = မဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("バスで使《つか》う言葉《ことば》！",
         [("整理券《せいりけん》を取《と》ってください", "နံပါတ်လက်မှတ် ယူပေးပါ 🎫"),
          ("次《つぎ》、降《お》ります", "နောက်မှတ်တိုင် ဆင်းပါမယ်"),
          ("ボタンを押《お》してください", "ခလုတ် နှိပ်ပေးပါ 🔴"),
          ("両替《りょうがえ》できますか", "အကြွေ လဲလို့ ရမလား 💴")])
