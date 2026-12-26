"""New scenes for episode 15 (inside the cistern: columns in water, the column with the mark and keyhole, the key in the slot)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import chars as C
sys.path.insert(0, '/home/claude/ep2')
import draw_ep2 as E2

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save
STONE = D.hexc('6A6256')
STONE_L = D.hexc('8A8070')
STONE_D = D.hexc('3A3530')
WATER = D.hexc('0E2638')
BRASS = D.hexc('C9973A')
BEAM = (1, .95, .8)

def column(ctx, x, top, bot, w, light=1.0):
    """a stone column standing in water: capital, shaft with a lit side"""
    D.rect(ctx, x-w/2, top, w, bot-top, STONE, light)
    D.rect(ctx, x-w/2, top, w*0.28, bot-top, STONE_L, .5*light)
    D.rect(ctx, x+w*0.25, top, w*0.25, bot-top, STONE_D, .6*light)
    D.poly(ctx, [(x-w*0.9, top-w*0.35), (x+w*0.9, top-w*0.35), (x+w/2, top), (x-w/2, top)], STONE_L, light)
    D.rect(ctx, x-w*0.95, top-w*0.5, w*1.9, w*0.18, STONE, light)

def cistern_bg(ctx):
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0C0F14'), D.hexc('07090C'))
    # vaulted ceiling arches
    for k in range(-1, 6):
        x0 = k*260
        ctx.move_to(x0, 520); ctx.curve_to(x0, 250, x0+260, 250, x0+260, 520)
        ctx.set_source_rgba(*STONE_D, .6); ctx.set_line_width(26); ctx.stroke()
    # rows of columns receding: far ones dark and small
    rows = [(0.35, 120, 60, 760), (0.55, 190, 95, 880), (0.8, 320, 150, 1060)]
    for light, gap, w, bot in rows:
        top = 520 - (w - 60)*0.6
        x = (BW % gap)/2 - gap
        while x < BW + gap:
            column(ctx, x, top, bot+ (w*1.2), w, light)
            x += gap*2.2
    # water surface
    D.vgrad(ctx, 0, 1150, BW, BH-1150, D.hexc('123248'), WATER)
    rnd = random.Random(15)
    for _ in range(70):
        y = rnd.uniform(1180, BH); ww = rnd.uniform(60, 220)*(0.6 + (y-1150)/900)
        ctx.set_source_rgba(.75, .9, 1, rnd.uniform(.05, .18)); ctx.set_line_width(4)
        x = rnd.uniform(0, BW); ctx.move_to(x, y); ctx.line_to(x+ww, y); ctx.stroke()

def cistern(name):
    s, ctx = surf2(); cistern_bg(ctx)
    # two flashlight beams from below sweeping up the columns
    for (x0, x1, x2) in ((260, 120, 520), (930, 700, 1080)):
        ctx.move_to(x0, BH); ctx.line_to(x1, 300); ctx.line_to(x2, 300); ctx.close_path()
        g = cairo.LinearGradient(0, BH, 0, 300); g.add_color_stop_rgba(0, *BEAM, .32); g.add_color_stop_rgba(1, *BEAM, 0)
        ctx.set_source(g); ctx.fill()
    # foreground column, big, lit
    column(ctx, 160, 320, 1400, 230, 1.0)
    column(ctx, 1060, 380, 1400, 200, .9)
    D.vgrad(ctx, 0, 1380, BW, BH-1380, D.hexc('163A52'), WATER)
    for i in range(6):
        ctx.set_source_rgba(.75, .9, 1, .15); ctx.set_line_width(5)
        ctx.move_to(60+i*190, 1500+i*60); ctx.line_to(200+i*190, 1500+i*60); ctx.stroke()
    # the three friends wading in from the bottom, seen from behind as silhouettes with colour cues
    for x, coat, sc in ((360, D.COAT, 1.0), (620, D.hexc('B23A2E'), 1.05), (860, D.hexc('5B4A7A'), .95)):
        ctx.save(); ctx.translate(x, 1820); ctx.scale(sc, sc)
        ctx.move_to(-110, 0); ctx.curve_to(-120, -160, -90, -300, 0, -310); ctx.curve_to(90, -300, 120, -160, 110, 0); ctx.close_path(); D.fill(ctx, coat)
        hair = D.hexc('2A1A10') if x != 360 else D.HAIR
        D.circle(ctx, 0, -380, 78, hair)
        if x == 360:
            D.poly(ctx, [(-70, -300), (70, -300), (60, -260), (-60, -260)], D.SCARF)
        if x == 860:
            D.circle(ctx, 0, -380, 78, D.hexc('6A3B22')); D.rect(ctx, -80, -380, 160, 120, D.hexc('6A3B22'))
        ctx.restore()
    D.vgrad(ctx, 0, 1820, BW, BH-1820, D.hexc('163A52'), WATER)
    for i in range(8):
        ctx.set_source_rgba(.8, .95, 1, .25); ctx.set_line_width(5)
        ctx.move_to(20+i*150, 1840+(i % 3)*40); ctx.line_to(140+i*150, 1840+(i % 3)*40); ctx.stroke()
    save(s, name)

def column_close(ctx, key=False):
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0B0E12'), D.hexc('06080A'))
    D.rect(ctx, 214, 0, 760, BH, STONE)
    D.rect(ctx, 214, 0, 200, BH, STONE_L, .45)
    D.rect(ctx, 790, 0, 184, BH, STONE_D, .65)
    rnd = random.Random(3)
    for _ in range(60):
        D.circle(ctx, rnd.uniform(230, 960), rnd.uniform(0, BH), rnd.uniform(6, 22), STONE_D, .35)
    # moss / water line
    D.rect(ctx, 214, 1640, 760, 40, D.hexc('2E4A36'), .7)
    D.vgrad(ctx, 0, 1680, BW, BH-1680, D.hexc('163A52'), WATER)
    # flashlight spot on the mark
    D.glow(ctx, 594, 940, 520, D.hexc('FFF0C8'), .45)
    # carved mark
    E2.symbol(ctx, 594, 940, 230, D.hexc('2A2520'), .95, 26)
    E2.symbol(ctx, 590, 934, 230, D.hexc('C9B9A0'), .5, 10)
    # keyhole in the centre
    D.circle(ctx, 594, 905, 34, D.hexc('050505'))
    D.poly(ctx, [(578, 920), (610, 920), (624, 1010), (564, 1010)], D.hexc('050505'))
    if key:
        D.glow(ctx, 594, 960, 300, D.hexc('E8C060'), .55)
        ctx.save(); ctx.translate(594, 960)
        D.rect(ctx, -24, -10, 48, 380, BRASS)
        ctx.set_source_rgb(*BRASS); ctx.set_line_width(40); ctx.arc(0, 480, 120, 0, 2*math.pi); ctx.stroke()
        E2.symbol(ctx, 0, 480, 50, D.hexc('6B4A14'), .9, 8)
        ctx.restore()
        # Deniz's hand on the bow (green sleeve)
        D.hand(ctx, 600, 1560, 2.6, -math.pi/2)
        # glowing cracks in the stone, the column is waking up
        ctx.set_source_rgba(1, .85, .45, .85); ctx.set_line_width(6)
        for (a, L) in ((0.3, 300), (2.6, 260), (3.9, 320), (5.4, 280)):
            ctx.move_to(594 + math.cos(a)*250, 940 + math.sin(a)*250)
            ctx.line_to(594 + math.cos(a+0.15)*(250+L*0.5), 940 + math.sin(a+0.15)*(250+L*0.5))
            ctx.line_to(594 + math.cos(a-0.05)*(250+L), 940 + math.sin(a-0.05)*(250+L))
            ctx.stroke()

def column_mark(name):
    s, ctx = surf2(); column_close(ctx, False); save(s, name)

def column_key(name):
    s, ctx = surf2(); column_close(ctx, True); save(s, name)

if __name__ == '__main__':
    cistern('cistern.png'); column_mark('column_mark.png'); column_key('column_key.png')
    print('done')
