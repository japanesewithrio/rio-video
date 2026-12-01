import numpy as np, math, subprocess, os
from PIL import Image
F=[Image.open(f'a{i}.png') for i in range(1,5)]
N=Image.open('arm_near.png'); Fa=Image.open('arm_near.png'); import numpy as _n; _a=_n.array(Fa).astype(float); _a[...,:3]*=0.88; Fa=Image.fromarray(_a.astype('uint8'))
def hood(im):
    a=np.array(im);m=(a[...,3]>128)&(a[...,:3].min(2)>185)&((a[...,:3].max(2)-a[...,:3].min(2))<22)
    ys,xs=np.where(m); ys2=ys[ys>im.height*0.12]; 
    sel=(ys>im.height*0.12)&(ys<im.height*0.6)
    return xs[sel].mean(),ys[sel].min(), ys[sel].max()
SH=[]
for im in F:
    cx,t,b=hood(im); SH.append((cx,t+0.36*(b-t)))
print(SH)
S=0.40
def put(canvas,arm,pivot_frac,sh,ang):
    a=arm.resize((int(arm.width*S),int(arm.height*S)),Image.LANCZOS)
    px,py=pivot_frac[0]*a.width,pivot_frac[1]*a.height
    # pad so rotation about pivot
    R=int(max(a.size)*1.6); big=Image.new('RGBA',(2*R,2*R),(0,0,0,0)); big.paste(a,(int(R-px),int(R-py)))
    big=big.rotate(-ang,resample=Image.BICUBIC,center=(R,R))
    canvas.alpha_composite(big,(int(sh[0]-R),int(sh[1]-R)))
def frame(k):
    i=k%4; body=F[i]; W,H=700,640
    c=Image.new('RGBA',(W,H),(255,255,255,255))
    ox,oy=(W-body.width)//2,(H-body.height)//2+10
    th=85+40*math.cos(k*math.pi/4)
    sh=(SH[i][0]+ox,SH[i][1]+oy)
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    put(lay,Fa,(0.1,0.58),(sh[0]+4,sh[1]+2),170-th)   # far arm antiphase
    c.alpha_composite(lay)
    c.alpha_composite(body,(ox,oy))
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    put(lay,N,(0.1,0.58),sh,th)
    c.alpha_composite(lay)
    return c.convert('RGB')
os.makedirs('fr',exist_ok=True)
fr=[frame(k) for k in range(8)]
sheet=Image.new('RGB',(700*4,640*2))
for k,f in enumerate(fr): sheet.paste(f,((k%4)*700,(k//4)*640))
sheet.resize((1400,640)).save('contact.png')
for n in range(36):
    fr[n%8].save(f'fr/{n:03d}.png')
subprocess.run('ffmpeg -y -loglevel error -framerate 10 -i fr/%03d.png -pix_fmt yuv420p run_arms.mp4',shell=True)
