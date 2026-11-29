"""Puppet EP.10 — 電車で困らない！ (asking the station staff; Myanmar flavour). AivisSpeech にせ / コハク."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep10.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_train.png", 3), "cu": ("pp_bg_train.png", 8), "scenes": {"st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ရထားစီးရင် ဒီစကား<br>မသိရင် ပြဿနာပဲ 🚃😅"
R, M = "rio", "mio"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    dict(who=M, v="t10_01", gain=G("t10_01"), shot="two", bg="st", jp="ねえ、リオ。日本《にほん》は電車《でんしゃ》がたくさんあって、びっくり！ ミャンマーより、ずっと多《おお》いよ。", mm="ဟေး Rio၊ ဂျပန်က ရထားတွေ အရမ်းများတာ အံ့ဩတယ်! မြန်မာထက် အများကြီး ပိုများတယ်။",
         ex={M: dict(eye=1.2, happy=1, smile=1, look=-.6), R: dict(look=.6, smile=.6)}, pose={M: "point"}),
    dict(who=R, v="t10_02", gain=G("t10_02"), shot="rio", bg="st", jp="大丈夫《だいじょうぶ》！ わからなかったら、駅《えき》の人《ひと》に聞《き》けばいいよ。", mm="ရတယ်! မသိရင် ဘူတာက လူကို မေးလိုက်ရုံပဲ။",
         ex={R: dict(smile=1, happy=1, nod=6)}, pose={R: "thumb"}),
    dict(who=R, v="t10_03", gain=G("t10_03"), shot="rio", bg="st", jp="まず、「すみません、[新宿《しんじゅく》に行《い》く電車《でんしゃ》は、何番線《なんばんせん》ですか？]」", mm="အရင်ဆုံး「ရှင့်ကို တောင်းပန်ပါတယ်၊ ရှင်ဂျူကုကို သွားတဲ့ ရထားက ဘယ်ပလက်ဖောင်းလဲ?」",
         ex={R: dict(smile=.8, brow=.5, eye=1.05)}, pose={R: "point"}),
    dict(who=M, v="t10_04", gain=G("t10_04"), shot="mio", bg="st", jp="すみません、[新宿《しんじゅく》に行《い》く電車《でんしゃ》は、何番線《なんばんせん》ですか？]", mm="(ပြောကြည့်နေတာ) ရှင်ဂျူကု သွားတဲ့ ရထား ဘယ်ပလက်ဖောင်းလဲ?",
         ex={M: dict(smile=.8, blush=.5, eye=1.05, tilt=4)}, pose={M: "point"}),
    dict(who=R, v="t10_05", gain=G("t10_05"), shot="two", bg="st", jp="駅《えき》の人《ひと》は、「[三番線《さんばんせん》ですよ]」って教《おし》えてくれる。", mm="ဘူတာက လူက「၃ ပလက်ဖောင်းပါ」လို့ ပြောပေးလိမ့်မယ်။",
         ex={R: dict(smile=1, look=.6), M: dict(look=-.6, smile=.6)}),
    dict(who=M, v="t10_06", gain=G("t10_06"), shot="mio", bg="st", jp="さんばんせん！ ありがとうございます！", mm="၃ ပလက်ဖောင်း! ကျေးဇူးတင်ပါတယ်!", sfx="twinkle",
         ex={M: dict(happy=1, smile=1, blush=.8, bounce=.5)}, post=.3),
    dict(who=R, v="t10_07", gain=G("t10_07"), shot="two", jp="乗《の》る前《まえ》に、もう一《ひと》つ。「[この電車《でんしゃ》は、新宿《しんじゅく》に行《い》きますか？]」", mm="မစီးခင် နောက်တစ်ခု။「ဒီရထားက ရှင်ဂျူကု သွားလား?」",
         ex={R: dict(brow=.6, smile=.7, look=.6)}, pose={R: "point"}),
    dict(who=M, v="t10_08", gain=G("t10_08"), shot="mio", jp="[この電車《でんしゃ》は、新宿《しんじゅく》に行《い》きますか？]", mm="ဒီရထားက ရှင်ဂျူကု သွားလား?",
         ex={M: dict(smile=.8, brow=.4, tilt=4)}),
    dict(who=R, v="t10_09", gain=G("t10_09"), shot="two", jp="「はい、行《い》きますよ」なら安心《あんしん》！ 「いいえ」なら、乗《の》らないでね。", mm="「ဟုတ်ကဲ့ သွားပါတယ်」ဆို စိတ်ချ! 「မသွားဘူး」ဆို မစီးနဲ့နော်။", sfx="don",
         ex={R: dict(smile=1, happy=1, nod=5), M: dict(look=-.6, smile=.7)}),
    dict(who=M, v="t10_10", gain=G("t10_10"), shot="mio", jp="わかった！ 乗《の》る前《まえ》に、聞《き》く！", mm="သိပြီ! မစီးခင် မေးမယ်!",
         ex={M: dict(happy=1, smile=1, nod=6)}, pose={M: "thumb"}),
    dict(who=R, v="t10_11", gain=G("t10_11"), shot="two", jp="乗《の》り換《か》えが必要《ひつよう》なら、「[乗《の》り換《か》えは、どこですか？]」", mm="ရထားလဲစီးရမယ်ဆိုရင်「ရထားလဲတာ ဘယ်မှာလဲ?」",
         ex={R: dict(smile=.8, look=.6, brow=.4)}),
    dict(who=M, v="t10_12", gain=G("t10_12"), shot="mio", jp="[乗《の》り換《か》えは、どこですか？]", mm="ရထားလဲတာ ဘယ်မှာလဲ?",
         ex={M: dict(smile=.8, blush=.5)}, post=.4),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("電車《でんしゃ》で困《こま》らない！",
         [("何番線《なんばんせん》ですか？", "ဘယ်ပလက်ဖောင်းလဲ?"),
          ("〜に行《い》きますか？", "…ကို သွားလား?"),
          ("乗《の》り換《か》えは、どこですか？", "ရထားလဲတာ ဘယ်မှာလဲ?"),
          ("ありがとうございます", "ကျေးဇူးတင်ပါတယ်")])
