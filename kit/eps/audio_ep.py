import json, os, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
HERE = os.path.abspath(sys.argv[1]); os.chdir(HERE); sys.path.insert(0, HERE)
import config as CFG
cues = json.load(open('cues.json')); starts = cues['starts']; segs = cues['segs']; T = cues['total']
timing = json.load(open('timing.json'))
SR = 44100; N = int(SR*(T+0.05)); t = np.arange(N)/SR
rng = np.random.default_rng(CFG.N)
bed = np.zeros(N); hits = np.zeros(N); vo = np.zeros(N)

def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def place(buf, sig, at, g=1.0):
    i = max(0, int(at*SR)); j = min(N, i+len(sig))
    if j > i: buf[i:j] += g*sig[:j-i]
def env_t(d): n_ = int(SR*d); return n_, np.arange(n_)/SR

# --- voice ---
for n, st in starts.items():
    a, sr = sf.read(f'{n}_fx.wav' if os.path.exists(f'{n}_fx.wav') else f'{n}.wav')
    a = a if a.ndim == 1 else a.mean(1)
    if sr != SR: a = resample_poly(a, SR, sr)
    a = a / (np.sqrt(np.mean(a[np.abs(a) > 0.01]**2)) + 1e-9) * 0.16
    place(vo, a, st)

# --- bed: drone + pulse + tick + rain ---
bed += .05*(np.sin(2*np.pi*55*t) + .5*np.sin(2*np.pi*65.4*t) + .3*np.sin(2*np.pi*82.4*t))*(.8+.2*np.sin(2*np.pi*.11*t))
fast = segs[CFG.FAST_FROM][0]
bt = 0.0
while bt < T - 0.4:
    n_, tt = env_t(.22)
    place(bed, np.sin(2*np.pi*50*tt)*np.exp(-tt*20), bt, .35); place(bed, np.sin(2*np.pi*50*tt)*np.exp(-tt*20), bt+.2, .2)
    bt += 0.86 if bt < fast else 0.6
for x in np.arange(0.5, T-0.5, 0.5):
    n_, tt = env_t(.03); place(bed, bp(rng.standard_normal(n_), 2000, 6000)*np.exp(-tt*200), x, .08)
rain = bp(rng.standard_normal(N), 900, 6000)
lvl = np.full(N, CFG.RAIN_BASE)
for a_, b_, v in CFG.RAIN:
    lvl[int(segs[a_][0]*SR):int(segs[b_][1]*SR)] = v
bed += rain*uniform_filter1d(lvl, int(.3*SR))

# --- sound effects ---
def knock():
    n_, tt = env_t(.35); return np.sin(2*np.pi*92*tt)*np.exp(-tt*26) + .5*np.sin(2*np.pi*175*tt)*np.exp(-tt*38) + .35*bp(rng.standard_normal(n_), 1500, 5000)*np.exp(-tt*110)
def whoosh(d=0.35):
    n_, tt = env_t(d); return bp(rng.standard_normal(n_), 400, 5000)*np.sin(np.pi*tt/d)**2
def boom(d=1.8, f=42):
    n_, tt = env_t(d); return np.sin(2*np.pi*f*tt*(1-0.2*tt/d))*np.exp(-tt*2.2) + .4*lp(rng.standard_normal(n_), 300)*np.exp(-tt*6)
def creak(d=0.9):
    n_, tt = env_t(d); f = 160 + 120*tt/d; saw = 2*((np.cumsum(f)/SR) % 1) - 1
    return bp(saw, 300, 2500)*np.minimum(1, tt*6)*np.minimum(1, (d-tt)*4)*(.6+.4*np.sin(2*np.pi*23*tt))
def buzz(d=2.0):
    n_, tt = env_t(d); gate = uniform_filter1d(((tt*2.5) % 1 < 0.6).astype(float), int(.01*SR))
    return (np.sign(np.sin(2*np.pi*150*tt))*.4 + np.sin(2*np.pi*150*tt))*gate
def ring(d=2.5):
    n_, tt = env_t(d); y = np.zeros(n_); notes = [1318.5, 1046.5, 1174.7, 1568.0]
    for i, st in enumerate(np.arange(0, d, 0.22)):
        i0 = int(st*SR); L = min(int(.2*SR), n_-i0)
        if L <= 0: break
        tl = np.arange(L)/SR; y[i0:i0+L] += np.sin(2*np.pi*notes[i % 4]*tl)*np.exp(-tl*9)
    return y*((tt % 2.2) < 1.6)
def dial(d=2.0):
    n_, tt = env_t(d); return np.sin(2*np.pi*425*tt)*((tt % 1.5) < 1.0)
def hangup():
    n_, tt = env_t(1.6); return np.sin(2*np.pi*480*tt)*((tt % 0.5) < 0.25)
def car(d=2.0):
    n_, tt = env_t(d); f = 45 + 10*np.sin(2*np.pi*.7*tt); ph = np.cumsum(f)/SR
    return (np.sin(2*np.pi*ph) + .5*np.sign(np.sin(2*np.pi*2*ph)))*np.minimum(1, tt*3)*np.minimum(1, (d-tt)*3)*.6 + .2*lp(rng.standard_normal(n_), 200)
def tires(d=0.9):
    n_, tt = env_t(d); f = 1800 - 600*tt/d; ph = np.cumsum(f)/SR
    return (np.sin(2*np.pi*ph) + .5*bp(rng.standard_normal(n_), 1500, 4000))*np.minimum(1, tt*10)*np.minimum(1, (d-tt)*5)
def bell(n=3):
    y = np.zeros(int(SR*(1.2*n+2)))
    for i in range(n):
        n_, tt = env_t(2.5); s = sum(a*np.sin(2*np.pi*f*tt) for f, a in ((220, 1), (440*1.01, .5), (660*1.02, .3), (880*1.04, .2)))*np.exp(-tt*1.3)
        i0 = int(i*1.2*SR); y[i0:i0+len(s)] += s
    return y
def clap(n=3):
    y = np.zeros(int(SR*(0.55*n+0.3)))
    for i in range(n):
        n_, tt = env_t(.12); s = bp(rng.standard_normal(n_), 800, 4000)*np.exp(-tt*45)
        i0 = int(i*0.55*SR); y[i0:i0+len(s)] += s
    return y
def flame(d=2.5):
    n_, tt = env_t(d); x = bp(rng.standard_normal(n_), 200, 2000)*.5
    for c in rng.uniform(0, d, int(d*12)):
        i0 = int(c*SR); L = min(int(.01*SR), n_-i0); x[i0:i0+L] += rng.standard_normal(L)*1.5
    return x*np.minimum(1, tt*3)*np.minimum(1, (d-tt)*3)
def paper(d=1.0):
    n_, tt = env_t(d); return bp(rng.standard_normal(n_), 1500, 7000)*np.abs(np.sin(2*np.pi*6*tt))**2*np.sin(np.pi*tt/d)
def pencil(d=2.0):
    n_, tt = env_t(d); return bp(rng.standard_normal(n_), 2500, 8000)*(.5+.5*np.abs(np.sin(2*np.pi*4*tt)))*np.minimum(1, tt*6)*np.minimum(1, (d-tt)*6)
def steps(n=4):
    y = np.zeros(int(SR*(0.5*n+0.4)))
    for i in range(n):
        n_, tt = env_t(.2); s = (np.sin(2*np.pi*70*tt)*np.exp(-tt*30) + .4*bp(rng.standard_normal(n_), 300, 2000)*np.exp(-tt*40))
        i0 = int(i*0.5*SR); y[i0:i0+len(s)] += s
    return y
def stone(d=1.2):
    n_, tt = env_t(d); return bp(rng.standard_normal(n_), 150, 1500)*(.6+.4*np.sin(2*np.pi*9*tt))*np.minimum(1, tt*8)*np.minimum(1, (d-tt)*6)
def clink():
    n_, tt = env_t(.8); return sum(np.sin(2*np.pi*f*tt) for f in (2400, 3700, 5200))*np.exp(-tt*9)
def shimmer():
    n_, tt = env_t(1.4); return sum(np.sin(2*np.pi*f*tt) for f in (1760, 2217, 2637))*np.exp(-tt*3)*np.minimum(1, tt*20)
def latch():
    n_, tt = env_t(.08); return bp(rng.standard_normal(n_), 2500, 9000)*np.exp(-tt*80)

FX = {'knock3': (lambda: sum_shift(knock, 3, .32), .8), 'boom': (boom, .55), 'creak': (creak, .4), 'buzz': (lambda: buzz(3.0), .05),
      'ring': (lambda: ring(3.0), .07), 'dial': (dial, .05), 'hangup': (hangup, .05), 'car': (lambda: car(2.5), .35), 'tires': (tires, .2),
      'bell': (lambda: bell(3), .35), 'clap': (lambda: clap(3), .6), 'flame': (lambda: flame(3.0), .25), 'paper': (paper, .3),
      'pencil': (lambda: pencil(2.2), .15), 'steps': (lambda: steps(4), .5), 'stone': (stone, .45), 'clink': (clink, .12),
      'shimmer': (shimmer, .05), 'latch': (latch, .6)}
def sum_shift(fn, n, gap):
    parts = [fn() for _ in range(n)]; L = int(gap*SR*(n-1)) + len(parts[0]); y = np.zeros(L)
    for i, p in enumerate(parts): y[int(i*gap*SR):int(i*gap*SR)+len(p)] += p
    return y

def when(line, w):
    if w == 'end': return starts[line] + timing[line]['dur']
    if isinstance(w, (list, tuple)) and w[0] == 'word': return starts[line] + timing[line]['words'][w[1]][1]
    return segs[line][0] + w

for n, (a, b) in segs.items():
    if n != CFG.ORDER[0]: place(hits, whoosh(), a-0.18, .25)
for kind, line, w in CFG.SFX:
    fn, g = FX[kind]; place(hits, fn(), when(line, w), g)

act = (uniform_filter1d(np.abs(vo), int(.05*SR)) > .006).astype(float)
act = uniform_filter1d(uniform_filter1d(act, int(.25*SR)), int(.25*SR))
mix = bed*(1 - .55*np.clip(act*1.4, 0, 1)) + hits + vo
mix = np.tanh(mix*1.3)/np.tanh(1.3)
mix /= np.max(np.abs(mix))*1.05
f = int(.01*SR); mix[:f] *= np.linspace(0, 1, f); mix[-f:] *= np.linspace(1, 0, f)
sf.write('mix.wav', np.stack([mix, mix], 1), SR, subtype='PCM_16')
print('ok', round(T, 2))
