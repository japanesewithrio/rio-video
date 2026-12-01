"""Puppet EP.16 — 郵便局で荷物を送ろう！ (Claude's script in Ye's style). Rio at the post office; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave, glob
import numpy as np
OUT = "puppet_ep16.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "မြန်မာကို ဆန် 5 ကီလို<br>ပို့ဖို့ စာတိုက်ရောက်သွားရင်…? 😱"
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):          # same loudness as the other episodes: ref from a9_20 (gain .26)
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
EP = [
    dict(who=R, v='t16_01', gain=G('t16_01'), shot='rio', bg='rm', jp='お母《かあ》さんの、誕生日《たんじょうび》プレゼント！ お菓子《かし》と、Tシャツと、[お米《こめ》]！ ばっちり！', mm='အမေ့မွေးနေ့ လက်ဆောင်! မုန့်တွေရယ်၊ တီရှပ်ရယ်၊ ဆန်ရယ်! ပြည့်စုံပြီ!', ex={R: dict(shut=1,smile=1,spark=1,nod=5,brow=.6)}),
    dict(dur=1.5, shot='rio', bg='rm', jp='', mm='Rio က Mio ကို ဖုန်းဆက်တယ်။', ex={R: dict(smile=.6,brow=.3)}, pose={R: 'phone_ear'}),
    dict(who=R, v='t16_02', gain=G('t16_02'), shot='rio', bg='rm', jp='ミオ、[荷物《にもつ》を送《おく》りたい]んだけど、どこに行《い》けばいい？', mm='Mio ရေ၊ ပါဆယ် ပို့ချင်တာ ဘယ်သွားရမလဲ?', ex={R: dict(eye=1.05,brow=.5,smile=.6)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t16_03', gain=G('t16_03'), shot='mio', bg='nt', jp='[郵便局《ゆうびんきょく》]だよ！ [窓口《まどぐち》]で、「ミャンマーまで、送《おく》りたいです」って言《い》えばいいよ。', mm='စာတိုက်လေ! ကောင်တာမှာ "မြန်မာကို ပို့ချင်ပါတယ်" လို့ ပြောရုံပဲ။', ex={M: dict(smile=.8,brow=.4,tilt=-4)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t16_04', gain=G('t16_04'), shot='rio', bg='rm', jp='わかった！ ありがとう！ 行《い》ってきます！', mm='သိပြီ! ကျေးဇူးပါ! သွားလိုက်ဦးမယ်!', ex={R: dict(shut=1,smile=1,nod=5,brow=.5)}, pose={R: 'phone_ear'}),
    dict(dur=1.5, shot='rio', bg='st', jp='', mm='Rio က စာတိုက်ကို ရောက်သွားတယ်။', ex={R: dict(happy=1,smile=1,spark=1,bounce=.5)}, pose={R: 'haul'}),
    dict(who=M, v='t16_05', gain=G('t16_05'), shot='mio', jp='いらっしゃいませ。', mm='ကြိုဆိုပါတယ်။', ex={M: dict(smile=.8,tilt=3)}, girl=True),
    dict(who=R, v='t16_06', gain=G('t16_06'), shot='rio', jp='この[荷物《にもつ》を、ミャンマーまで、送《おく》りたいです]。', mm='ဒီပါဆယ်ကို မြန်မာအထိ ပို့ချင်ပါတယ်။', ex={R: dict(smile=.8,eye=1.1,nod=4,look=.5)}),
    dict(who=M, v='t16_07', gain=G('t16_07'), shot='mio', jp='[中身《なかみ》は、何《なん》ですか]？', mm='အထဲမှာ ဘာတွေ ပါလဲ?', ex={M: dict(smile=.7,brow=.3,tilt=3)}, girl=True),
    dict(who=R, v='t16_08', gain=G('t16_08'), shot='rio', jp='お菓子《かし》と、Tシャツと、お米《こめ》です。', mm='မုန့်၊ တီရှပ်၊ ပြီးတော့ ဆန်ပါ။', ex={R: dict(smile=.9,nod=4,spark=.5)}),
    dict(who=M, v='t16_09', gain=G('t16_09'), shot='mio', jp='[重《おも》さ]を、[量《はか》ります]ね。……[七《なな》キロ]です。', mm='အလေးချိန် ချိန်ကြည့်ပါမယ်နော်။ …7 ကီလိုပါ။', ex={M: dict(smile=.6,brow=.4,tilt=-3)}, girl=True),
    dict(who=R, v='t16_10', gain=G('t16_10'), shot='rio', jp='七《なな》キロ！？ いくらですか？', mm='7 ကီလိုတဲ့လား!? ဘယ်လောက်ကျလဲ?', ex={R: dict(eye=1.3,brow=1,worry=.7,sweat=1,smile=0,shake=.5)}, sfx='don'),
    dict(who=M, v='t16_11', gain=G('t16_11'), shot='mio', jp='[航空便《こうくうびん》]は、一万二千円《いちまんにせんえん》です。[船便《ふなびん》]は、五千円《ごせんえん》です。', mm='လေကြောင်းက 12,000 ယန်၊ ရေကြောင်းက 5,000 ယန် ကျပါတယ်။', ex={M: dict(smile=.6,brow=.3,tilt=3)}, girl=True),
    dict(who=R, v='t16_12', gain=G('t16_12'), shot='rio', jp='えっ！？ 高《たか》い……。[船便《ふなびん》は、いつ着《つ》きますか]？', mm='ဟင်!? ဈေးကြီးတယ်…။ ရေကြောင်းဆို ဘယ်တော့ ရောက်မလဲ?', ex={R: dict(eye=1.25,brow=.9,worry=.9,sweat=1,smile=0,wavy=1,pale=.3)}),
    dict(who=M, v='t16_13', gain=G('t16_13'), shot='mio', jp='[二《に》か月《げつ》]ぐらい、かかります。', mm='နှစ်လလောက် ကြာပါတယ်။', ex={M: dict(smile=.5,brow=.5,tilt=4)}, girl=True),
    dict(who=R, v='t16_14', gain=G('t16_14'), shot='rio', jp='お母《かあ》さんの[誕生日《たんじょうび》]は、来週《らいしゅう》です……。', mm='အမေ့မွေးနေ့က နောက်တစ်ပတ်ပါ…။', ex={R: dict(droop=1,eye=.85,worry=1,sweat=1,smile=0,wavy=1,pale=.4)}),
    dict(who=R, v='t16_15', gain=G('t16_15'), shot='rio', jp='すみません、ちょっと、[電話《でんわ》]します。', mm='ဆောရီးပါ၊ ခဏ ဖုန်းဆက်လိုက်ပါရစေ။', ex={R: dict(droop=.6,worry=.6,smile=.1,look=-.3,bow=1)}),
    dict(dur=1.5, shot='rio', bg='st', jp='', mm='Rio က Mio ကို ထပ်ဆက်တယ်။', ex={R: dict(droop=.6,worry=.6,smile=0)}, pose={R: 'phone_ear'}),
    dict(who=R, v='t16_16', gain=G('t16_16'), shot='rio', bg='st', jp='ミオ、[七《なな》キロ]で、一万二千円《いちまんにせんえん》！ どうしよう！', mm='Mio ရေ၊ 7 ကီလိုနဲ့ 12,000 ယန်တဲ့! ဘယ်လိုလုပ်ရမလဲ!', ex={R: dict(eye=1.2,brow=1,worry=1,sweat=1,smile=0,wavy=1,shake=.5)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t16_17', gain=G('t16_17'), shot='mio', bg='nt', jp='七《なな》キロ！？ 何《なに》を入《い》れたの？', mm='7 ကီလိုတဲ့လား!? ဘာတွေ ထည့်လိုက်တာလဲ?', ex={M: dict(eye=1.2,brow=.8,smile=.2,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t16_18', gain=G('t16_18'), shot='rio', bg='st', jp='お菓子《かし》と、Tシャツと、お米《こめ》を、[五《ご》キロ]！', mm='မုန့်နဲ့ တီရှပ်နဲ့ ဆန် 5 ကီလိုပါ!', ex={R: dict(droop=.6,eye=.9,worry=.7,sweat=1,smile=.2)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t16_19', gain=G('t16_19'), shot='mio', bg='nt', jp='お米《こめ》！？ ミャンマーは、[お米《こめ》の国《くに》]じゃん！！', mm='ဆန်တဲ့လား!? မြန်မာက ဆန်စပါးနိုင်ငံကြီးပဲဟာ!!', ex={M: dict(happy=1,smile=1,bounce=.8,tilt=6)}, pose={M: 'phone_ear'}, sfx='don'),
    dict(who=R, v='t16_20', gain=G('t16_20'), shot='rio', bg='st', jp='……あっ。', mm='…အာ။', ex={R: dict(eye=1.35,brow=.8,smile=0,pale=.5,shake=.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t16_21', gain=G('t16_21'), shot='mio', bg='nt', jp='お母《かあ》さん、毎日《まいにち》、お米《こめ》、食《た》べてるよ！', mm='အမေက နေ့တိုင်း ထမင်းစားနေတာပဲ!', ex={M: dict(smile=.8,brow=.5,tilt=-4)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t16_22', gain=G('t16_22'), shot='rio', bg='st', jp='日本《にほん》のお米《こめ》は、おいしいと、思《おも》って……。', mm='ဂျပန်ဆန်က အရသာရှိတယ်လို့ ထင်လို့…။', ex={R: dict(droop=.9,eye=.9,worry=.8,sweat=1,smile=.1,look=-.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t16_23', gain=G('t16_23'), shot='mio', bg='nt', jp='お米《こめ》は、出《だ》して、お菓子《かし》だけ、送《おく》ろう！', mm='ဆန်ကို ထုတ်ပြီး မုန့်ပဲ ပို့ကြစို့!', ex={M: dict(smile=.9,brow=.5,tilt=4)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t16_24', gain=G('t16_24'), shot='rio', bg='st', jp='うん！ そうする！ ありがとう！', mm='အင်း! ဒီလိုလုပ်မယ်! ကျေးဇူးပါ!', ex={R: dict(shut=1,smile=1,nod=5,brow=.5)}, pose={R: 'phone_ear'}),
    dict(who=R, v='t16_25', gain=G('t16_25'), shot='rio', jp='すみません。[お米《こめ》は、出《だ》します]。', mm='ဆောရီးပါ။ ဆန်ကို ထုတ်လိုက်ပါမယ်။', ex={R: dict(smile=.8,eye=1.05,nod=5,bow=1)}),
    dict(who=M, v='t16_26', gain=G('t16_26'), shot='mio', jp='では、[二《に》キロ]ですね。航空便《こうくうびん》で、二千八百円《にせんはっぴゃくえん》です。', mm='ဒါဆို 2 ကီလိုပေါ့နော်။ လေကြောင်းနဲ့ 2,800 ယန် ကျပါတယ်။', ex={M: dict(smile=.8,tilt=3)}, girl=True),
    dict(who=R, v='t16_27', gain=G('t16_27'), shot='rio', jp='安《やす》い！！ いつ着《つ》きますか？', mm='ဈေးပေါတယ်!! ဘယ်တော့ ရောက်မလဲ?', ex={R: dict(eye=1.3,brow=1,smile=1,spark=1,bounce=.6)}),
    dict(who=M, v='t16_28', gain=G('t16_28'), shot='mio', jp='[五日《いつか》]ぐらいで、着《つ》きますよ。', mm='ငါးရက်လောက်နဲ့ ရောက်ပါတယ်။', ex={M: dict(happy=1,smile=1,tilt=3)}, girl=True),
    dict(who=R, v='t16_29', gain=G('t16_29'), shot='rio', jp='じゃあ、航空便《こうくうびん》で、お願《ねが》いします！', mm='ဒါဆို လေကြောင်းနဲ့ ပို့ပေးပါ!', ex={R: dict(shut=1,smile=1,nod=5,spark=1,brow=.6)}),
    dict(dur=1.5, shot='mio', bg='nt', jp='', mm='အိမ်ပြန်ရောက်တော့ Mio က ဖုန်းဆက်တယ်။', ex={M: dict(smile=.7,look=-.3)}, pose={M: 'phone_ear'}),
    dict(who=M, v='t16_30', gain=G('t16_30'), shot='mio', bg='nt', jp='お米《こめ》、五《ご》キロ、どうするの？', mm='ဆန် 5 ကီလိုကို ဘယ်လိုလုပ်မှာလဲ?', ex={M: dict(smile=.8,brow=.4,tilt=5)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t16_31', gain=G('t16_31'), shot='rio', bg='rm', jp='今日《きょう》から、毎日《まいにち》、ご飯《はん》だけ……。', mm='ဒီနေ့ကစပြီး နေ့တိုင်း ထမင်းချည်းပဲ…။', ex={R: dict(droop=1,eye=.8,worry=.8,sweat=1,smile=.1,wavy=1,look=-.4)}, pose={R: 'phone_ear'}),
    dict(who=M, v='t16_32', gain=G('t16_32'), shot='mio', bg='nt', jp='もう！ おかずも、買《か》いなよ！', mm='တော်စမ်းပါ! ဟင်းလည်း ဝယ်လေဟာ! 😂', ex={M: dict(happy=1,smile=1,bounce=.8,tilt=6)}, pose={M: 'phone_ear'}),
    dict(who=R, v='t16_33', gain=G('t16_33'), shot='rio', bg='rm', jp='うん！ でも、お母《かあ》さんが、よろこぶから、いいや！', mm='အင်း! ဒါပေမဲ့ အမေ ပျော်မှာမို့ ရပါတယ်!', ex={R: dict(shut=1,smile=1,spark=1,nod=4)}, pose={R: 'phone_ear'}),
    # outro
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("郵便局《ゆうびんきょく》で使《つか》う言葉《ことば》！",
         [("〜まで、送《おく》りたいです", "…အထိ ပို့ချင်ပါတယ်"),
          ("中身《なかみ》は、何《なん》ですか", "အထဲမှာ ဘာပါလဲ"),
          ("航空便《こうくうびん》と船便《ふなびん》", "လေကြောင်းနဲ့ ရေကြောင်း"),
          ("いつ着《つ》きますか", "ဘယ်တော့ ရောက်မလဲ")])

INTO = {"01":1.2,"02":1.0,"03":1.2,"04":1.3,"06":1.1,"08":1.1,"10":1.4,"12":1.3,"14":0.9,"15":0.95,"16":1.3,"18":1.0,"19":1.4,"20":1.0,"21":1.2,"22":0.9,"23":1.2,"24":1.3,"27":1.4,"29":1.3,"31":0.9,"32":1.3,"33":1.2}
