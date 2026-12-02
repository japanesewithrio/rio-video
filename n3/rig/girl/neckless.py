"""Make <name>_c.png (neck removed) from aligned girl/exp/<name>.png, and chin.json."""
import json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = sys.argv[1] if len(sys.argv) > 1 else 'girl/exp'
N = ['smile','laugh','happy','a','o','surprise','worried','cry','angry','embarrassed','think','lookup']
chin = {}
for n in N:
    a = np.asarray(Image.open(f'{D}/{n}.png')).copy()
    al = a[..., 3] > 20
    dark = (a[..., :3].min(2) < 100) & al
    light = al & ~dark
    ys = np.where(al.any(1))[0]; yb = ys[-1]
    xs = np.where(al[yb - 3])[0]; sx = int(np.median(xs))
    lab, _ = ndi.label(light)
    neck = lab == lab[yb - 6, sx]
    # face skin: region just above the chin line at the same x
    col = np.where(neck[:, sx])[0]; ytop = col.min()          # top of neck fill under chin
    yy = ytop - 1
    while dark[yy, sx]: yy -= 1                               # cross the chin line
    face = lab == lab[yy, sx]
    assert not face[yb - 6, sx], n
    # every light blob (neck skin, chin shadow) under the chin within the neck's x-span
    nx = np.where(neck.any(0))[0]; x0, x1 = nx.min() - 6, nx.max() + 6
    blobs = np.zeros_like(neck)
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        if sl is None or i == lab[yy, sx]: continue
        cy = (sl[0].start + sl[0].stop) / 2; cx = (sl[1].start + sl[1].stop) / 2
        if cy > yy - 40 and x0 <= cx <= x1 and sl[1].start >= x0 - 4 and sl[1].stop <= x1 + 4:
            blobs |= lab == i
    keep = ndi.binary_fill_holes(face | (dark & ndi.binary_dilation(face, iterations=4)))
    band = np.zeros_like(neck); band[:, x0:x1 + 1] = True
    rm = (ndi.binary_dilation(blobs, iterations=7) | (band & al)) & ~keep
    rm &= np.arange(a.shape[0])[:, None] > yy - 60
    a[rm, 3] = 0
    Image.fromarray(a).save(f'{D}/{n}_c.png')
    chin[n] = [sx, int(ytop - 1)]                            # chin line bottom (x, y)
json.dump(chin, open(f'{D}/chin.json', 'w'))
print(chin)
