"""Puppet EP.8 — ダイエットするって言ったよね？ (Ye's script). Cafe -> konbini -> way home. AivisSpeech にせ / コハク."""
OUT = "puppet_ep8.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8),
      "scenes": {"kb": "kb_bg_in.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
HOOK = "ဝိတ်ချမယ်ဆိုတာ<br>မင်းပဲ ပြောခဲ့တာ မဟုတ်လား 😂"
R, M = "rio", "mio"
EP = [
    # SCENE 01 — 朝、カフェ
    dict(who=R, v="a8_01", gain=0.38, shot="two", jp="よし！ 今日《きょう》から本気《ほんき》でダイエットする！", mm="ကဲ! ဒီနေ့ကစပြီး တကယ် ဝိတ်ချတော့မယ်!",
         ex={R: dict(eye=1.1, brow=.6, smile=.8, spark=1, look=.6), M: dict(look=-.6, smile=.4)}, pose={R: "belly"}),
    dict(who=M, v="a8_02", gain=0.24, shot="mio", jp="えっ、昨日《きのう》も同《おな》じこと[言《い》ってなかった]？", mm="ဟင်… မနေ့ကလည်း ဒီစကားပဲ ပြောနေတာ မဟုတ်ဘူးလား?",
         ex={M: dict(eye=1.15, brow=.8, smile=.2, tilt=6)}),
    dict(who=R, v="a8_03", gain=0.31, shot="rio", jp="昨日《きのう》の俺《おれ》と今日《きょう》の俺《おれ》は、別人《べつじん》だから。", mm="မနေ့က ငါနဲ့ ဒီနေ့ ငါက လူမတူဘူးလေ။ 😎",
         ex={R: dict(shut=1, smile=.9, brow=.4, nod=4)}, pose={R: "point_self"}, post=.3),
    dict(who=M, v="a8_04", gain=0.25, shot="two", jp="いや、同《おな》じ人《ひと》だよ（笑）。", mm="မဟုတ်ဘူး၊ လူတစ်ယောက်တည်းပါပဲဟာ။ 😂", sfx="don",
         ex={M: dict(happy=1, smile=1, bounce=.6, look=-.6), R: dict(look=.6, smile=.3, sweat=1)}, pose={M: "point"}, post=.4),
    # SCENE 02 — コンビニ
    dict(who=M, v="a8_05", gain=0.27, shot="two", bg="kb", jp="ちょっと待《ま》って。それ、ダイエットなの？", mm="နေဦး။ အဲဒါက ဝိတ်ချနေတာလား?", sfx="don", zoom=[1.0, 1.06],
         ex={M: dict(eye=1.2, brow=.9, smile=0, look=-.6), R: dict(smile=1, happy=1, look=.6)}, pose={R: "haul"}),
    dict(who=R, v="a8_06", gain=0.33, shot="two", bg="kb", jp="もちろん！ これ、全部《ぜんぶ》サラダと一緒《いっしょ》に食《た》べる[から]。", mm="ဒါပေါ့! ဒါတွေ အားလုံးကို Salad နဲ့ တွဲစားမှာလေ။",
         ex={R: dict(smile=1, eye=1.05, nod=5, look=.6), M: dict(look=-.6, worry=.5, brow=.5, smile=0)}, pose={R: "haul"}),
    dict(who=M, v="a8_07", gain=0.27, shot="mio", bg="kb", jp="サラダは一個《いっこ》だけ[じゃん]！", mm="Salad က တစ်ထုပ်တည်းပဲလေ!",
         ex={M: dict(brow=1, eye=1.1, smile=0, shake=.3)}, pose={M: "point"}),
    dict(who=R, v="a8_08", gain=0.38, shot="rio", bg="kb", jp="大丈夫《だいじょうぶ》。サラダが俺《おれ》を見守《みまも》ってくれるから。", mm="ရပါတယ်။ Salad က ငါ့ကို စောင့်ကြည့်ပေးနေမှာလေ။ 🥗✨",
         ex={R: dict(shut=1, smile=.8, spark=1, tilt=-4)}, pose={R: "haul"}, post=.3),
    dict(who=M, v="a8_09", gain=0.31, shot="two", bg="kb", jp="サラダに責任《せきにん》押《お》しつけないで（笑）。", mm="Salad ပေါ် တာဝန်ပုံမချနဲ့လေ။ 😂", sfx="don",
         ex={M: dict(happy=1, smile=1, bounce=.5, look=-.6), R: dict(look=.6, smile=.6)}, pose={R: "haul"}, post=.4),
    # SCENE 03 — 帰り道
    dict(who=M, v="a8_10", gain=0.26, shot="two", bg="st", jp="ねえ、[結局《けっきょく》]ダイエットは？", mm="ဟဲ့… နောက်ဆုံးတော့ ဝိတ်ချတာကရော?",
         ex={M: dict(look=-.6, brow=.5, smile=.3, tilt=5), R: dict(look=.6, happy=.8, smile=1)}, pose={R: "chicken"}),
    dict(who=R, v="a8_11", gain=0.24, shot="two", bg="st", jp="今日《きょう》は準備期間《じゅんびきかん》。", mm="ဒီနေ့က ပြင်ဆင်ရေးကာလလေ။",
         ex={R: dict(shut=.8, smile=.8, look=.6), M: dict(look=-.6, eye=.85, smile=0, brow=.3)}, pose={R: "chicken"}),
    dict(who=M, v="a8_12", gain=0.34, shot="mio", bg="st", jp="じゃあ、いつから始《はじ》めるの？", mm="ဒါဆို ဘယ်တော့ စမှာလဲ?",
         ex={M: dict(eye=.9, brow=.5, smile=.2)}),
    dict(who=R, v="a8_13", gain=0.30, shot="rio", bg="st", jp="明日《あした》から！", mm="မနက်ဖြန်ကစပြီး!", sfx="twinkle",
         ex={R: dict(smile=1, eye=1.15, spark=1)}, pose={R: "thumb"}),
    dict(who=M, v="a8_14", gain=0.23, shot="mio", bg="st", jp="その明日《あした》、何回目《なんかいめ》？（笑）", mm="အဲဒီ မနက်ဖြန်က ဘယ်နှစ်ခါမြောက် မနက်ဖြန်လဲ? 😂",
         ex={M: dict(smile=.9, shut=.5, tilt=-7, blush=.3)}, post=.3),
    dict(shot="rio", bg="st", dur=2.2, jp="……", mm="(…တိတ်သွားပြီး ကြက်ကြော်ကို ဖြည်းဖြည်းချင်း ဝှက်လိုက်တယ် 🍗)", sfx="fall",
         ex={R: dict(eye=.85, sweat=1, look=-.7, smile=0, worry=.6, wavy=1)}, pose={R: "hide"}),
    # SCENE 04 — Ending Punchline
    dict(who=R, v="a8_15", gain=0.43, shot="two", bg="st", jp="まあ、人生《じんせい》は長《なが》いからさ。焦《あせ》ら[なくてもいい]じゃん。", mm="ဘဝက ရှည်သေးတာပဲလေ။ အလျင်လိုစရာ မလိုပါဘူး။",
         ex={R: dict(shut=1, smile=.9, look=.6, tilt=-3), M: dict(look=-.6, eye=.85, smile=.1)}),
    dict(who=M, v="a8_16", gain=0.28, shot="mio", bg="st", jp="その考《かんが》え方《かた》だけは、一流《いちりゅう》だね。", mm="အဲဒီလို တွေးတတ်တာကတော့ တကယ့် အဆင့်မြင့်ပဲနော်။",
         ex={M: dict(eye=.9, smile=.6, brow=.2)}),
    dict(who=R, v="a8_17", gain=0.27, shot="rio", bg="st", jp="え？ 褒《ほ》めてる？", mm="ဟင်? ချီးကျူးနေတာလား?",
         ex={R: dict(eye=1.2, smile=.9, blush=.7, spark=1)}, post=.4),
    dict(who=M, v="a8_18", gain=0.31, shot="mio", bg="st", jp="うん。ダイエット以外《いがい》はね。", mm="အင်း။ ဝိတ်ချတာကလွဲလို့ပေါ့။ 😂", sfx="don",
         ex={M: dict(happy=1, smile=1, tilt=-6)}, post=.5),
    dict(who=R, v="a8_19", gain=0.32, shot="rio", bg="st", jp="……明日《あした》から頑張《がんば》ります。", mm="……မနက်ဖြန်ကစပြီး ကြိုးစားပါမယ်။", sfx="fall",
         ex={R: dict(look=0, droop=1, eye=.8, worry=1, smile=0, wavy=1, sweat=1)}, post=.6),
    dict(shot="two_up", bg="st", dur=2.4, mm="", ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)},
         pose={R: "wave", M: "wave"}),
]
RECAP = ("ダイエットするって言《い》ったよね？",
         [("〜って言《い》ってなかった？", "အဲဒီလို ပြောခဲ့တာ မဟုတ်ဘူးလား?"),
          ("〜じゃん", "…တာပဲလေ"),
          ("〜から", "…လို့ / …ကြောင့်"),
          ("結局《けっきょく》", "နောက်ဆုံးတော့"),
          ("〜なくてもいい", "…စရာ မလိုဘူး")])
