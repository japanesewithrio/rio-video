  whoosh(.02,.3);boom(.14);whoosh(.25,.3);boom(.52);pop(1.12);whoosh(TL.hit-.35,.35);boom(TL.hit);boom(TL.hit+.03);tone(TL.hit,90,35,.5,.5,'square');boom(TL.no);ding(TL.no,587);whoosh(TL.shut-.2,.4);[0,1,2,3].forEach(i=>pop(TL.shut+1.25+i*.09));
  [...TL.st.map(q=>q.s),TL.C,TL.D,TL.E,TL.R,TL.Q,TL.O].forEach(a=>{whoosh(a-.28);boom(a);});
  TL.st.forEach((q,i)=>{syl(CAP[i]).forEach((_,j)=>tick(q.s+.32+j*.05));pop(q.say-.08);boom(q.m+.1);ding(q.m+.1,[1047,1175,1319,1568][i]);});
  {const q=TL.st[0];tone(q.s+.4,700,160,.12,1);[0,.35].forEach(o=>tone(q.say-.5+o,420,380,.2,.12,'square'));}
  for(let i=0;i<8;i++)boom(TL.st[1].s+.55+i*.2);{const a=TL.st[1].say+.45;for(let i=0;i<7;i++)tone(a+i*.09,300-i*25,80,.3,.16,'triangle');boom(a+.5);}
  {const a=TL.st[2].say+.75;tick(a);boom(a+.05);whoosh(a,.4);ding(a+.25,1760);}
  [TL.st[3].say,TL.st[3].re].forEach(a=>{ding(a+.58,2349);ding(a+.62,3136);});TL.of1.forEach((o,i)=>tone(TL.c.say+o+.3,300+i*150,600+i*200,.16,.4));ding(TL.c.say+TL.of1[3]+.9,2093);
  TL.of1.forEach(o=>pop(TL.c.say+o));pop(TL.c.rep+.02);pop(TL.d.inv+.02);TL.of2.forEach(o=>tick(TL.d.say+o));pop(TL.d.rep+.02);[0,1].forEach(i=>pop(TL.E+.65+i*.3));whoosh(TL.E+.25,.4);pop(TL.e.a);
  TL.rec.forEach(s=>{whoosh(Math.max(0,s-.25),.25);pop(s+.04);});pop(TL.Q+.2);[0,1,2].forEach(i=>{tone(TL.cd+i,880,880,.35,.15);boom(TL.cd+i);});whoosh(TL.ans-.15,.25);[1319,1568,2093].forEach((f,i)=>ding(TL.ans+.05+i*.07,f));
  [1047,1319,1568,2093].forEach((f,i)=>ding(TL.O+.7+i*.09,f));
}
