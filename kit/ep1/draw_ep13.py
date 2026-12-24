"""New scenes for episode 13 (the 1890 society photo, the map with the cistern mark)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
sys.path.insert(0, '/home/claude/ep2')
import draw_ep2 as E2

OUT = DE.OUT
surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save
INK = DE.INK
RED = D.hexc('A3241C')

def society_photo(name, glow_mark=True):
    """an old sepia group photo: seven men, faces unreadable, the mark painted on the wall behind them"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1A0E'), D.hexc('140C06'))
    for i in range(14): D.rect(ctx, 0, i*160, BW, 4, D.hexc('0E0804'), .6)
    D.glow(ctx, 594, 1000, 900, D.LAMP, .3)
    ctx.save(); ctx.translate(594, 1040); ctx.rotate(-0.04)
    D.rect(ctx, -500, -640, 1000, 1280, D.hexc('EFE3C4'))           # photo card
    D.vgrad(ctx, -450, -590, 900, 1080, D.hexc('CDB48A'), D.hexc('9C7F55'))
    ctx.save(); ctx.rectangle(-450, -590, 900, 1080); ctx.clip()
    sep = D.hexc('5A4128'); dk = D.hexc('3E2C1A'); mid = D.hexc('7A5E3C')
    # wall with the painted mark
    D.rect(ctx, -450, 150, 900, 340, D.hexc('8A6C46'))
    E2.symbol(ctx, 0, -370, 110, dk, .9, 16)
    if glow_mark:
        D.glow(ctx, 0, -370, 260, D.hexc('C9A060'), .35)
    rnd = random.Random(13)
    # back row of four, front row of three (seated)
    rows = [(-150, [-330, -110, 110, 330], 1.0), (110, [-220, 0, 220], 1.12)]
    for (y, xs, sc) in rows:
        for x in xs:
            ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
            D.poly(ctx, [(-95, 420), (-80, 60), (80, 60), (95, 420)], dk)        # long coat
            D.poly(ctx, [(-22, 60), (0, 140), (22, 60)], D.hexc('D8C7A2'))        # shirt
            ctx.save(); ctx.scale(1, 1.15); D.circle(ctx, 0, -10, 56, mid); ctx.restore()   # face, no features (faded)
            D.poly(ctx, [(-44, -60), (44, -60), (36, -128), (-36, -128)], D.hexc('6E1A12'))   # fez
            D.rect(ctx, 0, -128, 4, 30, dk)
            D.rect(ctx, -30, 8, 60, 10, dk, .6)                                    # moustache
            ctx.restore()
    # each front man holds one hand on the table with a ring
    D.rect(ctx, -450, 400, 900, 90, D.hexc('4A3420'))
    for x in (-220, 0, 220):
        D.circle(ctx, x, 400, 18, mid)
    # ageing: spots, scratches, vignette
    for _ in range(90): D.circle(ctx, rnd.uniform(-440, 440), rnd.uniform(-580, 480), rnd.uniform(2, 9), D.hexc('EFE3C4'), .25)
    ctx.set_source_rgba(*D.hexc('EFE3C4'), .3); ctx.set_line_width(2)
    for _ in range(8):
        x = rnd.uniform(-440, 440); ctx.move_to(x, -590); ctx.line_to(x + rnd.uniform(-40, 40), 490); ctx.stroke()
    g = cairo.RadialGradient(0, -50, 200, 0, -50, 720)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .15, .08, .02, .6)
    ctx.rectangle(-450, -590, 900, 1080); ctx.set_source(g); ctx.fill()
    ctx.restore()
    # caption written on the card
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(78)
    ctx.set_source_rgba(*INK, .9); t = 'İstanbul, 1890'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], 590); ctx.show_text(t)
    ctx.restore()
    save(s, name)

def finger(ctx, x, y, s, ang):
    """a pointing hand: index finger toward ang"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    D.rect(ctx, -260, -55, 160, 110, D.COAT)
    ctx.save(); ctx.scale(1.25, 1); D.circle(ctx, -60, 0, 60, D.SKIN); ctx.restore()
    D.rrect(ctx, -40, -46, 150, 34, 17); D.fill(ctx, D.SKIN)                    # index finger
    for dy in (-6, 18, 40): D.rrect(ctx, -40, dy-4, 60, 30, 15); D.fill(ctx, D.SKIN)
    ctx.set_source_rgba(*D.hexc('B98466'), .7); ctx.set_line_width(3)
    D.rrect(ctx, -40, -46, 150, 34, 17); ctx.stroke()
    ctx.restore()

def map_finger(name):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2716'), D.hexc('1F140C'))
    D.glow(ctx, 594, 1056, 900, D.LAMP, .35)
    D.mapdraw(ctx, 594, 1000, 1000, 1500)
    cx, cy = 594, 1000 + 1500*0.22
    D.glow(ctx, cx, cy, 160, D.hexc('E06A50'), .45)
    # finger from the lower right touching the circle's edge
    ang = math.atan2(cy - 1900, cx - 1000)
    finger(ctx, cx + 60 - math.cos(ang)*130*1.6, cy + 30 - math.sin(ang)*130*1.6, 1.6, ang)
    save(s, name)

def map_sarnic(name):
    """close on the red circle; next to it one handwritten word"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2716'), D.hexc('1F140C'))
    ctx.save(); ctx.translate(594, 1056); ctx.scale(3.2, 3.2); ctx.translate(-594, -1056 - 1500*0.22 + 40)
    D.mapdraw(ctx, 594, 1056, 1000, 1500)
    ctx.restore()
    D.glow(ctx, 594, 1056 - 128, 340, D.hexc('E06A50'), .3)
    ctx.save(); ctx.translate(594, 1580); ctx.rotate(-0.05)
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(190)
    t = 'Sarnıç'; e = ctx.text_extents(t)
    ctx.set_source_rgba(*D.hexc('E9D8A6'), .6); ctx.move_to(-e[2]/2-e[0]+5, 5); ctx.show_text(t)
    ctx.set_source_rgba(*D.hexc('7A1A12'), .95); ctx.move_to(-e[2]/2-e[0], 0); ctx.show_text(t)
    ctx.set_line_width(7); ctx.move_to(-e[2]/2, 40); ctx.curve_to(-100, 60, 100, 20, e[2]/2, 46); ctx.stroke()
    ctx.restore()
    D.glow(ctx, 594, 1520, 300, D.LAMP, .2)
    save(s, name)

if __name__ == '__main__':
    society_photo('society.png'); map_finger('map_finger.png'); map_sarnic('map_sarnic.png')
    print('done')
