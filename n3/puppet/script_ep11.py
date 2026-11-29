"""Puppet EP.11 — 初出勤の日に大失敗！ (Ye's script). Cafe job, boss = glasses character. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep11.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "အလုပ်စဝင်တဲ့ ပထမဆုံးနေ့မှာ<br>အလွဲကြီး ဖြစ်သွားတဲ့ Rio 😂"
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    # SCENE 01 — 出勤前
    dict(who=R, v="t11_01", gain=G("t11_01"), shot="rio", bg="st", jp="今日《きょう》から仕事《しごと》か。よし！ 頑張《がんば》るぞ！", mm="ဒီနေ့ကစပြီး အလုပ်လုပ်ရတော့မယ်။ ကဲ! ကြိုးစားမယ်။",
         ex={R: dict(eye=1.1, brow=.6, smile=.9, spark=1)}, pose={R: "belly"}),
    dict(who=M, v="t11_02", gain=G("t11_02"), shot="two", bg="st", jp="[緊張《きんちょう》してる]？", mm="စိတ်လှုပ်ရှားနေလား?",
         ex={M: dict(look=-.6, smile=.6, tilt=5), R: dict(look=.6, smile=.7)}),
    dict(who=R, v="t11_03", gain=G("t11_03"), shot="rio", bg="st", jp="全然《ぜんぜん》！ 日本語《にほんご》も勉強《べんきょう》したし、準備《じゅんび》は完璧《かんぺき》！", mm="လုံးဝမဟုတ်ဘူး! ဂျပန်စာလည်း လေ့လာထားတယ်။ အဆင်သင့်ပဲ။",
         ex={R: dict(shut=1, smile=1, brow=.4, nod=4)}, pose={R: "thumb"}),
    dict(who=M, v="t11_04", gain=G("t11_04"), shot="mio", bg="st", jp="じゃあ、店長《てんちょう》の話《はなし》をちゃんと聞《き》いてね。[分《わ》からなかったら聞《き》き返《かえ》す]んだよ。", mm="ဒါဆို ဆိုင်မန်နေဂျာပြောတာ သေချာနားထောင်နော်။ နားမလည်ရင် ပြန်မေးရမယ်နော်။",
         ex={M: dict(smile=.7, brow=.5, tilt=-5, shut=.3)}, pose={M: "point"}),
    dict(who=R, v="t11_05", gain=G("t11_05"), shot="two", bg="st", jp="分《わ》かった！ 任《まか》せて！", mm="သိပြီ! ငါ့တာဝန်ထားလိုက်။",
         ex={R: dict(happy=1, smile=1, spark=1, look=.6), M: dict(look=-.6, smile=.6)}, pose={R: "belly"}, post=.3),
    # SCENE 02 — 初日、倉庫
    dict(who=D, v="t11_06", gain=G("t11_06"), shot="dad", jp="リオさん、今日《きょう》から[よろしくお願《ねが》いします]。", mm="Rio ရေ၊ ဒီနေ့ကစပြီး အတူတူကြိုးစားကြရအောင်နော်။",
         ex={D: dict(smile=.7, brow=.2)}),
    dict(who=R, v="t11_07", gain=G("t11_07"), shot="rio", jp="こちらこそ、[よろしくお願《ねが》いします]！", mm="ကျွန်တော်ကလည်း အတူတူကြိုးစားပါမယ်။",
         ex={R: dict(smile=1, eye=1.05, nod=6, look=.5)}, pose={R: "point_self"}),
    dict(who=D, v="t11_08", gain=G("t11_08"), shot="dad", jp="じゃあ、まず、この箱《はこ》を倉庫《そうこ》に[運《はこ》んでください]。", mm="ဒါဆို အရင်ဆုံး ဒီသေတ္တာကို ပစ္စည်းသိုလှောင်ခန်းထဲ သယ်သွားပေးပါ။",
         ex={D: dict(smile=.5, brow=.3, look=.4)}, pose={D: "point"}),
    dict(who=R, v="t11_09", gain=G("t11_09"), shot="rio", jp="はい！ 分《わ》かりました！", mm="ဟုတ်ကဲ့! နားလည်ပါပြီ။",
         ex={R: dict(smile=1, spark=1, nod=6)}, pose={R: "thumb"}),
    dict(shot="rio", dur=1.6, jp="", mm="(Rio က သေတ္တာကို ယူပြီး လမ်းလျှောက်သွားတယ်။)", sfx="don",
         ex={R: dict(smile=.8, eye=1.05, look=-.5, bounce=.6)}, pose={R: "haul"}),
    dict(who=D, v="t11_10", gain=G("t11_10"), shot="dad", jp="あっ！ リオさん！ それじゃなくて、こっちの箱《はこ》です！", mm="ဟာ! Rio ရေ! အဲဒါမဟုတ်ဘူး။ ဒီဘက်က သေတ္တာပါ။", zoom=[1.0, 1.12],
         ex={D: dict(eye=1.25, brow=.9, smile=0, worry=.6, shake=.4)}, pose={D: "point"}),
    dict(who=R, v="t11_11", gain=G("t11_11"), shot="rio", jp="えっ！？ すみません！", mm="ဟင်!? တောင်းပန်ပါတယ်။",
         ex={R: dict(eye=1.3, brow=1, worry=.8, sweat=1, smile=0, shake=.6)}),
    dict(who=R, v="t11_12", gain=G("t11_12"), inner=1, shot="rio", jp="（心《こころ》の声《こえ》）やばい……初日《しょにち》から間違《まちが》えちゃった。", mm="(စိတ်ထဲက) ဒုက္ခပဲ… ပထမဆုံးနေ့ကတည်းက မှားသွားပြီ။",
         ex={R: dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, wavy=1, look=-.4)}, pose={R: "facepalm"}, post=.3),
    # SCENE 03 — お水
    dict(who=D, v="t11_13", gain=G("t11_13"), shot="dad", jp="じゃあ、次《つぎ》はお客《きゃく》さんに水《みず》を[出《だ》してください]。", mm="ဒါဆို နောက်တစ်ခုက ဧည့်သည်ကို ရေသွားချပေးပါ။",
         ex={D: dict(smile=.5, brow=.3)}),
    dict(who=R, v="t11_14", gain=G("t11_14"), shot="rio", jp="はい！", mm="ဟုတ်ကဲ့။",
         ex={R: dict(smile=.9, eye=1.05, nod=5)}, pose={R: "glass"}),
    dict(who=R, v="t11_15", gain=G("t11_15"), shot="rio", jp="お待《ま》たせしました。お水《みず》です。", mm="စောင့်ရတာကြာသွားပါပြီ။ ရေပါ။",
         ex={R: dict(smile=.9, eye=1.05, nod=3)}, pose={R: "glass"}),
    dict(who=D, v="t11_16", gain=G("t11_16"), shot="rio", jp="（お客《きゃく》さん）ありがとうございます。あれ？ これ、[お湯《ゆ》]ですよ。", mm="(ဧည့်သည်) ကျေးဇူးတင်ပါတယ်။ ဟင်? ဒါက ရေနွေးကြီးလေ။",
         ex={R: dict(eye=1.2, brow=.8, smile=0, worry=.5, look=.5)}, pose={R: "glass"}),
    dict(who=R, v="t11_17", gain=G("t11_17"), shot="rio", jp="えっ！？ あっ！ すみません！", mm="ဟင်!? အာ! တောင်းပန်ပါတယ်။", sfx="don",
         ex={R: dict(eye=1.3, brow=1, worry=1, sweat=1, smile=0, shake=.8, wavy=1)}),
    dict(who=D, v="t11_18", gain=G("t11_18"), shot="dad", jp="リオさん、[大丈夫《だいじょうぶ》]ですか？", mm="Rio ရေ၊ အဆင်ပြေရဲ့လား။",
         ex={D: dict(brow=.6, worry=.5, smile=.1, look=.3)}),
    dict(who=R, v="t11_19", gain=G("t11_19"), shot="rio", jp="はい！ [大丈夫《だいじょうぶ》です]！", mm="ဟုတ်ကဲ့! အဆင်ပြေပါတယ်!",
         ex={R: dict(smile=1, eye=1.1, sweat=1, wavy=1, shake=.4)}, pose={R: "thumb"}),
    dict(who=D, v="t11_20", gain=G("t11_20"), shot="dad", jp="本当《ほんとう》に？ 顔《かお》が全然《ぜんぜん》大丈夫《だいじょうぶ》じゃないですよ。", mm="တကယ်လား? မင်းမျက်နှာက လုံးဝအဆင်ပြေပုံမပေါ်ဘူးနော်။", sfx="boing",
         ex={D: dict(brow=.7, smile=.3, tilt=-4, look=.3)}, post=.4),
    # SCENE 04 — 電話
    dict(who=M, v="t11_21", gain=G("t11_21"), shot="two", bg="st", jp="[初日《しょにち》]、どうだった？", mm="ပထမဆုံးနေ့ ဘယ်လိုနေလဲ။",
         ex={M: dict(smile=.8, brow=.4, look=-.6, tilt=5), R: dict(look=.6, droop=.6, worry=.5, smile=0)}, pose={M: "phone_ear", R: "phone_ear"}),
    dict(who=R, v="t11_22", gain=G("t11_22"), shot="two", bg="st", jp="もう大変《たいへん》だったよ……。箱《はこ》も間違《まちが》えたし、水《みず》も間違《まちが》えたし。", mm="တော်တော်ပင်ပန်းခဲ့တယ်ဟာ… သေတ္တာလည်း မှားတယ်။ ရေလည်း မှားတယ်။",
         ex={R: dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, wavy=1, look=.6), M: dict(look=-.6, smile=.5)}, pose={M: "phone_ear", R: "phone_ear"}),
    dict(who=M, v="t11_23", gain=G("t11_23"), shot="two", bg="st", jp="それで、店長《てんちょう》は何《なん》て言《い》ってた？", mm="ဒါဆို မန်နေဂျာက ဘာပြောလဲ။",
         ex={M: dict(smile=.7, brow=.5, tilt=6, look=-.6), R: dict(look=.6, droop=.5, smile=0)}, pose={M: "phone_ear", R: "phone_ear"}),
    dict(who=R, v="t11_24", gain=G("t11_24"), shot="two", bg="st", jp="最後《さいご》に「[明日《あした》も来《こ》られますか]？」って聞《き》かれたよ。", mm="နောက်ဆုံးမှာ “မနက်ဖြန်လည်း လာနိုင်မလား” လို့ မေးတယ်။",
         ex={R: dict(droop=.6, eye=.9, worry=.6, smile=.1, look=.6), M: dict(look=-.6, smile=.5)}, pose={M: "phone_ear", R: "phone_ear"}),
    dict(who=M, v="t11_25", gain=G("t11_25"), shot="mio", bg="st", jp="よかったじゃん！ ちゃんと仕事《しごと》続《つづ》けられるね！", mm="ကောင်းတာပေါ့! အလုပ်ဆက်လုပ်လို့ရပြီပဲ။",
         ex={M: dict(happy=1, smile=1, spark=1, bounce=.5)}, pose={M: "phone_ear"}),
    dict(who=R, v="t11_26", gain=G("t11_26"), shot="rio", bg="st", jp="いや……本当《ほんとう》は「[明日《あした》は来《こ》なくてもいいです]」って言《い》われたかったんだけど。", mm="မဟုတ်ဘူးလေ… တကယ်တော့ “မနက်ဖြန် မလာလည်းရတယ်” လို့ ပြောစေချင်တာ။",
         ex={R: dict(shut=1, smile=.4, droop=.5, brow=.3, look=-.3)}, pose={R: "phone_ear"}),
    dict(who=M, v="t11_27", gain=G("t11_27"), shot="mio", bg="st", jp="えっ！？ もう[辞《や》める]つもりなの！？", mm="ဟင်!? အလုပ်ထွက်ဖို့တောင် စိတ်ကူးထားပြီလား!?", sfx="don",
         ex={M: dict(eye=1.25, brow=1, smile=0, shake=.5)}, pose={M: "phone_ear"}),
    dict(who=R, v="t11_28", gain=G("t11_28"), shot="rio", bg="st", jp="だって……明日《あした》は[休《やす》みたい]んだもん！", mm="ဘာလို့လဲဆိုတော့… မနက်ဖြန် နားချင်လို့လေ!",
         ex={R: dict(eye=1.05, smile=.3, worry=.4, blush=.7, look=.5, tilt=-5)}, pose={R: "phone_ear"}),
    dict(who=M, v="t11_29", gain=G("t11_29"), shot="two", bg="st", jp="まだ一日《いちにち》しか働《はたら》いてないでしょ！！", mm="တစ်ရက်ပဲ အလုပ်လုပ်ရသေးတာ မဟုတ်ဘူးလားဟ!! 😂", sfx="don",
         ex={M: dict(happy=1, smile=1, bounce=.7, look=-.6), R: dict(look=.6, smile=.5, sweat=1, blush=.6)}, pose={M: "point", R: "scratch"}, post=.5),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("初《はじ》めてのバイト！",
         [("こちらこそ、よろしくお願《ねが》いします", "ကျွန်တော်ကလည်း ကြိုးစားပါမယ်"),
          ("〜を〜に運《はこ》んでください", "…ကို …ကို သယ်သွားပေးပါ"),
          ("分《わ》からなかったら、聞《き》き返《かえ》す", "နားမလည်ရင် ပြန်မေးမယ်"),
          ("大丈夫《だいじょうぶ》です！", "အဆင်ပြေပါတယ်!")])
