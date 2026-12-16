N = 11
TITLE = 'Boş Raf'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08', 'L09']
HOOK_TEXT = 'GÜNLÜK YOK!'
NEXT_TEXT = 'BÖLÜM 12 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L06': 0.4, 'L09': 1.2}
FAST_FROM = 'L06'
RAIN_BASE = 0.05
RAIN = []
CAP_LOW = ['L04', 'L07', 'L08']
GOLD = ['haritayı', 'günlüğünü', 'kırmızı', 'harita', 'içindeydi', 'rahat', 'çekmeceye', 'günlüğü', 'gitmişti', 'her', 'şey', 'okunacağı', 'parladı']
SFX = [('boom', 'H00', 0.0), ('steps', 'L01', 0.0), ('paper', 'L03', 0.2), ('latch', 'L05', ('word', 3)), ('boom', 'L06', 0.0), ('shimmer', 'L09', 0.3), ('boom', 'L09', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'drawer_empty.png', punch((1.3, .5, .5), (1.0, .5, .5), .3), {'shake': [0.0]}),
 ('L01', 'shelf_top.png', lin((1.0, .5, .5), (1.3, .5, .36)), {}),
 ('L02', 'red_book.png', punch((1.0, .5, .5), (1.2, .5, .5), .3), {}),
 ('L03', 'book_map.png', punch((1.0, .5, .5), (1.5, .68, .5), .35), {'flash': [0.0]}),
 ('L04', 'deniz_relief.png', lin((1.0, .5, .45), (1.15, .5, .43)), {}),
 ('L05', 'drawer_empty.png', lin((1.0, .5, .5), (1.12, .5, .5)), {'dark': 0.8}),
 ('L06', 'drawer_empty.png', punch((1.12, .5, .5), (1.5, .5, .49), .3), {'shake': [0.0]}),
 ('L07', 'leyla_wreck.png', lin((1.0, .5, .45), (1.15, .5, .43)), {}),
 ('L08', 'deniz_wreck.png', lin((1.0, .5, .45), (1.2, .5, .42)), {}),
 ('L09', 'floor_glint.png', punch((1.0, .5, .5), (1.6, .54, .59), .4), {'flash': [0.0]}),
]
