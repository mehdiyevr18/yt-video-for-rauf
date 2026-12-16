import os, sys, json, math, re, subprocess
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.abspath(sys.argv[1]); os.chdir(HERE); sys.path.insert(0, HERE)
import config as CFG
W, H, FPS = 1080, 1920, 30
ART = 'art/'
FX = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'

# ---------------- timeline from voice files ----------------
timing = json.load(open('timing.json'))   # name -> {"dur":..., "words":[[w,start,end],...]}
ORDER = CFG.ORDER
LEAD = CFG.LEAD
TAIL = CFG.TAIL
GAP = 0.12
starts = {}; t = 0.0
for n in ORDER:
    t += LEAD.get(n, 0.0); starts[n] = t
    t += timing[n]['dur'] + TAIL.get(n, GAP)
TOTAL = t
def seg(n): return starts[n] - LEAD.get(n, 0.0), starts[n] + timing[n]['dur'] + TAIL.get(n, GAP)

# ---------------- art ----------------
cache = {}
def art(name):
    if name not in cache:
        while len(cache) >= 3: cache.pop(next(iter(cache)))
        p = ART + name if os.path.exists(ART + name) else '/home/claude/studio/art_common/' + name
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
        if im.shape[2] == 4: im = im[:, :, :3]
        cache[name] = im
    return cache[name]
AW, AH = 2376, 4224

def ease(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def eout(x): x = min(1, max(0, x)); return 1-(1-x)**3

def cam_matrix(z, cx, cy, sx=0, sy=0):
    k = z*W/AW*1.1  # z=1 shows the art's 1080x1920 centre area
    # keep window inside the art
    hw, hh = W/2/k, H/2/k
    px = min(max(cx*AW, hw), AW-hw); py = min(max(cy*AH, hh), AH-hh)
    return np.float32([[k, 0, W/2 - k*px + sx], [0, k, H/2 - k*py + sy]]), k, px, py

def render_art(img, M):
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if M[0, 0] < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def project(M, x, y):  # art px -> frame px
    return M[0, 0]*x + M[0, 2], M[1, 1]*y + M[1, 2]

def paste_rgba(dst, src, x, y, alpha=1.0):
    h, w = src.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x+w), min(H, y+h)
    if x0 >= x1 or y0 >= y1: return
    s = src[y0-y:y1-y, x0-x:x1-x]
    a = s[:, :, 3:4].astype(np.float32)/255*alpha
    d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (d*(1-a) + s[:, :, :3].astype(np.float32)*a).astype(np.uint8)

def load_rgba(path):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3: im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
    return im


# vignette
yy, xx = np.mgrid[0:H, 0:W]
r = np.sqrt(((xx-W/2)/(W*0.62))**2 + ((yy-H/2)/(H*0.62))**2)
VIG = np.clip(1.08 - 0.55*np.clip(r-0.45, 0, 1)**1.4*1.6, 0.45, 1.0).astype(np.float32)[:, :, None]

# ---------------- captions ----------------
GOLDW = set(CFG.GOLD)
def chunks_for(n):
    words = timing[n]['words']
    out = []; cur = []
    for w in words:
        cur.append(w)
        txt = ' '.join(x[0] for x in cur)
        if len(cur) >= 2 or len(txt) >= 11 or w[0].endswith(('.', ',', '?')):
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, c in enumerate(out):
        a = c[0][1]; b = out[i+1][0][1] if i+1 < len(out) else c[-1][2] + 0.35
        res.append((' '.join(x[0] for x in c), a, b, [x[0] for x in c]))
    return res

capcache = {}
def caption_img(text, words, villain=False):
    key = (text, villain)
    if key in capcache: return capcache[key]
    size = 96 if len(text) <= 12 else 84
    if len(text) > 16: size = 76
    f = ImageFont.truetype(FX, size)
    def tr_up(w): return w.replace('i', 'İ').replace('ı', 'I').upper()
    def clean(w): return w.strip('.,?!')
    ws = [clean(w) for w in text.split(' ')]
    disp_words = [tr_up(w) for w in ws]
    disp = ' '.join(disp_words)
    tmp = Image.new('RGBA', (10, 10)); d = ImageDraw.Draw(tmp)
    wid = int(d.textlength(disp, font=f)) + 60
    im = Image.new('RGBA', (min(wid, 1060), size+60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = (im.width - d.textlength(disp, font=f))/2
    gold = {clean(g) for g in GOLDW}
    for w, dw in zip(ws, disp_words):
        col = (240, 201, 106) if w.lower() in gold else (255, 255, 255)
        if villain: col = (190, 205, 230)
        d.text((x, 20), dw, font=f, fill=col, stroke_width=9, stroke_fill=(10, 8, 6))
        x += d.textlength(dw + ' ', font=f)
    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    capcache[key] = arr; return arr

def pill(text, size=30, fg=(212, 168, 75), bg=(22, 12, 8, 170)):
    f = ImageFont.truetype(FB, size)
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10))); w = int(tmp.textlength(text, font=f))
    im = Image.new('RGBA', (w+56, size+30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width-1, im.height-1), (size+30)//2, fill=bg)
    d.text((28, 13), text, font=f, fill=fg+(255,))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
BADGE = pill(f'KAYIP HARİTANIN SIRRI · BÖLÜM {CFG.N}')
TIME3 = pill('3 SAAT ÖNCE', 40, (245, 238, 220), (160, 30, 20, 220))
NEXT = pill(getattr(CFG, 'NEXT_TEXT', f'BÖLÜM {CFG.N+1} · YARIN 19:00'), 34, (245, 238, 220), (22, 12, 8, 200))

# ---------------- shots ----------------
# each: (line, art or callable, cam(t_rel_norm) -> (z,cx,cy), extras)
def lin(a, b): return lambda u: tuple(a[i]+(b[i]-a[i])*ease(u) for i in range(3))
def punch(a, b, k=0.25): return lambda u: tuple(a[i]+(b[i]-a[i])*eout(u/k) for i in range(3))

SHOTS = CFG.shots(lin, punch)

def shot_frame(i, tt):
    line, a, cam, ex = SHOTS[i]
    s0, s1 = seg(line); u = (tt - s0)/(s1 - s0); rel = tt - s0
    z, cx, cy = cam(u)
    sx = sy = 0
    for k in ex.get('knocks', []) + ex.get('shake', []):
        d = rel - k
        if 0 <= d < 0.3: sx += 22*math.sin(d*90)*math.exp(-d*12); sy += 12*math.cos(d*70)*math.exp(-d*12)
    if ex.get('knocks_at_end'):
        for k in knock_times_end(line):
            d = tt - k
            if 0 <= d < 0.3: sx += 26*math.sin(d*90)*math.exp(-d*12); sy += 14*math.cos(d*70)*math.exp(-d*12)
    if 'buzz' in ex and rel > ex['buzz'] and (rel*2.5) % 1 < 0.6:
        sx += 7*math.sin(rel*140); sy += 4*math.cos(rel*120)
    if 'pre' in ex and rel < ex['pre'][0]:
        z, cx, cy = ex['pre'][2]; z += 0.08*rel
    M, k, px, py = cam_matrix(z, cx, cy, sx, sy)
    # choose art
    if a == 'desk':
        name = 'desk_blink.png' if any(0 <= rel-b < 0.13 for b in ex.get('blink', [])) else 'desk_open.png'
    elif a == 'photo':
        name = 'photo_blink.png' if any(0 <= rel-b < 0.13 for b in ex.get('blink', [])) else 'photo_open.png'
    elif a == 'door':
        name = 'door_wide.png' if rel > 0.25 else 'door_open.png'
    else:
        name = a
    if 'pre' in ex and rel < ex['pre'][0]: name = ex['pre'][1]
    img = art(name)
    if 'flash_word' in ex:
        ex = dict(ex); ex['flash'] = [timing[line]['words'][ex['flash_word']][1] + starts[line] - s0]
    if False:
        img = img.copy()
        kp = (200 + 40*math.sin(rel*8), 1150 + rel*230)
        kh, kw = KNIFE.shape[:2]
        x, y = int(kp[0]), int(kp[1])
        a_ = KNIFE[:, :, 3:4].astype(np.float32)/255
        reg = img[y:y+kh, x:x+kw].astype(np.float32)
        img[y:y+kh, x:x+kw] = (reg*(1-a_) + KNIFE[:, :, :3]*a_).astype(np.uint8)
    fr = render_art(img, M)
    # effects
    if ex.get('flicker'):
        f = 1.0 - 0.35*(0.9 < rel < 1.0) - 0.25*(1.3 < rel < 1.38) - 0.3*(3.2 < rel < 3.28)
        fr = cv2.convertScaleAbs(fr, alpha=f)
    if 'dark' in ex:
        fr = cv2.convertScaleAbs(fr, alpha=ex['dark'] - 0.1*u)
    fr = (fr.astype(np.float32)*VIG).clip(0, 255).astype(np.uint8)
    if 'glint' in ex:
        g0, (gx, gy) = ex['glint']; d = u - g0
        if 0 <= d < 0.35:
            al = math.sin(min(1, d/0.35)*math.pi)
            px_, py_ = project(M, gx, gy)
            sc = 0.6 + 0.6*al
            g = cv2.resize(GLINT, None, fx=sc, fy=sc)
            paste_rgba(fr, g, px_-g.shape[1]/2, py_-g.shape[0]/2, al)
    for fl in ex.get('flash', []):
        d = rel - fl
        if 0 <= d < 0.25:
            fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, 255), 0.85*(1-d/0.25), 0)
    return fr

KNOCK_END = {}
def knock_times_end(line):
    if line not in KNOCK_END:
        e = starts[line] + timing[line]['dur'] + 0.1
        KNOCK_END[line] = [e, e+0.32, e+0.64]
    return KNOCK_END[line]

CAPS = []
for n in ORDER:
    for text, a, b, words in chunks_for(n):
        CAPS.append((text, starts[n]+a, starts[n]+b, words, n.startswith('K')))

HOOK_TEXT = getattr(CFG, 'HOOK_TEXT', None)
def hook_img(text):
    f = ImageFont.truetype(FX, 120); d = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    while d.textlength(text, font=f) > 860: f = ImageFont.truetype(FX, f.size - 6)
    w = int(d.textlength(text, font=f)); im = Image.new('RGBA', (w + 60, f.size + 70), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((30, 25), text, font=f, fill=(255, 214, 80), stroke_width=12, stroke_fill=(10, 8, 5))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
HOOK_IM = hook_img(HOOK_TEXT) if HOOK_TEXT else None
def frame_at(tt):
    i = 0
    for j, (line, *_r) in enumerate(SHOTS):
        if tt >= seg(line)[0]: i = j
    fr = shot_frame(i, tt)
    paste_rgba(fr, BADGE, (W-BADGE.shape[1])/2, 200)
    if HOOK_IM is not None and tt < 2.4:
        sc = 1.0 + 0.12*max(0, 1 - tt/0.12); al = 1.0 if tt < 2.1 else (2.4 - tt)/0.3
        im = cv2.resize(HOOK_IM, None, fx=sc, fy=sc) if sc != 1.0 else HOOK_IM
        paste_rgba(fr, im, (W-im.shape[1])/2, 560 - im.shape[0]/2, al)
    l13a, _ = seg(ORDER[-1])
    if tt >= l13a + 0.3:
        paste_rgba(fr, NEXT, (W-NEXT.shape[1])/2, 1560, min(1, (tt-l13a-0.3)/0.2))
    cur_line = SHOTS[[j for j, (ln, *_r) in enumerate(SHOTS) if tt >= seg(ln)[0]][-1] if tt >= 0 else 0][0]
    cap_y = 1480 if cur_line in CFG.CAP_LOW else 1150
    for text, a, b, words, vil in ([] if os.environ.get('NOCAP') else CAPS):
        if a <= tt < b:
            im = caption_img(text, words, vil); d = tt - a
            sc = 1.0 + 0.22*max(0, 1 - d/0.1)
            if sc != 1.0: im = cv2.resize(im, None, fx=sc, fy=sc)
            paste_rgba(fr, im, (W-im.shape[1])/2, cap_y - im.shape[0]/2)
            break
    return fr

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        for s in sys.argv[3:]:
            tt = float(s); cv2.imwrite(f'still_{tt:05.2f}.jpg', frame_at(tt), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print('TOTAL', TOTAL); sys.exit()
    json.dump({'starts': starts, 'total': TOTAL, 'knocks': [],
               'segs': {n: seg(n) for n in ORDER}}, open('cues.json', 'w'), indent=1)
    nf = int(round(TOTAL*FPS))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', 'video.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(nf):
        p.stdin.write(frame_at(f/FPS).tobytes())
        if f % 150 == 0: print('frame', f, '/', nf, flush=True)
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace('video.tmp.mp4', 'video.mp4')
    print('done', rc, TOTAL)
