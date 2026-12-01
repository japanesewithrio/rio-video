import math
from PIL import Image
S=0.5; AS=0.55; HS=0.46; LY=0.85
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'front3')+'/'
HANDS=['palm','relax','point_up','point_fwd','thumb','ok','peace','fist_back']
# cuff bottom centre of each hand (x), measured near bottom row
HX={'palm':188.5,'relax':152.0,'point_up':103.0,'point_fwd':106.0,'thumb':83.0,'ok':119.5,'peace':105.5,'fist_back':116.0}
names=['head','torso','ua_a','ua_b','fa_a','fa_b','cap','leg_a','leg_b','shoe_a','shoe_b']+['e%d'%i for i in range(6)]+HANDS
P={n:Image.open(D+n+'.png').convert('RGBA') for n in names}
Ps={k:v.resize((int(v.width*S),int(v.height*S)),Image.LANCZOS) for k,v in P.items()}
PIV={'head':(197.5,395),'torso':(250,607),'ua_a':(96.5,48),'ua_b':(108,48),'fa_a':(83,24),'fa_b':(72.5,24),'cap':(73,73),
     'leg_a':(97,26),'leg_b':(75,26),'shoe_a':(87,14),'shoe_b':(87,14)}
for h in HANDS: PIV[h]=(HX[h],P[h].height-6)
for i,cx in enumerate([208,208,208.5,208,209.5,209]): PIV['e%d'%i]=(cx,395)
HSM={'palm':1.3}
EL={'ua_a':(107.5,500),'ua_b':(92,500)}   # elbow point in upper-arm local coords
FA_LEN=500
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
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def pose(c,t,gx,gy,head='head',sway=1.0,talk_bob=0.0,larm=None,rarm=None,extra_ta=0.0,head_tilt=0.0,bounce=0.0):
    """larm/rarm = (upper_angle, fore_angle, hand_name, hand_extra_deg) ; angles: 0=down, + = tip to viewer's right"""
    tw=2*math.pi*t
    LL=(589-30)*S*LY*0.98
    hip=(gx+3*math.sin(tw)*sway, gy-LL-14*S+46*S+1.5*math.sin(2*tw)*sway-bounce)
    ta=1.2*math.sin(tw+.4)*sway+extra_ta; br=1+0.012*math.sin(2*tw)
    for key,sk,dx in (('leg_a','shoe_a',-92),('leg_b','shoe_b',92)):
        top=(hip[0]+dx*S,hip[1]-46*S)
        ext=24*S; put(c,key,(top[0],top[1]-ext),0,sy=LY*(LL+ext)/LL); put(c,sk,(top[0],top[1]+LL),0)
    def tp(x,y):
        v=((x-250)*S,(y-607)*S*br); return add(hip,rotv(v,ta))
    def arm(side,spec):
        sx_=102 if side=="l" else 398
        sh=tp(sx_,172)
        if spec is None:
            a=(-6 if side=='l' else 6)+2.0*math.sin(tw+(1 if side=='l' else 2.3))*sway
            f=a*0.7; hand='fist_back'; hx=0
        else:
            a,f=spec[0],spec[1]; hand=spec[2] if len(spec)>2 else 'fist_back'; hx=spec[3] if len(spec)>3 else 0
        ua='ua_a' if side=='l' else 'ua_b'; fa='fa_a' if side=='l' else 'fa_b'
        ex,ey=EL[ua]; px,py=PIV[ua]
        el=add(sh,rotv(((ex-px)*S*AS,(ey-py)*S*AS),a))
        wr=add(el,rotv((0,(FA_LEN-24-30)*S*AS),f))
        return sh,el,wr,ua,fa,a,f,hand,hx
    arms=[arm('l',larm),arm('r',rarm)]
    for sh,el,wr,ua,fa,a,f,hand,hx in arms:
        put(c,fa,el,f,sx=AS,sy=AS)
        put(c,hand,wr,f+180+hx,sx=HS*HSM.get(hand,1),sy=HS*HSM.get(hand,1))
    for sh,el,wr,ua,fa,a,f,hand,hx in arms:
        if abs(a)>60: put(c,ua,sh,a,sx=AS,sy=AS)
    put(c,'torso',hip,ta,sy=br)
    for sh,el,wr,ua,fa,a,f,hand,hx in arms:
        if abs(a)<=60: put(c,ua,sh,a,sx=AS,sy=AS)
    hp=tp(250,88); hp=(hp[0],hp[1]+(2.5*math.sin(2*tw-0.8)+talk_bob)*sway)
    put(c,head,hp,-ta*0.5+1.8*math.sin(tw-0.3)*sway+head_tilt)
if __name__=='__main__':
    def mk(**k):
        c=Image.new('RGBA',(900,1000),(235,238,245,255)); pose(c,0.2,450,860,**k); return c.convert('RGB')
    ims=[mk(), mk(head='e0',rarm=(125,170,'palm',0)), mk(head='e1',larm=(-30,-75,'point_up',0),rarm=(30,80,'point_fwd',0)), mk(head='e0',rarm=(40,95,'thumb',0),larm=(-6,-6,'peace',0))]
    s=Image.new('RGB',(900*4,1000))
    for i,m in enumerate(ims): s.paste(m,(i*900,0))
    s.crop((0,100,3600,900)).resize((1800,400)).save(D+'t.png')
