# Rio motion videos (Ye's 3 approved formats) - cloud kit

Vertical 1080x1920 Japanese lessons for Burmese viewers, Burmese male narration, Rio/Yui Japanese voices,
drawn on a canvas and recorded with WebCodecs. Ye approved these three formats on 2026-12-17:

| folder | format | example (motion/out) |
|---|---|---|
| `f2` | **one word, many meanings** - hook, 5 short situations (Burmese situation line, Yui/other line, Rio's reply, Burmese meaning stamp, reply again), recap wheel, 3-2-1 quiz, outro | `iidesu.mp4` 「いいです」はYESじゃない！？ |
| `f1` | **pattern chain** - stiff textbook line shown as too cold, 4 patterns one by one (each its own world), all 4 chained, Yui repeats with swapped words, polite version for teacher/boss, recap wheel, quiz, outro | `kotowari.mp4` 友達に「行けません」は冷たすぎ！ |
| `f3` | **pattern chain + story object** - like f1, but one object carries the story (battery drains, 4 chained lines charge it to 100%) | `hagemashi.mp4` 友達に「頑張ってください」は他人みたい！ |

Rotation: f2 → f1 → f3 → f2 ... (`state.json` says which one is next and lists every topic already used).

## Folder layout
`motion/kit/` holds the shared engine (`motion-02`, `motion-04`, `motion-sample`, `daily-talk` are copies of the laptop
folders the build scripts read with `../`). A new video = a new work folder **next to them**: `motion/kit/<name>/`
(copy of `f1`, `f2` or `f3`). Never edit `f1`/`f2`/`f3` themselves or the shared folders.

Files in a work folder:
- `lines.json` - `jp`: `[speaker, Japanese, hiragana]` lines in script order, `mm`: Burmese narration lines, `chain`: indexes of the jp lines that say all 4 patterns in one go (f1/f3: `[6,9]`, f2: `[]`). **Keep the same number and order of lines as the template**: the timing code uses fixed indexes.
- `scenes.js` - one drawn scene per item. Every scene must be a new world for the new topic (Ye: each scene its own world, different cut between scenes). Change texts, objects, colours, props; keep the function names and the TL fields it uses.
- `off.json` - phrase start times **inside** a narration line, seconds from that line's start (see below).
- `timing.js`, `sfx.js`, `build.js`, `prep.js` - do not change unless something breaks.

## Steps (all on GitHub Actions, workflow `motion.yml`)
1. `cp -r motion/kit/f2 motion/kit/<name>`; write `lines.json` and `scenes.js` (and texts inside scenes.js) for the new topic.
2. Push `motion/trigger.txt` = `voice <name>`. The runner records `mm` (Burmese, Achird), `rio` (Achird), `yui` (Laomedeia) with free Gemini TTS (gemini-3.8-flash-tts first; 10 requests a day per model, so never re-trigger blindly), finds the line bounds and transcribes each file: `*.heard.txt` (with timestamps) and `run.log` come back in a commit.
3. Read `*.heard.txt`: every Japanese line must be heard exactly as written (Yui female, Rio male), every Burmese line clear. A wrong line -> delete that `<kind>.wav` and record again (costs one request). If `run.log` says `ONLY n segments`, the pauses were too short: record again.
4. Set `off.json` from the mm timestamps (seconds from the start of that mm line):
   - f1: `no` = in mm[0], start of the word where the "too cold" stamp should hit (ဒါပေမဲ့); `rv` = for mm[2..5], start of the Japanese pattern inside each line; `sono` = in mm[8], start of the polite phrase; `of1`/`of2` are written by merge.js.
   - f2: `five` = in mm[0], start of "ငါးမျိုး" (5 cards pop); `q` = in mm[12] (quiz), starts of its 3 parts.
   - f3: `no` like f1, `q2` = in mm[9] (quiz), start of its 2nd part; `of1`/`of2` by merge.js.
5. Push `motion/trigger.txt` = `render <name>`: merge -> build -> render -> play check -> transcribe again. Result `motion/out/<name>.mp4`; `run.log` must end with `== exit 0`, the render line must show `"bad":[]` or only known harmless items, and the check line `"ended":true,"w":1080,"h":1920`.
6. Only then post (see the routine prompt).

## Rules from Ye (do not break)
- Burmese male narration; hiragana under every Japanese line; big Burmese title visible from the first frame, Japanese title + hiragana small under it; yellow marker only on the pattern parts.
- Spoken everyday Japanese up to N3 (mostly N5-N4), friends' talk; Burmese must sound like real spoken Burmese, not written or AI-like. Avoid Japanese words inside Burmese narration where possible (the TTS mispronounces them).
- No comment requests, no music, no repeated topics. TikTok post text: Japanese title first line, then Burmese.
- Never commit secrets or Ye's personal data.
