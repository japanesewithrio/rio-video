"""Puppet EP.15 — 百均で大失敗！？ (Claude's script in Ye's style). Rio at the clinic; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep15.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "၁၀၀ ယန်ဆိုင်မှာ<br>အကုန် ၁၀၀ ယန်ပဲလို့ ထင်ရင် မှားတယ်! 😱"
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    dict(dur=1.5, shot='rio', bg='rm', jp='', mm='Rio က အိမ်သုံးပစ္စည်း ဝယ်ချင်တယ်။ ဒါပေမဲ့ ပိုက်ဆံက 1000 ယန်ပဲ ရှိတယ်။', ex={R: dict(droop=1,eye=.85,worry=.8,sweat=1,smile=0,look=-.3)}),
    dict(who=R, v='t15_01', gain=G('t15_01'), shot='rio', bg='rm', jp='あー、コップも、タオルも、ハンガーも、ない……。[お金《かね》]もない……。', mm='ဖန်ခွက်လည်း မရှိဘူး၊ ရေချိုးပုဝါလည်း မရှိဘူး၊ အဝတ်ချိတ်လည်း မရှိဘူး… ပိုက်ဆံလည်း မရှိဘူး…။', ex={R: dict(droop=1,eye=.8,worry=1,sweat=1,smile=0,wavy=1,look=-.3,pale=.3)}),
    dict(dur=1.5, shot='rio', bg='rm', jp='', mm='Rio က Mio ကို ဖုန်းဆက်တယ်။', ex={R: dict(droop=.6,worry=.6,smile=0)}, pose={R: 'phone_ear'}),
    dict(who=R, v='t15_02', gain=G('t15_02'), shot='rio', bg='rm', jp='ミオ、[安《やす》い店《みせ》]、知《し》らない？', mm='Mio ရေ၊ ဈေးသက်သာတဲ့ ဆိုင်တစ်ခုခု မသိဘူးလား?', ex={R: dict(droop=.8,eye=.9,worry=.8,sweat=1,smile=0)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t15_03', gain=G('t15_03'), shot='mio', bg='nt', jp='[百円《ひゃくえん》ショップ]に行《い》ってみたら？ だいたい、百円《ひゃくえん》だよ！', mm='100 ယန်ဆိုင်ကို သွားကြည့်လေ! အရာအများစုက 100 ယန်ပဲ!', ex={M: dict(smile=.8,brow=.4,tilt=-4)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t15_04', gain=G('t15_04'), shot='rio', bg='rm', jp='百円《ひゃくえん》！？ 千円《せんえん》で、十個《じゅっこ》買《か》える！ 行《い》く！', mm='100 ယန်တဲ့လား!? 1000 ယန်နဲ့ 10 ခုတောင် ဝယ်လို့ရတာပေါ့! သွားမယ်!', ex={R: dict(eye=1.2,brow=.8,smile=.9,spark=1,nod=4)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t15_05', gain=G('t15_05'), shot='mio', bg='nt', jp='うん！ あ、でも、[税金《ぜいきん》]が……', mm='အင်း! ဒါပေမဲ့ အခွန်ကတော့…', ex={M: dict(smile=.5,brow=.5,worry=.3,tilt=4)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t15_06', gain=G('t15_06'), shot='rio', bg='rm', jp='ありがとう！ 行《い》ってきます！', mm='ကျေးဇူးပါ! သွားလိုက်ဦးမယ်နော်!', ex={R: dict(shut=1,smile=1,nod=5,brow=.5)}, pose={R: 'phone_ear'}),
    dict(dur=1.5, shot='rio', bg='st', jp='', mm='Rio က 100 ယန်ဆိုင်ကို ရောက်သွားတယ်။ ဖန်ခွက်၊ ရေချိုးပုဝါ၊ အဝတ်ချိတ်တွေကို ကောက်ထည့်တယ်။', ex={R: dict(happy=1,smile=1,spark=1,bounce=.5)}),
    dict(who=R, v='t15_07', gain=G('t15_07'), shot='rio', bg='st', jp='わあ！ 全部《ぜんぶ》、百円《ひゃくえん》！ これも、これも、これも！', mm='ဝိုး! အကုန် 100 ယန်ပဲ! ဒါလည်း၊ ဒါလည်း၊ ဒါလည်း!', ex={R: dict(eye=1.2,brow=.8,smile=1,spark=1,bounce=.6)}),
    dict(who=R, v='t15_08', gain=G('t15_08'), shot='rio', bg='st', jp='コップ、タオル、そして、ハンガーが[八個《はっこ》]！ 全部《ぜんぶ》で[十個《じゅっこ》]！ 千円《せんえん》だ！', mm='ဖန်ခွက်၊ ရေချိုးပုဝါ၊ ပြီးတော့ အဝတ်ချိတ် 8 ခု! စုစုပေါင်း 10 ခု! 1000 ယန်ပဲ!', ex={R: dict(shut=1,smile=1,nod=5,brow=.5,spark=1)}, pose={R: 'haul'}),
    dict(dur=1.5, shot='two', jp='', mm='Rio က ငွေရှင်းကောင်တာမှာ ပိုက်ဆံ ပေးတယ်။', ex={R: dict(smile=.8,look=.6), M: dict(smile=.8,look=-.6)}, girl=True),
    dict(who=M, v='t15_09', gain=G('t15_09'), shot='mio', jp='いらっしゃいませ。[袋《ふくろ》]はいりますか？', mm='ကြိုဆိုပါတယ်။ ပလတ်စတစ်အိတ် လိုချင်ပါသလား?', ex={M: dict(smile=.8,look=-.6,tilt=4)}, girl=True),
    dict(who=R, v='t15_10', gain=G('t15_10'), shot='rio', jp='[袋《ふくろ》は、いりません]。[全部《ぜんぶ》で、いくらですか]？', mm='မလိုပါဘူး။ အားလုံး ဘယ်လောက်ကျလဲ?', ex={R: dict(smile=.8,eye=1.1,nod=4,look=.5)}),
    dict(who=M, v='t15_11', gain=G('t15_11'), shot='mio', jp='[全部《ぜんぶ》で、千四百三十円《せんよんひゃくさんじゅうえん》]です。', mm='စုစုပေါင်း 1430 ယန် ကျပါတယ်။', ex={M: dict(smile=.7,brow=.3,tilt=3)}, girl=True),
    dict(who=R, v='t15_12', gain=G('t15_12'), shot='rio', jp='えっ！？ 千円《せんえん》じゃないんですか！？', mm='ဟင်!? 1000 ယန် မဟုတ်ဘူးလား!?', ex={R: dict(eye=1.35,brow=1,worry=1,sweat=1,smile=0,wavy=1,shake=.7,pale=.4)}, sfx='don'),
    dict(who=M, v='t15_13', gain=G('t15_13'), shot='mio', jp='コップは三百円《さんびゃくえん》、タオルは二百円《にひゃくえん》です。それに、[税金《ぜいきん》]が十《じゅっ》パーセントです。', mm='ဖန်ခွက်က 300 ယန်၊ ရေချိုးပုဝါက 200 ယန်ပါ။ ပြီးတော့ အခွန် 10 ရာခိုင်နှုန်း ပါဦးမယ်။', ex={M: dict(smile=.6,brow=.4,tilt=-3)}, girl=True),
    dict(who=R, v='t15_14', gain=G('t15_14'), shot='rio', jp='[お金《かね》が足《た》りません]……。', mm='ပိုက်ဆံ မလောက်ဘူး…။', ex={R: dict(droop=1,eye=.85,worry=1,sweat=1,smile=0,wavy=1,pale=.4)}),
    dict(who=M, v='t15_15', gain=G('t15_15'), shot='mio', jp='では、少《すこ》し戻《もど》しますか？', mm='ဒါဆိုရင် တချို့ကို ပြန်ထားခဲ့မလား?', ex={M: dict(smile=.5,brow=.5,tilt=4)}, girl=True),
    dict(who=R, v='t15_28', gain=G('t15_28'), shot='rio', jp='えっ、でも、全部《ぜんぶ》ほしい……。', mm='ဟင်၊ ဒါပေမဲ့ အကုန်လုံး လိုချင်တာ…။', ex={R: dict(droop=.7,eye=.9,worry=.9,sweat=1,smile=0,look=-.3)}),
    dict(who=M, v='t15_29', gain=G('t15_29'), shot='mio', jp='全部《ぜんぶ》は、足《た》りないですね。', mm='အကုန်ဆိုရင်တော့ မလောက်ပါဘူးရှင့်။', ex={M: dict(smile=.5,brow=.5,tilt=4)}, girl=True),
    dict(who=R, v='t15_16', gain=G('t15_16'), shot='rio', jp='じゃあ……コップとタオルを、戻《もど》します……。', mm='ဒါဆို… ဖန်ခွက်နဲ့ ရေချိုးပုဝါကို ပြန်ထားခဲ့ပါမယ်…။', ex={R: dict(droop=1,eye=.8,worry=1,sweat=1,smile=0,look=-.3,bow=1)}),
    dict(who=M, v='t15_17', gain=G('t15_17'), shot='mio', jp='では、[八百八十円《はっぴゃくはちじゅうえん》]です。', mm='ဒါဆို 880 ယန် ကျပါတယ်။', ex={M: dict(smile=.8,tilt=3)}, girl=True),
    dict(who=R, v='t15_18', gain=G('t15_18'), shot='rio', jp='はい。千円《せんえん》で、お願《ねが》いします。', mm='ဟုတ်ကဲ့။ 1000 ယန် ပေးပါမယ်။', ex={R: dict(droop=.6,smile=.3,worry=.5,sweat=1)}),
    dict(who=M, v='t15_19', gain=G('t15_19'), shot='mio', jp='[百二十円《ひゃくにじゅうえん》]のおつりです。ありがとうございました。', mm='ပြန်အမ်းငွေ 120 ယန်ပါ။ ကျေးဇူးတင်ပါတယ်ရှင့်။', ex={M: dict(happy=1,smile=1,tilt=3)}, girl=True),
    dict(dur=1.5, shot='mio', bg='nt', jp='', mm='အိမ်ပြန်ရောက်တော့ Mio က ဖုန်းဆက်တယ်။', ex={M: dict(smile=.7,look=-.3)}, pose={M: 'phone_ear'}),
    dict(who=M, v='t15_20', gain=G('t15_20'), shot='mio', bg='nt', jp='どうだった？ 何《なに》を買《か》ったの？', mm='ဘယ်လိုနေလဲ? ဘာတွေ ဝယ်ခဲ့လဲ?', ex={M: dict(smile=.8,brow=.4,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t15_21', gain=G('t15_21'), shot='rio', bg='rm', jp='ハンガーを、[八個《はっこ》]！', mm='အဝတ်ချိတ် 8 ခု!', ex={R: dict(shut=1,smile=.8,nod=4,droop=.3)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t15_22', gain=G('t15_22'), shot='mio', bg='nt', jp='えっ、[八個《はっこ》]！？ 服《ふく》は、何枚《なんまい》あるの？', mm='ဟင်၊ 8 ခုတဲ့လား!? အဝတ် ဘယ်နှထည် ရှိလို့လဲ?', ex={M: dict(eye=1.2,brow=.8,smile=.2,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t15_23', gain=G('t15_23'), shot='rio', bg='rm', jp='三枚《さんまい》……。', mm='3 ထည်…။', ex={R: dict(droop=1,eye=.8,worry=1,sweat=1,smile=0,look=-.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t15_24', gain=G('t15_24'), shot='mio', bg='nt', jp='ハンガーのほうが、[多《おお》い]じゃん！！', mm='အဝတ်ချိတ်က အဝတ်ထက် ပိုများနေတာပဲ!!', ex={M: dict(happy=1,smile=1,bounce=.8,tilt=6)}, pose={M: 'phone_ear'}, sfx='don'),
    dict(who=R, v='t15_27', gain=G('t15_27'), shot='rio', bg='rm', jp='だって、[百円《ひゃくえん》]だったから……。', mm='ဒါပေမဲ့ 100 ယန်ပဲဆိုလို့…။', ex={R: dict(droop=.8,eye=.9,worry=.8,sweat=1,smile=.1,look=-.4)}, pose={R: 'phone_ear'}),
    dict(who=R, v='t15_25', gain=G('t15_25'), shot='rio', bg='rm', jp='コップがないから、お茶《ちゃ》は、手《て》で飲《の》んでる……。', mm='လက်ဖက်ရည်ကြမ်းကို လက်နဲ့ ခွက်လုပ်ပြီး သောက်နေရတယ်…။', ex={R: dict(droop=1,eye=.8,worry=.8,sweat=1,smile=.1,wavy=1)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t15_26', gain=G('t15_26'), shot='mio', bg='nt', jp='もう！ 明日《あした》、一緒《いっしょ》にコップ、買《か》いに行《い》こう！（笑《わら》）', mm='တော်စမ်းပါ! မနက်ဖြန် အတူတူ ဖန်ခွက် သွားဝယ်ရအောင်! 😂', ex={M: dict(happy=1,smile=1,bounce=.8,tilt=6)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t15_30', gain=G('t15_30'), shot='rio', bg='rm', jp='うん！ でも、[百円《ひゃくえん》ショップ]は、大好《だいす》き！', mm='အင်း! ဒါပေမဲ့ 100 ယန်ဆိုင်ကိုတော့ အရမ်းကြိုက်တယ်!', ex={R: dict(shut=1,smile=1,spark=1,nod=4)}, pose={R: 'phone_ear'}),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("百円《ひゃくえん》ショップで使《つか》う言葉《ことば》！",
         [("全部《ぜんぶ》で、いくらですか", "စုစုပေါင်း ဘယ်လောက်ကျလဲ"),
          ("袋《ふくろ》は、いりません", "ပလတ်စတစ်အိတ် မလိုပါဘူး"),
          ("税金《ぜいきん》", "အခွန်"),
          ("お金《かね》が足《た》りません", "ပိုက်ဆံ မလောက်ပါဘူး")])
