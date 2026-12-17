// node render.js <work folder> <out.mp4>
// Records <folder>/scene.html (canvas + WebCodecs) to an mp4 in headless Chrome/Edge. Works on Linux (GitHub runner) and Windows.
// Chrome: env CHROME, else google-chrome / chromium / Edge. On Linux the Windows fonts "Myanmar Text" and "Yu Gothic"
// are mapped to Noto files in ./fonts (NotoSansMyanmar.ttf, NotoSansJP.ttf) so the layout stays close to the laptop render.
const http = require('http'), fs = require('fs'), os = require('os'), path = require('path'), { spawn, execFileSync } = require('child_process');
const DIR = path.resolve(process.argv[2] || '.'), OUT = path.resolve(process.argv[3] || path.join(DIR, 'out.mp4'));
const FONTS = path.join(__dirname, 'fonts');
const cands = [process.env.CHROME, '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/opt/google/chrome/chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Google/Chrome/Application/chrome.exe'];
const chrome = cands.find(p => p && fs.existsSync(p));
if (!chrome) { console.log('no chrome found'); process.exit(1); }
const shim = '<script>(async()=>{try{const s=await AudioEncoder.isConfigSupported({codec:"mp4a.40.2",sampleRate:48000,numberOfChannels:2,bitrate:192000});if(s.supported)return;}catch(e){}window.__noAac=1;window.AudioEncoder=class{constructor(o){this.o=o;this.p=[];this.sr=0}configure(c){this.sr=c.sampleRate}encode(a){const n=a.numberOfFrames,L=new Float32Array(n),R=new Float32Array(n);a.copyTo(L,{planeIndex:0});a.copyTo(R,{planeIndex:1});this.p.push([L,R])}async flush(){let t=0;for(const [L] of this.p)t+=L.length;const b=new Int16Array(t*2);let k=0;for(const [L,R] of this.p)for(let i=0;i<L.length;i++){b[k++]=Math.max(-32768,Math.min(32767,Math.round(L[i]*32767)));b[k++]=Math.max(-32768,Math.min(32767,Math.round(R[i]*32767)))}await fetch("/pcm?sr="+this.sr,{method:"POST",body:b.buffer})}close(){}}})()</script>';
let pcmSr = 0; const PCM = OUT + '.pcm';
const fontCss = fs.existsSync(FONTS) ? `<style>
@font-face{font-family:"Myanmar Text";src:url(/f/NotoSansMyanmar.ttf);font-weight:100 900}
@font-face{font-family:"Yu Gothic";src:url(/f/NotoSansJP.ttf);font-weight:100 900}
</style>` : '';
const srv = http.createServer((q, r) => {
  if (q.url.startsWith('/p-')) { console.error(Math.round(process.uptime()) + 's ' + q.url.slice(3)); r.end(); }
  else if (q.url === '/save') { const w = fs.createWriteStream(OUT); q.pipe(w); w.on('finish', () => r.end('ok')); }
  else if (q.url.startsWith('/pcm')) { pcmSr = +new URL(q.url, 'http://x').searchParams.get('sr'); const w = fs.createWriteStream(PCM); q.pipe(w); w.on('finish', () => r.end('ok')); }
  else if (q.url === '/voice.mp3') { const f = path.join(DIR, 'voice-all.wav'); if (fs.existsSync(f)) r.end(fs.readFileSync(f)); else { r.statusCode = 404; r.end(); } }
  else if (q.url.startsWith('/f/')) { const f = path.join(FONTS, path.basename(q.url)); if (fs.existsSync(f)) { r.setHeader('content-type', 'font/ttf'); r.end(fs.readFileSync(f)); } else { r.statusCode = 404; r.end(); } }
  else { r.setHeader('content-type', 'text/html; charset=utf-8'); r.end(fs.readFileSync(path.join(DIR, 'scene.html'), 'utf8').replace('<canvas', shim + fontCss + '<canvas')); }
});
srv.listen(0, '127.0.0.1', async () => {
  const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'rio-chrome-'));
  const args = ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + prof, '--no-first-run', '--no-sandbox', '--disable-dev-shm-usage',
    '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows',
    '--disable-features=CalculateNativeWinOcclusion,IntensiveWakeUpThrottling', '--autoplay-policy=no-user-gesture-required', `http://127.0.0.1:${srv.address().port}/`];
  const p = spawn(chrome, args, { stdio: 'ignore' });
  const end = c => { try { process.platform === 'win32' ? execFileSync('taskkill', ['/PID', p.pid, '/T', '/F'], { stdio: 'ignore' }) : p.kill('SIGKILL'); } catch { }
    try { fs.rmSync(prof, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 }); } catch { } process.exit(c); };
  setTimeout(() => { console.log('timeout'); end(1); }, +(process.env.RENDER_TIMEOUT || 900000));
  try {
    const f = prof + '/DevToolsActivePort'; while (!fs.existsSync(f)) await new Promise(r => setTimeout(r, 200)); await new Promise(r => setTimeout(r, 2000));
    const t = (await (await fetch(`http://127.0.0.1:${fs.readFileSync(f, 'utf8').split('\n')[0]}/json`)).json()).find(t => t.type === 'page' && t.url.startsWith('http://127'));
    const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); ws.addEventListener('message', m => { const d = JSON.parse(m.data); if (d.method === 'Runtime.exceptionThrown') console.error('PAGE ERROR', JSON.stringify(d.params.exceptionDetails).slice(0, 600)); });
    let id = 0; const ev = e => new Promise(r => { const k = ++id; const h = m => { const d = JSON.parse(m.data); if (d.id === k) { ws.removeEventListener('message', h); r(d); } }; ws.addEventListener('message', h); ws.send(JSON.stringify({ id: k, method: 'Runtime.evaluate', params: { expression: e, awaitPromise: true, returnByValue: true } })); });
    ws.send(JSON.stringify({ id: 900, method: 'Runtime.enable' }));
    for (let i = 0; i < 240; i++) { const r = await ev('typeof make'); if (r.result?.result?.value === 'function') break; if (i === 239) { const e = await ev('document.readyState+" "+document.title+" "+(document.body?document.body.innerHTML.length:0)'); console.log('page never defined make()', JSON.stringify(e).slice(0, 400)); end(1); } await new Promise(q => setTimeout(q, 500)); }
    const pre = await ev(`(async()=>{if(${!!fontCss})await Promise.all(['700 40px "Myanmar Text"','700 40px "Yu Gothic"','400 40px "Myanmar Text"'].map(s=>document.fonts.load(s)));
      const s=await VideoEncoder.isConfigSupported({codec:'avc1.64002a',width:1080,height:1920,bitrate:8e6,framerate:60});return {avc:s.supported,ua:navigator.userAgent,fonts:[...document.fonts].map(f=>f.family+':'+f.status)}})()`);
    console.error('pre', JSON.stringify(pre.result.result.value || pre));
    const m = await ev('make()');
    const v = m.result.result.value; console.log(v ? JSON.stringify(v) : JSON.stringify(m).slice(0, 900));
    if (v && fs.existsSync(PCM)) {
      const tmp = OUT + '.tmp.mp4';
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', OUT, '-f', 's16le', '-ar', String(pcmSr), '-ac', '2', '-i', PCM, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], { stdio: 'inherit' });
      fs.renameSync(tmp, OUT); fs.rmSync(PCM); console.log('audio muxed with ffmpeg (no AAC encoder in this browser), sr', pcmSr, 'bytes', fs.statSync(OUT).size);
    }
    end(v ? 0 : 1);
  } catch (e) { console.log(e.stack); end(1); }
});
