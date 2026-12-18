// voices + timing + scene.html + make.js
const fs=require('fs');process.chdir(__dirname);const rd=f=>fs.readFileSync(f,'utf8').replace(/\r\n/g,'\n'),sr=24000,J=JSON.parse(rd('jp.json')),M=JSON.parse(rd('mm.json'));
const out=[];let pos=0;const pack=(f,B)=>{const a=fs.readFileSync(f).subarray(44);return B.map(([s,e])=>{const c=Buffer.from(a.subarray(Math.round(Math.max(0,s-.05)*sr)*2,Math.round((e+.12)*sr)*2));let p=1;for(let i=0;i<c.length;i+=2)p=Math.max(p,Math.abs(c.readInt16LE(i)));const g=26000/p;for(let i=0;i<c.length;i+=2)c.writeInt16LE(Math.round(c.readInt16LE(i)*g),i);const r=[pos/sr,(pos+c.length/2)/sr];out.push(c,Buffer.alloc(sr));pos+=c.length/2+sr/2;return r;});};
const jp=pack('jp.wav',J);const mm=pack('mm.wav',M),d=Buffer.concat(out),h0=Buffer.from(fs.readFileSync('jp.wav').subarray(0,44));h0.writeUInt32LE(36+d.length,4);h0.writeUInt32LE(d.length,40);fs.writeFileSync('voice-all.wav',Buffer.concat([h0,d]));
const OFF={"five":3.25,"q":[1.35,2.8,4.7]};
const voice=[],say=(v,at)=>{voice.push([...v,at]);return at+v[1]-v[0];},TL={voice,S:[],sc:[],rec:[]};
let t=say(mm[0],1)+.6;
for(let i=0;i<5;i++){const s=t,q=say(mm[1+i*2],s+.4)+.15,a=say(jp[i*2],q+.1)+.2,m=say(jp[i*2+1],a+.1)+.15,re=say(mm[2+i*2],m+.25)+.3;TL.S.push(s);TL.sc.push({q,a,m,re});t=say(jp[i*2+1],re)+.8;}
TL.R=t;t=say(mm[11],t+.3)+.2;for(let i=0;i<5;i++){TL.rec.push(t);t=say(jp[i*2+1],t+.15)+.4;}
TL.Q=t+.5;TL.cd=say(mm[12],TL.Q+.4)+.2;TL.ans=TL.cd+3;TL.n13=say(jp[10],TL.ans+.1)+.35;TL.O=say(mm[13],TL.n13)+.8;const DUR=Math.ceil((TL.O+3.4)*10)/10;

// word times: phrase start minus line start in mm.wav (raw seconds; redo these when mm.wav changes)
TL.five=1+OFF.five;{const o=TL.Q+.4;TL.q1=o+OFF.q[0];TL.q2=o+OFF.q[1];TL.q3=o+OFF.q[2];}
const C2=rd('../motion-02/content.js'),sl=(a,b)=>{const i=C2.indexOf(a),j=C2.indexOf(b,i);if(i<0||j<0)throw Error('shared '+a);return C2.slice(i,j);};
let c=rd('content.js').replace('__IMG__',()=>JSON.stringify(Object.fromEntries(['rio','yui'].map(k=>[k,'data:image/png;base64,'+fs.readFileSync('../daily-talk/'+k+'.png').toString('base64')])))).replace('__TL__',()=>JSON.stringify(TL)).replace('//SHARED1',()=>sl('function T_','function scene')).replace('//SHARED3',()=>sl('function outro','function draw'));
const one=(s,a,n)=>{if(s.split(a).length!==2)throw Error('anchor '+a);return s.replace(a,()=>n);};
let h=rd('../motion-sample/scene.html');const cut=(a,b,n)=>{const i=h.indexOf(a),j=h.indexOf(b,i);if(i<0||j<0)throw Error('anchor '+a);h=h.slice(0,i)+n+h.slice(j);};
cut('DUR=12.5',',c=document','DUR='+DUR);cut('// one list drives','function words','');cut('if(Math.abs(t-hold)<.03)','const parts=/[','mark(str,x0,y);\n  ');cut('const VERBS','function sfx',c);cut('  for(const [str,,,,st,gap,kind]','// --- exact encoder',rd('sfx.js'));
cut('marks:HOOK.flatMap','};\nconst AUDIO_SKIP','rms:VOICE.map(v=>{const d=ab.getChannelData(0).subarray(v[2]*SR,(v[2]+v[1]-v[0])*SR);return +Math.sqrt(d.reduce((a,q)=>a+q*q,0)/d.length).toFixed(3)}),bad:layout()};\n');
h=one(h,'m.gain.value=.8','m.gain.value=.4');h=one(h,'bitrate:9e6','bitrate:8e6');h=one(h,'await document.fonts.ready;','await document.fonts.ready;await ready;');fs.writeFileSync('scene.html',h);
fs.writeFileSync('make.js',rd('../motion-sample/make.js').replace('rio-motion-sample-voice.mp4','iidesu.mp4').replace('240000','570000').replace('voice-taberu.mp3','voice-all.wav'));
new Function(h.split('<script>')[1].split('</script>')[0]);
const v=[...voice].sort((a,b)=>a[2]-b[2]);console.log('DUR',DUR,'S',TL.S.map(q=>q.toFixed(1)).join(' '),'R',TL.R.toFixed(1),'Q',TL.Q.toFixed(1),'ans',TL.ans.toFixed(1),'O',TL.O.toFixed(1),'voice overlaps',v.filter((q,i)=>i&&q[2]<v[i-1][2]+v[i-1][1]-v[i-1][0]).length);
// progress marks, so a stuck render shows where it stopped
{let h=rd('scene.html');const P=(a,n)=>{if(h.split(a).length!==2)throw Error('progress anchor '+a);h=h.replace(a,()=>n);};
P('draw(i/FPS);const f=new VideoFrame',"if(i%900===0)fetch('/p-frame-'+i);draw(i/FPS);const f=new VideoFrame");
P('const oc=new OfflineAudioContext',"fetch('/p-video-done');const oc=new OfflineAudioContext");P('const ae=new AudioEncoder',"fetch('/p-audio-rendered');const ae=new AudioEncoder");P("await fetch('/save',{method:'POST',body:blob});","await fetch('/save',{method:'POST',body:blob});fetch('/p-saved');");fs.writeFileSync('scene.html',h);
let m=rd('make.js').replace("if(q.url==='/save')","if(q.url.startsWith('/p-')){console.error(Math.round(process.uptime())+'s '+q.url.slice(3));r.end();}else if(q.url==='/save')").replace('570000','210000');fs.writeFileSync('make.js',m);}

// keep the hidden Edge page at full speed (timer throttling could make renders hang)
{let m=rd('make.js');if(m.split("'--no-first-run',").length!==2)throw Error('flags anchor');m=m.replace("'--no-first-run',","'--no-first-run','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows','--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling',");fs.writeFileSync('make.js',m);}
