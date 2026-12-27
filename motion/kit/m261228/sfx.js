  whoosh(.02,.3);boom(.14);whoosh(.25,.2);boom(.52);[0,1].forEach(i=>{whoosh(.7+i*.22,.12);boom(.98+i*.22);});[0,1,2,3,4].forEach(i=>pop(TL.five+.05+i*.13));
  SIT.forEach((q,i)=>{const s=TL.S[i],d=TL.sc[i];whoosh(s-.28);boom(s);syl(q).forEach((_,j)=>tick(s+.37+j*.05));pop(d.q+.04);whoosh(d.a-.15,.22);pop(d.a+.04);boom(d.m+.1);ding(d.m+.1,[1047,1175,1319,1397,1568][i]);});
  {const a=TL.sc[0].a;tone(a+.15,180,640,.2,.6,'triangle');ding(a+.5,1760);}{const a=TL.sc[1].a;whoosh(a+.35,.5);tone(a+.35,800,200,.15,.5);tone(TL.sc[1].m+.08,200,120,.35,.22,'square');}
  tick(TL.sc[2].q+.04);tone(TL.sc[2].q+.04,2400,1200,.2,.06,'square');for(let i=0;i<14;i++)tone(TL.sc[2].a+.12+i*.1,700+i*70,760+i*70,.09,.05);
  tone(TL.sc[3].a+.2,620,300,.15,1);whoosh(TL.S[3]+.5,1.2);for(let a=TL.S[4]+.6;a<TL.sc[4].a-.1;a+=.28)tick(a);{const a=TL.sc[4].a;boom(a+.05);boom(a+.1);whoosh(a+.05,.6);for(let i=0;i<5;i++)tone(a+.75+i*.09,1500+i*260,700,.14,.07,'square');}
  whoosh(TL.R-.28);boom(TL.R);TL.rec.forEach(s=>{whoosh(Math.max(0,s-.25),.25);pop(s+.04);});whoosh(TL.Q-.28);boom(TL.Q);pop(TL.Q+.2);[0,1,2].forEach(i=>{tone(TL.cd+i,880,880,.35,.15);boom(TL.cd+i);});whoosh(TL.ans-.15,.25);[1319,1568,2093].forEach((f,i)=>ding(TL.ans+.05+i*.07,f));whoosh(TL.O-.28);boom(TL.O);[1047,1319,1568,2093].forEach((f,i)=>ding(TL.O+.7+i*.09,f));
}
