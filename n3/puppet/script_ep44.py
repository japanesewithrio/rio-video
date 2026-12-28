"""Puppet EP.44 — 地震 (Ye topic list 12/23, shorter format). 緊急地震速報 at 3 a.m., Rio runs outside in pajamas. Official guidance: JMA koudou page (protect head, do not rush outside). AivisSpeech にせ / コハク. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep44.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png", "ng": "pp_bg_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ည ၃ နာရီ ငလျင်သံ မြည်တာနဲ့ ပြေးထွက်မိတယ်… 😱"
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
COLD = dict(shake=.6, worry=.5, smile=0, pale=.3)

def _pk(lt, x=890, y=300):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))
def alert(lt, t):
    s = _pk(lt) + "<rect x='-90' y='-150' width='180' height='300' rx='28' fill='#2b2f38' %s/><rect x='-76' y='-124' width='152' height='248' rx='10' fill='#ffffff'/>" % LN
    s += "<rect x='-76' y='-124' width='152' height='70' fill='#d8362a'/><text y='-96' font-size='22' fill='#fff' %s>緊急地震速報</text><text y='-68' font-size='20' fill='#fff' %s>強い ゆれに 注意</text>" % (JF, JF)
    s += "<text y='10' font-size='64' fill='#d8362a' %s>⚠</text><text y='70' font-size='24' fill='#3b2a24' %s>ブーブー</text></g>" % (JF, JF)
    return s
def desk(lt, t):
    s = _pk(lt) + "<rect x='-130' y='-40' width='260' height='34' rx='8' fill='#c8955a' %s/>" % LN
    s += "<rect x='-112' y='-6' width='24' height='110' fill='#c8955a' %s/><rect x='88' y='-6' width='24' height='110' fill='#c8955a' %s/>" % (LN, LN)
    s += "<circle cx='0' cy='50' r='34' fill='#f4d3b0' %s/><text y='-70' font-size='34' fill='#3b2a24' %s>つくえの 下</text></g>" % (LN, JF)
    return s
def bag(lt, t):
    s = _pk(lt) + "<rect x='-90' y='-70' width='180' height='160' rx='30' fill='#d8362a' %s/><path d='M-40 -70 q0 -50 40 -50 q40 0 40 50' fill='none' %s/>" % (LN, LN)
    s += "<rect x='-26' y='-20' width='52' height='52' rx='8' fill='#fff' %s/><path d='M-14 6 h28 M0 -8 v28' stroke='#d8362a' stroke-width='10'/>" % LN
    return s + "<text y='-136' font-size='36' fill='#3b2a24' %s>防災バッグ</text></g>" % JF
def cold(lt, t):
    return _pk(lt) + "<text y='20' font-size='110' fill='#3b2a24' %s>🥶</text></g>" % JF
def V(n, who, **k):
    return dict(who=who, v="t44_" + n, gain=G("t44_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def NR(mm, bg, ex, dur=1.0, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    dict(RC("00", "じしん！？ にげなきゃ！", "ငလျင်!? ပြေးမှဖြစ်မယ်!", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=alert, sfx="buzz", zoom=(1.35, 1.05), quake=.5)),
    two("01", M, "リオ、[あたまを まもって]！ 外《そと》に 出《で》ないで！", "Rio ရေ၊ 「あたまを まもって」! အပြင် မထွက်နဲ့!", dict(SHOCK, look=.6, mouth=.4), dict(smile=.3, brow=.9, look=-.6, tilt=-3), svg=desk, sfx="don"),
    NR("Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", "rm", dict(smile=.8, look=.7), svg=alert, sfx="step"),
    NR("ည ၃ နာရီ… 🌙", "nt", dict(shut=1, smile=.3, look=.7), svg=alert, sfx="step"),
    RC("02", "ぐう……。 ……えっ！？ スマホが なってる！", "ဟူး… …ဟင်!? ဖုန်း မြည်နေတယ်!", dict(SHOCK, mouth=.6, look=.6), bg="nt", prop=alert, sfx="ring2"),
    RC("03", "緊急地震速報《きんきゅうじしんそくほう》！？ いえが こわれる！ そとに にげよう！", "ငလျင်သတိပေးချက်!? အိမ် ပြိုတော့မယ်! အပြင် ပြေးမယ်!", dict(SHOCK, mouth=.9, look=.6, shake=1), bg="nt", prop=alert),
    NR("ဖိနပ်လည်း မစီးဘဲ ပြေးထွက်တယ်… 🏃", "ng", dict(smile=.5, look=.7, worry=.4), sfx="runsteps"),
    RC("04", "ふう……。 ……あれ？ ぜんぜん ゆれて ない。", "ဖူး… …ဟင်? လုံးဝ မလှုပ်ဘူးပဲ။", dict(SAD, mouth=.4, look=.6, smile=.2, brow=.6), bg="ng"),
    RC("05", "さむい……！ パジャマの まま……。 カギも ない！", "အေးလိုက်တာ…! အိပ်ဝတ်စုံနဲ့ပဲ… သော့လည်း မပါဘူး!", dict(COLD, mouth=.5, look=.6), bg="ng", prop=cold, sfx="gata"),
    two("06", M, "リオ！ なにして るの！ 緊急地震速報《きんきゅうじしんそくほう》は、ゆれが くる 前《まえ》の しらせだよ。", "Rio! ဘာလုပ်နေတာလဲ! ငလျင်သတိပေးချက်ဆိုတာ မလှုပ်ခင် ကြိုပြောတာနော်။", dict(COLD, look=.6, mouth=.3), dict(smile=.3, brow=.8, look=-.6, tilt=-3), bg="ng", svg=alert),
    two("07", R, "えっ、そうなの！？ じゃあ、どう すれば いいの？", "ဟင်၊ ဟုတ်လား!? ဒါဆို ဘယ်လိုလုပ်ရမလဲ?", dict(SHOCK, mouth=.6, look=.6, shake=.4), dict(smile=.3, look=-.6), bg="ng", sfx="gata"),
    two("08", M, "まず、[つくえの 下《した》]で あたまを まもるの。 ゆれが とまってから、まわりを 見《み》て 外《そと》に 出《で》てね。", "ပထမဆုံး 「つくえの 下」(စားပွဲအောက်) မှာ ခေါင်းကို ကာထားရမယ်။ မလှုပ်တော့မှ ပတ်ဝန်းကျင်ကြည့်ပြီး အပြင်ထွက်။", dict(COLD, look=.6, mouth=.2), dict(smile=.5, brow=.8, look=-.6, nod=3), bg="ng", svg=desk),
    two("09", R, "わかった！ ……でも、いま、カギが なくて いえに はいれない……。", "ဟုတ်ပြီ! …ဒါပေမဲ့ အခု သော့မရှိလို့ အိမ်ထဲ မဝင်နိုင်ဘူး…", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), bg="ng"),
    two("10", M, "ふふ。 うちで あったかい おちゃ、のもう。 あした、[ぼうさいバッグ]も つくろうね。", "ဟီးဟီး။ ငါ့အိမ်မှာ လက်ဖက်ရည်ပူပူ သောက်ကြမယ်။ မနက်ဖြန် 「ぼうさいバッグ」 (အရေးပေါ်အိတ်) လည်း ပြင်ထားကြမယ်နော်။", dict(COLD, look=.6, mouth=.2), dict(smile=.6, brow=.6, look=-.6, nod=3), bg="ng", svg=bag),
    dict(RC("11", "じしんより、そとの ほうが さむかった……。", "ငလျင်ထက် အပြင်က ပိုအေးတယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="ng", prop=cold), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော ငလျင်သံ မြည်ရင် ဘာလုပ်မလဲ? 👇<br>1 = စားပွဲအောက် ဝင်တယ်　2 = အပြင် ပြေးတယ်", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("じしん",
         [("あたまを まもって", "ခေါင်းကို ကာထားပါ 🙇"),
          ("つくえの 下《した》", "စားပွဲအောက် 🪑"),
          ("緊急地震速報《きんきゅうじしんそくほう》", "ငလျင်သတိပေးချက် 📱"),
          ("ぼうさいバッグ", "အရေးပေါ်အိတ် 🎒")])
