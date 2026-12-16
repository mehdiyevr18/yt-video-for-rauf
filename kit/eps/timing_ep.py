import json, os, soundfile as sf, numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
import sys; os.chdir(os.path.abspath(sys.argv[1]))
job = json.load(open('job.json'))
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
out = {}
for n, parts in job.items():
    a, sr = sf.read(f'{n}_fx.wav' if os.path.exists(f'{n}_fx.wav') else f'{n}.wav'); a = a if a.ndim == 1 else a.mean(1)
    dur = len(a)/sr
    segs = list(m.transcribe(resample_poly(a, 16000, sr).astype('float32'), language='tr', word_timestamps=True)[0])
    aw = [w for s in segs for w in s.words]
    script = ' '.join(p['t'] for p in parts).split()
    if len(aw) == len(script):
        words = [[w, x.start, x.end] for w, x in zip(script, aw)]
    else:
        s0 = aw[0].start if aw else 0.05; s1 = aw[-1].end if aw else dur - 0.1
        L = sum(len(w) + 2 for w in script); t = s0; words = []
        for w in script:
            d = (s1 - s0)*(len(w) + 2)/L; words.append([w, t, t + d]); t += d
    out[n] = {'dur': dur, 'words': words}
    print(n, round(dur, 2), len(aw), len(script), flush=True)
json.dump(out, open('timing.json', 'w'), ensure_ascii=False, indent=1)
