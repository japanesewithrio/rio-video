import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
src=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
K=float(sys.argv[3]) if len(sys.argv)>3 else 0.15
mn=src.min(2); H,W=mn.shape
lab,_=ndi.label(mn>232)
border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
bg=np.isin(lab,list(border))
shirt=(src.min(2)>225)&~bg
sl,n=ndi.label(shirt)
sz=ndi.sum(shirt,sl,range(1,n+1))
groups={}
for i,s_ in enumerate(sz):
    if s_<4000: continue
    ys,xs=np.where(sl==i+1)
    key=(int(xs.mean()//(W/4)),int(ys.mean()//(H/3)))
    groups.setdefault(key,[]).append(i+1)
print(len(groups))
tops=list(groups.values())
out=src.copy()
info=[]
meas=[]
for i in tops:
    ys,xs=np.where(np.isin(sl,i)); meas.append((xs.mean(),ys.min(),ys.max()))
rowbot={}
for cx,t,b in meas: r=int(t//(H/3)); rowbot[r]=max(rowbot.get(r,0),b)
for cx,y_top,y_bot in meas:
    y_bot=rowbot[int(y_top//(H/3))]
    ua=y_top+(y_bot-y_top)*0.70     # under bust
    wst=y_bot+25                    # waist / navel
    bot=y_bot+150
    x0=max(0,int(cx-330)); x1=min(W,int(cx+330))
    info.append((int(cx),y_top,y_bot))
    for y in range(int(ua),min(H,int(bot)+60)):
        if y<wst: w=(y-ua)/(wst-ua)
        elif y<bot: w=1-0.7*(y-wst)/(bot-wst)
        else: w=0.3
        w=0.5-0.5*np.cos(np.pi*min(max(w,0),1)) if y<wst else w
        s=1-K*w
        xd=np.arange(x0,x1); xs_=cx+(xd-cx)/s
        for c in range(3):
            out[y,x0:x1,c]=np.interp(xs_,np.arange(W),src[y,:,c])
Image.fromarray(out.clip(0,255).astype(np.uint8)).save(sys.argv[2],quality=95)
print(info)
