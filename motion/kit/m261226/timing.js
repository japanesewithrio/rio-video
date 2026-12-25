const OFF=__OFF__;
const voice=[],say=(v,at)=>{voice.push([...v,at]);return at+v[1]-v[0];},TL={voice};
let t=say(jp[0],1.3)+.45;TL.hit=t+.02;t=say(jp[1],t);TL.m0=t+.35;TL.no=TL.m0+OFF.no;t=say(mm[0],TL.m0);TL.shut=t+.2;t=say(mm[1],TL.shut+.35)+.5;
TL.B=t;TL.st=[];const rv=OFF.rv;for(let k=0;k<4;k++){const s=t,n=s+.35,e=say(mm[2+k],n)+.2,q={s,rev:n+rv[k],say:e,vi:voice.length};t=say(jp[2+k],e);q.m=t+.12;q.re=t+.6;q.v2=voice.length;t=say(jp[2+k],q.re)+.65;TL.st.push(q);}
TL.C=t;t=say(mm[6],t+.35);TL.of1=OFF.of1;TL.c={say:t+.35,vi:voice.length};t=say(jp[6],t+.35)+.3;TL.c.rep=t;TL.c.vr=voice.length;t=say(jp[7],t)+.7;
TL.D=t;t=say(mm[7],t+.35)+.3;TL.of2=OFF.of2;TL.d={inv:t,ii:voice.length};t=say(jp[8],t)+.3;TL.d.say=t;TL.d.vi=voice.length;t=say(jp[9],t)+.25;TL.d.rep=t;TL.d.vr=voice.length;t=say(jp[10],t)+.7;
TL.E=t;TL.sono=t+.35+OFF.sono;t=say(mm[8],t+.35)+1.2;
TL.R=t;t+=.9;TL.rec=[];TL.rv=[];for(let k=0;k<4;k++){TL.rec.push(t);TL.rv.push(voice.length);t=say(jp[2+k],t+.12)+.35;}
TL.Q=t+.4;TL.cd=say(mm[9],TL.Q+.35)+.2;TL.ans=TL.cd+3;TL.av=voice.length;TL.O=say(jp[6],TL.ans+.15)+.8;const DUR=Math.ceil((TL.O+3.4)*10)/10;TL.S=[TL.B,TL.C,TL.D,TL.E];
