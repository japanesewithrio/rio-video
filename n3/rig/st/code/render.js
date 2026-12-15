// Rio & Milo "今、出たところ" — code-drawn vertical video (1080x1920, 30 fps), raw BGRA frames via player 'O'.
// node render.js timeline.json [preview t1,t2,...]  -> op stream on stdout (pipe into player)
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
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, u) => a + (b - a) * u;
const eio = u => u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;

function env(who, t) { const a = TL.env[who]; if (!a) return 0; const i = Math.floor(t * FPS); return i >= 0 && i < a.length ? a[i] : 0; }
function talk(who, t) { // mouth: 3 levels, changes every 2 frames (anime style), from the voice loudness
  const f = Math.floor(t * FPS / 2) * 2 / FPS; const v = Math.max(env(who, f), env(who, f + 1 / FPS));
  return v < 0.12 ? 0 : v < 0.45 ? 0.45 : 0.95;
}
function blink(t, seed) { const p = 3.1 + seed * 0.7, d = (t + seed * 1.3) % p; return d < 0.16 ? Math.sin(d / 0.16 * Math.PI) : 0; }
function breathe(t, seed) { return Math.sin(t * 2.2 + seed) * 1.6; }

// world cameras ------------------------------------------------------------
function cam(wx, wy, z) { c.setTransform(z, 0, 0, z, W / 2 - wx * z, H / 2 - wy * z); }
function station(t, wx, wy, z, chars) {
  cam(wx, wy, z);
  c.save(); N.stationScene(c, t, R, 0, false); c.restore();
  cam(wx, wy, z); c.translate(30, -50);                 // stationScene's own camera at u=0
  chars();
}
function road(t, pan, chars) { // scene1, panned sideways (walking / running)
  const z = 1920 / 1080;
  c.setTransform(z, 0, 0, z, -pan * z, 0);
  c.save(); N.scene1(c, 3 + t, R, 0.0); c.restore();
  c.setTransform(1, 0, 0, 1, 0, 0);
  chars();
}
function speedLines(t, a) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.strokeStyle = 'rgba(255,255,255,' + a + ')'; c.lineCap = 'round';
  for (let i = 0; i < 14; i++) { const y = (i * 137 + 50) % H, x = W - ((t * 2600 + i * 331) % (W + 600)); c.lineWidth = 3 + (i % 3) * 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 180 + (i % 4) * 60, y); c.stroke(); }
}
function dim(a) { c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = 'rgba(20,20,40,' + a + ')'; c.fillRect(0, 0, W, H); }

// shots ------------------------------------------------------------------
// local time u = t - ev.st ; ev.who = speaker
const SHOT = {
  hook(t, u) { // Milo alone on the platform, looking at her phone, Rio not here yet
    station(t, 1050, 588, 2.1, () => {
      C.drawChar(c, 1060, 950, 0.85, 'milo', { armR: 'look', mood: 'worried', look: 0.3, blink: blink(t, 0), hop: breathe(t, 0), sway: Math.sin(t * 1.4), pony: Math.sin(t * 1.4) * 3, time: t });
    });
  },
  milo_phone(t, u) {
    station(t, 1060, 505, 2.4, () => {
      C.drawChar(c, 1060, 950, 0.85, 'milo', { armR: 'ear', talk: talk('milo', t), look: 0.2, gaze: 1, blink: blink(t, 0), hop: breathe(t, 0), sway: Math.sin(t * 1.4), pony: Math.sin(t * 1.4) * 3, time: t });
    });
  },
  rio_walk_phone(t, u, ev) {
    road(t, 200 + u / ev.dur * 300, () => {
      const bob = Math.abs(Math.sin(u * 7.5)) * -14;
      C.drawBust(c, 560, 1900 + bob, 3.0, 'rio', { armR: 'ear', talk: talk('rio', t), mood: 'normal', look: -0.4, gaze: -1, blink: blink(t, 2), time: t });
    });
  },
  milo_cu(t, u) {
    station(t, 990, 560, 3.2, () => {});
    c.setTransform(1, 0, 0, 1, 0, 0);
    C.drawBust(c, 540, 1990, 3.1, 'milo', { armR: 'ear', talk: talk('milo', t), mood: 'worried', wide: true, blink: u < 0.4 ? 0 : blink(t, 0), sway: Math.sin(t * 2), pony: Math.sin(t * 2.4) * 5, time: t, sweat: 0.3 });
  },
  rio_run(t, u, ev) {
    road(t, 80 + u / ev.dur * 1150, () => {
      const ph = t * 11;
      C.drawChar(c, 520, 1960, 2.5, 'rio', { pose: 'run', phase: ph, dir: 0.8, armR: 'ear', talk: talk('rio', t), mood: 'worried', sweat: 0.4 + (t % 1), blink: blink(t, 2), time: t });
      speedLines(t, 0.55);
    });
  },
  arrive(t, u, ev) { // train has gone; Rio runs in from the left and stops in front of Milo, panting
    const tr = ev.runIn || 1.2, q = clamp(u / tr);
    station(t, 985, 588, 2.1, () => {
      C.drawChar(c, 1105, 950, 0.85, 'milo', { armL: 'hang', armR: 'hang', look: -0.4, gaze: -1, blink: blink(t, 0), hop: breathe(t, 0), sway: Math.sin(t * 1.4), pony: Math.sin(t * 1.4) * 3, time: t, facing: 1 });
      if (u < tr) C.drawChar(c, lerp(640, 865, eio(q)), 954, 0.88, 'rio', { pose: 'run', phase: t * 11, dir: 0.8, mood: 'worried', sweat: 0.6, time: t });
      else { const pant = Math.abs(Math.sin((u - tr) * 9)) * 6;
        C.drawChar(c, 865, 954, 0.88, 'rio', { armL: 'hang', armR: 'hang', lean: 0.08, hop: -pant, mood: 'worried', talk: talk('rio', t), sweat: 0.6 + u % 1, look: 0.4, gaze: 1, blink: blink(t, 2), time: t }); }
    });
  },
  milo_point(t, u) {
    station(t, 1110, 553, 2.2, () => {
      C.drawChar(c, 1020, 950, 0.85, 'milo', { armR: 'point', armL: 'hang', mouth: 'flat', talk: talk('milo', t), look: 0.5, gaze: 1, blink: blink(t, 0), hop: breathe(t, 0), sway: Math.sin(t * 1.4), pony: Math.sin(t * 1.4) * 3, time: t });
    });
  },
  rio_cu(t, u) {
    station(t, 860, 560, 3.2, () => {});
    c.setTransform(1, 0, 0, 1, 0, 0);
    const shake = u < 0.6 ? Math.sin(u * 60) * 6 * (1 - u / 0.6) : 0;
    C.drawBust(c, 540 + shake, 1990, 3.1, 'rio', { armL: 'head', armR: 'head', mood: 'worried', wide: true, talk: talk('rio', t), mouth: 'o', sweat: 0.5 + u, blink: 0, time: t });
  },
  two(t, u, ev) {
    const s = ev.who;
    station(t, 985, 588, 2.1, () => {
      const rio = Object.assign({ armL: 'hang', armR: 'hang', look: 0.4, gaze: 1, talk: talk('rio', t), blink: blink(t, 2), hop: breathe(t, 2), time: t }, ev.rio || {});
      const milo = Object.assign({ armL: 'hang', armR: 'hang', look: -0.4, gaze: -1, talk: talk('milo', t), blink: blink(t, 0), hop: breathe(t, 0), sway: Math.sin(t * 1.4), pony: Math.sin(t * 1.4) * 3, time: t }, ev.milo || {});
      if (rio.hopBeat && s === 'rio') rio.hop = -Math.max(0, Math.sin(u * 9)) * 14;
      if (milo.hopBeat && s === 'milo') milo.hop = -Math.max(0, Math.sin(u * 9)) * 14;
      C.drawChar(c, 865, 954, 0.88, 'rio', rio);
      C.drawChar(c, 1105, 950, 0.85, 'milo', milo);
    });
    if (ev.dim) dim(ev.dim);
  },
};

function eventAt(t) { let e = TL.ev[0]; for (const x of TL.ev) if (t >= x.st) e = x; return e; }
function draw(t) {
  const ev = eventAt(t);
  c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = '#9CC8EE'; c.fillRect(0, 0, W, H);
  SHOT[ev.shot](t, t - ev.st, ev);
  c.setTransform(1, 0, 0, 1, 0, 0);
}
if (PREV) {
  for (const t of PREV) { draw(t); REC.emit('W ' + frame.id + ' /tmp/ok/st/pv_' + t.toFixed(2) + '.png'); }
} else {
  const n = Math.round(TL.dur * FPS);
  for (let i = 0; i < n; i++) { draw(i / FPS); REC.emit('O ' + frame.id); if (i % 10 === 9) REC.flush(); }
}
REC.flush();
