"""Puppet EP.45 — 119 (script approved by Ye 12/29). BIG layout. Questions follow the Tokyo Fire Department 119 example. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep45.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "119 ခေါ်ရင် ဒါ အရင်မေးတယ်…<br>ဖြေတတ်လား? 😱"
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
def phone(lt, t):
    s = _pop(lt, 882, 300) + "<rect x='-85' y='-140' width='170' height='280' rx='26' fill='#2b2f38' %s/><rect x='-70' y='-116' width='140' height='232' rx='8' fill='#ffffff'/>" % LN
    return s + "<text y='20' font-size='70' fill='#d8362a' %s>119</text><text y='80' font-size='44' fill='#2a9d5f' %s>📞</text></g>" % (JF, JF)
def vend(lt, t):
    s = _pop(lt, 882, 300) + "<rect x='-90' y='-160' width='180' height='320' rx='12' fill='#d8362a' %s/><rect x='-74' y='-142' width='148' height='150' rx='6' fill='#eaf6ff' %s/>" % (LN, LN)
    for i in range(8):
        s += "<rect x='%d' y='%d' width='22' height='48' rx='6' fill='%s'/>" % (-62 + (i % 4) * 34, -132 + (i // 4) * 68, ("#2f7de1", "#3fbf7f", "#f2b233", "#8a4fd0")[(i + i // 4) % 4])
    s += "<rect x='-74' y='24' width='148' height='62' rx='6' fill='#fff' %s/><text y='66' font-size='34' fill='#3b2a24' %s>住所</text>" % (LN, JF)
    return s + "<rect x='-54' y='104' width='108' height='36' rx='6' fill='#3b2a24'/></g>"
def amb(lt, t):
    on = int(t * 5) % 2
    s = _pop(lt, 540, 150) + "<g transform='scale(.58)'>" + "<rect x='-150' y='-60' width='220' height='130' rx='12' fill='#fff' %s/><path d='M70 -30 h50 l34 48 v52 h-84 z' fill='#fff' %s/><path d='M82 -18 h32 l22 34 h-54 z' fill='#9fd3ee'/>" % (LN, LN)
    s += "<rect x='-150' y='22' width='304' height='16' fill='#d8362a'/><rect x='-30' y='-84' width='60' height='24' rx='8' fill='%s' %s/>" % ("#ff3b30" if on else "#8a2020", LN)
    return s + "<text x='-40' y='4' font-size='44' fill='#d8362a' %s>救急</text><circle cx='-90' cy='74' r='26' fill='#3b2a24'/><circle cx='100' cy='74' r='26' fill='#3b2a24'/></g></g>" % JF
def V(n, who, **k):
    return dict(who=who, v="t45_" + n, gain=G("t45_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="st", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def OP(n, jp, mm, ex, prop=phone, **k):        # the 119 operator is only heard: Rio listens on the phone
    return V(n, D, shot="rio", jp=jp, mm=mm, bg="st", ex={R: ex}, pose={R: "phone_ear"}, svg=prop, **k)
PH = dict(pose={R: "phone_ear"})
Q = "[火事《かじ》ですか]、<br>[救急《きゅうきゅう》ですか]。"
QM = "မီးလောင်တာလား၊ လူနာတင်ကား လိုတာလားခင်ဗျာ။"
EP = [
    OP("00", Q, QM, dict(SHOCK, mouth=.2, look=.6), sfx="beep", sfxv=.5, zoom=(1.3, 1.0)),
    RC("01", "えっ……！？ た、たすけてください！", "ဟင်…!? ကယ်… ကယ်ပါဦး!", dict(SHOCK, shake=1, tears=1), prop=phone, sfx="buzz", sfxv=.6, **PH),
    dict(dur=1.0, shot="rio", jp="", mm="၁ မိနစ် အရင်က…", bg="st", ex={R: dict(smile=.8, look=.7)}, sfx="step"),
    RC("02", "田中《たなか》さん！ 大丈夫《だいじょうぶ》ですか！？", "တာနာကာစံ! အဆင်ပြေရဲ့လား!?", dict(SHOCK, look=.6), sfx="gata"),
    V("03", "gran", shot="gran", bg="st", jp="いたた……足《あし》が……立《た》てない……。", mm="အား… ခြေထောက်… မတ်တပ် ရပ်မရဘူး…", ex={"gran": dict(worry=1, sweat=1, smile=0, eye=.8, tilt=5)}),
    OP("00", Q, QM, dict(SHOCK, look=.6), sfx="ring", sfxv=.5),
    RC("05", "えっと……人《ひと》が、ころびました！", "ဟို… လူတစ်ယောက် လဲကျလို့ပါ!", dict(SHOCK, look=.3), prop=phone, **PH),
    OP("06", "救急《きゅうきゅう》ですね。<br>[住所《じゅうしょ》を教《おし》えてください]。", "လူနာတင်ကားနော်။ လိပ်စာ ပြောပေးပါခင်ဗျာ။", dict(brow=.8, look=.6, sweat=1, smile=.1)),
    RC("07", "ぼくのうちの前《まえ》です！", "ကျွန်တော့် အိမ်ရှေ့မှာပါ!", dict(brow=1, smile=.8, nod=5), prop=phone, post=.5, **PH),
    OP("08", "……近《ちか》くに自動販売機《じどうはんばいき》はありますか。住所《じゅうしょ》が書《か》いてあります。", "…အနားမှာ အအေးရောင်းစက် ရှိလားခင်ဗျာ။ အဲဒီမှာ လိပ်စာ ရေးထားတယ်။", dict(brow=.8, look=.8, sweat=1, smile=.2), prop=vend),
    RC("09", "あっ、ありました！", "အာ၊ တွေ့ပြီ!", dict(spark=1, smile=1, brow=1, eye=1.2), prop=vend, sfx="chime", sfxv=.6, **PH),
    OP("10", "わかりました。 救急車《きゅうきゅうしゃ》が向《む》かいます。", "ဟုတ်ကဲ့ပါ။ လူနာတင်ကား လာနေပါပြီခင်ဗျာ။", dict(smile=.8, brow=.3, tears=1)),
    V("11", M, shot="two", bg="st", jp="リオ、次《つぎ》は最初《さいしょ》に<br>「[救急《きゅうきゅう》です]」って言《い》ってね。", mm="Rio ရေ၊ နောက်ဆို \"救急《きゅうきゅう》です\" လို့ အရင်ပြောနော်။".replace("救急《きゅうきゅう》です", "きゅうきゅうです"), ex={R: dict(look=.6, smile=.4), M: dict(smile=.6, look=-.6, tilt=-4, nod=3)}, svg=amb),
    RC("12", "うん！ 住所《じゅうしょ》も覚《おぼ》えたよ！", "အင်း! လိပ်စာလည်း မှတ်မိပြီ!", dict(HAP), post=.3),
    RC("13", "……自動販売機《じどうはんばいき》の。", "…အအေးရောင်းစက်ရဲ့ လိပ်စာ။ 😅", dict(blush=1, sweat=1, look=.8, smile=.5), prop=vend, sfx="boing", post=.7),
    OP("00", Q, "Ye တို့ အလှည့်! ဖြေကြည့် 👇".replace("Ye တို့", "မင်း"), dict(smile=.7, look=0, brow=.6), post=2.2, sfx="beep", sfxv=.5),
    RC("14", "[救急《きゅうきゅう》です]！", "လူနာတင်ကား လိုပါတယ်! 🚑", dict(HAP), prop=phone, sfx="chime", sfxv=.6, post=.4, **PH),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော 119 ခေါ်ဖူးလား? 👇<br>1 = ခေါ်ဖူးတယ်　2 = မခေါ်ဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("119に 電話《でんわ》する とき",
         [("火事《かじ》です", "မီးလောင်လို့ပါ 🔥"),
          ("救急《きゅうきゅう》です", "လူနာတင်ကား လိုလို့ပါ 🚑"),
          ("住所《じゅうしょ》", "လိပ်စာ 📍"),
          ("自動販売機《じどうはんばいき》", "အအေးရောင်းစက် (လိပ်စာ ရေးထားတယ်) 🥤")])
