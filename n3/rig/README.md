# Rio cut-out rig (side view)

Parts: `rio/*.png` (head, chest, hem, pelvis, uparm, forearm, thigh, shin, shoe) + expression heads `rio/e_*.png`
(smile, happy, surprise, worried, laugh, talk1, talk2, sad). All pivots in `rig3.py` (PIV).
Code: `rig4.py` -> `pose(canvas, phase, x, ground_y, mode, head=..., near_arm=..., lean_extra=...)`
Modes: run (8 poses, held 2/1 frames at 30fps), walk, idle, sit. Wave/bow via near_arm / lean_extra.
Arms: AS=0.78 (length scale), fist x1.2. Approved clips in `ref/` and `run_approved.mp4`.
TODO assets from ChatGPT: Mio parts sheet, Rio front-view parts sheet.
