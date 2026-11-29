"""Puppet EP.14 — 病院で大失敗！？ (Claude's script in Ye's style). Rio at the clinic; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep14.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ဆေးခန်းသွားရင်<br>ဒီကတ်မပါရင် မရဘူး! 😱"
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    dict(dur=1.5, shot="rio", bg="rm", jp='', mm='Rio က မနက်စောစော ဖျားနေတယ်။ ခေါင်းလည်း ကိုက်တယ်။', ex={R: dict(droop=1,eye=.85,worry=.8,sweat=1,smile=0,look=-.3)}),
    dict(who=R, v="t14_01", gain=G("t14_01"), shot="rio", bg="rm", jp='うう……[頭《あたま》が痛《いた》い]。[熱《ねつ》もある]……。', mm='အင်း… ခေါင်းကိုက်တယ်။ ဖျားလည်းဖျားနေတယ်…။', ex={R: dict(droop=1,eye=.8,worry=1,sweat=1,smile=0,wavy=1,look=-.3,pale=.3)}),
    dict(who=R, v="t14_02", gain=G("t14_02"), shot="rio", bg="rm", jp='どうしよう。日本《にほん》の病院《びょういん》、行《い》ったことない……。', mm='ဘယ်လိုလုပ်ရမလဲ။ ဂျပန်ဆေးရုံ တစ်ခါမှ မသွားဖူးဘူး…။', ex={R: dict(droop=.8,eye=.9,worry=1,sweat=1,smile=0,look=-.4)}),
    dict(dur=1.5, shot="rio", bg="rm", jp='', mm='Rio က Mio ကို ဖုန်းဆက်တယ်။', ex={R: dict(droop=.6,worry=.6,smile=0)}, pose={R: 'phone_ear'}),
    dict(who=R, v="t14_03", gain=G("t14_03"), shot="rio", bg="rm", jp='ミオ……病院《びょういん》に行《い》きたいんだけど、どうすればいい？', mm='Mio… ဆေးရုံသွားချင်တယ်၊ ဘယ်လိုလုပ်ရမလဲ။', ex={R: dict(droop=.8,eye=.9,worry=.8,sweat=1,smile=0)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t14_04", gain=G("t14_04"), shot="mio", bg="nt", jp='まず、[保険証《ほけんしょう》]を持《も》って行《い》ってね。', mm='အရင်ဆုံး ကျန်းမာရေးအာမခံကတ်ကို ယူသွားနော်။', ex={M: dict(smile=.7,brow=.4,tilt=-4)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t14_05", gain=G("t14_05"), shot="rio", bg="rm", jp='ほけんしょう？ 何《なに》それ？', mm='ဟိုကင်းရှိုလား? အဲ့ဒါဘာလဲ။', ex={R: dict(eye=1.1,brow=.6,smile=0,tilt=-6,look=.5)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t14_06", gain=G("t14_06"), shot="mio", bg="nt", jp='病院《びょういん》で、お金《かね》が安《やす》くなるカードだよ！ 絶対《ぜったい》、忘《わす》れちゃダメ！', mm='ဆေးရုံမှာ ပိုက်ဆံသက်သာစေတဲ့ ကတ်လေ! လုံးဝ မေ့လို့မရဘူးနော်!', ex={M: dict(eye=1.15,brow=.8,smile=.3,shake=.3)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t14_07", gain=G("t14_07"), shot="rio", bg="rm", jp='分《わ》かった！ カードだね！ 持《も》って行《い》く！', mm='သိပြီ! ကတ်ဆိုတာပဲနော်! ယူသွားမယ်!', ex={R: dict(shut=1,smile=.8,nod=4,brow=.4)}, pose={R: 'phone_ear'}),
    dict(dur=1.5, shot="two", jp='', mm='ဆေးခန်းရောက်တော့ Rio က ကတ်တစ်ခုကို ထုတ်ပြတယ်။', ex={R: dict(smile=.5,worry=.4,sweat=1,look=.6), M: dict(smile=.8,look=-.6)}, girl=True),
    dict(who=M, v="t14_08", gain=G("t14_08"), shot="two", jp='こんにちは。今日《きょう》はどうされましたか？', mm='မင်္ဂလာပါ။ ဒီနေ့ ဘာဖြစ်လို့လာတာလဲ။', ex={M: dict(smile=.8,look=-.6,tilt=4), R: dict(droop=.5,worry=.5,look=.6,smile=0)}, girl=True),
    dict(who=R, v="t14_09", gain=G("t14_09"), shot="two", jp='[頭《あたま》が痛《いた》くて、熱《ねつ》があります]。', mm='ခေါင်းကိုက်ပြီး ဖျားနေပါတယ်။', ex={R: dict(droop=.7,worry=.7,sweat=1,smile=0,look=.6), M: dict(look=-.6,smile=.5,brow=.4)}, girl=True),
    dict(who=M, v="t14_10", gain=G("t14_10"), shot="mio", jp='では、[保険証《ほけんしょう》を見《み》せてください]。', mm='ဒါဆို ကျန်းမာရေးအာမခံကတ် ပြပေးပါ။', ex={M: dict(smile=.7,brow=.3,tilt=4)}, girl=True),
    dict(who=R, v="t14_11", gain=G("t14_11"), shot="rio", jp='はい！ これです！', mm='ဟုတ်ကဲ့! ဒီဟာပါ!', ex={R: dict(smile=.9,eye=1.1,nod=5,sweat=1)}, pose={R: 'point'}),
    dict(who=M, v="t14_12", gain=G("t14_12"), shot="mio", jp='……これは、[ポイントカード]ですよ。', mm='…ဒါက ပွိုင့်ကတ်ပါနော်။', ex={M: dict(eye=1.1,brow=.7,smile=.1,tilt=-5,sweat=1)}, girl=True),
    dict(who=R, v="t14_13", gain=G("t14_13"), shot="rio", jp='えっ！？ ミャンマーでは、カードなんか、いらないのに……。', mm='ဟင်!? မြန်မာမှာဆို ကတ်မလိုပါဘူး…။', ex={R: dict(eye=1.3,brow=1,worry=1,sweat=1,smile=0,wavy=1,shake=.5)}),
    dict(who=M, v="t14_14", gain=G("t14_14"), shot="mio", jp='すみません、[保険証]をお願《ねが》いします。（笑《わら》）', mm='တောင်းပန်ပါတယ်၊ အာမခံကတ်ပဲ လိုတာပါ။ 😅', ex={M: dict(happy=1,smile=1,tilt=5,bounce=.3)}, girl=True),
    dict(who=R, v="t14_15", gain=G("t14_15"), shot="rio", jp='すみません！ 家《いえ》に取《と》りに帰《かえ》ります！', mm='တောင်းပန်ပါတယ်! အိမ်ပြန်ယူလာပါမယ်!', ex={R: dict(eye=1.15,brow=.8,worry=.8,sweat=1,smile=.2,shake=.5,bow=1)}),
    dict(dur=1.5, shot="dad", jp='', mm='Rio က အိမ်ပြန်ပြီး ကတ်အမှန်ကို ယူလာတယ်။ ဒီတစ်ခါ ဆရာဝန်နဲ့ တွေ့တယ်။', ex={D: dict(smile=.6,brow=.2)}),
    dict(who=D, v="t14_16", gain=G("t14_16"), shot="dad", jp='どうしましたか？', mm='ဘာဖြစ်လို့လဲ။', ex={D: dict(smile=.5,brow=.3,look=.4)}),
    dict(who=R, v="t14_17", gain=G("t14_17"), shot="rio", jp='きのうから、[頭《あたま》が痛《いた》くて、熱《ねつ》があります]。', mm='မနေ့ကစပြီး ခေါင်းကိုက်ပြီး ဖျားနေပါတယ်။', ex={R: dict(droop=.7,worry=.7,sweat=1,smile=0)}),
    dict(who=D, v="t14_18", gain=G("t14_18"), shot="dad", jp='[のど]は痛《いた》いですか？', mm='လည်ချောင်းနာလား?', ex={D: dict(smile=.4,brow=.4,tilt=-3)}),
    dict(who=R, v="t14_19", gain=G("t14_19"), shot="rio", jp='はい、少《すこ》し痛《いた》いです。', mm='ဟုတ်ကဲ့၊ နည်းနည်းနာပါတယ်။', ex={R: dict(droop=.6,worry=.6,smile=0,look=-.3)}),
    dict(who=D, v="t14_20", gain=G("t14_20"), shot="dad", jp='熱《ねつ》を測《はか》りましょう。……38度《ど》ですね。', mm='အပူချိန်တိုင်းကြည့်ရအောင်။ …၃၈ ဒီဂရီပဲနော်။', ex={D: dict(smile=.3,brow=.5,look=.3)}),
    dict(who=R, v="t14_21", gain=G("t14_21"), shot="rio", jp='38度《ど》！？ [死《し》にますか]！？', mm='၃၈ ဒီဂရီ!? ငါသေတော့မှာလား!?', ex={R: dict(eye=1.35,brow=1,worry=1,sweat=1,smile=0,wavy=1,shake=.8,pale=.5)}, sfx='don'),
    dict(who=D, v="t14_22", gain=G("t14_22"), shot="dad", jp='死《し》にません（笑《わら》）。ただの風邪《かぜ》ですよ。', mm='မသေပါဘူး 😂 အအေးမိရုံပါပဲ။', ex={D: dict(happy=1,smile=1,tilt=-4)}, sfx='boing'),
    dict(who=D, v="t14_23", gain=G("t14_23"), shot="dad", jp='薬《くすり》を出《だ》しますね。[朝《あさ》、昼《ひる》、夜《よる》、ご飯《はん》のあと]に飲《の》んでください。', mm='ဆေးပေးလိုက်မယ်နော်။ မနက်၊ နေ့လည်၊ ည၊ ထမင်းစားပြီးမှ သောက်ပေးပါ။', ex={D: dict(smile=.5,brow=.3,look=.4)}, pose={D: 'point'}),
    dict(who=R, v="t14_24", gain=G("t14_24"), shot="rio", jp='ご飯《はん》のあと……。分《わ》かりました！', mm='ထမင်းစားပြီးမှ… သိပါပြီ!', ex={R: dict(shut=1,smile=.7,nod=5,brow=.4)}),
    dict(who=D, v="t14_25", gain=G("t14_25"), shot="dad", jp='[お大事《だいじ》に]。', mm='ကျန်းမာပါစေ။', ex={D: dict(smile=.7,brow=.2,tilt=-3)}),
    dict(who=R, v="t14_26", gain=G("t14_26"), shot="rio", jp='はい！ [あなたも]、お大事《だいじ》に！', mm='ဟုတ်ကဲ့! ဆရာလည်း ကျန်းမာပါစေ!', ex={R: dict(happy=1,smile=1,spark=1,nod=5)}, pose={R: 'thumb'}),
    dict(who=D, v="t14_27", gain=G("t14_27"), shot="dad", jp='……ありがとう。（笑《わら》）', mm='…ကျေးဇူးပဲ။ 😅', ex={D: dict(happy=1,smile=1,tilt=5,sweat=1)}),
    dict(dur=1.5, shot="mio", bg="nt", jp='', mm='အိမ်ပြန်ရောက်တော့ Mio က ဖုန်းဆက်တယ်။', ex={M: dict(smile=.7,look=-.3)}, pose={M: 'phone_ear'}),
    dict(who=M, v="t14_28", gain=G("t14_28"), shot="mio", bg="nt", jp='どうだった？ 病院《びょういん》、行《い》けた？', mm='ဘယ်လိုလဲ? ဆေးရုံသွားနိုင်ခဲ့လား?', ex={M: dict(smile=.8,brow=.4,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t14_29", gain=G("t14_29"), shot="rio", bg="rm", jp='うん！ 薬《くすり》ももらったよ。ご飯《はん》のあとに飲《の》むんだって。', mm='အင်း! ဆေးလည်းရခဲ့တယ်။ ထမင်းစားပြီးမှ သောက်ရတာတဲ့။', ex={R: dict(smile=.7,shut=.3,nod=3,droop=.3)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t14_30", gain=G("t14_30"), shot="mio", bg="nt", jp='そう！ 忘《わす》れないでね。', mm='ဟုတ်တယ်! မေ့မသွားနဲ့နော်။', ex={M: dict(smile=.8,tilt=-4)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t14_31", gain=G("t14_31"), shot="rio", bg="rm", jp='大丈夫《だいじょうぶ》！ もう、[飲《の》んだ]よ！', mm='ရပါတယ်! သောက်ပြီးသွားပြီ!', ex={R: dict(shut=1,smile=1,brow=.5,nod=4,spark=1)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t14_32", gain=G("t14_32"), shot="mio", bg="nt", jp='えっ、ご飯《はん》、食《た》べたの？', mm='ဟင်၊ ထမင်းစားပြီးပြီလား?', ex={M: dict(eye=1.2,brow=.8,smile=.2,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v="t14_33", gain=G("t14_33"), shot="rio", bg="rm", jp='ううん、まだ。でも、ご飯《はん》がなかったから、[薬《くすり》だけ先《さき》に飲《の》んだ]！', mm='မစားရသေးဘူး။ ဒါပေမဲ့ ထမင်းမရှိလို့ ဆေးကိုပဲ အရင်သောက်လိုက်တာ!', ex={R: dict(shut=1,smile=1,brow=.4,nod=4,look=.5)}, pose={R: 'phone_ear'}),
    dict(who=M, v="t14_34", gain=G("t14_34"), shot="mio", bg="nt", jp='ご飯《はん》を食《た》べてから、飲《の》むんだよ！！（笑《わら》）', mm='ထမင်းစားပြီးမှ သောက်ရတာဟ!! 😂', ex={M: dict(happy=1,smile=1,bounce=.8,tilt=6)}, pose={M: 'phone_ear'}, sfx='don'),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("病院《びょういん》で使《つか》う言葉《ことば》！",
         [("頭《あたま》が痛《いた》いです", "ခေါင်းကိုက်ပါတယ်"),
          ("熱《ねつ》があります", "ဖျားနေပါတယ်"),
          ("保険証《ほけんしょう》をお願《ねが》いします", "အာမခံကတ် ပြပေးပါ"),
          ("お大事《だいじ》に", "ကျန်းမာပါစေ")])
