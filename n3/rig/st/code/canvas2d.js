// Fake Canvas2D that records draw ops for player.c (cairo).
'use strict';
const OPS = { 'source-over': 0, 'destination-out': 1, 'lighter': 2, 'destination-in': 3, 'copy': 4, 'multiply': 5, 'screen': 6 };
const NAMED = { white: [255, 255, 255], black: [0, 0, 0], transparent: [0, 0, 0, 0] };
const CC = new Map();
function parseColor(s) {
  let r = CC.get(s); if (r) return r;
  s = String(s).trim();
  if (s[0] === '#') {
    let h = s.slice(1); if (h.length === 3 || h.length === 4) h = h.split('').map(x => x + x).join('');
    r = [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16), h.length >= 8 ? parseInt(h.slice(6, 8), 16) / 255 : 1];
  } else if (s.startsWith('rgb')) {
    const v = s.slice(s.indexOf('(') + 1, s.lastIndexOf(')')).split(',').map(Number); r = [v[0], v[1], v[2], v.length > 3 ? v[3] : 1];
  } else if (s.startsWith('hsl')) {
    const v = s.slice(s.indexOf('(') + 1, s.lastIndexOf(')')).split(',').map(x => parseFloat(x));
    const H = ((v[0] % 360) + 360) % 360 / 360, S = v[1] / 100, L = v[2] / 100;
    const f = n => { const k = (n + H * 12) % 12, a = S * Math.min(L, 1 - L); return 255 * (L - a * Math.max(-1, Math.min(k - 3, 9 - k, 1))); };
    r = [f(0), f(8), f(4), v.length > 3 ? v[3] : 1];
  } else r = NAMED[s] ? [...NAMED[s], NAMED[s][3] === undefined ? 1 : NAMED[s][3]] : [0, 0, 0, 1];
  CC.set(s, r); return r;
}
const f6 = x => (Math.round(x * 1e4) / 1e4).toString();

class Rec {
  constructor() { this.buf = []; this.nC = 0; this.nG = 0; this.target = -1; this.out = null; }
  emit(s) { this.buf.push(s); if (this.buf.length > 20000) this.flush(); }
  flush() { if (this.buf.length && this.out) { this.out(this.buf.join('\n') + '\n'); } this.buf = []; }
}
const REC = new Rec();

class Gradient {
  constructor(def) { this.id = REC.nG++ % 8000; this.def = def; this.stops = []; this.emitted = false; }
  addColorStop(o, c) { this.stops.push([o, parseColor(c)]); this.emitted = false; }
  ensure() {
    if (this.emitted) return; REC.emit(this.def.replace('#', this.id));
    for (const [o, c] of this.stops) REC.emit('S ' + this.id + ' ' + f6(o) + ' ' + c[0] + ' ' + c[1] + ' ' + c[2] + ' ' + f6(c[3]));
    this.emitted = true;
  }
}

// SVG path parser -> calls on ctx
function svgPath(ctx, d) {
  const tk = d.match(/[a-zA-Z]|-?[\d.]+(?:e-?\d+)?/g) || []; let i = 0, cmd = '', x = 0, y = 0, sx = 0, sy = 0;
  const n = () => parseFloat(tk[i++]);
  while (i < tk.length) {
    if (/[a-zA-Z]/.test(tk[i])) cmd = tk[i++];
    const rel = cmd === cmd.toLowerCase(); const C = cmd.toUpperCase();
    if (C === 'M') { x = n() + (rel ? x : 0); y = n() + (rel ? y : 0); ctx.moveTo(x, y); sx = x; sy = y; cmd = rel ? 'l' : 'L'; }
    else if (C === 'L') { x = n() + (rel ? x : 0); y = n() + (rel ? y : 0); ctx.lineTo(x, y); }
    else if (C === 'H') { x = n() + (rel ? x : 0); ctx.lineTo(x, y); }
    else if (C === 'V') { y = n() + (rel ? y : 0); ctx.lineTo(x, y); }
    else if (C === 'Q') { const a = n() + (rel ? x : 0), b = n() + (rel ? y : 0); x = n() + (rel ? x : 0); y = n() + (rel ? y : 0); ctx.quadraticCurveTo(a, b, x, y); }
    else if (C === 'C') { const a = n() + (rel ? x : 0), b = n() + (rel ? y : 0), c2 = n() + (rel ? x : 0), d2 = n() + (rel ? y : 0); x = n() + (rel ? x : 0); y = n() + (rel ? y : 0); ctx.bezierCurveTo(a, b, c2, d2, x, y); }
    else if (C === 'Z') { ctx.closePath(); x = sx; y = sy; }
    else i++;
  }
}
class Path2D { constructor(d) { this.d = d || ''; } }

const IDM = [1, 0, 0, 1, 0, 0];
function mul(m, a, b, c, d, e, f) { return [m[0] * a + m[2] * b, m[1] * a + m[3] * b, m[0] * c + m[2] * d, m[1] * c + m[3] * d, m[0] * e + m[2] * f + m[4], m[1] * e + m[3] * f + m[5]]; }

class Ctx {
  constructor(cv) { this.canvas = cv; this.id = cv.id; this.st = this.def(); this.stack = []; this.lastM = null; }
  def() { return { m: IDM.slice(), fill: '#000000', stroke: '#000000', lw: 1, cap: 0, join: 0, ga: 1, op: 0 }; }
  sel() { if (REC.target !== this.id) { REC.emit('T ' + this.id); REC.target = this.id; } }
  mx() { this.sel(); const m = this.st.m; const l = this.lastM; if (!l || l[0] !== m[0] || l[1] !== m[1] || l[2] !== m[2] || l[3] !== m[3] || l[4] !== m[4] || l[5] !== m[5]) { REC.emit('M ' + m.map(f6).join(' ')); this.lastM = m.slice(); } }
  e(s) { this.mx(); REC.emit(s); }
  // state
  save() { this.sel(); this.stack.push(Object.assign({}, this.st, { m: this.st.m.slice() })); REC.emit('('); }
  restore() { if (!this.stack.length) return; this.sel(); this.st = this.stack.pop(); REC.emit(')'); this.lastM = null; }
  set fillStyle(v) { this.st.fill = v; } get fillStyle() { return this.st.fill; }
  set strokeStyle(v) { this.st.stroke = v; } get strokeStyle() { return this.st.stroke; }
  set lineWidth(v) { if (isFinite(v) && v > 0) this.st.lw = v; } get lineWidth() { return this.st.lw; }
  set lineCap(v) { this.st.cap = { butt: 0, round: 1, square: 2 }[v] || 0; } get lineCap() { return ['butt', 'round', 'square'][this.st.cap]; }
  set lineJoin(v) { this.st.join = { miter: 0, round: 1, bevel: 2 }[v] || 0; } get lineJoin() { return ['miter', 'round', 'bevel'][this.st.join]; }
  set globalAlpha(v) { if (isFinite(v)) this.st.ga = Math.max(0, Math.min(1, v)); } get globalAlpha() { return this.st.ga; }
  set globalCompositeOperation(v) { this.st.op = OPS[v] !== undefined ? OPS[v] : 0; } get globalCompositeOperation() { return Object.keys(OPS).find(k => OPS[k] === this.st.op); }
  set font(v) { } set textAlign(v) { } set textBaseline(v) { } set filter(v) { } set imageSmoothingEnabled(v) { } set miterLimit(v) { }
  set shadowBlur(v) { } set shadowColor(v) { } set shadowOffsetX(v) { } set shadowOffsetY(v) { }
  // transforms
  setTransform(a, b, c, d, e, f) { if (typeof a === 'object') { const o = a; a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; } this.st.m = [a, b, c, d, e, f]; }
  resetTransform() { this.st.m = IDM.slice(); }
  transform(a, b, c, d, e, f) { this.st.m = mul(this.st.m, a, b, c, d, e, f); }
  translate(x, y) { this.st.m = mul(this.st.m, 1, 0, 0, 1, x, y); }
  scale(x, y) { this.st.m = mul(this.st.m, x, 0, 0, y, 0, 0); }
  rotate(r) { const c = Math.cos(r), s = Math.sin(r); this.st.m = mul(this.st.m, c, s, -s, c, 0, 0); }
  getTransform() { const m = this.st.m; return { a: m[0], b: m[1], c: m[2], d: m[3], e: m[4], f: m[5] }; }
  // paths
  beginPath() { this.sel(); REC.emit('b'); }
  moveTo(x, y) { this.e('m ' + f6(x) + ' ' + f6(y)); }
  lineTo(x, y) { this.e('l ' + f6(x) + ' ' + f6(y)); }
  bezierCurveTo(a, b, c, d, x, y) { this.e('c ' + [a, b, c, d, x, y].map(f6).join(' ')); }
  quadraticCurveTo(a, b, x, y) { this.e('q ' + [a, b, x, y].map(f6).join(' ')); }
  closePath() { this.sel(); REC.emit('z'); }
  arc(x, y, r, a0, a1, ccw) { this.e('a ' + [x, y, Math.max(0, r), a0, a1].map(f6).join(' ') + ' ' + (ccw ? 1 : 0)); }
  ellipse(x, y, rx, ry, rot, a0, a1, ccw) { this.e('e ' + [x, y, Math.max(1e-3, rx), Math.max(1e-3, ry), rot, a0, a1].map(f6).join(' ') + ' ' + (ccw ? 1 : 0)); }
  rect(x, y, w, h) { this.e('r ' + [x, y, w, h].map(f6).join(' ')); }
  roundRect(x, y, w, h, r) { r = Array.isArray(r) ? r[0] : (r || 0); r = Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2); this.moveTo(x + r, y); this.lineTo(x + w - r, y); this.quadraticCurveTo(x + w, y, x + w, y + r); this.lineTo(x + w, y + h - r); this.quadraticCurveTo(x + w, y + h, x + w - r, y + h); this.lineTo(x + r, y + h); this.quadraticCurveTo(x, y + h, x, y + h - r); this.lineTo(x, y + r); this.quadraticCurveTo(x, y, x + r, y); this.closePath(); }
  style(v) {
    if (v instanceof Gradient) { v.ensure(); return '1 ' + v.id + ' ' + f6(this.st.ga) + ' ' + this.st.op; }
    const c = parseColor(v); return '0 ' + f6(c[0]) + ' ' + f6(c[1]) + ' ' + f6(c[2]) + ' ' + f6(c[3]) + ' ' + f6(this.st.ga) + ' ' + this.st.op;
  }
  sstyle() { return f6(this.st.lw) + ' ' + this.st.cap + ' ' + this.st.join + ' ' + this.style(this.st.stroke); }
  fill(p) { if (p instanceof Path2D) { this.beginPath(); svgPath(this, p.d); } const s = this.style(this.st.fill); this.mx(); REC.emit('f ' + s); }
  stroke(p) { if (p instanceof Path2D) { this.beginPath(); svgPath(this, p.d); } const s = this.sstyle(); this.mx(); REC.emit('s ' + s); }
  clip(p) { if (p instanceof Path2D) { this.beginPath(); svgPath(this, p.d); } this.sel(); REC.emit('C'); }
  fillRect(x, y, w, h) { const s = this.style(this.st.fill); this.e('R ' + [x, y, w, h].map(f6).join(' ') + ' ' + s); }
  strokeRect(x, y, w, h) { const s = this.sstyle(); this.e('X ' + [x, y, w, h].map(f6).join(' ') + ' ' + s); }
  clearRect(x, y, w, h) { this.e('K ' + [x, y, w, h].map(f6).join(' ')); }
  createLinearGradient(x0, y0, x1, y1) { return new Gradient('G # ' + [x0, y0, x1, y1].map(f6).join(' ')); }
  createRadialGradient(x0, y0, r0, x1, y1, r1) { return new Gradient('H # ' + [x0, y0, r0, x1, y1, r1].map(f6).join(' ')); }
  drawImage(img, a, b, c, d, e, f, g, h) {
    const W = img.width, H = img.height; let sx = 0, sy = 0, sw = W, sh = H, dx, dy, dw, dh;
    if (c === undefined) { dx = a; dy = b; dw = W; dh = H; } else if (e === undefined) { dx = a; dy = b; dw = c; dh = d; } else { sx = a; sy = b; sw = c; sh = d; dx = e; dy = f; dw = g; dh = h; }
    if (!(sw > 0 && sh > 0 && dw && dh)) return;
    this.e('D ' + img.id + ' ' + [sx, sy, sw, sh, dx, dy, dw, dh, this.st.ga].map(f6).join(' ') + ' ' + this.st.op);
  }
  measureText(s) { return { width: s.length * 10 }; }
  fillText() { } strokeText() { }
}
class Canvas {
  constructor(w, h) { this.id = REC.nC++; this.width = Math.max(1, Math.round(w)); this.height = Math.max(1, Math.round(h)); REC.emit('N ' + this.id + ' ' + this.width + ' ' + this.height); this.ctx = null; }
  getContext() { if (!this.ctx) this.ctx = new Ctx(this); return this.ctx; }
  clear() { REC.emit('N ' + this.id + ' ' + this.width + ' ' + this.height); if (this.ctx) { this.ctx.lastM = null; this.ctx.st = this.ctx.def(); this.ctx.stack = []; } if (REC.target === this.id) REC.target = -1; }
}
module.exports = { REC, Canvas, Path2D, parseColor, svgPath };
