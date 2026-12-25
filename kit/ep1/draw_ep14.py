"""New scenes for episode 14 (old city plans, the courtyard, the iron hatch with the mark, the stairs down)."""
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
IRON = D.hexc('2C2E33')
IRON_L = D.hexc('4A4D55')
STONE = D.hexc('5E5A52')
STONE_D = D.hexc('3A3732')

def plans(name):
    """an old city plan on the desk: dotted circle where the map's cistern should be, but only an empty block"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2716'), D.hexc('1F140C'))
    D.glow(ctx, 594, 1000, 900, D.LAMP, .35)
    rnd = random.Random(14)
    ctx.save(); ctx.translate(594, 1020); ctx.rotate(0.03)
    D.rect(ctx, -500, -720, 1000, 1440, D.hexc('E4D3A8'))
    D.rect(ctx, -500, -720, 1000, 1440, D.hexc('B89A66'), .15)
    ctx.set_source_rgba(*INK, .75); ctx.set_line_width(5)
    ctx.rectangle(-460, -680, 920, 1360); ctx.stroke()
    # street grid of blocks
    for i in range(7):
        for j in range(10):
            x = -430 + i*125 + rnd.uniform(-8, 8); y = -560 + j*120 + rnd.uniform(-8, 8)
            if (i, j) == (3, 4):
                continue
            D.rect(ctx, x, y, 100, 92, D.hexc('C9B386'))
            ctx.set_source_rgba(*INK, .5); ctx.set_line_width(2.5); ctx.rectangle(x, y, 100, 92); ctx.stroke()
    # the empty block where the cistern should be: dashed red circle with a question mark
    cx, cy = -430 + 3*125 + 50, -560 + 4*120 + 46
    D.glow(ctx, cx, cy, 200, D.hexc('E06A50'), .35)
    ctx.set_source_rgba(*RED, .95); ctx.set_line_width(9); ctx.set_dash([26, 18])
    ctx.arc(cx, cy, 120, 0, 2*math.pi); ctx.stroke(); ctx.set_dash([])
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(170)
    t = '?'; e = ctx.text_extents(t); ctx.set_source_rgba(*RED, .95); ctx.move_to(cx-e[2]/2-e[0], cy+e[3]/2); ctx.show_text(t)
    # title cartouche
    ctx.set_font_size(64); ctx.set_source_rgba(*INK, .9)
    t = 'İstanbul Planı, 1882'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], 640); ctx.show_text(t)
    ctx.restore()
    # Leyla's hands holding the edges
    old = D.COAT; D.COAT = D.hexc('5B4A7A')
    D.hand(ctx, 120, 1700, 1.3, 0.2); D.hand(ctx, 1070, 1700, 1.3, math.pi-0.2)
    D.COAT = old
    save(s, name)

def hatch(ctx, x, y, w, h, opened=False):
    """iron hatch in perspective (x,y centre on the ground)"""
    if not opened:
        ctx.save(); ctx.translate(x, y); ctx.scale(1, h/w)
        D.circle(ctx, 0, 0, w/2+30, STONE_D)
        D.circle(ctx, 0, 0, w/2, IRON)
        ctx.set_source_rgba(*IRON_L, .9); ctx.set_line_width(14); ctx.arc(0, 0, w/2-30, 0, 2*math.pi); ctx.stroke()
        for k in range(12):
            a = k*math.pi/6; D.circle(ctx, math.cos(a)*(w/2-14), math.sin(a)*(w/2-14), 9, IRON_L)
        E2.symbol(ctx, 0, 0, w*0.22, D.hexc('8A8D96'), .95, w*0.035)
        ctx.restore()

def courtyard_bg(ctx):
    DE.night_sky(ctx, 0, 1000)
    D.glow(ctx, 880, 260, 180, D.CREAM, .3); D.circle(ctx, 880, 260, 60, D.hexc('E8E2CF'))
    # old walls with an arch on each side
    D.rect(ctx, 0, 520, BW, 900, D.hexc('4A4038'))
    for r in range(18):
        off = 50 if r % 2 else 0
        for k in range(13):
            D.rect(ctx, k*100 + off - 50, 520 + r*50, 94, 44, D.hexc('544A40'))
    for ax in (240, 950):
        ctx.move_to(ax-130, 1420); ctx.line_to(ax-130, 900); ctx.curve_to(ax-130, 740, ax+130, 740, ax+130, 900)
        ctx.line_to(ax+130, 1420); ctx.close_path(); D.fill(ctx, D.hexc('120F12'))
    D.rect(ctx, 0, 500, BW, 30, D.hexc('2E2824'))
    # cobbled ground in perspective
    D.vgrad(ctx, 0, 1400, BW, BH-1400, D.hexc('2A2620'), D.hexc('17140F'))
    rnd = random.Random(7)
    for r in range(14):
        yy = 1420 + (r**1.5)*14
        for k in range(16):
            ww = 60 + r*8
            D.circle(ctx, k*ww + (r % 2)*ww/2 + rnd.uniform(-5, 5), yy, ww*0.3, D.hexc('36302A'), .7)

def courtyard(name):
    s, ctx = surf2(); courtyard_bg(ctx)
    # flashlight cone onto the hatch
    ctx.move_to(594, BH); ctx.line_to(240, 1700); ctx.line_to(950, 1700); ctx.close_path()
    g = cairo.LinearGradient(0, BH, 0, 1600); g.add_color_stop_rgba(0, 1, .95, .8, 0); g.add_color_stop_rgba(1, 1, .95, .8, .28)
    ctx.set_source(g); ctx.fill()
    D.glow(ctx, 594, 1720, 420, D.hexc('FFF0C8'), .45)
    hatch(ctx, 594, 1720, 560, 230)
    save(s, name)

def hatch_mark(name):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('24201A'), D.hexc('100E0B'))
    rnd = random.Random(9)
    for _ in range(140):
        D.circle(ctx, rnd.uniform(0, BW), rnd.uniform(0, BH), rnd.uniform(30, 80), D.hexc('2E2A24'), .8)
    D.glow(ctx, 594, 1056, 800, D.hexc('FFF0C8'), .4)
    hatch(ctx, 594, 1056, 1000, 1000)
    # wet sheen
    D.glow(ctx, 450, 900, 160, (1, 1, 1), .12)
    save(s, name)

def hatch_open(name):
    """looking down through the open hatch: stone steps spiralling into darkness, water glinting at the bottom"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('1E1B16'), D.hexc('0E0C0A'))
    rnd = random.Random(4)
    for _ in range(120):
        D.circle(ctx, rnd.uniform(0, BW), rnd.uniform(0, BH), rnd.uniform(30, 80), D.hexc('28241E'), .8)
    cx, cy = 594, 1150
    # shaft rim
    D.circle(ctx, cx, cy, 520, STONE_D)
    D.circle(ctx, cx, cy, 470, D.hexc('0A0908'))
    # spiral stone steps going down
    for i in range(16):
        r = 465 - i*24
        a0 = -math.pi*0.5 + i*0.62
        dep = 70
        ctx.move_to(cx + math.cos(a0)*r, cy + math.sin(a0)*r)
        ctx.arc(cx, cy, r, a0, a0 + 0.58)
        ctx.arc_negative(cx, cy, max(r-dep-i*6, 70), a0 + 0.58, a0)
        ctx.close_path(); D.fill(ctx, STONE, max(.1, 1 - i*.06))
        ctx.set_source_rgba(.85, .8, .7, max(.05, .6 - i*.04)); ctx.set_line_width(6)
        ctx.move_to(cx + math.cos(a0)*r, cy + math.sin(a0)*r); ctx.line_to(cx + math.cos(a0)*max(r-dep-i*6, 70), cy + math.sin(a0)*max(r-dep-i*6, 70)); ctx.stroke()
    # water at the bottom
    D.circle(ctx, cx, cy, 60, D.hexc('10304A'))
    D.glow(ctx, cx, cy, 120, D.hexc('5FB4E0'), .45)
    D.circle(ctx, cx-14, cy-10, 10, D.hexc('BFE6FF'), .8)
    # the lifted lid leaning at the top, mark visible
    ctx.save(); ctx.translate(cx, cy-620); ctx.scale(1, .32)
    D.circle(ctx, 0, 0, 330, IRON); E2.symbol(ctx, 0, 0, 110, D.hexc('8A8D96'), .9, 22)
    ctx.restore()
    # flashlight beam from top right into the shaft
    ctx.move_to(BW, 0); ctx.line_to(BW-200, 0); ctx.line_to(cx-60, cy); ctx.line_to(cx+60, cy+40); ctx.close_path()
    g = cairo.LinearGradient(BW, 0, cx, cy); g.add_color_stop_rgba(0, 1, .95, .8, .35); g.add_color_stop_rgba(1, 1, .95, .8, .05)
    ctx.set_source(g); ctx.fill()
    save(s, name)

if __name__ == '__main__':
    plans('plans.png'); courtyard('courtyard.png'); hatch_mark('hatch_mark.png'); hatch_open('hatch_open.png')
    print('done')
