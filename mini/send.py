"""Send a finished mini video to the owner's Telegram DM (test only)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "daily"))
import daily as D  # noqa: E402
cap = ("🎬 Pattern video တိုလေး နမူနာ\n〜てもいいでしょうか = 〜လို့ ရမလား\n"
       "Rio 会話 app ထဲက pattern တစ်ခုပြီးတိုင်း ပြမယ့် video (test only)")
D.tg("sendVideo", {"chat_id": D.OWNER, "caption": cap, "supports_streaming": "true"}, {"video": open(sys.argv[1], "rb")})
print("sent to owner DM")
