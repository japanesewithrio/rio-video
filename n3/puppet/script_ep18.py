"""Puppet EP.18 — コンビニで「大丈夫です」！？ (Claude's script in Ye's style). Rio at the konbini; phone call = separate close-ups. AivisSpeech にせ / コハク."""
import os, wave
import numpy as np
OUT = "puppet_ep18.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"kb": "kb_bg_in.png", "st": "pp_bg_street_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ကွန်ဗီနီမှာ「大丈夫です」လို့ပြောရင်<br>ဘာဖြစ်မလဲ သိလား? 😱"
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
    return dict(who=who, v="t18_" + n, gain=G("t18_" + n), **k)
EP = [
    dict(V("01", R, shot="rio", bg="st", jp="仕事《しごと》、おわった！ お腹《なか》ぺこぺこ！ コンビニで、[お弁当《べんとう》]を買《か》おう！", mm="အလုပ်ပြီးပြီ! ဗိုက်ဆာလိုက်တာ! ကွန်ဗီနီမှာ ထမင်းဘူး ဝယ်မယ်!", ex={R: dict(smile=.8, brow=.5, spark=1, bounce=.5)}, pose={R: "belly"})),
    dict(dur=1.5, shot="rio", bg="kb", jp="", mm="Rio က ကွန်ဗီနီထဲ ဝင်တယ်။", ex={R: dict(smile=.7, spark=.6)}),
    dict(V("02", M, shot="mio", bg="kb", jp="いらっしゃいませ。", mm="ကြိုဆိုပါတယ်။", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("03", R, shot="rio", bg="kb", jp="これ、お願《ねが》いします！", mm="ဒါလေး ပေးပါ!", ex={R: dict(smile=.9, brow=.4, nod=3)})),
    dict(V("04", M, shot="mio", bg="kb", jp="お弁当《べんとう》は、[温《あたた》めますか]？", mm="ထမင်းဘူးကို ပူအောင် လုပ်ပေးရမလား?", ex={M: dict(smile=.7, brow=.3, tilt=3)}, girl=True)),
    dict(V("05", R, shot="rio", bg="kb", jp="[大丈夫《だいじょうぶ》です]！", mm="OK ပါ! (ရတယ်!)", ex={R: dict(smile=1, brow=.5, nod=5, spark=.5)})),
    dict(V("06", M, shot="mio", bg="kb", jp="あ、はい……。[お箸《はし》]は、お付《つ》けしますか？", mm="အ… ဟုတ်ကဲ့… တူ ထည့်ပေးရမလား?", ex={M: dict(smile=.5, brow=.5, tilt=-3, look=-.2)}, girl=True)),
    dict(V("07", R, shot="rio", bg="kb", jp="大丈夫《だいじょうぶ》です！", mm="OK ပါ!", ex={R: dict(smile=1, brow=.5, nod=5)})),
    dict(V("08", M, shot="mio", bg="kb", jp="……はい。[袋《ふくろ》]は、いりますか？", mm="…ဟုတ်ကဲ့။ အိတ် လိုလား?", ex={M: dict(smile=.3, brow=.7, tilt=-5, worry=.3)}, girl=True)),
    dict(V("09", R, shot="rio", bg="kb", jp="大丈夫《だいじょうぶ》です！", mm="OK ပါ!", ex={R: dict(smile=1, brow=.5, nod=5, spark=.5)})),
    dict(V("10", M, shot="mio", bg="kb", jp="……わかりました。六百八十円《ろっぴゃくはちじゅうえん》です。", mm="…နားလည်ပါပြီ။ 680 ယန် ပါ။", ex={M: dict(smile=.3, brow=.6, tilt=-6, look=-.3)}, girl=True)),
    dict(dur=1.6, shot="rio", bg="st", jp="", mm="Rio က လက်နှစ်ဖက်နဲ့ ပစ္စည်းတွေ ဖက်ပြီး ပြန်တယ်…", ex={R: dict(smile=.7, worry=.2)}, pose={R: "haul"}),
    dict(V("11", R, shot="rio", bg="st", jp="あっ！ [落《お》ちた]！", mm="အာ! ကျသွားပြီ!", ex={R: dict(SHOCK)}, sfx="fall")),
    dict(V("12", R, shot="rio", bg="rm", jp="お弁当《べんとう》が……[冷《つめ》たい]。お箸《はし》も……ない……。", mm="ထမင်းဘူးက… အေးနေတယ်။ တူလည်း… မပါဘူး…။", ex={R: dict(SAD, mouth=.3)}, end={R: dict(SAD, droop=1, nod=8)}, post=.4)),
    dict(dur=1.5, shot="rio", bg="rm", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("13", R, shot="rio", bg="rm", jp="ミオ、コンビニで「大丈夫《だいじょうぶ》です」って言《い》ったら、お弁当《べんとう》が、冷《つめ》たいんだけど！", mm="Mio ရေ၊ ကွန်ဗီနီမှာ 「大丈夫です」လို့ ပြောလိုက်တော့ ထမင်းဘူးက အေးနေတယ်!", ex={R: dict(eye=1.2, brow=1, worry=1, sweat=1, smile=0, wavy=1, shake=.4)}, pose={R: "phone_ear"})),
    dict(V("14", M, shot="mio", bg="nt", jp="えっ！？「大丈夫《だいじょうぶ》です」って、言《い》ったの！？ それは、[いりません]って意味《いみ》だよ！", mm="ဟင်!? 「大丈夫です」လို့ ပြောလိုက်တာလား!? အဲ့ဒါ မလိုပါဘူးလို့ ဆိုလိုတာနော်!", ex={M: dict(eye=1.25, brow=.9, smile=.2, tilt=5)}, pose={M: "phone_ear"})),
    dict(V("15", R, shot="rio", bg="rm", jp="えっ！？「大丈夫《だいじょうぶ》です」は、「OK」じゃないの？", mm="ဟင်!? 「大丈夫です」က OK လို့ ဆိုလိုတာ မဟုတ်ဘူးလား?", ex={R: dict(eye=1.3, brow=1, worry=.7, sweat=1, smile=0)}, pose={R: "phone_ear"})),
    dict(V("16", M, shot="mio", bg="nt", jp="コンビニでは、[いらない時《とき》]に、言《い》うんだよ。", mm="ကွန်ဗီနီမှာတော့ မလိုတဲ့အခါမှ ပြောတာပါ။", ex={M: dict(smile=.6, brow=.4, tilt=-3)}, pose={M: "phone_ear"})),
    dict(V("17", R, shot="rio", bg="rm", jp="じゃあ、ほしい時《とき》は、どう言《い》えばいいの？", mm="ဒါဆို လိုချင်ရင် ဘယ်လိုပြောရမလဲ?", ex={R: dict(eye=1.15, brow=.8, worry=.5, smile=0, look=.5)}, pose={R: "phone_ear"})),
    dict(V("18", M, shot="mio", bg="nt", jp="ほしい時《とき》は、「[お願《ねが》いします]」！ いらない時《とき》は、「[大丈夫《だいじょうぶ》です]」！", mm="လိုချင်ရင် 「お願いします」! မလိုရင် 「大丈夫です」!", ex={M: dict(happy=1, smile=1, tilt=4, spark=.5)}, pose={M: "phone_ear"})),
    dict(V("19", R, shot="rio", bg="rm", jp="わかった！ 明日《あした》、もう一回《いっかい》行《い》く！", mm="သိပြီ! မနက်ဖြန် နောက်တစ်ခေါက် သွားမယ်!", ex={R: dict(HAP)}, pose={R: "phone_ear"})),
    dict(dur=1.6, shot="rio", bg="kb", jp="", mm="နောက်တစ်နေ့ ကွန်ဗီနီမှာ…", ex={R: dict(smile=.8, brow=.5, spark=.5)}),
    dict(V("20", M, shot="mio", bg="kb", jp="いらっしゃいませ。お弁当《べんとう》は、温《あたた》めますか？", mm="ကြိုဆိုပါတယ်။ ထမင်းဘူးကို ပူအောင် လုပ်ပေးရမလား?", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("21", R, shot="rio", bg="kb", jp="はい、[お願《ねが》いします]！", mm="ဟုတ်ကဲ့၊ လုပ်ပေးပါ!", ex={R: dict(HAP)})),
    dict(V("22", M, shot="mio", bg="kb", jp="お箸《はし》は、お付《つ》けしますか？", mm="တူ ထည့်ပေးရမလား?", ex={M: dict(smile=.8, brow=.3, tilt=3)}, girl=True)),
    dict(V("23", R, shot="rio", bg="kb", jp="お願《ねが》いします！", mm="ထည့်ပေးပါ!", ex={R: dict(HAP)})),
    dict(V("24", M, shot="mio", bg="kb", jp="袋《ふくろ》は、いりますか？", mm="အိတ် လိုလား?", ex={M: dict(smile=.7, brow=.3, tilt=3)}, girl=True)),
    dict(V("25", R, shot="rio", bg="kb", jp="[大丈夫《だいじょうぶ》です]！ エコバッグが、あります！", mm="မလိုပါဘူး! ကိုယ့်အိတ် ပါတယ်!", ex={R: dict(shut=1, smile=1, spark=1, nod=5, brow=.7, bounce=.6)}, pose={R: "thumb"})),
    dict(V("26", M, shot="mio", bg="kb", jp="[ポイントカード]は、お持《も》ちですか？", mm="ပွိုင့်ကတ် ပါသလား?", ex={M: dict(smile=.7, brow=.4, tilt=3)}, girl=True)),
    dict(V("27", R, shot="rio", bg="kb", jp="持《も》っていません。……あ、[作《つく》りたい]です！", mm="မပါဘူး။ …အာ၊ လုပ်ချင်ပါတယ်!", ex={R: dict(eye=1.15, brow=.6, smile=.7, spark=.8, look=.4)})),
    dict(V("28", M, shot="mio", bg="kb", jp="はい、作《つく》りますね。……お待《ま》たせしました。温《あたた》かいお弁当《べんとう》です。", mm="ဟုတ်ကဲ့၊ လုပ်ပေးပါမယ်နော်။ …စောင့်ရတာ ကြာသွားပါတယ်။ ပူနွေးတဲ့ ထမင်းဘူးပါ။", ex={M: dict(happy=1, smile=1, tilt=3)}, girl=True)),
    dict(V("29", R, shot="rio", bg="kb", jp="あたたかい！ ありがとうございます！", mm="ပူနွေးတယ်! ကျေးဇူးတင်ပါတယ်!", ex={R: dict(happy=1, smile=1, spark=1, bounce=.8, brow=.6)})),
    dict(V("30", M, shot="mio", bg="kb", jp="ありがとうございました。また、どうぞ。", mm="ကျေးဇူးတင်ပါတယ်။ နောက်ထပ် လာခဲ့ပါဦး။", ex={M: dict(smile=1, tilt=3)}, girl=True)),
    dict(V("31", R, shot="rio", bg="kb", jp="大丈夫《だいじょうぶ》です！ ……あ、[違《ちが》った]！", mm="大丈夫です! …အာ၊ မှားသွားပြီ!", ex={R: dict(shut=1, smile=1, bounce=.5, blush=.5, sweat=1)}, end={R: dict(eye=1.2, brow=.8, smile=.5, blush=.8, sweat=1)}, post=.5)),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("コンビニで使《つか》う言葉《ことば》！",
         [("温《あたた》めますか", "ပူအောင် လုပ်ပေးရမလား"),
          ("お願《ねが》いします / 大丈夫《だいじょうぶ》です", "လိုရင် お願いします / မလိုရင် 大丈夫です"),
          ("お箸《はし》は、お付《つ》けしますか", "တူ ထည့်ပေးရမလား"),
          ("ポイントカードは、お持《も》ちですか", "ပွိုင့်ကတ် ပါသလား")])
