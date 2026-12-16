"""New scenes for episodes 10-12 (ransacked shop, hidden map, missing diary, red wax seal)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import chars as C
sys.path.insert(0, '/home/claude/ep2')
import draw_ep2 as E2

OUT = DE.OUT
surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save
INK = DE.INK
RED = D.hexc('A3241C'); RED_D = D.hexc('6E140F'); RED_L = D.hexc('D2483A')
COLS = ['7A2E2A', '2E4A6B', '6B5A2E', '3F5E3A', '8A6A3A', '4A2E4F', 'A0522D', '2F3E46']

def scattered_books(ctx, y0, y1, n, seed, smin=60, smax=150, papers=True):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(-40, BW+40); y = rnd.uniform(y0, y1); w = rnd.uniform(smin, smax); h = w*rnd.uniform(.25, .7)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(-1.2, 1.2))
        D.rect(ctx, -w/2, -h/2, w, h, D.hexc(rnd.choice(COLS)))
        D.rect(ctx, -w/2+6, -h/2+4, w-12, 5, D.GOLD, .4)
        ctx.restore()
    if papers:
        for _ in range(n//2):
            x = rnd.uniform(0, BW); y = rnd.uniform(y0, y1); w = rnd.uniform(50, 110)
            ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(-1, 1))
            D.rect(ctx, -w/2, -w*.65, w, w*1.3, D.PAPER, .9)
            ctx.restore()

def wrecked_interior(ctx):
    """the shop after the break-in: half-empty shelves, a toppled shelf, books on the floor"""
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2B1C12'), D.hexc('1A110A'))
    D.shelves(ctx, 0, 120, BW, 1180, seed=4)
    rnd = random.Random(21)
    for _ in range(26):                                  # gaps where books were pulled out
        D.rect(ctx, rnd.uniform(0, BW-160), 140 + rnd.randint(0, 6)*170, rnd.uniform(80, 220), 150, D.hexc('3A2416'))
    for _ in range(14):                                  # books hanging at angles
        x = rnd.uniform(40, BW-40); y = 260 + rnd.randint(0, 6)*170
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(-.6, .6)); D.rect(ctx, -18, -60, 36, 120, D.hexc(rnd.choice(COLS))); ctx.restore()
    D.glow(ctx, 420, 1380, 700, D.LAMP, .35)
    D.rect(ctx, -20, 1420, BW+40, 60, D.hexc('7A4E2C'))
    D.rect(ctx, -20, 1480, BW+40, BH-1480, D.hexc('4E3019'))
    # toppled lamp on the desk
    ctx.save(); ctx.translate(200, 1400); ctx.rotate(1.35)
    D.rect(ctx, -6, -200, 12, 200, D.hexc('1F2A24')); D.poly(ctx, [(-70, -200), (70, -200), (35, -280), (-35, -280)], D.hexc('2E4A45'))
    ctx.restore()
    scattered_books(ctx, 1500, BH, 40, 22)

def shop_wreck(name, phone=True):
    s, ctx = surf2(); wrecked_interior(ctx)
    if phone:   # a strange phone on the counter, screen glowing
        D.glow(ctx, 700, 1400, 260, D.hexc('9FC3FF'), .55)
        ctx.save(); ctx.translate(700, 1400); ctx.scale(1, .45); ctx.rotate(0.3)
        D.rrect(ctx, -70, -130, 140, 260, 22); D.fill(ctx, D.hexc('111318'))
        D.rrect(ctx, -60, -120, 120, 240, 16); D.fill(ctx, D.hexc('3A5A9A'))
        ctx.restore()
    save(s, name)

def books_floor(name):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('4E3019'), D.hexc('2A1A0E'))
    for i in range(14): D.rect(ctx, 0, i*160, BW, 4, D.hexc('2A1A0E'), .6)
    D.glow(ctx, 594, 1000, 800, D.LAMP, .25)
    scattered_books(ctx, 0, BH, 34, 31, 160, 380)
    # one torn book, open, pages ripped
    ctx.save(); ctx.translate(594, 1060); ctx.rotate(-.15)
    D.rect(ctx, -330, -230, 660, 460, D.hexc('5A3720'))
    D.rect(ctx, -310, -210, 300, 420, D.PAPER); D.rect(ctx, 10, -210, 300, 420, D.hexc('EDDDAE'))
    pts = [(10, -210)] + [(60 + (i % 2)*40, -210 + i*35) for i in range(13)] + [(10, 210)]
    D.poly(ctx, pts, D.hexc('5A3720'))
    ctx.set_source_rgba(*INK, .45); ctx.set_line_width(3)
    for i in range(9): ctx.move_to(-280, -170 + i*42); ctx.line_to(-40, -170 + i*42); ctx.stroke()
    ctx.restore()
    save(s, name)

def phone_unknown(name):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2716'), D.hexc('1F140C'))
    for i in range(14): D.rect(ctx, 0, i*160, BW, 4, D.hexc('2A1A0E'), .5)
    D.glow(ctx, 594, 1056, 700, D.hexc('9FC3FF'), .35)
    ctx.save(); ctx.translate(594, 1056); ctx.rotate(0.05)
    D.rrect(ctx, -300, -620, 600, 1240, 70); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -276, -596, 552, 1192, 54)
    g = cairo.LinearGradient(0, -596, 0, 596); g.add_color_stop_rgb(0, *D.hexc('1E2C4A')); g.add_color_stop_rgb(1, *D.hexc('0D1424'))
    ctx.set_source(g); ctx.fill()
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(40); ctx.set_source_rgba(.8, .85, .95, .9)
    t = 'Gelen arama'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], -400); ctx.show_text(t)
    D.circle(ctx, 0, -210, 120, D.hexc('20242E'))
    E2.symbol(ctx, 0, -210, 60, D.hexc('D8DDE6'), .9, 9)
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(80); ctx.set_source_rgb(1, 1, 1)
    t = 'Gizli Numara'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], 20); ctx.show_text(t)
    D.circle(ctx, -150, 400, 64, D.hexc('E0473A')); D.circle(ctx, 150, 400, 64, D.hexc('3FB65A'))
    ctx.restore()
    save(s, name)

def deniz_wreck_phone(name, eyes='open', mouth='flat'):
    s, ctx = surf2(); wrecked_interior(ctx)
    D.deniz(ctx, 594, 980, 1.25, look=0.1, eyes=eyes, mouth=mouth)
    ctx.save(); ctx.translate(700, 860); ctx.rotate(0.35)
    D.rrect(ctx, -30, -90, 60, 180, 14); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -24, -82, 48, 164, 10); D.fill(ctx, D.hexc('3A5A9A'), .9)
    ctx.restore()
    ctx.save(); ctx.translate(735, 920); ctx.scale(1, 1.2); D.circle(ctx, 0, 0, 44, D.hexc('E0B08A')); ctx.restore()
    ctx.save(); ctx.translate(760, 1040); ctx.rotate(-0.4); D.rrect(ctx, -45, 0, 90, 300, 40); D.fill(ctx, D.COAT); ctx.restore()
    D.rect(ctx, -20, 1420, BW+40, 60, D.hexc('7A4E2C')); D.rect(ctx, -20, 1480, BW+40, BH-1480, D.hexc('4E3019'))
    scattered_books(ctx, 1500, BH, 30, 23)
    save(s, name)

def deniz_wreck(name, eyes='wide', mouth='flat', look=0.1):
    s, ctx = surf2(); wrecked_interior(ctx)
    D.deniz(ctx, 594, 980, 1.25, look=look, eyes=eyes, mouth=mouth)
    D.rect(ctx, -20, 1420, BW+40, 60, D.hexc('7A4E2C')); D.rect(ctx, -20, 1480, BW+40, BH-1480, D.hexc('4E3019'))
    scattered_books(ctx, 1500, BH, 30, 24)
    save(s, name)

def emre_wreck(name):
    s, ctx = surf2(); wrecked_interior(ctx)
    C.emre(ctx, 594, 1000, 1.4, look=-0.2, eyes='narrow', mouth='flat')
    D.rect(ctx, -20, 1520, BW+40, BH-1520, D.hexc('4E3019'))
    scattered_books(ctx, 1560, BH, 26, 25)
    save(s, name)

def leyla_wreck(name, eyes, mouth):
    s, ctx = surf2(); wrecked_interior(ctx)
    C.leyla(ctx, 594, 1000, 1.4, look=-0.1, eyes=eyes, mouth=mouth)
    D.rect(ctx, -20, 1520, BW+40, BH-1520, D.hexc('4E3019'))
    scattered_books(ctx, 1560, BH, 26, 26)
    save(s, name)

def shelf_top(name):
    """close on the top shelf: one red book still standing, lit"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2B1C12'), D.hexc('1A110A'))
    rnd = random.Random(41)
    for r in range(5):
        y = 80 + r*420
        D.rect(ctx, 0, y+360, BW, 40, D.hexc('24160D'))
        x = 20
        while x < BW-60:
            bw = rnd.randint(50, 100); bh = rnd.randint(240, 340)
            if r == 1 and 520 < x < 700:
                x += 10; continue
            if rnd.random() < .45:            # gaps and fallen books
                ctx.save(); ctx.translate(x+bw/2, y+360-bh*.3); ctx.rotate(rnd.choice((-1.3, 1.3))); D.rect(ctx, -bh/2, -bw/2, bh*.9, bw*.9, D.hexc(rnd.choice(COLS))); ctx.restore()
                x += bh*.9 + 20; continue
            D.rect(ctx, x, y+360-bh, bw, bh, D.hexc(rnd.choice(COLS))); D.rect(ctx, x+8, y+360-bh+30, bw-16, 8, D.GOLD, .5)
            x += bw + rnd.randint(4, 10)
    # the red book (top shelf area, row 1)
    D.glow(ctx, 600, 640, 360, D.LAMP, .5)
    D.rect(ctx, 548, 480, 110, 320, RED); D.rect(ctx, 548, 480, 12, 320, RED_D)
    for yy in (530, 740): D.rect(ctx, 562, yy, 84, 10, D.GOLD, .9)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), 0)
    save(s, name)

def red_book(name, open_map=False):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2716'), D.hexc('1F140C'))
    D.glow(ctx, 594, 1000, 900, D.LAMP, .35)
    ctx.save(); ctx.translate(594, 1060); ctx.rotate(-0.08)
    if not open_map:
        D.rect(ctx, -440, -580, 880, 1160, RED)
        D.rect(ctx, -440, -580, 70, 1160, RED_D)
        D.rrect(ctx, -330, -500, 700, 1000, 26); ctx.set_source_rgb(*D.GOLD); ctx.set_line_width(6); ctx.stroke()
        for yy in (-380, 380): D.rect(ctx, -250, yy, 540, 10, D.GOLD, .8)
        ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(70); ctx.set_source_rgba(*D.GOLD, .9)
        t = 'Divan'; e = ctx.text_extents(t); ctx.move_to(20-e[2]/2-e[0], -40); ctx.show_text(t)
    else:
        D.rect(ctx, -540, -560, 1080, 1120, RED)
        D.rect(ctx, -510, -530, 505, 1060, D.PAPER); D.rect(ctx, 5, -530, 505, 1060, D.hexc('EDDDAE'))
        D.rect(ctx, -8, -530, 16, 1060, D.hexc('C9B080'))
        # hollow cut in the right page holding the folded map
        D.rect(ctx, 70, -380, 380, 760, D.hexc('8A6E44'))
        D.rect(ctx, 90, -360, 340, 720, D.hexc('5A4128'))
        ctx.save(); ctx.translate(260, 0); ctx.rotate(.04)
        D.rect(ctx, -150, -320, 300, 640, D.PAPER)
        ctx.set_source_rgba(*INK, .5); ctx.set_line_width(4)
        for i in range(6): ctx.move_to(-130, -260 + i*100); ctx.curve_to(-40, -230 + i*100, 40, -290 + i*100, 130, -250 + i*100); ctx.stroke()
        E2.symbol(ctx, 40, 120, 40, D.hexc('8A2A1E'), .9, 6)
        D.rect(ctx, -2, -320, 4, 640, D.hexc('C9B080'))
        ctx.restore()
        D.glow(ctx, 260, 0, 300, D.LAMP, .35)
        ctx.set_source_rgba(*INK, .45); ctx.set_line_width(3)
        for i in range(12): ctx.move_to(-470, -460 + i*80); ctx.line_to(-60, -460 + i*80); ctx.stroke()
    ctx.restore()
    if open_map:
        D.hand(ctx, 120, 1700, 1.4, -0.5); D.hand(ctx, 1070, 1700, 1.4, math.pi+0.5)
    save(s, name)

def drawer(name, empty=True):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('4E3019'), D.hexc('2A1A0E'))
    D.glow(ctx, 594, 900, 800, D.LAMP, .3)
    # desk front with a pulled-out drawer (seen from above at an angle)
    D.rect(ctx, 0, 1500, BW, BH-1500, D.hexc('3A2414'))
    D.poly(ctx, [(140, 600), (1048, 600), (1140, 1500), (48, 1500)], D.hexc('6B4426'))
    D.poly(ctx, [(200, 660), (988, 660), (1060, 1420), (128, 1420)], D.hexc('2A1A0E'))
    D.rect(ctx, 48, 1500, 1092, 120, D.hexc('7A4E2C'))
    D.rrect(ctx, 474, 1530, 240, 40, 20); D.fill(ctx, D.GOLD)
    rnd = random.Random(51)
    if empty:   # dust outline where the diary lay
        ctx.save(); ctx.translate(594, 1040); ctx.rotate(-.06)
        ctx.set_source_rgba(*D.hexc('C9B080'), .55); ctx.set_line_width(10); ctx.set_dash([30, 18])
        ctx.rectangle(-230, -300, 460, 600); ctx.stroke(); ctx.set_dash([])
        ctx.restore()
        for _ in range(80): D.circle(ctx, rnd.uniform(220, 970), rnd.uniform(700, 1400), rnd.uniform(2, 5), D.hexc('C9B080'), .25)
        # pens and a ribbon left behind
        D.rect(ctx, 240, 1300, 200, 14, D.hexc('1F2A24'))
        ctx.set_source_rgb(*RED); ctx.set_line_width(8); ctx.move_to(860, 760); ctx.curve_to(900, 900, 820, 1000, 880, 1150); ctx.stroke()
    else:
        ctx.save(); ctx.translate(594, 1040); ctx.rotate(-.06)
        D.rect(ctx, -230, -300, 460, 600, D.hexc('4A2C18')); D.rect(ctx, -200, -270, 400, 540, D.hexc('5A3720'))
        E2.symbol(ctx, 0, 0, 60, D.GOLD, .8, 8)
        ctx.restore()
    save(s, name)

def wax_seal(ctx, x, y, r, back=False):
    ctx.save(); ctx.translate(x, y)
    rnd = random.Random(7)
    pts = []
    for i in range(36):
        a = i/36*2*math.pi; rr = r*(1.12 + rnd.uniform(-.06, .08))
        pts.append((math.cos(a)*rr, math.sin(a)*rr))
    D.poly(ctx, pts, RED_D)
    D.circle(ctx, 0, 0, r, RED)
    D.glow(ctx, -r*.35, -r*.35, r*.8, RED_L, .5)
    if not back:
        ctx.set_source_rgb(*RED_D); ctx.set_line_width(r*.05); ctx.arc(0, 0, r*.82, 0, 2*math.pi); ctx.stroke()
        E2.symbol(ctx, 0, 0, r*.45, RED_D, 1, r*.09)
        E2.symbol(ctx, -r*.02, -r*.02, r*.45, RED_L, .45, r*.03)
    else:
        ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(r*.5)
        t = '1890'; e = ctx.text_extents(t)
        ctx.set_source_rgba(*RED_L, .8); ctx.move_to(-e[2]/2-e[0]+r*.015, e[3]/2+r*.015); ctx.show_text(t)
        ctx.set_source_rgb(*D.hexc('3E0805')); ctx.move_to(-e[2]/2-e[0], e[3]/2); ctx.show_text(t)
    ctx.restore()

def floor_glint(name):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1A0E'), D.hexc('140C06'))
    for i in range(14): D.rect(ctx, 0, i*160, BW, 4, D.hexc('0E0804'), .6)
    scattered_books(ctx, 0, BH, 30, 61, 200, 420)
    D.glow(ctx, 640, 1250, 420, RED_L, .55)
    wax_seal(ctx, 640, 1250, 70)
    D.glow(ctx, 640, 1250, 120, (1, .9, .8), .35)
    save(s, name)

def seal_hand(name, back=False, close=False):
    s, ctx = surf2(); D.rect(ctx, 0, 0, BW, BH, D.hexc('1A110A'))
    D.glow(ctx, 594, 1000, 800, D.LAMP, .3)
    if close:
        D.glow(ctx, 594, 1056, 600, RED_L, .35)
        wax_seal(ctx, 594, 1056, 380, back)
    else:
        ctx.save(); ctx.translate(594, 1150); ctx.scale(2.6, 2.6)
        for i, dx in enumerate((-78, -27, 24, 74)):
            top = -190 + (0 if i in (1, 2) else 35)
            D.rrect(ctx, dx-22, top, 44, 200, 22); D.fill(ctx, D.SKIN)
            D.rrect(ctx, dx-22, top, 44, 200, 22); ctx.set_source_rgba(*D.hexc('B98466'), .6); ctx.set_line_width(2); ctx.stroke()
        ctx.save(); ctx.translate(-110, 40); ctx.rotate(-0.7); D.rrect(ctx, -30, -100, 56, 130, 26); D.fill(ctx, D.SKIN); ctx.restore()   # thumb
        D.circle(ctx, 0, 30, 120, D.SKIN)
        D.rect(ctx, -90, 140, 180, 140, D.COAT)
        ctx.restore()
        D.glow(ctx, 594, 1180, 360, RED_L, .4)
        wax_seal(ctx, 594, 1180, 150, back)
    save(s, name)

if __name__ == '__main__':
    import time; t0 = time.time()
    shop_wreck('shop_wreck.png'); books_floor('books_floor.png'); phone_unknown('phone_unknown.png')
    deniz_wreck_phone('deniz_phone_firm.png', 'open', 'flat'); deniz_wreck('deniz_wreck.png', 'wide', 'o'); deniz_wreck('deniz_relief.png', 'closed', 'smile')
    emre_wreck('emre_wreck.png'); leyla_wreck('leyla_wreck_shock.png', 'wide', 'o'); leyla_wreck('leyla_wreck.png', 'open', 'flat')
    shelf_top('shelf_top.png'); red_book('red_book.png'); red_book('book_map.png', True)
    drawer('drawer_empty.png', True); floor_glint('floor_glint.png')
    seal_hand('seal_hand.png'); seal_hand('seal_close.png', close=True); seal_hand('seal_back.png', back=True, close=True)
    print('done', round(time.time()-t0), 's')
