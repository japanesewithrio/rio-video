// Rio & Milo EP.2 long — cinematic 2D: moving cameras, background depth-of-field, afternoon -> golden hour -> dusk light,
// close-ups, train arriving at dusk. node render2.js timeline2.json [t1,t2,...]  | player
'use strict';
const D = '/tmp/ok/x/okureru_chars_code/';
const { REC, Canvas, Path2D } = require(D + 'canvas2d.js');
const N = require(D + 'nlib.js'); const C = require(D + 'chars.js');
const fs = require('fs'); REC.out = s => fs.writeSync(1, s);
const TL = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const PREV = process.argv[3] ? process.argv[3].split(',').map(Number) : null;
const W = 1080, H = 1920, FPS = 30;
const glyphs = JSON.parse(fs.readFileSync(D + 'glyphs.json', 'utf8'));
const R = new N.Renderer({ makeCanvas: (w, h) => new Canvas(w, h), Path2D, width: 1920, height: 1080, glyphs });
R.noGirl = true;
const frame = new Canvas(W, H), c = frame.getContext('2d');
let POS = {};
function rec(who, x, y) { const m = c.st.m; POS[who] = [Math.round(m[0] * x + m[2] * y + m[4]), Math.round(m[1] * x + m[3] * y + m[5])]; }
const _dc = C.drawChar, _db = C.drawBust;
C.drawChar = (cc, x, y, s, who, st) => { if (cc === c) rec(who, x, y - (150 + 350) * s + ((st && st.hop) || 0) * s); return _dc(cc, x, y, s, who, st); };
C.drawBust = (cc, x, y, s, who, st) => { if (cc === c) rec(who, x, y - 350 * s); return _db(cc, x, y, s, who, st); };
const SMALL = {}; function small(k) { if (!SMALL[k]) SMALL[k] = new Canvas(Math.ceil(W / k), Math.ceil(H / k)); return SMALL[k]; }
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, u) => a + (b - a) * u;
const eio = u => u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
const eo = u => 1 - Math.pow(1 - u, 3);

function env(who, t) { const a = TL.env[who]; if (!a) return 0; const i = Math.floor(t * FPS); return i >= 0 && i < a.length ? a[i] : 0; }
function talk(who, t) { const f = Math.floor(t * FPS / 2) * 2 / FPS; const v = Math.max(env(who, f), env(who, f + 1 / FPS)); return v < 0.12 ? 0 : v < 0.45 ? 0.45 : 0.95; }
function blink(t, seed) { const p = 3.1 + seed * 0.7, d = (t + seed * 1.3) % p; return d < 0.16 ? Math.sin(d / 0.16 * Math.PI) : 0; }
function breathe(t, seed) { return Math.sin(t * 2.2 + seed) * 1.6; }
const MILO = (t, o) => Object.assign({ blink: blink(t, 0), hop: breathe(t, 0), sway: Math.sin(t * 1.4), pony: Math.sin(t * 1.4) * 3, time: t, talk: talk('milo', t) }, o);
const RIO = (t, o) => Object.assign({ blink: blink(t, 2), hop: breathe(t, 2), time: t, talk: talk('rio', t) }, o);

// ---------------- camera + layers ----------------
let CAM = [960, 540, 1];
function camAt(a, b, u) { return [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)]; }
function setCam(k) { const [wx, wy, z] = CAM; c.setTransform(z, 0, 0, z, W / 2 - wx * z, H / 2 - wy * z); }
// background drawn small and scaled up = soft depth of field (k = blur amount)
function bg(k, fn) {
  const [wx, wy, z] = CAM;
  if (k <= 1) { setCam(); c.save(); fn(c); c.restore(); return; }
  const s = small(k), g = s.getContext('2d');
  g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#88A8C8'; g.fillRect(0, 0, s.width, s.height);
  g.setTransform(z / k, 0, 0, z / k, (W / 2 - wx * z) / k, (H / 2 - wy * z) / k); g.save(); fn(g); g.restore();
  c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(s, 0, 0, s.width, s.height, 0, 0, s.width * k, s.height * k);
}
const STATION = g => { N.stationScene(g, TL.tt || 3, R, 0, false); };
const SINNER = () => { setCam(); c.translate(30, -50); };           // station's own coordinates for characters
const ROAD = pan => g => { g.translate(-pan, 0); N.scene1(g, 3, R, 0); };
const DUSK = tt => g => { N.scene4(g, tt, R, 0.5); };
const DINNER = () => { setCam(); c.translate(960 - 960, 0); c.translate(960, 540); c.scale(1.025, 1.025); c.translate(-960, -540); };
function HOME(g) { // Rio's entrance (genkan): wall, door, shoe shelf, window light, wooden floor
  g.fillStyle = N.vgrad(g, 0, 1080, [[0, '#F3E6D2'], [1, '#E6D2B8']]); g.fillRect(-400, -300, 2800, 1700);
  g.fillStyle = '#C7A27A'; g.fillRect(-400, 860, 2800, 600); g.fillStyle = '#B48E66'; for (let x = -400; x < 2400; x += 120) g.fillRect(x, 860, 4, 600);
  g.fillStyle = '#8D6A4C'; g.fillRect(-400, 850, 2800, 14);
  g.fillStyle = '#7B5A40'; g.fillRect(300, 180, 320, 680); g.fillStyle = '#6A4C36'; g.fillRect(320, 200, 280, 640); g.fillStyle = '#D8B36A'; N.circ(g, 570, 540, 12); g.fill();
  g.fillStyle = '#BFE0F4'; g.fillRect(1180, 220, 360, 300); g.strokeStyle = '#9C7A5C'; g.lineWidth = 16; g.strokeRect(1180, 220, 360, 300); g.beginPath(); g.moveTo(1360, 220); g.lineTo(1360, 520); g.stroke();
  g.fillStyle = 'rgba(255,240,200,0.35)'; N.poly(g, [1180, 520, 1540, 520, 1700, 860, 1000, 860]); g.fill();
  g.fillStyle = '#A27E5C'; g.fillRect(760, 600, 340, 250); g.fillStyle = '#8C6A4C'; g.fillRect(760, 680, 340, 8); g.fillRect(760, 760, 340, 8);
  for (const [x, y, col] of [[790, 640, '#E25A4A'], [860, 640, '#3A6EA8'], [800, 720, '#F2F2F4'], [900, 720, '#5A4A3A'], [980, 640, '#F2C14E']]) { g.fillStyle = col; N.rrect(g, x, y, 54, 30, 10); g.fill(); }
  g.fillStyle = '#6FAE5A'; N.circ(g, 1040, 560, 40); g.fill(); g.fillStyle = '#C77A4A'; g.fillRect(1020, 580, 40, 30);
}

// ---------------- light ----------------
function grade(kind, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  if (kind === 'gold' || kind === 'dusk') {
    c.globalCompositeOperation = 'multiply';
    c.fillStyle = kind === 'gold' ? 'rgba(255,214,170,0.55)' : 'rgba(255,170,150,0.55)'; c.fillRect(0, 0, W, H);
    c.globalCompositeOperation = 'lighter';
    const sx = kind === 'gold' ? 980 : 860, sy = kind === 'gold' ? 260 : 560;
    N.glow(c, sx, sy, 900, kind === 'gold' ? '#FFB060' : '#FF9050', 0.28);
    // lens flare: circles along the line from the sun through the centre
    const fl = [[0.35, 60, 0.10], [0.7, 26, 0.12], [1.15, 90, 0.06], [1.5, 40, 0.09]];
    for (const [k, r, a] of fl) { const x = sx + (W / 2 - sx) * k * 2, y = sy + (H / 2 - sy) * k * 2; c.fillStyle = 'rgba(255,210,160,' + (a * (0.8 + 0.2 * Math.sin(t * 1.3))) + ')'; N.circ(c, x, y, r); c.fill(); }
    c.globalCompositeOperation = 'source-over';
  } else {
    c.globalCompositeOperation = 'lighter'; N.glow(c, 120, 80, 900, '#FFF2D8', 0.16); c.globalCompositeOperation = 'source-over';
  }
  const vg = c.createRadialGradient(W / 2, H / 2, 620, W / 2, H / 2, 1250);
  vg.addColorStop(0, 'rgba(20,16,40,0)'); vg.addColorStop(1, 'rgba(20,16,40,' + (kind === 'dusk' ? 0.5 : 0.3) + ')');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
function speedLines(t, a) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.strokeStyle = 'rgba(255,255,255,' + a + ')'; c.lineCap = 'round';
  for (let i = 0; i < 16; i++) { const y = (i * 137 + 50) % H, x = W - ((t * 2800 + i * 331) % (W + 700)); c.lineWidth = 3 + (i % 3) * 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 200 + (i % 4) * 60, y); c.stroke(); }
}
function dim(a) { c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = 'rgba(20,20,40,' + a + ')'; c.fillRect(0, 0, W, H); }
function fade(a, col) { if (a <= 0) return; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = clamp(a); c.fillStyle = col || '#000'; c.fillRect(0, 0, W, H); c.globalAlpha = 1; }
function can(x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#E8604C'; c.strokeStyle = '#2B2033'; c.lineWidth = 2.6; N.rrect(c, -11, -30, 22, 40, 4); c.fill(); c.stroke(); c.fillStyle = '#FFFFFF'; c.fillRect(-11, -16, 22, 10); c.fillStyle = '#C9CDD4'; c.fillRect(-9, -32, 18, 4); c.restore(); }


// running street: sky (blurred scene1) + parallax layers drawn sharp in screen space; the camera tracks Rio sideways
function street(t, gy, z, speed) { // gy = ground line on screen, z = zoom of the near layers, speed = ground px/s at z=1
  CAM = [700 + t * 20, 560, 1.78]; bg(3, g => N.scene1(g, 3, R, 0));
  c.setTransform(1, 0, 0, 1, 0, 0);
  const off = t * speed;
  // far houses
  c.fillStyle = '#B9C8D8'; for (let i = -1; i < 6; i++) { const x = ((i * 300 - off * 0.25) % 1800 + 1800) % 1800 - 300; c.fillRect(x, gy - 330 * z * 0.6, 220, 330 * z * 0.6); N.poly(c, [x - 20, gy - 330 * z * 0.6, x + 240, gy - 330 * z * 0.6, x + 110, gy - 420 * z * 0.6]); c.fill(); }
  // hedge
  c.fillStyle = '#2C6E3E'; c.fillRect(0, gy - 90 * z, W, 90 * z);
  for (let i = -2; i < 30; i++) { const x = ((i * 70 * z - off * 0.7) % (W + 300) + W + 300) % (W + 300) - 150; c.fillStyle = i % 2 ? '#3E8A4E' : '#4F9A58'; N.circ(c, x, gy - 90 * z, 56 * z); c.fill(); }
  // lamp poles passing (mid layer)
  for (let i = 0; i < 3; i++) { const x = ((i * 620 - off * 0.9) % 1860 + 1860) % 1860 - 300; c.fillStyle = '#5E5866'; c.fillRect(x, gy - 620 * z, 14 * z, 620 * z); c.fillStyle = '#F2EBD8'; N.rrect(c, x - 20 * z, gy - 640 * z, 54 * z, 22 * z, 8); c.fill(); }
  // sidewalk with moving joints
  c.fillStyle = N.vgrad(c, gy, H, [[0, '#CFC8C0'], [1, '#A89F98']]); c.fillRect(0, gy, W, H - gy);
  c.fillStyle = '#8F877F'; c.fillRect(0, gy, W, 6);
  c.strokeStyle = 'rgba(90,80,80,0.35)'; c.lineWidth = 3;
  for (let i = -1; i < 12; i++) { const x = ((i * 220 * z - off) % (W + 440) + W + 440) % (W + 440) - 220; c.beginPath(); c.moveTo(x, gy); c.lineTo(x - (H - gy) * 0.5, H); c.stroke(); }
  c.fillStyle = '#8F877F'; c.fillRect(0, gy + (H - gy) * 0.55, W, 4);
}
function dust(t, x, gy, s, phase, speed) { // little puffs where the feet hit the ground
  c.setTransform(1, 0, 0, 1, 0, 0);
  const k0 = Math.floor(phase / Math.PI);
  for (let k = k0; k > k0 - 4; k--) { const age = (phase - k * Math.PI) / (phase / Math.max(t, 0.01)); if (age < 0 || age > 0.5) continue;
    const a = 0.45 * (1 - age / 0.5), px = x - age * speed * 0.9 + (k % 2 ? 20 : -10) * s;
    for (const [dx, r] of [[0, 18], [26, 13], [-20, 11]]) { c.fillStyle = 'rgba(235,228,218,' + a + ')'; N.circ(c, px + dx * s, gy - 10 * s - age * 40 * s, r * s * (1 + age * 2)); c.fill(); } }
}

// ---------------- shots ----------------
// each: (t, u, ev, q) ; q = u / ev.dur (0..1)
const two = (t, u, q, rio, milo, k = 2.2) => {
  bg(k, STATION); SINNER();
  C.drawChar(c, 865, 954, 0.88, 'rio', RIO(t, Object.assign({ look: 0.4, gaze: 1 }, rio)));
  C.drawChar(c, 1105, 950, 0.85, 'milo', MILO(t, Object.assign({ look: -0.4, gaze: -1 }, milo)));
};
const SHOT = {
  recap(t, u, e, q) { c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = N.vgrad(c, 0, H, [[0, '#FFF6E8'], [1, '#FAE2D6']]); c.fillRect(0, 0, W, H);
    C.drawChar(c, 400, 1880, 0.95, 'rio', RIO(t, { armR: 'wave', mood: 'happy', hop: u > 3 ? -Math.abs(Math.sin(u * 3)) * 8 : 0 }));
    C.drawChar(c, 690, 1880, 0.92, 'milo', MILO(t, { armL: 'wave', mood: 'happy', look: -0.3 }));
    if (e.end) fade((u - (e.dur - 0.6)) / 0.6, '#000'); },
  hook(t, u, e, q) { CAM = camAt([1000, 520, 1.25], [1040, 590, 1.75], eio(q)); bg(1, STATION); SINNER();
    C.drawChar(c, 1060, 950, 0.85, 'milo', MILO(t, { armR: 'look', mood: 'worried', look: 0.3, talk: 0 })); grade('day', t); },
  milo_phone(t, u, e, q) { CAM = camAt([1060, 520, 2.3], [1060, 470, 2.7], eio(q)); bg(3, STATION); SINNER();
    C.drawChar(c, 1060, 950, 0.85, 'milo', MILO(t, { armR: 'ear', look: 0.2, gaze: 1 })); grade('day', t); },
  rio_home(t, u, e, q) { CAM = camAt([960, 560, 1.0], [960, 540, 1.08], eio(q)); bg(4, HOME);
    c.setTransform(1, 0, 0, 1, Math.sin(t * 13) * 3, Math.sin(t * 9) * 2);
    C.drawBust(c, 540, 1990 - Math.abs(Math.sin(u * 6)) * 12, 3.0, 'rio', RIO(t, Object.assign({ armR: 'ear', mood: 'worried', look: -0.3, gaze: -1, sweat: 0.3 + u % 1 }, e.rio || {}))); grade('day', t); },
  rio_home_ok(t, u, e, q) { CAM = [960, 540, 1.1]; bg(4, HOME);
    const z = 1 + 0.05 * eo(clamp(u / 0.4)); c.setTransform(z, 0, 0, z, 540 * (1 - z), 1920 * (1 - z));
    C.drawBust(c, 540, 1990, 3.0, 'rio', RIO(t, { armR: 'fist', handR: 'thumb', mood: 'happy', look: -0.2 })); grade('day', t); },
  milo_cu(t, u, e, q) { CAM = [990, 560, 3.2]; bg(6, STATION);
    const z = lerp(1, 1.12, eo(clamp(u / 0.35))); c.setTransform(z, 0, 0, z, 540 * (1 - z), 1300 * (1 - z));
    C.drawBust(c, 540, 1990, 3.1, 'milo', MILO(t, Object.assign({ armR: 'ear', mood: 'worried', wide: true, sweat: 0.3 }, e.milo || {}))); grade('day', t); },
  feet(t, u, e, q) { // low close-up: legs + shoes hitting the pavement
    const gy = 1560, sp = 2600, ph = t * 12; street(t, gy, 2.2, sp);
    c.setTransform(1, 0, 0, 1, 0, 0); C.drawChar(c, 560, gy + 150, 5.6, 'rio', RIO(t, { pose: 'run', phase: ph, dir: 0.8, lean: 0.2 }));
    dust(t, 560, gy + 150, 2.2, ph, sp); speedLines(t, 0.35); grade('day', t); },
  milo_phone2(t, u, e, q) { CAM = camAt([1150, 640, 2.6], [1120, 600, 2.9], eio(q)); bg(4, STATION); SINNER();
    C.drawChar(c, 1060, 950, 0.85, 'milo', MILO(t, { armR: 'ear', mood: 'worried', sweat: 0.4 + u % 1, look: 0.5, gaze: 1, facing: -1 })); grade('day', t); },
  rio_run(t, u, e, q) { // side tracking shot (camera runs with him), whole body on the pavement
    const gy = 1520, sp = 1500, ph = t * 11, x = 520 + Math.sin(u * 1.3) * 30; street(t, gy, 1.0, sp);
    c.setTransform(1, 0, 0, 1, 0, 0); C.drawChar(c, x, gy + 110, 2.3, 'rio', RIO(t, { pose: 'run', phase: ph, dir: 0.8, lean: 0.2, armR: 'ear', mood: 'worried', sweat: 0.4 + (t % 1) }));
    dust(t, x, gy + 110, 1.0, ph, sp); speedLines(t, 0.4); grade('day', t); },
  milo_hurry(t, u, e, q) { CAM = camAt([990, 560, 3.2], [1010, 560, 3.4], q); bg(6, STATION);
    c.setTransform(1, 0, 0, 1, 0, 0); C.drawBust(c, 560, 1990, 3.1, 'milo', MILO(t, { armR: 'ear', mood: 'worried', wide: true, look: 0.6, gaze: 1, sweat: 0.5 + u % 1 })); grade('day', t); },
  arrive(t, u, e, q) { const tr = e.runIn || 1.3, r = clamp(u / tr); CAM = camAt([985, 560, 1.7], [985, 588, 2.1], eio(clamp(u / (tr + 0.8)))); bg(1.5, STATION); SINNER();
    C.drawChar(c, 1105, 950, 0.85, 'milo', MILO(t, { look: -0.4, gaze: -1, talk: 0 }));
    if (u < tr) C.drawChar(c, lerp(560, 865, eio(r)), 954, 0.88, 'rio', RIO(t, { pose: 'run', phase: t * 11, dir: 0.8, mood: 'worried', sweat: 0.6, talk: 0 }));
    else C.drawChar(c, 865, 954, 0.88, 'rio', RIO(t, { lean: 0.08, hop: -Math.abs(Math.sin((u - tr) * 9)) * 6, mood: 'worried', sweat: 0.6 + u % 1, look: 0.4, gaze: 1 }));
    grade('day', t); },
  milo_point(t, u, e, q) { CAM = camAt([1080, 560, 2.3], [1330, 520, 2.0], eio(clamp((u - 0.3) / 1.6))); bg(2.5, STATION); SINNER(); // pans along her finger to the empty track
    C.drawChar(c, 1020, 950, 0.85, 'milo', MILO(t, { armR: 'point', mouth: 'flat', look: 0.5, gaze: 1 })); grade('day', t); },
  rio_cu(t, u, e, q) { CAM = [860, 560, 3.2]; bg(6, STATION);
    const sh = u < 0.7 ? Math.sin(u * 60) * 8 * (1 - u / 0.7) : 0, z = lerp(1.15, 1, eo(clamp(u / 0.25)));
    c.setTransform(z, 0, 0, z, 540 * (1 - z) + sh, 1500 * (1 - z));
    C.drawBust(c, 540, 1990, 3.1, 'rio', RIO(t, { armL: 'head', armR: 'head', mood: 'worried', wide: true, mouth: 'o', sweat: 0.5 + u, blink: 0 })); grade('day', t); },
  rio_sad(t, u, e, q) { CAM = [860, 560, 3.0]; bg(6, STATION);
    c.setTransform(1, 0, 0, 1, 0, lerp(0, 40, eio(q))); C.drawBust(c, 540, 2010, 3.0, 'rio', RIO(t, { mood: 'sad', look: -0.3, tilt: -0.06, sweat: 0.2 })); grade('day', t); },
  two(t, u, e, q) { CAM = camAt(e.c0 || [985, 588, 2.1], e.c1 || [985, 570, 2.25], eio(q)); two(t, u, q, e.rio || {}, e.milo || {});
    if (e.can) can(e.can[0], e.can[1], 0.85);
    grade(e.light || 'day', t); if (e.dim) dim(e.dim); },
  milo_cu2(t, u, e, q) { CAM = [1100, 560, 3.2]; bg(6, STATION);
    c.setTransform(1, 0, 0, 1, 0, 0); C.drawBust(c, 540, 1990, 3.1, 'milo', MILO(t, e.milo || {}));
    if (e.can) can(794, 1505, 3.0); grade(e.light || 'day', t); },
  vending(t, u, e, q) { CAM = camAt([1330, 600, 2.6], [1350, 620, 3.0], eio(q)); bg(1.5, STATION); SINNER();
    C.drawChar(c, 1215, 832, 0.66, 'rio', RIO(t, { armR: 'point', facing: 1, look: 0.6, gaze: 1, mood: u > e.vd * 0.55 + 0.3 ? 'worried' : 'normal', sweat: u > e.vd * 0.55 + 0.3 ? 0.4 : 0 }));
    grade('day', t); },
  rio_cu_shy(t, u, e, q) { CAM = [1300, 600, 3.2]; bg(6, STATION);
    c.setTransform(1, 0, 0, 1, 0, 0); C.drawBust(c, 540, 1990, 3.1, 'rio', RIO(t, { mood: 'worried', blush: 1, look: -0.4, gaze: -1, sweat: 0.4 + u % 1, armR: 'chin' })); grade('day', t); },
  later(t, u, e, q) { // time passes: sky -> golden -> dusk
    CAM = camAt([960, 300, 1.6], [960, 420, 1.8], eio(q));
    bg(1, DUSK(38.0)); grade('dusk', t); fade(1 - u / 0.4, '#000'); fade((u - (e.dur - 0.35)) / 0.35, '#000'); },
  train(t, u, e, q) { // dusk platform, train sliding in behind them
    const tt = lerp(39.6, 44.6, clamp(u / (e.dur + 0.4)));
    CAM = camAt([900, 600, 1.85], [960, 620, 2.05], eio(q)); bg(1.4, DUSK(tt)); DINNER();
    C.drawChar(c, 820, 1000, 0.9, 'rio', RIO(t, { look: 0.6, gaze: 1, mood: 'normal', shade: 0.15, talk: 0 }));
    C.drawChar(c, 1080, 996, 0.87, 'milo', MILO(t, { armR: 'point', mood: 'happy', wide: true, look: 0.4, shade: 0.15 })); grade('dusk', t); fade(1 - u / 0.3, '#000'); },
  rio_go(t, u, e, q) { CAM = [900, 600, 3.0]; bg(6, DUSK(44.6));
    const z = lerp(1, 1.1, eo(clamp(u / 0.3))); c.setTransform(z, 0, 0, z, 540 * (1 - z), 1400 * (1 - z));
    C.drawBust(c, 540, 1990, 3.1, 'rio', RIO(t, { mood: 'normal', wide: true, armR: 'fist', handR: 'fist', shade: 0.15, blink: 0 })); grade('dusk', t); },
  dusk2(t, u, e, q) { CAM = camAt(e.c0 || [960, 640, 2.05], e.c1 || [960, 600, 2.2], eio(q)); bg(2.2, DUSK(44.6)); DINNER();
    const rio = Object.assign({ look: 0.4, gaze: 1, shade: 0.15 }, e.rio || {}), milo = Object.assign({ look: -0.4, gaze: -1, shade: 0.15 }, e.milo || {});
    if (rio.hopBeat && e.who === 'rio') rio.hop = -Math.max(0, Math.sin(u * 9)) * 14;
    if (milo.hopBeat && e.who === 'milo') milo.hop = -Math.max(0, Math.sin(u * 9)) * 14;
    if (rio.runMark) { rio.pose = 'run'; rio.phase = t * 10; rio.dir = 0.8; }
    C.drawChar(c, 840, 1000, 0.9, 'rio', RIO(t, rio)); C.drawChar(c, 1090, 996, 0.87, 'milo', MILO(t, milo));
    grade('dusk', t); if (e.dim) dim(e.dim);
    if (e.end) fade((u - (e.dur - 0.6)) / 0.6, '#000'); },
};
function eventAt(t) { let e = TL.ev[0]; for (const x of TL.ev) if (t >= x.st) e = x; return e; }
function draw(t) {
  const ev = eventAt(t), u = t - ev.st;
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.fillStyle = '#88A8C8'; c.fillRect(0, 0, W, H);
  SHOT[ev.shot](t, u, ev, clamp(u / ev.dur));
  c.setTransform(1, 0, 0, 1, 0, 0);
}
if (PREV) { for (const t of PREV) { draw(t); REC.emit('W ' + frame.id + ' /tmp/ok/st/p2_' + t.toFixed(2) + '.png'); } }
else { const n = Math.round(TL.dur * FPS), tags = []; for (let i = 0; i < n; i++) { POS = {}; draw(i / FPS); tags.push(POS); REC.emit('O ' + frame.id); if (i % 10 === 9) REC.flush(); }
  fs.writeFileSync(process.argv[2].replace('.json', '_tags.json'), JSON.stringify(tags)); }
REC.flush();
