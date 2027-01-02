"""New scenes for episode 22 (Leyla slipping out of Rıza Bey's dark shop at night, Deniz following along the alley,
Leyla whispering into her phone at a street corner under a lamp, Deniz feeling a breath behind her, Emre in the dark)."""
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

def lamp_post(ctx, x, top, bottom):
    D.rect(ctx, x-8, top, 16, bottom-top, D.hexc('14161E'))
    D.rrect(ctx, x-34, top-60, 68, 70, 10); D.fill(ctx, D.hexc('1A1C24'))
    D.glow(ctx, x, top-20, 420, D.hexc('FFD89A'), .55)
    D.circle(ctx, x, top-24, 22, D.hexc('FFE8B8'))

def phone_at_ear(ctx, x, y, s, side=1):
    """a dark phone held against the ear, the hand cupped around it, a faint blue screen edge"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.glow(ctx, side*10, 20, 90, D.hexc('9FC3FF'), .35)
    ctx.save(); ctx.rotate(side*0.25)
    D.rrect(ctx, -26, -60, 52, 120, 12); D.fill(ctx, D.hexc('15171F'))
    D.rect(ctx, -side*26, -50, 4, 100, D.hexc('9FC3FF'), .8)
    ctx.restore()
    ctx.save(); ctx.scale(1.1, 1.25); D.circle(ctx, side*14, 44, 30, D.hexc('D9A88A')); ctx.restore()
    D.rrect(ctx, side*14-40, 80, 80, 140, 34); D.fill(ctx, D.hexc('5B4A7A'))      # purple sleeve
    ctx.restore()

def leyla_call(name, far=False):
    """Leyla at a street corner under a lamp, phone to her ear, whispering; far=True: seen from behind a wall
    corner, Deniz's hand on the wall edge in the foreground"""
    s, ctx = surf2(); E18.alley_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .3)
    if not far:
        lamp_post(ctx, 250, 500, 2000)
        D.glow(ctx, 640, 1050, 650, D.hexc('FFD89A'), .28)
        C.leyla(ctx, 640, 1250, 1.75, look=-0.7, eyes='narrow', mouth='o')
        phone_at_ear(ctx, 640 - 0.7*14*1.75 - 110, 1250 - 95*1.75 + 10, 1.6, side=-1)
        D.rect(ctx, 0, 1980, BW, BH-1980, D.hexc('0C0C12'), .8)
    else:
        lamp_post(ctx, 760, 900, 1800)
        D.glow(ctx, 700, 1300, 380, D.hexc('FFD89A'), .25)
        C.leyla(ctx, 700, 1420, .75, look=-0.7, eyes='narrow', mouth='o')
        phone_at_ear(ctx, 700 - 0.7*14*.75 - 48, 1420 - 95*.75 + 4, .7, side=-1)
        # dark wall corner in the foreground (left), Deniz's fingers and green sleeve on its edge
        D.poly(ctx, [(0, 0), (380, 0), (340, BH), (0, BH)], D.hexc('07080C'))
        D.rect(ctx, 330, 0, 14, BH, D.hexc('1A1E2A'))
        for k, yy in enumerate((1120, 1165, 1210, 1255)):
            D.rrect(ctx, 300, yy, 90 - k*6, 34, 16); D.fill(ctx, D.hexc('E0B896'))
        D.rrect(ctx, 200, 1100, 150, 190, 50); D.fill(ctx, D.hexc('2F5A3E'))
        D.rect(ctx, 0, 0, BW, BH, D.hexc('0A1430'), .15)
    save(s, name)

def shop_door_night(name):
    """Rıza Bey's dark bookshop at night: the door opened a crack onto the blue street, Leyla's purple figure
    slipping out; a sleeping shape on a chair in the foreground"""
    s, ctx = surf2()
    D.vgrad(ctx, 0, 0, BW, BH, D.hexc('140E0A'), D.hexc('0A0705'))
    D.shelves(ctx, 0, 120, BW, 1300, seed=9)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('05060C'), .6)
    # door, opened, with the night street light falling in
    D.rect(ctx, 640, 380, 380, 1380, D.hexc('0C0806'))
    D.vgrad(ctx, 660, 400, 340, 1360, D.hexc('2A3E66'), D.hexc('16223C'))
    D.glow(ctx, 830, 700, 260, D.hexc('FFD89A'), .35)                     # street lamp outside
    D.poly(ctx, [(660, 1760), (1000, 1760), (1180, 2112), (420, 2112)], D.hexc('2A3E66'), .35)   # light on floor
    # Leyla slipping out (silhouette, purple coat, bag)
    ctx.save(); ctx.translate(840, 1200); ctx.scale(.9, .9)
    D.circle(ctx, 0, -250, 70, D.hexc('3A2A1E'))
    D.rrect(ctx, -110, -180, 220, 560, 70); D.fill(ctx, D.hexc('4A3C66'))
    D.rrect(ctx, 90, 60, 70, 90, 16); D.fill(ctx, D.hexc('6B4226'))
    D.rect(ctx, -70, 370, 50, 240, D.hexc('1A1620')); D.rect(ctx, 20, 370, 50, 240, D.hexc('1A1620'))
    ctx.restore()
    # open door leaf (left of the opening)
    D.poly(ctx, [(640, 380), (520, 330), (520, 1820), (640, 1760)], D.hexc('3A2416'))
    D.rect(ctx, 540, 1050, 16, 50, D.GOLD)
    # sleeping shape on a chair (Emre's red jacket, dim), foreground left
    D.rrect(ctx, 40, 1500, 420, 700, 120); D.fill(ctx, D.hexc('4A1A14'))
    D.circle(ctx, 250, 1480, 95, D.hexc('1A100A'))
    save(s, name)

def deniz_follow(name):
    """Deniz pressed against an alley wall at night, peering sideways, eyes wide"""
    s, ctx = surf2(); E18.alley_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .35)
    D.poly(ctx, [(BW, 0), (800, 200), (800, BH), (BW, BH)], D.hexc('0A0C12'))   # wall she hides behind (right)
    D.glow(ctx, 540, 1000, 500, D.hexc('FFD89A'), .16)
    D.deniz(ctx, 520, 1250, 1.6, look=0.8, eyes='wide', mouth='flat')
    D.rect(ctx, 796, 200, 10, BH-200, D.hexc('1E2433'))                          # lit wall edge
    D.rrect(ctx, 760, 1350, 90, 70, 30); D.fill(ctx, D.hexc('E0B896'))          # hand on the wall edge
    D.rect(ctx, 0, 0, BW, BH, D.hexc('0A1430'), .18)
    save(s, name)

def deniz_breath(name):
    """close: Deniz frozen, eyes wide, a tall dark shape right behind her shoulder, a faint breath cloud"""
    s, ctx = surf2(); E18.alley_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .45)
    # the shape behind (dark, slightly red at the shoulder)
    D.circle(ctx, 900, 640, 150, D.hexc('06060A'))
    D.rrect(ctx, 650, 760, 560, 1500, 160); D.fill(ctx, D.hexc('06060A'))
    D.rrect(ctx, 650, 900, 90, 400, 40); D.fill(ctx, D.hexc('3A1410'), .7)
    for k in range(4):
        D.circle(ctx, 770 - k*45, 760 + k*18, 26 + k*10, D.hexc('CFD8E8'), .16 - k*.03)   # breath cloud
    D.glow(ctx, 460, 1000, 480, D.hexc('FFD89A'), .2)
    D.deniz(ctx, 440, 1300, 1.9, look=0.3, eyes='wide', mouth='o')
    save(s, name)

def emre_dark(name):
    """Emre in the alley dark, lit from one side by the lamp, eyes narrow, jaw set"""
    s, ctx = surf2(); E18.alley_bg(ctx)
    D.rect(ctx, 0, 0, BW, BH, D.hexc('000000'), .4)
    D.glow(ctx, 300, 900, 520, D.hexc('FFD89A'), .35)
    C.emre(ctx, 594, 1260, 1.8, look=-0.3, eyes='narrow', mouth='flat')
    D.poly(ctx, [(594, 700), (1188, 600), (1188, 2112), (594, 2112)], D.hexc('000000'), .35)   # half face in shadow
    save(s, name)

if __name__ == '__main__':
    leyla_call('leyla_call.png'); leyla_call('leyla_call_far.png', far=True)
    shop_door_night('shop_door_night.png'); deniz_follow('deniz_follow.png')
    deniz_breath('deniz_breath.png'); emre_dark('emre_dark.png')
    print('done')
