// node voice.js <work folder> <mm|rio|yui|asr> [model ...]      (needs env GEMINI_API_KEY; runs on the GitHub runner)
// mm  : Burmese narration (lines.json "mm"), voice Achird            -> mm.wav, mm.json (line bounds), mm.heard.txt
// rio : Rio's Japanese lines (lines.json "jp" where speaker Rio), Achird -> rio.wav, rio.json, rio.heard.txt
// yui : Yui's Japanese lines, Laomedeia                              -> yui.wav, yui.json, yui.heard.txt
// asr : transcribe jp.wav and mm.wav again with timestamps           -> jp.heard.txt, mm.heard.txt
// One speaker per request, plain text, no instructions (that is what worked for gemini-3.8-flash-tts on 2026-12-17).
// If <kind>.wav already exists it is NOT recorded again (free quota is 10 requests a day per model) - delete it to redo.
const fs = require('fs'), path = require('path');
const DIR = path.resolve(process.argv[2]), kind = process.argv[3], KEY = process.env.GEMINI_API_KEY, sr = 24000;
const MODELS = process.argv.slice(4).length ? process.argv.slice(4) : ['gemini-3.8-flash-tts', 'gemini-3.1-flash-tts-preview', 'gemini-2.5-flash-preview-tts'];
const ASR_MODELS = ['gemini-3.8-flash', 'gemini-3.6-flash', 'gemini-3.5-flash', 'gemini-3.5-flash-lite', 'gemini-flash-latest'];
const D = JSON.parse(fs.readFileSync(path.join(DIR, 'lines.json'), 'utf8'));
const api = async (model, body) => {
  for (let i = 0; i < 3; i++) {
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, { method: 'POST', headers: { 'content-type': 'application/json', 'x-goog-api-key': KEY }, body: JSON.stringify(body) });
    const t = await r.text(); if (r.ok) return JSON.parse(t);
    console.log(model, r.status, t.slice(0, 300).replace(/\s+/g, ' '));
    if (r.status === 429 || r.status === 404 || r.status === 400) return null;  // daily quota / unknown model: next model, never hammer
    await new Promise(q => setTimeout(q, 15000 * (i + 1)));
  }
  return null;
};
const wavOf = pcm => { const h = Buffer.alloc(44); h.write('RIFF', 0); h.writeUInt32LE(36 + pcm.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22); h.writeUInt32LE(sr, 24); h.writeUInt32LE(sr * 2, 28); h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(pcm.length, 40); return Buffer.concat([h, pcm]); };
async function transcribe(file, isJ) {
  const wav = fs.readFileSync(file);
  const prompt = 'Transcribe this ' + (isJ ? 'Japanese conversation, with speaker gender M/F.' : 'Burmese narration (it contains some Japanese phrases).') +
    ' One phrase per line as: start-end seconds | text. Write exactly what is heard, including mistakes, repeats and unclear words (mark unclear words with [?]).';
  for (const m of ASR_MODELS) {
    const j = await api(m, { contents: [{ parts: [{ inlineData: { mimeType: 'audio/wav', data: wav.toString('base64') } }, { text: prompt }] }] });
    const t = j?.candidates?.[0]?.content?.parts?.map(p => p.text || '').join('');
    if (t) return 'model ' + m + '\n' + t;
  }
  return 'TRANSCRIBE FAILED';
}
(async () => {
  if (!KEY) { console.log('no GEMINI_API_KEY'); process.exit(1); }
  if (kind === 'asr') {
    for (const [f, j] of [['jp.wav', 1], ['mm.wav', 0]]) if (fs.existsSync(path.join(DIR, f))) fs.writeFileSync(path.join(DIR, f.replace('.wav', '.heard.txt')), await transcribe(path.join(DIR, f), j));
    return;
  }
  const isJ = kind !== 'mm', L = isJ ? D.jp.filter(l => l[0] === (kind === 'rio' ? 'Rio' : 'Yui')).map(l => l[1]) : D.mm;
  const W = path.join(DIR, kind + '.wav');
  if (!fs.existsSync(W)) {
    let ok = false;
    for (const model of MODELS) {
      const j = await api(model, { contents: [{ parts: [{ text: L.join('\n\n') }] }], generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: kind === 'yui' ? 'Laomedeia' : 'Achird' } } } } });
      const d = j?.candidates?.[0]?.content?.parts?.find(p => p.inlineData)?.inlineData?.data;
      if (!d) { console.log(model, 'no audio', JSON.stringify(j?.candidates?.[0]?.finishReason || j?.promptFeedback || '').slice(0, 200)); continue; }
      let b = Buffer.from(d, 'base64');
      if (b.toString('latin1', 0, 4) === 'RIFF') { let o = 12; while (b.toString('latin1', o, o + 4) !== 'data') o += 8 + b.readUInt32LE(o + 4); b = b.subarray(o + 8, o + 8 + b.readUInt32LE(o + 4)); }
      fs.writeFileSync(W, wavOf(b)); fs.writeFileSync(path.join(DIR, kind + '.model.txt'), model); console.log(kind, 'recorded with', model); ok = true; break;
    }
    if (!ok) { console.log(kind, 'FAILED on all models'); process.exit(2); }
  }
  // silence-based segments, then fit them to lines by expected length (prefers long gaps as line breaks)
  const b = fs.readFileSync(W).subarray(44), N = b.length >> 1, w = 240, e = [];
  for (let i = 0; i + w <= N; i += w) { let q = 0; for (let j = 0; j < w; j++) q += b.readInt16LE((i + j) * 2) ** 2; e.push(Math.sqrt(q / w)); }
  const mx = Math.max(...e), seg = []; let st = null, l = 0;
  [...e, ...Array(40).fill(0)].forEach((x, i) => { if (x > mx * .03) { st ??= i; l = i; } else if (st !== null && i - l > 12) { if (l - st > 5) seg.push([st / 100, (l + 1) / 100]); st = null; } });
  const lines = isJ ? D.jp.filter(x => x[0] === (kind === 'rio' ? 'Rio' : 'Yui')) : D.mm;
  const n = isJ ? lines.map(x => x[2].replace(/[ゃゅょっ]/g, '').length + 1) : lines.map(x => (x.match(/[က-အ](?![့]?[်္])/g) || []).length + (x.match(/[ぁ-ん一-龥]/g) || []).length + (x.includes('Pattern') ? 2 : 0));
  const K = n.length, S = seg.length;
  console.log(kind, 'sec', (N / sr).toFixed(2), 'segments', S, 'lines', K);
  if (S < K) { console.log('ONLY', S, 'segments for', K, 'lines - re-record or split by hand'); process.exit(3); }
  const rate = seg.reduce((a, q) => a + q[1] - q[0], 0) / n.reduce((a, q) => a + q, 0), best = Array.from({ length: K + 1 }, () => Array(S + 1).fill(null)); best[0][0] = [0, -1];
  for (let k = 1; k <= K; k++) for (let j = k; j <= S; j++) for (let i = k - 1; i < j; i++) {
    if (!best[k - 1][i]) continue; const d = seg.slice(i, j).reduce((a, q) => a + q[1] - q[0], 0), x = n[k - 1] * rate;
    const c = best[k - 1][i][0] + Math.abs(d - x) / Math.sqrt(x) - (i ? 1.5 * Math.min(1.5, seg[i][0] - seg[i - 1][1]) : 0);
    if (!best[k][j] || c < best[k][j][0]) best[k][j] = [c, i];
  }
  const B = []; for (let k = K, j = S; k > 0; k--) { const i = best[k][j][1]; B.unshift([seg[i][0], seg[j - 1][1]]); j = i; }
  fs.writeFileSync(path.join(DIR, kind + '.json'), JSON.stringify(B));
  B.forEach((q, i) => console.log(i, q.join('-'), (q[1] - q[0]).toFixed(2) + 's', isJ ? lines[i][1] : lines[i]));
  fs.writeFileSync(path.join(DIR, kind + '.heard.txt'), await transcribe(W, isJ));
})();
