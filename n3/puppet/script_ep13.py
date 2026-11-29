"""Puppet EP.13 — 初デートで大失敗！？ (Ye's script). New girl character; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep13.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ပထမဆုံး Date မှာ<br>အလွဲကြီး ဖြစ်သွားတဲ့ Rio 😂"
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    dict(dur=1.5, shot="rio", bg="rm", jp='', mm='တစ်နေ့မှာ Rio ရဲ့ဖုန်းထဲကို ကောင်မလေးတစ်ယောက်ဆီက Message ဝင်လာတယ်။', ex={R: dict(smile=.7,eye=1.05,look=.5)}, pose={R: 'phone_out'}),
    dict(who=M, v="t13_01", gain=G("t13_01"), shot="mio", bg="st", jp='（メッセージ）今度《こんど》、一緒《いっしょ》にご飯《はん》でも[行《い》かない]？', mm='နောက်တစ်ခါ အတူတူ ထမင်းစားသွားမလား။', ex={M: dict(smile=.9,eye=1.05,tilt=4,blush=.4)}, girl=True),
    dict(who=R, v="t13_02", gain=G("t13_02"), shot="rio", bg="rm", jp='えっ！？ これって[デートってこと]！？', mm='ဟင်!? ဒါ Date လုပ်ဖို့ ပြောတာလား!?', ex={R: dict(eye=1.3,brow=1,smile=.4,blush=.8,spark=1,bounce=.5,shake=.3)}, pose={R: 'phone_out'}),
    dict(dur=1.5, shot="rio", bg="rm", jp='', mm='Rio က ဝမ်းသာသွားပြီး Mio ကို ချက်ချင်းဖုန်းဆက်လိုက်တယ်။', ex={R: dict(happy=1,smile=1,spark=1,bounce=.7)}, pose={R: 'phone_ear'}),
    dict(who=R, v="t13_03", gain=G("t13_03"), shot="rio", bg="rm", jp='ミオ！！ 大変《たいへん》だ！！ 俺《おれ》、[デートすることになった]！！', mm='Mio ရေ!! ဒုက္ခပဲ!! ငါ Date လုပ်ရတော့မယ်!!', ex={R: dict(eye=1.25,brow=1,smile=.9,blush=.8,bounce=.6,shake=.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_04", gain=G("t13_04"), shot="mio", bg="nt", jp='えっ！？ 誰《だれ》と？', mm='ဟင်!? ဘယ်သူနဲ့လဲ။', ex={M: dict(eye=1.2,brow=.8,smile=.3,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_05", gain=G("t13_05"), shot="rio", bg="rm", jp='まだ一回《いっかい》しか会《あ》ったことないけど、[絶対《ぜったい》に成功《せいこう》させたい]！', mm='တစ်ခါပဲ တွေ့ဖူးသေးပေမဲ့ သေချာပေါက် အောင်မြင်အောင် လုပ်ချင်တယ်။', ex={R: dict(brow=.8,smile=.7,blush=.5,look=.5,nod=3)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_06", gain=G("t13_06"), shot="mio", bg="nt", jp='まず、服《ふく》を[ちゃんと選《えら》んだほうがいい]よ。', mm='အရင်ဆုံး အဝတ်အစားကို သေချာရွေးဝတ်တာကောင်းမယ်။', ex={M: dict(smile=.8,brow=.4,tilt=-4,shut=.3)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_07", gain=G("t13_07"), shot="rio", bg="rm", jp='もう買《か》ったよ！ 高《たか》い服《ふく》を買《か》ったんだ！', mm='ဝယ်ပြီးပြီ! ဈေးကြီးတဲ့အင်္ကျီတောင် ဝယ်ထားတယ်။', ex={R: dict(shut=1,smile=1,brow=.5,spark=1,nod=4)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_08", gain=G("t13_08"), shot="mio", bg="nt", jp='値段《ねだん》より、[自分《じぶん》に似合《にあ》うかどうか]が大事《だいじ》だよ。', mm='ဈေးကြီးတာထက် ကိုယ့်နဲ့လိုက်ဖက်မဖက်က ပိုအရေးကြီးတယ်။', ex={M: dict(smile=.7,brow=.5,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_09", gain=G("t13_09"), shot="rio", bg="rm", jp='大丈夫《だいじょうぶ》！ この服《ふく》なら絶対《ぜったい》モテる！', mm='ရပါတယ်! ဒီအင်္ကျီဆို မိန်းကလေးတွေ သဘောကျမှာ သေချာတယ်။', ex={R: dict(shut=1,smile=1,brow=.4,nod=5,spark=1)}, pose={R: 'phone_ear'}),
    dict(dur=1.5, shot="rio", bg="st", jp='', mm='နောက်နေ့ Date သွားဖို့ Rio အဝတ်အစားသစ်ဝတ်ပြီး အပြင်ထွက်လာတယ်။', ex={R: dict(smile=.9,eye=1.1,spark=1,look=.5,bounce=.4)}, pose={R: 'thumb'}, date=True),
    dict(who=M, v="t13_10", gain=G("t13_10"), shot="two", bg="st", jp='待《ま》った？', mm='စောင့်နေရတာ ကြာသွားလား။', ex={M: dict(smile=.9,look=-.6,tilt=4,blush=.4), R: dict(look=.6,smile=.8,blush=.5)}, girl=True,date=True),
    dict(who=R, v="t13_11", gain=G("t13_11"), shot="two", bg="st", jp='ううん！ 全然《ぜんぜん》待《ま》ってないよ！', mm='မဟုတ်ပါဘူး! လုံးဝမစောင့်ရပါဘူး။', ex={R: dict(happy=1,smile=1,look=.6,blush=.7,nod=4), M: dict(look=-.6,smile=.8)}, girl=True,date=True),
    dict(who=M, v="t13_12", gain=G("t13_12"), shot="two", bg="st", jp='よかった！ その服《ふく》、[似合《にあ》ってるね]！', mm='တော်သေးတာပေါ့! အဲ့ဒီအင်္ကျီနဲ့ လိုက်တယ်နော်။', ex={M: dict(happy=1,smile=1,look=-.6,bounce=.3,blush=.4), R: dict(look=.6,smile=.9,blush=.8)}, girl=True,date=True),
    dict(who=R, v="t13_13", gain=G("t13_13"), shot="two", bg="st", jp='ありがとう！ 実《じつ》は、今日《きょう》のために買《か》ったんだ。', mm='ကျေးဇူးပဲ! တကယ်တော့ ဒီနေ့အတွက် ဝယ်ထားတာ။', ex={R: dict(shut=1,smile=1,look=.6,blush=.8,nod=3), M: dict(look=-.6,smile=.9)}, pose={R: 'point_self'}, girl=True,date=True),
    dict(dur=1.5, shot="two", jp='', mm='နှစ်ယောက်သား စားသောက်ဆိုင်ထဲ ဝင်သွားကြတယ်။', ex={R: dict(smile=.8,look=.6), M: dict(smile=.8,look=-.6)}, girl=True,date=True),
    dict(who=M, v="t13_14", gain=G("t13_14"), shot="mio", jp='何《なに》食《た》べたい？', mm='ဘာစားချင်လဲ။', ex={M: dict(smile=.9,brow=.3,tilt=4)}, girl=True),
    dict(who=R, v="t13_15", gain=G("t13_15"), shot="rio", jp='何《なん》でもいいよ。[君《きみ》の好《す》きなもの]にしよう。', mm='ဘာမဆိုရတယ်။ မင်းကြိုက်တာစားကြတာပေါ့။', ex={R: dict(smile=.9,eye=1.05,brow=.4,blush=.5,tilt=-4)}, date=True),
    dict(who=M, v="t13_16", gain=G("t13_16"), shot="mio", jp='じゃあ、これにしよう！', mm='ဒါဆို ဒီဟာစားကြမယ်။', ex={M: dict(happy=1,smile=1,spark=1)}, girl=True),
    dict(dur=1.5, shot="rio", jp='', mm='စားစရာရောက်လာတော့ Rio က အရမ်းပူနေတဲ့ ဟင်းကို တစ်ဇွန်းခပ်စားလိုက်တယ်။', ex={R: dict(smile=.7,eye=1.05,look=.4)}, pose={R: 'spoon'}, date=True),
    dict(who=R, v="t13_17", gain=G("t13_17"), shot="rio", jp='あっつい！！！！', mm='ပူလိုက်တာဟ!!', ex={R: dict(eye=1.3,brow=1,worry=1,sweat=1,shake=.8,mouth=1,wide=1)}, date=True,sfx='don'),
    dict(who=M, v="t13_18", gain=G("t13_18"), shot="mio", jp='大丈夫《だいじょうぶ》！？ ゆっくり食《た》べてね。', mm='အဆင်ပြေရဲ့လား!? ဖြည်းဖြည်းစားနော်။', ex={M: dict(eye=1.15,brow=.8,worry=.5,smile=.3)}, girl=True),
    dict(who=R, v="t13_19", gain=G("t13_19"), shot="rio", jp='うん、大丈夫《だいじょうぶ》！ ちょっと[熱《あつ》かった]だけ！', mm='အေး ရပါတယ်! နည်းနည်းပူသွားရုံပါ။', ex={R: dict(smile=.5,sweat=1,tears=1,eye=1.1,shake=.3)}, date=True),
    dict(dur=1.5, shot="rio", jp='', mm='ဒါပေမဲ့ Rio ရဲ့ မျက်ရည်တွေက ထွက်နေပြီ။', ex={R: dict(tears=1,sweat=1,smile=.2,wavy=1,eye=1.1)}, date=True),
    dict(who=M, v="t13_20", gain=G("t13_20"), shot="mio", jp='えっ、泣《な》いてるの？', mm='ဟင်? ငိုနေတာလား။', ex={M: dict(eye=1.2,brow=.9,smile=0,worry=.6)}, girl=True),
    dict(who=R, v="t13_21", gain=G("t13_21"), shot="rio", jp='いや！ これは涙《なみだ》じゃない！ [辛《から》いだけ]！', mm='မဟုတ်ဘူး! ဒါ မျက်ရည်မဟုတ်ဘူး! စပ်လို့ပါ!', ex={R: dict(tears=1,sweat=1,smile=.4,wavy=1,eye=1.1,shake=.5)}, date=True,sfx='don'),
    dict(who=M, v="t13_22", gain=G("t13_22"), shot="mio", jp='そんなに辛《から》いの？（笑《わら》）', mm='အဲ့လောက်တောင် စပ်နေတာလား။', ex={M: dict(happy=1,smile=1,bounce=.4,tilt=5)}, girl=True),
    dict(dur=1.5, shot="two", bg="st", jp='', mm='Date ပြီးလို့ ဆိုင်အပြင်ကို ထွက်လာကြတယ်။', ex={R: dict(smile=.7,look=.6,blush=.4), M: dict(smile=.8,look=-.6)}, girl=True,date=True),
    dict(who=M, v="t13_23", gain=G("t13_23"), shot="two", bg="st", jp='今日《きょう》は楽《たの》しかった！ [また会《あ》いたいな]。', mm='ဒီနေ့ ပျော်ခဲ့တယ်! နောက်တစ်ခါလည်း တွေ့ချင်တယ်။', ex={M: dict(happy=1,smile=1,look=-.6,blush=.7,hearts=1), R: dict(look=.6,smile=.9,blush=.8)}, girl=True,date=True),
    dict(who=R, v="t13_24", gain=G("t13_24"), shot="two", bg="st", jp='本当《ほんとう》！？ 俺《おれ》もまた会《あ》いたい！', mm='တကယ်လား!? ငါလည်း ထပ်တွေ့ချင်တယ်!', ex={R: dict(happy=1,smile=1,look=.6,blush=1,bounce=.6,hearts=1), M: dict(look=-.6,smile=1)}, girl=True,date=True),
    dict(dur=1.5, shot="rio", bg="rm", jp='', mm='အိမ်ပြန်ရောက်တော့ Rio က Mio ကို ဖုန်းဆက်တယ်။', ex={R: dict(smile=.5,droop=.2,look=-.3)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_25", gain=G("t13_25"), shot="mio", bg="nt", jp='どうだった！？ 成功《せいこう》した？', mm='ဘယ်လိုလဲ!? အောင်မြင်ခဲ့လား။', ex={M: dict(eye=1.15,brow=.7,smile=.8,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_26", gain=G("t13_26"), shot="rio", bg="rm", jp='完璧《かんぺき》だったよ！ また会《あ》いたいって言《い》われた！', mm='အရမ်းကောင်းခဲ့တယ်! နောက်တစ်ခါ ထပ်တွေ့ချင်တယ်လို့ ပြောတယ်!', ex={R: dict(shut=1,smile=1,spark=1,blush=.6,nod=4)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_27", gain=G("t13_27"), shot="mio", bg="nt", jp='すごいじゃん！ じゃあ、[付《つ》き合《あ》えるかも]ね！', mm='မိုက်လိုက်တာ! ဒါဆို ချစ်သူဖြစ်နိုင်တာပေါ့။', ex={M: dict(happy=1,smile=1,spark=1,bounce=.4)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_28", gain=G("t13_28"), shot="rio", bg="rm", jp='いや……実《じつ》は、最後《さいご》に[一《ひと》つ問題《もんだい》があった]んだ。', mm='မဟုတ်သေးဘူး… တကယ်တော့ နောက်ဆုံးမှာ ပြဿနာတစ်ခုရှိသေးတယ်။', ex={R: dict(smile=0,droop=.6,worry=.6,eye=.9,look=-.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_29", gain=G("t13_29"), shot="mio", bg="nt", jp='何《なに》？ 何《なに》か失敗《しっぱい》したの？', mm='ဘာလဲ? တစ်ခုခု အမှားလုပ်ခဲ့လို့လား။', ex={M: dict(eye=1.15,brow=.8,smile=.2,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_30", gain=G("t13_30"), shot="rio", bg="rm", jp='お会計《かいけい》のとき、[財布《さいふ》を家《いえ》に忘《わす》れた]ことに気《き》づいたんだ。', mm='ပိုက်ဆံရှင်းတဲ့အချိန်မှ ပိုက်ဆံအိတ်ကို အိမ်မှာ မေ့ထားခဲ့မှန်း သိလိုက်ရတယ်။', ex={R: dict(droop=1,eye=.9,worry=1,sweat=1,smile=0,wavy=1,look=-.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_31", gain=G("t13_31"), shot="mio", bg="nt", jp='えええ！？ それでどうしたの！？', mm='ဟာ!! ဒါဆို ဘယ်လိုလုပ်လိုက်လဲ!?', ex={M: dict(eye=1.3,brow=1,smile=0,shake=.4)}, pose={M: 'phone_ear'}, sfx='don'),
    dict(who=R, v="t13_32", gain=G("t13_32"), shot="rio", bg="rm", jp='彼女《かのじょ》が全部《ぜんぶ》払《はら》ってくれた……。', mm='သူမက အကုန်ရှင်းပေးလိုက်တယ်…', ex={R: dict(droop=1,eye=.85,worry=1,sweat=1,smile=0,wavy=1,look=-.3)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_33", gain=G("t13_33"), shot="mio", bg="nt", jp='じゃあ、次《つぎ》はリオが[おごらなきゃ]ね！', mm='ဒါဆို နောက်တစ်ခါ Rio က ပြန်ကျွေးရတော့မှာပေါ့။', ex={M: dict(smile=.8,brow=.4,tilt=-5,shut=.3)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t13_34", gain=G("t13_34"), shot="rio", bg="rm", jp='それが……次《つぎ》のデートは、[給料日《きゅうりょうび》まで待《ま》ってもらう]ことにした。', mm='အဲ့ဒါကြောင့်… နောက်တစ်ခါ Date ကို လစာထွက်တဲ့နေ့အထိ စောင့်ပေးဖို့ ပြောထားတယ်။', ex={R: dict(smile=.2,droop=.5,eye=.9,look=-.4,blush=.7,sweat=1)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t13_35", gain=G("t13_35"), shot="mio", bg="nt", jp='デートじゃなくて、[給料日《きゅうりょうび》の予約《よやく》]じゃん！！（笑《わら》）', mm='ဒါ Date မဟုတ်တော့ဘူး! လစာထွက်မယ့်နေ့ကို ကြိုတင်ဘိုကင်လုပ်ထားတာပဲဟ!! 😂', ex={M: dict(happy=1,smile=1,bounce=.8,tilt=6)}, pose={M: 'phone_ear'}, sfx='don'),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("初《はじ》めてのデート！",
         [("今度《こんど》、ご飯《はん》でも行《い》かない？", "နောက်တစ်ခါ ထမင်းစားသွားမလား?"),
          ("その服《ふく》、似合《にあ》ってるね", "အဲ့ဒီအင်္ကျီနဲ့ လိုက်တယ်နော်"),
          ("また会《あ》いたいな", "နောက်တစ်ခါလည်း တွေ့ချင်တယ်"),
          ("おごらなきゃ", "ပြန်ကျွေးရမယ်")])
