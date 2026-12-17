// voices + timing + scene.html + make.js
const fs=require('fs');process.chdir(__dirname);const rd=f=>fs.readFileSync(f,'utf8').replace(/\r\n/g,'\n'),sr=24000,J=JSON.parse(rd('jp.json')),M=JSON.parse(rd('mm.json'));
const out=[];let pos=0;const pack=(f,B)=>{const a=fs.readFileSync(f).subarray(44);return B.map(([s,e])=>{const c=Buffer.from(a.subarray(Math.round(Math.max(0,s-.05)*sr)*2,Math.round((e+.12)*sr)*2));let p=1;for(let i=0;i<c.length;i+=2)p=Math.max(p,Math.abs(c.readInt16LE(i)));const g=26000/p;for(let i=0;i<c.length;i+=2)c.writeInt16LE(Math.round(c.readInt16LE(i)*g),i);const r=[pos/sr,(pos+c.length/2)/sr];out.push(c,Buffer.alloc(sr));pos+=c.length/2+sr/2;return r;});};
const jp=pack('jp.wav',J);const mm=pack('mm.wav',M),d=Buffer.concat(out),h0=Buffer.from(fs.readFileSync('jp.wav').subarray(0,44));h0.writeUInt32LE(36+d.length,4);h0.writeUInt32LE(d.length,40);fs.writeFileSync('voice-all.wav',Buffer.concat([h0,d]));
// OFF = phrase starts inside a line, seconds from the line's start. Redo after every new recording.
const OFF={"no":3.6,"q2":2.65,"of1":[0,1.34,2.66,4.41],"of2":[0,1.09,2.56,3.93]};
const voice=[],say=(v,at)=>{voice.push([...v,at]);return at+v[1]-v[0];},TL={voice};
let t=say(jp[0],1.3)+.45;TL.hit=t+.02;t=say(jp[1],t);TL.m0=t+.35;TL.no=TL.m0+OFF.no;t=say(mm[0],TL.m0);TL.shut=t+.2;t=say(mm[1],TL.shut+.35)+.5;
TL.B=t;TL.st=[];for(let k=0;k<4;k++){const s=t,n=s+.35,e=say(mm[2+k],n)+.2,q={s,say:e,vi:voice.length};t=say(jp[2+k],e);q.m=t+.12;q.re=t+.6;q.v2=voice.length;t=say(jp[2+k],q.re)+.65;TL.st.push(q);}
TL.C=t;t=say(mm[6],t+.35);TL.of1=OFF.of1;TL.c={say:t+.35,vi:voice.length};t=say(jp[6],t+.35)+.3;TL.c.rep=t;TL.c.vr=voice.length;t=say(jp[7],t)+.7;
TL.D=t;t=say(mm[7],t+.35)+.3;TL.of2=OFF.of2;TL.d={inv:t,ii:voice.length};t=say(jp[8],t)+.3;TL.d.say=t;TL.d.vi=voice.length;t=say(jp[9],t)+.25;TL.d.rep=t;TL.d.vr=voice.length;t=say(jp[10],t)+.7;
TL.E=t;t=say(mm[8],t+.35)+.2;TL.e={a:t,v1:voice.length};t=say(jp[11],t)+.5;TL.e.b=t;TL.e.v2=voice.length;t=say(jp[11],t)+.8;
TL.R=t;t+=.9;TL.rec=[];TL.rv=[];for(let k=0;k<4;k++){TL.rec.push(t);TL.rv.push(voice.length);t=say(jp[2+k],t+.12)+.35;}
TL.Q=t+.4;TL.q2=TL.Q+.35+OFF.q2;TL.cd=say(mm[9],TL.Q+.35)+.2;TL.ans=TL.cd+3;TL.av=voice.length;TL.O=say(jp[6],TL.ans+.15)+.8;const DUR=Math.ceil((TL.O+3.4)*10)/10;TL.S=[TL.B,TL.C,TL.D,TL.E];
const C2=rd('../motion-02/content.js'),sl=(a,b)=>{const i=C2.indexOf(a),j=C2.indexOf(b,i);if(i<0||j<0)throw Error('shared '+a);return C2.slice(i,j);};
let c=rd('content.js').replace('__IMG__',()=>JSON.stringify(Object.fromEntries(['rio','yui'].map(k=>[k,'data:image/png;base64,'+fs.readFileSync('../daily-talk/'+k+'.png').toString('base64')])))).replace('__TL__',()=>JSON.stringify(TL)).replace('//SHARED1',()=>sl('function T_','function scene')).replace('//SHARED3',()=>sl('function outro','function draw'));
const one=(s,a,n)=>{if(s.split(a).length!==2)throw Error('anchor '+a);return s.replace(a,()=>n);};
let h=rd('../motion-sample/scene.html');const cut=(a,b,n)=>{const i=h.indexOf(a),j=h.indexOf(b,i);if(i<0||j<0)throw Error('anchor '+a);h=h.slice(0,i)+n+h.slice(j);};
cut('DUR=12.5',',c=document','DUR='+DUR);cut('// one list drives','function words','');cut('if(Math.abs(t-hold)<.03)','const parts=/[','mark(str,x0,y);\n  ');cut('const VERBS','function sfx',c);cut('  for(const [str,,,,st,gap,kind]','// --- exact encoder',rd('sfx.js'));
cut('marks:HOOK.flatMap','};\nconst AUDIO_SKIP','rms:VOICE.map(v=>{const d=ab.getChannelData(0).subarray(v[2]*SR,(v[2]+v[1]-v[0])*SR);return +Math.sqrt(d.reduce((a,q)=>a+q*q,0)/d.length).toFixed(3)}),bad:layout()};\n');
h=one(h,'m.gain.value=.8','m.gain.value=.4');h=one(h,'bitrate:9e6','bitrate:8e6');h=one(h,'await document.fonts.ready;','await document.fonts.ready;await ready;');fs.writeFileSync('scene.html',h);
fs.writeFileSync('make.js',rd('../motion-sample/make.js').replace('rio-motion-sample-voice.mp4','hagemashi.mp4').replace('240000','570000').replace('voice-taberu.mp3','voice-all.wav'));
new Function(h.split('<script>')[1].split('</script>')[0]);
const v=[...voice].sort((a,b)=>a[2]-b[2]);console.log('DUR',DUR,'S',TL.S.map(q=>q.toFixed(1)).join(' '),'R',TL.R.toFixed(1),'Q',TL.Q.toFixed(1),'ans',TL.ans.toFixed(1),'O',TL.O.toFixed(1),'voice overlaps',v.filter((q,i)=>i&&q[2]<v[i-1][2]+v[i-1][1]-v[i-1][0]).length);
// progress marks, so a stuck render shows where it stopped
{let h=rd('scene.html');const P=(a,n)=>{if(h.split(a).length!==2)throw Error('progress anchor '+a);h=h.replace(a,()=>n);};
P('draw(i/FPS);const f=new VideoFrame',"if(i%900===0)fetch('/p-frame-'+i);draw(i/FPS);const f=new VideoFrame");
P('const oc=new OfflineAudioContext',"fetch('/p-video-done');const oc=new OfflineAudioContext");P('const ae=new AudioEncoder',"fetch('/p-audio-rendered');const ae=new AudioEncoder");P("await fetch('/save',{method:'POST',body:blob});","await fetch('/save',{method:'POST',body:blob});fetch('/p-saved');");fs.writeFileSync('scene.html',h);
let m=rd('make.js').replace("if(q.url==='/save')","if(q.url.startsWith('/p-')){console.error(Math.round(process.uptime())+'s '+q.url.slice(3));r.end();}else if(q.url==='/save')").replace('570000','210000');fs.writeFileSync('make.js',m);}

// keep the hidden Edge page at full speed (timer throttling could make renders hang)
{let m=rd('make.js');if(m.split("'--no-first-run',").length!==2)throw Error('flags anchor');m=m.replace("'--no-first-run',","'--no-first-run','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows','--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling',");fs.writeFileSync('make.js',m);}
