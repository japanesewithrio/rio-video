"""Puppet EP.26 — ラーメン屋の食券で大失敗！？ (Claude's script in Ye's style). Rio presses the ticket button five times. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep26.mp4"
MUSIC = None
BG = {"two": ("rm_bg_seats.png", 3), "cu": ("rm_bg_seats.png", 8), "scenes": {"sh": "rm_bg_seats.png", "kt": "rm_bg_kitchen.png", "st": "pp_bg_street_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် ရာမန်ဆိုင်မှာ<br>ခလုတ်ကို ငါးခါ နှိပ်မိရင်…? 😱🍜"
R, M = "rio", "mio"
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
def _ticket(x, y, rot):
    return ("<g transform='translate(%d %d) rotate(%d)'><rect x='-52' y='-30' width='104' height='60' rx='6' fill='#fff3b0' %s/>"
            "<text x='0' y='-2' font-size='22' fill='#333' %s>ラーメン</text><text x='0' y='22' font-size='20' fill='#c0392b' %s>900円</text></g>") % (x, y, rot, LN, JF, JF)
def machine(n0, n1):
    """ticket machine beside Rio; tickets pile up in the bottom tray from n0 to n1"""
    def draw(lt, t):
        n = n0 + int(max(0, min(n1 - n0, (lt - .5) / .55 + 1))) if n1 > n0 else n0
        s = "<rect x='770' y='70' width='280' height='560' rx='22' fill='#e9edf2' %s/>" % LN
        s += "<rect x='790' y='90' width='240' height='54' rx='10' fill='#c0392b' %s/><text x='910' y='128' font-size='34' fill='#fff' %s>食券</text>" % (LN, JF)
        lit = n1 > n0 and (lt % .55) < .25
        for i in range(6):
            x, y = 792 + (i % 2) * 122, 160 + (i // 2) * 72
            col = "#ffd23f" if i == 0 and lit else ("#ffb37a" if i == 0 else "#fff")
            s += "<rect x='%d' y='%d' width='114' height='60' rx='9' fill='%s' %s/>" % (x, y, col, LN)
            s += "<text x='%d' y='%d' font-size='22' fill='#333' %s>%s</text>" % (x + 57, y + 38, JF, ("ラーメン", "大盛り", "餃子", "ライス", "お茶", "お釣り")[i])
        s += "<rect x='800' y='400' width='220' height='104' rx='12' fill='#4a4e5c' %s/>" % LN
        s += "".join(_ticket(850 + i * 30, 450 + (i % 2) * 12, -16 + i * 8) for i in range(n))
        return s
    return draw
def fan5(lt, t):
    k = min(1, lt / .35)
    return "".join(_ticket(540 + int((i - 2) * 150 * k), 480 + abs(i - 2) * 14, (i - 2) * 9) for i in range(5))
def bowls(full):
    def draw(lt, t):
        s = "<rect x='-60' y='526' width='1200' height='110' fill='#b9875a' %s/>" % LN
        for i in range(5):
            x = 130 + i * 205
            s += "<path d='M %d 505 q 12 90 85 90 q 73 0 85 -90 z' fill='#c0392b' %s/>" % (x - 85, LN)
            s += "<ellipse cx='%d' cy='505' rx='85' ry='19' fill='%s' %s/>" % (x, "#e0a640" if full else "#fdfaf4", LN)
            if full:
                s += "<circle cx='%d' cy='502' r='13' fill='#fff' stroke='#e8798a' stroke-width='4'/>" % (x - 24)
                s += "<path d='M %d %.0f q 18 -22 0 -44 q -18 -22 0 -40' stroke='#fff' stroke-width='6' fill='none' opacity='.7' stroke-linecap='round'/>" % (x + 18, 478 - 8 * abs(np.sin(t * 3 + i)))
        return s
    return draw
def V(n, who, **k):
    return dict(who=who, v="t26_" + n, gain=G("t26_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("nt" if who == M else "rm"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def SH(n, who, jp, mm, r, p, **k):   # at the ramen shop: Rio + staff
    return V(n, who, shot="two", jp=jp, mm=mm, bg="sh", staff=True, nocap=True, ex={R: r, M: p}, **k)
def RC(n, jp, mm, ex, bg="sh", **k):   # Rio close-up
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
EP = [
    # cold open: the trouble first
    RC("00", "ラーメンが、[五《いつ》つ]！？", "ရာမန် ၅ ပွဲ ဟုတ်လား!?", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05), svg=bowls(True)),
    dict(dur=1.7, shot="rio", jp="", mm="၁၀ မိနစ် အရင်က… Rio က Mio ဆီ ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(smile=.8)}, pose={R: "phone_ear"}, sfx="ring"),
    PH("01", R, "ミオ！ おなかすいた！ ラーメン屋《や》に行《い》く！", "Mio! ဗိုက်ဆာတယ်! ရာမန်ဆိုင် သွားမယ်!", dict(smile=.9, brow=.6, spark=.4)),
    PH("02", M, "いいね。お店《みせ》に入《はい》ったら、先《さき》に[食券《しょっけん》]を買《か》ってね。", "ကောင်းတယ်။ ဆိုင်ထဲဝင်ရင် အစားအသောက်ကူပွန် (食券) အရင်ဝယ်နော်။", dict(smile=.7, tilt=3)),
    PH("03", R, "しょっけん？ 大丈夫《だいじょうぶ》、大丈夫《だいじょうぶ》！", "しょっけん? ရတယ် ရတယ်!", dict(HAP)),
    dict(dur=1.6, shot="rio", jp="", mm="ရာမန်ဆိုင် ရောက်ပြီ။", bg="st", ex={R: dict(smile=.9, spark=.5)}, sfx="step"),
    SH("04", R, "すみません！ ラーメン、[一《ひと》つください]！", "တစ်ဆိတ်လောက်! ရာမန် တစ်ပွဲ ပေးပါ!", dict(smile=.9, brow=.6), dict(smile=.7)),
    SH("05", M, "先《さき》に、あちらで[食券《しょっけん》をお願《ねが》いします]。", "ဟိုဘက်စက်မှာ ကူပွန် အရင်ဝယ်ပေးပါ။", dict(smile=.4, brow=.7, look=-.4), dict(smile=.8, tilt=-3)),
    RC("06", "えっと、五千円《ごせんえん》を入《い》れて……ラーメン！", "အင်း… ယန်း ၅၀၀၀ ထည့်ပြီး… ရာမန်!", dict(smile=.7, brow=.5, look=.7), pose={R: "point"}, svg=machine(0, 1), sfx="beep"),
    RC("07", "あれ？ 何《なに》も出《で》ない。もう一回《いっかい》！", "ဟင်? ဘာမှ ထွက်မလာဘူး။ နောက်တစ်ခါ!", dict(brow=.8, worry=.5, smile=.1, look=.7, tilt=5), pose={R: "point"}, svg=machine(1, 2), sfx="beep"),
    RC("08", "もう一回《いっかい》！ もう一回《いっかい》！ もう一回《いっかい》！", "နောက်တစ်ခါ! နောက်တစ်ခါ! နောက်တစ်ခါ!", dict(brow=.2, eye=1.15, smile=0, look=.7, shake=.4, sweat=1), pose={R: "point"}, svg=machine(2, 5), sfx="beep"),
    dict(dur=2.4, shot="rio", jp="", mm="အောက်ကို ငုံ့ကြည့်လိုက်တော့… ကူပွန် ၅ ရွက် 🎫", bg="sh", ex={R: dict(eye=1.3, brow=1, smile=0, wavy=1, pale=.3)}, svg=fan5, sfx="fall"),
    SH("09", M, "ありがとうございます！ ラーメン、五《いつ》つですね！", "ကျေးဇူးပါ! ရာမန် ၅ ပွဲနော်!", dict(eye=1.2, brow=.8, smile=.1), dict(happy=1, smile=1, nod=4)),
    RC("00", "ラーメンが、[五《いつ》つ]！？", "ရာမန် ၅ ပွဲ ဟုတ်လား!?", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05)),
    SH("10", R, "違《ちが》います！ 一《ひと》つだけです！", "မဟုတ်ဘူး! တစ်ပွဲတည်းပါ!", dict(SHOCK, mouth=.7), dict(smile=.4, brow=.8, tilt=5)),
    SH("11", M, "すみません。もう、作《つく》っています。", "တောင်းပန်ပါတယ်။ ချက်နေပါပြီ။", dict(SAD), dict(smile=.2, worry=.7, sweat=1)),
    dict(dur=1.6, shot="rio", jp="", mm="Rio က Mio ဆီ ဖုန်းဆက်တယ်။", bg="sh", ex={R: dict(SAD)}, pose={R: "phone_ear"}, sfx="ring"),
    PH("12", R, "ミオ……。ラーメンが、五《いつ》つ来《く》る……。", "Mio… ရာမန် ၅ ပွဲ လာတော့မယ်…", dict(SAD, mouth=.2), bg="sh"),
    PH("13", M, "えっ！ ボタンを、何回《なんかい》押《お》したの？", "ဟင်! ခလုတ်ကို ဘယ်နှခါ နှိပ်လိုက်တာလဲ?", dict(eye=1.2, brow=.9, smile=.2, tilt=4)),
    PH("14", R, "……五回《ごかい》。", "…၅ ခါ။", dict(SAD, blush=.6, look=.5), bg="sh"),
    PH("15", M, "次《つぎ》は、すぐ「[間違《まちが》えました]」って言《い》ってね。", "နောက်တစ်ခါ မှားရင် ချက်ချင်း 「မှားသွားပါတယ်」 လို့ ပြောနော်။", dict(smile=.7, brow=.5, tilt=-3)),
    PH("16", R, "わかった。今日《きょう》は、ぼくが全部《ぜんぶ》食《た》べる！", "သိပြီ။ ဒီနေ့တော့ ငါ အကုန်စားမယ်!", dict(brow=.8, eye=1.1, smile=.6, spark=.5), bg="sh"),
    dict(dur=2.4, shot="rio", jp="", mm="မိနစ် ၄၀ ကြာတော့… 🍜🍜🍜🍜🍜", bg="kt", ex={R: dict(SAD, shut=1, nod=8)}, svg=bowls(False), sfx="twinkle"),
    RC("17", "[ごちそうさまでした]……。おなか、いっぱい……。", "စားလို့ ဝပါပြီ… ဗိုက် ကားနေပြီ…", dict(SAD, shut=1, nod=8, mouth=.2), bg="kt", svg=bowls(False)),
    SH("18", M, "すごいですね！ また、来《き》てくださいね！", "တော်လိုက်တာ! နောက်လည်း လာခဲ့ပါဦးနော်!", dict(SAD), dict(happy=1, smile=1, nod=4)),
    RC("19", "ラーメンは、もう、見《み》たくない……。", "ရာမန်ကို မြင်တောင် မမြင်ချင်တော့ဘူး…", dict(SAD, droop=1, shake=.2), bg="kt", svg=bowls(False)),
    dict(dur=1.7, shot="rio", jp="", mm="အပြန်လမ်းမှာ Mio ဆီက ဖုန်းဝင်လာတယ်။", bg="st", ex={R: dict(SAD)}, pose={R: "phone_ear"}, sfx="ring"),
    PH("20", M, "ねえ、リオ！ 今夜《こんや》、ラーメン食《た》べない？ [私《わたし》がおごるよ]！", "ဟေ့ Rio! ဒီည ရာမန် စားမလား? ငါ ကျွေးမယ်!", dict(happy=1, smile=1, tilt=4)),
    PH("21", R, "ラーメン！？ 無理《むり》、無理《むり》！", "ရာမန်!? မဖြစ်ဘူး၊ မဖြစ်ဘူး!", dict(SHOCK, mouth=.7), bg="st"),
    PH("22", M, "そっか。じゃあ、一人《ひとり》で行《い》くね。", "ဒါဆိုလည်း ငါ တစ်ယောက်တည်း သွားလိုက်မယ်နော်။", dict(smile=.4, brow=.3, look=-.5, tilt=-4)),
    PH("23", R, "……ミオの、おごり？", "…Mio ကျွေးမှာလား?", dict(smile=.2, brow=.9, eye=1.15, look=.4, tilt=5), bg="st"),
    PH("24", R, "行《い》く！！", "လိုက်မယ်!!", dict(HAP, bounce=.7), bg="st", sfx="boing"),
    dict(PH("25", M, "行《い》くんだ！？", "လိုက်မှာပေါ့လေ!?", dict(eye=1.3, brow=1, smile=.8, tilt=-6, sweat=1)), post=.4),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော ကူပွန်စက်မှာ မှားနှိပ်ဖူးလား? 👇<br>1 = ဖူးတယ်　2 = မဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("ラーメン屋《や》で使《つか》う言葉《ことば》！",
         [("食券《しょっけん》をお願《ねが》いします", "ကူပွန် အရင်ဝယ်ပေးပါ 🎫"),
          ("ラーメン、一《ひと》つください", "ရာမန် တစ်ပွဲ ပေးပါ"),
          ("すみません、間違《まちが》えました", "တစ်ဆိတ်လောက်၊ မှားသွားပါတယ် ⚠️"),
          ("ごちそうさまでした", "စားပြီးရင် ပြောတဲ့ ကျေးဇူးစကား")])
