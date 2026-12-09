"""Puppet EP.25 — 美容院で大失敗！？ (Claude's script in Ye's style). 「一センチ切って」vs「一センチにして」. Cold open, ~90s; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep25.mp4"
MUSIC = None
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"sl": "sl_bg_salon.png", "rs": "pp_bg_cafe.png", "st": "pp_bg_street_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်ဆံပင်ဆိုင်မှာ<br>စကားတစ်လုံး မှားသွားရင်…? 😱✂️"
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
def V(n, who, **k):
    return dict(who=who, v="t25_" + n, gain=G("t25_" + n), **k)
def PH(n, who, jp, mm, ex, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg="nt" if who == M else "rm", ex={who: ex}, pose={who: "phone_ear"}, **k)
def SL(n, who, jp, mm, r, p, **k):   # at the salon: Rio + stylist
    return V(n, who, shot="two", jp=jp, mm=mm, bg="sl", staff=True, nocap=True, ex={R: r, M: p}, **k)
EP = [
    # cold open: the trouble first
    dict(V("00", R, shot="rio", jp="ぼくの[髪《かみ》]がないーー！！", mm="ငါ့ဆံပင် မရှိတော့ဘူးーー!!", bg="sl", ex={R: dict(SHOCK, mouth=.8, shake=1)}, sfx="don", zoom=(1.35, 1.05)), buzz=True),
    dict(dur=1.7, shot="rio", jp="", mm="၁ နာရီ အရင်က… Rio က Mio ဆီ ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(smile=.8)}, pose={R: "phone_ear"}, sfx="ring"),
    PH("01", R, "ミオ！ 明日《あした》、面接《めんせつ》だから、髪《かみ》を切《き》りたい！", "Mio! မနက်ဖြန် အင်တာဗျူးမို့ ဆံပင်ညှပ်ချင်တယ်!", dict(smile=.9, brow=.6, spark=.4)),
    PH("02", M, "いいね。[予約《よやく》]はした？", "ကောင်းတယ်။ booking လုပ်ပြီးပြီလား?", dict(smile=.7, tilt=3)),
    PH("03", R, "してない！", "မလုပ်ဘူး!", dict(smile=1, shut=1, brow=.6, nod=4)),
    PH("04", M, "写真《しゃしん》を見《み》せて、「[こんな感《かん》じにしてください]」って言《い》ってね。", "ဓာတ်ပုံပြပြီး 「ဒီပုံစံမျိုး လုပ်ပေးပါ」 လို့ ပြောနော်။", dict(smile=.6, brow=.5, tilt=-3)),
    dict(dur=1.6, shot="rio", jp="", mm="Rio က ဆံပင်ဆိုင် (美容院) ကို ရောက်ပြီ။", bg="st", ex={R: dict(smile=.9, spark=.5)}, sfx="step"),
    SL("05", R, "すみません。[予約《よやく》してないんですが]、いいですか？", "တစ်ဆိတ်လောက်။ booking မလုပ်ထားပါဘူး၊ ရမလား?", dict(smile=.6, brow=.5), dict(smile=.6, tilt=3)),
    SL("06", M, "はい、大丈夫《だいじょうぶ》ですよ。今日《きょう》はどうしますか？", "ရပါတယ်။ ဒီနေ့ ဘယ်လို ညှပ်မလဲ?", dict(smile=.8), dict(smile=.8, brow=.4, tilt=-2)),
    SL("07", R, "[一《いっ》センチで]、お願《ねが》いします！", "၁ cm နဲ့ လုပ်ပေးပါ!", dict(HAP), dict(smile=.4, brow=.7), cape=True),
    SL("08", M, "えっ、一《いっ》センチ？ 本当《ほんとう》にいいんですか？", "ဟင်၊ ၁ cm? တကယ် ရလို့လား?", dict(smile=.8), dict(smile=.1, brow=1, eye=1.2, tilt=5), cape=True),
    SL("09", R, "はい！ ぼく、ちょっと寝《ね》ます……。", "ရတယ်! ကျွန်တော် ခဏ အိပ်လိုက်ဦးမယ်…", dict(shut=1, smile=.8, nod=8, tilt=6), dict(smile=.2, brow=.7, look=-.4), cape=True),
    dict(dur=2.2, shot="rio", jp="", mm="ဂျီးー ဂျီးー… ✂️ မိနစ် ၃၀ ကြာတော့…", bg="sl", ex={R: dict(shut=1, smile=.7, tilt=7, nod=6)}, cape=True, sfx="clipper", quake=.15),
    SL("10", M, "お客《きゃく》さま、終《お》わりましたよ。", "ဧည့်သည်ရေ၊ ပြီးပါပြီ။", dict(shut=1, smile=.5, nod=6), dict(smile=.8, tilt=3), cape=True, buzz=True),
    dict(V("00", R, shot="rio", jp="ぼくの[髪《かみ》]がないーー！！", mm="ငါ့ဆံပင် မရှိတော့ဘူးーー!!", bg="sl", ex={R: dict(SHOCK, mouth=.8, shake=1)}, sfx="don", zoom=(1.35, 1.05)), buzz=True, cape=True),
    SL("12", M, "「一《いっ》センチ[に]してください」だと、思《おも》いました。", "「၁ cm ပဲ ချန်ပေးပါ」 လို့ ထင်လိုက်တာ။", dict(SHOCK), dict(smile=.2, worry=.8, sweat=1), buzz=True, cape=True),
    SL("13", R, "違《ちが》います！ 一《いっ》センチ、切《き》ってほしかったんです！", "မဟုတ်ဘူး! ၁ cm လောက်ပဲ ဖြတ်စေချင်တာ!", dict(SHOCK, mouth=.7, tears=1), dict(smile=0, brow=.8, tilt=-4), buzz=True, cape=True),
    SL("14", M, "それは「一《いっ》センチ[切《き》って]ください」ですね……。", "အဲဒါဆို 「၁ cm ဖြတ်ပေးပါ」 လို့ ပြောရတာပါ…", dict(SAD), dict(smile=.3, sweat=1, look=-.5), buzz=True, cape=True),
    dict(dur=1.7, shot="rio", jp="", mm="အပြန်လမ်းမှာ…", bg="st", ex={R: dict(SAD)}, buzz=True, pose={R: "phone_ear"}, sfx="fall"),
    PH("16", R, "ミオ……。髪《かみ》が、一《いっ》センチになった……。", "Mio… ဆံပင်က ၁ cm ဖြစ်သွားပြီ…", dict(SAD, mouth=.2), buzz=True),
    PH("17", M, "えっ！ 写真《しゃしん》は見《み》せなかったの？", "ဟင်! ဓာတ်ပုံ မပြခဲ့ဘူးလား?", dict(eye=1.2, brow=.9, smile=.2, tilt=4)),
    PH("18", R, "見《み》せるの、忘《わす》れた……。", "ပြဖို့ မေ့သွားတယ်…", dict(SAD, blush=.6), buzz=True),
    PH("19", M, "大丈夫《だいじょうぶ》。髪《かみ》は、また伸《の》びるよ。", "ရပါတယ်။ ဆံပင်က ပြန်ရှည်လာမှာပါ။", dict(smile=.8, tilt=-4)),
    PH("20", R, "明日《あした》の面接《めんせつ》までに？", "မနက်ဖြန် အင်တာဗျူးမတိုင်ခင်လား?", dict(smile=.5, spark=.5, brow=.8), buzz=True),
    PH("21", M, "……それは、無理《むり》。", "…အဲဒါတော့ မဖြစ်နိုင်ဘူး။", dict(smile=.2, brow=.6, look=-.5)),
    dict(dur=1.8, shot="rio", jp="", mm="နောက်နေ့… ရာမန်ဆိုင် အင်တာဗျူး 🍜", bg="rs", ex={R: dict(SAD, sweat=1)}, buzz=True),
    V("22", D, shot="dad", jp="おお！ いい頭《あたま》ですね！ うちはラーメンの店《みせ》ですから。[合格《ごうかく》]！", mm="အိုး! ခေါင်းက မိုက်တယ်! ငါတို့က ရာမန်ဆိုင်လေ။ အောင်တယ်!", bg="rs", ex={D: dict(happy=1, smile=1, nod=5, brow=.7)}, sfx="twinkle"),
    dict(V("23", R, shot="rio", jp="えっ！ [合格《ごうかく》]！？", mm="ဟာ! အောင်တယ်!?", bg="rs", ex={R: dict(eye=1.3, brow=1, smile=.8, mouth=.7, spark=1)}, sfx="don"), buzz=True),
    PH("24", R, "ミオ！ ぼく、来月《らいげつ》も一《いっ》センチにする！", "Mio! ငါ နောက်လလည်း ၁ cm ပဲ ညှပ်မယ်!", dict(HAP), buzz=True),
    dict(PH("25", M, "[気《き》に入《い》ってる]じゃん！", "ကြိုက်သွားတာပဲ မဟုတ်လား!", dict(happy=1, smile=1, tilt=-6, bounce=.6)), post=.4),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, buzz=True, jp="リオをフォローしてね！", mm="မင်းရော ဆံပင်ညှပ်ရင်း အလွဲဖြစ်ဖူးလား? 👇<br>1 = ဖူးတယ်　2 = မဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, buzz=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("美容院《びよういん》で使《つか》う言葉《ことば》！",
         [("予約《よやく》してないんですが", "booking မလုပ်ထားပါဘူး"),
          ("こんな感《かん》じにしてください", "ဒီပုံစံမျိုး လုပ်ပေးပါ"),
          ("一《いっ》センチ切《き》ってください", "၁ cm ဖြတ်ပေးပါ ✂️"),
          ("一《いっ》センチにしてください", "၁ cm ပဲ ချန်ပေးပါ ⚠️")])
