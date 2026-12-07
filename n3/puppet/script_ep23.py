"""Puppet EP.23 — 引っ越しの届け！？ 区役所 (Claude's script in Ye's style). Rio forgot 転出届 on the last day; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep23.mp4"
MUSIC = None
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"st": "pp_bg_street_autumn.png", "bk": "of_bg_office.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ အိမ်ပြောင်းပြီး<br>ဒီစာရွက်ကို မတင်ရင် ဘာဖြစ်မလဲ? 😱🏠"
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
def V(n, who, **k):
    return dict(who=who, v="t23_" + n, gain=G("t23_" + n), **k)
EP = [
    dict(V("01", R, shot="rio", jp="[引《ひ》っ越《こ》し]が、終《お》わった！ 新《あたら》しい部屋《へや》、さいこう！", mm="အိမ်ပြောင်းပြီးပြီ! အခန်းသစ် အကောင်းဆုံးပဲ!", bg="st", ex={R: dict(smile=1, spark=.8, brow=.6, nod=3)})),
    dict(dur=1.8, shot="rio", jp="", mm="Rio က 区役所 (ရပ်ကွက်ရုံး) ကို သွားတယ်။", bg="bk", ex={R: dict(smile=.7, spark=.5)}),
    dict(V("02", R, shot="rio", jp="すみません。引《ひ》っ越《こ》したので、[住所《じゅうしょ》の届《とど》け]を、出《だ》したいです！", mm="တစ်ဆိတ်လောက်။ အိမ်ပြောင်းထားလို့ လိပ်စာ အသိပေးစာ တင်ချင်ပါတယ်!", bg="bk", ex={R: dict(smile=.9, brow=.5, nod=3)})),
    dict(V("03", M, shot="mio", jp="はい。[在留《ざいりゅう》カード]を、見《み》せてください。", mm="ဟုတ်ကဲ့။ နေထိုင်ခွင့်ကတ် ပြပေးပါ။", bg="bk", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("04", R, shot="rio", jp="はい、どうぞ！", mm="ဟုတ်ကဲ့၊ ရော့!", bg="bk", ex={R: dict(smile=.9, brow=.5, nod=3)})),
    dict(V("05", M, shot="mio", jp="前《まえ》の区役所《くやくしょ》で、[転出届《てんしゅつとどけ》]は、出《だ》しましたか？", mm="အရင်နေတဲ့ ရပ်ကွက်ရုံးမှာ 転出届 (ထွက်ခွာကြောင်းစာ) တင်ပြီးပြီလား?", bg="bk", ex={M: dict(smile=.5, brow=.6, tilt=3)}, girl=True)),
    dict(V("06", R, shot="rio", jp="てんしゅつ……？ いいえ、出《だ》していません。", mm="တန်ရှုစု…? မတင်ရသေးပါဘူး။", bg="bk", ex={R: dict(smile=.3, brow=.8, worry=.6, sweat=.6)})),
    dict(V("07", M, shot="mio", jp="それなら、ここでは、できません。", mm="ဒါဆို ဒီမှာ မလုပ်နိုင်ပါဘူး။", bg="bk", ex={M: dict(smile=.2, brow=.8, tilt=-4, worry=.4)}, girl=True, sfx="don")),
    dict(V("08", R, shot="rio", jp="ええっ！ なんでですか！？", mm="ဟင်! ဘာကြောင့်လဲ!?", bg="bk", ex={R: dict(SHOCK, mouth=.6)}, sfx="don")),
    dict(V("09", M, shot="mio", jp="引《ひ》っ越《こ》す前《まえ》に、前《まえ》の区役所《くやくしょ》で、出《だ》す紙《かみ》です。", mm="မပြောင်းခင် အရင်ရပ်ကွက်ရုံးမှာ တင်ရတဲ့ စာရွက်ပါ။", bg="bk", ex={M: dict(smile=.4, brow=.7, tilt=4)}, girl=True)),
    dict(dur=1.7, shot="rio", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("10", R, shot="rio", jp="ミオ！ てんしゅつ届《とど》け、出《だ》してなかった！", mm="Mio! 転出届 မတင်ထားမိဘူး!", bg="rm", ex={R: dict(SHOCK)}, pose={R: "phone_ear"})),
    dict(V("11", M, shot="mio", jp="えっ！？ 引《ひ》っ越《こ》す前《まえ》に、前《まえ》の区役所《くやくしょ》へ、行《い》くんだよ！", mm="ဟင်!? မပြောင်းခင် အရင်ရပ်ကွက်ရုံးကို သွားရတာလေ!", bg="nt", ex={M: dict(SHOCK, mouth=.6, tilt=-3)}, pose={M: "phone_ear"}, sfx="don")),
    dict(V("12", M, shot="mio", jp="……今日《きょう》は、引《ひ》っ越《こ》して、何日目《なんにちめ》？", mm="…ဒီနေ့က ပြောင်းပြီး ဘယ်နှစ်ရက်မြောက်လဲ?", bg="nt", ex={M: dict(smile=.3, brow=.7, worry=.4, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("13", R, shot="rio", jp="……[十四日目《じゅうよっかめ》]。", mm="…၁၄ ရက်မြောက်။", bg="rm", ex={R: dict(SAD, mouth=.2)}, pose={R: "phone_ear"})),
    dict(V("14", M, shot="mio", jp="最後《さいご》の日《ひ》じゃん！ 前《まえ》の区役所《くやくしょ》は、五時《ごじ》までだよ！", mm="နောက်ဆုံးနေ့ပဲ! အရင်ရပ်ကွက်ရုံးက ၅ နာရီအထိပဲ!", bg="nt", ex={M: dict(eye=1.2, brow=.9, smile=.2, tilt=4)}, pose={M: "phone_ear"}, sfx="don")),
    dict(V("15", R, shot="rio", jp="ええっ！ 今《いま》、四時《よじ》だ！", mm="ဟင်! အခု ၄ နာရီပဲ!", bg="rm", ex={R: dict(SHOCK, shake=1, mouth=.7)}, pose={R: "phone_ear"}, sfx="fall")),
    dict(V("16", M, shot="mio", jp="走《はし》って！！", mm="ပြေးတော့!!", bg="nt", ex={M: dict(eye=1.2, brow=1, smile=.1, tilt=5, mouth=.8)}, pose={M: "phone_ear"}, sfx="don")),
    dict(dur=2.2, shot="rio", jp="", mm="Rio က အားကုန်ပြေးတယ်!!", bg="st", ex={R: dict(eye=1.2, worry=.8, sweat=1, smile=0)}, sfx="runsteps"),
    dict(V("17", R, shot="two", jp="はぁ、はぁ……[転出届《てんしゅつとどけ》]を、お願《ねが》いします！", mm="ဟား ဟား… 転出届 တင်ပေးပါ!", bg="bk", girl=True, ex={R: dict(SHOCK, mouth=.7, sweat=1), M: dict(smile=.4, brow=.6, tilt=3)})),
    dict(V("18", M, shot="two", jp="はい。……五時《ごじ》、一分前《いっぷんまえ》ですよ。", mm="ဟုတ်ကဲ့။ …၅ နာရီ ၁ မိနစ်အလို ပါပဲ။", bg="bk", girl=True, ex={R: dict(smile=.4, sweat=1), M: dict(smile=.5, brow=.5, tilt=-3)})),
    dict(V("19", R, shot="two", jp="間《ま》に合《あ》ったー！", mm="အချိန်မီပြီ!", bg="bk", girl=True, ex={R: dict(HAP), M: dict(smile=.7, tilt=3)})),
    dict(V("20", M, shot="two", jp="では、新《あたら》しい区役所《くやくしょ》で、[転入届《てんにゅうとどけ》]を、出《だ》してくださいね。", mm="ဒါဆို အိမ်သစ်ရှိရာ ရပ်ကွက်ရုံးမှာ 転入届 (ဝင်ရောက်ကြောင်းစာ) တင်ပေးပါနော်။", bg="bk", girl=True, ex={R: dict(smile=.6, sweat=.5), M: dict(smile=.7, brow=.4, tilt=3)})),
    dict(V("21", R, shot="two", jp="はい！ 走《はし》ります！！", mm="ဟုတ်ကဲ့! ပြေးပါမယ်!!", bg="bk", girl=True, ex={R: dict(eye=1.1, brow=.8, smile=.8, nod=4, spark=.4), M: dict(smile=.6, tilt=3)})),
    dict(dur=2.2, shot="rio", jp="", mm="အိမ်သစ်ရှိရာ ရပ်ကွက်ရုံးရှေ့… ၅ နာရီ ၁ မိနစ်ကျော်။", bg="st", ex={R: dict(droop=.5, worry=.6, sweat=1, smile=0)}, sfx="doors"),
    dict(V("22", R, shot="rio", jp="……閉《し》まってる……。", mm="…ပိတ်သွားပြီ…", bg="st", ex={R: dict(SAD, mouth=.2)}, pose={R: "facepalm"})),
    dict(V("23", R, shot="rio", jp="……あした、行《い》きます。", mm="…မနက်ဖြန် သွားပါမယ်။", bg="st", ex={R: dict(SAD, mouth=.2, blush=.5)})),
    dict(dur=1.8, shot="rio", jp="", mm="Mio ဆီက ဖုန်းလာတယ်။", bg="rm", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("24", M, shot="mio", jp="だから、引《ひ》っ越《こ》す前《まえ》にって、言《い》ったのに〜！", mm="ဒါကြောင့် မပြောင်းခင်ဆိုပြီး ပြောထားတာကို~!", bg="nt", ex={M: dict(eye=1.2, brow=.9, smile=.2, tilt=-4)}, pose={M: "phone_ear"}, sfx="don")),
    dict(V("25", R, shot="rio", jp="ごめんなさーい！", mm="ဆောရီးပါ~!", bg="rm", ex={R: dict(SAD, mouth=.5, blush=.7)}, pose={R: "phone_ear"}, post=.4)),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("引《ひ》っ越《こ》しの届《とど》け！",
         [("転出届《てんしゅつとどけ》", "အရင်နေရာမှာ တင် (မပြောင်းခင်)"),
          ("転入届《てんにゅうとどけ》", "အိမ်သစ်နေရာမှာ တင်"),
          ("十四日《じゅうよっか》以内《いない》", "ပြောင်းပြီး ၁၄ ရက်အတွင်း"),
          ("在留《ざいりゅう》カードを見《み》せてください", "နေထိုင်ခွင့်ကတ် ပြပေးပါ")])
