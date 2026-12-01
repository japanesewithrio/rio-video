import math,sys
from PIL import Image
S=0.5
D='n3/rig/front/'
names=['head','torso','fa_l','fa_r','thigh','shin','shoe_l','shoe_r']+['e%d'%i for i in range(6)]
P={n:Image.open(D+n+'.png').convert('RGBA') for n in names}
Ps={k:v.resize((int(v.width*S),int(v.height*S)),Image.LANCZOS) for k,v in P.items()}
PIV={'head':(197.5,395),'torso':(232,455),'fa_l':(48,22),'fa_r':(68,22),'thigh':(61,22),'shin':(71,18),'shoe_l':(68,12),'shoe_r':(68,12)}
for i,cx in enumerate([208,208,208.5,208,209.5,209]): PIV['e%d'%i]=(cx,395)
def put(c,key,target,ang=0,sx=1,sy=1):
    im=Ps[key]; px,py=PIV[key]; px*=S; py*=S
    if sx!=1 or sy!=1:
        im=im.resize((max(1,int(im.width*sx)),max(1,int(im.height*sy))),Image.LANCZOS); px*=sx; py*=sy
    W,H=c.size
    l=Image.new('RGBA',(W,H),(0,0,0,0)); l.paste(im,(int(round(target[0]-px)),int(round(target[1]-py))),im)
    if ang: l=l.rotate(ang,resample=Image.BICUBIC,center=target)
    c.alpha_composite(l)
def pose(c,t,gx,gy,head='head',sway=1.0,talk_bob=0.0):
    tw=2*math.pi*t
    # legs planted: thigh 340-ish tall, shin ~ 320: total vertical
    LS=0.8
    th=313*S*LS; sh=330*S*LS
    hipy=gy-(th+sh)-10*S*LS+26*S*LS
    shift=3*math.sin(tw)*sway      # weight shift
    hip=(gx+shift,hipy+ 1.5*math.sin(2*tw)*sway)
    br=1+0.012*math.sin(2*tw)
    # torso pivot is bottom center (232,455)
    for side,dx in (('l',-62),('r',62)):
        top=(hip[0]+dx*S,hip[1]-26*S*LS)
        kn=(top[0],top[1]+th)
        an=(kn[0]-0.5,kn[1]+sh)
        put(c,'thigh',top,0,sx=LS,sy=LS)
        put(c,'shin',kn,0,sx=LS,sy=LS)
        put(c,'shoe_l' if side=='l' else 'shoe_r',an,0,sx=LS,sy=LS)
    ta=1.2*math.sin(tw+.4)*sway
    # arms behind torso: pivots at torso sleeve cuffs (42,285),(418,285)
    def tpt(x,y): 
        v=((x-232)*S,(y-455)*S*br); r=math.radians(ta)
        return (hip[0]+v[0]*math.cos(r)+v[1]*math.sin(r), hip[1]-v[0]*math.sin(r)+v[1]*math.cos(r))
    put(c,'fa_l',tpt(46,282),4+2.5*math.sin(tw+1.0)*sway)
    put(c,'fa_r',tpt(418,282),-4-2.5*math.sin(tw+2.0)*sway)
    put(c,'torso',hip,ta,sy=br)
    hp=tpt(232,92)
    hp=(hp[0],hp[1]+ (2.5*math.sin(2*tw-0.8)+talk_bob)*sway)
    put(c,head if head!='head' else 'head',hp,-ta*0.5+1.8*math.sin(tw-0.3)*sway)
if __name__=='__main__':
    c=Image.new('RGBA',(700,1000),(235,238,245,255))
    pose(c,0.2,350,880); c.convert('RGB').save(D+'front_test.png')
