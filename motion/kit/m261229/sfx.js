  whoosh(.02,.3);boom(.14);whoosh(.25,.3);boom(.52);pop(1.12);whoosh(TL.hit-.35,.35);boom(TL.hit);boom(TL.hit+.03);tone(TL.hit,90,35,.5,.5,'square');boom(TL.no);ding(TL.no,587);whoosh(TL.shut-.2,.4);[0,1,2,3].forEach(i=>pop(TL.shut+1.25+i*.09));
  [...TL.st.map(q=>q.s),TL.C,TL.D,TL.E,TL.R,TL.Q,TL.O].forEach(a=>{whoosh(a-.28);boom(a);});
  TL.st.forEach((q,i)=>{syl(CAP[i]).forEach((_,j)=>tick(q.s+.32+j*.05));pop(q.say-.08);boom(q.m+.1);ding(q.m+.1,[1047,1175,1319,1568][i]);});
  [TL.st[0].say,TL.st[0].re].forEach(a=>{tone(a,180,620,.14,1);tone(a+1.05,700,140,.25,.3);});
  {const h=TL.st[1].say+.62;whoosh(h-.25,.2);boom(h);boom(h+.03);}{const k=TL.st[2].say+.72;tone(k,300,900,.16,.5);ding(k+.1,1760);}
  [TL.st[3].rev,TL.st[3].say,TL.st[3].re].forEach(a=>{for(let i=0;i<5;i++)whoosh(a+i*.22,.14);tone(a+1.22,420,160,.4,.1,'triangle');});
  TL.of1.forEach(o=>pop(TL.c.say+o));pop(TL.c.rep+.02);pop(TL.d.inv+.02);TL.of2.forEach(o=>tick(TL.d.say+o));pop(TL.d.rep+.02);[0,1].forEach(i=>pop(TL.E+.65+i*.3));ding(TL.sono+.3,1175);
  TL.rec.forEach(s=>{whoosh(Math.max(0,s-.25),.25);pop(s+.04);});pop(TL.Q+.2);[0,1,2].forEach(i=>{tone(TL.cd+i,880,880,.35,.15);boom(TL.cd+i);});whoosh(TL.ans-.15,.25);[1319,1568,2093].forEach((f,i)=>ding(TL.ans+.05+i*.07,f));
  [1047,1319,1568,2093].forEach((f,i)=>ding(TL.O+.7+i*.09,f));
}
