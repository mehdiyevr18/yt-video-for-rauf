"""Build one episode once all its voice lines exist: python3 build_ep.py N"""
import os, sys, json, shutil, subprocess, glob
n = int(sys.argv[1]); E = f'/home/claude/eps/e{n}'
sys.path.insert(0, E); import config as C
def run(cmd, **kw):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, **kw)
    if r.returncode: print(r.stdout[-2000:], r.stderr[-3000:]); sys.exit(f'FAILED: {cmd}')
    return r.stdout
for ln in C.ORDER:
    src = f'/home/claude/eps/vo/e{n}_{ln}.wav'
    if not os.path.exists(src): sys.exit(f'missing {src}')
    shutil.copy(src, f'{E}/{ln}.wav')
    if ln.startswith('K'):
        run(f'ffmpeg -v error -y -i {E}/{ln}.wav -af "rubberband=pitch=0.80:formant=shifted:pitchq=quality,lowpass=f=3600,bass=g=4:f=110,aecho=0.8:0.6:50:0.18" {E}/{ln}_fx.wav')
run(f'python3 /home/claude/eps/timing_ep.py {E}')
run(f'nice -n 5 python3 /home/claude/eps/compose_ep.py {E}')
run(f'python3 /home/claude/eps/audio_ep.py {E}')
title = C.TITLE.replace('ı', 'i').replace('İ', 'I').replace('ş', 's').replace('ç', 'c').replace('ğ', 'g').replace('ü', 'u').replace('ö', 'o').replace('Ü', 'U').replace('Ç', 'C').replace('Ş', 'S').replace('Ö', 'O')
out = f'/home/claude/out/Sonsuz Hikaye - Bolum {n} - {title}.mp4'
run(f'ffmpeg -v error -y -i {E}/video.mp4 -i {E}/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "{out}"')
print('OUT', out)
