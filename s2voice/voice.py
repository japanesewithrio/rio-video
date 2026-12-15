"""One-off: Japanese voice lines for Rio story 02 (Gemini TTS, one request per line)."""
import base64, json, os, re, sys, time, wave
import requests
KEY = os.environ["GEMINI_API_KEY"]
API = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"
CHAIN = os.environ.get("CHAIN", "gemini-3.1-flash-tts-preview,gemini-3.8-flash-tts,gemini-3.8-flash-lite-tts,gemini-2.5-flash-preview-tts").split(",")
VOICE = {"rio": "Achird", "yui": "Laomedeia", "tencho": "Umbriel", "senpai": "Puck"}
WHO = {"rio": "a 20-year-old Burmese man who works part-time at a Japanese convenience store",
       "yui": "a cheerful 20-year-old Japanese woman, his co-worker and friend",
       "tencho": "a friendly Japanese store manager in his forties",
       "senpai": "a laid-back Japanese man in his mid-twenties, a senior co-worker at the store"}
lines = json.load(open(os.environ.get("LINES", "s2voice/lines.json"), encoding="utf-8"))
out = os.environ.get("OUT", "s2voice/out"); os.makedirs(out, exist_ok=True)
dead = set(); report = []
for L in lines:
    path = "%s/%s.wav" % (out, L["id"])
    if os.path.exists(path):
        continue
    text = ("Speak as %s. Natural native Japanese, normal conversation speed, %s. Say only this line:\n%s"
            % (WHO[L["who"]], L["style"], L["jp"]))
    plain = L["jp"]  # 3.8 models read English directions aloud: send only the Japanese line
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE[L["who"]]}}}}}
    ok = False
    for m in CHAIN:
        if m in dead:
            continue
        for i in range(3):
            if "3.8" in m:
                body["contents"][0]["parts"][0]["text"] = plain
            else:
                body["contents"][0]["parts"][0]["text"] = text
            r = requests.post(API % m, params={"key": KEY}, json=body, timeout=300)
            if r.status_code == 200:
                try:
                    part = [p for p in r.json()["candidates"][0]["content"]["parts"] if "inlineData" in p][0]["inlineData"]
                except Exception:
                    print(L["id"], m, "empty", r.text[:200]); time.sleep(8); continue
                pcm = base64.b64decode(part["data"])
                rate = int((re.search(r"rate=(\d+)", part.get("mimeType", "")) or [0, 24000])[1])
                if pcm[:4] == b"RIFF":  # some models return a whole WAV file
                    import io
                    iw = wave.open(io.BytesIO(pcm)); rate = iw.getframerate(); pcm = iw.readframes(iw.getnframes())
                dur = len(pcm) / 2 / rate
                kana = len(re.sub(r"[^぀-ヿ一-鿿]", "", L["kana"]))
                if not (0.07 * kana <= dur <= 0.4 * kana + 3.0):
                    print(L["id"], m, "odd length %.1f s for %d kana, retry" % (dur, kana)); time.sleep(8); continue
                with wave.open(path, "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
                print(L["id"], m, "%.2f s" % dur, flush=True); report.append("%s %s %.2f" % (L["id"], m, dur)); ok = True
                break
            print(L["id"], m, r.status_code, re.sub(r"\s+", " ", r.text)[:900], flush=True)
            if r.status_code in (400, 403, 404) or (r.status_code == 429 and ("PerDay" in r.text or "limit: 0" in r.text)):
                dead.add(m); break
            time.sleep(20 * (i + 1))
        if ok:
            break
    if not ok:
        report.append("%s FAILED" % L["id"])
    time.sleep(7)
open(out + "/report.txt", "w").write("\n".join(report) + "\n")
