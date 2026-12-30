"""New scenes for episode 19 (the full message on Emre's phone, the 'Bekçi' signature, Emre serious in the dark taxi,
Leyla in the back seat, the map with a torn edge, Galata tower at night)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import draw_ep18 as E18
import chars as C

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save

def _txt(ctx, t, x, y, size, col, bold=False):
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size); ctx.set_source_rgb(*col); ctx.move_to(x, y); ctx.show_text(t)

def phone_full(name, sign=False):
    """Emre's phone, the message open: 'Deniz, haritanın ikinci yarısı bende. Yarın, Galata, 06:00.' (+ signature 'Bekçi')"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0E0C0A'), D.hexc('070605'))
    D.glow(ctx, 594, 1056, 800, D.hexc('9FC3FF'), .4)
    ctx.save(); ctx.translate(594, 1056); ctx.rotate(0.03)
    D.rrect(ctx, -320, -660, 640, 1320, 72); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -296, -636, 592, 1272, 56)
    g = cairo.LinearGradient(0, -636, 0, 636); g.add_color_stop_rgb(0, *D.hexc('1E2C4A')); g.add_color_stop_rgb(1, *D.hexc('0D1424'))
    ctx.set_source(g); ctx.fill()
    # header: unknown number
    D.rect(ctx, -296, -560, 592, 130, D.hexc('16203A'))
    D.circle(ctx, -200, -495, 42, D.hexc('20242E'))
    _txt(ctx, '?', -214, -476, 54, (1, 1, 1), True)
    _txt(ctx, 'Bilinmeyen Numara', -138, -484, 40, D.hexc('E8ECF4'), True)
    # message bubble
    D.rrect(ctx, -260, -380, 500, 470, 40); D.fill(ctx, D.hexc('E8ECF4'), .96)
    lines = [('Deniz,', True, D.hexc('B23A2E')), ('haritanın ikinci', True, D.hexc('1A1E28')), ('yarısı bende.', True, D.hexc('1A1E28')),
             ('Yarın, Galata,', False, D.hexc('1A1E28')), ('06:00.', True, D.hexc('1A1E28'))]
    y = -300
    for t, b, c in lines:
        _txt(ctx, t, -220, y, 56, c, b); y += 82
    _txt(ctx, '00:47', 140, 70, 28, D.hexc('6A7080'))
    if sign:
        D.glow(ctx, -10, 270, 260, D.hexc('E3B25A'), .45)
        D.rrect(ctx, -230, 170, 440, 170, 36); D.fill(ctx, D.hexc('E8ECF4'), .96)
        _txt(ctx, '— Bekçi', -180, 280, 80, D.hexc('9A6A12'), True)
        # small Mühür-like keeper mark next to it? no: just a gold line
        D.rect(ctx, -180, 302, 330, 6, D.hexc('E3B25A'))
    ctx.restore()
    save(s, name)

def emre_serious(name):
    s, ctx = surf2(); E18.taxi_dark_inside(ctx)
    D.glow(ctx, 560, 1000, 560, D.hexc('9FC3FF'), .22)   # phone light on his face
    C.emre(ctx, 560, 1180, 1.6, look=-0.3, eyes='narrow', mouth='flat')
    ctx.set_source_rgb(*D.hexc('0A0806')); ctx.set_line_width(46); ctx.arc(560, 1950, 300, math.pi*1.05, math.pi*1.95); ctx.stroke()
    save(s, name)

def leyla_back(name):
    """Leyla in the dark back seat, map open on her knees, lit by a phone torch"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0B1020'), D.hexc('080A12'))
    # rear window with the dark alley behind
    D.rrect(ctx, 140, 260, BW-280, 700, 60); D.fill(ctx, D.hexc('141C30'))
    D.glow(ctx, 900, 520, 120, D.hexc('FFD89A'), .35)
    D.rect(ctx, 0, 1500, BW, BH-1500, D.hexc('120E0C'))
    D.rrect(ctx, 60, 900, BW-120, 700, 80); D.fill(ctx, D.hexc('1C1612'))   # seat back
    D.glow(ctx, 594, 1500, 650, D.hexc('FFE6B0'), .35)
    C.leyla(ctx, 594, 1150, 1.5, look=0.0, eyes='wide', mouth='o')
    D.mapdraw(ctx, 594, 1780, 760, 520, seed=11)
    D.hand(ctx, 230, 1860, 1.1, -0.5); D.hand(ctx, 960, 1860, 1.1, math.pi+0.5)
    save(s, name)

def map_torn(name):
    """close-up: the map in torch light; its right edge is torn off in a jagged line"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1E14'), D.hexc('120C08'))
    D.glow(ctx, 520, 1056, 900, D.hexc('FFE6B0'), .35)
    D.mapdraw(ctx, 620, 1056, 1100, 1560, seed=11)
    rnd = random.Random(3)
    # jagged tear: cover everything right of a ragged vertical line
    xs = []
    y = 200
    pts = [(BW+50, 150)]
    tear = []
    while y < 1950:
        x = 760 + rnd.uniform(-45, 45) + 40*math.sin(y/170)
        tear.append((x, y)); y += rnd.uniform(25, 55)
    pts = [(BW+50, 150)] + [(tear[0][0], 150)] + tear + [(tear[-1][0], 1980), (BW+50, 1980)]
    D.poly(ctx, pts, D.hexc('140E0A'))
    # pale fibrous torn edge
    ctx.set_source_rgba(*D.hexc('F2E2B8'), .9); ctx.set_line_width(7)
    ctx.move_to(*tear[0])
    for p in tear[1:]: ctx.line_to(*p)
    ctx.stroke()
    for (x, yy) in tear[::2]:
        ctx.set_line_width(2.5); ctx.move_to(x, yy); ctx.line_to(x + rnd.uniform(4, 16), yy + rnd.uniform(-6, 6)); ctx.stroke()
    # a dashed tunnel line running off the torn edge (continues on the missing half)
    ctx.set_dash([10, 12]); ctx.set_line_width(5); ctx.set_source_rgba(*D.hexc('7A3B1E'), .95)
    ctx.move_to(380, 1300); ctx.curve_to(520, 1180, 640, 1240, tear[len(tear)//2][0]-6, tear[len(tear)//2][1]); ctx.stroke()
    ctx.set_dash([])
    D.hand(ctx, 150, 1880, 1.3, -0.6)
    save(s, name)

def galata(name):
    """Galata tower at night over the city, a faint blue hint of dawn at the horizon"""
    s, ctx = surf2(); DE.night_sky(ctx)
    D.vgrad(ctx, 0, 1300, BW, 500, D.hexc('1B2A4A'), D.hexc('34507A'))
    D.glow(ctx, 900, 300, 180, D.CREAM, .25); D.circle(ctx, 900, 300, 60, D.hexc('E8E2CF'))
    rnd = random.Random(9)
    # rooftops
    x = 0
    while x < BW:
        w = rnd.uniform(110, 220); h = rnd.uniform(200, 420)
        D.rect(ctx, x, 1800-h, w, h+600, D.hexc(rnd.choice(['141A2A', '18203A', '101624'])))
        for k in range(3):
            if rnd.random() < .45: D.rect(ctx, x+20+k*45, 1800-h+60, 26, 38, D.hexc('F3D08A'), .8)
        x += w
    # tower: cylinder body, gallery, conical roof
    cx = 594
    D.rect(ctx, cx-170, 700, 340, 1200, D.hexc('5A5048'))
    for r in range(22):
        D.rect(ctx, cx-170, 720 + r*52, 340, 4, D.hexc('4A423C'), .7)
    for k in range(4):
        D.rrect(ctx, cx-120 + k*68, 980, 36, 90, 18); D.fill(ctx, D.hexc('F3D08A'), .75)
    D.rect(ctx, cx-200, 600, 400, 50, D.hexc('3A3430'))          # gallery rail
    D.rect(ctx, cx-180, 650, 360, 60, D.hexc('2A2622'))
    for k in range(7):
        D.rrect(ctx, cx-150 + k*44, 660, 24, 40, 10); D.fill(ctx, D.hexc('FFD89A'), .85)
    D.glow(ctx, cx, 680, 280, D.hexc('FFD89A'), .3)
    D.poly(ctx, [(cx-190, 600), (cx, 250), (cx+190, 600)], D.hexc('2A2E3E'))
    D.rect(ctx, cx-4, 200, 8, 60, D.hexc('C9A86A'))
    D.rect(ctx, 0, 1900, BW, BH-1900, D.hexc('0C0F18'))
    D.rect(ctx, 0, 0, BW, BH, D.hexc('0A1430'), .15)
    save(s, name)

if __name__ == '__main__':
    phone_full('phone_full.png'); phone_full('phone_bekci.png', True)
    emre_serious('emre_taxi_serious.png'); leyla_back('leyla_back.png')
    map_torn('map_torn.png'); galata('galata.png')
    print('done')
