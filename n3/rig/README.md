# Rio cut-out rig (side view)

Parts: `rio/*.png` (head, chest, hem, pelvis, uparm, forearm, thigh, shin, shoe) + expression heads `rio/e_*.png`
(smile, happy, surprise, worried, laugh, talk1, talk2, sad). All pivots in `rig3.py` (PIV).
Code: `rig4.py` -> `pose(canvas, phase, x, ground_y, mode, head=..., near_arm=..., lean_extra=...)`
Modes: run (8 poses, held 2/1 frames at 30fps), walk, idle, sit. Wave/bow via near_arm / lean_extra.
Arms: AS=0.78 (length scale), fist x1.2. Approved clips in `ref/` and `run_approved.mp4`.
TODO assets from ChatGPT: Mio parts sheet, Rio front-view parts sheet.

## front3 / wave_art (Dec 2)
- front3.py: front-view rig v3 (sockets removed, shoulder pivots at torso edge, raised-arm upper arm drawn behind torso, palm x1.3). Parts in front3/.
- wave_art/: ChatGPT upper-body wave sheet (user-preferred style, slightly 3/4). piece.png = forearm+hand (pivot ~(112,592) in p1.png), base.png = body without it. Demo: ref/wave_new.mp4.

## poses/ and hands/ (Dec 2, ChatGPT sheets)
- poses/p01..p12: headless upper bodies (relaxed, wave, point side, point up, thumb, OK, explain, welcome, hand-on-chest, stand/bow, arms crossed, chin). info.json: {idx:[neck_cx,neck_top,neck_w,bbox]} in sheet coords; chin.json: chin anchor (x,y) of exp2/smile.png. Head placement: scale 0.93, chin -> (neck_cx, neck_top+22).
- hands/: palm,cup,fist,point,thumb,ok,peace,card (IC card),phone,pen,pinch,offer.

## runs/ (Dec 2): full-body flipbooks
- runs/side/s01..s12 = side RUN cycle (12 frames @24fps), s13..s24 = WALK cycle. runs/front/f01..f04 standing/shocked/sad/thumb (waist-up), f05..f08 run toward camera (4), f09..f12 walk toward camera (4).
- Anchor: x = mean x of top 45% (head/torso); y = bottom of crop = ground.
- runs/run8/r1..r8: 8-pose run (contact/down/passing/up x2), info.json has feet height above ground; play at 12fps.

## NEW CHARACTER: glasses girl (Dec 2, Ye's ChatGPT art) — keep going from here
- Girl = black ponytail (grey tie), straight bangs, round thin glasses (refs: Ye sent a 4-head sheet: surprised / worried+sweat / crying / looking up pursed lips). Boy ref = Rio-style hoodie wave (white-grey hoodie, black undershirt, blue jeans).
- Plan = same pipeline as Rio: (1) 12 aligned expression heads (4 given + 8 new: smile, laugh, happy blush, angry, embarrassed, thinking, mouth "a", mouth "o") -> cut + align like `exp2/` ; (2) headless upper-body poses ; (3) hands ; (4) run/walk flipbook ; (5) armless torso + arm pieces. Prompts were given to Ye in Burmese chat; he runs them in ChatGPT and sends the images back.
- **Step (1) DONE (Dec 2):** `girl/exp/` = 12 heads cut from Ye's ChatGPT 4x3 sheet (`sheet.jpg`; 4-head ref = `girl/ref_4heads.jpg`). Names: smile, laugh, happy, a, o, surprise, worried, cry, angry, embarrassed, think, lookup. `<name>.png` 640x720 with neck, `<name>_c.png` neck removed, all aligned to smile by hair/glasses mask (`align.json`, IoU 0.82-0.90; glasses+nose overlap within ~2px). `chin.json` = chin-line bottom (x,y) per head (~403,581-589). Scripts: `girl/cut_exp.py` then `girl/neckless.py` (run from n3/rig). Talk = smile/a/o swap. Previews: preview.jpg, preview_c.jpg. Step (2) DONE (Dec 2): `girl/poses/p01..p12.png` (same 12 poses/order as Rio's poses/), outfit = white crop top + blue denim shorts, curvy adult (22 y.o.) figure (Ye's choice). sheet_orig.jpg = ChatGPT; sheet.jpg = waist slimmed by `girl/slim_waist.py` (row-wise horizontal squeeze K=0.20 under the bust; ChatGPT edits kept breaking poses and didn't slim arms). info.json like poses/ (neck_cx, neck_top, neck_w=48, bbox). `girl/compose.py` compose(idx, expr): head _c scaled 0.48 (head neck 100px -> body 48px), chin -> (neck_cx, neck_top+6). preview.jpg. **v2 bodies (Dec 2, current):** Ye didn't like the code-slimmed arms (wrinkly, pose 7/8 bad), so all 12 were REDRAWN by ChatGPT two at a time (`poses/redo/pAABB.jpg`; a 2-body image + style ref keeps poses AND follows the arm style; whole-sheet edits just copy the old arms). `girl/cut_redo.py` cuts them, scales each so crop-top width = 255 px, writes pNN.png + info.json (bbox origin 0,0). compose(): one head scale for all (0.47). Old v1 bodies (slim_waist/slim_arms) kept in poses/v1/. Step (3) DONE (Dec 2): `girl/hands/<name>.png` x12 (palm, cup, fist, point, thumb, ok, peace, card, phone, pen, pinch, offer; same names as Rio's hands/), bare slim forearm cut below the wrist, from one ChatGPT 4x3 sheet without reference (`girl/cut_hands.py`; OK ring + pinch gap made transparent). Saved at sheet scale: to match the v2 bodies use HAND_SCALE ~0.48 (wrist 107px -> 52px). Step (4) DONE (Dec 2): `girl/runs/` RUN = r1..r4 (4-frame cycle, loop r1-r4 at ~12fps; legs look identical so 4 frames read as a full cycle) from `sheet_run4.jpg` via `girl/cut_run4.py`; WALK = w1..w4 from `sheet.jpg` via `girl/cut_runs.py`. info.json per frame: box, ground, above, head_cx, scale (run 0.44 -> same size as walk). Place: x = GX - head_cx*s, y = GY - above*s - h. Old 8-frame run (bad squats) in runs/v1/. Prompt lesson: attaching Rio's sheet made ChatGPT edit Rio's image; attaching her own image made it copy the walk -> say 'Create a NEW image, use it ONLY for appearance' + describe each frame. Test: girl_run_test2.mp4. Next = step (5) armless torso + arm pieces.
- Ye wants Claude to REMEMBER this project state ("မှတ်ထား"): read this README at the start of any rig/puppet chat before asking him anything.

## Puppet episodes status (Dec 2)
- EP15 (12/2 20:00 JST) and EP16 (12/3) are scheduled in Make; EP17 has NO Make scenario; EP18 (konbini 「大丈夫です」) is rendered, Make scenario 8926161 (12/5 20:00 JST) exists but INACTIVE (free plan = 2 active scenarios).
