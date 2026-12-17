// node make.js  [output.mp4] (uses the Edge already on this laptop)
const http=require('http'),fs=require('fs'),os=require('os'),path=require('path'),{spawn,execFileSync}=require('child_process');
const OUT=path.join(__dirname,process.argv[2]||'rio-motion-sample-voice.mp4'),edge=['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(fs.existsSync);
const srv=http.createServer((q,r)=>{if(q.url==='/save'){const w=fs.createWriteStream(OUT);q.pipe(w);w.on('finish',()=>r.end('ok'));}else if(q.url==='/voice.mp3'){const f=path.join(__dirname,'voice-taberu.mp3');if(fs.existsSync(f)){r.end(fs.readFileSync(f));}else{r.statusCode=404;r.end();}}else{r.setHeader('content-type','text/html; charset=utf-8');r.end(fs.readFileSync(path.join(__dirname,'scene.html')));}});
srv.listen(0,'127.0.0.1',async()=>{const prof=fs.mkdtempSync(path.join(os.tmpdir(),'rio-edge-'));
 const p=spawn(edge,['--headless=new','--remote-debugging-port=0','--user-data-dir='+prof,'--no-first-run','--autoplay-policy=no-user-gesture-required',`http://127.0.0.1:${srv.address().port}/`],{stdio:'ignore'});
 const end=c=>{try{execFileSync('taskkill',['/PID',p.pid,'/T','/F'],{stdio:'ignore'})}catch{}try{fs.rmSync(prof,{recursive:true,force:true,maxRetries:5,retryDelay:300})}catch{}process.exit(c)};setTimeout(()=>{console.log('timeout');end(1)},240000);
 try{const f=prof+'/DevToolsActivePort';while(!fs.existsSync(f))await new Promise(r=>setTimeout(r,200));await new Promise(r=>setTimeout(r,2000));
  const t=(await(await fetch(`http://127.0.0.1:${fs.readFileSync(f,'utf8').split('\n')[0]}/json`)).json()).find(t=>t.type==='page'&&t.url.startsWith('http://127'));
  const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
  const m=await new Promise(r=>{ws.onmessage=e=>r(JSON.parse(e.data));ws.send(JSON.stringify({id:1,method:'Runtime.evaluate',params:{expression:'make()',awaitPromise:true,returnByValue:true}}));});
  const v=m.result.result.value;console.log(v?JSON.stringify(v):JSON.stringify(m).slice(0,900));end(v?0:1);}catch(e){console.log(e.stack);end(1)}});
