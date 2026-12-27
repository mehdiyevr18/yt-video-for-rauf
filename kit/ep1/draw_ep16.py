"""New scenes for episode 16 (the cistern wall slides open onto narrow stairs, clean steps, a figure wading behind them)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import draw as D
import draw_eps as DE
import draw_ep15 as E15
sys.path.insert(0, '/home/claude/ep2')
import draw_ep2 as E2

surf2 = DE.surf2
BW, BH = D.BW, D.BH
save = DE.save
STONE, STONE_L, STONE_D, WATER = E15.STONE, E15.STONE_L, E15.STONE_D, E15.WATER
GOLD = D.hexc('E8C060')

def blocks(ctx, x0, y0, w, h, seed):
    """a wall of cut stone blocks"""
    rnd = random.Random(seed)
    D.rect(ctx, x0, y0, w, h, STONE)
    bh = 110
    for j, y in enumerate(range(int(y0), int(y0+h), bh)):
        off = (j % 2)*90
        x = x0 - off
        while x < x0 + w:
            bw = rnd.uniform(150, 230)
            D.rect(ctx, max(x, x0)+4, y+4, min(bw, x0+w-max(x, x0))-8, bh-8, STONE_L if rnd.random() < .3 else STONE, rnd.uniform(.5, 1))
            x += bw
    ctx.set_source_rgba(0, 0, 0, .35); ctx.set_line_width(3)

def wall_open(name):
    s, ctx = surf2()
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0B0E12'), D.hexc('06080A'))
    blocks(ctx, 0, 0, BW, 1680, 16)
    # dark side shading
    D.rect(ctx, 0, 0, 160, 1680, STONE_D, .7); D.rect(ctx, BW-160, 0, 160, 1680, STONE_D, .7)
    # the opening: a tall narrow doorway, the slid block pushed to the right
    ox, ow, oy, oh = 420, 360, 380, 1300
    D.rect(ctx, ox+ow+10, oy, ow, oh, STONE_L, .95)            # slid slab
    D.rect(ctx, ox+ow+10, oy, 40, oh, STONE_D, .9)
    D.rect(ctx, ox, oy, ow, oh, D.hexc('050608'))              # doorway
    # warm light spilling from deep below
    D.glow(ctx, ox+ow/2, oy+oh-80, 420, GOLD, .55)
    # narrow stairs going down into the doorway
    for k in range(9):
        t = k/9
        y = oy + oh - 40 - k*95
        w = ow*(0.95 - t*0.55)
        D.rect(ctx, ox+ow/2-w/2, y, w, 26, D.hexc('7A6A52'), .95 - t*.7)
        D.rect(ctx, ox+ow/2-w/2, y+26, w, 50, D.hexc('2A241C'), .95 - t*.7)
    # dust falling from the top of the opening
    rnd = random.Random(5)
    for _ in range(120):
        D.circle(ctx, rnd.uniform(ox-40, ox+ow*2+40), rnd.uniform(oy-40, oy+700), rnd.uniform(2, 6), D.hexc('D8C8A8'), rnd.uniform(.2, .6))
    # the mark carved above the doorway, glowing
    D.glow(ctx, ox+ow/2, oy-150, 200, GOLD, .5)
    E2.symbol(ctx, ox+ow/2, oy-150, 110, D.hexc('E8C060'), .9, 12)
    # water at the base
    D.vgrad(ctx, 0, 1680, BW, BH-1680, D.hexc('163A52'), WATER)
    for i in range(7):
        ctx.set_source_rgba(.8, .95, 1, .22); ctx.set_line_width(5)
        ctx.move_to(40+i*165, 1730+(i % 3)*50); ctx.line_to(170+i*165, 1730+(i % 3)*50); ctx.stroke()
    # Deniz from behind at the left, lifting her flashlight
    ctx.save(); ctx.translate(200, 2050)
    ctx.move_to(-150, 0); ctx.curve_to(-160, -220, -120, -400, 0, -410); ctx.curve_to(120, -400, 160, -220, 150, 0); ctx.close_path(); D.fill(ctx, D.COAT)
    D.circle(ctx, 0, -500, 100, D.HAIR)
    D.poly(ctx, [(-95, -400), (95, -400), (80, -350), (-80, -350)], D.SCARF)
    ctx.restore()
    ctx.move_to(330, 1640); ctx.line_to(ox+40, oy+300); ctx.line_to(ox+ow-20, oy+600); ctx.close_path()
    g = cairo.LinearGradient(330, 1640, ox+ow/2, oy+400); g.add_color_stop_rgba(0, 1, .95, .8, .35); g.add_color_stop_rgba(1, 1, .95, .8, 0)
    ctx.set_source(g); ctx.fill()
    save(s, name)

def steps_clean(name):
    """looking down narrow steps: flashlight circle shows clean steps, dusty walls either side"""
    s, ctx = surf2()
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('0A0C10'), D.hexc('050608'))
    blocks(ctx, 0, 0, 300, BH, 3); blocks(ctx, BW-300, 0, 300, BH, 4)
    D.rect(ctx, 0, 0, 300, BH, D.hexc('000000'), .45); D.rect(ctx, BW-300, 0, 300, BH, D.hexc('000000'), .45)
    # thick dust and cobwebs on the walls
    rnd = random.Random(9)
    for _ in range(400):
        x = rnd.choice([rnd.uniform(0, 300), rnd.uniform(BW-300, BW)])
        D.circle(ctx, x, rnd.uniform(0, BH), rnd.uniform(3, 10), D.hexc('9A9080'), rnd.uniform(.15, .4))
    ctx.set_source_rgba(.85, .85, .8, .35); ctx.set_line_width(2)
    for cx, cy in ((300, 0), (BW-300, 0)):
        for a in range(6):
            ang = math.pi/2*(a/5) + (0 if cx == 300 else math.pi/2)
            ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(ang)*260*(1 if cx == 300 else -1)*(1 if cx == 300 else -1), cy + math.sin(ang)*260); ctx.stroke()
    # steps receding downward (top of frame = deeper)
    for k in range(12):
        t = k/12
        y = BH - 120 - k*150*(1-t*0.45)
        w = (BW-600)*(1-t*0.5)
        x = BW/2 - w/2
        D.rect(ctx, x, y, w, 40, D.hexc('8C7C62'), 1-t*.8)
        D.rect(ctx, x, y+40, w, 90*(1-t*.5), D.hexc('3A3226'), 1-t*.8)
        # a few dust lumps only at the very edges of each step
        for _ in range(4):
            D.circle(ctx, x+rnd.uniform(0, 30), y+rnd.uniform(5, 35), rnd.uniform(4, 9), D.hexc('A89C86'), .5*(1-t))
            D.circle(ctx, x+w-rnd.uniform(0, 30), y+rnd.uniform(5, 35), rnd.uniform(4, 9), D.hexc('A89C86'), .5*(1-t))
    # flashlight pool on the clean middle
    D.glow(ctx, BW/2, 1300, 560, D.hexc('FFF0C8'), .5)
    # a fresh wet footprint on a step, shining
    for (fx, fy, r) in ((BW/2-70, 1460, 0.15), (BW/2+60, 1160, -0.1)):
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(r)
        ctx.move_to(-30, -40); ctx.curve_to(-34, -80, 34, -80, 30, -40); ctx.curve_to(36, 0, 22, 30, 18, 50)
        ctx.line_to(-18, 50); ctx.curve_to(-22, 30, -36, 0, -30, -40); ctx.close_path(); D.fill(ctx, D.hexc('22405A'), .7)
        ctx.move_to(-22, 62); ctx.line_to(22, 62); ctx.curve_to(26, 110, -26, 110, -22, 62); ctx.close_path(); D.fill(ctx, D.hexc('22405A'), .7)
        ctx.restore()
    save(s, name)

def cistern_figure(name):
    """the cistern behind them: a tall hatted figure wading towards them through the water, lit only at the edges"""
    s, ctx = surf2(); E15.cistern_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .35)
    # one flashlight beam from the bottom left catching the figure
    ctx.move_to(120, BH); ctx.line_to(380, 600); ctx.line_to(900, 650); ctx.close_path()
    g = cairo.LinearGradient(120, BH, 600, 650); g.add_color_stop_rgba(0, 1, .95, .8, .38); g.add_color_stop_rgba(1, 1, .95, .8, .05)
    ctx.set_source(g); ctx.fill()
    E15.column(ctx, 130, 300, 1500, 220, .8)
    E15.column(ctx, 1080, 340, 1500, 200, .7)
    # the figure: long coat, wide-brim hat, no face
    ctx.save(); ctx.translate(620, 1330); ctx.scale(1.25, 1.25)
    coat = D.hexc('0C0E14'); edge = D.hexc('3A4258')
    ctx.move_to(-120, 0); ctx.curve_to(-130, -250, -100, -470, 0, -480); ctx.curve_to(100, -470, 130, -250, 120, 0); ctx.close_path(); D.fill(ctx, coat)
    ctx.move_to(-120, 0); ctx.curve_to(-130, -250, -100, -470, 0, -480); ctx.set_source_rgba(*edge, .9); ctx.set_line_width(8); ctx.stroke()
    D.circle(ctx, 0, -540, 62, coat)
    ctx.save(); ctx.translate(0, -585); ctx.scale(1, .22); D.circle(ctx, 0, 0, 150, coat); ctx.restore()
    D.rect(ctx, -70, -680, 140, 100, coat)
    ctx.set_source_rgba(*edge, .9); ctx.set_line_width(6); ctx.save(); ctx.translate(0, -585); ctx.scale(1, .22); ctx.arc(0, 0, 150, math.pi, 2*math.pi); ctx.restore(); ctx.stroke()
    ctx.restore()
    # water up to his knees, with ripples spreading from him
    D.vgrad(ctx, 0, 1330, BW, BH-1330, D.hexc('163A52'), WATER)
    for r in (120, 220, 340, 470):
        ctx.save(); ctx.translate(620, 1345); ctx.scale(1, .16)
        ctx.set_source_rgba(.8, .95, 1, .45 - r/1400); ctx.set_line_width(28); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore(); ctx.stroke()
    # Deniz's shoulder and scarf in the foreground, bottom right
    ctx.save(); ctx.translate(1000, 2150)
    ctx.move_to(-260, 0); ctx.curve_to(-260, -250, -160, -380, 0, -390); ctx.curve_to(160, -380, 260, -250, 260, 0); ctx.close_path(); D.fill(ctx, D.COAT)
    D.circle(ctx, -10, -480, 125, D.HAIR)
    D.poly(ctx, [(-130, -390), (110, -390), (95, -330), (-115, -330)], D.SCARF)
    ctx.restore()
    save(s, name)

if __name__ == '__main__':
    wall_open('wall_open.png'); steps_clean('steps_clean.png'); cistern_figure('cistern_figure.png')
    print('done')
