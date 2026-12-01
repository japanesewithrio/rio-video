import numpy as np, math
from PIL import Image, ImageEnhance
S=0.38
P={n:Image.open('n3/rig/rio/%s.png'%n).convert('RGBA') for n in ['head','torso','chest','hem','pelvis','uparm','forearm','thigh','shin','shoe']}
def sc(im): return im.resize((max(1,int(im.width*S)),max(1,int(im.height*S))),Image.LANCZOS)
for _n in ['smile','happy','surprise','worried','laugh','talk1','talk2','sad']: P['e_'+_n]=Image.open('n3/rig/rio/e_%s.png'%_n).convert('RGBA')
Ps={k:sc(v) for k,v in P.items()}
def dark(im,f):
    r,g,b,a=im.split(); 
    return Image.merge('RGBA',[c.point(lambda v:int(v*f)) for c in (r,g,b)]+[a])
Pd={k:dark(v,.72) for k,v in Ps.items()}
# pivots in local (orig px) coords
PIV={**{'e_'+_n:(378,750) for _n in ['smile','happy','surprise','worried','laugh','talk1','talk2','sad']},'hem':(267,10),'chest':(267,455),'pelvis':(267,204),'head':(378,750),'torso':(267,764),'uparm':(112,62),'forearm':(73,61),'thigh':(118,73),'shin':(132,68),'shoe':(83,55)}
def put(canvas,key,target,ang,far=False,sx=1,sy=1):
    im=(Pd if far else Ps)[key]; px,py=PIV[key]; px*=S; py*=S
    if sx!=1 or sy!=1:
        im=im.resize((max(1,int(im.width*sx)),max(1,int(im.height*sy))),Image.LANCZOS); px*=sx; py*=sy
    W,H=canvas.size
    c=Image.new('RGBA',(W,H),(0,0,0,0))
    c.paste(im,(int(round(target[0]-px)),int(round(target[1]-py))),im)
    c=c.rotate(ang,resample=Image.BICUBIC,center=target)
    canvas.alpha_composite(c)
def rot(v,a):  # rotate vector (x,y) by visual CCW angle a (deg), y down
    r=math.radians(a); x,y=v
    return (x*math.cos(r)+y*math.sin(r), -x*math.sin(r)+y*math.cos(r))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def down(a,l):  # vector of length l pointing down rotated by a (fwd +)
    r=math.radians(a); return (l*math.sin(r), l*math.cos(r))
KEYS=[(0,30,-10),(.12,12,-40),(.25,-5,-25),(.38,-32,-12),(.5,-35,-60),(.62,-8,-110),(.78,22,-85),(.9,32,-30),(1.0,30,-10)]
def key(ph):
    ph%=1; pts=KEYS[:-1]; n=len(pts)
    # periodic Catmull-Rom (uniform in index; keys roughly even-ish -> use time-warp by segment)
    import bisect
    ts=[p[0] for p in pts]+[1.0]
    k=bisect.bisect_right(ts,ph)-1; k=min(k,n-1)
    t0,t1=ts[k],ts[k+1]; u=(ph-t0)/(t1-t0)
    def cr(c):
        p0=pts[(k-1)%n][c];p1=pts[k%n][c];p2=pts[(k+1)%n][c];p3=pts[(k+2)%n][c]
        return .5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)
    return cr(1),cr(2)
LEN={'thigh':467*S,'shin':490*S}
def sstep(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def pose(canvas,ph,gx,gy,lean=4.5,flip=False):
    tw=2*math.pi*ph
    lean=lean+2.0*math.cos(2*tw)+3.0*math.sin(tw)
    def leg(p):
        th,sh=key(p); th*=.95
        k=down(th,LEN['thigh']); f=add(k,down(sh,LEN['shin']))
        return th,sh,k,f
    L1=leg(ph); L2=leg(ph+.5)
    ext=max(L1[3][1],L2[3][1])
    bob=9*(0.5+0.5*math.cos(2*(tw-0.35)))      # lowest near contact, highest in flight
    hip=(gx,gy-ext-int(60*S)-9+bob*0)           
    u=((ph-.06)*2)%1; hop=4*u*(1-u)           # gravity parabola: fast up, hang, fast down (CapCut 'ease out then ease in')
    hip=(hip[0],hip[1]+9-20*hop)
    pel=lean*0.55+3.2*math.sin(tw)
    up=lean-1.0+ -3.6*math.sin(tw+.15)+1.2*math.cos(2*tw)
    W=add(hip,rot((0,(455-764)*S),pel))
    breath=1+0.012*math.sin(2*(tw-.4))
    def tpt(x,y): return add(W,rot(((x-267)*S,(y-455)*S),up))
    sh_pt=tpt(210,175); head_pt=tpt(277,44)
    head_pt=(head_pt[0],head_pt[1]+3.5*math.sin(2*(tw-1.1)))
    def draw_leg(L,far):
        th,sh,k,f=L
        kn=add(hip,k); an=add(hip,f)
        put(canvas,'shin',kn,sh,far)
        sa=sh*0.4+17*sstep((sh+55)/50)
        put(canvas,'shoe',an,sa,far)
        put(canvas,'thigh',hip,th,far)
    def arm_ang(p):
        th,_=key(p); return -th*1.15+6
    def draw_arm(p,far):
        a=arm_ang(p); al=arm_ang(p-.07)          # forearm lags behind upper arm
        up=down(a,590*S); el=add(sh_pt,up)
        fa=al+ 62+0.75*max(al,-20)+10
        put(canvas,'forearm',el,fa,far)
        put(canvas,'uparm',sh_pt,a,far)
    draw_arm(ph,True)
    draw_leg(L2,True)
    put(canvas,'head',head_pt,up*.35+1.5*math.sin(tw)+1.8*math.sin(2*(tw-.9)))
    put(canvas,'pelvis',hip,pel)
    sy=0.94+0.10*hop; sx=1/math.sqrt(sy)
    hem_ang=up+9*math.sin(tw-1.0)+3*math.cos(2*tw)
    put(canvas,'chest',W,up,sx=sx,sy=sy)
    put(canvas,'hem',tpt(267,445),hem_ang,sx=sx,sy=sy)
    draw_leg(L1,False)
    draw_arm(ph+.5,False)
if __name__=='__main__':
    import sys
    N=24; frames=[]; import math
    for i in range(N):
        c=Image.new('RGBA',(840,1240),(235,238,245,255))
        from PIL import ImageDraw as ID; ImageDraw=ID.Draw(c)
        ImageDraw.rectangle((0,1140,840,1240),fill=(150,150,150,255))
        for m in range(-2,12): x=(m*200-(i/N)*800)%1800-100; ImageDraw.rectangle((x,1170,x+90,1180),fill=(200,200,200,255))
        pose(c,i/N,400,1140)
        c=c.convert('RGB').resize((420,620),Image.LANCZOS); c.save('n3/rig/rio/f/%03d.png'%i); frames.append(c)
    sh=Image.new('RGB',(420*6,620*2))
    for j,i in enumerate(range(0,N,2)): sh.paste(frames[i],((j%6)*420,(j//6)*620))
    sh.save('n3/rig/rio/sheet.png')
