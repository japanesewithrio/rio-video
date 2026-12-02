"""Slim the girl's arms on girl/poses/pNN.png (in place; originals kept in girl/poses/orig/).
Arms = elongated skin regions (hands, neck, stomach excluded). Only edges that touch the
background are shaved (D px, tapered to 0 near hands), then a new outline is drawn."""
import os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
DIR = 'girl/poses'; D = float(sys.argv[1]) if len(sys.argv) > 1 else 7; T = 4.4; SMOOTH = 4.0
# per pose: indices (in label order, comps >= 200 px) of the arm regions, checked by eye
ARMS = {1: [1, 2], 2: [1, 3], 3: [4, 5], 4: [6, 7], 5: [2, 3], 6: [3, 4], 7: [2, 3], 8: [3, 4],
        9: [2, 3], 10: [3, 4], 11: [1, 2], 12: [2, 3]}
HANDTOP = {2: [0], 4: [0, 1, 2, 4], 6: [0], 12: [0]}   # hands that reach the top of the image
os.makedirs(f'{DIR}/orig', exist_ok=True)
for k in range(1, 13):
    fn = f'{DIR}/p{k:02d}.png'; org = f'{DIR}/orig/p{k:02d}.png'
    if not os.path.exists(org): shutil.copy(fn, org)
    a = np.asarray(Image.open(org)).astype(np.float32)
    H, W = a.shape[:2]
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    opq = al > 128
    dark = opq & (a[..., :3].min(2) < 110)
    fill = opq & ~dark
    skin = (al > 200) & (r > 215) & (g > 150) & (g < 225) & (b > 130) & (b < 210) & (r - b > 35)
    lab, n = ndi.label(skin)
    big = [i for i in range(1, n + 1) if (lab == i).sum() >= 200]
    arms = np.isin(lab, [big[j] for j in ARMS[k]])
    hands = skin & ~arms
    ys_, xs_ = np.where(skin)
    hands &= ~((np.arange(H)[:, None] < 40) & (abs(np.arange(W)[None] - W / 2) < 60) & ~np.isin(lab, [big[j] for j in HANDTOP.get(k, [])]))
    # give each outline pixel to its nearest fill region
    near_bg = ndi.distance_transform_edt(opq) <= 5
    halo = near_bg & (a[..., :3].min(2) > 225)          # whitish JPEG fringe outside the line
    core = skin | (fill & ~near_bg)
    flab, fn_ = ndi.label(core)
    _, (iy, ix) = ndi.distance_transform_edt(~core, return_indices=True)
    owner = flab[iy, ix]
    armlab = np.unique(flab[arms]); armlab = armlab[armlab > 0]
    region = (np.isin(owner, armlab) & (al > 0)) | arms
    # distance to background (bottom edge = crop line, counts as body)
    bgm = ~opq; bgm[-3:] = False
    dbg = ndi.gaussian_filter(ndi.distance_transform_edt(~bgm), 2.5)  # smooth: no wobbly new edge
    dh = ndi.distance_transform_edt(~hands) if hands.any() else np.full((H, W), 1e9)
    Dmap = D * np.clip((dh - 4) / 22, 0, 1)   # short taper: forearms get slimmer too
    sel = region & (Dmap > 0.3)
    cut = sel & (dbg - Dmap < 0)
    keep0 = opq & ~cut
    # smooth the new outline: blur the kept shape and re-threshold (only inside the arm area)
    ks = ndi.gaussian_filter(keep0.astype(np.float32), SMOOTH) > 0.5
    zone = ndi.binary_dilation(sel, iterations=3)
    keep = np.where(zone, ks & (opq | keep0), keep0)
    f = ndi.distance_transform_edt(keep) - ndi.distance_transform_edt(~keep) + 0.5   # signed, >0 inside
    out = a.copy()
    newal = np.clip(f, 0, 1) * 255
    out[..., 3] = np.where(zone, np.minimum(al, newal), al)
    # flat skin inside the arms: remove elbow creases / shading marks (keep real dark lines)
    skin_col = np.median(a[arms][:, :3], axis=0)
    inside = keep & np.isin(owner, armlab) & (f > T + 1) & ndi.binary_dilation(arms, iterations=3)
    diff = np.abs(a[..., :3] - skin_col).max(2)
    marks = inside & ~dark & (diff > 14)
    dl, dn = ndi.label(dark & inside)                      # short dark strokes = creases
    for j, sl_ in enumerate(ndi.find_objects(dl), 1):
        if sl_ is not None and (dl[sl_] == j).sum() < 160: marks |= dl == j
    longdark = dark & ~marks
    marks = ndi.binary_dilation(marks, iterations=1) & inside & ~ndi.binary_dilation(longdark, iterations=3)
    out[marks, :3] = skin_col
    # new outline: band of width T inside the new edge (only where we shaved)
    line = np.array([77, 45, 50], np.float32)
    wline = np.clip(T + 0.5 - f, 0, 1)[..., None]
    shaved = zone & ndi.binary_dilation(cut, iterations=int(T) + 6) & (f > -0.5)
    out[..., :3] = np.where(shaved[..., None], out[..., :3] * (1 - wline) + line * wline, out[..., :3])
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(fn)
    print(k, 'arms px', int(arms.sum()), 'hands', int(hands.sum()))
