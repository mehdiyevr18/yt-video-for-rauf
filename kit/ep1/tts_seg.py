import os
LANG=os.environ.get("TTS_LANG","tr")
import sys, json, difflib, re, torch, torchaudio as ta, numpy as np, soundfile as sf
from scipy.signal import resample_poly
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu")
asr=WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
from num2words import num2words
def _num(m):
    try: return " "+num2words(int(m.group(0)), lang=LANG)+" "
    except Exception: return m.group(0)
def norm(s):
    s = re.sub(r"\d+", _num, s)
    s = s.replace("I", "ı").replace("İ", "i").lower().replace("i̇", "i")
    return re.sub(r"[^\wçğıöşü]", "", s)   # letters only, spaces removed: split/merged words do not count as errors
def check(w, sr, text):
    a=resample_poly(w,16000,sr).astype('float32')
    segs=list(asr.transcribe(a,language=LANG,word_timestamps=True)[0])
    words=[x for s in segs for x in s.words]
    got=" ".join(s.text for s in segs)
    score=difflib.SequenceMatcher(None,norm(text),norm(got),autojunk=False).ratio()
    start=min([x.start for x in words] or [0]); end=max([x.end for x in words] or [len(a)/16000])
    return score, got, start, end
job=json.load(open(sys.argv[1])); OUTDIR=sys.argv[2] if len(sys.argv)>2 else "vo"
for name, parts in job.items():
    if os.path.exists(f'{OUTDIR}/{name}.wav'): continue  # SKIP_EXISTING
    out=[]
    for p in parts:
        text, ex, cfg, pause = p["t"], p.get("ex",.5), p.get("cfg",.5), p.get("pause",.45)
        best=None
        for seed in p.get("seeds",(1,2,3)):
            torch.manual_seed(seed)
            w=m.generate(text,language_id=LANG,exaggeration=ex,cfg_weight=cfg,temperature=0.7,audio_prompt_path=p.get("ref")).squeeze().numpy()
            sc,got,s0,e0=check(w,m.sr,text)
            print(name, seed, round(sc,2), got, flush=True)
            if best is None or sc>best[0]: best=(sc,w,s0,e0)
            if sc>=float(os.environ.get('TTS_OK', 0.95)): break
        sc,w,s0,e0=best
        a=max(0,int((s0-0.08)*m.sr)); b=min(len(w),int((e0+0.25)*m.sr))
        seg=w[a:b]; f=int(0.02*m.sr); seg[:f]*=np.linspace(0,1,f); seg[-f*3:]*=np.linspace(1,0,f*3)
        out+= [seg, np.zeros(int(pause*m.sr))]
    y=np.concatenate(out[:-1]); sf.write(f"{OUTDIR}/{name}.wav", y, m.sr); print("SAVED",name,round(len(y)/m.sr,2),flush=True)
