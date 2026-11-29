"""Puppet EP.12 — 日本のゴミ出し、難しすぎる！ (Ye's script). Neighbour obaasan = grey-haired character. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep12.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_street_autumn.png", 3), "cu": ("pp_bg_street_autumn.png", 8), "scenes": {"rm": "pp_bg_room.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ အမှိုက်ပစ်တာတောင်<br>စာမေးပွဲဖြေရသလိုပဲ! 😂"
R, M, D = "rio", "mio", "gran"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    # SCENE 01 — 朝７時
    dict(who=R, v="t12_01", gain=G("t12_01"), shot="rio", bg="rm", jp="えっ！？ 日本《にほん》って、ゴミを捨《す》てるだけでも[こんなに難《むずか》しい]の！？", mm="ဟင်!? ဂျပန်မှာ အမှိုက်ပစ်တာတောင် ဒီလောက်ခက်တာလား!?",
         ex={R: dict(eye=1.3, brow=1, worry=.8, smile=0, shake=.4, sweat=1)}, pose={R: "bags"}),
    dict(who=R, v="t12_02", gain=G("t12_02"), shot="rio", bg="rm", jp="[燃《も》えるゴミ]？ [燃《も》えないゴミ]？ プラスチック？ もう、何《なに》が何《なん》だか分《わ》からないよ！", mm="မီးရှို့လို့ရတဲ့အမှိုက်၊ မီးရှို့လို့မရတဲ့အမှိုက်၊ ပလတ်စတစ်… ဘာက ဘာမှန်းကို မသိတော့ဘူး။",
         ex={R: dict(eye=1.1, worry=1, sweat=1, wavy=1, smile=0, look=-.5, shake=.3)}, pose={R: "bags"}, post=.2),
    dict(who=M, v="t12_03", gain=G("t12_03"), shot="two", bg="rm", jp="リオ、朝《あさ》から何《なに》してるの？", mm="Rio၊ မနက်စောစော ဘာတွေလုပ်နေတာလဲ။",
         ex={M: dict(smile=.7, brow=.4, tilt=5, look=-.6), R: dict(worry=.7, sweat=1, smile=0, look=.6)}, pose={R: "bags"}),
    dict(who=R, v="t12_04", gain=G("t12_04"), shot="rio", bg="rm", jp="ゴミを捨《す》てたいんだけど、ルールが多《おお》すぎるんだよ！", mm="အမှိုက်ပစ်ချင်တာ၊ စည်းကမ်းတွေက များလွန်းနေတယ်ဟ။",
         ex={R: dict(brow=.9, worry=.7, smile=0, shake=.4, look=.5)}, pose={R: "bags"}),
    dict(who=M, v="t12_05", gain=G("t12_05"), shot="mio", bg="rm", jp="今日《きょう》は[燃《も》えるゴミの日《ひ》]だから、これを出《だ》せばいいよ。", mm="ဒီနေ့က မီးရှို့လို့ရတဲ့အမှိုက်နေ့မို့ ဒီအိတ်ကို ထုတ်ပစ်လိုက်ရင်ရပြီ။",
         ex={M: dict(smile=.8, brow=.3, tilt=-4)}, pose={M: "point"}),
    dict(who=R, v="t12_06", gain=G("t12_06"), shot="two", bg="rm", jp="よし！ やっと終《お》わった！", mm="ကဲ! နောက်ဆုံးတော့ ပြီးပြီ!",
         ex={R: dict(happy=1, smile=1, spark=1, look=.6), M: dict(look=-.6, smile=.7)}, pose={R: "thumb"}, post=.3),
    dict(shot="rio", dur=1.5, jp="", mm="(Rio က အမှိုက်အိတ်ကို သွားပစ်တယ်။ ခဏကြာတော့ အိမ်နီးချင်း အဘွားတစ်ယောက် ရောက်လာတယ်။)", sfx="don",
         ex={R: dict(smile=.8, eye=1.05, look=-.5, bounce=.6)}, pose={R: "bag"}),
    # SCENE 02 — おばあさん
    dict(who=D, v="t12_07", gain=G("t12_07"), shot="gran", jp="あら、ちょっと！ このゴミ、[今日《きょう》じゃない]ですよ。", mm="ဟဲ့ ခဏလေး! ဒီအမှိုက်က ဒီနေ့ပစ်ရမယ့်အမှိုက် မဟုတ်ဘူးနော်။", zoom=[1.0, 1.1],
         ex={D: dict(brow=.7, smile=.2, tilt=-4, look=.4)}, pose={D: "point"}),
    dict(who=R, v="t12_08", gain=G("t12_08"), shot="rio", jp="えっ！？ でも、今日《きょう》はゴミの日《ひ》ですよね？", mm="ဟင်!? ဒါပေမဲ့ ဒီနေ့က အမှိုက်ပစ်ရမယ့်နေ့ မဟုတ်ဘူးလား။",
         ex={R: dict(eye=1.25, brow=.9, worry=.7, smile=0, look=.5, sweat=1)}, pose={R: "bag"}),
    dict(who=D, v="t12_09", gain=G("t12_09"), shot="gran", jp="今日《きょう》は燃《も》えるゴミの日《ひ》です。これは[プラスチック]ですよ。", mm="ဒီနေ့က မီးရှို့လို့ရတဲ့အမှိုက်နေ့ပါ။ ဒါက ပလတ်စတစ်လေ။",
         ex={D: dict(brow=.5, smile=.3, tilt=3)}),
    dict(who=R, v="t12_10", gain=G("t12_10"), shot="rio", jp="あっ……すみません！ 間違《まちが》えました！", mm="အာ… တောင်းပန်ပါတယ်! မှားသွားပါတယ်။", sfx="don",
         ex={R: dict(eye=1.2, brow=1, worry=1, sweat=1, smile=0, shake=.6, wavy=1)}, pose={R: "bag"}, post=.3),
    dict(shot="rio", dur=1.4, jp="", mm="(Rio က အမှိုက်အိတ်ကို ပြန်ယူလာတယ်။)",
         ex={R: dict(droop=.8, eye=.9, worry=.7, smile=0, look=-.4, bounce=.3)}, pose={R: "bag"}),
    dict(who=R, v="t12_11", gain=G("t12_11"), shot="rio", jp="もう嫌《いや》だ……ゴミを捨《す》てるだけなのに、[試験《しけん》を受《う》けてる]気分《きぶん》だよ。", mm="မလုပ်ချင်တော့ဘူး… အမှိုက်ပစ်ရုံပဲကို စာမေးပွဲဖြေနေရသလိုပဲ။",
         ex={R: dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, wavy=1, look=-.4)}, pose={R: "facepalm"}, post=.3),
    # SCENE 03 — 電話
    dict(who=R, v="t12_12", gain=G("t12_12"), shot="two", bg="rm", jp="ミオ！ ちょっと聞《き》いてよ！ ゴミを出《だ》したら、おばあさんに怒《おこ》られたんだけど！", mm="Mio ရေ! နားထောင်ဦး! အမှိုက်ထုတ်ပစ်လိုက်တာ အဘွားက ဆူလိုက်တယ်ဟ။",
         ex={R: dict(brow=.8, worry=.5, smile=.1, look=.6, shake=.3), M: dict(look=-.6, smile=.5)}, pose={R: "phone_ear", M: "phone_ear"}),
    dict(who=M, v="t12_13", gain=G("t12_13"), shot="mio", bg="rm", jp="ちゃんと[分別《ぶんべつ》]した？", mm="အမှိုက်တွေကို သေချာခွဲထားရဲ့လား။",
         ex={M: dict(smile=.7, brow=.4, tilt=5)}, pose={M: "phone_ear"}),
    dict(who=R, v="t12_14", gain=G("t12_14"), shot="rio", bg="rm", jp="分別《ぶんべつ》？ 何《なに》それ？", mm="ခွဲခြားတယ်? အဲ့ဒါဘာလဲ။",
         ex={R: dict(eye=1.1, brow=.6, smile=0, tilt=-6, look=.5)}, pose={R: "phone_ear"}),
    dict(who=M, v="t12_15", gain=G("t12_15"), shot="mio", bg="rm", jp="えっ！？ ゴミを[種類《しゅるい》ごとに分《わ》ける]ことだよ！", mm="ဟင်!? အမှိုက်တွေကို အမျိုးအစားအလိုက် ခွဲတာလေ။", sfx="don",
         ex={M: dict(eye=1.2, brow=.8, smile=.3, shake=.3)}, pose={M: "phone_ear"}),
    dict(who=R, v="t12_16", gain=G("t12_16"), shot="rio", bg="rm", jp="じゃあ、ゴミを捨《す》てる前《まえ》に、ゴミのことを[勉強《べんきょう》しなきゃいけない]の？", mm="ဒါဆို အမှိုက်မပစ်ခင် အမှိုက်အကြောင်း အရင်လေ့လာရမှာလား။",
         ex={R: dict(eye=1.15, brow=.7, worry=.7, smile=0, look=-.4)}, pose={R: "phone_ear"}),
    dict(who=M, v="t12_17", gain=G("t12_17"), shot="two", bg="rm", jp="そうだよ。日本《にほん》ではゴミのルールを[守《まも》らないとダメ]だからね。", mm="ဟုတ်တယ်လေ။ ဂျပန်မှာ အမှိုက်စည်းကမ်းတွေကို လိုက်နာရတယ်။",
         ex={M: dict(smile=.8, shut=.4, look=-.6, tilt=-4), R: dict(droop=.6, worry=.6, smile=0, look=.6)}, pose={M: "phone_ear", R: "phone_ear"}, post=.3),
    # SCENE 04 — 翌朝
    dict(who=R, v="t12_18", gain=G("t12_18"), shot="rio", jp="よし！ 今日《きょう》は完璧《かんぺき》！ 燃《も》えるゴミ、プラスチック、ペットボトル！ [全部《ぜんぶ》分《わ》けた]ぞ！", mm="ကဲ! ဒီနေ့တော့ ပြည့်စုံပြီ! မီးရှို့လို့ရတဲ့အမှိုက်၊ ပလတ်စတစ်၊ ပလတ်စတစ်ဘူး! အကုန်ခွဲပြီးပြီ!",
         ex={R: dict(shut=1, smile=1, spark=1, brow=.5, nod=4)}, pose={R: "bags"}),
    dict(who=D, v="t12_19", gain=G("t12_19"), shot="gran", jp="あら、今日《きょう》は[ちゃんと分《わ》けました]ね！", mm="အော်၊ ဒီနေ့တော့ သေချာခွဲထားပြီပဲနော်။",
         ex={D: dict(happy=1, smile=.9, tilt=3)}),
    dict(who=R, v="t12_20", gain=G("t12_20"), shot="rio", jp="はい！ 昨日《きのう》、たくさん勉強《べんきょう》しましたから！", mm="ဟုတ်ကဲ့! မနေ့က အများကြီးလေ့လာထားလို့ပါ။",
         ex={R: dict(happy=1, smile=1, spark=1, eye=1.05, nod=5)}, pose={R: "bags"}),
    dict(who=D, v="t12_21", gain=G("t12_21"), shot="gran", jp="でも、今日《きょう》はゴミの[回収日《かいしゅうび》]じゃないですよ。", mm="ဒါပေမဲ့ ဒီနေ့က အမှိုက်သိမ်းတဲ့နေ့ မဟုတ်ဘူးနော်။", sfx="boing",
         ex={D: dict(brow=.4, smile=.4, tilt=-4)}),
    dict(shot="rio", dur=1.5, jp="……", mm="(Rio ခဏငြိမ်သွားတယ်။)",
         ex={R: dict(eye=1.1, smile=0, pale=.5, droop=.3, look=0, sweat=1)}, pose={R: "bags"}),
    dict(who=R, v="t12_22", gain=G("t12_22"), shot="rio", jp="え……じゃあ、昨日《きのう》の勉強《べんきょう》は何《なん》だったの？", mm="ဟင်… ဒါဆို မနေ့က လေ့လာထားတာတွေက ဘာအတွက်လဲဟ။",
         ex={R: dict(eye=1.05, droop=.9, worry=1, wavy=1, sweat=1, smile=0, look=-.3, pale=.4)}, pose={R: "bags"}, post=.2),
    dict(who=M, v="t12_23", gain=G("t12_23"), shot="two", jp="リオ、日本《にほん》のゴミ出《だ》しは、ゴミを捨《す》てる前《まえ》に[カレンダーを見《み》る]んだよ！", mm="Rio ရေ၊ ဂျပန်မှာ အမှိုက်မပစ်ခင် ပြက္ခဒိန်ကို အရင်ကြည့်ရတာဟ။",
         ex={M: dict(happy=1, smile=1, bounce=.4, look=-.6), R: dict(pale=.4, worry=.8, sweat=1, smile=0, look=.6)}, pose={M: "point", R: "bags"}),
    dict(who=R, v="t12_24", gain=G("t12_24"), shot="rio", jp="もういい！ 僕《ぼく》、ゴミと一緒《いっしょ》に国《くに》に帰《かえ》る！", mm="တော်ပြီ! ငါတော့ အမှိုက်တွေနဲ့အတူ ကိုယ့်နိုင်ငံကို ပြန်တော့မယ်!",
         ex={R: dict(eye=1.2, brow=1, worry=.5, smile=.3, wavy=1, shake=.7)}, pose={R: "bags"}, sfx="don"),
    dict(who=M, v="t12_25", gain=G("t12_25"), shot="two", jp="ゴミは持《も》って帰《かえ》らなくていいよ！！（笑《わら》）", mm="အမှိုက်တွေကိုတော့ ပြန်သယ်မသွားနဲ့လေဟ!! 😂", sfx="don",
         ex={M: dict(happy=1, smile=1, bounce=.8, look=-.6), R: dict(look=.6, smile=.4, sweat=1, blush=.7)}, pose={M: "point", R: "bags"}, post=.5),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("ゴミ出《だ》しのルール！",
         [("燃《も》えるゴミの日《ひ》", "မီးရှို့လို့ရတဲ့အမှိုက်နေ့"),
          ("分別《ぶんべつ》する", "အမျိုးအစားခွဲတယ်"),
          ("ゴミの回収日《かいしゅうび》", "အမှိုက်သိမ်းတဲ့နေ့"),
          ("カレンダーを見《み》る", "ပြက္ခဒိန်ကို ကြည့်တယ်")])
