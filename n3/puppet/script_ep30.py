"""Puppet EP.30 — ブレーカーで大失敗！？ (Claude's script in Ye's style). Rio switches everything on at once on a cold night; twist: Mio arrives and reaches for the dryer. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep30.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png", "bk": "of_bg_office.png", "mr": "pp_bg_cafe.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် အိမ်ခန်းမှာ<br>မီး ရုတ်တရက် ပျက်သွားရင်…? 😱💡"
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
COLD = dict(shake=.6, worry=.5, smile=0, pale=.3)
LN = "stroke='#3b2a24' stroke-width='4' stroke-linejoin='round'"
JF = "font-family='Noto Sans CJK JP,Round' font-weight='bold' text-anchor='middle'"
def _chip(y, name, col):
    return ("<g transform='translate(0 %d)'><rect x='-135' y='-36' width='270' height='72' rx='36' fill='#fff' %s/>"
            "<text x='-32' y='13' font-size='36' fill='#333' %s>%s</text><circle cx='92' cy='0' r='28' fill='%s'/>"
            "<text x='92' y='8' font-size='22' fill='#fff' %s>ON</text></g>") % (y, LN, JF, name, col, JF)
def appliances(*items, x=900):
    """stack of ON chips, the newest one pops in"""
    def draw(lt, t):
        s = "<g transform='translate(%d 130)'>" % x
        for i, (name, col) in enumerate(items):
            k = min(1, lt / .3) if i == len(items) - 1 else 1
            s += "<g opacity='%.2f'>%s</g>" % (k, _chip(i * 86, name, col))
        return s + "</g>"
    return draw
KT, HT, MW, DR = ("こたつ", "#e8663c"), ("ヒーター", "#e8663c"), ("レンジ", "#e8663c"), ("ドライヤー", "#d6336c")
def _panel(up, x=890, y=300, sc=1.0):
    col = "#2fa86a" if up else "#d8362a"
    s = ("<g transform='translate(%d %d) scale(%.3f)'><rect x='-135' y='-130' width='270' height='260' rx='14' fill='#f4f1ea' %s/>"
         "<text x='0' y='-82' font-size='32' fill='#333' %s>ブレーカー</text><rect x='-105' y='-60' width='210' height='150' rx='8' fill='#3a3f4c'/>") % (x, y, sc, LN, JF)
    for i in range(4):
        on = up or i != 1
        s += ("<rect x='%d' y='-42' width='34' height='112' rx='6' fill='#20232c'/><rect x='%d' y='%d' width='26' height='50' rx='5' fill='%s'/>"
              % (-92 + i * 50, -88 + i * 50, -38 if on else 16, "#e9e9ef" if on else "#ff5a47"))
    return s + "<text x='0' y='120' font-size='26' fill='%s' %s>%s</text></g>" % (col, JF, "↑ 入（ON）" if up else "↓ 切（OFF）")
def panel_down(lt, t):
    return _panel(False, sc=.6 + .4 * min(1, lt / .3))
def panel_up(lt, t):
    return _panel(True, sc=.6 + .4 * min(1, lt / .3))
def windows(lt, t):
    """the neighbours' lights are on"""
    s = "<g transform='translate(890 270) scale(%.2f)'><rect x='-140' y='-130' width='280' height='260' rx='16' fill='#1c2a4a' %s/>" % (.5 + .5 * min(1, lt / .3), LN)
    for x in (-95, 25):
        for y in (-95, 25):
            s += "<rect x='%d' y='%d' width='70' height='70' rx='6' fill='#ffe58a'/><path d='M %d %d v 70 M %d %d h 70' stroke='#b08a2a' stroke-width='4'/>" % (x, y, x + 35, y, x, y + 35)
    return s + "</g>"
def bill(lt, t):
    k = min(1, lt / .3)
    return ("<g transform='translate(890 270) scale(%.2f)'><rect x='-130' y='-120' width='260' height='240' rx='14' fill='#fff' %s/>"
            "<text x='0' y='-62' font-size='38' fill='#333' %s>電気代</text><text x='0' y='20' font-size='56' fill='#2fa86a' %s>支払済</text>"
            "<text x='0' y='90' font-size='56' fill='#2fa86a' %s>✓</text></g>") % (.4 + .6 * k, LN, JF, JF, JF)
def V(n, who, **k):
    return dict(who=who, v="t30_" + n, gain=G("t30_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("mr" if who == M else "rm"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def RC(n, jp, mm, ex, bg="rm", **k):   # Rio close-up
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def DK(n, jp, mm, ex, **k):            # Rio in the dark
    return RC(n, jp, mm, ex, bg="nt", dark=.45, **k)
def OJ(n, jp, mm, ex, bg="bk", **k):   # power company staff, on the phone
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, pose={D: "phone_ear"}, **k)
def NR(mm, bg, ex, dur=1.8, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):    # Rio + Mio together, in person only
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
def blackout():
    return DK("00", "電気《でんき》が、消《き》えた！！", "မီး ပျက်သွားပြီ!!", dict(SHOCK, mouth=.8, shake=1), sfx="don", zoom=(1.35, 1.05))
EP = [
    # cold open: the trouble first
    blackout(),
    NR("မိနစ် ၁၀ အရင်က… Mio ဆီက ဖုန်းလာတယ်။", "rm", dict(smile=.8), pose={R: "phone_ear"}, sfx="ring"),
    PH("01", M, "リオ、今夜《こんや》は寒《さむ》いね。あたたかくしてね。", "Rio ရေ ဒီညက အေးတယ်နော်။ နွေးနွေးထွေးထွေး နေဦး။", dict(smile=.7, tilt=-4)),
    PH("02", M, "でも、ヒーターとドライヤーは、[いっしょに使《つか》わないで]ね。", "ဒါပေမဲ့ Heater နဲ့ Dryer ကို တစ်ပြိုင်တည်း မသုံးနဲ့နော်။", dict(smile=.3, brow=.8, tilt=-3)),
    PH("03", R, "はいはい、大丈夫《だいじょうぶ》！", "အေးပါ အေးပါ၊ စိတ်ချ!", dict(smile=1, shut=1, nod=4)),
    NR("ဖုန်းချပြီးတာနဲ့… ❄️", "rm", dict(COLD), sfx="twinkle"),
    dict(RC("04", "さむい〜！ こたつ、オン！ ヒーター、オン！", "ချမ်းတယ်~! Kotatsu ဖွင့်! Heater ဖွင့်!", dict(COLD, smile=.6, brow=.6), svg=appliances(KT, HT))),
    RC("05", "おなかもすいた。電子《でんし》レンジも、オン！", "ဗိုက်လည်း ဆာတယ်။ Microwave လည်း ဖွင့်!", dict(smile=1, happy=1, bounce=.4), svg=appliances(KT, HT, MW)),
    RC("06", "髪《かみ》がぬれてるから……ドライヤーも、オン！", "ဆံပင်လည်း စိုနေတော့… Dryer ပါ ဖွင့်!", dict(HAP), svg=appliances(KT, HT, MW, DR), post=.3),
    blackout(),
    NR("တစ်ခန်းလုံး မှောင်မည်းသွားတယ်… 🕯️", "nt", dict(SHOCK), dark=.6, sfx="fall"),
    DK("07", "ど、どうしよう！ [停電《ていでん》]かな？", "ဘ… ဘယ်လိုလုပ်ရမလဲ! တစ်ရပ်ကွက်လုံး မီးပျက်တာလား?", dict(SHOCK, mouth=.5)),
    PH("08", R, "もしもし、電力会社《でんりょくがいしゃ》ですか？ [電気《でんき》がつきません]！", "ဟဲလို၊ လျှပ်စစ်ကုမ္ပဏီလားခင်ဗျ? မီး မလာတော့ဘူး!", dict(SHOCK, smile=.2), bg="nt", dark=.45),
    OJ("09", "落《お》ち着《つ》いてください。近《ちか》くの家《いえ》は、電気《でんき》がついていますか？", "စိတ်အေးအေးထားပါ။ အနီးနားက အိမ်တွေ မီးလာလား?", dict(smile=.7, nod=3)),
    DK("10", "ええと……あっ、ついてる！ ぼくの部屋《へや》だけだ！", "ဟို… ဟာ၊ လာနေတယ်! ကျွန်တော့်အခန်းပဲ ပျက်တာ!", dict(eye=1.2, brow=.8, look=.7, smile=0), svg=windows),
    DK("11", "まさか……電気代《でんきだい》を払《はら》ってないから！？", "ဒါဆို… မီတာခ မဆောင်ရသေးလို့လား!?", dict(SAD, eye=1.2), sfx="don"),
    OJ("12", "いいえ。ちゃんと、払《はら》ってありますよ。", "မဟုတ်ပါဘူး။ မီတာခ ဆောင်ပြီးသားပါ။", dict(smile=.8, tilt=-3), svg=bill),
    OJ("13", "たぶん、[ブレーカー]が落《お》ちましたね。", "Breaker ကျသွားတာ ဖြစ်မယ်ထင်ပါတယ်။", dict(smile=.6, nod=3), svg=panel_down),
    DK("14", "ブレーカー？ [ブレーカーはどこですか]？", "Breaker? Breaker က ဘယ်မှာလဲ?", dict(worry=.7, brow=.8, tilt=8, smile=0, sweat=1), svg=panel_down),
    OJ("15", "げんかんの上《うえ》などを、見《み》てください。", "အိမ်ဝင်ပေါက် အပေါ်ဘက်ကို ကြည့်ပါ။ (အိမ်အလိုက် နေရာ ကွာတယ်)", dict(smile=.7, lookup=.4)),
    DK("16", "あ、あった！ この箱《はこ》だ！", "တွေ့ပြီ! ဒီသေတ္တာလေးပဲ!", dict(smile=.9, eye=1.15, spark=.6, lookup=.6), svg=panel_down, sfx="twinkle"),
    OJ("17", "最初《さいしょ》に、ドライヤーを消《け》してください。", "အရင်ဆုံး Dryer ကို ပိတ်ပါ။", dict(smile=.5, brow=.6)),
    OJ("18", "それから、下《さ》がっているスイッチを、上《あ》げてください。", "ပြီးမှ အောက်ကျနေတဲ့ ခလုတ်ကို အပေါ် ပြန်တင်ပါ။", dict(smile=.7, nod=3), svg=panel_down),
    RC("19", "わあ、電気《でんき》がついた！", "ဟာ၊ မီး ပြန်လာပြီ!!", dict(HAP, bounce=.6), svg=panel_up, sfx="chime", zoom=(1.3, 1.08)),
    OJ("20", "ヒーターとドライヤーは、[いっしょに使《つか》わないでください]ね。", "Heater နဲ့ Dryer ကို တစ်ပြိုင်တည်း မသုံးပါနဲ့နော်။", dict(smile=.9, shut=1, nod=3)),
    dict(RC("21", "（心《こころ》の声《こえ》）ミオと、同《おな》じこと言《い》ってる……。", "(စိတ်ထဲက) Mio ပြောတာနဲ့ အတူတူပဲ…", dict(sweat=1, look=.6, smile=.2, worry=.4)), inner=1),
    NR("Mio ဆီက ဖုန်းထပ်လာတယ်။ 📱", "rm", dict(smile=.5), sfx="ring", pose={R: "phone_ear"}),
    PH("22", M, "リオ、うちのお風呂《ふろ》がこわれちゃった。今《いま》から行《い》くね！", "Rio၊ ငါ့အိမ်က ရေချိုးခန်း ပျက်သွားလို့။ အခု လာခဲ့မယ်နော်!", dict(worry=.5, smile=.8, tilt=5)),
    PH("23", R, "え、今《いま》！？", "ဟင်၊ အခု!?", dict(SHOCK, mouth=.4)),
    two("24", M, "おじゃましま〜す！ ドライヤー、借《か》りるね！", "ဝင်ခဲ့ပြီနော်~! Dryer ငှားဦးမယ်!", dict(eye=1.2, brow=.8, look=.7, smile=.1), dict(happy=1, smile=1, look=-.4), enter={M: (1250, .9)}, sfx="chime", svg=appliances(KT, HT, x=540)),
    two("25", R, "あっ、待《ま》って！ ヒーターが……！", "အာ၊ နေဦး! Heater ဖွင့်ထားတယ်…!", dict(SHOCK, look=.7), dict(smile=1, shut=1, look=-.5), svg=appliances(KT, HT, DR, x=540)),
    two("26", M, "きゃー！ 何《なに》これ、停電《ていでん》！？", "အမလေး! ဘာဖြစ်တာလဲ၊ မီးပျက်တာလား!?", dict(smile=.5, brow=.4, look=.7), dict(SHOCK, mouth=.6, shake=1), bg="nt", dark=.45, sfx="don"),
    two("27", R, "落《お》ち着《つ》いてください。ブレーカーが落《お》ちました。", "စိတ်အေးအေးထားပါ။ Breaker ကျသွားတာပါ။", dict(shut=1, smile=1, brow=.6, tilt=-5), dict(eye=1.25, brow=.8, look=-.7, smile=.2), bg="nt", dark=.45),
    two("28", M, "すごーい！ リオ、かっこいい♡", "တော်လိုက်တာ! Rio က မိုက်တယ် ♡", dict(smile=1, blush=1, happy=1, look=.6), dict(happy=1, smile=1, blush=1, look=-.6, hearts=1), bg="nt", dark=.45, sfx="heart"),
    two("29", R, "まあね。三分《さんぷん》前《まえ》に、覚《おぼ》えたからね。", "ဒါပေါ့။ လွန်ခဲ့တဲ့ ၃ မိနစ်ကမှ သိထားတာလေ။", dict(shut=1, smile=1, nod=4), dict(smile=.6, brow=.4, look=-.7, tilt=5), bg="nt", dark=.45, post=.3),
    NR("Breaker ပြန်တင်လိုက်တယ်… မီး ပြန်လာပြီ ✨", "rm", dict(HAP), sfx="chime", svg=panel_up),
    V("30", M, shot="mio", jp="やった！ じゃあ、ドライヤーもオン！", mm="ဟေး! ဒါဆို Dryer ဖွင့်ပြီ!", bg="rm", ex={M: dict(happy=1, smile=1, spark=1, tilt=-8)}, svg=appliances(KT, HT, DR), post=.0),
    dict(RC("31", "やめて〜〜〜！！", "မလုပ်ပါနဲ့~~~!!", dict(SHOCK, mouth=.9, shake=1, tears=1), zoom=(1.35, 1.1)), gap=.1),
    NR("ပြန်မှောင်သွားပြန်ပြီ… 🕯️😂", "nt", dict(SAD), dark=.65, sfx="don", dur=2.0),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော Breaker ကျဖူးလား? 👇<br>1 = ကျဖူးတယ်　2 = မကျဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("電気《でんき》のトラブルで使《つか》う言葉《ことば》！",
         [("電気《でんき》がつきません", "မီး မလာပါဘူး 💡"),
          ("停電《ていでん》ですか", "မီးပျက်တာလား ⚡"),
          ("ブレーカーはどこですか", "Breaker က ဘယ်မှာလဲ 🔌"),
          ("いっしょに使《つか》わないでください", "တစ်ပြိုင်တည်း မသုံးပါနဲ့ 🚫")])
