import math
from PIL import Image, ImageDraw
from rig3 import put,rot,add,down,key,LEN,S,sstep
AS=0.88   # arm length/size scale (shorter arms)
def wkey(p):
    tw=2*math.pi*p
    th=24*math.sin(tw)
    flex=6+46*max(0,math.cos(tw))**1.6
    return th, th-flex
def ikey(p):  # idle: feet planted
    return (4,2) if p==0 else (-5,-3)
def pose(canvas,ph,gx,gy,mode='run',head_extra=0.0,arm_raise=0.0,head='head',near_arm=None,lean_extra=0.0):
    tw=2*math.pi*ph
    if mode=='run':
        lean=4.5+2.0*math.cos(2*tw)+3.0*math.sin(tw); kf=key; ths=.95
        lf=lambda p:key(p)
    elif mode=='walk':
        lean=2.0+1.2*math.cos(2*tw)+1.5*math.sin(tw); lf=wkey; ths=1
    elif mode=='sit':
        lean=1.0+0.5*math.sin(tw)
        lf=lambda p:(86,-2) if p%1<.5 else (80,6)
    else:
        lean=1.0+0.6*math.sin(tw); 
        lf=lambda p:ikey(0 if p%1<.5 else 1)
    lean+=lean_extra
    def leg(p):
        th,sh=lf(p); th*=(.95 if mode=='run' else 1)
        k=down(th,LEN['thigh']); f=add(k,down(sh,LEN['shin']))
        return th,sh,k,f
    L1=leg(ph); L2=leg(ph+.5)
    ext=max(L1[3][1],L2[3][1])
    hip=(gx,gy-ext-int(60*S))
    if mode=='run':
        u=((ph-.06)*2)%1; hop=4*u*(1-u); hip=(hip[0],hip[1]+9-20*hop)
        pel=lean*0.55+3.2*math.sin(tw); up=lean-1.0-3.6*math.sin(tw+.15)+1.2*math.cos(2*tw)
        sy=0.94+0.10*hop; hem_k=9
    elif mode=='walk':
        hop=0.5+0.5*math.cos(2*tw*2+math.pi); 
        hip=(hip[0],hip[1]+ (0))
        pel=lean*.5+2.0*math.sin(tw); up=lean-2.0*math.sin(tw+.1)
        sy=0.985+0.03*hop; hem_k=4
    elif mode in('idle','sit'):
        br=math.sin(tw)
        hip=(hip[0],hip[1]+2*br)
        pel=0.5*math.sin(tw+.3); up=lean+0.8*math.sin(tw+.5)
        sy=1+0.012*br; hem_k=2.5
    sx=1/math.sqrt(sy)
    W=add(hip,rot((0,(455-764)*S),pel))
    def tpt(x,y): return add(W,rot(((x-267)*S,(y-455)*S),up))
    sh_pt=tpt(210,175); head_pt=tpt(277,44)
    if mode=='run':
        ul=(4.5-1.0)-3.6*math.sin(tw+.15-.6)           # chest angle seen ~0.1 cycle ago (follow-through)
        ul0=0.5*ul
        hl=((ph-.06-.10)*2)%1; hop_l=4*hl*(1-hl)       # head lags body: sinks later, rises later
        head_pt=(head_pt[0]+3.0*math.cos(tw-0.4),head_pt[1]+9*(0.5-hop_l)+2.0*math.sin(2*(tw-1.1)))
        head_a=ul0+4.5*math.sin(2*(tw-0.75))-3.0*math.sin(tw-0.5)+1.5
    else:
        head_pt=(head_pt[0],head_pt[1]+1.5*math.sin(2*(tw-1.1)))
        head_a=up*.35+1.5*math.sin(tw)+1.8*math.sin(2*(tw-.9))
    def draw_leg(L,far):
        th,sh,k,f=L; kn=add(hip,k); an=add(hip,f)
        put(canvas,'shin',kn,sh,far)
        sa=(sh*0.4+17*sstep((sh+55)/50)) if mode=='run' else (sh*0.25+ (6 if mode=='walk' else 0))
        put(canvas,'shoe',an,sa,far); put(canvas,'thigh',hip,th,far)
    def arm_ang(p):
        if mode=='run': return -key(p)[0]*1.15+6
        if mode=='walk': return -wkey(p)[0]*0.75+3
        return (40 if mode=='sit' else 3)+2*math.sin(2*math.pi*p+.8)+arm_raise
    def draw_arm(p,far):
        lagt=.14 if mode=='run' else .07
        a=arm_ang(p); al=arm_ang(p-lagt)
        spt=(sh_pt[0],sh_pt[1]+(2.5*math.sin(2*(tw+(p-ph)*2*math.pi)-0.5) if mode=='run' else 0))
        el=add(spt,down(a,590*S*AS))
        if mode=='run': fa=al+62+0.75*max(al,-20)+8*math.sin(2*math.pi*p+0.9)
        elif mode=='walk': fa=al+18+0.6*max(al,0)
        elif mode=='sit': fa=al+55
        else: fa=al+14
        if near_arm and not far: a,fa=near_arm
        el=add(spt,down(a,590*S*AS))
        put(canvas,'forearm',el,fa,far,sx=AS,sy=AS); put(canvas,'uparm',spt,a,far,sx=AS,sy=AS)
    draw_arm(ph,True); draw_leg(L2,True)
    put(canvas,head,head_pt,head_a+head_extra)
    put(canvas,'pelvis',hip,pel)
    hem_ang=up+hem_k*math.sin(tw-1.0)+0.35*hem_k*math.cos(2*tw)
    put(canvas,'chest',W,up,sx=sx,sy=sy); put(canvas,'hem',tpt(267,445),hem_ang,sx=sx,sy=sy)
    draw_leg(L1,False); draw_arm(ph+.5,False)
def clip(mode,N,speed,name,hold=2):
    import shutil,os
    d='/tmp/rig2/c_%s'%mode; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    for i in range(N):
        c=Image.new('RGBA',(840,1240),(235,238,245,255)); dr=ImageDraw.Draw(c)
        dr.rectangle((0,1140,840,1240),fill=(150,150,150,255))
        for m in range(-2,12):
            x=(m*200-(i/N)*speed)%1800-100; dr.rectangle((x,1170,x+90,1180),fill=(200,200,200,255))
        pose(c,i/N,400,1140,mode); c.convert('RGB').resize((420,620),Image.LANCZOS).save(d+'/p%02d.png'%i)
    k=0
    for r in range(6 if mode!='idle' else 2):
        for i in range(N):
            for h in range(hold): shutil.copy(d+'/p%02d.png'%i,d+'/%03d.png'%k); k+=1
    os.system('ffmpeg -y -loglevel error -framerate 30 -i %s/%%03d.png -pix_fmt yuv420p /tmp/rig2/%s.mp4'%(d,name))
    sh=Image.new('RGB',(420*4,620*2))
    for j in range(8): sh.paste(Image.open(d+'/p%02d.png'%(j*N//8)),((j%4)*420,(j//4)*620))
    sh.save('/tmp/rig2/sheet_%s.png'%mode)
if __name__=='__main__':
    clip('walk',16,400,'walk1',hold=2)
    clip('idle',24,0,'idle1',hold=2)
