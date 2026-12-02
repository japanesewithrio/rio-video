"""Vertical 9:16 input stills for the Wan clips (n3/i2v/in/mv_XX.jpg): puppet compositions on a vertical crop of the street.
python3 n3/rig/milo_vshots.py 0,2,3 n3/i2v/in"""
import sys, json, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import milo_ep as E
from PIL import Image, ImageFilter
ev,total=E.plan()
VW,VH=720,1280
bg=Image.open(os.path.join(E.A,E.BG)).convert('RGB'); w,h=bg.size
def vbg(cx, blur):
    cw=int(h*VW/VH); x0=max(0,min(w-cw,int(cx-cw/2)))
    return bg.crop((x0,0,x0+cw,h)).resize((VW,VH),Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
VS={'two':{E.M:(0.98,190,VH+150),E.R:(0.98*0.8,540,VH+150)},
    'rio':{E.R:(1.75*0.8,360,VH+420)},'milo':{E.M:(1.75,360,VH+460)}}
def vframe(i):
    e=ev[i]; shot=e['shot']
    b=vbg(560 if shot=='two' else 420, 3 if shot=='two' else 7).convert('RGBA')
    for who,(s,x,base) in VS[shot].items():
        st=E.state(ev,i,who)
        if st is None: continue
        pose,head,_=st
        im,anc=E.puppet(who,pose,head,s)
        b.alpha_composite(im,(int(x-anc[0]),int(base-anc[1])))
    return b.convert('RGB')
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1].split(',')]; out=sys.argv[2]
    for i in ids: vframe(i).save(f'{out}/mv_{i:02d}.jpg',quality=94)
