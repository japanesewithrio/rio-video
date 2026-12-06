"""Puppet EP.22 — 銀行で口座を作ろう！？ (Claude's script in Ye's style). Rio opens a bank account; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep22.mp4"
MUSIC = None
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"st": "pp_bg_street_autumn.png", "bk": "of_bg_office.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်ဘဏ်မှာ ငွေစာရင်းဖွင့်ရင်<br>ဒါကို လုံးဝ မလုပ်ပါနဲ့! 😱🏦"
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
    return dict(who=who, v="t22_" + n, gain=G("t22_" + n), **k)
EP = [
    dict(V("01", R, shot="rio", jp="お[給料《きゅうりょう》]が入《はい》るから、銀行《ぎんこう》で[口座《こうざ》]を作《つく》ろう！", mm="လစာ ဝင်မှာမို့ ဘဏ်မှာ အကောင့် ဖွင့်မယ်!", bg="st", ex={R: dict(smile=.9, spark=.6, brow=.5)})),
    dict(dur=1.6, shot="rio", jp="", mm="Rio က ဘဏ်ထဲ ဝင်တယ်။", bg="bk", ex={R: dict(smile=.7, spark=.5)}),
    dict(V("02", R, shot="rio", jp="すみません。口座《こうざ》を、作《つく》りたいです！", mm="တစ်ဆိတ်လောက်။ အကောင့် ဖွင့်ချင်ပါတယ်!", bg="bk", ex={R: dict(smile=.9, brow=.5, nod=3)})),
    dict(V("03", M, shot="mio", jp="はい。それでは、[在留《ざいりゅう》カード]を見《み》せてください。", mm="ဟုတ်ကဲ့။ ဒါဆို နေထိုင်ခွင့်ကတ် ပြပေးပါ။", bg="bk", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("04", R, shot="rio", jp="はい、どうぞ！ あの、[はんこ]は、持《も》っていません。", mm="ဟုတ်ကဲ့၊ ရော့! ဒါပေမယ့် တံဆိပ်ခတ်တံဆိပ် (hanko) မရှိဘူး။", bg="bk", ex={R: dict(smile=.5, brow=.8, worry=.5, sweat=.5)})),
    dict(V("05", M, shot="mio", jp="大丈夫《だいじょうぶ》です。[サイン]でも、できますよ。", mm="ရပါတယ်။ လက်မှတ်နဲ့လည်း ရပါတယ်။", bg="bk", ex={M: dict(happy=1, smile=1, tilt=-3)}, girl=True)),
    dict(V("06", R, shot="rio", jp="よかった〜！", mm="တော်သေးတာပေါ့~!", bg="bk", ex={R: dict(HAP)})),
    dict(V("07", M, shot="mio", jp="次《つぎ》は、[暗証番号《あんしょうばんごう》]を決《き》めてください。四《よん》けたの数字《すうじ》です。", mm="နောက်တစ်ခု ပင်နံပါတ် ရွေးပေးပါ။ ဂဏန်း ၄ လုံးပါ။", bg="bk", ex={M: dict(smile=.8, brow=.5, tilt=3)}, girl=True)),
    dict(V("08", R, shot="rio", jp="ぼくの、誕生日《たんじょうび》にします！", mm="ငါ့မွေးနေ့ နဲ့ လုပ်မယ်!", bg="bk", ex={R: dict(smile=1, spark=.8, nod=4, brow=.6)})),
    dict(V("09", M, shot="mio", jp="誕生日《たんじょうび》は、あぶないです。人《ひと》が、すぐ、わかりますから。", mm="မွေးနေ့က အန္တရာယ်ရှိတယ်။ လူတွေ လွယ်လွယ်နဲ့ သိနိုင်လို့။", bg="bk", ex={M: dict(smile=.3, brow=.8, tilt=-4, worry=.4)}, girl=True)),
    dict(V("10", R, shot="rio", jp="じゃあ、いち、に、さん、よん！", mm="ဒါဆို ၁၂၃၄!", bg="bk", ex={R: dict(smile=.9, brow=.6, nod=3, spark=.4)})),
    dict(V("11", M, shot="mio", jp="それも、だめです！", mm="အဲဒါလည်း မရဘူး!", bg="bk", ex={M: dict(eye=1.2, brow=.9, smile=.2, tilt=5)}, girl=True, sfx="don")),
    dict(V("12", R, shot="rio", jp="むずかしいなあ……。それなら、[七七三一《なな・なな・さん・いち》]！", mm="ခက်လိုက်တာ… ဒါဆို ၇၇၃၁!", bg="bk", ex={R: dict(smile=1, spark=.9, brow=.7, nod=5, mouth=.7)})),
    dict(V("13", M, shot="mio", jp="大《おお》きい声《こえ》で、言《い》わないでください！", mm="အသံကျယ်ကျယ် မပြောပါနဲ့!", bg="bk", ex={M: dict(SHOCK, mouth=.5, tilt=-3)}, girl=True, sfx="don")),
    dict(V("14", M, shot="mio", jp="暗証番号《あんしょうばんごう》は、[人《ひと》に教《おし》えちゃだめ]です。", mm="ပင်နံပါတ်ကို လူတွေကို မပြောရဘူး။", bg="bk", ex={M: dict(smile=.4, brow=.7, tilt=4, look=-.4)}, girl=True)),
    dict(V("15", R, shot="rio", jp="あっ、ごめんなさい……。", mm="အာ့… ဆောရီးပါ…", bg="bk", ex={R: dict(SAD, mouth=.2, blush=.7)})),
    dict(dur=2.0, shot="rio", jp="", mm="နောက်တစ်ပတ်… ကတ်ရောက်လာပြီ။ ATM ရှေ့မှာ…", bg="st", ex={R: dict(smile=.8, spark=.6, look=.5)}),
    dict(V("16", R, shot="rio", jp="あれ？ 暗証番号《あんしょうばんごう》……なんだっけ？", mm="ဟင်? ပင်နံပါတ်… ဘာလဲ?", bg="st", ex={R: dict(SHOCK)}, sfx="don")),
    dict(V("17", R, shot="rio", jp="……思《おも》い出《だ》せない！", mm="…မမှတ်မိတော့ဘူး!", bg="st", ex={R: dict(droop=.6, eye=1.2, worry=1, sweat=1, smile=0, pale=.4)}, pose={R: "facepalm"})),
    dict(dur=1.7, shot="rio", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("18", R, shot="rio", jp="ミオ！ 暗証番号《あんしょうばんごう》、わすれた！", mm="Mio! ပင်နံပါတ် မေ့သွားပြီ!", bg="rm", ex={R: dict(SHOCK)}, pose={R: "phone_ear"})),
    dict(V("19", M, shot="mio", jp="メモは、してないの？", mm="မှတ်ထားတာ မရှိဘူးလား?", bg="nt", ex={M: dict(smile=.4, brow=.6, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("20", R, shot="rio", jp="した！ カードに、書《か》いた！", mm="မှတ်ထားတယ်! ကတ်ပေါ်မှာ ရေးထားတယ်!", bg="rm", ex={R: dict(smile=.9, brow=.6, nod=4, spark=.4)}, pose={R: "phone_ear"})),
    dict(V("21", M, shot="mio", jp="それが、いちばん、だめーっ！！", mm="အဲဒါက အဆိုးဆုံးပဲ!!", bg="nt", ex={M: dict(SHOCK, mouth=.8, tilt=-4)}, pose={M: "phone_ear"}, sfx="don")),
    dict(V("22", M, shot="mio", jp="カードを落《お》としたら、だれでも、お金《かね》が出《だ》せちゃうよ！", mm="ကတ်ကျသွားရင် ဘယ်သူမဆို ပိုက်ဆံထုတ်လို့ရသွားမယ်!", bg="nt", ex={M: dict(eye=1.2, brow=.9, smile=.2, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("23", R, shot="rio", jp="ええっ！ ぼくの、お給料《きゅうりょう》が！", mm="ဟာ! ငါ့လစာ!", bg="rm", ex={R: dict(SHOCK, shake=1, mouth=.7)}, pose={R: "phone_ear"}, sfx="fall")),
    dict(dur=1.8, shot="rio", jp="", mm="Rio က ဘဏ်ကို ပြေးသွားတယ်!", bg="bk", ex={R: dict(eye=1.2, worry=.8, sweat=1, smile=0)}),
    dict(V("24", R, shot="two", jp="たすけてください！ カードに、暗証番号《あんしょうばんごう》を、書《か》いちゃいました！", mm="ကူညီပါ! ကတ်ပေါ်မှာ ပင်နံပါတ် ရေးမိတယ်!", bg="bk", staff=True, ex={R: dict(SHOCK, mouth=.6), M: dict(smile=.4, brow=.7, tilt=3)})),
    dict(V("25", M, shot="two", jp="……はい。新《あたら》しい番号《ばんごう》を、決《き》めましょう。", mm="…ဟုတ်ကဲ့။ နံပါတ်အသစ် ရွေးကြရအောင်။", bg="bk", staff=True, ex={R: dict(smile=.6, sweat=.8), M: dict(smile=.3, brow=.6, tilt=-4)})),
    dict(V("26", R, shot="two", jp="今度《こんど》は、だれにも、言《い》いません。……ごー、ごー、ぜろ、に。", mm="ဒီတစ်ခါ ဘယ်သူ့ကိုမှ မပြောတော့ဘူး။ …၅၅၀၂။", bg="bk", staff=True, ex={R: dict(shut=1, smile=1, spark=.8, nod=4, brow=.5), M: dict(smile=0, brow=.6, look=-.4)}, pose={R: "shh"})),
    dict(V("27", M, shot="two", jp="……言《い》ってます。", mm="…ပြောနေတာပဲ။", bg="bk", staff=True, ex={R: dict(smile=.4, sweat=1, blush=.9), M: dict(smile=0, brow=.9, worry=.7, tilt=-6)}, post=.4)),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("銀行《ぎんこう》で使《つか》う言葉《ことば》！",
         [("口座《こうざ》を作《つく》りたいです", "အကောင့် ဖွင့်ချင်ပါတယ်"),
          ("在留《ざいりゅう》カードを見《み》せてください", "နေထိုင်ခွင့်ကတ် ပြပေးပါ"),
          ("暗証番号《あんしょうばんごう》", "ပင်နံပါတ် (လူမသိစေနဲ့!)"),
          ("サインでもできます", "လက်မှတ်နဲ့လည်း ရပါတယ်")])
