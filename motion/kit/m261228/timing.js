const OFF=__OFF__;
const voice=[],say=(v,at)=>{voice.push([...v,at]);return at+v[1]-v[0];},TL={voice,S:[],sc:[],rec:[]};
let t=say(mm[0],1)+.6;
for(let i=0;i<5;i++){const s=t,q=say(mm[1+i*2],s+.4)+.15,a=say(jp[i*2],q+.1)+.2,m=say(jp[i*2+1],a+.1)+.15,re=say(mm[2+i*2],m+.25)+.3;TL.S.push(s);TL.sc.push({q,a,m,re});t=say(jp[i*2+1],re)+.8;}
TL.R=t;t=say(mm[11],t+.3)+.2;for(let i=0;i<5;i++){TL.rec.push(t);t=say(jp[i*2+1],t+.15)+.4;}
TL.Q=t+.5;TL.cd=say(mm[12],TL.Q+.4)+.2;TL.ans=TL.cd+3;TL.n13=say(jp[10],TL.ans+.1)+.35;TL.O=say(mm[13],TL.n13)+.8;const DUR=Math.ceil((TL.O+3.4)*10)/10;

// word times: phrase start minus line start in mm.wav (raw seconds; redo these when mm.wav changes)
TL.five=1+OFF.five;{const o=TL.Q+.4;TL.q1=o+OFF.q[0];TL.q2=o+OFF.q[1];TL.q3=o+OFF.q[2];}
