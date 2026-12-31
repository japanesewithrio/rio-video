"""Puppet EP.47 — 家賃 (12/31). BIG layout, MUSIC=None. Source: chintai.net — unpaid debit: contact the management company, pay by transfer; late fee possible; check your lease."""
import os, wave
import numpy as np
OUT = "puppet_ep47.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "၁၂ လ ၃၁ မှာ အိမ်လခ ဖြတ်မရဘူး! 😱"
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
    s = _pop(lt, 850, 300) + "<rect x='-80' y='-120' width='160' height='240' rx='22' fill='#fff' %s/><rect x='-62' y='-92' width='124' height='150' rx='6' fill='#e8f4fb' %s/>" % (LN, LN)
    return s + "<text y='-40' font-size='24' fill='#3b2a24' %s>残高</text><text y='14' font-size='30' fill='#d8362a' %s>¥3,000</text></g>" % (JF, JF)
def sign(lt, t):
    s = _pop(lt, 860, 300) + "<rect x='-110' y='-60' width='220' height='120' rx='12' fill='#fff7cf' %s/>" % LN
    return s + "<text y='-8' font-size='34' fill='#3b2a24' %s>家賃</text><text y='38' font-size='34' fill='#d8362a' %s>¥50,000</text></g>" % (JF, JF)
def V(n, who, **k):
    return dict(who=who, v="t47_" + n, gain=G("t47_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def DC(n, jp, mm, ex, prop=None, bg="st", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
EP = [
    RC("00", "えっ！？ 家賃《やちん》が、<br>引《ひ》き落《お》とせない！？", "ဟင်!? အိမ်လခ ဘဏ်ကနေ ဖြတ်မရဘူးတဲ့!?", dict(SHOCK, mouth=.3), prop=sign, sfx="buzz", sfxv=.6, zoom=(1.3, 1.0)),
    V("01", M, shot="two", bg="rm", jp="[残高《ざんだか》]が足《た》りないと、<br>引《ひ》き落《お》とせないよ。", mm="ဘဏ်ထဲ ပိုက်ဆံ မလောက်ရင် ဖြတ်လို့ မရဘူးနော်။", ex={R: dict(look=.6, worry=.5, sweat=1), M: dict(smile=.6, look=-.6, tilt=-4)}),
    dict(dur=1.0, shot="rio", jp="", mm="Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", bg="rm", ex={R: dict(smile=.8, look=.7)}, sfx="step"),
    dict(dur=1.0, shot="rio", jp="", mm="၁ ရက်အရင်က…", bg="rm", ex={R: dict(smile=.8, look=.7)}, sfx="step"),
    RC("02", "あれ？ 残高《ざんだか》、三千円《さんぜんえん》……。", "ဟင်… ဘဏ်ထဲမှာ ၃ ထောင်ပဲ ကျန်တော့တယ်…", dict(worry=.8, look=.5, brow=.6, eye=1.1), prop=card),
    RC("03", "家賃《やちん》は、五万円《ごまんえん》……。<br>でも、まあ、いいか。", "အိမ်လခက ၅ သောင်း… ဒါပေမဲ့ ရတာပေါ့ကွာ။", dict(smile=.4, sweat=1, look=.6, brow=.3), prop=sign),
    DC("04", "リオさん、家賃《やちん》が<br>[引《ひ》き落《お》とせません]でした。", "Rio ရေ၊ အိမ်လခ ဘဏ်ကနေ ဖြတ်မရခဲ့ဘူးနော်။", dict(smile=.1, brow=.6, look=.6), bg="of"),
    RC("05", "えっ！？ すぐ、ATMで<br>お金《かね》を入《い》れます！", "ဟင်!? ချက်ချင်း ATM မှာ ပိုက်ဆံ သွားထည့်မယ်!", dict(SHOCK, shake=1, look=.6), bg="of", sfx="step"),
    RC("06", "入《い》れたよ！ これで、<br>また引《ひ》き落《お》とされる！", "ထည့်ပြီးပြီ! ဒီတော့ ပြန်ဖြတ်မှာပေါ့!", dict(sweat=1, brow=.8, look=.6, smile=.5, shake=.5), bg="st"),
    DC("07", "リオさん、それは自分《じぶん》の口座《こうざ》です。<br>家賃《やちん》は[振《ふ》り込《こ》み]してください。", "Rio ရေ၊ အဲ့ဒါက ကိုယ့်ဘဏ်အကောင့်ထဲပဲလေ။ အိမ်လခကို ဘဏ်လွှဲပေးပါ။", dict(smile=.3, brow=.4, look=.6), bg="of", prop=sign),
    RC("08", "えっ……！ 振《ふ》り込《こ》み……？", "ဟင်…! ဘဏ်လွှဲ…?", dict(SHOCK, look=.3), bg="of", sfx="gata"),
    DC("09", "[延滞金《えんたいきん》]が、かかることも<br>あります。 早《はや》くお願《ねが》いします。", "နောက်ကျရင် ဒဏ်ကြေး ကျနိုင်ပါတယ်။ မြန်မြန် ပေးပါနော်။", dict(smile=.1, brow=.6, look=.6), bg="of"),
    RC("10", "ううっ……。 すぐ、払《はら》います……。", "ဟူး… ချက်ချင်း ပေးပါ့မယ်…", dict(SAD, look=.8), bg="of", sfx="boing", post=.5),
    V("11", M, shot="two", bg="rm", jp="お金《かね》が足《た》りない時《とき》は、<br>[すぐ言《い》ってね]。", mm="ပိုက်ဆံ မလောက်ရင် ချက်ချင်း ပြောနော်။", ex={R: dict(look=.6, smile=.3, sweat=1), M: dict(smile=.7, look=-.6, tilt=-4, nod=3)}),
    RC("12", "うん！ 次《つぎ》は、すぐ言《い》う！", "အင်း! နောက်တစ်ခါ ချက်ချင်း ပြောမယ်!", dict(HAP), sfx="chime", sfxv=.5),
    V("13", M, shot="two", bg="rm", jp="契約書《けいやくしょ》も、見《み》てね。", mm="စာချုပ်လည်း ကြည့်ထားနော်။", ex={R: dict(blush=1, sweat=1, look=.6, smile=.4), M: dict(smile=.8, look=-.6, tilt=-4)}, post=.4),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော အိမ်လခ ဘာနဲ့ ပေးလဲ? 👇<br>1 = ဘဏ်ဖြတ်　2 = ဘဏ်လွှဲ", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("家賃《やちん》",
         [("残高《ざんだか》", "ဘဏ်ထဲက လက်ကျန်ငွေ"),
          ("引《ひ》き落《お》とし", "အလိုအလျောက် ဖြတ်ခြင်း"),
          ("振《ふ》り込《こ》み", "ဘဏ်လွှဲ"),
          ("延滞金《えんたいきん》", "နောက်ကျရင် ဒဏ်ကြေး"),
          ("契約書《けいやくしょ》", "အိမ်ငှားစာချုပ်")])
