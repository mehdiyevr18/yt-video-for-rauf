"""Shared characters for Sonsuz Hikâye: Emre, Leyla, Kuzgun (Deniz is draw.deniz)."""
import math
import draw as D

def _face(ctx, ex, eyes, mouth, skin, brow_col):
    if eyes == "closed":
        ctx.set_source_rgb(*D.hexc('2A1B12')); ctx.set_line_width(4)
        for sx in (-22, 22):
            ctx.move_to(sx-9+ex, 0); ctx.curve_to(sx-4+ex, 5, sx+4+ex, 5, sx+9+ex, 0); ctx.stroke()
    elif eyes == "wide":
        for sx in (-22, 22):
            D.circle(ctx, sx+ex, 0, 11, D.CREAM); D.circle(ctx, sx+ex, 1, 6, D.hexc('2A1B12')); D.circle(ctx, sx+2+ex, -2, 2, D.CREAM)
    elif eyes == "narrow":
        ctx.set_source_rgb(*D.hexc('2A1B12')); ctx.set_line_width(5)
        for sx in (-22, 22):
            ctx.move_to(sx-10+ex, 1); ctx.line_to(sx+10+ex, -1); ctx.stroke()
    else:
        for sx in (-22, 22):
            D.circle(ctx, sx+ex, 0, 6.5, D.hexc('2A1B12')); D.circle(ctx, sx+2+ex, -2, 2, D.CREAM)
    ctx.set_source_rgb(*brow_col); ctx.set_line_width(5)
    by = -10 if eyes == "wide" else (4 if eyes == "narrow" else 0)
    ctx.move_to(-34+ex, -18+by); ctx.line_to(-12+ex, -21+by*1.4); ctx.stroke()
    ctx.move_to(12+ex, -21+by*1.4); ctx.line_to(34+ex, -18+by); ctx.stroke()
    ctx.set_source_rgb(*D.hexc('8A4A3A')); ctx.set_line_width(3.5)
    if mouth == "o":
        ctx.save(); ctx.translate(ex, 40); ctx.scale(1, 1.3); D.circle(ctx, 0, 0, 7, D.hexc('5A2A22')); ctx.restore()
    elif mouth == "flat":
        ctx.move_to(-9+ex, 38); ctx.line_to(9+ex, 38); ctx.stroke()
    elif mouth == "grin":
        ctx.move_to(-16+ex, 32); ctx.curve_to(-8+ex, 46, 8+ex, 46, 16+ex, 32); ctx.close_path(); D.fill(ctx, D.hexc('5A2A22'))
        D.rect(ctx, -11+ex, 33, 22, 5, D.CREAM)
    else:
        ctx.move_to(-10+ex, 36); ctx.curve_to(-4+ex, 40, 4+ex, 40, 10+ex, 36); ctx.stroke()

def _torso(ctx, coat, collar=None):
    ctx.move_to(-130, 40); ctx.curve_to(-140, 140, -150, 260, -160, 420)
    ctx.line_to(160, 420); ctx.curve_to(150, 260, 140, 140, 130, 40)
    ctx.curve_to(70, 0, -70, 0, -130, 40); ctx.close_path(); D.fill(ctx, coat)
    if collar:
        D.poly(ctx, [(-60, 12), (0, 90), (60, 12), (30, 8), (0, 50), (-30, 8)], collar)

def emre(ctx, x, y, s, look=0.0, eyes="open", mouth="smile"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _torso(ctx, D.hexc('B23A2E'), D.hexc('7E2219'))
    D.rect(ctx, -6, 40, 12, 360, D.hexc('7E2219'))                    # zip
    D.poly(ctx, [(-40, 10), (0, 60), (40, 10)], D.hexc('2B2F38'))      # dark t-shirt
    D.rect(ctx, -24, -30, 48, 50, D.hexc('B98466'))
    ctx.save(); ctx.translate(look*14, -95)
    D.circle(ctx, -66, 8, 12, D.hexc('B98466')); D.circle(ctx, 66, 8, 12, D.hexc('B98466'))
    ctx.save(); ctx.scale(1, 1.12); D.circle(ctx, 0, -5, 64, D.hexc('C8906E')); ctx.restore()
    for (hx, hy, r) in ((-52, -50, 24), (-30, -68, 26), (-2, -76, 27), (27, -70, 26), (52, -52, 23), (-62, -28, 16), (64, -26, 15), (-14, -52, 18), (16, -54, 18)):
        D.circle(ctx, hx, hy, r, D.hexc('2A1A10'))                      # curly hair over the forehead
    _face(ctx, look*10, eyes, mouth, None, D.hexc('2A1A10'))
    ctx.restore(); ctx.restore()

def leyla(ctx, x, y, s, look=0.0, eyes="open", mouth="smile"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _torso(ctx, D.hexc('5B4A7A'), D.hexc('423561'))
    ctx.set_source_rgb(*D.hexc('6B4226')); ctx.set_line_width(14)          # bag strap
    ctx.move_to(-110, 30); ctx.line_to(120, 380); ctx.stroke()
    D.rect(ctx, -24, -30, 48, 50, D.hexc('D9A88A'))
    ctx.save(); ctx.translate(look*14, -95)
    # long hair back
    ctx.move_to(-80, -20); ctx.curve_to(-95, -125, 95, -125, 80, -20)
    ctx.line_to(92, 140); ctx.curve_to(40, 150, -40, 150, -92, 140); ctx.close_path(); D.fill(ctx, D.hexc('6A3B22'))
    ctx.save(); ctx.scale(1, 1.15); D.circle(ctx, 0, -5, 60, D.hexc('E8BE9C')); ctx.restore()
    ctx.move_to(-66, -10); ctx.curve_to(-50, -100, 50, -100, 66, -10)
    ctx.curve_to(20, -60, -20, -60, -66, -10); ctx.close_path(); D.fill(ctx, D.hexc('6A3B22'))
    _face(ctx, look*10, eyes, mouth, None, D.hexc('5A3020'))
    ctx.set_source_rgb(*D.hexc('20160F')); ctx.set_line_width(4)       # round glasses
    ex = look*10
    for sx in (-22, 22):
        ctx.arc(sx+ex, 0, 18, 0, 2*math.pi); ctx.stroke()
    ctx.move_to(-4+ex, 0); ctx.line_to(4+ex, 0); ctx.stroke()
    ctx.restore(); ctx.restore()

def kuzgun(ctx, x, y, s, ring=True, face_light=0.0):
    """Kuzgun: tall, long black coat, wide-brim hat, face in shadow (face_light 0..1 shows a jaw)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    coat = D.hexc('0C0E14'); edge = D.hexc('1C2030')
    ctx.move_to(-150, 60); ctx.curve_to(-170, 400, -190, 700, -210, 1000)
    ctx.line_to(210, 1000); ctx.curve_to(190, 700, 170, 400, 150, 60)
    ctx.curve_to(80, 10, -80, 10, -150, 60); ctx.close_path(); D.fill(ctx, coat)
    ctx.set_source_rgb(*edge); ctx.set_line_width(4)
    ctx.move_to(0, 70); ctx.line_to(-10, 1000); ctx.stroke()
    D.poly(ctx, [(-70, 30), (0, 150), (70, 30), (40, 20), (0, 90), (-40, 20)], edge)   # lapels
    D.rect(ctx, -26, -20, 52, 50, D.hexc('151820'))
    ctx.save(); ctx.scale(1, 1.15); D.circle(ctx, 0, -80, 64, D.hexc('151820')); ctx.restore()
    if face_light > 0:
        ctx.move_to(-50, -60); ctx.curve_to(-40, -10, 40, -10, 50, -60); ctx.line_to(50, -40); ctx.curve_to(30, 0, -30, 0, -50, -40)
        ctx.close_path(); D.fill(ctx, D.hexc('B08A70'), face_light)
        ctx.set_source_rgba(*D.hexc('3A1E18'), face_light); ctx.set_line_width(3)
        ctx.move_to(-14, -30); ctx.curve_to(-4, -26, 4, -26, 14, -30); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.22); D.circle(ctx, 0, -150/0.22, 150, coat); ctx.restore()   # hat brim
    D.poly(ctx, [(-80, -150), (-66, -260), (66, -260), (80, -150)], coat)
    D.rect(ctx, -80, -175, 160, 20, D.hexc('2A2E3E'))
    # arm with ring
    ctx.save(); ctx.translate(150, 300); ctx.rotate(-0.25)
    D.rrect(ctx, -40, 0, 80, 330, 36); D.fill(ctx, coat)
    D.circle(ctx, 0, 345, 34, D.hexc('B08A70'))
    if ring:
        D.rect(ctx, -22, 330, 44, 12, D.hexc('D8DDE6')); D.circle(ctx, 0, 336, 9, D.hexc('F4F6FA'))
    ctx.restore()
    ctx.restore()
