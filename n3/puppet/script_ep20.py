"""Puppet EP.20 — ドラッグストアで薬！？ (Claude's script in Ye's style). Rio at the drugstore; phone call = separate close-ups. AivisSpeech にせ / コハク."""
import os, wave
import numpy as np
OUT = "puppet_ep20.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"ds": "ds_bg_in.png", "st": "pp_bg_street_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ဒီဆေးပုလင်းကို<br>သောက်လိုက်ရင် ဒုက္ခရောက်မယ်! 😱"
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
    return dict(who=who, v="t20_" + n, gain=G("t20_" + n), **k)
EP = [
    dict(V("01", R, shot="rio", jp="ゴホッ、ゴホッ……。のどが、痛《いた》い……。[薬《くすり》]を、買《か》おう。", mm="ချွဲဟပ်… လည်ချောင်းနာတယ်… ဆေးသွားဝယ်မယ်။", bg="st", ex={R: dict(SAD, shake=.3)})),
    dict(dur=1.6, shot="rio", jp="", mm="Rio က ဆေးဆိုင် (ドラッグストア) ထဲ ဝင်တယ်။", bg="ds", ex={R: dict(smile=.3, look=.6, worry=.4)}),
    dict(V("02", M, shot="mio", jp="いらっしゃいませ。何《なに》か、お探《さが》しですか？", mm="ကြိုဆိုပါတယ်။ ဘာများ ရှာနေပါသလဲ?", bg="ds", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("03", R, shot="rio", jp="大丈夫《だいじょうぶ》です！ 自分《じぶん》で、探《さが》します！", mm="ရပါတယ်! ကိုယ့်ဘာသာ ရှာမယ်!", bg="ds", ex={R: dict(smile=1, brow=.5, nod=4, sweat=.4)}, pose={R: "thumb"})),
    dict(V("04", R, shot="rio", jp="うがい……ぐすり？ [くすり]って書《か》いてある。これだ！", mm="うがい… ဆေး? 「くすり」လို့ ရေးထားတယ်။ ဒါပဲ!", bg="ds", ex={R: dict(eye=1.15, brow=.6, smile=.8, spark=.8, look=.5)})),
    dict(dur=1.6, shot="rio", jp="", mm="အိမ်ပြန်ရောက်တော့…", bg="rm", ex={R: dict(smile=.6)}, pose={R: "glass"}),
    dict(V("05", R, shot="rio", jp="いただきます！", mm="စားပါ… အဲ သောက်ပါတော့မယ်!", bg="rm", ex={R: dict(HAP)}, pose={R: "glass"})),
    dict(V("06", R, shot="rio", jp="うえっ！ まずい！ なに、これ！？", mm="ဝေါ့! ဆိုးလိုက်တာ! ဒါ ဘာကြီးလဲ!?", bg="rm", ex={R: dict(SHOCK)}, sfx="don")),
    dict(dur=1.6, shot="rio", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("07", R, shot="rio", jp="ミオ！ のどの薬《くすり》を飲《の》んだら、すごく、まずい！", mm="Mio ရေ! လည်ချောင်းဆေး သောက်လိုက်တာ အရမ်းဆိုးတယ်!", bg="rm", ex={R: dict(eye=1.2, brow=1, worry=1, sweat=1, smile=0, wavy=1, shake=.4)}, pose={R: "phone_ear"})),
    dict(V("08", M, shot="mio", jp="どんな薬《くすり》？ 名前《なまえ》を、読《よ》んで。", mm="ဘယ်လိုဆေးလဲ? နာမည် ဖတ်ပြပါဦး။", bg="nt", ex={M: dict(smile=.5, brow=.5, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("09", R, shot="rio", jp="えっと……「うがい薬《ぐすり》」。", mm="ဟိုလေ… 「うがい薬」တဲ့။", bg="rm", ex={R: dict(smile=.3, brow=.6, look=.5, sweat=.5)}, pose={R: "phone_ear"})),
    dict(V("10", M, shot="mio", jp="えーっ！？ うがい薬《ぐすり》は、[飲《の》んじゃダメ]！", mm="ဟာ!? うがい薬ဆိုတာ သောက်လို့ မရဘူး!", bg="nt", ex={M: dict(eye=1.3, brow=1, smile=.1, tilt=5, shake=.4)}, pose={M: "phone_ear"})),
    dict(V("11", R, shot="rio", jp="えっ！ じゃあ、どうするの？", mm="ဟင်! ဒါဆို ဘယ်လိုသုံးရမှာလဲ?", bg="rm", ex={R: dict(SHOCK)}, pose={R: "phone_ear"})),
    dict(V("12", M, shot="mio", jp="水《みず》に入《い》れて、ガラガラして、[出《だ》す]の！", mm="ရေနဲ့ရောပြီး ဂလုဂလု ပလုတ်ကျင်း၊ ပြီးရင် ထွေးထုတ်ရတာ!", bg="nt", ex={M: dict(smile=.5, brow=.6, tilt=-3)}, pose={M: "phone_ear"})),
    dict(V("13", R, shot="rio", jp="出《だ》すの！？ 全部《ぜんぶ》、飲《の》んじゃった……。", mm="ထွေးရမှာ!? အကုန် မျိုချလိုက်ပြီ…", bg="rm", ex={R: dict(SAD, mouth=.3)}, pose={R: "phone_ear"})),
    dict(V("14", M, shot="mio", jp="もう！ 気分《きぶん》が悪《わる》くなったら、すぐ病院《びょういん》ね。店《みせ》の人《ひと》に、ちゃんと聞《き》いて！", mm="ကဲပါ! နေမကောင်းဖြစ်လာရင် ဆေးရုံ ချက်ချင်းသွားနော်။ ပြီးတော့ ဆိုင်ဝန်ထမ်းကို သေချာမေး!", bg="nt", ex={M: dict(smile=.4, brow=.7, worry=.5, tilt=3)}, pose={M: "phone_ear"})),
    dict(V("15", R, shot="rio", jp="なんて、聞《き》けばいいの？", mm="ဘယ်လို မေးရမလဲ?", bg="rm", ex={R: dict(eye=1.1, brow=.6, worry=.6, smile=0)}, pose={R: "phone_ear"})),
    dict(V("16", M, shot="mio", jp="「のどが痛《いた》いんですが、[おすすめはありますか]」だよ！", mm="「လည်ချောင်းနာလို့ပါ၊ အကြံပေးချင်တဲ့ ဆေးရှိလား」လို့ မေး!", bg="nt", ex={M: dict(happy=1, smile=1, tilt=4, spark=.5)}, pose={M: "phone_ear"})),
    dict(dur=1.6, shot="rio", jp="", mm="နောက်တစ်နေ့ ဆေးဆိုင်မှာ…", bg="ds", ex={R: dict(smile=.7, brow=.5, spark=.5)}),
    dict(V("17", R, shot="rio", jp="すみません！ のどが痛《いた》いんですが、[おすすめはありますか]？", mm="တစ်ဆိတ်လောက်! လည်ချောင်းနာလို့ပါ၊ ကောင်းတဲ့ဆေး ရှိပါသလား?", bg="ds", ex={R: dict(HAP)})),
    dict(V("18", M, shot="mio", jp="熱《ねつ》は、ありますか？", mm="အဖျားရော ရှိပါသလား?", bg="ds", ex={M: dict(smile=.7, brow=.4, tilt=3)}, girl=True)),
    dict(V("19", R, shot="rio", jp="熱《ねつ》は、ないです。", mm="အဖျား မရှိပါဘူး။", bg="ds", ex={R: dict(smile=.7, nod=3)})),
    dict(V("20", M, shot="mio", jp="では、こちらの、のどの薬《くすり》が、いいですよ。", mm="ဒါဆို ဒီလည်ချောင်းဆေးက ကောင်းပါတယ်။", bg="ds", ex={M: dict(smile=.9, tilt=3)}, girl=True)),
    dict(V("21", R, shot="rio", jp="これは、[飲《の》む薬《くすり》]ですか！？", mm="ဒါ သောက်ဆေးလား!?", bg="ds", ex={R: dict(eye=1.25, brow=.9, worry=.8, sweat=1, smile=.1)})),
    dict(V("22", M, shot="mio", jp="はい。一日《いちにち》三回《さんかい》、[食後《しょくご》]に飲《の》んでください。", mm="ဟုတ်ကဲ့။ တစ်နေ့ ၃ ကြိမ်၊ ထမင်းစားပြီးမှ သောက်ပါ။", bg="ds", ex={M: dict(smile=.8, brow=.3, tilt=3)}, girl=True)),
    dict(V("23", R, shot="rio", jp="食後《しょくご》……ご飯《はん》の後《あと》ですね。わかりました！", mm="食後… ထမင်းစားပြီးမှပေါ့နော်။ နားလည်ပါပြီ!", bg="ds", ex={R: dict(shut=1, smile=1, spark=1, nod=5, brow=.6)}, pose={R: "thumb"})),
    dict(V("24", M, shot="mio", jp="ほかに、何《なに》かありますか？", mm="တခြား ဘာလိုသေးလဲ?", bg="ds", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("25", R, shot="rio", jp="あの……[恋《こい》の病《やまい》]に効《き》く薬《くすり》は、ありますか？", mm="ဟို… အချစ်ရောဂါ ပျောက်တဲ့ဆေးရော ရှိလား?", bg="ds", ex={R: dict(blush=1.2, smile=.6, look=.5, sweat=.6)})),
    dict(V("26", M, shot="mio", jp="……それは、うちには、ありません。", mm="…အဲ့ဒါကတော့ ကျွန်မတို့ဆိုင်မှာ မရှိပါဘူး။", bg="ds", ex={M: dict(smile=.2, brow=.7, tilt=-6, look=-.3)}, girl=True, post=.3)),
    dict(V("27", R, shot="rio", jp="じゃあ、[うがい]して、帰《かえ》ります……。", mm="ဒါဆိုလည်း ပလုတ်ကျင်းပြီးပဲ ပြန်ပါတော့မယ်…", bg="ds", ex={R: dict(SAD, mouth=.3)}, end={R: dict(SAD, droop=1, nod=8)}, post=.5)),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("ドラッグストアで使《つか》う言葉《ことば》！",
         [("のどが痛《いた》いんですが", "လည်ချောင်းနာလို့ပါ"),
          ("おすすめはありますか", "အကြံပေးချင်တာ ရှိပါသလား"),
          ("食後《しょくご》に飲《の》んでください", "ထမင်းစားပြီးမှ သောက်ပါ"),
          ("うがい薬《ぐすり》は、飲《の》まない", "うがい薬ကို မသောက်ရဘူး")])
