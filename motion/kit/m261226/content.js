const TL=__TL__,VOICE=TL.voice,O=TL.O,S=[0,0,0,0,0],IM={},KEYS=[];
const ready=Promise.all(Object.entries(__IMG__).map(([k,u])=>{const i=new Image();i.src=u;IM[k]=i;return i.decode();}));
const COL=['#ff5a3c','#1f86ff','#8a45f0','#0fa37a','#ff3f8f'];
//SHARED1
let REP=null;
function mark(s,x0,y){if(!REP||x.globalAlpha<.35)return;const m=x.measureText(s),M=x.getTransform(),l=x0-m.actualBoundingBoxLeft,r=x0+m.actualBoundingBoxRight,u=y-m.actualBoundingBoxAscent,d=y+m.actualBoundingBoxDescent;const c=[[l,u],[r,u],[l,d],[r,d]].map(([a,b])=>M.transformPoint(new DOMPoint(a,b)));REP.push([s,Math.round(Math.min(...c.map(q=>q.x))),Math.round(Math.min(...c.map(q=>q.y))),Math.round(Math.max(...c.map(q=>q.x))),Math.round(Math.max(...c.map(q=>q.y)))]);}
const rnd=n=>{const v=Math.sin(n*12.9898+4.1)*43758.5453;return v-Math.floor(v);},io=p=>p<.5?4*p**3:1-(-2*p+2)**3/2;
// is voice number n speaking right now (scene i: 0 narrator, 1 Yui, 2 Rio, 3 narrator, 4 Rio again)
const talk=(t,i,n)=>{const v=VOICE[1+i*5+n];return t>=v[2]&&t<v[2]+v[1]-v[0]-.1;};
const at=(X,Y,r,k,f)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(Math.max(.001,k),Math.max(.001,k));f();x.restore();};
function txt(s,cx,y,size,font,col,max,hl){x.font=F(size,font);let w=x.measureText(s).width;if(w>max){size=Math.floor(size*max/w);x.font=F(size,font);w=x.measureText(s).width;}x.fillStyle=col;x.fillText(s,cx-w/2,y);const ky=hl&&KEYS.find(k=>s.includes(k)),h=ky?s.indexOf(ky):-1;if(h>=0){x.fillStyle=hl;x.fillText(ky,cx-w/2+x.measureText(s.slice(0,h)).width,y);}mark(s,cx-w/2,y);}
// moving letters: each syllable enters in its own way
function kin(t,s,cx,y,size,font,st,gap,col,mode,max=900,line){x.font=F(size,font);let w=x.measureText(s).width;if(w>max){size=Math.floor(size*max/w);x.font=F(size,font);w=x.measureText(s).width;}const ps=/[က-အ]/.test(s)?syl(s):[...s];let pre='';const x0=cx-w/2;
  ps.forEach((q,i)=>{const X=x0+x.measureText(pre).width,qw=x.measureText(q).width;pre+=q;const p=P(t,st+i*gap,.42);if(p<=0)return;const e=back(p),o=out(p);x.save();x.globalAlpha*=cl(p*5);x.translate(X+qw/2,y);
    if(mode==='drop')x.translate(0,-(1-e)*260);else if(mode==='spin'){x.rotate((1-e)*2.4);x.scale(e||.01,e||.01);}else if(mode==='wave')x.translate(0,(1-o)*90+Math.sin(t*5-i*.7)*7*o);else if(mode==='side')x.translate((1-o)*(i%2?500:-500),0);else x.scale(Math.max(.01,e),Math.max(.01,e));
    if(line){x.lineJoin='round';x.lineWidth=size*.2;x.strokeStyle=line;x.strokeText(q,-qw/2,0);}x.fillStyle=col;x.fillText(q,-qw/2,0);x.restore();});
  if(t>st+ps.length*gap+.5)mark(s,x0,y);}
function face(t,who,X,Y,r,on,st){const p=P(t,st,.45);if(p<=0)return;const hop=on?Math.abs(Math.sin(t*13))*16:0;if(on)for(let i=0;i<2;i++){const q=(t*1.6+i*.5)%1;x.save();x.globalAlpha*=(1-q)*.7;x.strokeStyle='#fff';x.lineWidth=9;x.beginPath();x.arc(X,Y,r+q*60,0,7);x.stroke();x.restore();}
  at(X,Y-hop,(1-back(p))*1.5+(on?Math.sin(t*16)*.05:0),back(p),()=>{x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=24;x.beginPath();x.arc(0,0,r,0,7);x.fillStyle='#fff';x.fill();x.shadowBlur=0;x.save();x.clip();x.drawImage(IM[who],-r,-r,2*r,2*r);x.restore();x.lineWidth=9;x.strokeStyle=who==='rio'?'#8b6bff':'#ff6ad5';x.stroke();});}
// paper sticker that is slapped on with a tilt
function sticker(t,st,cx,cy,w,h,jp,kana,size,fill,fg,rot,hl,on){const p=P(t,st,.32);if(p<=0)return;const k=1+(1-out(p))*.9,j=on?1+Math.sin(t*20)*.012:1;x.save();x.globalAlpha*=cl(p*3);at(cx,cy,rot+(1-out(p))*.35,k*j,()=>{x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=30;x.shadowOffsetY=16;rr(-w/2,-h/2,w,h,34,fill);x.shadowColor='transparent';x.shadowBlur=0;x.shadowOffsetY=0;txt(jp,0,kana?6:size*.35,size,JP,fg,w-70,hl);if(kana)txt(kana,0,h/2-24,38,JP,fg,w-70);});x.restore();}
function chip(t,s,n,col,fg){const p=P(t,s+.05,.5);if(p>0)at(W/2,255,(1-back(p))*-3,back(p),()=>{x.beginPath();for(let i=0;i<24;i++){const a=i*Math.PI/12+t*.5,r=i%2?66:82;x.lineTo(Math.cos(a)*r,Math.sin(a)*r);}x.closePath();x.fillStyle=col;x.fill();txt(n,0,24,70,MM,fg,100);});}
function rays(t,cx,cy,n,col,sp){x.fillStyle=col;for(let i=0;i<n;i++){const a=i*2*Math.PI/n+t*sp;x.beginPath();x.moveTo(cx,cy);x.arc(cx,cy,1700,a,a+Math.PI/n);x.fill();}}
function stamp(t,st,s,y,fill,fg,rot,mode){const p=P(t,st,.3);if(p<=0)return;const sh=Math.max(0,1-(t-st)*4)*10;x.save();x.globalAlpha*=cl(p*3);at(W/2+Math.sin(t*90)*sh,y,rot,1+(1-out(p))*1.4,()=>{rr(-440,-95,880,190,40,fill,fg);txt(s,0,30,88,MM,fg,780);});x.restore();burst(t,st,W/2,y,fg);}
const cam=(t,ts,f)=>{let z=1;for(const a of ts)if(t>a)z+=.07*Math.exp(-(t-a)*7);at(W/2,H/2,0,z,()=>{x.translate(-W/2,-H/2);f();});};
//SHARED3
function last(t){outro(t);face(t,'rio',400,560,120,false,O+.3);face(t,'yui',680,560,120,false,O+.45);}
// a different cut between every two parts
const buf=()=>{const b=document.createElement('canvas');b.width=W;b.height=H;return b;},BA=buf(),BB=buf();
const CAP=['မေ့လာတာ ပြော','ခဏလေး ချေးပါဦး','နောက်မှ ပြန်ပေးမယ်','နောက်တစ်ခါ ငါတိုက်မယ်'];
// [word] = pattern, {word} = the part that can be swapped
const L1=[['{財布}{忘れ}[ちゃった]！','{さいふ}{わすれ}[ちゃった]！','ပိုက်ဆံအိတ် မေ့လာခဲ့ပြီ!'],['ごめん、{ちょっと}[貸して]？','ごめん、{ちょっと}[かして]？','ခဏလေး ချေးပါဦး?'],['{あとで}[返すね]！','{あとで}[かえすね]！','နောက်မှ ပြန်ပေးမယ်နော်!'],['{次は}[おごるよ]！','{つぎは}[おごるよ]！','နောက်တစ်ခါ ငါတိုက်မယ်!']];
const L2=[['{現金}{忘れ}[ちゃった]！','{げんきん}{わすれ}[ちゃった]！','ငွေသား မေ့လာခဲ့ပြီ!'],['ごめん、{千円}[貸して]？','ごめん、{せんえん}[かして]？','ငွေတစ်ထောင် ချေးပါဦး?'],['{明日}[返すね]！','{あした}[かえすね]！','မနက်ဖြန် ပြန်ပေးမယ်နော်!'],['{今度は}[おごるよ]！','{こんどは}[おごるよ]！','နောက်တစ်ခါ ငါတိုက်မယ်!']];

const spk=(t,n)=>{const v=VOICE[n];return t>=v[2]&&t<v[2]+v[1]-v[0]-.1;};
let MK=1;
function rich(s,cx,y,size,max,col,hl,sw){const parts=s.split(/(\[[^\]]*\]|\{[^}]*\})/).filter(Boolean).map(q=>q[0]==='['?[q.slice(1,-1),hl,1]:q[0]==='{'?[q.slice(1,-1),sw||col]:[q,col]),full=parts.map(q=>q[0]).join('');x.font=F(size,JP);let w=x.measureText(full).width;if(w>max){size=Math.floor(size*max/w);x.font=F(size,JP);w=x.measureText(full).width;}let pre='';for(const [q,c2,pt] of parts){const X=cx-w/2+x.measureText(pre).width,qw=x.measureText(q).width;x.fillStyle=c2;x.fillText(q,X,y);if(pt&&MK>0){x.save();x.beginPath();x.rect(X-5,y-size,(qw+10)*MK,size*1.3);x.clip();x.beginPath();x.roundRect(X-5,y-size*.9,qw+10,size*1.1,size*.16);x.fillStyle='#ffe600';x.fill();x.fillStyle='#1a1030';x.fillText(q,X,y);x.restore();}pre+=q;}mark(full,cx-w/2,y);}
// one sentence card: kanji line, hiragana line, Burmese line
function line3(t,st,Y,q,on,fill,fg,hl,sw,h=232){const p=P(t,st,.35);if(p<=0)return;x.save();x.globalAlpha*=cl(p*3);at(W/2,Y,(1-out(p))*.06,(1+(1-out(p))*.35)*(on?1.015:1),()=>{x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=28;x.shadowOffsetY=12;rr(-485,-h/2,970,h,36,fill,on?'#fff59a':undefined);x.shadowColor='transparent';x.shadowBlur=0;x.shadowOffsetY=0;const k=h/232;MK=io(P(t,st+.3,.4));rich(q[0],0,-h/2+84*k,64*k,900,fg,hl,sw);rich(q[1],0,-h/2+138*k,38*k,900,fg,hl);MK=1;txt(q[2],0,-h/2+202*k,42*k,MM,fg,900);});x.restore();}
function chain(t,rows,off,say,vi,who,y0,first,gap){rows.forEach((q,i)=>{const a=say+off[i],on=t>=a&&t<(i<3?say+off[i+1]:say+VOICE[vi][1]-VOICE[vi][0]);line3(t,first+i*.12,y0+i*(gap||196),q,on,on?COL[i]:'rgba(12,10,40,.82)','#fff',on?'#fff59a':'#ffd94a',on?'#fff':'#8fe3ff',182);});}
// squash after something lands at time a
const sqz=(t,a,k=1)=>t<a?0:k*Math.exp(-(t-a)*5)*Math.cos((t-a)*17);
function fluff(t,n,col){x.fillStyle=col;for(let i=0;i<n;i++){const u=(t*.07*(1+rnd(i))+rnd(i+9))%1,X=rnd(i+2)*W+Math.sin(t*1.3+i)*60;at(X,u*H,Math.sin(t+i)*.9,1,()=>{x.beginPath();x.ellipse(0,0,24,7,0,0,7);x.fill();});}}
function wall(c1,c2,dot){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(0,0,W,H);x.fillStyle=dot;for(let i=0;i<9;i++)for(let j=0;j<15;j++){x.beginPath();x.arc(i*135+(j%2)*67,j*135,11,0,7);x.fill();}}
// A: a stiff request lands like a rock at the supermarket register
function sA(t){const shut=io(P(t,TL.shut-.1,.4)),hit=TL.hit,sh=t>hit?Math.max(0,1-(t-hit)*2.6)*20:0;wall('#06382a','#031510','rgba(255,255,255,.05)');if(shut>0){x.save();x.globalAlpha=shut;wall('#e6fff0','#f7fffa','rgba(30,170,100,.18)');fluff(t,22,'rgba(255,255,255,.9)');x.restore();}
 if(shut<1){x.save();x.globalAlpha*=1-shut;const big=(q,y,size,col)=>{x.font=F(size,MM);const w=x.measureText(q).width;x.lineJoin='round';x.lineWidth=26;x.strokeStyle='#031510';x.strokeText(q,W/2-w/2,y);txt(q,W/2,y,size,MM,col,980);};big('စူပါမားကက်မှာ ဒီလို ပြောတာ',268,84,'#ffe14a');
  const k2=P(t,.45,.22),a=t-TL.no,pu=a>0?Math.exp(-a*5)*.14:0;if(k2>0)at(W/2,425,-.035+(a>0?Math.sin(a*40)*Math.exp(-a*6)*.05:0),1+(1-out(k2))*1.3+pu,()=>{x.globalAlpha*=cl(k2*2);rr(-455,-92,910,184,30,'#1d6fe0','#fff');txt('စာအုပ်ထဲကလိုပဲ!',0,34,116,MM,'#fff',840);});
  txt('スーパーで友達に「貸してください」は堅すぎ！',W/2,582,46,JP,'#fff',960);txt('すーぱーで ともだちに「かしてください」は かたすぎ！',W/2,630,30,JP,'#b8ffd8',940);if(a>0)burst(t,TL.no,W/2,425,'#ffe14a');
  x.save();x.translate(Math.sin(t*95)*sh,Math.cos(t*80)*sh*.6);face(t,'yui',140,790,84,spk(t,0),.9);sticker(t,1.1,625,790,760,200,'お会計、八百円だって。','おかいけい、はっぴゃくえん だって。',54,'#fff','#06382a',-.015,null,spk(t,0));
  const p=P(t,hit-.3,.3);if(p>0){const y=1135-(1-p*p)*1300;if(t>hit){x.strokeStyle='#031510';x.lineWidth=9;const g=out(P(t,hit,.35));for(let i=0;i<9;i++){const A=.25+i*.33;x.beginPath();x.moveTo(W/2+Math.cos(A)*380,1290);x.lineTo(W/2+Math.cos(A)*(380+120*g),1300+60*g*rnd(i)+20);x.lineTo(W/2+Math.cos(A)*(380+260*g),1330+120*g*rnd(i+4));x.stroke();}}
   at(W/2,y,.012,1,()=>{x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=40;rr(-450,-215,900,430,24,'#ffffff','#1a7a4a');x.shadowBlur=0;x.fillStyle='#bfe9cf';x.fillRect(-450,-215,900,50);x.fillStyle='#e0221e';x.beginPath();x.arc(0,-205,34,0,7);x.fill();
    txt('財布を忘れました。',0,-70,60,JP,'#10281c',820);txt('さいふを わすれました。',0,-28,30,JP,'#3a5a48',800);txt('貸してください。',0,76,92,JP,'#c4122f',800);txt('かしてください。',0,118,32,JP,'#3a5a48',700);txt('ပိုက်ဆံအိတ် မေ့လာလို့ ချေးပေးပါ။',0,176,38,MM,'#a0182b',800);});}
  x.save();x.filter='grayscale(1)';face(t,'rio',950,945,72,false,hit+.1);x.restore();x.restore();x.restore();
  if(t<TL.shut)kin(t,'ဒီလို ပြောနေတုန်းလား?',W/2,1475,70,MM,TL.m0,.06,'#fff','wave',900,'#031510');}
 if(shut>=1){kin(t,'Pattern ၄ ခုနဲ့',W/2,400,110,MM,TL.shut+.35,.07,'#0a7a4a','spin',900,'#fff');kin(t,'ပေါ့ပေါ့ပါးပါး ပြောမယ်!',W/2,560,96,MM,TL.shut+.9,.06,'#0a6ac4','drop',940,'#fff');const f=out(P(t,TL.shut+1.2,.7));if(f>0)for(let i=0;i<4;i++)at(W/2,1750,(i-1.5)*.2*f,1,()=>{x.globalAlpha*=cl(f*2);rr(-180,-1050,360,480,44,COL[i],'#fff');x.font=F(190,MM);const n='၁၂၃၄'[i];x.fillStyle='#fff';x.fillText(n,-x.measureText(n).width/2,-770);});}}
const ST=['မေ့လာခဲ့ပြီ!','ခဏလေး ချေးပါဦး','နောက်မှ ပြန်ပေးမယ်','နောက်တစ်ခါ ငါတိုက်မယ်'];
const headr=(t,k,c1,c2,fg,line,mode)=>{chip(t,TL.st[k].s,'၁၂၃၄'[k],c1,c2);kin(t,CAP[k],W/2,420,66,MM,TL.st[k].s+.3,.05,fg,mode,900,line);};
const on4=(t,k)=>spk(t,TL.st[k].vi)||spk(t,TL.st[k].v2);
const low=(t,k,fill,fg)=>{const q=TL.st[k];line3(t,q.say-.1,1135,L1[k],on4(t,k),'#fff','#06382a','#d4145a','#1f6fe0',270);stamp(t,q.m,ST[k],1410,fill,fg,k%2?.02:-.03);};
// 1 teal wall: a big empty wallet pops open, moths fly out, 0 yen
function s1(t){const q=TL.st[0],hit=q.say+.45;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0b7a8c');g.addColorStop(1,'#063a52');x.fillStyle=g;x.fillRect(0,0,W,H);for(let i=0;i<16;i++){const u=(t*.07*(1+rnd(i))+rnd(i+3))%1;x.fillStyle='rgba(255,255,255,.18)';x.beginPath();x.arc(rnd(i)*W,H-u*H,10+rnd(i+6)*26,0,7);x.fill();}
 x.fillStyle='#04283a';x.fillRect(0,1050,W,H);x.fillStyle='rgba(255,255,255,.06)';for(let i=0;i<8;i++)x.fillRect(i*160-(t*24)%160,1050,80,H);
 const p=back(P(t,q.s+.35,.5));if(p>0)at(W/2+60,760,sqz(t,hit,.05),p*(1+sqz(t,hit,.1)),()=>{x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=40;rr(-340,-120,680,420,46,'#b8691a','#ffd08a');x.shadowBlur=0;x.strokeStyle='#ffd08a';x.lineWidth=6;x.setLineDash([16,12]);x.beginPath();x.roundRect(-310,-92,620,364,34);x.stroke();x.setLineDash([]);
  const o=io(P(t,q.s+.9,.5));x.save();x.translate(-340,-120);x.rotate(-o*.35);rr(0,-70,680,100,36,'#8a4a10','#ffd08a');x.restore();
  rr(-250,-60,500,170,28,'#2a1408');txt('¥0',0,80,150,'"Segoe UI"','#ff6a4a',460);rr(-60,170,120,34,10,'#ffd23f');
  for(let i=0;i<5;i++){const u=(t*.6+i/5)%1;at(-200+i*100+Math.sin(t*2+i)*30,-80-u*260,Math.sin(t*5+i)*.4,1,()=>{x.globalAlpha=1-u;x.fillStyle='#ddd';x.beginPath();x.ellipse(-16,0,22,10,.5,0,7);x.ellipse(16,0,22,10,-.5,0,7);x.fill();});}});
 const e=P(t,hit,.3);if(e>0)at(870,520,.12,out(e),()=>{rr(-125,-80,250,160,30,'#fff','#e0221e');txt('!!',0,36,120,'"Segoe UI"','#e0221e',200);});
 face(t,'rio',150,1000,98,on4(t,0),q.s+.4);headr(t,0,'#ffe14a','#063a52','#fff','#063a52','drop');cam(t,[q.say,q.m,q.re],()=>low(t,0,'#ffe14a','#063a52'));}
// 2 pink: a coin flies from Yui's hand to Rio
function s2(t){const q=TL.st[1],hit=q.say+.9;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#ff8ab8');g.addColorStop(1,'#c4287a');x.fillStyle=g;x.fillRect(0,0,W,H);rays(t,W/2,760,14,'rgba(255,255,255,.2)',.4);
 for(let i=0;i<18;i++){const u=(t*.1*(1+rnd(i))+rnd(i+2))%1;at(rnd(i)*W,u*H,t+i,1,()=>{x.globalAlpha=.5;x.beginPath();x.arc(0,0,22,0,7);x.fillStyle='#ffd23f';x.fill();txt('¥',0,12,30,'"Segoe UI"','#7a4a00',40);});}
 rr(0,1000,W,H,0,'#8a1a58');
 const pos=u=>[820-Math.sin(u*Math.PI/2)*560,820-Math.sin(u*Math.PI)*300];let u=-1;for(const a of [q.rev,q.say,q.re])if(t>=a&&t<a+1.25)u=(t-a)/1.25;
 const coin=(X,Y,r,a)=>at(X,Y,r,1,()=>{x.globalAlpha*=a;x.beginPath();x.arc(0,0,64,0,7);x.fillStyle='#ffd23f';x.fill();x.lineWidth=8;x.strokeStyle='#c48a00';x.stroke();txt('¥',0,28,84,'"Segoe UI"','#7a4a00',90);});
 if(u>=0){for(let i=5;i>0;i--){const v=u-i*.035;if(v>0)coin(...pos(v),v*30,.14);}coin(...pos(u),u*12,1);}else coin(820,820+Math.sin(t*4)*8,Math.sin(t*3)*.1,P(t,q.s+.5,.3));
 const h=P(t,hit,.3);if(h>0)for(let i=0;i<5;i++){const v=(t-hit+i*.2)%1;at(300+i*60,700-v*200,Math.sin(i+t*3)*.3,out(h),()=>{x.globalAlpha=1-v;txt('♥',0,0,70,'"Segoe UI Symbol"','#fff',90);});}
 face(t,'yui',900,930,100,false,q.s+.3);face(t,'rio',170,930,104,on4(t,1),q.s+.4);headr(t,1,'#ffe14a','#7a0a48','#fff','#7a0a48','side');cam(t,[q.say,q.m,q.re],()=>low(t,1,'#ffe14a','#7a0a48'));}
// 3 night purple: calendar page, a check stamp lands on 明日, coins come back
function s3(t){const q=TL.st[2],hit=q.say+.7;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#2a1a6a');g.addColorStop(1,'#0e0a2a');x.fillStyle=g;x.fillRect(0,0,W,H);for(let i=0;i<30;i++){x.fillStyle='rgba(255,255,255,.7)';x.beginPath();x.arc(rnd(i)*W,rnd(i+5)*1000+Math.sin(t+i)*6,3+rnd(i+8)*4,0,7);x.fill();}
 const p=back(P(t,q.s+.4,.5));if(p>0)at(W/2+40,790,Math.sin(t)*.01,p,()=>{x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=40;rr(-330,-330,660,720,32,'#fff','#d8d0ff');x.shadowBlur=0;rr(-330,-330,660,150,32,'#e0221e');x.fillStyle='#e0221e';x.fillRect(-330,-250,660,70);txt('あした',0,-208,70,JP,'#fff',500);
  txt('明日',0,70,230,JP,'#2a1a6a',560);for(let j=0;j<2;j++)for(let i=0;i<2;i++)rr(-210+i*400,-300,22,60,8,'#ccc');
  const s=P(t,hit,.25);if(s>0)at(150,150,-.3,1+(1-out(s))*2,()=>{x.globalAlpha=cl(s*3);x.beginPath();x.arc(0,0,130,0,7);x.lineWidth=18;x.strokeStyle='#0aa86a';x.stroke();txt('返',0,48,150,JP,'#0aa86a',200);});
  for(let i=0;i<3;i++){const v=P(t,q.s+.8+i*.2,.5);if(v>0)at(-230+i*30,330-i*6,0,1,()=>{x.beginPath();x.ellipse(0,0,52,18,0,0,7);x.fillStyle='#ffd23f';x.fill();x.strokeStyle='#c48a00';x.lineWidth=5;x.stroke();});}});
 if(t>hit)burst(t,hit,W/2+190,640,'#0aa86a');
 face(t,'rio',120,1050,78,on4(t,2),q.say-.25);headr(t,2,'#ffe14a','#2a1a6a','#fff','#0e0a2a','wave');cam(t,[q.say,hit,q.m,q.re],()=>low(t,2,'#6a3ad0','#fff'));}
// 4 warm orange: a full basket, the receipt prints with a heart, Rio pays
function s4(t){const q=TL.st[3],hit=q.say+.5;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#ff9a3a');g.addColorStop(.7,'#e0481e');g.addColorStop(1,'#8a1a10');x.fillStyle=g;x.fillRect(0,0,W,H);
 for(let i=0;i<12;i++){const u=(t*.1*(1+rnd(i))+rnd(i+2))%1;at(rnd(i)*W,H-u*H,Math.sin(t+i)*.4,1,()=>{x.globalAlpha=.35;txt('♥',0,0,60+rnd(i)*40,'"Segoe UI Symbol"','#fff',100);});}
 rr(0,1100,W,H,0,'#5a0e08');
 const p=back(P(t,q.s+.35,.5));if(p>0)at(W/2,830,0,p*(1+sqz(t,hit,.06)),()=>{rr(-300,-60,600,360,30,'#d4a050','#fff0c0');x.strokeStyle='#8a5a20';x.lineWidth=8;for(let i=-2;i<=2;i++){x.beginPath();x.moveTo(i*110,-40);x.lineTo(i*100,280);x.stroke();}
  x.fillStyle='#e0221e';x.beginPath();x.arc(-130,-90,76,0,7);x.fill();x.fillStyle='#2a8a3a';x.fillRect(-140,-190,18,50);
  rr(20,-250,150,230,16,'#fff','#8ab8ff');rr(50,-300,90,70,10,'#8ab8ff');txt('牛乳',95,-100,56,JP,'#1a3a8a',130);
  x.fillStyle='#f0b050';x.beginPath();x.ellipse(-30,-40,150,56,0,0,7);x.fill();
  x.save();x.rotate(-.08);rr(190,-190,130,200,10,'#ffd23f');x.restore();});
 const rc=io(P(t,hit,.7));if(rc>0)at(W/2+330,1040-rc*260,.05,1,()=>{x.save();x.beginPath();x.rect(-150,-140,300,300);x.clip();rr(-130,-140+(1-rc)*280,260,320,6,'#fff','#bbb');txt('おごり',0,-20+(1-rc)*280,64,JP,'#c4122f',220);txt('♥',0,90+(1-rc)*280,100,'"Segoe UI Symbol"','#e0221e',120);x.restore();});
 if(t>hit)burst(t,hit,W/2,640,'#fff');
 face(t,'rio',170,930,104,on4(t,3),q.s+.4);headr(t,3,'#ffe14a','#8a1a10','#fff','#5a0e08','pop');cam(t,[q.say,q.m,q.re],()=>low(t,3,'#5a0e08','#ffe14a'));}

// 5 chat: the four patterns arrive as one message chain
function s5(t){const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#3a0a5a');g.addColorStop(1,'#12021e');x.fillStyle=g;x.fillRect(0,0,W,H);kin(t,'အကုန် ချိတ်လိုက်မယ်!',W/2,270,78,MM,TL.C+.25,.06,'#ffe14a','side',900);
 const p=P(t,TL.C+.2,.5);if(p<=0)return;x.save();x.translate(W/2,900);x.rotate(Math.sin(t*.9)*.008);x.scale(Math.max(.01,out(p)),1);x.translate(-W/2,-900);x.shadowColor='#c46bff';x.shadowBlur=60;rr(60,330,960,1150,60,'#f6eaff');x.shadowBlur=0;x.save();x.beginPath();x.roundRect(60,330,960,1150,60);x.clip();x.fillStyle='#7a22d6';x.fillRect(60,330,960,96);x.restore();txt('Yui',W/2,398,50,'"Segoe UI"','#fff',300);
 L1.forEach((q,i)=>{const a=TL.c.say+TL.of1[i],b=P(t,a-.08,.3),on=t>=a&&spk(t,TL.c.vi)&&(i===3||t<TL.c.say+TL.of1[i+1]);if(b>0)at(600,530+i*186,0,back(b)*(on?1.02:1),()=>{rr(-390,-84,780,170,38,on?'#5a14a8':'#7a22d6',on?'#ffe14a':undefined);MK=io(P(t,a+.1,.3));rich(q[0],0,-16,54,720,'#fff','#ffe14a','#bfe9ff');rich(q[1],0,24,30,720,'#ecd8ff','#ffe14a');MK=1;txt(q[2],0,70,34,MM,'#fff',720);});});
 face(t,'rio',136,1060,60,spk(t,TL.c.vi),TL.c.say-.2);const r=P(t,TL.c.rep-.05,.3);if(r>0){face(t,'yui',146,1335,64,spk(t,TL.c.vr),TL.c.rep-.2);at(615,1335,0,back(r),()=>{rr(-375,-80,750,160,40,'#fff','#d9b8f5');txt('いいよ、気にしないで！',0,0,56,JP,'#2a0a4a',690);txt('いいよ、気にしないで！',0,50,32,JP,'#8a4ab8',690);});}x.restore();}
// D: grocery aisle at noon, swapped words
function sD(t){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#c8f060');g.addColorStop(1,'#3ab86a');x.fillStyle=g;x.fillRect(0,0,W,H);for(let i=0;i<8;i++){x.fillStyle=i%2?'#fff':'#0a7a3a';x.fillRect(i*135,0,135,130+Math.sin(t*2+i)*6);}
 for(const k of [0,1])at(k?960:120,720,0,1,()=>{rr(-80,-300,160,600,14,'#1a4a2a','rgba(255,255,255,.5)');for(let j=0;j<4;j++){rr(-60,-270+j*140,120,110,18,['#e8402a','#ffd23f','#2a8aff','#fff'][(j+k)%4]);}});
 at(560,1270,0,1,()=>{rr(-210,-60,420,170,22,'#2a7aff','#fff');x.strokeStyle='#fff';x.lineWidth=8;for(let i=-2;i<=2;i++){x.beginPath();x.moveTo(i*80,-50);x.lineTo(i*70,100);x.stroke();}x.fillStyle='#e0221e';x.beginPath();x.arc(-90,-90,52,0,7);x.fill();x.fillStyle='#ffd23f';x.beginPath();x.ellipse(40,-90,62,40,0,0,7);x.fill();rr(110,-170,80,120,12,'#fff','#8ab8ff');});
 if(t<TL.d.inv-.05)kin(t,'ဒီတစ်ခါ Yui အလှည့်!',W/2,290,78,MM,TL.D+.3,.06,'#0a4a2a','wave',900,'#fff');face(t,'rio',130,285,76,spk(t,TL.d.ii),TL.d.inv-.15);sticker(t,TL.d.inv,620,285,780,164,'ねえ、お会計は千円だよ。','ねえ、おかいけいは せんえんだよ。',50,'#fff','#0a4a2a',.012,null,spk(t,TL.d.ii));
 chain(t,L2,TL.of2,TL.d.say,TL.d.vi,'yui',475,TL.d.inv+.5,190);face(t,'yui',190,1250,88,spk(t,TL.d.vi),TL.d.say-.3);face(t,'rio',890,1430,88,spk(t,TL.d.vr),TL.d.rep-.2);sticker(t,TL.d.rep,450,1430,660,180,'オッケー、貸すよ！','おっけー、かすよ！',54,'#ffe14a','#0a4a2a',.02,null,spk(t,TL.d.vr));}
// E: green shopping-bag stripes, the polite way
function sE(t){x.fillStyle='#0a4a3a';x.fillRect(0,0,W,H);for(let i=0;i<6;i++){rr(24+i*173,0,150,1560,10,'#12806a');x.fillStyle='rgba(255,255,255,.12)';x.fillRect(24+i*173+70,0,6,1560);}rr(0,60,W,30,0,'#c8a060');
 kin(t,'ဆရာ၊ အထက်လူကြီးတွေကိုတော့ ဒီလို',W/2,340,72,MM,TL.E+.2,.06,'#fff','spin',900,'#04201a');
 [['先生','せんせい','ဆရာ'],['上司','じょうし','အထက်လူကြီး']].forEach(([a,b,m],i)=>{const p=P(t,TL.E+.6+i*.3,.35);if(p>0)at(290+i*500,630,(i?1:-1)*.03,back(p),()=>{rr(-205,-180,410,360,16,'#fffbe8','#e0d6a0');x.fillStyle='#c4122f';x.beginPath();x.arc(0,-168,16,0,7);x.fill();txt(a,0,-25,124,JP,'#2a2418',360);txt(b,0,34,42,JP,'#5a4e36',360);txt(m,0,125,56,MM,'#a0182b',360);});});
 line3(t,TL.sono,1030,['{お}[貸しいただけませんか]？','{お}[かしいただけませんか]？','ချေးပေးနိုင်မလား ခင်ဗျာ?'],false,'#fff','#04302a','#d4145a','#1f6fe0',300);kin(t,'အဲ့လောက်ပြောရင် ယဉ်ကျေးတယ်',W/2,1330,66,MM,TL.sono+1,.05,'#fff','pop',900,'#04201a');}


// recap: spinning card wheel
function recap(t){let cur=0;TL.rec.forEach((s,i)=>{if(i)cur+=io(P(t,s-.2,.4));});x.fillStyle='#04201a';x.fillRect(0,0,W,H);x.save();x.globalAlpha=.5;x.fillStyle=COL[Math.round(cur)];x.fillRect(0,0,W,H);x.restore();rays(t,W/2,900,10,'rgba(255,255,255,.07)',.5);kin(t,'ပြန်နားထောင်ကြည့်ရအောင်',W/2,340,70,MM,TL.R+.1,.04,'#fff','wave');const e=back(P(t,TL.R+.2,.6));
 [0,1,2,3].sort((a,b)=>Math.abs(b-cur)-Math.abs(a-cur)).forEach(i=>{const o=i-cur,a=Math.abs(o);if(a>1.6||e<=0)return;const on=spk(t,TL.rv[i]);x.save();x.globalAlpha=cl((1.6-a)*1.6)*(1-a*.35);at(W/2+Math.sin(o*1.2)*70,900+o*335+(1-e)*900,o*.09+(on?Math.sin(t*18)*.012:0),(1-a*.24)*(on?1.04:1),()=>{x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=40;rr(-440,-155,880,310,50,COL[i],'#fff');x.shadowBlur=0;rich(L1[i][0],0,-40,76,800,'#fff','#ffe14a');rich(L1[i][1],0,24,40,800,'#fff','#ffe14a');txt(L1[i][2],0,110,50,MM,'#fff',800);});x.restore();});}
function quiz(t){const cd=t>=TL.cd&&t<TL.ans,u=t-TL.cd,i=cl(Math.floor(u),0,2);x.fillStyle='#2a1060';x.fillRect(0,0,W,H);for(let j=0;j<4;j++){x.fillStyle=['#3a1a7a','#4b2896','#5b36b0','#7048cc'][j];x.beginPath();x.moveTo(0,H);for(let X=0;X<=W;X+=20)x.lineTo(X,1000+j*150+Math.sin(X*.009+t*(1.6+j*.4)+j)*26);x.lineTo(W,H);x.fill();}
 if(cd){const C=['#e0218a','#e08a00','#0aa86a'];x.fillStyle=i?C[i-1]:'#2a1060';x.fillRect(0,0,W,H);x.beginPath();x.arc(W/2,1150,out(cl((u-i)*2.2))*1700,0,7);x.fillStyle=C[i];x.fill();}
 const b=P(t,TL.Q+.1,.5);if(b>0)at(W/2,290,(1-back(b))*-2,back(b),()=>{rr(-230,-75,460,150,75,'#fff');txt('မေးခွန်း',0,25,76,MM,'#e0218a',380);});kin(t,'စူပါမားကက်မှာ သူငယ်ချင်းဆီက',W/2,480,60,MM,TL.Q+.4,.06,'#fff','drop',900,'rgba(8,20,50,.85)');kin(t,'ပိုက်ဆံ ဘယ်လို ချေးမလဲ?',W/2,610,92,MM,TL.Q+2.35,.09,'#ffe93b','spin',900,'rgba(8,20,50,.85)');
 if(cd){const f=u-i;at(W/2,1130,(1-out(cl(f*3)))*.8,1+(1-out(cl(f*3)))*.7-f*.12,()=>txt(String(3-i),0,150,430,'"Segoe UI"','#fff',500));}
 if(t>=TL.ans){for(let k=0;k<70;k++){const v=t-TL.ans,X=W/2+(rnd(k)-.5)*1500*out(cl(v*1.1)),Y=1050-Math.sin(rnd(k+9)*1.4+.3)*900*v+720*v*v;if(Y<H+50)at(X,Y,v*(4+rnd(k)*9),1,()=>{x.fillStyle=COL[k%5];x.fillRect(-16,-9,32,18);});}chain(t,L1,TL.of1,TL.ans+.15,TL.av,'rio',800,TL.ans,192);face(t,'rio',935,290,78,spk(t,TL.av),TL.ans);}}
const PARTS=[[0,sA],[TL.st[0].s,s1],[TL.st[1].s,s2],[TL.st[2].s,s3],[TL.st[3].s,s4],[TL.C,s5],[TL.D,sD],[TL.E,sE],[TL.R,recap],[TL.Q,quiz],[TL.O,last]],TR=['glitch','whip','zoom','split','slash','spin','bars','iris','zoom','split'];
function trans(kind,p,t){const e=io(p),m=1-Math.abs(2*p-1);x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;
 if(kind==='glitch'){const s=p<.5?BA:BB,f=Math.floor(t*30);for(let i=0;i<24;i++){x.drawImage(s,0,i*80,W,80,(rnd(f*31+i)-.5)*460*m,i*80,W,80);}for(let i=0;i<7;i++){x.globalAlpha=.7*m;x.fillStyle=['#00e5ff','#ff2fa0','#ffe93b'][i%3];x.fillRect(rnd(f+i)*W-200,rnd(f*3+i)*H,500,10+rnd(i+f)*50);}}
 else if(kind==='whip'){for(let g=0;g<6;g++){x.globalAlpha=1/(g+1);const o=-e*W+g*46*m;x.drawImage(BA,o,0);x.drawImage(BB,o+W,0);}}
 else if(kind==='zoom'){x.drawImage(BB,0,0);const k=1+e*5;x.globalAlpha=1-e;x.translate(W/2,900);x.rotate(e*.4);x.scale(k,k);x.drawImage(BA,-W/2,-900);}
 else if(kind==='split'){x.drawImage(BB,0,0);x.drawImage(BA,0,0,W/2,H,-e*W/2,0,W/2,H);x.drawImage(BA,W/2,0,W/2,H,W/2+e*W/2,0,W/2,H);}
 else if(kind==='slash'){x.drawImage(BB,0,0);for(const q of [-1,1]){x.save();x.translate(q*e*900,q*e*-1300);x.beginPath();if(q<0){x.moveTo(0,0);x.lineTo(W,700);x.lineTo(W,H+1);x.lineTo(0,H+1);x.translate(0,e*2600);}else{x.moveTo(0,0);x.lineTo(W,0);x.lineTo(W,700);}x.closePath();x.restore();x.save();x.beginPath();const dy=e*2000;if(q<0){x.moveTo(0,dy);x.lineTo(W,700+dy);x.lineTo(W,H+dy);x.lineTo(0,H+dy);x.clip();x.drawImage(BA,0,dy);}else{x.moveTo(0,-dy);x.lineTo(W,-dy);x.lineTo(W,700-dy);x.lineTo(0,-dy);x.clip();x.drawImage(BA,0,-dy);}x.restore();}x.globalAlpha=m;x.strokeStyle='#fff';x.lineWidth=26*m;x.beginPath();x.moveTo(0,0);x.lineTo(W,700);x.stroke();}
 else if(kind==='spin'){x.fillStyle='#0b0214';x.fillRect(0,0,W,H);const k=p<.5?1-io(p*2)*.96:.04+io(p*2-1)*.96;x.translate(W/2,H/2);x.rotate(p<.5?io(p*2)*3.1416:(1-io(p*2-1))*-3.1416);x.scale(k,k);x.drawImage(p<.5?BA:BB,-W/2,-H/2);}
 else if(kind==='bars'){x.drawImage(BA,0,0);for(let i=0;i<8;i++){const q=io(cl(p*1.6-i*.085)),w=W/8;x.drawImage(BB,i*w,0,w,H,i*w,(i%2?1:-1)*(1-q)*H,w,H);}}
 else{x.drawImage(BA,0,0);x.beginPath();x.arc(W/2,H/2,e*1180,0,7);x.save();x.clip();x.drawImage(BB,0,0);x.restore();x.strokeStyle='#ff4fd8';x.lineWidth=40*m;x.stroke();}
 x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;}
function draw(t){x.textBaseline='alphabetic';x.textAlign='left';const one=f=>{bg(t);f(t);};let k=0;PARTS.forEach(([s],i)=>{if(t>=s-.25)k=i;});const s=PARTS[k][0];
 if(k&&t<s+.25){one(PARTS[k-1][1]);BA.getContext('2d').drawImage(c,0,0);one(PARTS[k][1]);BB.getContext('2d').drawImage(c,0,0);trans(TR[k-1],(t-s+.25)/.5,t);}else one(PARTS[k][1]);}
function layout(){const bad=new Map(),ts=[];PARTS.forEach(([s],i)=>{const e=(PARTS[i+1]||[DUR+.25])[0];for(let t=s+.3;t<e-.27;t+=.2)ts.push(t);});const hits=new Map(),add=(k,T,v)=>{const h=hits.get(k)||[];h.push(T);hits.set(k,h);if(h.length>=3&&h[h.length-1]-h[h.length-3]<.45)bad.set(k,[T,...v]);};for(const t of ts){REP=[];draw(t);const T=+t.toFixed(1);REP.forEach((r,i)=>{if(r[1]<35||r[3]>W-35||r[2]<170||r[4]>H-370){const k='edge '+r[0];add(k,T,r.slice(1));}REP.slice(0,i).forEach(q=>{if(r[1]<q[3]-4&&q[1]<r[3]-4&&r[2]<q[4]-6&&q[2]<r[4]-6){const k='overlap '+r[0]+' / '+q[0];add(k,T,[r.slice(1),q.slice(1)]);}});});}REP=null;const colour=t=>{draw(t);const d=x.getImageData(0,0,W,H).data;let s=0,l=0;const n=d.length/64;for(let i=0;i<d.length;i+=64){s+=Math.max(d[i],d[i+1],d[i+2])-Math.min(d[i],d[i+1],d[i+2]);l+=d[i+1];}return[Math.round(s/n),Math.round(l/n)];};return{bad:[...bad],cuts:PARTS.slice(1).map(([s],i)=>[TR[i],colour(s-.26),colour(s-.02),colour(s+.26)])};}
