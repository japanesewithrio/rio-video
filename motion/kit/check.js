// node check.js <video.mp4> : plays the file to the end in headless Chrome and prints size, length, frames seen, audio bytes
const http = require('http'), fs = require('fs'), os = require('os'), path = require('path'), { spawn, execFileSync } = require('child_process');
const V = path.resolve(process.argv[2]);
const chrome = [process.env.CHROME, '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(p => p && fs.existsSync(p));
const pg = `<video id=v src=/v.mp4 muted></video><script>window.chk=async()=>{const v=document.getElementById('v');let n=0,e='';v.onerror=()=>e=v.error.message;v.playbackRate=2;await v.play().catch(x=>e=String(x));await new Promise(r=>{const g=()=>{n++;v.requestVideoFrameCallback(g)};v.requestVideoFrameCallback(g);v.onended=r;setTimeout(r,150000)});return{ended:v.ended,dur:v.duration,w:v.videoWidth,h:v.videoHeight,audioBytes:v.webkitAudioDecodedByteCount,framesSeen:n,e}}</script>`;
const s = http.createServer((q, r) => { if (q.url === '/v.mp4') { r.setHeader('content-type', 'video/mp4'); r.end(fs.readFileSync(V)); } else { r.setHeader('content-type', 'text/html'); r.end(pg); } });
s.listen(0, '127.0.0.1', async () => {
  const pr = fs.mkdtempSync(path.join(os.tmpdir(), 'pc-'));
  const p = spawn(chrome, ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + pr, '--no-first-run', '--no-sandbox', '--disable-dev-shm-usage', '--autoplay-policy=no-user-gesture-required', 'http://127.0.0.1:' + s.address().port + '/'], { stdio: 'ignore' });
  const end = c => { try { process.platform === 'win32' ? execFileSync('taskkill', ['/PID', p.pid, '/T', '/F'], { stdio: 'ignore' }) : p.kill('SIGKILL'); } catch { } try { fs.rmSync(pr, { recursive: true, force: true }); } catch { } process.exit(c); };
  setTimeout(() => { console.log('timeout'); end(1); }, 200000);
  const a = pr + '/DevToolsActivePort'; while (!fs.existsSync(a)) await new Promise(r => setTimeout(r, 200)); await new Promise(r => setTimeout(r, 2000));
  const t = (await (await fetch('http://127.0.0.1:' + fs.readFileSync(a, 'utf8').split('\n')[0] + '/json')).json()).find(t => t.url.startsWith('http://127'));
  const w = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => w.onopen = r);
  w.onmessage = e => { const m = JSON.parse(e.data), v = m.result?.result?.value; console.log(JSON.stringify({ bytes: fs.statSync(V).size, ...(v || m) })); end(v && v.ended && v.w === 1080 && v.h === 1920 && v.audioBytes > 0 ? 0 : 1); };
  w.send(JSON.stringify({ id: 1, method: 'Runtime.evaluate', params: { expression: 'chk()', awaitPromise: true, returnByValue: true } }));
});
