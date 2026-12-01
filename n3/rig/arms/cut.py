import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
R='/home/claude/rio-video/n3/rig/'
def cut(img, box, name, minc=200):
    a=np.array(img.convert('RGB'))[box[1]:box[3],box[0]:box[2]]
    bg=a.min(2)>228
    # fg = not bg, flood from border
    fg=~bg
    fg=ndi.binary_opening(fg,iterations=1)
    lab,n=ndi.label(ndi.binary_dilation(fg,iterations=6))
    sizes=ndi.sum(fg,lab,range(1,n+1))
    keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>minc*20])
    m=ndi.binary_fill_holes(fg&keep)
    # remove bg-connected whites inside? keep fill
    al=(m*255).astype(np.uint8)
    al=cv2.GaussianBlur(al,(3,3),0)
    out=np.dstack([a,al]); ys,xs=np.where(al>10)
    out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    Image.fromarray(out).save(name); print(name,out.shape)
run=Image.open(R+'runs/armless/run_armless_v1.jpg')
W,H=run.size
# top row A: 4 frames, label at ~ y 0.47*H
xs=[0,0.25,0.5,0.75,1.0]
for i in range(4):
    cut(run,(int(xs[i]*W),0,int(xs[i+1]*W),int(0.44*H)),f'a{i+1}.png')
arm=Image.open(R+'arms/arms_v2_chatgpt.jpg')
cut(arm,(2040,60,2576,470),'arm_near.png')
cut(arm,(2040,740,2576,1150),'arm_far.png')
cut(arm,(1040,120,1520,520),'arm3.png')
