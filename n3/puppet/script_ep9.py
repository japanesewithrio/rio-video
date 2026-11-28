"""Puppet — 幽霊より怖いもの (Ye's script). Night room, Rio's dad (Myanmar dress, glasses). AivisSpeech にせ / コハク / 阿井田 茂 (dad)."""
OUT = "puppet_ep9.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_room_night.png", 3), "cu": ("pp_bg_room_night.png", 8)}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
AMB = "wind"
HOOK = "သရဲထက်တောင်<br>ကြောက်စရာကောင်းတာ 😂👻"
R, M, D = "rio", "mio", "dad"
HIDE = {R: 640}            # Rio tucked behind Mio
EP = [
    # SCENE 01 — 夜、Rioの部屋
    dict(who=M, v="a9_01", gain=0.24, shot="two", jp="ねえ、リオ。幽霊《ゆうれい》って信《しん》じる？", mm="ဟဲ့ Rio၊ သရဲဆိုတာ ယုံလား?",
         ex={M: dict(look=-.6, smile=.6, shut=.3, tilt=5), R: dict(look=.6, smile=.5)}),
    dict(who=R, v="a9_02", gain=0.37, shot="rio", jp="え？ 全然《ぜんぜん》信《しん》じないよ。そんなのいる[わけないじゃん]。", mm="ဟင်? လုံးဝ မယုံဘူး။ အဲဒါမျိုး ရှိစရာ အကြောင်း မရှိဘူးလေ။",
         ex={R: dict(shut=1, smile=.8, brow=.5, nod=4)}),
    dict(who=M, v="a9_03", gain=0.34, shot="mio", jp="へえ〜。じゃあ、夜中《よなか》に一人《ひとり》でトイレ行《い》ける？", mm="ဟယ်… ဒါဆို ညသန်းခေါင် တစ်ယောက်တည်း အိမ်သာ သွားရဲလား?",
         ex={M: dict(smile=.8, shut=.4, tilt=-6, brow=.3)}),
    dict(who=R, v="a9_04", gain=0.31, shot="rio", jp="余裕《よゆう》だよ。子《こ》どもじゃない[んだから]。", mm="လွယ်လွယ်လေးပါ။ ကလေးမှ မဟုတ်တာ။ 😎",
         ex={R: dict(smile=.9, eye=1.05, brow=.4, spark=1)}, pose={R: "thumb"}, post=.3),
    # SCENE 02 — 物音
    dict(shot="two", dur=1.5, jp="（ガタッ！）", mm="(ရုတ်တရက်… 「ガタッ！」)", sfx="gata", quake=1, zoom=[1.0, 1.18], dark=.25,
         ex={R: dict(eye=1.3, brow=1, smile=0, shake=1, look=.6), M: dict(eye=1.2, brow=.6, smile=0, look=-.6)}),
    dict(who=R, v="a9_05", gain=0.26, shot="rio", jp="えっ！？ 今《いま》の何《なに》！？", mm="ဟင်!? အခုဟာ ဘာအသံကြီးလဲ!?", zoom=[1.0, 1.15],
         ex={R: dict(eye=1.3, brow=1, worry=1, sweat=1, shake=1, smile=0, pale=.4)}),
    dict(who=M, v="a9_06", gain=0.24, shot="mio", jp="さあ？ 幽霊《ゆうれい》じゃない？", mm="မသိဘူးလေ။ သရဲများလား? 😏",
         ex={M: dict(smile=.7, shut=.5, tilt=-8, look=.3)}),
    dict(who=R, v="a9_07", gain=0.33, shot="rio", jp="いやいや、たぶん風《かぜ》の音《おと》だよ。うん、絶対《ぜったい》そう！", mm="ဟာ… လေတိုက်သံ ဖြစ်မှာပါ။ အင်း၊ သေချာတယ်!",
         ex={R: dict(eye=1.1, worry=.9, sweat=1, smile=.3, nod=8, shake=.3)}, pose={R: "scratch"}),
    dict(shot="two", dur=1.8, jp="……", mm="(Rio က Mio နောက်ကို တိတ်တိတ်လေး ရွေ့သွားတယ်…)", pos=HIDE, enter={R: (350, 1.3)},
         ex={R: dict(eye=1.1, worry=1, sweat=1, look=.6, smile=0), M: dict(look=-.6, smile=.4)}),
    dict(who=M, v="a9_08", gain=0.29, shot="two", pos=HIDE, jp="ちょっと、なんで後《うし》ろに隠《かく》れてるの？（笑）", mm="ဟဲ့၊ ဘာလို့ ငါ့နောက်မှာ ပုန်းနေတာလဲ? 😂",
         ex={M: dict(happy=1, smile=1, look=-.6, bounce=.4), R: dict(eye=1.1, worry=1, sweat=1, look=.6, smile=0)}),
    dict(who=R, v="a9_09", gain=0.34, shot="two", pos=HIDE, jp="[念《ねん》のため]だよ！", mm="ကြိုတင် ကာကွယ်ထားတာပါ!",
         ex={R: dict(eye=1.15, brow=.8, worry=.8, sweat=1, look=.6, shake=.4), M: dict(look=-.6, smile=.8, shut=.5)}, post=.3),
    # SCENE 03 — トイレに行きたい
    dict(who=R, v="a9_10", gain=0.28, shot="rio", jp="……あのさ、ちょっとトイレ行《い》きたいんだけど。", mm="……ဟိုလေ၊ ငါ အိမ်သာ သွားချင်လို့။",
         ex={R: dict(blush=1, eye=.95, lookup=-.4, look=.5, worry=.5, smile=.2)}, pose={R: "scratch"}),
    dict(who=M, v="a9_11", gain=0.28, shot="mio", jp="え？ さっき「余裕《よゆう》」って言《い》ってたじゃん。", mm="ဟင်? ခုနက လွယ်လွယ်လေးဆို?",
         ex={M: dict(smile=.7, brow=.5, tilt=6, shut=.3)}, pose={M: "point"}),
    dict(who=R, v="a9_12", gain=0.33, shot="rio", jp="いや、別《べつ》に怖《こわ》い[わけじゃない]よ。ただ、一緒《いっしょ》に行《い》って[くれたら助《たす》かる]なって。",
         mm="မဟုတ်ပါဘူး၊ ကြောက်တာတော့ မဟုတ်ဘူး။ အတူ လိုက်ပေးရင်တော့ အဆင်ပြေမယ်လို့။",
         ex={R: dict(look=.7, lookup=-.3, sweat=1, blush=.8, worry=.6, smile=.2)}),
    dict(who=M, v="a9_13", gain=0.36, shot="mio", jp="はいはい。素直《すなお》に「怖《こわ》い」って言《い》えばいい[のに]（笑）。", mm="အေးပါ အေးပါ။ ကြောက်တယ်လို့ ရိုးရိုးသားသား ပြောလိုက်ရင် ရတာပဲဟာ။ 😂",
         ex={M: dict(happy=1, smile=1, tilt=-5)}, post=.3),
    # SCENE 04 — 最後のオチ
    dict(shot="two", dur=1.8, jp="……", mm="(နှစ်ယောက်သား အိမ်သာဘက် သွားနေတုန်း…)", dark=.35, enter={R: (250, 1.8), M: (630, 1.8)},
         ex={R: dict(look=.6, worry=.8, sweat=1, smile=0), M: dict(look=-.6, smile=.5)}),
    dict(who=D, v="a9_14", gain=0.21, shot="two", jp="おーい……。", mm="ဟေ့……", dark=.5, zoom=[1.0, 1.1], quake=.4,
         ex={R: dict(eye=1.3, brow=1, smile=0, shake=1, look=-.4), M: dict(eye=1.2, brow=.6, smile=0, look=-.4)}, post=.2),
    dict(shot="rio", dur=1.3, jp="……", mm="(Rio ရဲ့ မျက်နှာ ဖြူဖျော့သွားတယ်)", sfx="fall", dark=.3,
         ex={R: dict(pale=1, eye=1.25, smile=0, worry=1, shake=.6, wavy=1)}),
    dict(who=R, v="a9_15", gain=0.34, shot="two", jp="ぎゃあああ！！ 幽霊《ゆうれい》だ！！", mm="အားးး!! သရဲပဲ!!", quake=1.2, zoom=[1.05, 1.2], dark=.2,
         pos={R: 1500, M: 1650}, enter={R: (350, 1.0, 1.1), M: (730, 1.1, 1.2)},
         ex={R: dict(eye=1.35, brow=1, worry=1, shake=1, smile=0, pale=.8), M: dict(eye=1.3, brow=.8, worry=.6, smile=0, shake=.6)}),
    dict(who=D, v="a9_16", gain=0.23, shot="dad", jp="お前《まえ》ら、まだ起《お》きてるのか？", mm="မင်းတို့ နှစ်ယောက် အခုထိ မအိပ်ကြသေးဘူးလား?", sfx="boing", musicoff=3.2,
         ex={D: dict(eye=.85, brow=.5, smile=.1, shut=.2)}, post=.5),
    dict(who=M, v="a9_17", gain=0.25, shot="mio", jp="……お父《とう》さんだったんだ（笑）。", mm="……အဖေ ဖြစ်နေတာကိုး။ 😂",
         ex={M: dict(happy=1, smile=1, blush=.4, tilt=-6)}),
    dict(who=R, v="a9_18", gain=0.27, shot="rio", jp="もう無理《むり》……。今日《きょう》はここで寝《ね》る。", mm="မဖြစ်တော့ဘူး…… ဒီနေ့ ဒီမှာပဲ အိပ်တော့မယ်။",
         ex={R: dict(droop=1, eye=.75, worry=1, smile=0, wavy=1, sweat=1)}, sfx="fall"),
    dict(who=M, v="a9_19", gain=0.27, shot="mio", jp="え？ 自分《じぶん》の部屋《へや》なのに？（笑）", mm="ဟင်? ကိုယ့်အခန်းထဲမှာ ကိုယ်နေရင်းနဲ့လား? 😂", sfx="don",
         ex={M: dict(happy=1, smile=1, bounce=.5)}, post=.4),
    # outro: wave bye-bye + follow
    dict(who=R, v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who=M, v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("幽霊《ゆうれい》より怖《こわ》いもの",
         [("〜わけないじゃん", "…စရာ အကြောင်း မရှိဘူးလေ"),
          ("〜んだから", "…တာပဲလေ"),
          ("念《ねん》のため", "ကြိုတင် ကာကွယ်တဲ့ အနေနဲ့"),
          ("〜わけじゃない", "…တာတော့ မဟုတ်ဘူး"),
          ("〜てくれたら助《たす》かる", "…ပေးရင် အဆင်ပြေမယ်"),
          ("〜のに", "…လိုက်ရင် ရတာကို")])
