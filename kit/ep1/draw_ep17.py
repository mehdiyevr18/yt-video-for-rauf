"""New scenes for episode 17 (three men with flashlights in the cistern, Emre shouting 'run', running up the steps to the night sky)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import draw_ep15 as E15
import draw_ep16 as E16
import chars as C

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save
WATER = E15.WATER

def man(ctx, x, y, s, beam_to=None):
    """a hatted man in a long black coat, wading, holding a flashlight towards the viewer"""
    coat = D.hexc('0C0E14'); edge = D.hexc('3A4258')
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.curve_to(-130, -250, -100, -470, 0, -480); ctx.curve_to(100, -470, 130, -250, 120, 0); ctx.close_path(); D.fill(ctx, coat)
    ctx.move_to(-120, 0); ctx.curve_to(-130, -250, -100, -470, 0, -480); ctx.curve_to(100, -470, 130, -250, 120, 0)
    ctx.set_source_rgba(*edge, .9); ctx.set_line_width(7); ctx.stroke()
    D.circle(ctx, 0, -540, 62, coat)
    ctx.save(); ctx.translate(0, -585); ctx.scale(1, .22); D.circle(ctx, 0, 0, 150, coat); ctx.restore()
    D.rect(ctx, -70, -680, 140, 100, coat)
    ctx.set_source_rgba(*edge, .9); ctx.set_line_width(6)
    ctx.save(); ctx.translate(0, -585); ctx.scale(1, .22); ctx.arc(0, 0, 150, math.pi, 2*math.pi); ctx.restore(); ctx.stroke()
    # arm forward with the torch
    D.rrect(ctx, 70, -400, 60, 200, 28); D.fill(ctx, coat)
    D.circle(ctx, 100, -200, 34, D.hexc('FFF4D8'))
    ctx.restore()
    return (x + 100*s, y - 200*s)

def cistern_men(name):
    s, ctx = surf2(); E15.cistern_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .45)
    D.vgrad(ctx, 0, 1560, BW, BH-1560, D.hexc('163A52'), WATER)
    pts = []
    for (x, y, sc) in ((300, 1560, .95), (640, 1520, 1.15), (960, 1580, .95)):
        pts.append(man(ctx, x, y, sc))
    for (px, _) in pts:
        for r in (110, 210, 330):
            ctx.save(); ctx.translate(px-60, 1575); ctx.scale(1, .16)
            ctx.set_source_rgba(.8, .95, 1, .42 - r/1100); ctx.set_line_width(24); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore(); ctx.stroke()
    # the three beams cutting towards the viewer
    for (px, py) in pts:
        ctx.move_to(px, py); ctx.line_to(px - 420, BH); ctx.line_to(px + 420, BH); ctx.close_path()
        g = cairo.LinearGradient(px, py, px, BH); g.add_color_stop_rgba(0, 1, .96, .82, .4); g.add_color_stop_rgba(1, 1, .96, .82, 0)
        ctx.set_source(g); ctx.fill()
        D.glow(ctx, px, py, 170, D.hexc('FFF0C8'), .8)
    save(s, name)

def emre_shout(name):
    s, ctx = surf2(); E15.cistern_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .4)
    D.glow(ctx, BW/2, 1150, 700, D.hexc('FFE6B0'), .35)
    C.emre(ctx, BW/2, 1200, 2.6, look=-0.3, eyes='wide', mouth='o')
    D.vgrad(ctx, 0, 1900, BW, BH-1900, D.hexc('163A52'), WATER)
    for i in range(6):
        ctx.set_source_rgba(.8, .95, 1, .25); ctx.set_line_width(6)
        ctx.move_to(60+i*190, 1960+(i % 3)*60); ctx.line_to(200+i*190, 1960+(i % 3)*60); ctx.stroke()
    save(s, name)

def run_up(name):
    """looking up the stone stairwell: a square of night sky with the moon, three friends climbing fast"""
    s, ctx = surf2()
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0A0C10'), D.hexc('050608'))
    E16.blocks(ctx, 0, 0, BW, BH, 21)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .5)
    # opening at the top: night sky and moon
    ox, oy, ow, oh = 260, 120, 680, 520
    D.vgrad(ctx, ox, oy, ow, oh, D.hexc('1B2A4A'), D.hexc('2A3C62'))
    rnd = random.Random(3)
    for _ in range(40):
        D.circle(ctx, rnd.uniform(ox, ox+ow), rnd.uniform(oy, oy+oh), rnd.uniform(1.5, 4), D.CREAM, rnd.uniform(.4, .9))
    D.glow(ctx, ox+ow*0.7, oy+170, 160, D.hexc('F4ECD0'), .5); D.circle(ctx, ox+ow*0.7, oy+170, 62, D.hexc('F4ECD0'))
    D.glow(ctx, ox+ow/2, oy+oh, 520, D.hexc('9AB0D8'), .3)
    # steps rising towards the opening
    for k in range(10):
        t = k/10
        y = BH - 160 - k*135
        w = (BW-200)*(1-t*0.45)
        x = BW/2 - w/2
        D.rect(ctx, x, y, w, 36, D.hexc('8C7C62'), .9-t*.4)
        D.rect(ctx, x, y+36, w, 99, D.hexc('3A3226'), .9-t*.4)
    # three figures climbing (backs), Leyla ahead, then Deniz, Emre last
    def back(x, y, sc, coat, hair, scarf=None, bag=False):
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        ctx.move_to(-120, 0); ctx.curve_to(-130, -220, -95, -360, 0, -370); ctx.curve_to(95, -360, 130, -220, 120, 0); ctx.close_path(); D.fill(ctx, coat)
        D.rect(ctx, -90, 0, 60, 160, D.hexc('1E2230')); D.rect(ctx, 30, -40, 60, 150, D.hexc('1E2230'))   # legs mid-stride
        D.circle(ctx, 0, -450, 85, hair)
        if scarf: D.poly(ctx, [(-80, -365), (80, -365), (70, -320), (-70, -320)], scarf)
        if bag:
            ctx.set_source_rgb(*D.hexc('6B4226')); ctx.set_line_width(14); ctx.move_to(-90, -340); ctx.line_to(80, -60); ctx.stroke()
        ctx.restore()
    back(640, 900, .8, D.hexc('5B4A7A'), D.hexc('6A3B22'), bag=True)
    back(470, 1300, 1.05, D.COAT, D.HAIR, scarf=D.SCARF)
    back(760, 1780, 1.35, D.hexc('B23A2E'), D.hexc('2A1A10'))
    # motion streaks
    ctx.set_source_rgba(1, 1, 1, .12); ctx.set_line_width(6)
    for _ in range(30):
        x = rnd.uniform(200, 1000); y = rnd.uniform(700, 2000)
        ctx.move_to(x, y); ctx.line_to(x, y+rnd.uniform(60, 160)); ctx.stroke()
    save(s, name)

if __name__ == '__main__':
    cistern_men('cistern_men.png'); emre_shout('emre_shout.png'); run_up('run_up.png')
    print('done')
