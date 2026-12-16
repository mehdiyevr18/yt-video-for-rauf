"""2x-resolution art for episode 1 v2, reusing the drawing code in draw.py"""
import os, math, random
import cairocffi as cairo
import draw as D

S = 2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v2', 'art')
os.makedirs(OUT, exist_ok=True)

def surf2(w=D.BW, h=D.BH):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w*S), int(h*S))
    c = cairo.Context(s); c.scale(S, S)
    return s, c
D.surf = surf2
D.OUT = OUT

def save(s, n): s.write_to_png(os.path.join(OUT, n))

def desk(eyes, mouth, name):
    s, ctx = surf2(); D.interior(ctx)
    D.deniz(ctx, 560, 960, 1.15, look=0.2, eyes=eyes, mouth=mouth)
    ctx.save(); ctx.translate(640, 1360); ctx.rotate(-0.05)
    D.rect(ctx, -10, 40, 380, 34, D.PAPER); D.rect(ctx, -20, 0, 400, 44, D.BOOK)
    D.rect(ctx, -20, 70, 400, 16, D.BOOK); D.rect(ctx, 20, 12, 320, 6, D.GOLD, .7)
    ctx.restore()
    D.hand(ctx, 600, 1390, 1.1, 0.1); D.hand(ctx, 980, 1400, 1.1, math.pi-0.1)
    save(s, name)

def photo(eyes, mouth, name):
    s, ctx = surf2(); D.interior(ctx)
    D.deniz(ctx, 360, 900, 1.15, look=0.6, eyes=eyes, mouth=mouth)
    # reuse the frame drawing from s6 by drawing it here
    ctx.save(); ctx.translate(760, 1050); ctx.rotate(0.06)
    D.rect(ctx, -250, -330, 500, 640, D.hexc('2A1A0E')); D.rect(ctx, -225, -305, 450, 590, D.GOLD)
    D.vgrad(ctx, -205, -285, 410, 550, D.hexc('D8C39A'), D.hexc('B89C70'))
    dk = D.hexc('5A4128')
    D.poly(ctx, [(-150, 265), (-130, 40), (130, 40), (150, 265)], dk)
    ctx.save(); ctx.scale(1, 1.12); D.circle(ctx, 0, -75, 72, D.hexc('C8A47C')); ctx.restore()
    ctx.move_to(-78, -110); ctx.curve_to(-70, -190, 70, -190, 78, -110); ctx.close_path(); D.fill(ctx, D.hexc('4A3A2A'))
    D.rect(ctx, -92, -122, 184, 18, D.hexc('3A2C20'))
    D.circle(ctx, -26, -85, 6, dk); D.circle(ctx, 26, -85, 6, dk)
    ctx.move_to(-40, -45); ctx.curve_to(-20, -60, 20, -60, 40, -45); ctx.curve_to(20, -38, -20, -38, -40, -45); D.fill(ctx, D.hexc('EFE6D4'))
    ctx.move_to(-62, -60); ctx.line_to(-66, -10); ctx.move_to(62, -60); ctx.line_to(66, -10)
    ctx.set_source_rgb(*D.hexc('EFE6D4')); ctx.set_line_width(8); ctx.stroke()
    D.rect(ctx, -90, 90, 180, 130, D.hexc('6B4226')); D.rect(ctx, -70, 110, 140, 5, D.GOLD, .7)
    D.rect(ctx, -60, 140, 120, 4, D.GOLD, .5)
    ctx.restore()
    D.hand(ctx, 470, 1300, 1.0, -0.3)
    save(s, name)

def door(eyes, mouth, name):
    s, ctx = surf2(); D.interior(ctx, door=True)
    D.deniz(ctx, 430, 980, 1.15, look=0.9, eyes=eyes, mouth=mouth)
    D.rect(ctx, 220, 1385, 420, 40, D.BOOK)
    D.poly(ctx, [(230, 1385), (330, 1360), (360, 1385)], D.PAPER)
    save(s, name)

def handle():
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, D.BW, D.BH, D.hexc('4A2F1C'), D.hexc('2E1C10'))
    # wood grain
    rnd = random.Random(9)
    for i in range(40):
        x = rnd.uniform(0, D.BW); ctx.move_to(x, 0)
        ctx.curve_to(x+rnd.uniform(-30, 30), 700, x+rnd.uniform(-30, 30), 1400, x+rnd.uniform(-20, 20), D.BH)
        ctx.set_source_rgba(0, 0, 0, .12); ctx.set_line_width(rnd.uniform(2, 6)); ctx.stroke()
    D.glow(ctx, 700, 1000, 700, D.LAMP, .25)
    # brass plate + lever handle + keyhole
    D.rrect(ctx, 620, 700, 150, 560, 40); D.fill(ctx, D.hexc('B8862E'))
    D.rrect(ctx, 640, 720, 110, 520, 30); D.fill(ctx, D.hexc('D4A84B'))
    D.circle(ctx, 695, 900, 46, D.hexc('9A6E22'))
    D.rrect(ctx, 300, 870, 420, 64, 32); D.fill(ctx, D.hexc('E6BC5E'))
    D.rect(ctx, 320, 884, 380, 10, D.hexc('FFF1C4'), .6)
    D.circle(ctx, 695, 1120, 18, D.hexc('1A110A')); D.rect(ctx, 688, 1120, 14, 50, D.hexc('1A110A'))
    # hand reaching from left
    D.hand(ctx, 170, 905, 2.6, 0.0)
    save(s, 'handle.png')

if __name__ == '__main__':
    D.s9_glass()      # -> s9.png, glint.png (2x)
    D.s4_cut()        # -> s4.png, knife.png
    D.s5_map()
    D.s7_corner()
    for e, m, n in (('open', 'smile', 'desk_open.png'), ('closed', 'smile', 'desk_blink.png')):
        desk(e, m, n)
    for e, m, n in (('open', 'flat', 'photo_open.png'), ('closed', 'flat', 'photo_blink.png'), ('wide', 'o', 'photo_wide.png')):
        photo(e, m, n)
    for e, m, n in (('wide', 'o', 'door_wide.png'), ('closed', 'flat', 'door_blink.png'), ('open', 'flat', 'door_open.png')):
        door(e, m, n)
    handle()
    print(sorted(os.listdir(OUT)))
