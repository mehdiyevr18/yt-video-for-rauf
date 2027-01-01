"""New scenes for episode 21 (the letter's first line, Rıza Bey handing over the missing half, the two halves
side by side, joined with a new gold route going deeper from the cistern, a small door drawn at the route's end,
Leyla secretly photographing the map)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import draw_ep20 as E20
import chars as C

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save
INK = D.hexc('1E2A4A')

def _serif(ctx, t, x, y, size, col=INK, a=1.0):
    ctx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size); ctx.set_source_rgba(*col, a); ctx.move_to(x, y); ctx.show_text(t)

def letter_line(name):
    """the letter close: its first line readable, underlined in gold: 'Deniz, haritanın yarısını / bilerek sakladım.'"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1E16'), D.hexc('100A08'))
    D.glow(ctx, 594, 900, 850, D.hexc('FFE6B0'), .45)
    ctx.save(); ctx.translate(594, 1000); ctx.rotate(0.03)
    D.rrect(ctx, -500, -700, 1000, 1400, 14); D.fill(ctx, D.hexc('EEDDB4'))
    for (x, y, r) in ((-380, 500, 50), (360, -520, 40), (260, 420, 30)):
        D.circle(ctx, x, y, r, D.hexc('B89060'), .2)
    D.glow(ctx, 0, -330, 420, D.hexc('E3B25A'), .3)
    _serif(ctx, 'Deniz,', -420, -520, 92)
    _serif(ctx, 'haritanın yarısını', -420, -370, 92)
    _serif(ctx, 'bilerek sakladım.', -420, -230, 92)
    D.rect(ctx, -420, -200, 800, 8, D.hexc('E3B25A'))
    rnd = random.Random(8); ctx.set_line_width(5)
    for i in range(8):
        y = -60 + i*85; x = -420; ctx.move_to(x, y)
        while x < 380:
            x2 = x + rnd.uniform(30, 60)
            ctx.curve_to(x+10, y-14, x2-10, y+12, x2, y + rnd.uniform(-4, 4)); x = x2 + rnd.uniform(10, 24); ctx.move_to(x, y)
        ctx.set_source_rgba(*INK, .35); ctx.stroke()
    ctx.restore()
    D.hand(ctx, 60, 1750, 1.4, -0.3); D.hand(ctx, 1130, 1750, 1.4, math.pi+0.3)
    save(s, name)

def _half(ctx, cx, cy, w, h, side, seed=11, route=False):
    """one half of the map (side 'L' keeps the left part, 'R' the right part) with a jagged torn inner edge"""
    rnd = random.Random(3)
    tear = []; y = -h/2 - 10
    while y < h/2 + 10:
        tear.append((rnd.uniform(-22, 22) + 18*math.sin(y/90), y)); y += rnd.uniform(18, 36)
    ctx.save(); ctx.translate(cx, cy)
    ctx.save()
    if side == 'L':
        pts = [(-w, -h), (tear[0][0], -h)] + tear + [(tear[-1][0], h), (-w, h)]
    else:
        pts = [(w, -h), (tear[0][0], -h)] + tear + [(tear[-1][0], h), (w, h)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.clip()
    D.mapdraw(ctx, 0 if side == 'L' else 0, 0, w, h, seed=seed if side == 'L' else seed + 7)
    if side == 'R':
        D.rect(ctx, -w/2, -h/2, w, h, D.hexc('B89060'), .12)       # the other half is a little yellower
    ctx.restore()
    ctx.set_source_rgba(*D.hexc('F2E2B8'), .95); ctx.set_line_width(5)
    ctx.move_to(*tear[0])
    for p in tear[1:]: ctx.line_to(*p)
    ctx.stroke()
    ctx.restore()
    return tear

def riza_half(name):
    """Rıza Bey at dawn holding out a folded, yellowed half-map towards the camera"""
    s, ctx = surf2(); E20.dawn_sky(ctx); E20.roofs(ctx, 7, 1500, .1)
    E20.tower_body(ctx, 260, 200, .9)
    D.glow(ctx, 700, 1000, 700, D.hexc('FFD7A0'), .32)
    D.rect(ctx, 640-264, 1860, 528, BH-1860, D.hexc('6B4E36'))
    E20.riza(ctx, 700, 1120, 1.5, 'open', 'flat')
    # held-out folded map in front, lower left
    ctx.save(); ctx.translate(470, 1640); ctx.rotate(-0.12)
    D.glow(ctx, 0, 0, 380, D.hexc('FFE6B0'), .35)
    D.rrect(ctx, -300, -200, 600, 400, 10); D.fill(ctx, D.hexc('D8BE86'))
    D.rect(ctx, -2, -200, 4, 400, D.hexc('A88650'), .7)                      # fold line
    ctx.set_source_rgba(*D.hexc('4A2E18'), .55); ctx.set_line_width(3)
    rnd = random.Random(4)
    for i in range(9):
        x = rnd.uniform(-260, 220); y = rnd.uniform(-160, 140)
        ctx.rectangle(x, y, 40, 30); ctx.stroke()
    ctx.set_dash([10, 12]); ctx.set_line_width(5); ctx.set_source_rgba(*D.hexc('7A3B1E'), .9)
    ctx.move_to(-280, 20); ctx.curve_to(-120, -60, 60, 80, 240, 10); ctx.stroke(); ctx.set_dash([])
    # torn left edge
    ctx.set_source_rgba(*D.hexc('F2E2B8'), .95); ctx.set_line_width(6)
    ctx.move_to(-300, -200)
    for k in range(14): ctx.line_to(-300 + rnd.uniform(-14, 14), -200 + k*30)
    ctx.stroke()
    ctx.restore()
    D.hand(ctx, 830, 1660, 1.3, math.pi+0.15)
    save(s, name)

def table_bg(ctx):
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('3A2A20'), D.hexc('18100C'))
    for k in range(9):                                                        # wooden bench planks
        D.rect(ctx, 0, 120 + k*230, BW, 8, D.hexc('20160F'), .8)
    D.glow(ctx, 594, 1056, 900, D.hexc('FFD7A0'), .4)

def halves(name):
    """the two halves side by side on a wooden bench, a gap between the torn edges; Leyla's purple sleeves"""
    s, ctx = surf2(); table_bg(ctx)
    _half(ctx, 330, 1056, 1000, 1400, 'L')
    _half(ctx, 830, 1056, 1000, 1400, 'R')
    # purple sleeves / hands pushing them together
    for (x, ang) in ((40, 0.0), (1150, math.pi)):
        ctx.save(); ctx.translate(x, 1700); ctx.rotate(ang)
        D.rrect(ctx, -120, -50, 180, 100, 40); D.fill(ctx, D.hexc('5B4A7A'))
        ctx.save(); ctx.scale(1.2, 1); D.circle(ctx, 80, 0, 38, D.hexc('E8BE9C')); ctx.restore()
        ctx.restore()
    save(s, name)

def map_joined(name, door=False):
    """the two halves joined (seam visible); a glowing gold route runs from the cistern's red circle deeper down
    to a new sign; with door=True, a close view of the route's end: a small arched door with the Mühür mark"""
    s, ctx = surf2(); table_bg(ctx)
    cx, cy = 594, 1056
    _half(ctx, cx, cy, 1040, 1500, 'L')
    _half(ctx, cx, cy, 1040, 1500, 'R')
    # route: starts at the red circle (0, h*0.22) of the left map, goes across the seam and downward
    h = 1500
    x0, y0 = cx, cy + h*0.22
    pts = [(x0, y0), (x0+160, y0+80), (x0+60, y0+200), (x0+260, y0+300), (x0+200, y0+420)]
    for width, alpha in ((40, .18), (22, .35), (9, 1.0)):
        ctx.set_source_rgba(*D.hexc('F3C64E'), alpha); ctx.set_line_width(width)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(*pts[0])
        for i in range(1, len(pts)):
            px, py = pts[i-1]; qx, qy = pts[i]
            ctx.curve_to(px + (qx-px)*.5, py, px + (qx-px)*.5, qy, qx, qy)
        ctx.stroke()
    D.glow(ctx, pts[-1][0], pts[-1][1], 180, D.hexc('FFD86A'), .5)
    ex, ey = pts[-1]
    # small arched door at the end
    ctx.save(); ctx.translate(ex, ey)
    ctx.move_to(-34, 40); ctx.line_to(-34, -10); ctx.curve_to(-34, -56, 34, -56, 34, -10); ctx.line_to(34, 40); ctx.close_path()
    ctx.set_source_rgba(*D.hexc('4A2E18'), 1); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    save(s, name)
    if door:
        s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('2A1E14'), D.hexc('120C08'))
        D.glow(ctx, 594, 1056, 900, D.hexc('FFE6B0'), .35)
        D.rrect(ctx, 60, 200, BW-120, BH-400, 20); D.fill(ctx, D.PAPER)
        for _ in range(14):
            rnd = random.Random(_)
            D.circle(ctx, rnd.uniform(100, BW-100), rnd.uniform(260, BH-260), rnd.uniform(40, 110), D.hexc('C9A86A'), .15)
        # gold route arriving from the top
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for width, alpha in ((70, .18), (38, .35), (16, 1.0)):
            ctx.set_source_rgba(*D.hexc('F3C64E'), alpha); ctx.set_line_width(width)
            ctx.move_to(300, 200); ctx.curve_to(300, 500, 700, 450, 594, 820); ctx.stroke()
        D.glow(ctx, 594, 1150, 520, D.hexc('FFD86A'), .45)
        # the drawn door (ink), big
        ctx.save(); ctx.translate(594, 1200)
        ctx.move_to(-230, 380); ctx.line_to(-230, -60); ctx.curve_to(-230, -380, 230, -380, 230, -60); ctx.line_to(230, 380); ctx.close_path()
        ctx.set_source_rgba(*D.hexc('4A2E18'), .95); ctx.set_line_width(14); ctx.stroke()
        for k in range(1, 5):                                                  # stone blocks around arch
            ctx.set_line_width(5)
            ang = math.pi + k*math.pi/5
            ctx.move_to(230*math.cos(ang), -60 + 320*math.sin(ang)); ctx.line_to(300*math.cos(ang), -60 + 390*math.sin(ang)); ctx.stroke()
        ctx.set_line_width(6); ctx.move_to(0, -320); ctx.line_to(0, 380); ctx.stroke()
        # Mühür mark on the door (circle, cross, one diagonal) in red ink
        ctx.set_source_rgba(*D.hexc('A8261B'), .95); ctx.set_line_width(12)
        ctx.arc(0, 40, 110, 0, 2*math.pi); ctx.stroke()
        ctx.move_to(-150, 40); ctx.line_to(150, 40); ctx.move_to(0, -110); ctx.line_to(0, 190); ctx.stroke()
        ctx.move_to(-75, -35); ctx.line_to(75, 115); ctx.stroke()
        ctx.restore()
        save(s, 'map_door.png')

def leyla_photo(name):
    """dawn by the tower: Leyla half-turned, secretly holding her phone low over the map, screen glowing, eyes sideways"""
    s, ctx = surf2(); E20.dawn_sky(ctx); E20.roofs(ctx, 5, 1550, .1)
    E20.tower_body(ctx, 930, 260, .8)
    D.glow(ctx, 594, 1300, 700, D.hexc('FFD7A0'), .2)
    C.leyla(ctx, 560, 1100, 1.55, look=0.6, eyes='narrow', mouth='flat')
    D.rect(ctx, 0, 1880, BW, BH-1880, D.hexc('1A1612'))
    # map on a bench, bottom
    D.mapdraw(ctx, 594, 1960, 900, 380, seed=11)
    # phone held low, screen facing the map, back to camera + small camera lens, screen glow below
    ctx.save(); ctx.translate(820, 1640); ctx.rotate(0.18)
    D.glow(ctx, 0, 160, 260, D.hexc('CFE6FF'), .45)
    D.rrect(ctx, -90, -160, 180, 320, 26); D.fill(ctx, D.hexc('1A1C24'))
    D.circle(ctx, -50, -120, 16, D.hexc('3A4A6A')); D.circle(ctx, -50, -120, 7, D.hexc('0A0C12'))
    ctx.restore()
    ctx.save(); ctx.translate(820, 1800); ctx.scale(1.2, 1); D.circle(ctx, 0, 0, 40, D.hexc('E8BE9C')); ctx.restore()
    D.rrect(ctx, 760, 1790, 200, 90, 40); D.fill(ctx, D.hexc('5B4A7A'))
    save(s, name)

if __name__ == '__main__':
    letter_line('letter_line.png'); riza_half('riza_half.png'); halves('halves.png')
    map_joined('map_joined.png', door=True); leyla_photo('leyla_photo.png')
    print('done')
