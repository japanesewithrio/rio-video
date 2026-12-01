import math
from PIL import Image
S=0.5; AS=0.8; LY=0.85
D='n3/rig/front2/'
names=['head','torso','ua_a','ua_b','fa_a_s','fa_b_s','fa_a_h','fa_b_h','leg_a','leg_b','shoe_a','shoe_b']+['e%d'%i for i in range(6)]
P={n:Image.open(D+n+'.png').convert('RGBA') for n in names}
Ps={k:v.resize((int(v.width*S),int(v.height*S)),Image.LANCZOS) for k,v in P.items()}
PIV={'head':(197.5,395),'torso':(250,607),'ua_a':(85,78),'ua_b':(85,78),'fa_a_s':(63,30),'fa_b_s':(62,30),'fa_a_h':(66.5,7),'fa_b_h':(78,7),'leg_a':(97,26),'leg_b':(75,26),'shoe_a':(87,14),'shoe_b':(87,14)}
for i,cx in enumerate([208,208,208.5,208,209.5,209]): PIV['e%d'%i]=(cx,395)
def put(c,key,target,ang=0,sx=1,sy=1):
    im=Ps[key]; px,py=PIV[key]; px*=S; py*=S
    if sx!=1 or sy!=1:
        im=im.resize((max(1,int(im.width*sx)),max(1,int(im.height*sy))),Image.LANCZOS); px*=sx; py*=sy
    W,H=c.size
    l=Image.new('RGBA',(W,H),(0,0,0,0)); l.paste(im,(int(round(target[0]-px)),int(round(target[1]-py))),im)
    if ang: l=l.rotate(ang,resample=Image.BICUBIC,center=target)
    c.alpha_composite(l)
def rotv(v,a):
    r=math.radians(a); x,y=v
    return (x*math.cos(r)+y*math.sin(r), -x*math.sin(r)+y*math.cos(r))
def pose(c,t,gx,gy,head='head',sway=1.0,talk_bob=0.0,larm=None,rarm=None,extra_ta=0.0,head_tilt=0.0,bounce=0.0):
    """larm/rarm: (upper_angle, fore_angle_absolute) degrees. + = tip moves to viewer's right (CCW). None = idle sway"""
    tw=2*math.pi*t
    LL=(589-30)*S*LY*0.98+0
    hip=(gx+3*math.sin(tw)*sway, gy-LL-14*S+46*S+1.5*math.sin(2*tw)*sway-bounce)
    ta=1.2*math.sin(tw+.4)*sway+extra_ta; br=1+0.012*math.sin(2*tw)
    for key,sk,dx in (('leg_a','shoe_a',-92),('leg_b','shoe_b',92)):
        top=(hip[0]+dx*S,hip[1]-46*S)
        put(c,key,top,0,sy=LY)
        put(c,sk,(top[0],top[1]+LL),0)
    def tp(x,y):
        v=((x-250)*S,(y-607)*S*br)
        return add(hip,rotv(v,ta))
    # arms
    UA=(350-78)*S*AS
    def arm(side,spec):
        sx_=57 if side=='l' else 444
        sh=tp(sx_,180)
        if spec is None:
            a=(-6 if side=='l' else 6)+2.0*math.sin(tw+(1 if side=='l' else 2.3))*sway
            f=a*0.7
        else: a,f=spec[0],spec[1]
        el=add(sh,rotv((0,UA),a))
        ua='ua_a' if side=='l' else 'ua_b'; fa='fa_a' if side=='l' else 'fa_b'
        ha=f if (spec is None or len(spec)<3) else spec[2]
        return sh,el,ua,fa,a,f,ha
    arms=[arm('l',larm),arm('r',rarm)]
    # forearm first (under torso/upper arm cuff), torso, upper arms
    for sh,el,ua,fa,a,f,ha in arms:
        put(c,fa+'_s',el,f,sx=AS,sy=AS)
        wr=add(el,rotv((((66.5-63) if fa=='fa_a' else (78-62))*S*AS,(392-30)*S*AS),f))
        put(c,fa+'_h',wr,ha,sx=AS,sy=AS)
    put(c,'torso',hip,ta,sy=br)
    for sh,el,ua,fa,a,f,ha in arms: put(c,ua,sh,a,sx=AS,sy=AS)
    hp=tp(250,88); hp=(hp[0],hp[1]+(2.5*math.sin(2*tw-0.8)+talk_bob)*sway)
    put(c,head,hp,-ta*0.5+1.8*math.sin(tw-0.3)*sway+head_tilt)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
if __name__=='__main__':
    c=Image.new('RGBA',(900,1000),(235,238,245,255))
    pose(c,0.2,450,860); c.convert('RGB').save(D+'t1.png')
    c=Image.new('RGBA',(900,1000),(235,238,245,255))
    pose(c,0.2,450,860,head='e0',rarm=(125,160)); c.convert('RGB').save(D+'t2.png')
    a=Image.open(D+'t1.png'); b=Image.open(D+'t2.png')
    s=Image.new('RGB',(1800,1000)); s.paste(a,(0,0)); s.paste(b,(900,0)); s.save(D+'t12.png')
