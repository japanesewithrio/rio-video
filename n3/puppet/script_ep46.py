"""Puppet EP.46 — 在留カード (12/30). BIG layout, MUSIC=None. ISA: renewal can be filed from 3 months before expiry."""
import os, wave
import numpy as np
OUT = "puppet_ep46.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "နိုင်ငံခြားသားတိုင်း — ကတ်သက်တမ်း ကုန်ခါနီးရင်…<br>(<ruby>在留<rt>ざいりゅう</rt></ruby>カード) ၁၅ ရက်ပဲ ကျန်! 😱"
BIG = True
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
def card(lt, t):
    s = _pop(lt, 850, 300) + "<rect x='-100' y='-62' width='200' height='124' rx='12' fill='#cfe8f7' %s/><rect x='-82' y='-40' width='42' height='52' rx='4' fill='#f4d9b8' %s/>" % (LN, LN)
    return s + "<text x='24' y='-16' font-size='26' fill='#3b2a24' %s>在留カード</text><text x='24' y='30' font-size='24' fill='#d8362a' %s>1/15</text></g>" % (JF, JF)
def sign(lt, t):
    s = _pop(lt, 860, 300) + "<rect x='-95' y='-110' width='190' height='220' rx='14' fill='#fff' %s/>" % LN
    return s + "<text y='-10' font-size='110' fill='#d8362a' %s>休</text><text y='64' font-size='30' fill='#3b2a24' %s>12/29-1/3</text></g>" % (JF, JF)
def V(n, who, **k):
    return dict(who=who, v="t46_" + n, gain=G("t46_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def DC(n, jp, mm, ex, prop=None, bg="st", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
EP = [
    RC("00", "えっ！？ 在留《ざいりゅう》カード、<br>あと十五日《じゅうごにち》！？", "ဟင်!? နေထိုင်ခွင့်ကတ် ၁၅ ရက်ပဲ ကျန်တော့တာလား!?", dict(SHOCK, mouth=.3), prop=card, sfx="buzz", sfxv=.6, zoom=(1.3, 1.0)),
    V("01", M, shot="two", bg="rm", jp="[三《さん》か月前《げつまえ》から、申請《しんせい》できるよ]。", mm="ကတ်ကုန်ဖို့ ၃ လအလိုကတည်းက လျှောက်လို့ရတယ်နော်။", ex={R: dict(look=.6, worry=.5, sweat=1), M: dict(smile=.6, look=-.6, tilt=-4)}),
    dict(dur=1.0, shot="rio", jp="", mm="Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", bg="rm", ex={R: dict(smile=.8, look=.7)}, sfx="step"),
    dict(dur=1.0, shot="rio", jp="", mm="၁ နာရီအရင်က…", bg="rm", ex={R: dict(smile=.8, look=.7)}, sfx="step"),
    RC("02", "あれ？ カードの期限《きげん》、<br>一月《いちがつ》十五日《じゅうごにち》……。", "ဟင်… ကတ်က ၁ လ ၁၅ ရက်မှာ ကုန်မှာပါလား…", dict(worry=.8, look=.5, brow=.6, eye=1.1), prop=card),
    RC("03", "今日《きょう》は十二月《じゅうにがつ》三十日《さんじゅうにち》！<br>入管《にゅうかん》に行《い》く！", "ဒီနေ့ ၁၂ လ ၃၀ …! 入管ရုံး ချက်ချင်း သွားမယ်!", dict(SHOCK, shake=1, look=.6), sfx="step"),
    RC("04", "はあ、はあ……。 [更新《こうしん》]お願《ねが》いします！", "ဟူး ဟူး… ကတ်သက်တမ်း တိုးချင်လို့ပါ!", dict(sweat=1, brow=.8, look=.6, smile=.2, shake=.5), bg="st", prop=card),
    DC("05", "今日《きょう》から一月《いちがつ》三日《みっか》まで、<br>[お休《やす》みです]。", "ဒီနေ့ကနေ ၁ လ ၃ ရက်အထိ ပိတ်ပါတယ်ခင်ဗျာ။", dict(smile=.2, brow=.3, look=.6), prop=sign),
    RC("06", "えっ……！ でも、期限《きげん》は<br>十五日《じゅうごにち》なんです！", "ဟင်…! ဒါပေမဲ့ ၁၅ ရက်မှာ ကုန်မှာလေ!", dict(SHOCK, look=.3), bg="st", prop=sign, sfx="gata"),
    DC("07", "期限《きげん》の前《まえ》なら、大丈夫《だいじょうぶ》です。<br>四日《よっか》に来《き》てください。", "သက်တမ်း မကုန်ခင်ဆိုရင် ရပါတယ်ခင်ဗျာ။ ၄ ရက်နေ့ လာခဲ့ပါ။", dict(smile=.8, brow=.3, look=.6)),
    RC("07b", "四日《よっか》ですね。 わかりました！", "၄ ရက်ပေါ့နော်။ ဟုတ်ကဲ့!", dict(smile=.7, brow=.6, look=.6, nod=4), bg="st"),
    RC("08", "よかった……。", "တော်သေးတာပေါ့…", dict(shut=1, smile=1, droop=.6, brow=.4), bg="st", sfx="chime", sfxv=.5),
    DC("09", "……あれ？ 在留《ざいりゅう》カードは？", "…ဟင်၊ နေထိုင်ခွင့်ကတ်ရော ခင်ဗျာ?", dict(brow=.8, look=.6, smile=.1, tilt=3)),
    RC("10", "……家《いえ》に、忘《わす》れました。", "…အိမ်မှာ မေ့ကျန်ခဲ့တယ်။ 😅", dict(blush=1, sweat=1, look=.8, smile=.5), bg="st", sfx="boing", post=.6),
    DC("10b", "四日《よっか》に、カードを持《も》って来《き》てください。<br>[よいお年《とし》を]。", "၄ ရက်နေ့ ကတ်ယူလာခဲ့ပါနော်။ နှစ်သစ်ကူး ပျော်ရွှင်ပါစေ ခင်ဗျာ။", dict(smile=.8, brow=.3, look=.6)),
    RC("10c", "は、はい……。 よいお年《とし》を！", "ဟုတ်ကဲ့… နှစ်သစ်ကူး ပျော်ရွှင်ပါစေ!", dict(blush=.8, sweat=1, smile=.8, look=.6, nod=4), bg="st"),
    V("11", M, shot="two", bg="rm", jp="リオ、次《つぎ》は[三《さん》か月前《げつまえ》]に行《い》こうね。", mm="Rio ရေ၊ နောက်တစ်ခါ ၃ လအလိုကတည်းက သွားနော်။", ex={R: dict(look=.6, smile=.3, sweat=1), M: dict(smile=.7, look=-.6, tilt=-4, nod=3)}),
    RC("12", "うん！ カレンダーに書《か》くよ！", "အင်း! ပြက္ခဒိန်မှာ ရေးထားမယ်!", dict(HAP), sfx="chime", sfxv=.5),
    V("13", M, shot="two", bg="rm", jp="カードも、忘《わす》れないでね。", mm="ကတ်လည်း မမေ့နဲ့နော်။", ex={R: dict(blush=1, sweat=1, look=.6, smile=.4), M: dict(smile=.8, look=-.6, tilt=-4)}, post=.4),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော နေထိုင်ခွင့်ကတ် ကုန်မယ့်နေ့ သိလား? 👇<br>1 = သိတယ်　2 = မသိဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("在留《ざいりゅう》カード",
         [("更新《こうしん》", "သက်တမ်းတိုး"),
          ("期限《きげん》", "သက်တမ်း ကုန်မယ့်နေ့ 📅"),
          ("三《さん》か月前《げつまえ》から", "၃ လအလိုကတည်းက 📝"),
          ("お休《やす》みです", "ပိတ်ပါတယ် (၁၂/၂၉ - ၁/၃)"),
          ("よいお年《とし》を", "နှစ်သစ်ကူး ပျော်ရွှင်ပါစေ")])
