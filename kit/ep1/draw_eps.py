"""New scenes for episodes 3-9 (2x art into /home/claude/studio/art_common or ART_OUT)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw2 as D2
import chars as C
sys.path.insert(0, '/home/claude/ep2')
import draw_ep2 as E2

OUT = os.environ.get('ART_OUT', '/home/claude/studio/art_common'); os.makedirs(OUT, exist_ok=True)
D.OUT = OUT; D2.OUT = OUT; E2.OUT = OUT
surf2 = D2.surf2
BW, BH = D.BW, D.BH
def save(s, n): s.write_to_png(os.path.join(OUT, n))
INK = D.hexc('4A2E18')

def night_sky(ctx, top=0, h=BH):
    D.vgrad(ctx, 0, top, BW, h, D.hexc('0B1428'), D.hexc('1B2A4A'))
    rnd = random.Random(1)
    for _ in range(60): D.circle(ctx, rnd.uniform(0, BW), rnd.uniform(top, top+h*0.5), rnd.uniform(1.5, 3.5), D.CREAM, rnd.uniform(.2, .6))

def black_car(ctx, x, y, s, lights=False, front=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -220, -60, 440, 120, 40); D.fill(ctx, D.hexc('07090E'))
    ctx.move_to(-140, -60); ctx.curve_to(-120, -150, 120, -150, 140, -60); ctx.close_path(); D.fill(ctx, D.hexc('07090E'))
    ctx.move_to(-115, -64); ctx.curve_to(-100, -128, 100, -128, 115, -64); ctx.close_path(); D.fill(ctx, D.hexc('1A2436'))
    D.circle(ctx, -130, 60, 46, D.hexc('020304')); D.circle(ctx, 130, 60, 46, D.hexc('020304'))
    for hx in (-170, 170):
        if lights:
            D.glow(ctx, hx, -10, 220, D.hexc('FFF4D6'), .7); D.circle(ctx, hx, -10, 24, (1, 1, 1))
        else:
            D.circle(ctx, hx, -10, 20, D.hexc('2A3040'))
    if lights and front:
        ctx.move_to(-190, 0); ctx.line_to(-700, 500); ctx.line_to(700, 500); ctx.line_to(190, 0); ctx.close_path()
        g = cairo.LinearGradient(0, 0, 0, 500); g.add_color_stop_rgba(0, 1, .96, .84, .35); g.add_color_stop_rgba(1, 1, .96, .84, 0)
        ctx.set_source(g); ctx.fill()
    ctx.restore()

def taxi(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -240, -60, 480, 120, 40); D.fill(ctx, D.hexc('E8B931'))
    ctx.move_to(-150, -60); ctx.curve_to(-130, -150, 130, -150, 150, -60); ctx.close_path(); D.fill(ctx, D.hexc('E8B931'))
    ctx.move_to(-125, -64); ctx.curve_to(-110, -128, 110, -128, 125, -64); ctx.close_path(); D.fill(ctx, D.hexc('1A2436'))
    D.rrect(ctx, -40, -175, 80, 30, 8); D.fill(ctx, D.hexc('20160F'))
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(20); ctx.set_source_rgb(*D.hexc('E8B931'))
    ctx.move_to(-28, -153); ctx.show_text('TAKSİ')
    D.rect(ctx, -240, 0, 480, 10, D.hexc('20160F'))
    D.circle(ctx, -140, 60, 48, D.hexc('020304')); D.circle(ctx, 140, 60, 48, D.hexc('020304'))
    for hx in (-185, 185): D.circle(ctx, hx, -20, 18, D.hexc('FFF4D6'))
    ctx.restore()

# ---------- EP3 ----------
def deniz_phone(eyes, mouth, name):
    s, ctx = surf2(); D.interior(ctx)
    D.deniz(ctx, 594, 980, 1.25, look=0.1, eyes=eyes, mouth=mouth)
    ctx.save(); ctx.translate(700, 860); ctx.rotate(0.35)       # phone at the ear
    D.rrect(ctx, -30, -90, 60, 180, 14); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -24, -82, 48, 164, 10); D.fill(ctx, D.hexc('3A5A9A'), .9)
    ctx.restore()
    C_h = D.hexc('E0B08A')
    ctx.save(); ctx.translate(735, 920); ctx.scale(1, 1.2); D.circle(ctx, 0, 0, 44, C_h); ctx.restore()
    ctx.save(); ctx.translate(760, 1040); ctx.rotate(-0.4); D.rrect(ctx, -45, 0, 90, 300, 40); D.fill(ctx, D.COAT); ctx.restore()
    D.rect(ctx, -20, 1420, BW+40, 60, D.hexc('7A4E2C')); D.rect(ctx, -20, 1480, BW+40, BH-1480, D.hexc('4E3019'))
    save(s, name)

def window(name, car='off'):
    s, ctx = surf2()
    D.street(ctx, shop=False)
    if car != 'none':
        black_car(ctx, 600, 1720, 1.3, lights=(car == 'on'))
    # inside wall with a window frame (we look out)
    ctx.rectangle(0, 0, BW, BH); ctx.rectangle(170, 380, BW-340, 1520); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    D.fill(ctx, D.hexc('2B1C12')); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    D.rect(ctx, 150, 360, BW-300, 24, D.hexc('5A3A22')); D.rect(ctx, 150, 1900, BW-300, 40, D.hexc('5A3A22'))
    D.rect(ctx, 150, 360, 24, 1580, D.hexc('5A3A22')); D.rect(ctx, BW-174, 360, 24, 1580, D.hexc('5A3A22'))
    D.rect(ctx, BW/2-10, 380, 20, 1520, D.hexc('5A3A22')); D.rect(ctx, 170, 1130, BW-340, 18, D.hexc('5A3A22'))
    # glass reflections + rain
    rnd = random.Random(4)
    for _ in range(25):
        x = rnd.uniform(180, BW-180); y0 = rnd.uniform(390, 1600); L = rnd.uniform(60, 260)
        ctx.move_to(x, y0); ctx.line_to(x+4, y0+L); ctx.set_source_rgba(.8, .88, 1, .25); ctx.set_line_width(3); ctx.stroke()
    # Deniz's shoulder silhouette at left
    ctx.save(); ctx.translate(120, 1500); ctx.scale(1.5, 1.5)
    D.circle(ctx, 0, -120, 90, D.hexc('1A110A')); D.rect(ctx, -130, -40, 260, 400, D.hexc('1A110A')); ctx.restore()
    save(s, name)

# ---------- EP4 ----------
def diary_page(name, mode):
    """mode: torn | rubbing | candle | candle_text | candle_name"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1A0E'), D.hexc('120B06'))
    D.glow(ctx, 594, 1100, 900, D.LAMP, .3 if mode in ('torn', 'rubbing') else .45)
    ctx.save(); ctx.translate(594, 1000); ctx.rotate(-0.03)
    D.rect(ctx, -520, -760, 1040, 1520, D.hexc('4A2C18'))
    D.rect(ctx, -500, -740, 495, 1480, D.PAPER)
    rnd = random.Random(6)
    ctx.set_source_rgba(*INK, .5); ctx.set_line_width(4)
    for i in range(17):
        y = -660 + i*78; x = -460
        while x < -60:
            w = rnd.uniform(30, 90); ctx.move_to(x, y); ctx.curve_to(x+w/3, y-6, x+w*2/3, y+6, x+w, y); ctx.stroke(); x += w + 16
    if mode == 'torn':
        pts = [(5, -740)]
        for i in range(30): pts.append((5 + 40 + rnd.uniform(-18, 18), -740 + i*50))
        pts += [(5, 740)]
        D.poly(ctx, pts, D.hexc('EDDDAE'))
        D.rect(ctx, 5, -740, 4, 1480, D.hexc('C9B080'))
        D.rect(ctx, 60, -740, 440, 1480, D.hexc('2A1A0E'), .0)
        # the next page visible below, blank
        D.rect(ctx, 70, -730, 430, 1460, D.hexc('E4D3A0'))
    else:
        D.rect(ctx, 5, -740, 495, 1480, D.hexc('EDDDAE'))
    D.rect(ctx, -8, -740, 16, 1480, D.hexc('C9B080'))
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
    if mode == 'rubbing':
        g = cairo.LinearGradient(0, -200, 0, 300)
        ctx.rectangle(40, -240, 430, 520); ctx.set_source_rgba(.25, .25, .28, .55); ctx.fill()
        ctx.set_source_rgba(.25, .25, .28, .5); ctx.set_line_width(3)
        for i in range(70):
            x0 = 40 + rnd.uniform(0, 430); ctx.move_to(x0, -240 + rnd.uniform(0, 520)); ctx.rel_line_to(rnd.uniform(-60, 60), rnd.uniform(-20, 20)); ctx.stroke()
        ctx.set_font_size(74); ctx.set_source_rgba(*D.hexc('EDDDAE'), .85)
        for t, yy in (('Saat k  l  si', -80), ('ü   nc   ta ', 60)):
            ctx.move_to(70, yy); ctx.show_text(t)
    if mode in ('candle', 'candle_text', 'candle_name'):
        D.glow(ctx, 250, 600, 420, D.hexc('E87A2A'), .25)
        if mode in ('candle_text', 'candle_name'):
            ctx.set_font_size(80); ctx.set_source_rgba(*D.hexc('6B3A14'), .95)
            for t, yy in (('Saat kulesi,', -160), ('üçüncü taş.', -50)):
                e = ctx.text_extents(t); ctx.move_to(252-e[2]/2-e[0], yy); ctx.show_text(t)
        if mode == 'candle_name':
            ctx.set_font_size(92); ctx.set_source_rgba(*D.hexc('7A1E14'), .95)
            t = 'Leyla'; e = ctx.text_extents(t); ctx.move_to(252-e[2]/2-e[0], 330); ctx.show_text(t)
    ctx.restore()
    if mode.startswith('candle'):
        # candle under the page
        D.rect(ctx, 760, 1820, 90, 300, D.hexc('EFE6D4')); D.rect(ctx, 760, 1820, 90, 20, D.hexc('D9CFB9'))
        D.glow(ctx, 805, 1740, 240, D.hexc('FFB84A'), .8)
        ctx.move_to(805, 1660); ctx.curve_to(840, 1740, 830, 1800, 805, 1810); ctx.curve_to(780, 1800, 770, 1740, 805, 1660); D.fill(ctx, D.hexc('FFD27A'))
        ctx.move_to(805, 1720); ctx.curve_to(820, 1770, 815, 1800, 805, 1805); ctx.curve_to(795, 1800, 790, 1770, 805, 1720); D.fill(ctx, (1, 1, 1), .9)
    save(s, name)

def phone_named(name, who, label):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2716'), D.hexc('1F140C'))
    for i in range(14): D.rect(ctx, 0, i*160, BW, 4, D.hexc('2A1A0E'), .5)
    D.glow(ctx, 594, 1056, 700, D.hexc('9FC3FF'), .35)
    ctx.save(); ctx.translate(594, 1056); ctx.rotate(0.05)
    D.rrect(ctx, -300, -620, 600, 1240, 70); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -276, -596, 552, 1192, 54)
    g = cairo.LinearGradient(0, -596, 0, 596); g.add_color_stop_rgb(0, *D.hexc('1E2C4A')); g.add_color_stop_rgb(1, *D.hexc('0D1424'))
    ctx.set_source(g); ctx.fill()
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(40); ctx.set_source_rgba(.8, .85, .95, .9)
    e = ctx.text_extents(label); ctx.move_to(-e[2]/2-e[0], -400); ctx.show_text(label)
    D.circle(ctx, 0, -210, 120, D.hexc('B23A2E'))
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(110); ctx.set_source_rgb(1, 1, 1)
    e = ctx.text_extents(who[0]); ctx.move_to(-e[2]/2-e[0], -170); ctx.show_text(who[0])
    ctx.set_font_size(96); e = ctx.text_extents(who); ctx.move_to(-e[2]/2-e[0], 20); ctx.show_text(who)
    D.circle(ctx, 0, 400, 64, D.hexc('E0473A'))
    ctx.restore()
    save(s, name)

# ---------- EP5 ----------
def emre_door(name, eyes='open', mouth='grin'):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('8FB3D9'), D.hexc('E8C9A0'))     # dawn
    D.rect(ctx, 0, 1500, BW, BH-1500, D.hexc('6A6F7A'))
    for i in range(4): D.rect(ctx, 0, 1500+i*150, BW, 6, D.hexc('555A66'))
    D.rect(ctx, 60, 300, 380, 1220, D.hexc('C99A3A')); D.rect(ctx, 760, 260, 440, 1260, D.hexc('3E7C78'))
    for r in range(4):
        D.rect(ctx, 120, 380 + r*260, 100, 150, D.hexc('F3E2B5'), .8); D.rect(ctx, 820, 360 + r*260, 100, 150, D.hexc('F3E2B5'), .7)
    taxi(ctx, 900, 1560, 0.9)
    C.emre(ctx, 520, 900, 1.35, look=-0.1, eyes=eyes, mouth=mouth)
    # door frame (we stand inside)
    ctx.rectangle(0, 0, BW, BH); ctx.rectangle(120, 140, BW-240, BH); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    D.fill(ctx, D.hexc('2B1C12')); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    D.rect(ctx, 100, 120, 24, BH, D.hexc('5A3A22')); D.rect(ctx, BW-124, 120, 24, BH, D.hexc('5A3A22')); D.rect(ctx, 100, 120, BW-200, 24, D.hexc('5A3A22'))
    save(s, name)

def emre_close(name, eyes, mouth):
    s, ctx = surf2(); D.interior(ctx)
    C.emre(ctx, 594, 1000, 1.45, look=0.1, eyes=eyes, mouth=mouth)
    D.rect(ctx, -20, 1520, BW+40, BH-1520, D.hexc('4E3019'))
    save(s, name)

def taxi_inside(name, car_lights=False):
    s, ctx = surf2()
    D.street(ctx, shop=False)                                   # through the windscreen
    black_car(ctx, 600, 1500, 0.5, lights=False)
    D.rect(ctx, 0, 1300, BW, BH-1300, D.hexc('16120F'))            # dashboard
    D.rect(ctx, 0, 1300, BW, 30, D.hexc('2E2620'))
    ctx.rectangle(0, 0, BW, BH); ctx.rectangle(40, 260, BW-80, 1040); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    D.fill(ctx, D.hexc('16120F')); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    # rear-view mirror with the black car behind
    D.rect(ctx, 590, 200, 14, 90, D.hexc('0A0806'))
    D.rrect(ctx, 380, 270, 430, 170, 40); D.fill(ctx, D.hexc('0A0806'))
    D.rrect(ctx, 396, 284, 398, 142, 32); D.fill(ctx, D.hexc('2A3A5A'))
    ctx.save(); ctx.rectangle(396, 284, 398, 142); ctx.clip()
    D.rect(ctx, 396, 380, 398, 50, D.hexc('1A2236'))
    black_car(ctx, 595, 400, 0.33, lights=car_lights, front=False)
    ctx.restore()
    # Emre driving (left) and steering wheel
    C.emre(ctx, 300, 1150, 1.15, look=0.6, eyes='wide' if car_lights else 'open', mouth='flat')
    ctx.set_source_rgb(*D.hexc('0A0806')); ctx.set_line_width(40); ctx.arc(330, 1600, 230, math.pi*1.05, math.pi*1.95); ctx.stroke()
    save(s, name)

def chase(name):
    s, ctx = surf2(); D.street(ctx, shop=False)
    black_car(ctx, 600, 1600, 0.8, lights=True)
    taxi(ctx, 520, 1900, 1.6)
    # speed lines
    rnd = random.Random(3)
    for _ in range(40):
        y = rnd.uniform(1200, BH); x = rnd.uniform(0, BW)
        D.rect(ctx, x, y, rnd.uniform(80, 240), 4, (1, 1, 1), .15)
    save(s, name)

def dead_end(name, car=False):
    s, ctx = surf2(); night_sky(ctx, 0, 900)
    D.rect(ctx, 0, 300, 300, BH, D.hexc('3A2A2A')); D.rect(ctx, BW-300, 280, 300, BH, D.hexc('2E3A3A'))
    # brick wall
    D.rect(ctx, 300, 600, BW-600, 1300, D.hexc('6B3A2A'))
    for r in range(26):
        off = 40 if r % 2 else 0
        for k in range(8):
            D.rect(ctx, 300 + k*80 + off, 600 + r*50, 74, 44, D.hexc('7E4634'))
    D.glow(ctx, 594, 1300, 500, D.hexc('FFF4D6'), .5)               # taxi headlights on the wall
    D.vgrad(ctx, 0, 1900, BW, BH-1900, D.hexc('1A1A22'), D.hexc('0A0A10'))
    if car:
        D.glow(ctx, 594, 2000, 600, D.hexc('FFF4D6'), .35)
    save(s, name)

# ---------- EP7 ----------
def campus(ctx):
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('9EC3E6'), D.hexc('F2E3C6'))
    D.rect(ctx, 0, 300, BW, 1300, D.hexc('D9C7A3'))
    for k in range(5):
        x = 30 + k*240
        D.rect(ctx, x, 700, 200, 900, D.hexc('B89B6E'))
        ctx.move_to(x, 900); ctx.curve_to(x, 760, x+200, 760, x+200, 900); ctx.line_to(x+200, 1600); ctx.line_to(x, 1600); ctx.close_path(); D.fill(ctx, D.hexc('5E4A33'))
    D.rect(ctx, 0, 620, BW, 60, D.hexc('C9B28A'))
    D.rect(ctx, 0, 1600, BW, BH-1600, D.hexc('CDB894'))
    for r in range(6): D.rect(ctx, 0, 1600 + r*90, BW, 4, D.hexc('B8A27C'))

def leyla_scene(name, eyes, mouth, with_map=False):
    s, ctx = surf2(); campus(ctx)
    C.leyla(ctx, 594, 1000, 1.45, look=-0.1, eyes=eyes, mouth=mouth)
    if with_map:
        ctx.save(); ctx.translate(594, 1500); ctx.rotate(0.05)
        D.rect(ctx, -300, -160, 600, 320, D.PAPER)
        ctx.set_source_rgba(*INK, .6); ctx.set_line_width(3)
        for i in range(6): ctx.move_to(-260, -110 + i*45); ctx.line_to(260, -100 + i*45); ctx.stroke()
        ctx.restore()
        D.hand(ctx, 250, 1520, 1.2, 0.2); D.hand(ctx, 940, 1520, 1.2, math.pi-0.2)
    save(s, name)

# ---------- EP8 ----------
def tower(name, people=True):
    s, ctx = surf2(); night_sky(ctx)
    D.glow(ctx, 900, 260, 200, D.CREAM, .3); D.circle(ctx, 900, 260, 70, D.hexc('E8E2CF'))
    D.rect(ctx, 420, 500, 350, 1500, D.hexc('3A3A48'))
    D.poly(ctx, [(400, 500), (595, 250), (790, 500)], D.hexc('2A2A36'))
    D.circle(ctx, 595, 720, 120, D.hexc('E8DDC0')); D.circle(ctx, 595, 720, 120, D.hexc('E8DDC0'))
    ctx.set_source_rgb(*D.hexc('20160F')); ctx.set_line_width(10)
    ctx.move_to(595, 720); ctx.line_to(595, 630); ctx.stroke(); ctx.move_to(595, 720); ctx.line_to(660, 720); ctx.stroke()
    ctx.set_line_width(8); ctx.arc(595, 720, 120, 0, 2*math.pi); ctx.stroke()
    for r in range(20):
        for k in range(4):
            D.rect(ctx, 430 + k*85 + (40 if r % 2 else 0), 900 + r*55, 78, 48, D.hexc('44445A'), .6)
    D.rect(ctx, 0, 1900, BW, BH-1900, D.hexc('151820'))
    if people:
        for (x, col) in ((420, D.COAT), (560, D.hexc('B23A2E')), (700, D.hexc('5B4A7A'))):
            ctx.save(); ctx.translate(x, 1820); ctx.scale(.45, .45)
            D.circle(ctx, 0, -150, 60, D.hexc('0E0E14')); D.rrect(ctx, -90, -90, 180, 330, 60); D.fill(ctx, D.hexc('0E0E14'))
            ctx.restore()
    save(s, name)

def stones(name, removed=False):
    s, ctx = surf2(); D.rect(ctx, 0, 0, BW, BH, D.hexc('2A2A34'))
    D.glow(ctx, 594, 1100, 800, D.hexc('9FC3FF'), .2)
    rnd = random.Random(12)
    for r in range(18):
        for k in range(5):
            x = -60 + k*270 + (135 if r % 2 else 0); y = r*125
            c = D.hexc('55556A') if not (r == 9 and k == 2) else D.hexc('8A8AA0')
            if r == 9 and k == 2 and removed:
                D.rrect(ctx, x, y, 255, 112, 10); D.fill(ctx, D.hexc('07070C'))
                D.glow(ctx, x+128, y+70, 60, D.hexc('D4A84B'), .6)
                continue
            D.rrect(ctx, x, y, 255, 112, 10); D.fill(ctx, c)
            for _ in range(5): D.circle(ctx, x + rnd.uniform(10, 245), y + rnd.uniform(10, 100), rnd.uniform(2, 6), (0, 0, 0), .2)
    save(s, name)

def key_hand(name):
    s, ctx = surf2(); D.rect(ctx, 0, 0, BW, BH, D.hexc('15151E'))
    D.glow(ctx, 594, 1000, 700, D.hexc('D4A84B'), .35)
    ctx.save(); ctx.translate(594, 1050); ctx.scale(2.6, 2.6)
    D.circle(ctx, 0, 0, 120, D.hexc('E0B08A'))
    for i, dy in enumerate((-80, -30, 20, 70)):
        D.rrect(ctx, 60, dy-20, 120, 40, 20); D.fill(ctx, D.hexc('E0B08A'))
    ctx.restore()
    ctx.save(); ctx.translate(594, 980); ctx.rotate(-0.5)
    ctx.set_source_rgb(*D.hexc('C9973A')); ctx.set_line_width(36); ctx.arc(0, -260, 110, 0, 2*math.pi); ctx.stroke()
    D.rect(ctx, -22, -150, 44, 520, D.hexc('C9973A'))
    D.rect(ctx, 22, 260, 80, 40, D.hexc('C9973A')); D.rect(ctx, 22, 320, 60, 40, D.hexc('C9973A'))
    E2.symbol(ctx, 0, -260, 48, D.hexc('6B4A14'), .9, 8)
    ctx.restore()
    save(s, name)

# ---------- EP9 ----------
def kuzgun_lamp(name, face_light=0.35, money=False):
    s, ctx = surf2(); night_sky(ctx)
    D.rect(ctx, 0, 1700, BW, BH-1700, D.hexc('141A28'))
    for r in range(5): D.rect(ctx, 0, 1700 + r*90, BW, 5, D.hexc('1E2638'))
    D.rect(ctx, 880, 400, 24, 1320, D.hexc('05070B'))
    D.rect(ctx, 850, 380, 84, 50, D.hexc('05070B'))
    ctx.move_to(892, 430); ctx.line_to(300, 1800); ctx.line_to(1150, 1800); ctx.close_path()
    g = cairo.LinearGradient(0, 430, 0, 1800); g.add_color_stop_rgba(0, 1, .9, .6, .35); g.add_color_stop_rgba(1, 1, .9, .6, .05)
    ctx.set_source(g); ctx.fill()
    D.glow(ctx, 892, 440, 160, D.LAMP, .8)
    C.kuzgun(ctx, 594, 820, 1.0, face_light=face_light)
    if money:
        D.rrect(ctx, 250, 1760, 300, 170, 20); D.fill(ctx, D.hexc('3A2416'))
        for i in range(4): D.rect(ctx, 280 + i*60, 1740, 50, 30, D.hexc('5E8A5A'))
    save(s, name)

def ring_close(name):
    s, ctx = surf2(); D.rect(ctx, 0, 0, BW, BH, D.hexc('0A0C12'))
    D.glow(ctx, 594, 1000, 700, D.LAMP, .25)
    ctx.save(); ctx.translate(594, 1056); ctx.scale(2.4, 2.4)
    D.rrect(ctx, -300, -60, 260, 120, 50); D.fill(ctx, D.hexc('0C0E14'))
    D.circle(ctx, 0, 0, 110, D.hexc('B08A70'))
    for i, dy in enumerate((-70, -25, 20, 62)):
        D.rrect(ctx, 50, dy-18, 110, 36, 18); D.fill(ctx, D.hexc('B08A70'))
    D.rrect(ctx, 90, -48, 40, 60, 8); D.fill(ctx, D.hexc('D8DDE6'))
    D.circle(ctx, 110, -18, 22, D.hexc('EEF1F6'))
    E2.symbol(ctx, 110, -18, 11, D.hexc('5A6070'), .9, 2.5)
    ctx.restore()
    save(s, name)

def money_bag(name):
    s, ctx = surf2(); D.rect(ctx, 0, 0, BW, BH, D.hexc('141A28'))
    for r in range(22):
        for k in range(9):
            D.rrect(ctx, k*140 + (r % 2)*70 - 40, r*100, 128, 90, 20); D.fill(ctx, D.hexc('1E2638'))
    D.glow(ctx, 594, 1000, 700, D.LAMP, .3)
    D.rrect(ctx, 200, 800, 790, 560, 50); D.fill(ctx, D.hexc('3A2416'))
    ctx.move_to(200, 850); ctx.curve_to(300, 620, 890, 620, 990, 850); D.fill(ctx, D.hexc('2A1A0E'))
    for r in range(3):
        for k in range(5):
            D.rect(ctx, 250 + k*140, 700 + r*60, 120, 70, D.hexc('5E8A5A')); D.rect(ctx, 300 + k*140, 700 + r*60, 20, 70, D.hexc('E8E2CF'))
    save(s, name)

def duo(name):
    s, ctx = surf2(); night_sky(ctx); D.rect(ctx, 0, 1600, BW, BH-1600, D.hexc('141A28'))
    D.glow(ctx, 594, 900, 700, D.LAMP, .2)
    C.emre(ctx, 330, 1000, 1.05, look=0.6, eyes='wide', mouth='flat')
    C.leyla(ctx, 860, 1060, 1.0, look=-0.4, eyes='wide', mouth='o')
    save(s, name)

def shop_open(name):
    s, ctx = surf2(); D.street(ctx, shop=True)
    # door wide open, dark inside
    D.rect(ctx, 730, 1380, 140, 300, D.hexc('050404'))
    D.poly(ctx, [(730, 1380), (660, 1360), (660, 1700), (730, 1680)], D.hexc('3A2416'))
    D.rect(ctx, 340, 1380, 360, 300, D.hexc('120C08'))           # shop lights off
    save(s, name)

if __name__ == '__main__':
    import time; t0 = time.time()
    for e, m, n in (('wide', 'o', 'deniz_phone_wide.png'), ('open', 'flat', 'deniz_phone.png')): deniz_phone(e, m, n)
    window('window_car_off.png', 'off'); window('window_car_on.png', 'on'); window('window_empty.png', 'none')
    for m in ('torn', 'rubbing', 'candle', 'candle_text', 'candle_name'): diary_page(f'diary_{m}.png', m)
    phone_named('phone_emre.png', 'Emre', 'Aranıyor...')
    emre_door('emre_door.png'); emre_close('emre_grin.png', 'open', 'grin'); emre_close('emre_serious.png', 'wide', 'flat')
    taxi_inside('taxi_in.png', False); taxi_inside('taxi_in_lights.png', True); chase('chase.png'); dead_end('dead_end.png'); dead_end('dead_end_car.png', True)
    leyla_scene('leyla_laugh.png', 'narrow', 'grin', True); leyla_scene('leyla_shock.png', 'wide', 'o'); leyla_scene('leyla_whisper.png', 'open', 'flat')
    tower('tower.png'); stones('stones.png'); stones('stones_open.png', True); key_hand('key.png')
    kuzgun_lamp('kuzgun.png'); kuzgun_lamp('kuzgun_money.png', 0.5, True); ring_close('ring.png'); money_bag('money.png'); duo('duo.png'); shop_open('shop_open.png')
    print('done', round(time.time()-t0), 's')
