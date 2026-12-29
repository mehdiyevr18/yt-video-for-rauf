"""New scenes for episode 18 (taxi hiding dark in a narrow alley, the black car passing, Emre grinning, a message from an unknown number)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import chars as C

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save

def alley_bg(ctx):
    """a narrow Balat alley at night, seen down its length"""
    DE.night_sky(ctx, 0, 900)
    rnd = random.Random(7)
    # left and right house walls converging to a vanishing point
    vx, vy = BW/2, 980
    D.poly(ctx, [(0, 0), (vx-140, 380), (vx-140, vy+220), (0, BH)], D.hexc('2A2230'))
    D.poly(ctx, [(BW, 0), (vx+140, 360), (vx+140, vy+220), (BW, BH)], D.hexc('22303A'))
    D.rect(ctx, vx-140, 380, 280, vy+220-380, D.hexc('151A26'))
    # windows on the walls (few lit)
    for side in (-1, 1):
        for r in range(5):
            for k in range(2):
                t = .15 + k*.32
                x = vx + side*(140 + (1-t)*(BW/2-140)) if False else (t*(vx-140) if side < 0 else BW - t*(BW-vx-140))
                y = 300 + r*300*(1-t*.4) + t*200
                w = 90*(1-t*.6); h = 150*(1-t*.5)
                lit = rnd.random() < .3
                D.rect(ctx, x - w/2, y, w, h, D.hexc('F3D08A') if lit else D.hexc('0E1220'), .85 if lit else .9)
    # cobbled road
    D.poly(ctx, [(0, BH), (vx-140, vy+220), (vx+140, vy+220), (BW, BH)], D.hexc('1A1A22'))
    for r in range(14):
        y = vy + 230 + r*r*6.5
        D.rect(ctx, 0, y, BW, 3, D.hexc('2A2A36'), .5)
    # a single weak street lamp far away
    D.glow(ctx, vx+100, 700, 160, D.hexc('FFD89A'), .45); D.circle(ctx, vx+100, 700, 12, D.hexc('FFE2B0'))
    return vx, vy

def alley_dark(name):
    s, ctx = surf2(); vx, vy = alley_bg(ctx)
    # the taxi parked in a doorway shadow, lights off, seen from behind
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .25)
    D.poly(ctx, [(0, 600), (380, 900), (380, 2100), (0, 2400)], D.hexc('050608'), .85)   # deep shadow of a doorway
    ctx.save(); ctx.translate(560, 1880); ctx.scale(1.5, 1.5)
    D.rrect(ctx, -240, -60, 480, 120, 40); D.fill(ctx, D.hexc('7A6420'))
    ctx.move_to(-150, -60); ctx.curve_to(-130, -150, 130, -150, 150, -60); ctx.close_path(); D.fill(ctx, D.hexc('7A6420'))
    ctx.move_to(-125, -64); ctx.curve_to(-110, -128, 110, -128, 125, -64); ctx.close_path(); D.fill(ctx, D.hexc('0E1420'))
    D.rrect(ctx, -40, -175, 80, 30, 8); D.fill(ctx, D.hexc('20160F'))
    for hx in (-185, 185): D.rrect(ctx, hx-26, -34, 52, 26, 8); D.fill(ctx, D.hexc('3A1010'))   # tail lights off
    D.circle(ctx, -140, 60, 48, D.hexc('020304')); D.circle(ctx, 140, 60, 48, D.hexc('020304'))
    ctx.restore()
    D.rect(ctx, 0, 0, BW, BH, D.hexc('0A1430'), .25)
    save(s, name)

def car_pass(name):
    """from inside the dark alley: the black car crossing the lit alley mouth, headlights blazing, motion blur"""
    s, ctx = surf2(); vx, vy = alley_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .3)
    # big glow sweeping across the far end
    D.glow(ctx, vx, vy+80, 520, D.hexc('FFF2CC'), .55)
    ctx.save(); ctx.translate(vx, vy+150)
    for k in range(6):   # blur trail to the left
        ctx.save(); ctx.translate(-60*k, 0); ctx.scale(.55, .55)
        D.rrect(ctx, -220, -60, 440, 120, 40); D.fill(ctx, D.hexc('07090E'), .9 - k*.15)
        ctx.restore()
    ctx.scale(.55, .55)
    ctx.move_to(-140, -60); ctx.curve_to(-120, -150, 120, -150, 140, -60); ctx.close_path(); D.fill(ctx, D.hexc('07090E'))
    ctx.move_to(-115, -64); ctx.curve_to(-100, -128, 100, -128, 115, -64); ctx.close_path(); D.fill(ctx, D.hexc('1A2436'))
    D.circle(ctx, -130, 60, 46, D.hexc('020304')); D.circle(ctx, 130, 60, 46, D.hexc('020304'))
    D.glow(ctx, 230, -10, 260, D.hexc('FFF4D6'), .8); D.circle(ctx, 225, -10, 26, (1, 1, 1))
    ctx.restore()
    # headlight beam sweeping across the alley walls
    ctx.move_to(vx+130, vy+140); ctx.line_to(BW, vy-200); ctx.line_to(BW, vy+520); ctx.close_path()
    g = cairo.LinearGradient(vx, 0, BW, 0); g.add_color_stop_rgba(0, 1, .96, .84, .45); g.add_color_stop_rgba(1, 1, .96, .84, 0)
    ctx.set_source(g); ctx.fill()
    rnd = random.Random(5)
    for _ in range(30):
        y = rnd.uniform(vy, vy+300); x = rnd.uniform(vx-400, vx+300)
        D.rect(ctx, x, y, rnd.uniform(80, 220), 4, (1, 1, 1), .18)
    # dark windscreen frame of the taxi (we are inside, lights off)
    ctx.rectangle(0, 0, BW, BH); ctx.rectangle(40, 260, BW-80, 1300); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    D.fill(ctx, D.hexc('0C0A08')); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    D.rect(ctx, 0, 1560, BW, 30, D.hexc('2E2620'))
    save(s, name)

def taxi_dark_inside(ctx):
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0B1428'), D.hexc('121A2E'))
    alley_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .35)
    D.rect(ctx, 0, 1300, BW, BH-1300, D.hexc('16120F'))
    D.rect(ctx, 0, 1300, BW, 30, D.hexc('2E2620'))
    ctx.rectangle(0, 0, BW, BH); ctx.rectangle(40, 260, BW-80, 1040); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    D.fill(ctx, D.hexc('16120F')); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    D.rect(ctx, 590, 200, 14, 90, D.hexc('0A0806'))
    D.rrect(ctx, 380, 270, 430, 170, 40); D.fill(ctx, D.hexc('0A0806'))
    D.rrect(ctx, 396, 284, 398, 142, 32); D.fill(ctx, D.hexc('1A2236'))   # mirror: empty street now

def emre_grin(name):
    s, ctx = surf2(); taxi_dark_inside(ctx)
    D.glow(ctx, 520, 1000, 520, D.hexc('FFE0A8'), .25)
    C.emre(ctx, 560, 1180, 1.6, look=0.4, eyes='open', mouth='grin')
    ctx.set_source_rgb(*D.hexc('0A0806')); ctx.set_line_width(46); ctx.arc(560, 1950, 300, math.pi*1.05, math.pi*1.95); ctx.stroke()
    save(s, name)

def phone_msg(name, buzz=False):
    """Emre's phone in the dark taxi: a message from an unknown number, preview starting with 'Deniz,'"""
    s, ctx = surf2(); D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0E0C0A'), D.hexc('070605'))
    D.glow(ctx, 594, 1056, 760, D.hexc('9FC3FF'), .4)
    ctx.save(); ctx.translate(594, 1056); ctx.rotate(-0.04)
    if buzz:
        ctx.set_source_rgba(.75, .85, 1, .55); ctx.set_line_width(10)
        for side in (-1, 1):
            for k in range(3):
                ctx.move_to(side*(340+k*45), -200-k*30); ctx.line_to(side*(340+k*45), 200+k*30); ctx.stroke()
    D.rrect(ctx, -300, -620, 600, 1240, 70); D.fill(ctx, D.hexc('111318'))
    D.rrect(ctx, -276, -596, 552, 1192, 54)
    g = cairo.LinearGradient(0, -596, 0, 596); g.add_color_stop_rgb(0, *D.hexc('1E2C4A')); g.add_color_stop_rgb(1, *D.hexc('0D1424'))
    ctx.set_source(g); ctx.fill()
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(120); ctx.set_source_rgba(.9, .93, 1, .95)
    t = '00:47'; e = ctx.text_extents(t); ctx.move_to(-e[2]/2-e[0], -360); ctx.show_text(t)
    # notification card
    D.rrect(ctx, -240, -180, 480, 330, 36); D.fill(ctx, D.hexc('E8ECF4'), .95)
    D.circle(ctx, -170, -100, 40, D.hexc('20242E'))
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(52); ctx.set_source_rgb(1, 1, 1)
    e = ctx.text_extents('?'); ctx.move_to(-170-e[2]/2-e[0], -100+e[3]/2); ctx.show_text('?')
    ctx.set_font_size(36); ctx.set_source_rgb(*D.hexc('1A1E28'))
    ctx.move_to(-110, -112); ctx.show_text('Bilinmeyen')
    ctx.move_to(-110, -68); ctx.show_text('Numara')
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(30); ctx.set_source_rgb(*D.hexc('6A7080'))
    ctx.move_to(130, -112); ctx.show_text('şimdi')
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64); ctx.set_source_rgb(*D.hexc('B23A2E'))
    ctx.move_to(-200, 30); ctx.show_text('Deniz,')
    # rest of the preview blurred out (dots/bars)
    for k, w in enumerate((380, 300)):
        D.rrect(ctx, -200, 70 + k*40, w, 18, 9); D.fill(ctx, D.hexc('9AA0AE'), .6)
    ctx.restore()
    save(s, name)

if __name__ == '__main__':
    alley_dark('alley_dark.png'); car_pass('car_pass.png'); emre_grin('emre_taxi_grin.png')
    phone_msg('phone_msg_buzz.png', True); phone_msg('phone_msg.png', False)
    print('done')
