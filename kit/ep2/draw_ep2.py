import os, sys, math, random
sys.path.insert(0, '/home/claude/ep1')
import cairocffi as cairo
import draw as D
import draw2 as D2   # patches D.surf to 2x

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art'); os.makedirs(OUT, exist_ok=True)
D.OUT = OUT; D2.OUT = OUT
surf2 = D2.surf2
def save(s, n): s.write_to_png(os.path.join(OUT, n))
INK = D.hexc('4A2E18')

def symbol(ctx, x, y, r, col, a=1.0, lw=None):
    """the secret society mark: circle, cross, diagonal (same as on the map)"""
    lw = lw or r*0.14
    ctx.set_source_rgba(*col, a); ctx.set_line_width(lw)
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.stroke()
    ctx.move_to(x-r*1.4, y); ctx.line_to(x+r*1.4, y); ctx.move_to(x, y-r*1.4); ctx.line_to(x, y+r*1.4); ctx.stroke()
    ctx.move_to(x-r*0.62, y-r*0.62); ctx.line_to(x+r*0.62, y+r*0.62); ctx.stroke()

def street_open():
    s, ctx = surf2(); D.street(ctx, shop=False)
    D.rect(ctx, 300, 1250, 600, 530, D.hexc('3A1E22'))
    for k in range(3): D.rect(ctx, 360+k*170, 1330, 110, 160, D.hexc('101A2E'))
    D.rect(ctx, 520, 1560, 150, 220, D.hexc('1A0F0A'))
    # we look out through the open shop door: dark frame + warm spill on the wet ground
    D.rect(ctx, 0, 0, 150, D.BH, D.hexc('1F140C')); D.rect(ctx, D.BW-150, 0, 150, D.BH, D.hexc('1F140C'))
    D.rect(ctx, 0, 0, D.BW, 130, D.hexc('1F140C'))
    D.rect(ctx, 150, 130, 22, D.BH, D.hexc('3A2416')); D.rect(ctx, D.BW-172, 130, 22, D.BH, D.hexc('3A2416'))
    ctx.move_to(172, D.BH); ctx.line_to(420, 1780); ctx.line_to(770, 1780); ctx.line_to(D.BW-172, D.BH); ctx.close_path()
    D.fill(ctx, D.LAMP, .22)
    save(s, 'street_open.png')

def footprints():
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, D.BW, D.BH, D.hexc('1A2236'), D.hexc('0B1020'))
    rnd = random.Random(2)
    for r in range(22):
        for k in range(9):
            x = k*140 + (r % 2)*70 - 40; y = r*100 + rnd.uniform(-6, 6)
            D.rrect(ctx, x, y, 128, 90, 20); D.fill(ctx, D.hexc('27304A'))
            D.rrect(ctx, x+8, y+6, 112, 20, 10); D.fill(ctx, D.hexc('3B4766'), .5)
    D.glow(ctx, 594, 300, 900, D.LAMP, .22)
    # puddle reflections
    for i in range(8):
        D.rect(ctx, 380 + i*55, 0, 10, D.BH, D.LAMP, .05)
    # wet boot prints walking away (toward top)
    def boot(x, y, ang, left):
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
        ctx.save(); ctx.scale(1, 1.45); D.circle(ctx, 0, -38, 54, D.hexc('0A0E18'), .85); ctx.restore()
        D.rrect(ctx, -42, 20, 84, 86, 36); D.fill(ctx, D.hexc('0A0E18'), .85)
        D.circle(ctx, -18, -80, 9, D.hexc('5A6B90'), .5); D.circle(ctx, 20, -40, 7, D.hexc('5A6B90'), .4)
        ctx.restore()
    for i in range(6):
        y = 1950 - i*330; x = 594 + (95 if i % 2 else -95)
        boot(x, y, -0.05 if i % 2 else 0.05, i % 2 == 0)
    save(s, 'footprints.png')

def glass_mark():
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, D.BW, D.BH, D.hexc('1C2944'), D.hexc('0E1628'))
    # blurred street lights behind the glass
    for (x, y, r, c) in ((250, 500, 160, D.LAMP), (900, 380, 120, D.LAMP), (700, 1500, 200, D.hexc('E87A4A')), (200, 1700, 140, D.LAMP)):
        D.glow(ctx, x, y, r*2, c, .35); D.circle(ctx, x, y, r*.35, c, .25)
    # condensation
    rnd = random.Random(8)
    for _ in range(1600):
        D.circle(ctx, rnd.uniform(0, D.BW), rnd.uniform(0, D.BH), rnd.uniform(1.5, 5), (1, 1, 1), rnd.uniform(.05, .16))
    # rain drips
    for _ in range(40):
        x = rnd.uniform(0, D.BW); y0 = rnd.uniform(0, D.BH*0.7); L = rnd.uniform(80, 400)
        ctx.move_to(x, y0); ctx.curve_to(x+6, y0+L/3, x-6, y0+L*2/3, x+3, y0+L)
        ctx.set_source_rgba(.8, .88, 1, .25); ctx.set_line_width(4); ctx.stroke()
        D.circle(ctx, x+3, y0+L, 6, (.85, .9, 1), .35)
    # ring imprint: wiped clear circle with the mark pressed in
    D.circle(ctx, 594, 1000, 150, D.hexc('0E1628'), .55)
    ctx.set_source_rgba(.92, .95, 1, .55); ctx.set_line_width(14); ctx.arc(594, 1000, 150, 0, 2*math.pi); ctx.stroke()
    symbol(ctx, 594, 1000, 78, (.92, .95, 1), .75, 12)
    save(s, 'glass_mark.png')

def diary():
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, D.BW, D.BH, D.hexc('3A2716'), D.hexc('1F140C'))
    D.glow(ctx, 594, 1000, 900, D.LAMP, .35)
    ctx.save(); ctx.translate(594, 1060); ctx.rotate(0.04)
    D.rect(ctx, -520, -760, 1040, 1520, D.hexc('4A2C18'))   # leather cover
    D.rect(ctx, -500, -740, 495, 1480, D.PAPER); D.rect(ctx, 5, -740, 495, 1480, D.hexc('EDDDAE'))
    D.rect(ctx, -8, -740, 16, 1480, D.hexc('C9B080'))
    rnd = random.Random(5)
    ctx.set_source_rgba(*INK, .55); ctx.set_line_width(4)
    for side in (-1, 1):
        x0 = -460 if side < 0 else 50
        for i in range(17 if side < 0 else 6):
            y = -660 + i*78; x = x0
            while x < x0 + 400:
                w = rnd.uniform(30, 90); ctx.move_to(x, y); ctx.curve_to(x+w/3, y-6, x+w*2/3, y+6, x+w, y); ctx.stroke(); x += w + 16
    symbol(ctx, 250, 40, 110, INK, .9, 10)
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(78); ctx.set_source_rgba(*D.hexc('7A1E14'), .95)
    for t, yy in (('Kapıyı', 330), ('açma.', 430)):
        e = ctx.text_extents(t); ctx.move_to(250-e[2]/2-e[0], yy); ctx.show_text(t)
    ctx.set_line_width(5); ctx.move_to(120, 470); ctx.curve_to(200, 490, 300, 455, 390, 480); ctx.stroke()
    ctx.restore()
    D.hand(ctx, 60, 1700, 1.3, -0.5)
    save(s, 'diary.png')

def desk_wide():
    D2.desk('wide', 'o', 'desk_wide.png')

def phone(name, lit=True):
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, D.BW, D.BH, D.hexc('3A2716'), D.hexc('1F140C'))
    D.rect(ctx, 0, 0, D.BW, D.BH, D.hexc('5A3A20'), .4)
    for i in range(14): D.rect(ctx, 0, i*160, D.BW, 4, D.hexc('2A1A0E'), .5)   # wood desk planks
    if lit: D.glow(ctx, 594, 1056, 700, D.hexc('9FC3FF'), .35)
    ctx.save(); ctx.translate(594, 1056); ctx.rotate(-0.06)
    D.rrect(ctx, -300, -620, 600, 1240, 70); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -276, -596, 552, 1192, 54)
    if lit:
        g = cairo.LinearGradient(0, -596, 0, 596); g.add_color_stop_rgb(0, *D.hexc('1E2C4A')); g.add_color_stop_rgb(1, *D.hexc('0D1424'))
        ctx.set_source(g); ctx.fill()
        ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(40); ctx.set_source_rgba(.8, .85, .95, .9)
        t = 'Gelen arama'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], -400); ctx.show_text(t)
        D.circle(ctx, 0, -210, 120, D.hexc('C8A47C'))
        ctx.save(); ctx.scale(1, .6); D.circle(ctx, 0, -560, 70, D.hexc('4A3A2A')); ctx.restore()
        ctx.move_to(-40, -170); ctx.curve_to(-20, -190, 20, -190, 40, -170); ctx.curve_to(20, -160, -20, -160, -40, -170); D.fill(ctx, D.hexc('EFE6D4'))
        D.circle(ctx, -30, -225, 8, D.hexc('5A4128')); D.circle(ctx, 30, -225, 8, D.hexc('5A4128'))
        ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(96); ctx.set_source_rgb(1, 1, 1)
        t = 'Dedem'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], 20); ctx.show_text(t)
        ctx.set_font_size(36); ctx.set_source_rgba(.8, .85, .95, .8)
        t = 'mobil'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], 80); ctx.show_text(t)
        D.circle(ctx, -150, 400, 64, D.hexc('E0473A')); D.circle(ctx, 150, 400, 64, D.hexc('3FB65A'))
        for cx, ang in ((-150, 2.36), (150, 0)):
            ctx.save(); ctx.translate(cx, 400); ctx.rotate(ang)
            D.rrect(ctx, -32, -11, 64, 22, 11); D.fill(ctx, (1, 1, 1))
            D.rrect(ctx, -38, -18, 20, 26, 8); D.fill(ctx, (1, 1, 1)); D.rrect(ctx, 18, -18, 20, 26, 8); D.fill(ctx, (1, 1, 1))
            ctx.restore()
    else:
        D.fill(ctx, D.hexc('05070A'))
    ctx.restore()
    save(s, name)

if __name__ == '__main__':
    street_open(); footprints(); glass_mark(); diary(); desk_wide(); phone('phone.png')
    print(sorted(os.listdir(OUT)))
