// node merge.js <work folder>
// rio.wav + yui.wav (+ their .json line bounds from voice.js) -> jp.wav in script order, jp.json (line bounds).
// Lines listed in lines.json "chain" (e.g. [6,9]: the 4 patterns said in one go) are split on their 3 longest inner
// pauses, the pauses are tightened to 0.28 s, and the phrase starts go to off.json as of1 / of2 (other off.json keys are kept).
const fs = require('fs'), path = require('path');
const DIR = path.resolve(process.argv[2]), sr = 24000, G = .28, P = .05, rd = f => fs.readFileSync(path.join(DIR, f));
const D = JSON.parse(rd('lines.json')), R = {}, B = {}, c = { Rio: 0, Yui: 0 };
for (const [n, k] of [['Rio', 'rio'], ['Yui', 'yui']]) if (D.jp.some(l => l[0] === n)) { R[n] = rd(k + '.wav').subarray(44); B[n] = JSON.parse(rd(k + '.json')); }
const env = (pcm, a, z) => { const e = []; for (let i = Math.round(a * 100); i < Math.round(z * 100); i++) { let q = 0; for (let j = 0; j < 240; j++) { const o = (i * 240 + j) * 2; if (o + 1 < pcm.length) q += pcm.readInt16LE(o) ** 2; } e.push(Math.sqrt(q / 240)); } return e; };
function parts(n, a, z) {  // split [a,z] into 4 phrases at the 3 longest quiet stretches
  const e = env(R[n], a, z), mx = Math.max(...e), gaps = []; let s = null;
  e.forEach((x, i) => { if (x < mx * .05) { s ??= i; } else if (s !== null) { if (i - s >= 4 && s > 15 && i < e.length - 15) gaps.push([s, i]); s = null; } });
  gaps.sort((p, q) => (q[1] - q[0]) - (p[1] - p[0]));
  const g = gaps.slice(0, 3).sort((p, q) => p[0] - q[0]);
  if (g.length < 3) { console.log('chain line has only', g.length + 1, 'phrases - keeping it whole'); return [[a, z]]; }
  const cut = [[a, a + g[0][0] / 100], [a + g[0][1] / 100, a + g[1][0] / 100], [a + g[1][1] / 100, a + g[2][0] / 100], [a + g[2][1] / 100, z]];
  return cut;
}
const cutPcm = (n, a, z) => R[n].subarray(Math.max(0, Math.round((a - P) * sr)) * 2, Math.round((z + P) * sr) * 2), sil = s => Buffer.alloc(Math.round(s * sr) * 2);
const out = [sil(.3)], J = [], of = []; const len = () => out.reduce((a, b) => a + b.length, 0) / 2 / sr;
D.jp.forEach((l, i) => {
  const n = l[0], b = B[n][c[n]++], st = len();
  if ((D.chain || []).includes(i)) { const o = [], pp = parts(n, ...b); pp.forEach(([a, z], k) => { o.push(+(len() - st).toFixed(2)); out.push(cutPcm(n, a, z)); if (k < pp.length - 1) out.push(sil(G - 2 * P)); }); of.push(o); }
  else out.push(cutPcm(n, ...b));
  J.push([+(st + P).toFixed(2), +(len() - P).toFixed(2)]); out.push(sil(.8));
});
const d = Buffer.concat(out), h = Buffer.from(rd(fs.existsSync(path.join(DIR, 'rio.wav')) ? 'rio.wav' : 'yui.wav').subarray(0, 44)); h.writeUInt32LE(36 + d.length, 4); h.writeUInt32LE(d.length, 40);
fs.writeFileSync(path.join(DIR, 'jp.wav'), Buffer.concat([h, d])); fs.writeFileSync(path.join(DIR, 'jp.json'), JSON.stringify(J));
const offF = path.join(DIR, 'off.json'), off = fs.existsSync(offF) ? JSON.parse(fs.readFileSync(offF, 'utf8')) : {};
if (of[0]) off.of1 = of[0]; if (of[1]) off.of2 = of[1];
fs.writeFileSync(offF, JSON.stringify(off)); console.log('jp.json', JSON.stringify(J)); console.log('off.json', JSON.stringify(off));
