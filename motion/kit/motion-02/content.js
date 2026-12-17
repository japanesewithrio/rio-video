// ---- content: edit the text here ----
const HOOK_BIG='大丈夫';
const SC=[
 {sit:'သူငယ်ချင်း လဲကျသွားတော့',q:'痛っ！',qk:'いたっ！',a:'大丈夫？',ak:'だいじょうぶ？',m:'အဆင်ပြေရဲ့လား?',n:'၁',c:['#7a1fd0','#ff3fc4']},
 {sit:'ဆိုင်မှာ အိတ်ယူမလား မေးရင်',q:'袋、いりますか？',qk:'ふくろ、いりますか？',a:'大丈夫です',ak:'だいじょうぶです',m:'မလိုပါဘူး',n:'၂',c:['#2b35d8','#2fc6ff']},
 {sit:'မနက်ဖြန် လာနိုင်လား မေးရင်',q:'明日、来れる？',qk:'あした、これる？',a:'大丈夫！',ak:'だいじょうぶ！',m:'ရတယ်၊ လာနိုင်တယ်',n:'၃',c:['#c22a6a','#ff9a3d']}];
const REC=[['大丈夫？','စိတ်ပူလို့ မေးတာ'],['大丈夫です','ယဉ်ယဉ်လေး ငြင်းတာ'],['大丈夫！','ရတယ်လို့ ဖြေတာ']];
const S=[5.7,12.6,19.5],R=26.4,O=31.4;
// one timing table for picture AND sound
const HK=[['အမြဲတမ်း “ရတယ်” လို့ပဲ',1060,76,'white',1.2,.1,'tick'],['ထင်နေလား?',1225,130,'pink',2.3,.14,'pop'],['အဓိပ္ပာယ် ၃ မျိုး ရှိတယ်',1390,64,'soft',3.65,.08,'tick']];
const SLAM=i=>.15+i*.28,T={sit:.3,q:1.8,a:3.5,m:4.5};
function T_(t,s,cx,y,size,font,st,gap,style,max){x.font=F(size,font);const w=x.measureText(s).width;if(w>max)size=Math.floor(size*max/w);words(t,s,cx,y,size,font,st,gap,style);}
function burst(t,s,cx,cy,col){const p=P(t,s,.8);if(p<=0||p>=1)return;const e=out(p);x.save();x.globalAlpha*=1-p;x.strokeStyle=col;x.lineWidth=10*(1-p)+1;x.beginPath();x.arc(cx,cy,60+e*430,0,7);x.stroke();x.fillStyle=col;
  for(let i=0;i<18;i++){const a=i*.349+.2,d=(120+e*(330+i%4*70));x.beginPath();x.arc(cx+Math.cos(a)*d,cy+Math.sin(a)*d,(5+i%3*4)*(1-p*.6),0,7);x.fill();}x.restore();}
function bubble(t,s,left,Y,jp,kana,size,fill,fg,kg){const p=P(t,s,.5);if(p<=0)return;const k=back(p),w=720,X=left?90:270;x.save();x.globalAlpha*=cl(p*3);x.translate(left?X:X+w,Y+230);x.rotate((1-k)*(left?-.16:.16));x.scale(Math.max(.01,k),Math.max(.01,k));x.translate(left?0:-w,-230);
  x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=36;x.shadowOffsetY=14;x.fillStyle=fill;x.beginPath();x.roundRect(0,0,w,230,54);x.fill();x.beginPath();if(left){x.moveTo(50,205);x.lineTo(20,275);x.lineTo(125,220);}else{x.moveTo(w-50,205);x.lineTo(w-20,275);x.lineTo(w-125,220);}x.fill();
  x.shadowColor='transparent';x.shadowBlur=0;x.shadowOffsetY=0;plain(jp,w/2,122,size,JP,fg,w-80);plain(kana,w/2,188,40,JP,kg,w-80);x.restore();}
function plain(s,cx,y,size,font,col,max){x.font=F(size,font);let w=x.measureText(s).width;if(w>max){size=Math.floor(size*max/w);x.font=F(size,font);w=x.measureText(s).width;}x.fillStyle=col;x.fillText(s,cx-w/2,y);mark(s,cx-w/2,y);}
function scene(t,i){const q=SC[i],s=S[i],u=t-s;
  const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,q.c[0]);g.addColorStop(1,'#12031f');x.save();x.globalAlpha=.62;x.fillStyle=g;x.fillRect(0,0,W,H);x.restore();
  x.save();x.translate(W/2,H/2);const z=1+u*.006;x.scale(z,z);x.translate(-W/2,-H/2);
  // huge drifting number behind everything
  x.save();x.globalAlpha=.10;x.font=F(1100,MM);x.fillStyle='#fff';x.fillText(q.n,560-u*26,1500);x.restore();
  const b=P(t,s+.1,.5);if(b>0){const k=back(b);x.save();x.translate(W/2,330);x.rotate((1-k)*-2.2);x.scale(Math.max(.01,k),Math.max(.01,k));const h=x.createLinearGradient(-80,-80,80,80);h.addColorStop(0,q.c[1]);h.addColorStop(1,q.c[0]);x.beginPath();x.arc(0,0,88,0,7);x.fillStyle=h;x.fill();x.lineWidth=6;x.strokeStyle='#fff';x.stroke();plain(q.n,0,34,96,MM,'#fff',150);x.restore();}
  T_(t,q.sit,W/2,540,66,MM,s+T.sit,.06,'white',900);
  bubble(t,s+T.q,true,640,q.q,q.qk,84,'#ffffff','#2a0a4a','#8a5bb5');
  const h=x.createLinearGradient(0,0,720,230);h.addColorStop(0,q.c[0]);h.addColorStop(1,q.c[1]);bubble(t,s+T.a,false,960,q.a,q.ak,112,h,'#fff','rgba(255,255,255,.9)');
  const p=P(t,s+T.m,.35);if(p>0){const sh=Math.max(0,1-(t-s-T.m)*4)*9;x.save();x.translate(W/2+Math.sin(t*90)*sh,1400+Math.cos(t*77)*sh);const k=1+(1-out(p))*1.3;x.scale(k,k);x.globalAlpha*=cl(p*2);
    rr(-450,-105,900,210,60,'rgba(10,0,22,.78)',q.c[1]);plain(q.m,0,30,92,MM,'#fff',800);x.restore();}
  burst(t,s+T.m,W/2,1400,q.c[1]);x.restore();}
function iris(t,s,i,f){const p=P(t,s-.25,.5);if(p>=1)return f();x.save();x.beginPath();x.arc(W/2,H/2,out(p)*1180,0,7);x.clip();f();x.restore();x.save();x.strokeStyle=i;x.lineWidth=34*(1-p);x.beginPath();x.arc(W/2,H/2,out(p)*1180,0,7);x.stroke();x.restore();}
function hook(t){const n=HOOK_BIG.length;let sh=0;for(let i=0;i<n;i++){const d=t-SLAM(i)-.16;if(d>0)sh+=Math.max(0,1-d*5)*16;}
  x.save();x.translate(W/2+Math.sin(t*95)*sh,H/2+Math.cos(t*83)*sh);const z=1+t*.012;x.scale(z,z);x.translate(-W/2,-H/2);
  [...HOOK_BIG].forEach((c,i)=>{const p=P(t,SLAM(i),.18);if(p<=0)return;const k=1+(1-p)**2*2.6;x.save();x.globalAlpha=cl(p*1.6);x.translate(W/2+(i-1)*285,760);x.scale(k,k);x.shadowColor='#ff2fd0';x.shadowBlur=50;plain(c,0,100,280,JP,'#fff',400);x.restore();});
  for(const [s,y,size,style,st,gap] of HK)T_(t,s,W/2,y,size,MM,st,gap,style,900);burst(t,HK[1][4],W/2,1180,'#ff4fd8');x.restore();}
const RG=1;
function recap(t){T_(t,'အခြေအနေကြည့်ပြီး ခွဲရမယ်',W/2,470,70,MM,R+.2,.05,'white',900);
  REC.forEach(([j,m],i)=>{const s=R+1.4+i*RG,p=P(t,s,.5);if(p<=0)return;const k=back(p),Y=600+i*270;x.save();x.globalAlpha*=cl(p*2);x.translate((1-k)*(i%2?800:-800),0);const h=x.createLinearGradient(90,0,990,0);h.addColorStop(0,SC[i].c[0]);h.addColorStop(1,SC[i].c[1]);rr(90,Y,900,220,50,h);rr(112,Y+22,400,176,36,'rgba(255,255,255,.96)');plain(j,312,Y+133,72,JP,'#2a0a4a',360);plain(m,752,Y+128,54,MM,'#fff',420);x.restore();});}
function outro(t){const p=P(t,O,.6),k=.6+.4*back(p)+(t-O)*.015;x.save();x.translate(W/2,900);x.scale(k,k);x.globalAlpha=cl(p*2);T_(t,'Learn with Rio',0,0,124,'"Segoe UI"',O+.05,.04,'white',860);
  const b=1+.08*Math.max(0,Math.sin((t-O)*7));x.save();x.translate(0,200);x.scale(b,b);words(t,'♡',0,0,150,'"Segoe UI Symbol"',O+.7,.1,'pink');x.restore();T_(t,'ဂျပန်စာ တစ်နေ့ တစ်လုံး',0,350,64,MM,O+1,.08,'soft',800);x.restore();}
function draw(t){bg(t);x.textBaseline='alphabetic';x.textAlign='left';
  const parts=[[0,hook],...S.map((s,i)=>[s,q=>scene(q,i)]),[R,recap],[O,outro]];
  let k=0;parts.forEach(([s],i)=>{if(t>=s-.25)k=i;});
  const [s,f]=parts[k];if(k&&t<s+.25)parts[k-1][1](t);
  if(k)iris(t,s,'#f3c9ff',()=>{bg(t);f(t);});else f(t);}
// layout report: screen rectangles of every text, at the moment each part is complete
let REP=null;function mark(s,x0,y){if(!REP)return;const m=x.measureText(s),M=x.getTransform(),a=M.transformPoint(new DOMPoint(x0-m.actualBoundingBoxLeft,y-m.actualBoundingBoxAscent)),b=M.transformPoint(new DOMPoint(x0+m.actualBoundingBoxRight,y+m.actualBoundingBoxDescent));REP.push([s,Math.round(a.x),Math.round(a.y),Math.round(b.x),Math.round(b.y)]);}
function layout(){const bad=[],all=[];for(const t of [S[0]-.4,...S.map(s=>s+6.5),O-.4,DUR-.1]){REP=[];draw(t);REP.forEach((r,i)=>{all.push([+t.toFixed(1),...r]);if(r[1]<50||r[3]>W-50||r[2]<180||r[4]>H-380)bad.push(['edge',...r]);REP.slice(0,i).forEach(q=>{if(r[1]<q[3]&&q[1]<r[3]&&r[2]<q[4]&&q[2]<r[4])bad.push(['overlap',r[0],q[0]]);});});}REP=null;return{bad,all};}
const {VB,NB}=__VB__;// [start,end] of each spoken line inside voice.wav
const VOICE=[[...NB[0],1.1],...S.flatMap((s,i)=>[[...NB[1+i*2],s+.4],[...NB[2+i*2],s+T.m+.25]]),[...NB[7],R+.3],...S.flatMap((s,i)=>[[...VB[i*2],s+T.q+.1],[...VB[i*2+1],s+T.a+.1]]),...REC.map((_,i)=>[...VB[i*2+1],R+1.55+i*RG])];
