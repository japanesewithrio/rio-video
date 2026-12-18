"""Turn the Burmese narration (mm.wav, recorded by Gemini) into Ye's own voice (Chatterbox VC, MIT licence).
Runs on the GitHub runner in the render step when motion/kit/YE_VOICE exists.
  python ye_voice.py <work folder> <reference wav>
- keeps the Gemini original as mm-gemini.wav and always converts from it, so a re-render never converts twice
- if voice.js re-recorded mm.wav (mm.wav changed since the last conversion), that new file becomes the source
- the output has exactly the same length, so off.json and every timing stay valid
- the reference (Ye's voice) comes from the YE_VOICE_REF secret and is never written into the repo
"""
import hashlib, json, os, shutil, sys, time
import torch, torchaudio as ta

W, REF = sys.argv[1], sys.argv[2]
mm, src, info = os.path.join(W, 'mm.wav'), os.path.join(W, 'mm-gemini.wav'), os.path.join(W, 'mm.voice.json')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()

old = json.load(open(info)) if os.path.exists(info) else {}
if not os.path.exists(src) or old.get('out_sha') != sha(mm):
    shutil.copyfile(mm, src)  # first time, or mm.wav was recorded again by Gemini
    print('ye_voice: source = current mm.wav')
else:
    print('ye_voice: source = mm-gemini.wav (already converted before)')

from chatterbox.vc import ChatterboxVC
torch.set_num_threads(os.cpu_count() or 4)
wav0, sr = ta.load(src); n = wav0.shape[-1]
t = time.time(); m = ChatterboxVC.from_pretrained(device='cpu'); print(f'ye_voice: model {time.time()-t:.0f}s')
t = time.time(); wav = m.generate(audio=src, target_voice_path=REF)
if m.sr != sr: wav = ta.functional.resample(wav, m.sr, sr)
wav = wav[..., :n]
if wav.shape[-1] < n: wav = torch.nn.functional.pad(wav, (0, n - wav.shape[-1]))
wav = wav / max(1.0, wav.abs().max().item() / 0.95)
ta.save(mm, wav, sr, encoding='PCM_S', bits_per_sample=16)
json.dump({'voice': 'Ye (Chatterbox VC)', 'src_sha': sha(src), 'out_sha': sha(mm), 'seconds': round(n / sr, 2)}, open(info, 'w'))
print(f'ye_voice: {n/sr:.1f}s converted in {time.time()-t:.0f}s')
