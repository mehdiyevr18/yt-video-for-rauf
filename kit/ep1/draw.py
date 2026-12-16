import cairocffi as cairo, math, random, os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
BW, BH = 1188, 2112  # backgrounds 10% larger for slow camera moves

NAVY = (0x0F/255, 0x1B/255, 0x33/255)
DEEP = (0x0A/255, 0x13/255, 0x26/255)
GOLD = (0xD4/255, 0xA8/255, 0x4B/255)
LAMP = (0xF0/255, 0xC9/255, 0x6A/255)
CREAM = (0xF5/255, 0xEE/255, 0xDC/255)
SKIN = (0xE0/255, 0xB0/255, 0x8A/255)
HAIR = (0x3B/255, 0x26/255, 0x1A/255)
SCARF = (0xE8/255, 0xB9/255, 0x31/255)
COAT = (0x2E/255, 0x4A/255, 0x45/255)
BOOK = (0x6B/255, 0x42/255, 0x26/255)
PAPER = (0xE9/255, 0xD8/255, 0xA6/255)

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))

def surf(w=BW, h=BH):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)

def save(s, name):
    s.write_to_png(os.path.join(OUT, name))

def fill(ctx, c, a=1.0):
    ctx.set_source_rgba(*c, a); ctx.fill()

def rect(ctx, x, y, w, h, c, a=1.0):
    ctx.rectangle(x, y, w, h); fill(ctx, c, a)

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def circle(ctx, x, y, r, c, a=1.0):
    ctx.arc(x, y, r, 0, 2*math.pi); fill(ctx, c, a)

def glow(ctx, x, y, r, c, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()

def vgrad(ctx, x, y, w, h, c1, c2):
    g = cairo.LinearGradient(0, y, 0, y+h)
    g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2)
    ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()

def poly(ctx, pts, c, a=1.0):
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); fill(ctx, c, a)

def logo_icon(ctx, cx, cy, s):
    """book + infinity, s = scale of the 200-unit icon"""
    ctx.save(); ctx.translate(cx-100*s, cy-100*s); ctx.scale(s, s)
    ctx.move_to(58, 58)
    ctx.curve_to(58, 40, 82, 40, 100, 58); ctx.curve_to(118, 76, 142, 76, 142, 58)
    ctx.curve_to(142, 40, 118, 40, 100, 58); ctx.curve_to(82, 76, 58, 76, 58, 58)
    ctx.set_source_rgb(*LAMP); ctx.set_line_width(6); ctx.stroke()
    circle(ctx, 100, 88, 2.6, LAMP); circle(ctx, 93, 100, 2, LAMP, .8); circle(ctx, 106, 110, 1.6, LAMP, .6)
    ctx.move_to(100, 168); ctx.curve_to(80, 155, 52, 152, 26, 158); ctx.line_to(26, 100)
    ctx.curve_to(52, 93, 80, 96, 100, 112); ctx.close_path(); fill(ctx, GOLD)
    ctx.move_to(100, 168); ctx.curve_to(120, 155, 148, 152, 174, 158); ctx.line_to(174, 100)
    ctx.curve_to(148, 93, 120, 96, 100, 112); ctx.close_path(); fill(ctx, hexc('E6BC5E'))
    ctx.restore()

# ---------- characters ----------
def deniz(ctx, x, y, s, look=0.0, arm=None, eyes="open", mouth="smile"):
    """Deniz seated/standing upper body. (x,y)=neck base. look: -1 left .. 1 right"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # torso
    ctx.move_to(-120, 40); ctx.curve_to(-130, 140, -140, 260, -150, 420)
    ctx.line_to(150, 420); ctx.curve_to(140, 260, 130, 140, 120, 40)
    ctx.curve_to(60, 0, -60, 0, -120, 40); ctx.close_path(); fill(ctx, COAT)
    # neck
    rect(ctx, -22, -30, 44, 50, hexc('C9977A'))
    # scarf
    ctx.move_to(-70, 10); ctx.curve_to(-40, 50, 40, 50, 70, 10); ctx.curve_to(70, 40, 40, 70, 0, 70)
    ctx.curve_to(-40, 70, -70, 40, -70, 10); ctx.close_path(); fill(ctx, SCARF)
    poly(ctx, [(20, 55), (55, 55), (65, 190), (30, 185)], SCARF)
    poly(ctx, [(30, 185), (65, 190), (60, 205), (32, 200)], hexc('C99A1F'))
    # head
    ctx.save(); ctx.translate(look*14, -95)
    # hair back
    ctx.move_to(-78, -10); ctx.curve_to(-90, -120, 90, -120, 78, -10)
    ctx.line_to(84, 70); ctx.curve_to(40, 80, -40, 80, -84, 70); ctx.close_path(); fill(ctx, HAIR)
    ctx.save(); ctx.scale(1, 1.15); circle(ctx, 0, -5, 62, SKIN); ctx.restore()
    # fringe
    ctx.move_to(-66, -20); ctx.curve_to(-60, -95, 60, -95, 66, -20)
    ctx.curve_to(30, -50, -10, -40, -66, -20); ctx.close_path(); fill(ctx, HAIR)
    # eyes
    ex = look*10
    if eyes == "closed":
        ctx.set_source_rgb(*hexc('2A1B12')); ctx.set_line_width(4)
        for sx in (-22, 22):
            ctx.move_to(sx-9+ex, 0); ctx.curve_to(sx-4+ex, 5, sx+4+ex, 5, sx+9+ex, 0); ctx.stroke()
    elif eyes == "wide":
        for sx in (-22, 22):
            circle(ctx, sx+ex, 0, 11, CREAM); circle(ctx, sx+ex, 1, 6, hexc('2A1B12')); circle(ctx, sx+2+ex, -2, 2, CREAM)
    else:
        circle(ctx, -22+ex, 0, 6.5, hexc('2A1B12')); circle(ctx, 22+ex, 0, 6.5, hexc('2A1B12'))
        circle(ctx, -20+ex, -2, 2, CREAM); circle(ctx, 24+ex, -2, 2, CREAM)
    # brows
    ctx.set_source_rgb(*HAIR); ctx.set_line_width(4)
    by = -10 if eyes == "wide" else 0
    ctx.move_to(-34+ex, -18+by); ctx.line_to(-12+ex, -21+by*1.4); ctx.stroke()
    ctx.move_to(12+ex, -21+by*1.4); ctx.line_to(34+ex, -18+by); ctx.stroke()
    # mouth
    ctx.set_source_rgb(*hexc('9C5A48')); ctx.set_line_width(3.5)
    if mouth == "o":
        ctx.save(); ctx.translate(ex, 40); ctx.scale(1, 1.3); circle(ctx, 0, 0, 7, hexc('5A2A22')); ctx.restore()
    elif mouth == "flat":
        ctx.move_to(-9+ex, 38); ctx.line_to(9+ex, 38); ctx.stroke()
    else:
        ctx.move_to(-10+ex, 36); ctx.curve_to(-4+ex, 40, 4+ex, 40, 10+ex, 36); ctx.stroke()
    circle(ctx, -36+ex, 20, 9, hexc('E89C82'), .35); circle(ctx, 36+ex, 20, 9, hexc('E89C82'), .35)
    ctx.restore()
    ctx.restore()

def hand(ctx, x, y, s, ang=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rect(ctx, -60, -30, 70, 60, COAT)
    ctx.save(); ctx.scale(1.2, 1); circle(ctx, 30, 0, 30, SKIN); ctx.restore()
    for i, dy in enumerate((-20, -6, 8, 22)):
        rrect(ctx, 50, dy-6, 42 - abs(i-1.5)*4, 13, 6); fill(ctx, SKIN)
    ctx.restore()

def shelves(ctx, x0, y0, w, h, seed=1):
    rnd = random.Random(seed)
    rect(ctx, x0, y0, w, h, hexc('3A2416'))
    cols = ['7A2E2A', '2E4A6B', '6B5A2E', '3F5E3A', '8A6A3A', '4A2E4F', 'A0522D', '2F3E46']
    shelf_h = 170
    y = y0 + 20
    while y + shelf_h < y0 + h:
        x = x0 + 20
        while x < x0 + w - 40:
            bw = rnd.randint(24, 48); bh = rnd.randint(110, 150)
            if x + bw > x0 + w - 20: break
            c = hexc(rnd.choice(cols))
            rect(ctx, x, y + shelf_h - 20 - bh, bw, bh, c)
            rect(ctx, x + 4, y + shelf_h - 20 - bh + 18, bw - 8, 5, GOLD, .5)
            x += bw + rnd.randint(2, 6)
        rect(ctx, x0, y + shelf_h - 20, w, 18, hexc('24160D'))
        y += shelf_h

def rain_tile():
    s, ctx = surf(W, H*2)
    rnd = random.Random(7)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(420):
        x = rnd.uniform(-100, W+100); y = rnd.uniform(0, H)
        L = rnd.uniform(40, 110); a = rnd.uniform(.12, .35)
        for off in (0, H):
            ctx.move_to(x, y+off); ctx.line_to(x-L*0.18, y+off+L)
            ctx.set_source_rgba(.75, .82, .95, a); ctx.set_line_width(rnd.choice((1.5, 2, 2.5))); ctx.stroke()
    save(s, 'rain.png')

# ---------- scenes ----------
def s1_logo():
    s, ctx = surf(W, H)
    rect(ctx, 0, 0, W, H, DEEP)
    glow(ctx, W/2, 860, 520, NAVY, .9)
    logo_icon(ctx, W/2, 820, 2.4)
    save(s, 's1.png')

def street(ctx, shop=True):
    vgrad(ctx, 0, 0, BW, BH, hexc('0B1428'), hexc('1B2A4A'))
    glow(ctx, 900, 300, 160, CREAM, .25); circle(ctx, 900, 300, 60, hexc('E8E2CF'), .9)
    rnd = random.Random(3)
    houses = [(-40, 380, 'B5523B'), (330, 300, 'C99A3A'), (620, 420, '3E7C78'), (880, 340, '8E3B46')]
    for i, (hx, top, col) in enumerate(houses):
        w = 360 if i < 3 else 360
        c = tuple(v*0.55 for v in hexc(col))
        rect(ctx, hx, top, w, BH, c)
        poly(ctx, [(hx-20, top), (hx+w/2, top-90), (hx+w+20, top)], tuple(v*0.7 for v in c))
        for r in range(5):
            for k in range(2):
                wx = hx + 60 + k*150; wy = top + 80 + r*210
                if wy > 1350: continue
                lit = rnd.random() < .3
                rect(ctx, wx, wy, 90, 130, LAMP if lit else hexc('101A2E'), .85 if lit else 1)
                if lit: glow(ctx, wx+45, wy+65, 140, LAMP, .18)
                rect(ctx, wx-8, wy+130, 106, 10, tuple(v*0.8 for v in c))
    if shop:
        # shop at bottom center
        rect(ctx, 300, 1250, 600, 520, hexc('2A1A10'))
        rect(ctx, 340, 1380, 360, 300, LAMP, .9)
        glow(ctx, 520, 1530, 520, LAMP, .45)
        # shelves seen through window
        for i in range(3):
            rect(ctx, 350, 1440 + i*80, 340, 8, hexc('6B4226'))
            for j in range(9):
                rect(ctx, 360 + j*36, 1400 + i*80, 24, 40, hexc(['7A2E2A','2E4A6B','6B5A2E'][j % 3]), .8)
        rect(ctx, 730, 1380, 140, 300, hexc('3A2416'))  # door
        rect(ctx, 750, 1400, 100, 150, LAMP, .55)
        rect(ctx, 320, 1280, 560, 80, hexc('1A120B'))
        ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(52); ctx.set_source_rgb(*GOLD)
        ext = ctx.text_extents('KİTAPÇI'); ctx.move_to(600-ext[2]/2-ext[0], 1338); ctx.show_text('KİTAPÇI')
    # street, wet
    vgrad(ctx, 0, 1770, BW, BH-1770, hexc('141E33'), hexc('0A1020'))
    for i in range(14):
        ctx.set_source_rgba(*LAMP, .10 + .02*(i % 3)); rect(ctx, 360 + i*24, 1780, 6, 300, LAMP, .10)
    ctx.set_source_rgba(1, 1, 1, .05)
    for r in range(6):
        for k in range(10):
            ctx.arc(60 + k*120 + (r % 2)*60, 1820 + r*55, 48, math.pi, 2*math.pi); ctx.set_line_width(2); ctx.stroke()
    # street lamp
    rect(ctx, 1010, 1100, 14, 680, hexc('0B0F18'))
    rect(ctx, 985, 1080, 64, 40, hexc('0B0F18'))
    glow(ctx, 1017, 1125, 230, LAMP, .5); circle(ctx, 1017, 1125, 18, LAMP)

def s2_street():
    s, ctx = surf(); street(ctx); save(s, 's2.png')

def interior(ctx, door=False):
    vgrad(ctx, 0, 0, BW, BH, hexc('2B1C12'), hexc('1A110A'))
    shelves(ctx, 0, 120, BW, 1180, seed=4)
    if door:
        rect(ctx, 820, 260, 330, 1100, hexc('1F140C'))
        rect(ctx, 850, 290, 270, 1070, hexc('4A2F1C'))
        rect(ctx, 880, 330, 210, 420, hexc('243553'), .95)  # glass, night outside
        rect(ctx, 1060, 800, 24, 60, GOLD)  # handle
    # lamp glow on desk
    glow(ctx, 420, 1380, 700, LAMP, .45)
    # desk
    rect(ctx, -20, 1420, BW+40, 60, hexc('7A4E2C'))
    rect(ctx, -20, 1480, BW+40, BH-1480, hexc('4E3019'))
    # desk lamp
    poly(ctx, [(120, 1420), (220, 1420), (190, 1400), (150, 1400)], hexc('1F2A24'))
    rect(ctx, 164, 1200, 12, 200, hexc('1F2A24'))
    poly(ctx, [(110, 1220), (250, 1220), (215, 1140), (145, 1140)], hexc('2E4A45'))
    glow(ctx, 180, 1240, 160, LAMP, .8)

def s3_desk():
    s, ctx = surf(); interior(ctx)
    deniz(ctx, 560, 960, 1.15, look=0.2)
    # book on desk
    ctx.save(); ctx.translate(640, 1360); ctx.rotate(-0.05)
    rect(ctx, -10, 40, 380, 34, PAPER)
    rect(ctx, -20, 0, 400, 44, BOOK)
    rect(ctx, -20, 70, 400, 16, BOOK)
    rect(ctx, 20, 12, 320, 6, GOLD, .7)
    ctx.restore()
    hand(ctx, 600, 1390, 1.1, 0.1); hand(ctx, 980, 1400, 1.1, math.pi-0.1)
    save(s, 's3.png')

def s4_cut():
    s, ctx = surf(); vgrad(ctx, 0, 0, BW, BH, hexc('3A2716'), hexc('1F140C'))
    glow(ctx, 594, 1000, 900, LAMP, .35)
    # big book cover, close up, slanted
    ctx.save(); ctx.translate(594, 1060); ctx.rotate(-0.12)
    rect(ctx, -470, -560, 940, 1120, hexc('5A3720'))
    rrect(ctx, -430, -520, 860, 1040, 30); ctx.set_source_rgb(*GOLD); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, -400, -490, 800, 980, 24); ctx.set_source_rgba(*GOLD, .5); ctx.set_line_width(2); ctx.stroke()
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(78); ctx.set_source_rgba(*GOLD, .9)
    for t, yy in (('MDCCCXC', -180),):
        e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], yy); ctx.show_text(t)
    # cut opening along left edge with yellowed paper inside
    ctx.move_to(-470, -300); ctx.line_to(-300, -320); ctx.line_to(-290, 380); ctx.line_to(-470, 400); ctx.close_path()
    fill(ctx, hexc('2A1A0E'))
    poly(ctx, [(-455, -260), (-310, -280), (-300, 340), (-455, 360)], PAPER)
    ctx.set_source_rgba(.45, .3, .15, .45); ctx.set_line_width(3)
    for i in range(8):
        ctx.move_to(-440, -200 + i*70); ctx.line_to(-320, -215 + i*70); ctx.stroke()
    ctx.restore()
    save(s, 's4.png')
    # knife overlay (separate, moved by ffmpeg)
    k, kc = surf(700, 260)
    kc.move_to(20, 130); kc.line_to(380, 95); kc.line_to(400, 130); kc.line_to(380, 160); kc.close_path()
    g = cairo.LinearGradient(0, 95, 0, 160); g.add_color_stop_rgb(0, .92, .93, .95); g.add_color_stop_rgb(1, .55, .58, .62)
    kc.set_source(g); kc.fill()
    rrect(kc, 395, 100, 280, 64, 28); fill(kc, hexc('3B2A1E'))
    circle(kc, 450, 132, 7, GOLD); circle(kc, 620, 132, 7, GOLD)
    # hand holding knife
    kc.save(); kc.scale(1.3, 1); circle(kc, 420, 140, 46, SKIN); kc.restore()
    k.write_to_png(os.path.join(OUT, 'knife.png'))

def mapdraw(ctx, cx, cy, w, h, seed=11):
    rnd = random.Random(seed)
    ctx.save(); ctx.translate(cx, cy)
    # parchment with ragged edge
    pts = []
    for i in range(60):
        t = i/60
        pts.append((-w/2 + t*w, -h/2 + rnd.uniform(-10, 10)))
    for i in range(60):
        t = i/60
        pts.append((w/2 + rnd.uniform(-10, 10), -h/2 + t*h))
    for i in range(60):
        t = i/60
        pts.append((w/2 - t*w, h/2 + rnd.uniform(-10, 10)))
    for i in range(60):
        t = i/60
        pts.append((-w/2 + rnd.uniform(-10, 10), h/2 - t*h))
    poly(ctx, pts, PAPER)
    glow(ctx, 0, 0, max(w, h)*0.7, hexc('C9A86A'), .0)
    for _ in range(18):
        circle(ctx, rnd.uniform(-w/2, w/2), rnd.uniform(-h/2, h/2), rnd.uniform(30, 90), hexc('C9A86A'), .15)
    ink = hexc('4A2E18')
    # coastline / water (Golden Horn like curve, invented)
    ctx.move_to(-w/2+20, -h*0.05)
    ctx.curve_to(-w*0.2, -h*0.15, w*0.1, h*0.05, w/2-20, -h*0.1)
    ctx.set_source_rgba(*ink, .8); ctx.set_line_width(5); ctx.stroke()
    for i in range(6):
        ctx.move_to(-w*0.4 + i*w*0.15, -h*0.02 - i*4)
        ctx.line_to(-w*0.4 + i*w*0.15 + 40, -h*0.02 - i*4)
        ctx.set_line_width(2); ctx.stroke()
    # city blocks in a loose grid (old-map style)
    for gx in range(-5, 6):
        for gy in range(0, 6):
            if rnd.random() < .22: continue
            bx = gx*w*0.08 + rnd.uniform(-8, 8); by = h*0.04 + gy*h*0.07 + rnd.uniform(-6, 6)
            if abs(bx) > w*0.43: continue
            rrect(ctx, bx, by, w*0.06*rnd.uniform(.7, 1.1), h*0.05*rnd.uniform(.7, 1.1), 6)
            ctx.set_source_rgba(*ink, .55); ctx.set_line_width(2.5); ctx.stroke()
    for gx in range(-5, 6):
        for gy in range(0, 3):
            if rnd.random() < .35: continue
            bx = gx*w*0.08 + rnd.uniform(-8, 8); by = -h*0.44 + gy*h*0.09
            rrect(ctx, bx, by, w*0.06*rnd.uniform(.7, 1.1), h*0.06*rnd.uniform(.7, 1.1), 6)
            ctx.set_source_rgba(*ink, .55); ctx.set_line_width(2.5); ctx.stroke()
    # dashed underground tunnels
    ctx.set_dash([10, 12]); ctx.set_line_width(4); ctx.set_source_rgba(*hexc('7A3B1E'), .9)
    ctx.move_to(-w*0.35, h*0.38); ctx.curve_to(-w*0.1, h*0.15, w*0.05, h*0.35, 0, h*0.22); ctx.stroke()
    ctx.move_to(w*0.35, h*0.4); ctx.curve_to(w*0.2, h*0.2, w*0.1, h*0.3, 0, h*0.22); ctx.stroke()
    ctx.set_dash([])
    # symbols
    ctx.set_line_width(3); ctx.set_source_rgba(*ink, .9)
    for (sx, sy) in ((-w*0.3, h*0.3), (w*0.28, h*0.15), (-w*0.15, -h*0.3), (w*0.3, -h*0.32), (w*0.05, h*0.42)):
        ctx.arc(sx, sy, 16, 0, 2*math.pi); ctx.stroke()
        ctx.move_to(sx-22, sy); ctx.line_to(sx+22, sy); ctx.move_to(sx, sy-22); ctx.line_to(sx, sy+22); ctx.stroke()
        ctx.move_to(sx-10, sy-10); ctx.line_to(sx+10, sy+10); ctx.stroke()
    # red circle
    ctx.set_source_rgba(*hexc('A8261B'), .9); ctx.set_line_width(7)
    ctx.arc(0, h*0.22, 46, 0, 2*math.pi); ctx.stroke()
    ctx.arc(0, h*0.22, 8, 0, 2*math.pi); ctx.fill()
    # compass
    ctx.set_source_rgba(*ink, .8); ctx.set_line_width(3)
    ctx.arc(w*0.36, -h*0.42 + 30, 34, 0, 2*math.pi); ctx.stroke()
    poly(ctx, [(w*0.36, -h*0.42-10), (w*0.36+10, -h*0.42+30), (w*0.36, -h*0.42+70), (w*0.36-10, -h*0.42+30)], ink, .8)
    ctx.restore()

def s5_map():
    s, ctx = surf(); vgrad(ctx, 0, 0, BW, BH, hexc('3A2716'), hexc('1F140C'))
    glow(ctx, 594, 1056, 900, LAMP, .35)
    mapdraw(ctx, 594, 1056, 1000, 1500)
    # fingers holding map corners
    hand(ctx, 120, 1760, 1.3, -0.6); hand(ctx, 1070, 1760, 1.3, math.pi+0.6)
    save(s, 's5.png')

def s6_photo():
    s, ctx = surf(); interior(ctx)
    deniz(ctx, 360, 900, 1.15, look=0.6)
    # framed photo held up
    ctx.save(); ctx.translate(760, 1050); ctx.rotate(0.06)
    rect(ctx, -250, -330, 500, 640, hexc('2A1A0E'))
    rect(ctx, -225, -305, 450, 590, GOLD)
    rect(ctx, -205, -285, 410, 550, hexc('D8C39A'))
    sep = hexc('8A6A44'); dk = hexc('5A4128')
    vgrad(ctx, -205, -285, 410, 550, hexc('D8C39A'), hexc('B89C70'))
    # grandfather: head, white hair, mustache, cap, coat, book
    poly(ctx, [(-150, 265), (-130, 40), (130, 40), (150, 265)], dk)
    ctx.save(); ctx.scale(1, 1.12); circle(ctx, 0, -75, 72, hexc('C8A47C')); ctx.restore()
    ctx.move_to(-78, -110); ctx.curve_to(-70, -190, 70, -190, 78, -110); ctx.close_path(); fill(ctx, hexc('4A3A2A'))  # flat cap
    rect(ctx, -92, -122, 184, 18, hexc('3A2C20'))
    circle(ctx, -26, -85, 6, dk); circle(ctx, 26, -85, 6, dk)
    ctx.move_to(-40, -45); ctx.curve_to(-20, -60, 20, -60, 40, -45); ctx.curve_to(20, -38, -20, -38, -40, -45); fill(ctx, hexc('EFE6D4'))
    ctx.move_to(-62, -60); ctx.line_to(-66, -10); ctx.move_to(62, -60); ctx.line_to(66, -10)
    ctx.set_source_rgb(*hexc('EFE6D4')); ctx.set_line_width(8); ctx.stroke()
    rect(ctx, -90, 90, 180, 130, hexc('6B4226'))  # the same book
    rect(ctx, -70, 110, 140, 5, GOLD, .7)
    ctx.restore()
    hand(ctx, 470, 1300, 1.0, -0.3)
    save(s, 's6.png')

def s7_corner():
    s, ctx = surf(); vgrad(ctx, 0, 0, BW, BH, hexc('3A2716'), hexc('1F140C'))
    mapdraw(ctx, 1000, 380, 2200, 2600, seed=12)
    glow(ctx, 594, 1100, 800, LAMP, .25)
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(96); ctx.set_source_rgba(*hexc('4A2E18'), .95)
    for t, yy in (('Bulan,', 1180), ('bekçi olur.', 1300)):
        e = ctx.text_extents(t); ctx.move_to(594-e[2]/2-e[0], yy); ctx.show_text(t)
    ctx.set_line_width(4); ctx.move_to(330, 1350); ctx.curve_to(500, 1380, 700, 1330, 860, 1360); ctx.stroke()
    save(s, 's7.png')

def s8_door():
    s, ctx = surf(); interior(ctx, door=True)
    deniz(ctx, 430, 980, 1.15, look=0.9)
    # map hidden under book
    rect(ctx, 220, 1385, 420, 40, BOOK)
    poly(ctx, [(230, 1385), (330, 1360), (360, 1385)], PAPER)
    save(s, 's8.png')

def s9_glass():
    s, ctx = surf(); vgrad(ctx, 0, 0, BW, BH, hexc('1F140C'), hexc('120B06'))
    rect(ctx, 144, 200, 900, 1700, hexc('4A2F1C'))
    vgrad(ctx, 214, 270, 760, 1240, hexc('2B3F63'), hexc('1A2A47'))
    # frosted texture
    rnd = random.Random(5)
    for _ in range(500):
        circle(ctx, rnd.uniform(214, 974), rnd.uniform(270, 1510), rnd.uniform(2, 6), (1, 1, 1), .04)
    # silhouette: hat + coat
    sil = hexc('05070D')
    ctx.save(); ctx.scale(1, 1.12); circle(ctx, 594, 640/1.12+40, 92, sil); ctx.restore()
    ctx.save(); ctx.scale(1, 0.25); circle(ctx, 594, 590/0.25, 175, sil); ctx.restore()
    poly(ctx, [(500, 595), (520, 450), (668, 450), (688, 595)], sil)
    rect(ctx, 556, 740, 76, 140, sil)
    ctx.move_to(260, 1510); ctx.curve_to(250, 980, 330, 880, 594, 850)
    ctx.curve_to(858, 880, 938, 980, 928, 1510); ctx.close_path(); fill(ctx, sil)
    # raised hand at glass
    ctx.save(); ctx.scale(1.1, 1); circle(ctx, 760/1.1, 1040, 58, sil); ctx.restore()
    rect(ctx, 700, 1060, 90, 240, sil)
    glow(ctx, 594, 900, 500, (0, 0, 0), .0)
    rect(ctx, 214, 1540, 760, 40, hexc('3A2416'))
    rect(ctx, 900, 1620, 30, 90, GOLD)
    save(s, 's9.png')
    # ring glint overlay
    g, gc = surf(400, 400)
    glow(gc, 200, 200, 190, (0.9, 0.93, 1.0), .55)
    gc.set_source_rgba(1, 1, 1, .95)
    for a in (0, math.pi/2):
        gc.save(); gc.translate(200, 200); gc.rotate(a)
        gc.move_to(-170, 0); gc.line_to(0, -9); gc.line_to(170, 0); gc.line_to(0, 9); gc.close_path(); gc.fill()
        gc.restore()
    circle(gc, 200, 200, 14, (1, 1, 1))
    g.write_to_png(os.path.join(OUT, 'glint.png'))

# ---------- text overlays (PIL) ----------
FB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FX = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FS = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'

def wrap(draw, text, font, maxw):
    words = text.split(); lines = []; cur = ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

def subtitle(name, speaker, text, color=(212, 168, 75), top=False):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, 54); fs = ImageFont.truetype(FX, 32)
    lines = wrap(d, text, f, 760)
    lh = 70; bh = 60 + len(lines)*lh + 30; bw = 840
    x0 = (W-bw)//2; y0 = 300 if top else 1640 - bh
    d.rounded_rectangle((x0, y0, x0+bw, y0+bh), 28, fill=(8, 12, 22, 200))
    d.text((x0+40, y0+26), speaker.upper(), font=fs, fill=color+(255,))
    for i, ln in enumerate(lines):
        d.text((x0+40, y0+72+i*lh), ln, font=f, fill=(245, 238, 220, 255))
    im.save(os.path.join(OUT, name))

def title_card():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FS, 96); f2 = ImageFont.truetype(FB, 44); f3 = ImageFont.truetype(FX, 34)
    def c(t, f, y, col):
        w_ = d.textlength(t, font=f); d.text(((W-w_)/2, y), t, font=f, fill=col)
    c('Sonsuz Hikâye', f1, 1130, (245, 238, 220, 255))
    c('KAYIP HARİTANIN SIRRI', f3, 1290, (212, 168, 75, 255))
    c('Bölüm 1 · Ciltteki Sır', f2, 1350, (201, 210, 227, 255))
    im.save(os.path.join(OUT, 'title.png'))

def badge():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FX, 30)
    t = 'SONSUZ HİKÂYE · BÖLÜM 1'
    w_ = d.textlength(t, font=f)
    d.rounded_rectangle(((W-w_)/2-26, 200, (W+w_)/2+26, 258), 29, fill=(8, 12, 22, 150))
    d.text(((W-w_)/2, 211), t, font=f, fill=(212, 168, 75, 230))
    im.save(os.path.join(OUT, 'badge.png'))

def endcard():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FS, 92); f2 = ImageFont.truetype(FB, 40)
    t = 'Devamı yarın...'; w_ = d.textlength(t, font=f); d.text(((W-w_)/2, 860), t, font=f, fill=(245, 238, 220, 255))
    t = 'Kapıdaki kim? Tahminini yorumlara yaz'; w_ = d.textlength(t, font=f2); d.text(((W-w_)/2, 1010), t, font=f2, fill=(212, 168, 75, 255))
    im.save(os.path.join(OUT, 'end.png'))

if __name__ == '__main__':
    rain_tile(); s1_logo(); s2_street(); s3_desk(); s4_cut(); s5_map(); s6_photo(); s7_corner(); s8_door(); s9_glass()
    title_card(); badge(); endcard()
    subs = [
                ('sub3.png', 'Deniz', '1890 baskısı... Bu cilt neden bu kadar kalın?'),
        ('sub4.png', 'Deniz', 'Bir dakika... İçinde bir şey var.'),
        ('sub5.png', 'Deniz', 'Bu... İstanbul. Ama bu sokaklar hiçbir haritada yok.'),
        ('sub6.png', 'Deniz', 'Dede? Sen bu kitabı biliyor muydun?'),
        ('sub7.png', 'İsmail Usta', 'O gece Deniz, 130 yıllık bir sözün sahibi olduğunu bilmiyordu.'),
        ('sub8.png', 'Deniz', 'Saat gece yarısı... Kim olabilir?'),
    ]
    for n, sp, t in subs: subtitle(n, sp, t)
    subtitle('sub2.png', 'İsmail Usta', 'Her kitabın bir sırrı vardır. Bazıları ise sırrı saklamak için yazılır.', top=True)
    subtitle('sub9.png', 'Kapıdaki ses', 'Açın, Deniz Hanım. Sizde bana ait bir şey var.', (190, 200, 215))
    print('done')
