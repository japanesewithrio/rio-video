(function (root) {
'use strict';
const DUR = 77;
const P = { sky: '#8EC3E6', cream: '#F4E6C8', orange: '#E8663A', green: '#3E9A4F', yellow: '#F2C14E', violet: '#2A2550', navy: '#121A30' };

// ---------- helpers ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const eio = x => 0.5 - 0.5 * Math.cos(Math.PI * clamp(x));
const sm = x => { x = clamp(x); return x * x * (3 - 2 * x); };
function rng(s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const HC = {};
function hx(c) { if (Array.isArray(c)) return c; let r = HC[c]; if (r) return r; if (c[0] === 'r') { r = c.slice(c.indexOf('(') + 1, -1).split(',').slice(0, 3).map(Number); HC[c] = r; return r; } const s = c.replace('#', ''); r = [parseInt(s.slice(0, 2), 16), parseInt(s.slice(2, 4), 16), parseInt(s.slice(4, 6), 16)]; HC[c] = r; return r; }
function mixA(a, b, t) { a = hx(a); b = hx(b); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
function css(c, al) { c = hx(c); return al === undefined ? 'rgb(' + (c[0] | 0) + ',' + (c[1] | 0) + ',' + (c[2] | 0) + ')' : 'rgba(' + (c[0] | 0) + ',' + (c[1] | 0) + ',' + (c[2] | 0) + ',' + al.toFixed(3) + ')'; }
function mix(a, b, t, al) { return css(mixA(a, b, t), al); }
function noise1(x, seed) { // smooth value noise
  const i = Math.floor(x), f = x - i; const h = n => { const s = Math.sin((n + seed * 57.13) * 127.1) * 43758.5453; return s - Math.floor(s); };
  const u = f * f * (3 - 2 * f); return lerp(h(i), h(i + 1), u) * 2 - 1;
}
function ell(c, x, y, rx, ry, rot) { c.beginPath(); c.ellipse(x, y, Math.max(0.01, rx), Math.max(0.01, ry), rot || 0, 0, Math.PI * 2); }
function circ(c, x, y, r) { c.beginPath(); c.arc(x, y, Math.max(0.01, r), 0, Math.PI * 2); }
function poly(c, pts) { c.beginPath(); c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]); c.closePath(); }
function rrect(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.lineTo(x + w - r, y); c.quadraticCurveTo(x + w, y, x + w, y + r); c.lineTo(x + w, y + h - r); c.quadraticCurveTo(x + w, y + h, x + w - r, y + h); c.lineTo(x + r, y + h); c.quadraticCurveTo(x, y + h, x, y + h - r); c.lineTo(x, y + r); c.quadraticCurveTo(x, y, x + r, y); c.closePath(); }
function vgrad(c, y0, y1, stops) { const g = c.createLinearGradient(0, y0, 0, y1); for (const s of stops) g.addColorStop(s[0], s[1]); return g; }
function glow(c, x, y, r, col, a) { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, css(col, a)); g.addColorStop(0.35, css(col, a * 0.45)); g.addColorStop(1, css(col, 0)); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); }
function wire(c, x1, y1, x2, y2, sag, col, w) { c.beginPath(); for (let i = 0; i <= 40; i++) { const u = i / 40; const x = lerp(x1, x2, u), y = lerp(y1, y2, u) + sag * 4 * u * (1 - u); i ? c.lineTo(x, y) : c.moveTo(x, y); } c.strokeStyle = col; c.lineWidth = w; c.stroke(); }
function wireAt(x1, y1, x2, y2, sag, u) { return [lerp(x1, x2, u), lerp(y1, y2, u) + sag * 4 * u * (1 - u)]; }

// ---------- renderer ----------
function Renderer(opts) {
  const R = this;
  R.make = opts.makeCanvas; R.Path2D = opts.Path2D; R.W = opts.width; R.H = opts.height; R.k = R.W / 1920;
  R.glyphs = {};
  for (const ch in opts.glyphs) R.glyphs[ch] = { p: new R.Path2D(opts.glyphs[ch].d), w: opts.glyphs[ch].w };
  R.layer = R.make(R.W, R.H); R.tmp = R.make(R.W, R.H);
  R.sprites = {};
  buildSprites(R);
  buildData(R);
}

function sprite(R, key, w, h, fn) { // logical size w,h ; fn(ctx) draws in logical coords
  const cv = R.make(Math.ceil(w * R.k) + 2, Math.ceil(h * R.k) + 2); const c = cv.getContext('2d'); c.scale(R.k, R.k); fn(c); R.sprites[key] = { cv, w, h }; return R.sprites[key];
}
function drawSprite(c, s, x, y, sc) { sc = sc || 1; c.drawImage(s.cv, x, y, s.w * sc, s.h * sc); }

function cloudCircles(seed, w, h) {
  const r = rng(seed), out = [];
  const nb = Math.max(4, Math.round(w / 70));
  for (let i = 0; i < nb; i++) { const x = -w / 2 + (i + 0.5) * w / nb + (r() - 0.5) * 30; const rad = (40 + r() * 40) * (w / 700 + 0.4); out.push([x, -rad * 0.55, rad]); }
  const nt = Math.max(3, Math.round(h / 38));
  for (let i = 0; i < nt; i++) { const f = i / (nt - 1); const ww = w * 0.42 * (1 - f * 0.6); const x = (r() - 0.5) * ww * 1.5 + Math.sin(f * 2.5 + seed) * w * 0.04; const rad = (55 + r() * 55) * (1 - f * 0.5) * (w / 800 + 0.35); const y = -40 - f * (h - rad - 40); out.push([x, y, rad]); }
  return out;
}
function makeCloud(R, key, seed, w, h, cols) {
  const circles = cloudCircles(seed, w, h);
  let x0 = 1e9, x1 = -1e9, y0 = 1e9;
  for (const [x, y, r] of circles) { x0 = Math.min(x0, x - r); x1 = Math.max(x1, x + r); y0 = Math.min(y0, y - r); }
  const bw = x1 - x0 + 8, bh = -y0 + 8;
  const s = sprite(R, key, bw, bh, c => {
    c.translate(-x0 + 4, -y0 + 4);
    c.save(); c.beginPath(); c.rect(x0 - 10, y0 - 10, bw + 20, -y0 + 10); c.clip();
    c.fillStyle = cols.shade; c.beginPath(); for (const [x, y, r] of circles) { c.moveTo(x + r, y); c.arc(x, y, r, 0, Math.PI * 2); } c.fill();
    c.beginPath(); for (const [x, y, r] of circles) { c.moveTo(x + r, y); c.arc(x, y, r, 0, Math.PI * 2); } c.clip();
    c.fillStyle = cols.mid; c.beginPath(); for (const [x, y, r] of circles) { const xx = x - r * 0.16, yy = y - r * 0.22, rr = r * 0.86; c.moveTo(xx + rr, yy); c.arc(xx, yy, rr, 0, Math.PI * 2); } c.fill();
    c.globalAlpha = 0.75; c.fillStyle = cols.lit; c.beginPath(); for (const [x, y, r] of circles) { if (y > -60) continue; const xx = x - r * 0.24, yy = y - r * 0.3, rr = r * 0.74; c.moveTo(xx + rr, yy); c.arc(xx, yy, rr, 0, Math.PI * 2); } c.fill(); c.globalAlpha = 1;
    c.restore();
  });
  s.ox = x0 - 4; s.oy = y0 - 4; // draw at (x+ox, base+oy)
  return s;
}
function putCloud(c, s, x, base, sc, a, sy) { sc = sc || 1; sy = sy || 1; if (a !== undefined) c.globalAlpha = a; c.drawImage(s.cv, x + s.ox * sc, base + s.oy * sc * sy, s.w * sc, s.h * sc * sy); c.globalAlpha = 1; }

function buildSprites(R) {
  const day = { shade: '#B4C3DA', mid: '#F4E6C8', lit: '#FFFBF1' };
  makeCloud(R, 'c1big', 11, 1000, 760, day);
  makeCloud(R, 'c1left', 23, 560, 400, day);
  makeCloud(R, 'c1s1', 5, 300, 110, day);
  makeCloud(R, 'c1s2', 8, 380, 130, day);
  makeCloud(R, 'c2a', 31, 700, 440, { shade: '#B9C3D6', mid: '#F4E6C8', lit: '#FFFBF1' });
  makeCloud(R, 'c2b', 37, 420, 250, { shade: '#BAC4D6', mid: '#F4E6C8', lit: '#FFFBF1' });
  const gold = { shade: '#C98390', mid: '#F6CE8E', lit: '#FFEBC0' };
  makeCloud(R, 'c3a', 41, 640, 260, gold);
  makeCloud(R, 'c3b', 43, 520, 200, gold);
  makeCloud(R, 'c3c', 47, 300, 120, gold);
  const dusk = { shade: '#4A3A6A', mid: '#B85E66', lit: '#EE8E5E' };
  makeCloud(R, 'c4a', 51, 600, 220, dusk);
  makeCloud(R, 'c4b', 53, 440, 170, dusk);
  // crescent moon
  sprite(R, 'moon', 140, 140, c => {
    circ(c, 70, 70, 52); c.fillStyle = '#FBF1D6'; c.fill();
    c.globalCompositeOperation = 'destination-out'; circ(c, 94, 56, 48); c.fill(); c.globalCompositeOperation = 'source-over';
  });
}

function buildData(R) {
  const r = rng(99);
  R.stars = []; for (let i = 0; i < 160; i++) R.stars.push([r() * 1920, r() * 560, 0.6 + r() * 1.6, r() * 6.28, 0.5 + r() * 2]);
  R.flies = []; for (let i = 0; i < 30; i++) R.flies.push({ x: 80 + r() * 1760, y: 560 + r() * 420, ph: r() * 10, sp: 0.6 + r() * 0.8, s: r() * 100 });
  R.tufts = []; for (let i = 0; i < 70; i++) R.tufts.push([r(), r(), r()]);
  R.cans = []; const cc = [P.orange, P.green, P.yellow, P.sky, '#D9534F', P.violet, '#F4E6C8', '#6CB4E8'];
  for (let i = 0; i < 18; i++) R.cans.push(cc[Math.floor(r() * cc.length)]);
  R.treesS1 = []; for (let x = -40; x < 1980; x += 34 + r() * 30) R.treesS1.push([x, 30 + r() * 70, 40 + r() * 55]);
}

// ---------- text via glyph outlines ----------
function text(R, c, str, x, y, size, col, align, track) {
  track = track || 0; let w = 0; for (const ch of str) { const g = R.glyphs[ch]; w += (g ? g.w : 300) * size / 1000 + track; } w -= track;
  let cx = align === 'center' ? x - w / 2 : x; c.fillStyle = col;
  for (const ch of str) { const g = R.glyphs[ch]; if (g) { c.save(); c.translate(cx, y); c.scale(size / 1000, size / 1000); c.fill(g.p); c.restore(); } cx += (g ? g.w : 300) * size / 1000 + track; }
}

// ======================= CHARACTERS =======================
const G = { skin: '#FBE2CF', skinS: '#EEBEA6', hair: '#2E2442', hairS: '#221A34', hairHi: '#5A4878', blouse: '#FBF8F1', blouseS: '#D8D4E4', collar: '#2A2550', ribbon: P.orange, ribbonS: '#BF4E2A', skirt: '#2F2B58', skirtS: '#221F44', sock: '#2A2550', shoe: '#4A2E24', line: '#2B2033', eye: '#3A2645', iris: '#9A5B48', blush: '#F4978C' };
function gc(name, sh) { return sh ? mix(G[name], '#3A3058', sh) : G[name]; }

function drawGirlSeated(c, x, y, s, st) {
  const sh = st.shade || 0, lw = 2.6;
  c.save(); c.translate(x, y); c.scale(s, s);
  c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = G.line; c.lineWidth = lw;
  const sway = st.sway || 0;
  // back hair
  c.save(); c.translate(0, -190); c.rotate(st.tilt || 0); c.translate(0, 190);
  c.fillStyle = gc('hair', sh); c.beginPath(); c.moveTo(0, -318);
  c.bezierCurveTo(-76, -312, -80, -250, -76, -206); c.quadraticCurveTo(-74, -186, -60 + sway * 3, -178); c.lineTo(60 + sway * 3, -178); c.quadraticCurveTo(74, -186, 76, -206); c.bezierCurveTo(80, -250, 76, -312, 0, -318); c.fill(); c.stroke();
  c.restore();
  // lower legs
  for (const sx of [-1, 1]) {
    const ph = st.swing + (sx > 0 ? Math.PI : 0); const fw = Math.sin(ph);
    const L = 104 - Math.max(0, fw) * 16 + Math.max(0, -fw) * 4; const kx = sx * 23, ky = 6;
    const fx = sx * 26 + fw * sx * 2, fy = ky + L;
    c.lineWidth = 22 + lw * 2; c.strokeStyle = G.line; c.beginPath(); c.moveTo(kx, ky); c.lineTo(fx, fy - 6); c.stroke();
    c.lineWidth = 22; c.strokeStyle = gc('skin', sh); c.beginPath(); c.moveTo(kx, ky); c.lineTo(fx, fy - 6); c.stroke();
    c.strokeStyle = gc('sock', sh); c.lineWidth = 23; c.beginPath(); c.moveTo(lerp(kx, fx, 0.5), lerp(ky, fy, 0.5)); c.lineTo(fx, fy - 6); c.stroke();
    const fs = 1 + Math.max(0, fw) * 0.18;
    c.fillStyle = gc('shoe', sh); c.strokeStyle = G.line; c.lineWidth = lw; rrect(c, fx - 15 * fs, fy - 10, 30 * fs, 17 * fs, 7); c.fill(); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.25)'; ell(c, fx - 5, fy - 4, 6 * fs, 2.5); c.fill();
  }
  c.lineWidth = lw; c.strokeStyle = G.line;
  // skirt
  c.fillStyle = gc('skirt', sh); c.beginPath(); c.moveTo(-38, -74); c.lineTo(38, -74); c.lineTo(66, 16); c.quadraticCurveTo(0, 24, -66, 16); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle = gc('skirtS', sh); c.lineWidth = 2.5; for (const px of [-0.66, -0.33, 0, 0.33, 0.66]) { c.beginPath(); c.moveTo(px * 38, -70); c.lineTo(px * 64, 16); c.stroke(); }
  c.fillStyle = gc('skirtS', sh); poly(c, [12, -74, 38, -74, 66, 16, 30, 20]); c.globalAlpha = 0.35; c.fill(); c.globalAlpha = 1;
  // torso
  c.strokeStyle = G.line; c.lineWidth = lw;
  c.fillStyle = gc('blouse', sh); c.beginPath(); c.moveTo(-50, -172); c.lineTo(50, -172); c.lineTo(41, -74); c.lineTo(-41, -74); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = gc('blouseS', sh); poly(c, [22, -150, 50, -172, 41, -74, 26, -74]); c.fill();
  // sleeves
  for (const sx of [-1, 1]) { c.fillStyle = gc(sx > 0 ? 'blouseS' : 'blouse', sh); c.beginPath(); c.moveTo(sx * 44, -172); c.quadraticCurveTo(sx * 68, -168, sx * 70, -122); c.lineTo(sx * 50, -118); c.lineTo(sx * 44, -150); c.closePath(); c.fill(); c.stroke(); }
  // collar lapels + dickey
  c.fillStyle = gc('blouse', sh); poly(c, [-20, -176, 20, -176, 0, -124]); c.fill();
  c.fillStyle = gc('collar', sh);
  for (const sx of [-1, 1]) { poly(c, [sx * 52, -170, sx * 20, -178, 0, -122, sx * 16, -112, sx * 46, -150]); c.fill(); c.stroke(); }
  c.strokeStyle = G.blouse; c.lineWidth = 2.4; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(sx * 46, -160); c.lineTo(sx * 13, -116); c.stroke(); }
  c.strokeStyle = G.line; c.lineWidth = lw;
  // forearms + hands on lap
  for (const sx of [-1, 1]) {
    c.lineWidth = 16 + lw * 2; c.strokeStyle = G.line; c.beginPath(); c.moveTo(sx * 60, -122); c.quadraticCurveTo(sx * 58, -70, sx * 18, -46); c.stroke();
    c.lineWidth = 16; c.strokeStyle = gc('skin', sh); c.beginPath(); c.moveTo(sx * 60, -122); c.quadraticCurveTo(sx * 58, -70, sx * 18, -46); c.stroke();
  }
  c.fillStyle = gc('skin', sh); c.lineWidth = lw; c.strokeStyle = G.line; ell(c, -10, -44, 15, 11); c.fill(); c.stroke(); ell(c, 10, -46, 15, 11); c.fill(); c.stroke();
  // ribbon
  c.fillStyle = gc('ribbon', sh);
  poly(c, [0, -122, -26, -136, -30, -110]); c.fill(); c.stroke(); poly(c, [0, -122, 26, -136, 30, -110]); c.fill(); c.stroke();
  const fl = Math.sin(st.time * 2.1) * 3;
  poly(c, [-4, -120, -14 + fl, -86, -4 + fl, -90, 0, -118]); c.fill(); c.stroke(); poly(c, [4, -120, 14 + fl, -88, 6 + fl, -92, 0, -118]); c.fill(); c.stroke();
  c.fillStyle = gc('ribbonS', sh); ell(c, 0, -122, 7, 7); c.fill(); c.stroke();
  // neck
  c.fillStyle = gc('skin', sh); c.fillRect(-11, -198, 22, 26); c.beginPath(); c.moveTo(-11, -198); c.lineTo(-11, -176); c.moveTo(11, -198); c.lineTo(11, -176); c.stroke();
  c.fillStyle = gc('skinS', sh); poly(c, [-11, -196, 11, -196, 11, -186, -11, -182]); c.fill();
  // head
  c.save(); c.translate(0, -190); c.rotate(st.tilt || 0); c.translate(0, 190);
  const lk = (st.look || 0) * 7;
  c.fillStyle = gc('skin', sh); c.beginPath(); c.moveTo(-54, -268); c.bezierCurveTo(-56, -222, -42, -198, 0 + lk * 0.3, -184); c.bezierCurveTo(42, -198, 56, -222, 54, -268); c.quadraticCurveTo(0, -300, -54, -268); c.fill(); c.stroke();
  // blush
  c.fillStyle = css(G.blush, 0.5); ell(c, -32 + lk, -212, 11, 5.5); c.fill(); ell(c, 32 + lk, -212, 11, 5.5); c.fill();
  c.strokeStyle = css('#E9776C', 0.7); c.lineWidth = 1.5; for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) { const bx = sx * 32 + lk - 6 + i * 5; c.beginPath(); c.moveTo(bx, -209); c.lineTo(bx + 3, -215); c.stroke(); }
  // eyes
  const bl = clamp(st.blink || 0);
  for (const sx of [-1, 1]) {
    const ex = sx * 22 + lk, ey = -229;
    if (bl > 0.85) { c.strokeStyle = G.eye; c.lineWidth = 3.2; c.beginPath(); c.moveTo(ex - 12, ey - 1); c.quadraticCurveTo(ex, ey + 6, ex + 12, ey - 1); c.stroke(); continue; }
    const ry = 14 * (1 - bl);
    c.save(); ell(c, ex, ey, 11, ry); c.clip();
    c.fillStyle = G.eye; c.fillRect(ex - 12, ey - 15, 24, 30);
    c.fillStyle = G.iris; ell(c, ex + lk * 0.15, ey + 6, 9, 8); c.fill();
    c.fillStyle = '#1E1426'; ell(c, ex + lk * 0.15, ey + 1, 4.5, 6); c.fill();
    c.fillStyle = '#FFFFFF'; circ(c, ex + 4 + lk * 0.1, ey - 6, 4.2); c.fill(); circ(c, ex - 4, ey + 7, 2); c.fill();
    c.restore();
    c.strokeStyle = G.eye; c.lineWidth = 3.6; c.beginPath(); c.moveTo(ex - 13, ey - ry + 2); c.quadraticCurveTo(ex, ey - ry - 4, ex + 13, ey - ry + 1); c.stroke();
    c.lineWidth = 2; c.beginPath(); c.moveTo(ex + sx * 11, ey - ry + 2); c.lineTo(ex + sx * 15, ey - ry); c.stroke();
  }
  // nose + mouth
  c.strokeStyle = '#D99C88'; c.lineWidth = 2; c.beginPath(); c.moveTo(lk * 1.1 + 1, -217); c.lineTo(lk * 1.1 + 3, -214); c.stroke();
  c.strokeStyle = '#B5564F'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(-5 + lk, -201); c.quadraticCurveTo(lk, -198, 5 + lk, -201); c.stroke();
  // side locks
  c.fillStyle = gc('hair', sh); c.strokeStyle = G.line; c.lineWidth = lw;
  for (const sx of [-1, 1]) { const tip = sway * 2.5 * sx; c.beginPath(); c.moveTo(sx * 60, -276); c.quadraticCurveTo(sx * 64, -230, sx * 54 + tip, -190); c.quadraticCurveTo(sx * 46, -214, sx * 44, -262); c.closePath(); c.fill(); c.stroke(); }
  // bangs
  c.beginPath(); c.moveTo(-62, -262); c.bezierCurveTo(-66, -312, -30, -330, 0, -330); c.bezierCurveTo(30, -330, 66, -312, 62, -262);
  const pts = [[48, -262], [38, -252], [30, -266], [18, -248], [8, -264], [0, -246], [-10, -264], [-20, -250], [-30, -266], [-40, -252], [-50, -262]];
  for (const [px, py] of pts) c.lineTo(px + lk * 0.4, py); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle = gc('hairHi', sh); c.lineWidth = 5; c.beginPath(); c.arc(lk * 0.3, -258, 52, -2.55, -2.05); c.stroke(); c.beginPath(); c.arc(lk * 0.3, -258, 52, -1.75, -1.45); c.stroke(); c.beginPath(); c.arc(lk * 0.3, -258, 52, -1.15, -0.75); c.stroke();
  c.restore();
  c.restore();
}

function drawSuitcaseFront(c, x, y, w, h, sh) { // front-facing upright; x,y = bottom center
  const O = mix(P.orange, '#3A3058', sh || 0), OS = mix('#B94A28', '#3A3058', sh || 0), OL = mix('#F59A70', '#3A3058', sh || 0);
  c.lineJoin = 'round'; c.strokeStyle = G.line; c.lineWidth = 2.6;
  c.fillStyle = '#2B2530'; circ(c, x - w * 0.36, y - 2, 7); c.fill(); circ(c, x + w * 0.36, y - 2, 7); c.fill();
  c.strokeStyle = '#7C7C86'; c.lineWidth = 5; c.beginPath(); c.moveTo(x - 16, y - h); c.lineTo(x - 16, y - h - 14); c.lineTo(x + 16, y - h - 14); c.lineTo(x + 16, y - h); c.stroke();
  c.strokeStyle = G.line; c.lineWidth = 2.6;
  c.fillStyle = O; rrect(c, x - w / 2, y - h - 4, w, h, 12); c.fill(); c.stroke();
  c.fillStyle = OS; rrect(c, x + w * 0.22, y - h - 4, w * 0.28, h, 10); c.fill();
  c.fillStyle = OL; rrect(c, x - w / 2 + 6, y - h + 2, w * 0.2, h - 14, 8); c.globalAlpha = 0.7; c.fill(); c.globalAlpha = 1;
  c.strokeStyle = css(OS, 0.9); c.lineWidth = 3; for (const f of [0.33, 0.66]) { c.beginPath(); c.moveTo(x - w / 2 + 4, y - h - 4 + h * f); c.lineTo(x + w / 2 - 4, y - h - 4 + h * f); c.stroke(); }
  c.fillStyle = mix('#F4E6C8', '#3A3058', sh || 0); circ(c, x - w * 0.14, y - h * 0.52, w * 0.13); c.fill();
  c.fillStyle = mix(P.green, '#3A3058', sh || 0); circ(c, x - w * 0.14, y - h * 0.52, w * 0.07); c.fill();
}

function drawGirlBack(c, x, y, s, st) { // origin: feet on ground
  const lw = 2.6, p = st.walk, bob = -Math.abs(Math.sin(p)) * 4;
  c.save(); c.translate(x, y); c.scale(s, s); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = G.line; c.lineWidth = lw;
  // shadow
  c.fillStyle = 'rgba(30,24,50,0.28)'; ell(c, 0, 2, 44, 9); c.fill();
  c.translate(0, bob);
  // legs
  for (const sx of [-1, 1]) {
    const lift = Math.max(0, Math.sin(p + (sx > 0 ? Math.PI : 0))); const fy = -lift * 14, fx = sx * 12;
    c.lineWidth = 17 + lw * 2; c.strokeStyle = G.line; c.beginPath(); c.moveTo(sx * 13, -104); c.lineTo(fx, fy - 10); c.stroke();
    c.lineWidth = 17; c.strokeStyle = G.skin; c.beginPath(); c.moveTo(sx * 13, -104); c.lineTo(fx, fy - 10); c.stroke();
    c.strokeStyle = G.sock; c.lineWidth = 18; c.beginPath(); c.moveTo(lerp(sx * 13, fx, 0.55), lerp(-104, fy, 0.55)); c.lineTo(fx, fy - 10); c.stroke();
    c.fillStyle = G.shoe; c.strokeStyle = G.line; c.lineWidth = lw; rrect(c, fx - 11, fy - 14, 22, 15 - lift * 4, 6); c.fill(); c.stroke();
  }
  c.strokeStyle = G.line; c.lineWidth = lw;
  // skirt
  const sw = Math.sin(p) * 3;
  c.fillStyle = G.skirt; c.beginPath(); c.moveTo(-31, -170); c.lineTo(31, -170); c.lineTo(48 + sw, -98); c.quadraticCurveTo(0, -92, -48 + sw, -98); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle = G.skirtS; c.lineWidth = 2.4; for (const f of [-0.6, -0.2, 0.2, 0.6]) { c.beginPath(); c.moveTo(f * 31, -166); c.lineTo(f * 48 + sw, -98); c.stroke(); }
  c.strokeStyle = G.line; c.lineWidth = lw;
  // left arm swinging (screen left)
  const aw = Math.sin(p) * 10;
  c.lineWidth = 13 + lw * 2; c.beginPath(); c.moveTo(-40, -238); c.quadraticCurveTo(-50, -200, -46 + aw, -160); c.stroke();
  c.lineWidth = 13; c.strokeStyle = G.skin; c.beginPath(); c.moveTo(-40, -238); c.quadraticCurveTo(-50, -200, -46 + aw, -160); c.stroke();
  // right arm to handle
  const hxl = st.hand ? st.hand[0] : 60, hyl = st.hand ? st.hand[1] : -150;
  c.strokeStyle = G.line; c.lineWidth = 13 + lw * 2; c.beginPath(); c.moveTo(40, -238); c.quadraticCurveTo(52, -200, hxl, hyl); c.stroke();
  c.strokeStyle = G.skin; c.lineWidth = 13; c.beginPath(); c.moveTo(40, -238); c.quadraticCurveTo(52, -200, hxl, hyl); c.stroke();
  c.strokeStyle = G.line; c.lineWidth = lw;
  // torso (back)
  c.fillStyle = G.blouse; c.beginPath(); c.moveTo(-40, -248); c.lineTo(40, -248); c.lineTo(30, -168); c.lineTo(-30, -168); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = G.blouseS; poly(c, [14, -200, 36, -214, 30, -168, 12, -168]); c.fill();
  for (const sx of [-1, 1]) { c.fillStyle = G.blouse; c.beginPath(); c.moveTo(sx * 34, -250); c.quadraticCurveTo(sx * 54, -246, sx * 52, -212); c.lineTo(sx * 38, -210); c.closePath(); c.fill(); c.stroke(); }
  // sailor collar back flap
  c.fillStyle = G.collar; c.beginPath(); c.moveTo(-42, -250); c.lineTo(42, -250); c.lineTo(38, -202); c.lineTo(-38, -202); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle = G.blouse; c.lineWidth = 2.2; for (const ins of [6, 11]) { c.beginPath(); c.moveTo(-42 + ins, -250); c.lineTo(-38 + ins, -202 - 0 + ins * 0); c.lineTo(38 - ins, -202); c.lineTo(42 - ins, -250); c.stroke(); }
  c.strokeStyle = G.line; c.lineWidth = lw;
  // neck
  c.fillStyle = G.skinS; c.fillRect(-9, -266, 18, 18);
  // hair back
  const hs = Math.sin(p * 2) * 2;
  c.fillStyle = G.hair; c.beginPath(); c.moveTo(0, -340); c.bezierCurveTo(-52, -338, -54, -290, -50, -262); c.quadraticCurveTo(-44, -254 + hs, -30, -258); c.quadraticCurveTo(-15, -252 - hs, 0, -257); c.quadraticCurveTo(15, -252 + hs, 30, -258); c.quadraticCurveTo(44, -254 - hs, 50, -262); c.bezierCurveTo(54, -290, 52, -338, 0, -340); c.fill(); c.stroke();
  c.strokeStyle = G.hairHi; c.lineWidth = 5; c.beginPath(); c.arc(0, -300, 36, -2.6, -1.9); c.stroke(); c.beginPath(); c.arc(0, -300, 36, -1.5, -1.1); c.stroke();
  c.restore();
}

function drawSuitcaseTilted(c, x, y, s, tilt) { // x,y wheel contact; tilt radians (negative leans left)
  c.save(); c.translate(x, y); c.scale(s, s); c.rotate(tilt); c.lineJoin = 'round'; c.strokeStyle = G.line; c.lineWidth = 2.6;
  const w = 110, h = 160;
  c.strokeStyle = '#8A8A96'; c.lineWidth = 6; c.beginPath(); c.moveTo(-18, -h); c.lineTo(-18, -h - 110); c.moveTo(18, -h); c.lineTo(18, -h - 110); c.stroke();
  c.strokeStyle = G.line; c.lineWidth = 2.6; c.fillStyle = '#3A3440'; rrect(c, -26, -h - 124, 52, 16, 7); c.fill(); c.stroke();
  c.fillStyle = P.orange; rrect(c, -w / 2, -h - 6, w, h, 12); c.fill(); c.stroke();
  c.fillStyle = '#C24E2B'; rrect(c, w * 0.2, -h - 6, w * 0.3, h, 10); c.fill();
  c.fillStyle = '#F59A70'; c.globalAlpha = 0.7; rrect(c, -w / 2 + 6, -h, w * 0.2, h - 16, 8); c.fill(); c.globalAlpha = 1;
  c.strokeStyle = '#B54828'; c.lineWidth = 3; for (const f of [0.33, 0.66]) { c.beginPath(); c.moveTo(-w / 2 + 4, -h - 6 + h * f); c.lineTo(w / 2 - 4, -h - 6 + h * f); c.stroke(); }
  c.fillStyle = P.cream; circ(c, -16, -h * 0.55, 15); c.fill(); c.fillStyle = P.green; circ(c, -16, -h * 0.55, 8); c.fill();
  c.fillStyle = '#2B2530'; circ(c, -w * 0.36, -2, 8); c.fill(); circ(c, w * 0.36, -2, 8); c.fill();
  c.restore();
  // returns handle top position in world
  const hx = x + Math.sin(tilt) * (160 + 116) * s, hy = y - Math.cos(tilt) * (160 + 116) * s;
  return [hx, hy];
}

// ======================= SCENE 1: sky, clouds, wires, birds =======================
function sparrow(c, x, y, s, ph, col) {
  c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col;
  ell(c, 0, -9, 11, 8.5, -0.15); c.fill(); circ(c, 8, -17 + Math.sin(ph) * 1.2, 6.5); c.fill();
  poly(c, [-8, -8, -22, 0, -19, 3, -6, -3]); c.fill(); poly(c, [13, -18, 19, -16, 13, -14]); c.fill();
  c.fillStyle = 'rgba(255,255,255,0.8)'; circ(c, 10, -18 + Math.sin(ph) * 1.2, 1.3); c.fill();
  c.restore();
}
function flyer(c, x, y, s, ph, col, swallow) {
  c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col; c.strokeStyle = col; c.lineCap = 'round';
  const wv = Math.sin(ph) * 12;
  ell(c, 0, 0, 10, 5); c.fill();
  c.lineWidth = 4; c.beginPath(); c.moveTo(-2, -1); c.quadraticCurveTo(-10, -8 - wv, -22, -2 - wv * 1.4); c.moveTo(2, -1); c.quadraticCurveTo(10, -8 - wv, 22, -2 - wv * 1.4); c.stroke();
  if (swallow) { c.lineWidth = 2.5; c.beginPath(); c.moveTo(8, 1); c.lineTo(20, 6); c.moveTo(8, 1); c.lineTo(19, -2); c.stroke(); }
  c.restore();
}

function scene1(c, t, R, u) {
  const e = eio(u), T = lerp(-70, 110, e);
  c.fillStyle = vgrad(c, 0, 1080, [[0, '#4D93CB'], [0.5, P.sky], [1, '#D6EBF3']]); c.fillRect(0, 0, 1920, 1080);
  glow(c, 240, 70 - T * 0.15, 620, '#FFFFFF', 0.55);
  const d1 = -T * 0.25, d2 = -T * 0.45;
  putCloud(c, R.sprites.c1s1, 300 + t * 5, 860 + d1, 1, 0.9);
  putCloud(c, R.sprites.c1s2, 1720 + t * 4, 830 + d1, 1, 0.9);
  putCloud(c, R.sprites.c1left, 330 + t * 7, 930 + d2, 1);
  putCloud(c, R.sprites.c1big, 1120 + t * 6, 960 + d2, 1);
  // trees
  const ty = 1020 - T * 1.0;
  c.fillStyle = '#2C6E3E'; c.beginPath(); c.moveTo(-20, 1300); for (const [x, dy, r] of R.treesS1) { c.arc(x, ty - dy + r * 0.3, r, Math.PI, 0); } c.lineTo(1960, 1300); c.fill();
  c.fillStyle = P.green; for (const [x, dy, r] of R.treesS1) { circ(c, x - r * 0.2, ty - dy + r * 0.2 - r * 0.15, r * 0.72); c.fill(); }
  c.fillStyle = '#7CC274'; for (const [x, dy, r] of R.treesS1) { circ(c, x - r * 0.38, ty - dy - r * 0.25, r * 0.32); c.fill(); }
  c.fillStyle = '#245E35'; c.fillRect(-20, ty + 20, 1960, 400);
  // pole + wires
  const W = -T * 0.85;
  const wires = [[1470, 262, -300, 330, 90], [1560, 262, -300, 352, 105], [1700, 262, -300, 374, 120], [1600, 440, -300, 500, 80]];
  for (const w of wires) wire(c, w[0], w[1] + W, w[2], w[3] + W, w[4] + birdBounce(t) * (w === wires[3] ? 1 : 0), '#1E2338', w === wires[3] ? 5 : 3);
  c.fillStyle = '#5E5254'; c.fillRect(1585, 120 + W, 34, 1200); c.fillStyle = '#7B6C6A'; c.fillRect(1585, 120 + W, 12, 1200);
  c.fillStyle = '#4A4044'; c.fillRect(1440, 260 + W, 300, 18);
  c.fillStyle = '#E8E4DA'; for (const ix of [1470, 1560, 1700]) { rrect(c, ix - 8, 238 + W, 16, 24, 5); c.fill(); }
  c.fillStyle = '#3A3A48'; rrect(c, 1625, 520 + W, 54, 70, 6); c.fill();
  // birds on lowest wire
  const bw = wires[3]; const us = [0.4, 0.45, 0.5, 0.58, 0.63];
  us.forEach((uu, i) => {
    const take = [8.2, null, 8.6, 8.4, null][i];
    if (take !== null && t > take) {
      const dt = t - take; const [bx, by] = wireAt(bw[0], bw[1] + W, bw[2], bw[3] + W, bw[4], uu);
      flyer(c, bx - dt * (160 + i * 20) - dt * dt * 10, by - dt * 120 + dt * dt * 6 - 10, 0.9, t * 22 + i, '#2A2550');
    } else {
      const [bx, by] = wireAt(bw[0], bw[1] + W, bw[2], bw[3] + W, bw[4] + birdBounce(t), uu);
      const hop = Math.max(0, Math.sin(t * 1.7 + i * 2.1) - 0.93) * 60;
      sparrow(c, bx, by - 2 - hop, 1.1, t * 3 + i, '#2A2550');
    }
  });
  // swallows crossing
  for (let i = 0; i < 3; i++) { const st = 1.5 + i * 0.6; if (t > st && t < st + 6) { const dt = t - st; flyer(c, 2000 - dt * 420, 260 + i * 70 + Math.sin(dt * 2 + i) * 30 - T * 0.4, 0.8, t * 15 + i * 2, '#1F2448', true); } }
}
function birdBounce(t) { return t > 8.2 ? Math.sin((t - 8.2) * 9) * 10 * Math.exp(-(t - 8.2) * 1.6) : 0; }

// ======================= STATION (scenes 2 & 6) =======================
function stationScene(c, t, R, u, night) {
  const n = night ? 1 : 0;
  const NV = (col, k) => mix(col, '#141A36', (k === undefined ? 0.74 : k) * n);
  // camera
  const e = eio(u);
  const sc = night ? lerp(1.12, 1.0, e) : lerp(1.0, 1.075, e);
  const cx = night ? 960 : lerp(930, 980, e), cy = night ? 560 : 590;
  c.save(); c.translate(960, 540); c.scale(sc, sc); c.translate(-cx, -cy);
  // sky
  if (!night) c.fillStyle = vgrad(c, -100, 640, [[0, '#5A9FD2'], [0.55, P.sky], [1, '#DCEDF2']]);
  else c.fillStyle = vgrad(c, -100, 640, [[0, '#0C1226'], [0.6, P.navy], [1, P.violet]]);
  c.fillRect(-200, -200, 2320, 900);
  if (night) {
    for (const [x, y, r, ph, sp] of R.stars) { const a = 0.35 + 0.35 * Math.sin(t * sp + ph); c.fillStyle = css('#F4E6C8', clamp(a)); circ(c, x, y * 0.95 - 120, r); c.fill(); }
    glow(c, 1500, 120, 300, '#8EA0D8', 0.15);
    drawSprite(c, R.sprites.moon, 1440, 60, 0.9);
  } else {
    putCloud(c, R.sprites.c2a, 1500 + t * 4, 600, 1);
    putCloud(c, R.sprites.c2b, 300 + t * 5, 610, 1);
  }
  // mountains
  c.fillStyle = night ? '#1C2148' : '#7EA6C6';
  c.beginPath(); c.moveTo(-200, 640); c.lineTo(-200, 560); c.quadraticCurveTo(150, 470, 420, 540); c.quadraticCurveTo(700, 500, 900, 560); c.quadraticCurveTo(1200, 470, 1500, 530); c.quadraticCurveTo(1800, 490, 2120, 560); c.lineTo(2120, 640); c.fill();
  c.fillStyle = night ? '#151A38' : '#5E9474';
  c.beginPath(); c.moveTo(-200, 660); c.lineTo(-200, 600); c.quadraticCurveTo(250, 560, 600, 600); c.quadraticCurveTo(1000, 580, 1300, 605); c.quadraticCurveTo(1700, 570, 2120, 600); c.lineTo(2120, 660); c.fill();
  // fields
  c.fillStyle = night ? '#16232C' : '#5DAA55'; c.fillRect(-200, 620, 2320, 120);
  c.strokeStyle = night ? 'rgba(70,90,80,0.35)' : 'rgba(150,210,120,0.55)'; c.lineWidth = 3;
  for (let i = 0; i < 6; i++) { const y = 630 + i * 15 + i * i * 1.5; c.beginPath(); c.moveTo(-200, y); c.lineTo(2120, y); c.stroke(); }
  // small trees + far poles
  c.fillStyle = night ? '#101A24' : '#3B7E47';
  for (const [x, r] of [[80, 40], [140, 55], [1660, 45], [1730, 62], [1800, 40], [560, 30]]) { circ(c, x, 615 - r * 0.4, r); c.fill(); }
  c.strokeStyle = night ? '#0E1222' : '#5C5A66'; c.lineWidth = 4;
  for (const x of [250, 1100, 1900]) { c.beginPath(); c.moveTo(x, 640); c.lineTo(x, 520); c.stroke(); c.beginPath(); c.moveTo(x - 18, 530); c.lineTo(x + 18, 530); c.stroke(); }
  wire(c, -200, 532, 250, 532, 12, night ? '#0E1222' : '#5C5A66', 1.5); wire(c, 250, 532, 1100, 532, 22, night ? '#0E1222' : '#5C5A66', 1.5); wire(c, 1100, 532, 1900, 532, 22, night ? '#0E1222' : '#5C5A66', 1.5);
  // sunflowers + fence
  const sunflowers = [[60, 600], [130, 585], [210, 610], [1580, 595], [1660, 578], [1750, 605], [1840, 590]];
  for (const [x, y] of sunflowers) {
    const sway = Math.sin(t * 1.2 + x) * 3;
    c.strokeStyle = NV('#3E8A45'); c.lineWidth = 6; c.beginPath(); c.moveTo(x, 740); c.quadraticCurveTo(x + sway, 680, x + sway, y); c.stroke();
    c.fillStyle = NV(P.green); ell(c, x - 16, 680, 16, 8, 0.5); c.fill(); ell(c, x + 16, 660, 16, 8, -0.5); c.fill();
    c.fillStyle = NV(P.yellow); for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; ell(c, x + sway + Math.cos(a) * 20, y + Math.sin(a) * 20, 11, 5, a); c.fill(); }
    c.fillStyle = NV('#6B4226'); circ(c, x + sway, y, 13); c.fill();
  }
  c.fillStyle = NV('#C7A07A'); for (let x = -180; x < 2120; x += 60) c.fillRect(x, 690, 9, 50);
  c.fillRect(-200, 700, 2320, 7); c.fillRect(-200, 720, 2320, 7);
  // platform
  c.fillStyle = night ? vgrad(c, 730, 1080, [[0, '#2A2E45'], [1, '#22253A']]) : vgrad(c, 730, 1080, [[0, '#D3CABA'], [1, '#B8AE9C']]);
  c.fillRect(-200, 735, 2320, 500);
  c.strokeStyle = night ? 'rgba(10,12,30,0.4)' : 'rgba(120,110,95,0.35)'; c.lineWidth = 2;
  for (let x = -200; x < 2200; x += 240) { c.beginPath(); c.moveTo(x, 735); c.lineTo(960 + (x - 960) * 1.6, 1200); c.stroke(); }
  // tactile strip + edge
  c.fillStyle = NV(P.yellow, 0.62); c.fillRect(-200, 965, 2320, 48);
  c.fillStyle = NV('#FFE08A', 0.62); for (let r = 0; r < 3; r++) for (let x = -200 + r * 9; x < 2120; x += 26) { circ(c, x, 976 + r * 13, 3.6); c.fill(); }
  c.fillStyle = NV('#EDE7DA', 0.66); c.fillRect(-200, 1052, 2320, 30);
  // ---- station sign ----
  c.fillStyle = NV('#5A5E70'); c.fillRect(372, 600, 14, 210); c.fillRect(604, 600, 14, 210);
  c.fillStyle = NV('#3E4152'); rrect(c, 324, 414, 342, 192, 8); c.fill();
  c.fillStyle = NV('#FBFAF4', 0.68); rrect(c, 332, 422, 326, 176, 4); c.fill();
  text(R, c, 'なつみ', 495, 456, 28, NV('#2A2550', 0.3), 'center', 4);
  text(R, c, '夏見', 495, 540, 82, NV('#1F1E2E', 0.25), 'center', 8);
  text(R, c, 'NATSUMI', 495, 570, 22, NV('#3A3A4A', 0.3), 'center', 4);
  c.fillStyle = NV(P.green, 0.6); c.fillRect(332, 578, 326, 20);
  c.fillStyle = NV('#FFFFFF', 0.6); poly(c, [352, 588, 364, 582, 364, 594]); c.fill(); poly(c, [638, 588, 626, 582, 626, 594]); c.fill();
  // ---- shelter ----
  const SH = night ? 0.35 : 0.3;
  const wall = NV(mix('#B37C4E', '#4E4370', SH)), wallLine = NV(mix('#8C5C38', '#3A3058', SH));
  c.fillStyle = wall; c.fillRect(735, 320, 450, 487);
  c.strokeStyle = wallLine; c.lineWidth = 3; for (let y = 352; y < 805; y += 34) { c.beginPath(); c.moveTo(735, y); c.lineTo(1185, y); c.stroke(); }
  c.fillStyle = 'rgba(30,20,50,0.35)'; c.fillRect(735, 320, 450, 60);
  // timetable + poster
  c.fillStyle = NV(mix('#F7F3E8', '#4E4370', SH)); c.fillRect(770, 400, 100, 120);
  c.strokeStyle = NV(mix('#9A96A8', '#4E4370', SH)); c.lineWidth = 2; for (let y = 418; y < 515; y += 12) { c.beginPath(); c.moveTo(780, y); c.lineTo(860, y); c.stroke(); }
  c.fillStyle = NV(mix(P.sky, '#4E4370', SH)); c.fillRect(1060, 395, 100, 135);
  c.fillStyle = NV(mix('#D8DEE4', '#4E4370', SH)); rrect(c, 1068, 470, 84, 28, 8); c.fill();
  c.fillStyle = NV(mix(P.green, '#4E4370', SH)); c.fillRect(1068, 488, 84, 5);
  c.fillStyle = NV(mix(P.yellow, '#4E4370', SH)); circ(c, 1132, 425, 16); c.fill();
  // bench
  const bench = NV(mix('#A06C43', '#4E4370', SH * 0.6)), benchS = NV(mix('#6E4428', '#3A3058', SH));
  c.fillStyle = benchS; c.fillRect(800, 556, 330, 18); c.fillRect(800, 584, 330, 18);
  c.fillRect(815, 656, 16, 150); c.fillRect(1100, 656, 16, 150);
  c.fillStyle = bench; c.fillRect(788, 636, 354, 22); c.fillStyle = benchS; c.fillRect(788, 652, 354, 6);
  // vending machine
  const vmLit = night ? 1 : 0.4;
  c.fillStyle = NV('#ECEAE4', 0.55); rrect(c, 1262, 392, 186, 416, 6); c.fill();
  c.fillStyle = NV('#C9C7D4', 0.55); c.fillRect(1418, 396, 26, 408);
  c.fillStyle = NV('#3F7FC2', 0.5); c.fillRect(1268, 398, 150, 34);
  c.fillStyle = night ? '#DDEEFF' : '#E8F2F8'; c.fillRect(1276, 442, 136, 184);
  for (let r = 0; r < 3; r++) for (let k = 0; k < 6; k++) {
    const x = 1282 + k * 22, y = 450 + r * 60; const col = R.cans[r * 6 + k];
    c.fillStyle = night ? mix(col, '#FFFFFF', 0.05) : col; rrect(c, x, y, 16, 38, 4); c.fill();
    c.fillStyle = 'rgba(255,255,255,0.55)'; c.fillRect(x + 3, y + 4, 3, 28);
    c.fillStyle = night ? '#FF6B5A' : '#E05A4A'; c.fillRect(x + 2, y + 44, 12, 5);
  }
  c.fillStyle = NV('#B9B6C2', 0.55); c.fillRect(1380, 640, 30, 60); c.fillStyle = NV('#2A2838', 0.4); c.fillRect(1280, 730, 128, 48);
  if (night) { c.globalCompositeOperation = 'lighter'; glow(c, 1344, 534, 260, '#6FA8E8', 0.28); c.globalCompositeOperation = 'source-over'; }
  else { c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(1276, 442, 136, 184 * vmLit * 0.5); }
  // girl + suitcase (day)
  if (R.hook) R.hook(c, t, 'station');
  if (!night && !R.noGirl) {
    const lt = t - 11.5;
    const blinkT = [1.4, 4.6, 7.9, 10.2, 13.6];
    let bl = 0; for (const b of blinkT) { const d = lt - b; if (d > 0 && d < 0.18) bl = Math.max(bl, Math.sin(d / 0.18 * Math.PI)); }
    const look = eio(seg(lt, 9.0, 10.6)) - 0.15;
    drawGirlSeated(c, 920, 648, 0.9, { swing: lt * 2.6, blink: bl, look, tilt: Math.sin(lt * 0.7) * 0.025 + look * 0.04, sway: Math.sin(lt * 1.3), time: lt, shade: 0.08 });
    drawSuitcaseFront(c, 1072, 806, 112, 150, 0.12);
  }
  // roof + posts
  c.fillStyle = NV('#454055'); poly(c, [680, 300, 1240, 300, 1210, 262, 710, 262]); c.fill();
  c.fillStyle = NV('#5E586E'); c.fillRect(680, 296, 560, 14);
  c.fillStyle = NV(mix('#8A5A36', '#4E4370', 0.1)); c.fillRect(727, 306, 20, 502); c.fillRect(1173, 306, 20, 502);
  c.fillStyle = 'rgba(0,0,0,0.18)'; c.fillRect(740, 306, 7, 502); c.fillRect(1186, 306, 7, 502);
  // clock
  c.fillStyle = NV('#F7F3E8', 0.6); circ(c, 1100, 338, 19); c.fill(); c.strokeStyle = NV('#3E4152'); c.lineWidth = 4; c.stroke();
  const hh = night ? 9.6 : 2.4 + (t - 11.5) * 0.01; c.lineWidth = 2.5; c.beginPath(); c.moveTo(1100, 338); c.lineTo(1100 + Math.sin(hh / 12 * 6.28) * 10, 338 - Math.cos(hh / 12 * 6.28) * 10); c.moveTo(1100, 338); c.lineTo(1100 + Math.sin(hh * 6.28) * 15, 338 - Math.cos(hh * 6.28) * 15); c.stroke();
  // lamp
  c.strokeStyle = NV('#3E4152'); c.lineWidth = 3; c.beginPath(); c.moveTo(1010, 310); c.lineTo(1010, 318); c.stroke();
  c.fillStyle = NV(P.green, 0.6); poly(c, [978, 334, 1042, 334, 1024, 316, 996, 316]); c.fill();
  c.fillStyle = night ? '#FFF4C8' : '#E8E4DA'; ell(c, 1010, 337, 8, 6); c.fill();
  if (night) {
    const fl = 1 + Math.sin(t * 23) * 0.015 + Math.sin(t * 7.3) * 0.02;
    c.globalCompositeOperation = 'lighter';
    const cg = c.createLinearGradient(0, 360, 0, 820); cg.addColorStop(0, 'rgba(242,193,78,0.2)'); cg.addColorStop(1, 'rgba(242,193,78,0.02)');
    c.fillStyle = cg; poly(c, [985, 336, 1035, 336, 1240, 815, 720, 815]); c.fill();
    glow(c, 990, 620, 560 * fl, P.yellow, 0.26);
    glow(c, 1010, 338, 120 * fl, '#FFF1C0', 0.9);
    c.globalCompositeOperation = 'source-over';
    c.fillStyle = 'rgba(242,193,78,0.10)'; ell(c, 960, 830, 330, 60); c.fill();
    // moths
    for (let i = 0; i < 3; i++) { const a = t * (2.2 + i * 0.7) + i * 2; c.fillStyle = 'rgba(255,240,200,0.85)'; circ(c, 1010 + Math.cos(a) * (28 + i * 10), 346 + Math.sin(a * 1.3) * (16 + i * 6), 2.2); c.fill(); }
    // fireflies
    c.globalCompositeOperation = 'lighter';
    for (const f of R.flies) {
      const x = f.x + noise1(t * 0.25 * f.sp + f.s, 1) * 90, y = f.y + noise1(t * 0.22 * f.sp + f.s, 2) * 50 - 40;
      const on = Math.pow(clamp(0.5 + 0.5 * Math.sin(t * 1.6 * f.sp + f.ph)), 3);
      if (on < 0.02) continue;
      glow(c, x, y, 26, '#D9F06A', 0.55 * on); c.fillStyle = css('#F6FFC8', on); circ(c, x, y, 2.6); c.fill();
    }
    c.globalCompositeOperation = 'source-over';
  } else {
    // roof shadow edge on platform + sun light
    c.fillStyle = 'rgba(40,30,80,0.18)'; poly(c, [700, 808, 1250, 808, 1300, 860, 740, 860]); c.fill();
  }
  c.restore();
}

// ======================= SCENE 3: rails to the golden sun =======================
function scene3(c, t, R, u) {
  const e = eio(u), sc = lerp(1.0, 1.12, e);
  c.save(); c.translate(960, 560); c.scale(sc, sc); c.translate(-960, -560 + lerp(0, -10, e));
  const HZ = 600, VX = 960;
  c.fillStyle = vgrad(c, -100, HZ, [[0, '#5D8CC4'], [0.32, '#B7B6C8'], [0.62, '#F3D5A0'], [0.86, '#F5BE62'], [1, '#F2A448']]); c.fillRect(-200, -200, 2320, HZ + 210);
  putCloud(c, R.sprites.c3a, 380 + t * 3, 300, 1.1, 1, 0.55); putCloud(c, R.sprites.c3b, 1560 + t * 3, 240, 1.1, 1, 0.5); putCloud(c, R.sprites.c3c, 1050 + t * 4, 430, 1, 0.9, 0.6);
  // sun
  glow(c, VX, HZ - 30, 900, '#F6B04A', 0.55); glow(c, VX, HZ - 30, 260, '#FFF4D2', 0.85);
  c.fillStyle = '#FFF6DC'; circ(c, VX, HZ - 30, 52); c.fill();
  // far hills
  c.fillStyle = '#A27A86'; c.beginPath(); c.moveTo(-200, HZ + 4); c.lineTo(-200, HZ - 30); c.quadraticCurveTo(300, HZ - 70, 640, HZ - 18); c.quadraticCurveTo(900, HZ - 4, 1300, HZ - 40); c.quadraticCurveTo(1700, HZ - 70, 2120, HZ - 20); c.lineTo(2120, HZ + 4); c.fill();
  c.fillStyle = '#7E6676'; c.beginPath(); c.moveTo(-200, HZ + 4); c.quadraticCurveTo(200, HZ - 26, 600, HZ - 4); c.lineTo(600, HZ + 4); c.fill(); c.beginPath(); c.moveTo(1250, HZ + 4); c.quadraticCurveTo(1700, HZ - 30, 2120, HZ - 6); c.lineTo(2120, HZ + 4); c.fill();
  // fields
  c.fillStyle = vgrad(c, HZ, 1200, [[0, '#8A8A58'], [0.25, '#4E7E4E'], [1, '#2A5A3C']]); c.fillRect(-200, HZ, 2320, 700);
  c.globalCompositeOperation = 'lighter'; glow(c, VX, HZ, 700, '#F2A448', 0.35); c.globalCompositeOperation = 'source-over';
  // ballast
  c.fillStyle = vgrad(c, HZ, 1200, [[0, '#E2B880'], [0.3, '#A88E7E'], [1, '#7A6A66']]); poly(c, [VX - 4, HZ, VX + 4, HZ, VX + 720, 1200, VX - 720, 1200]); c.fill();
  // sleepers
  const z = []; for (let zz = 1.0; zz < 70; zz *= 1.085) z.push(zz);
  for (let i = z.length - 1; i >= 0; i--) {
    const zz = z[i], y = HZ + 520 / zz, hw = 470 / zz, th = 26 / zz;
    c.fillStyle = mix('#54443E', '#D8A060', clamp(1 - 2.2 / zz) * 0.5); c.fillRect(VX - hw, y - th, hw * 2, th);
    c.fillStyle = mix('#8A6C58', '#F6CA7C', clamp(1 - 3 / zz) * 0.6); c.fillRect(VX - hw, y - th, hw * 2, th * 0.35);
  }
  // rails
  for (const sx of [-1, 1]) {
    c.fillStyle = '#3E3236'; poly(c, [VX, HZ, VX + sx * 318, 1200 - 0, VX + sx * 362, 1200]); c.fill();
    const rg = c.createLinearGradient(0, HZ, 0, 1200); rg.addColorStop(0, '#FFF3C8'); rg.addColorStop(0.3, '#FFD27A'); rg.addColorStop(1, '#D89A54');
    c.fillStyle = rg; poly(c, [VX, HZ, VX + sx * 326, 1200, VX + sx * 342, 1200]); c.fill();
  }
  // poles on left receding, with long shadows
  const poles = [1.35, 2.2, 3.6, 6, 10, 17, 30];
  const tops = [];
  for (let i = poles.length - 1; i >= 0; i--) {
    const zz = poles[i], bx = VX - 980 / zz, by = HZ + 520 / zz, h = 1050 / zz, w = 26 / zz;
    c.fillStyle = 'rgba(40,30,60,0.28)'; poly(c, [bx - w, by, bx + w, by, bx + (bx - VX) * 0.9 + w * 4, by + (by - HZ) * 0.9, bx + (bx - VX) * 0.9 - w * 4, by + (by - HZ) * 0.9]); c.fill();
    c.fillStyle = '#3E3040'; c.fillRect(bx - w / 2, by - h, w, h);
    c.fillStyle = '#E8A860'; c.fillRect(bx + w * 0.1, by - h, w * 0.35, h);
    c.fillStyle = '#3E3040'; c.fillRect(bx - 110 / zz, by - h + 40 / zz, 220 / zz, 14 / zz);
    tops.push([bx, by - h + 40 / zz, zz]);
  }
  for (let i = 0; i < tops.length - 1; i++) { const a = tops[i], b = tops[i + 1]; for (const o of [-90, 0, 90]) wire(c, a[0] + o / a[2], a[1], b[0] + o / b[2], b[1], 30 / b[2], 'rgba(50,36,60,0.8)', 2); }
  const a0 = tops[tops.length - 1]; for (const o of [-90, 0, 90]) wire(c, a0[0] + o / a0[2], a0[1], -300, a0[1] - 200, 60, 'rgba(50,36,60,0.8)', 2.5);
  // train headlight at vanishing point
  if (t > 36.5) { const k = seg(t, 36.5, 41); glow(c, VX, HZ - 8, 60 + k * 260, '#FFF8E0', 0.4 + k * 0.5); c.fillStyle = '#FFFFFF'; circ(c, VX, HZ - 8, 2 + k * 9); c.fill(); }
  // crossing signal (right foreground)
  const sx0 = 1560, sy0 = 1100;
  c.fillStyle = 'rgba(40,30,60,0.3)'; poly(c, [sx0 - 10, sy0, sx0 + 10, sy0, sx0 + 380, sy0 + 260, sx0 + 340, sy0 + 260]); c.fill();
  c.fillStyle = '#2E2A34'; c.fillRect(sx0 - 12, 360, 24, sy0 - 360);
  for (let y = 860; y < sy0; y += 60) { c.fillStyle = P.yellow; c.fillRect(sx0 - 12, y, 24, 30); }
  c.save(); c.translate(sx0, 380);
  for (const ang of [0.55, -0.55]) { c.save(); c.rotate(ang); c.fillStyle = '#2E2A34'; c.fillRect(-150, -20, 300, 40); c.fillStyle = P.yellow; for (let k = -140; k < 140; k += 56) c.fillRect(k, -16, 28, 32); c.restore(); }
  c.restore();
  c.fillStyle = '#2E2A34'; rrect(c, sx0 - 130, 470, 260, 96, 14); c.fill();
  const on = t > 34 && t < 45 ? Math.floor((t - 34) / 0.46) % 2 : -1;
  for (let k = 0; k < 2; k++) {
    const lx = sx0 - 64 + k * 128, ly = 518;
    c.fillStyle = '#1A161E'; circ(c, lx, ly, 40); c.fill();
    const lit = on === k;
    c.fillStyle = lit ? '#FF5A3C' : '#6E2A28'; circ(c, lx, ly, 30); c.fill();
    if (lit) { c.globalCompositeOperation = 'lighter'; glow(c, lx, ly, 180, '#FF4A2A', 0.55); c.globalCompositeOperation = 'source-over'; c.fillStyle = '#FFD2B8'; circ(c, lx - 8, ly - 8, 9); c.fill(); }
    c.fillStyle = '#2E2A34'; poly(c, [lx - 44, ly - 30, lx + 44, ly - 30, lx + 36, ly - 48, lx - 36, ly - 48]); c.fill();
  }
  c.fillStyle = '#E8A860'; c.fillRect(sx0 + 5, 360, 6, sy0 - 360);
  // dragonflies
  for (let i = 0; i < 3; i++) {
    const x = [520, 820, 1280][i] + noise1(t * 0.35 + i * 9, 3) * 120, y = [700, 520, 640][i] + noise1(t * 0.3 + i * 7, 4) * 60;
    c.save(); c.translate(x, y); c.rotate(noise1(t * 0.5 + i, 5) * 0.3);
    c.strokeStyle = P.orange; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(-26, 0); c.lineTo(12, 0); c.stroke();
    c.fillStyle = '#C8452A'; circ(c, 14, 0, 5); c.fill();
    const fl = Math.sin(t * 60 + i) * 0.3 + 0.7;
    c.fillStyle = 'rgba(255,245,220,' + (0.45 * fl).toFixed(2) + ')'; for (const s of [-1, 1]) { ell(c, 4, s * 12, 5, 14, s * 0.25); c.fill(); ell(c, -4, s * 11, 4, 12, -s * 0.2); c.fill(); }
    c.restore();
  }
  // foreground grass with rim light
  for (const [a, b, r] of R.tufts) {
    const left = a < 0.5, x = left ? a * 2 * 420 - 40 : 1960 - (a - 0.5) * 2 * 380, base = 1100;
    const h = 70 + b * 160, sw = Math.sin(t * 1.4 + r * 6) * 8;
    c.fillStyle = '#20402E'; poly(c, [x - 6, base, x + 6, base, x + sw + (r - 0.5) * 50, base - h]); c.fill();
    c.strokeStyle = 'rgba(255,200,110,0.7)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x + 5, base); c.lineTo(x + sw + (r - 0.5) * 50, base - h); c.stroke();
  }
  c.restore();
}

// ======================= SCENE 4: boarding at dusk =======================
const CAR = 1900, DOORS = [470, 1430], TOP = 128, FLOOR = 742;
function trainFront(t) {
  if (t < 51.2) { const p = eio(seg(t, 38.8, 44.6)); const q = seg(t, 38.8, 44.6); return 490 + 3900 * Math.pow(1 - q, 2) * (1 - 0.0 * p); }
  const d = t - 51.2; return 490 - 150 * d * d;
}
function doorOpen(t) { return eio(seg(t, 45.0, 45.8)) - eio(seg(t, 50.0, 50.7)); }
function girlPath(t) { // returns [x, y_feet, s, inside]
  const T0 = 45.6, T1 = 48.7, T2 = 49.15, T3 = 50.0;
  if (t < T0) return null;
  if (t < T1) { const q = (t - T0) / (T1 - T0); const qe = q * 0.85 + eio(q) * 0.15; const x = lerp(280, 920, qe), y = lerp(1190, 768, qe); return [x, y, 1.3 + (y - 768) / 422 * 0.65, false]; }
  if (t < T2) { const q = eio((t - T1) / (T2 - T1)); return [lerp(920, 960, q), lerp(768, 742, q), 1.28, true]; }
  if (t < T3) { const q = (t - T2) / (T3 - T2); return [lerp(960, 1180, q), 742, 1.26, true]; }
  return null;
}
function drawTrain(c, xf, t, inner) {
  for (let k = 0; k < 2; k++) {
    const x0 = xf + k * (CAR + 30);
    if (x0 > 2000 || x0 + CAR < -100) continue;
    // body
    c.fillStyle = vgrad(c, TOP, FLOOR + 30, [[0, '#E4E8EC'], [0.12, '#C7CED6'], [0.55, '#B9C0C9'], [1, '#8E95A2']]);
    c.beginPath(); c.moveTo(x0 + 40, TOP); c.lineTo(x0 + CAR - 20, TOP); c.quadraticCurveTo(x0 + CAR, TOP, x0 + CAR, TOP + 30); c.lineTo(x0 + CAR, FLOOR + 30); c.lineTo(x0, FLOOR + 30); c.lineTo(x0, TOP + 60); c.quadraticCurveTo(x0, TOP, x0 + 40, TOP); c.fill();
    // warm dusk reflection on lower body
    c.fillStyle = 'rgba(232,102,58,0.16)'; c.fillRect(x0, 560, CAR, 210);
    // ribs
    c.strokeStyle = 'rgba(255,255,255,0.18)'; c.lineWidth = 2; for (let x = x0 + 12; x < x0 + CAR; x += 14) { c.beginPath(); c.moveTo(x, 560); c.lineTo(x, FLOOR + 20); c.stroke(); }
    c.strokeStyle = 'rgba(60,60,80,0.15)'; for (let x = x0 + 19; x < x0 + CAR; x += 14) { c.beginPath(); c.moveTo(x, 560); c.lineTo(x, FLOOR + 20); c.stroke(); }
    // roof line + stripes
    c.fillStyle = '#9AA2AE'; c.fillRect(x0 + 20, TOP + 22, CAR - 40, 6);
    c.fillStyle = P.green; c.fillRect(x0, 506, CAR, 36); c.fillStyle = '#2E7A3D'; c.fillRect(x0, 536, CAR, 6);
    c.fillStyle = P.green; c.fillRect(x0, 222, CAR, 8);
    // windows between doors
    const spans = [[60, 300], [640, 1260], [1600, CAR - 70]];
    for (const [a, b] of spans) {
      for (let x = x0 + a; x < x0 + b - 40; x += 210) {
        const w = Math.min(190, x0 + b - x);
        c.fillStyle = '#2A2C3E'; rrect(c, x - 4, 256, w + 8, 222, 10); c.fill();
        c.fillStyle = '#F4DEAA'; rrect(c, x, 260, w, 214, 8); c.fill();
        c.fillStyle = '#E6C78E'; c.fillRect(x, 400, w, 74);
        c.fillStyle = 'rgba(62,154,79,0.85)'; c.fillRect(x, 420, w, 54);
        c.strokeStyle = 'rgba(120,110,100,0.6)'; c.lineWidth = 3; for (let sx = x + 30; sx < x + w; sx += 60) { c.beginPath(); c.moveTo(sx, 260); c.lineTo(sx, 290); c.stroke(); circ(c, sx, 298, 8); c.stroke(); }
        const g = c.createLinearGradient(x, 260, x + w, 474); g.addColorStop(0, 'rgba(255,190,140,0.35)'); g.addColorStop(0.5, 'rgba(255,255,255,0.05)'); g.addColorStop(0.62, 'rgba(255,255,255,0.22)'); g.addColorStop(1, 'rgba(90,60,110,0.25)');
        c.fillStyle = g; rrect(c, x, 260, w, 214, 8); c.fill();
      }
    }
    // cab front for first car
    if (k === 0) {
      c.fillStyle = '#2A2C3E'; rrect(c, x0 + 8, 250, 34, 230, 8); c.fill(); c.fillStyle = '#F4DEAA'; rrect(c, x0 + 12, 256, 26, 218, 6); c.fill();
      c.fillStyle = '#FFF8E0'; circ(c, x0 + 20, 600, 9); c.fill(); glow(c, x0 - 10, 600, 120, '#FFF8E0', 0.6);
    }
    // doors
    for (const dxr of DOORS) {
      const dx = x0 + dxr, o = doorOpen(t) * 124;
      c.fillStyle = '#6E7480'; c.fillRect(dx - 132, 214, 264, FLOOR - 214 + 4);
      c.save(); c.beginPath(); c.rect(dx - 124, 222, 248, FLOOR - 222); c.clip();
      if (o > 0.5) inner(c, dx, t);
      for (const sd of [-1, 1]) {
        const lx = sd < 0 ? dx - 124 - o : dx + o;
        c.fillStyle = vgrad(c, 222, FLOOR, [[0, '#D3D8DE'], [1, '#A2A9B4']]); c.fillRect(lx, 222, 124, FLOOR - 222);
        c.fillStyle = '#2A2C3E'; rrect(c, lx + 22, 272, 80, 196, 8); c.fill();
        c.fillStyle = '#F4DEAA'; rrect(c, lx + 26, 276, 72, 188, 6); c.fill();
        c.fillStyle = 'rgba(255,190,140,0.3)'; c.fillRect(lx + 26, 276, 72, 90);
        c.fillStyle = P.yellow; c.fillRect(lx + (sd < 0 ? 118 : 0), 222, 6, FLOOR - 222);
        c.strokeStyle = 'rgba(60,60,80,0.4)'; c.lineWidth = 2; c.strokeRect(lx, 222, 124, FLOOR - 222);
      }
      c.restore();
      c.fillStyle = '#F2A448'; circ(c, dx + 150, 205, 6); c.fill();
    }
    if (k === 0) { c.fillStyle = '#3A3D4C'; c.fillRect(x0 + CAR, TOP + 40, 30, FLOOR - TOP - 10); }
  }
}
function scene4(c, t, R, u) {
  const e = eio(u);
  c.save(); c.translate(960, 540); c.scale(1.025, 1.025); c.translate(-960 + lerp(-18, 18, e), -540);
  // sky
  c.fillStyle = vgrad(c, -60, 620, [[0, P.violet], [0.35, '#55396A'], [0.62, '#B4566A'], [0.82, P.orange], [1, P.yellow]]); c.fillRect(-200, -100, 2320, 730);
  for (const [x, y, r, ph] of R.stars) if (y < 160) { c.fillStyle = css('#F4E6C8', 0.25 + 0.2 * Math.sin(t + ph)); circ(c, x, y - 40, r * 0.8); c.fill(); }
  putCloud(c, R.sprites.c4a, 420 + t * 4, 380, 1.1, 1, 0.55); putCloud(c, R.sprites.c4b, 1500 + t * 3, 300, 1, 1, 0.55);
  glow(c, 1300, 610, 700, P.yellow, 0.35);
  // mountains & town
  c.fillStyle = '#3B2C5A'; c.beginPath(); c.moveTo(-200, 640); c.lineTo(-200, 520); c.quadraticCurveTo(300, 450, 700, 540); c.quadraticCurveTo(1100, 470, 1450, 530); c.quadraticCurveTo(1800, 470, 2120, 520); c.lineTo(2120, 640); c.fill();
  c.fillStyle = '#2E2A48'; c.fillRect(-200, 600, 2320, 140);
  c.fillStyle = '#25223C'; for (const [x, w, h] of [[120, 120, 60], [300, 90, 46], [1480, 140, 70], [1700, 100, 50], [900, 80, 40]]) { c.fillRect(x, 610 - h, w, h + 20); poly(c, [x - 10, 610 - h, x + w + 10, 610 - h, x + w / 2, 590 - h - 10]); c.fill(); }
  c.fillStyle = '#F7C46A'; for (const [x, y] of [[150, 585], [330, 582], [1510, 572], [1560, 572], [1730, 590], [920, 598]]) c.fillRect(x, y, 14, 12);
  c.strokeStyle = '#1E1B30'; c.lineWidth = 5; for (const x of [60, 760, 1380]) { c.beginPath(); c.moveTo(x, 700); c.lineTo(x, 470); c.stroke(); c.beginPath(); c.moveTo(x - 30, 490); c.lineTo(x + 30, 490); c.stroke(); }
  wire(c, -200, 490, 60, 490, 20, '#1E1B30', 2); wire(c, 60, 490, 760, 490, 40, '#1E1B30', 2); wire(c, 760, 490, 1380, 490, 40, '#1E1B30', 2); wire(c, 1380, 490, 2120, 490, 40, '#1E1B30', 2);
  // track bed
  c.fillStyle = '#3A3346'; c.fillRect(-200, 700, 2320, 70);
  c.fillStyle = '#C0A49A'; c.fillRect(-200, 716, 2320, 5); c.fillRect(-200, 742, 2320, 6);
  // train
  const xf = trainFront(t);
  const inner = (cc, dx, tt) => {
    cc.fillStyle = '#F6E4BA'; cc.fillRect(dx - 130, 222, 260, FLOOR - 222);
    cc.fillStyle = '#B49A80'; cc.fillRect(dx - 130, 660, 260, 90);
    cc.fillStyle = '#9AA2AE'; cc.fillRect(dx - 60, 250, 120, 410); cc.fillStyle = '#4A3A6A'; cc.fillRect(dx - 48, 280, 96, 180);
    cc.fillStyle = 'rgba(232,102,58,0.5)'; cc.fillRect(dx - 48, 400, 96, 60);
    cc.fillStyle = P.green; cc.fillRect(dx - 130, 560, 64, 100); cc.fillRect(dx + 66, 560, 64, 100);
    cc.strokeStyle = '#C8CCD4'; cc.lineWidth = 8; cc.beginPath(); cc.moveTo(dx - 80, 222); cc.lineTo(dx - 80, 660); cc.moveTo(dx + 80, 222); cc.lineTo(dx + 80, 660); cc.stroke();
    // girl / suitcase inside
    const gp = girlPath(tt);
    if (gp && gp[3]) { const s = gp[2], ss = s / 1.45, sx = gp[0] + 112 * s / 1.3, wy = gp[1] + 40 * s / 1.3, tilt = -0.2; const hx = sx + Math.sin(tilt) * 276 * ss, hy = wy - Math.cos(tilt) * 276 * ss;
      drawGirlBack(cc, gp[0], gp[1], s, { walk: tt * 9, hand: [(hx - gp[0]) / s, (hy - gp[1]) / s + 6] }); drawSuitcaseTilted(cc, sx, wy, ss, tilt); }
  };
  drawTrain(c, xf, t, inner);
  // platform
  c.fillStyle = vgrad(c, 750, 1080, [[0, '#A99AA4'], [1, '#6E6478']]); c.fillRect(-200, 752, 2320, 400);
  c.fillStyle = 'rgba(232,140,90,0.18)'; c.fillRect(-200, 752, 2320, 100);
  c.fillStyle = '#ECE4D8'; c.fillRect(-200, 752, 2320, 14); c.fillStyle = '#5A5060'; c.fillRect(-200, 766, 2320, 4);
  c.fillStyle = '#D9A63E'; c.fillRect(-200, 796, 2320, 52); c.fillStyle = P.yellow; c.fillRect(-200, 796, 2320, 46);
  c.fillStyle = '#FFE39A'; for (let r = 0; r < 3; r++) for (let x = -200 + r * 9; x < 2120; x += 26) { circ(c, x, 806 + r * 13, 4); c.fill(); }
  c.strokeStyle = 'rgba(60,50,80,0.25)'; c.lineWidth = 2; for (let x = -200; x < 2200; x += 260) { c.beginPath(); c.moveTo(x, 860); c.lineTo(960 + (x - 960) * 1.5, 1100); c.stroke(); }
  // reflection of window light on platform
  c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 2; k++) for (const dxr of DOORS) { const dx = xf + k * (CAR + 30) + dxr; if (dx > -300 && dx < 2200) glow(c, dx, 790, 160 * (0.4 + doorOpen(t)), '#F6D8A0', 0.18 + doorOpen(t) * 0.18); } c.globalCompositeOperation = 'source-over';
  // girl outside + suitcase
  const gp = girlPath(t);
  if (gp && !gp[3]) {
    const s = gp[2], ss = s / 1.45; const sx = gp[0] + 112 * s / 1.3, wy = gp[1] + 58 * s / 1.3;
    const bump = (wy > 796 && wy < 850) ? Math.abs(Math.sin(t * 38)) * 4 : 0;
    const tilt = -0.26;
    const hx = sx + Math.sin(tilt) * 276 * ss, hy = wy - bump - Math.cos(tilt) * 276 * ss;
    drawGirlBack(c, gp[0], gp[1], s, { walk: t * 9, hand: [(hx - gp[0]) / s, (hy - gp[1]) / s + 6] });
    c.fillStyle = 'rgba(30,24,50,0.28)'; ell(c, sx, wy + 2, 62 * ss, 10 * ss); c.fill();
    drawSuitcaseTilted(c, sx, wy - bump, ss, tilt);
  }
  c.restore();
}

// ======================= SCENE 5: night bridge =======================
function scene5(c, t, R, u) {
  const e = eio(u), pan = lerp(-50, 50, e);
  const WL = 660;
  const tc = R.tmp.getContext('2d'); tc.setTransform(R.k, 0, 0, R.k, 0, 0);
  const up = (cc) => {
    cc.fillStyle = vgrad(cc, 0, WL, [[0, '#0A1024'], [0.55, P.navy], [1, '#3A3468']]); cc.fillRect(0, 0, 1920, WL + 2);
    for (const [x, y, r, ph, sp] of R.stars) { cc.fillStyle = css('#F4E6C8', clamp(0.3 + 0.4 * Math.sin(t * sp + ph))); circ(cc, x - pan * 0.1, y, r); cc.fill(); }
    const mx = 1420 - pan * 0.15; glow(cc, mx + 60, 200, 360, '#9AA8E0', 0.22); drawSprite(cc, R.sprites.moon, mx, 130, 1);
    cc.fillStyle = '#211F48'; cc.beginPath(); cc.moveTo(-100, WL); cc.lineTo(-100, 520); const p1 = pan * 0.3;
    cc.quadraticCurveTo(250 - p1, 390, 560 - p1, 480); cc.quadraticCurveTo(820 - p1, 420, 1100 - p1, 500); cc.quadraticCurveTo(1450 - p1, 380, 1750 - p1, 470); cc.quadraticCurveTo(1950 - p1, 430, 2100, 490); cc.lineTo(2100, WL); cc.fill();
    cc.fillStyle = '#17183A'; cc.beginPath(); cc.moveTo(-100, WL); const p2 = pan * 0.5; cc.lineTo(-100, 600); cc.quadraticCurveTo(400 - p2, 560, 800 - p2, 610); cc.quadraticCurveTo(1300 - p2, 570, 2100, 600); cc.lineTo(2100, WL); cc.fill();
    cc.fillStyle = '#F2C14E'; for (const [x, y] of [[300, 628], [340, 632], [1380, 624], [1650, 630]]) { cc.fillRect(x - p2, y, 6, 5); }
    // bridge
    const p3 = pan * 0.8;
    cc.fillStyle = '#12142C';
    for (let x = -200; x < 2300; x += 330) { const px = x - p3; cc.fillRect(px - 16, 520, 32, WL - 520); poly(cc, [px - 26, 520, px + 26, 520, px + 22, 536, px - 22, 536]); cc.fill(); }
    cc.fillStyle = '#191B3A'; cc.fillRect(-100, 500, 2120, 36);
    cc.fillStyle = '#3A3E6A'; cc.fillRect(-100, 500, 2120, 4);
    // train
    const xf = lerp(-1000, 2400, seg(t, 52.0, 66.0)) - p3;
    for (let k = 0; k < 2; k++) {
      const x0 = xf - k * 470;
      cc.fillStyle = '#5B6380'; rrect(cc, x0 - 460, 432, 460, 66, 8); cc.fill();
      cc.fillStyle = '#7C86A6'; cc.fillRect(x0 - 456, 434, 452, 6);
      for (let wx = x0 - 440; wx < x0 - 30; wx += 52) { cc.fillStyle = '#FBE3A0'; cc.fillRect(wx, 446, 38, 24); }
      cc.fillStyle = P.green; cc.fillRect(x0 - 460, 478, 460, 7);
      if (k === 0) { cc.globalCompositeOperation = 'lighter'; glow(cc, x0 + 6, 486, 70, '#FFF6D8', 0.8); const bg = cc.createLinearGradient(x0, 0, x0 + 320, 0); bg.addColorStop(0, 'rgba(255,246,216,0.35)'); bg.addColorStop(1, 'rgba(255,246,216,0)'); cc.fillStyle = bg; poly(cc, [x0, 480, x0 + 320, 455, x0 + 320, 520, x0, 492]); cc.fill(); cc.globalCompositeOperation = 'source-over'; }
      if (k === 1) { cc.fillStyle = '#FF4A3A'; cc.fillRect(x0 - 462, 480, 6, 8); }
      cc.globalCompositeOperation = 'lighter'; glow(cc, x0 - 230, 460, 260, '#F2C14E', 0.12); cc.globalCompositeOperation = 'source-over';
    }
    // railing (in front of train bottom)
    cc.fillStyle = '#12142C'; cc.fillRect(-100, 494, 2120, 8);
    cc.strokeStyle = '#12142C'; cc.lineWidth = 3; cc.beginPath(); cc.moveTo(-100, 478); cc.lineTo(2020, 478); cc.stroke();
    for (let x = -100; x < 2050; x += 40) { cc.beginPath(); cc.moveTo(x - (p3 % 40), 478); cc.lineTo(x - (p3 % 40), 500); cc.stroke(); }
  };
  up(tc);
  c.drawImage(R.tmp, 0, 0, R.W, WL * R.k, 0, 0, 1920, WL);
  // water
  c.fillStyle = vgrad(c, WL, 1080, [[0, '#1C1E44'], [1, '#0A0E20']]); c.fillRect(0, WL, 1920, 420);
  c.globalAlpha = 0.55;
  for (let y = WL; y < 1080; y += 3) {
    const d = (y - WL) / 420; const src = WL - (y - WL) * 1.0 - 3; if (src < 0) break;
    const dx = Math.sin(y * 0.09 + t * 1.8) * (1.5 + d * 10) + Math.sin(y * 0.031 - t * 0.9) * d * 6;
    c.drawImage(R.tmp, 0, src * R.k, R.W, 3 * R.k, dx, y, 1920, 3);
  }
  c.globalAlpha = 1;
  c.fillStyle = 'rgba(10,14,32,0.35)'; c.fillRect(0, WL, 1920, 420);
  // moon glitter
  const mx = 1420 - pan * 0.15 + 66;
  c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 26; i++) { const y = WL + 20 + i * 15; const w = 60 - i * 1.6 + Math.sin(t * 3 + i * 1.7) * 14; c.fillStyle = css('#F4E6C8', 0.22 - i * 0.006); c.fillRect(mx - w / 2 + Math.sin(t * 2 + i) * 8, y, Math.max(4, w), 2.5); }
  c.globalCompositeOperation = 'source-over';
  // shore reeds silhouettes
  c.fillStyle = '#080B1A'; for (let i = 0; i < 40; i++) { const x = i * 22 - 10, h = 60 + Math.sin(i * 1.7) * 30 + 40; const sw = Math.sin(t * 1.1 + i) * 4; poly(c, [x, 1090, x + 6, 1090, x + 3 + sw, 1090 - h]); c.fill(); }
  for (let i = 0; i < 18; i++) { const x = 1920 - i * 24, h = 50 + Math.cos(i * 2.1) * 25 + 30; const sw = Math.sin(t * 1.1 + i) * 4; poly(c, [x, 1090, x + 6, 1090, x + 3 + sw, 1090 - h]); c.fill(); }
}

// ======================= COMPOSITOR =======================
const SCENES = [
  { a: 0, f: scene1 }, { a: 11.5, f: (c, t, R, u) => stationScene(c, t, R, u, false) }, { a: 25.5, f: scene3 },
  { a: 38, f: scene4 }, { a: 51.5, f: scene5 }, { a: 62.5, f: (c, t, R, u) => stationScene(c, t, R, u, true) }];
const XF = 3;
function sceneU(i, t) { const a = SCENES[i].a, b = i + 1 < SCENES.length ? SCENES[i + 1].a + XF : DUR; return clamp((t - a) / (b - a)); }
function runScene(i, c, t, R) { c.save(); SCENES[i].f(c, t, R, sceneU(i, t)); c.restore(); }

Renderer.prototype.draw = function (ctx, t) {
  const R = this; t = clamp(t, 0, DUR);
  ctx.setTransform(R.k, 0, 0, R.k, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  let i = 0; for (let k = 0; k < SCENES.length; k++) if (t >= SCENES[k].a) i = k;
  const w = i > 0 ? eio((t - SCENES[i].a) / XF) : 1;
  if (w < 1) {
    runScene(i - 1, ctx, t, R);
    const lc = R.layer.getContext('2d'); lc.setTransform(R.k, 0, 0, R.k, 0, 0); lc.globalAlpha = 1; lc.globalCompositeOperation = 'source-over';
    runScene(i, lc, t, R);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = w; ctx.drawImage(R.layer, 0, 0); ctx.globalAlpha = 1; ctx.setTransform(R.k, 0, 0, R.k, 0, 0);
  } else runScene(i, ctx, t, R);
  // vignette
  const vg = ctx.createRadialGradient(960, 540, 500, 960, 540, 1250); vg.addColorStop(0, 'rgba(18,26,48,0)'); vg.addColorStop(1, 'rgba(18,26,48,0.32)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, 1920, 1080);
  const fade = Math.max(1 - eio(t / 2.5), eio((t - 74) / 3));
  if (fade > 0.001) { ctx.fillStyle = 'rgba(8,10,20,' + fade.toFixed(3) + ')'; ctx.fillRect(0, 0, 1920, 1080); }
};

const api = { DUR, G, P, Renderer, birdBounce, buildData, buildSprites, circ, clamp, cloudCircles, css, doorOpen, drawGirlBack, drawGirlSeated, drawSprite, drawSuitcaseFront, drawSuitcaseTilted, drawTrain, eio, ell, flyer, gc, girlPath, glow, hx, lerp, makeCloud, mix, mixA, noise1, poly, putCloud, rng, rrect, runScene, scene1, scene3, scene4, scene5, sceneU, seg, sm, sparrow, sprite, stationScene, text, trainFront, vgrad, wire, wireAt };
if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Natsumi = api;
})(typeof window !== 'undefined' ? window : this);
