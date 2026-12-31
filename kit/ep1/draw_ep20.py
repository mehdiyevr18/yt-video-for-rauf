"""New scenes for episode 20 (dawn at Galata, an old man waiting at the tower's foot, Rıza Bey revealed,
Emre stepping in front, the yellowed envelope with the grandfather's handwriting, the open letter in trembling hands)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import chars as C

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save

def dawn_sky(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1900)
    for t, c in ((0, '101A38'), (.45, '2E3A66'), (.72, '8A5A78'), (.88, 'E59A6A'), (1, 'F6C98A')):
        g.add_color_stop_rgb(t, *D.hexc(c))
    ctx.rectangle(0, 0, BW, 1900); ctx.set_source(g); ctx.fill()
    D.glow(ctx, 300, 1780, 700, D.hexc('FFD7A0'), .35)

def roofs(ctx, seed=9, base=1800, lit=.35):
    rnd = random.Random(seed); x = 0
    while x < BW:
        w = rnd.uniform(110, 220); h = rnd.uniform(160, 380)
        D.rect(ctx, x, base-h, w, h+600, D.hexc(rnd.choice(['1C1C2C', '22223A', '18182A'])))
        for k in range(3):
            if rnd.random() < lit: D.rect(ctx, x+20+k*45, base-h+60, 26, 38, D.hexc('F3D08A'), .7)
        x += w

def tower_body(ctx, cx, top, s=1.0):
    ctx.save(); ctx.translate(cx, top); ctx.scale(s, s)
    D.rect(ctx, -170, 450, 340, 1400, D.hexc('6A5A50'))
    D.rect(ctx, -170, 450, 120, 1400, D.hexc('8A7060'), .5)       # dawn light on the left side
    for r in range(26):
        D.rect(ctx, -170, 470 + r*52, 340, 4, D.hexc('4A423C'), .7)
    D.rect(ctx, -200, 350, 400, 50, D.hexc('3A3430')); D.rect(ctx, -180, 400, 360, 60, D.hexc('2A2622'))
    for k in range(7):
        D.rrect(ctx, -150 + k*44, 410, 24, 40, 10); D.fill(ctx, D.hexc('2A2E3E'))
    D.poly(ctx, [(-190, 350), (0, 0), (190, 350)], D.hexc('2A2E3E'))
    D.rect(ctx, -4, -50, 8, 60, D.hexc('C9A86A'))
    ctx.restore()

def silhouette(ctx, x, y, s, col='0E0E16', hat=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.circle(ctx, 0, -150, 58, D.hexc(col)); D.rrect(ctx, -95, -90, 190, 360, 60); D.fill(ctx, D.hexc(col))
    D.rect(ctx, -6, 60, 10, 260, D.hexc('3A3A48'))                 # walking stick
    if hat:
        ctx.save(); ctx.scale(1, .35); D.circle(ctx, 0, -195/.35, 70, D.hexc(col)); ctx.restore()
        D.rrect(ctx, -55, -235, 110, 50, 25); D.fill(ctx, D.hexc(col))
    ctx.restore()

def galata_dawn(name, man=True):
    s, ctx = surf2(); dawn_sky(ctx)
    roofs(ctx, 4, 1700, .15)
    tower_body(ctx, 594, 300)
    D.rect(ctx, 0, 1850, BW, BH-1850, D.hexc('2A2622'))             # cobbled square
    rnd = random.Random(2)
    for k in range(60):
        D.rrect(ctx, rnd.uniform(0, BW), rnd.uniform(1870, BH), 60, 22, 10); D.fill(ctx, D.hexc('3A3430'), .7)
    D.glow(ctx, 594, 1900, 500, D.hexc('FFD7A0'), .18)
    if man:
        silhouette(ctx, 790, 1800, .75)
        D.glow(ctx, 790, 1700, 160, D.hexc('FFD7A0'), .15)
    save(s, name)

def riza(ctx, x, y, s, eyes='open', mouth='smile'):
    """Rıza Bey: old bookseller, white hair at the sides, white moustache and short beard, grey flat cap,
    small rectangular glasses, brown tweed coat over a green waistcoat."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    C._torso(ctx, D.hexc('6B4E36'), D.hexc('4E3826'))
    D.poly(ctx, [(-45, 10), (0, 120), (45, 10)], D.hexc('3E5A3A'))
    D.rect(ctx, -6, 30, 12, 6, D.hexc('E3B25A')); D.rect(ctx, -6, 60, 12, 6, D.hexc('E3B25A'))
    D.rect(ctx, -24, -30, 48, 50, D.hexc('C79A7E'))
    ctx.save(); ctx.translate(0, -95)
    D.circle(ctx, -64, 8, 12, D.hexc('C79A7E')); D.circle(ctx, 64, 8, 12, D.hexc('C79A7E'))
    ctx.save(); ctx.scale(1, 1.12); D.circle(ctx, 0, -5, 62, D.hexc('D8AE90')); ctx.restore()
    for sx in (-1, 1):                                               # white side hair
        ctx.move_to(sx*60, -30); ctx.curve_to(sx*74, -10, sx*74, 20, sx*62, 34); ctx.line_to(sx*54, 0); ctx.close_path()
        D.fill(ctx, D.hexc('ECE8E0'))
    # beard and moustache
    ctx.move_to(-50, 24); ctx.curve_to(-46, 80, 46, 80, 50, 24); ctx.curve_to(30, 54, -30, 54, -50, 24); ctx.close_path()
    D.fill(ctx, D.hexc('ECE8E0'))
    C._face(ctx, 0, eyes, 'flat' if mouth == 'flat' else 'none', None, D.hexc('DCD6CC'))
    ctx.move_to(-30, 30); ctx.curve_to(-14, 22, 14, 22, 30, 30); ctx.curve_to(14, 38, -14, 38, -30, 30); D.fill(ctx, D.hexc('F4F0E8'))
    if mouth == 'smile':
        ctx.set_source_rgb(*D.hexc('8A4A3A')); ctx.set_line_width(3.5)
        ctx.move_to(-10, 42); ctx.curve_to(-4, 47, 4, 47, 10, 42); ctx.stroke()
    # wrinkles
    ctx.set_source_rgba(*D.hexc('8A5A44'), .6); ctx.set_line_width(2.5)
    for sx in (-1, 1):
        ctx.move_to(sx*38, 10); ctx.line_to(sx*48, 14); ctx.stroke()
    ctx.move_to(-20, -36); ctx.line_to(20, -36); ctx.stroke()
    # rectangular glasses
    ctx.set_source_rgb(*D.hexc('C9A86A')); ctx.set_line_width(4)
    for sx in (-22, 22):
        ctx.rectangle(sx-16, -10, 32, 22); ctx.stroke()
    ctx.move_to(-6, -2); ctx.line_to(6, -2); ctx.stroke()
    # flat cap
    ctx.move_to(-68, -40); ctx.curve_to(-70, -110, 70, -110, 72, -40); ctx.close_path(); D.fill(ctx, D.hexc('5A5A60'))
    ctx.move_to(-20, -44); ctx.curve_to(30, -64, 80, -50, 96, -34); ctx.line_to(60, -34); ctx.close_path(); D.fill(ctx, D.hexc('48484E'))
    ctx.restore(); ctx.restore()

def riza_close(name, eyes='open', mouth='smile', mark=False):
    s, ctx = surf2(); dawn_sky(ctx); roofs(ctx, 7, 1500, .1)
    tower_body(ctx, 260, 200, .9)
    D.glow(ctx, 700, 1000, 700, D.hexc('FFD7A0'), .32)
    D.rect(ctx, 640-264, 1860, 528, BH-1860, D.hexc('6B4E36'))
    riza(ctx, 640, 1180, 1.65, eyes, mouth)
    save(s, name)

def emre_front(name):
    """Emre stepping in front of the camera (Deniz behind him), arm out, at dawn by the tower"""
    s, ctx = surf2(); dawn_sky(ctx); roofs(ctx, 3, 1600, .1)
    tower_body(ctx, 860, 300, .85)
    silhouette(ctx, 860, 1720, .55)
    C.emre(ctx, 470, 1250, 1.7, look=0.4, eyes='narrow', mouth='flat')
    ctx.save(); ctx.translate(470+220, 1250+170); ctx.rotate(-0.15)               # arm held out sideways
    D.rrect(ctx, -10, -40, 360, 90, 44); D.fill(ctx, D.hexc('B23A2E'))
    D.circle(ctx, 370, 5, 44, D.hexc('C8906E')); ctx.restore()
    save(s, name)

def envelope(name):
    """a yellowed envelope in Deniz's hands, 'Deniz'e' in the grandfather's ink handwriting, tied with brown string"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2A20'), D.hexc('16100C'))
    D.glow(ctx, 594, 1000, 800, D.hexc('FFD7A0'), .4)
    ctx.save(); ctx.translate(594, 1050); ctx.rotate(-0.06)
    D.rrect(ctx, -440, -300, 880, 600, 18); D.fill(ctx, D.hexc('E2C894'))
    D.poly(ctx, [(-440, -300), (0, 30), (440, -300)], D.hexc('D2B47C'))
    ctx.set_source_rgba(*D.hexc('A88650'), .5); ctx.set_line_width(4)
    ctx.move_to(-440, -300); ctx.line_to(0, 30); ctx.line_to(440, -300); ctx.stroke()
    for (x, y, r) in ((-300, 180, 40), (320, -120, 30), (200, 220, 24)):
        D.circle(ctx, x, y, r, D.hexc('B89060'), .25)                          # age stains
    D.rect(ctx, -440, -20, 880, 14, D.hexc('7A5030'))                          # string
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(130); ctx.set_source_rgb(*D.hexc('1E2A4A'))
    ctx.move_to(-220, 200); ctx.show_text("Deniz'e")
    ctx.set_line_width(5); ctx.move_to(-230, 230); ctx.curve_to(-60, 250, 120, 210, 260, 236); ctx.stroke()
    ctx.restore()
    D.hand(ctx, 120, 1300, 1.5, -0.2); D.hand(ctx, 1070, 1300, 1.5, math.pi+0.2)
    save(s, name)

def letter_open(name):
    """the open letter, ink lines, the first line underlined in gold, Deniz's hands holding it"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1E16'), D.hexc('100A08'))
    D.glow(ctx, 594, 1000, 850, D.hexc('FFE6B0'), .4)
    ctx.save(); ctx.translate(594, 1060); ctx.rotate(0.04)
    D.rrect(ctx, -420, -680, 840, 1360, 14); D.fill(ctx, D.hexc('EEDDB4'))
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(84); ctx.set_source_rgb(*D.hexc('1E2A4A'))
    ctx.move_to(-340, -540); ctx.show_text('Sevgili Deniz,')
    D.glow(ctx, -40, -420, 330, D.hexc('E3B25A'), .35)
    rnd = random.Random(5)
    ctx.set_line_width(5)
    for i in range(12):
        y = -420 + i*80
        x = -340; ctx.move_to(x, y)
        end = 300 if i else 320
        while x < end:
            x2 = x + rnd.uniform(30, 60)
            ctx.curve_to(x+10, y-14, x2-10, y+12, x2, y + rnd.uniform(-4, 4)); x = x2 + rnd.uniform(10, 24); ctx.move_to(x, y)
        ctx.set_source_rgba(*D.hexc('1E2A4A'), .95 if i == 0 else .55); ctx.stroke()
    D.rect(ctx, -340, -394, 640, 7, D.hexc('E3B25A'))
    ctx.restore()
    D.hand(ctx, 110, 1700, 1.4, -0.3); D.hand(ctx, 1080, 1700, 1.4, math.pi+0.3)
    save(s, name)

if __name__ == '__main__':
    galata_dawn('galata_dawn.png', man=False); galata_dawn('galata_man.png', man=True)
    riza_close('riza.png'); riza_close('riza_bekci.png', 'narrow', 'flat', mark=True)
    emre_front('emre_front.png'); envelope('envelope.png'); letter_open('letter_open.png')
    print('done')
