N = 15
TITLE = 'Suyun Altında'
ORDER = ['H00', 'L01', 'L02', 'L04', 'L05', 'L06', 'L07', 'L08']
HOOK_TEXT = 'SÜTUNDA KİLİT'
NEXT_TEXT = 'BÖLÜM 16 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L02': 0.3, 'L08': 1.2}
FAST_FROM = 'L07'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L04', 'L05', 'L06', 'L07', 'L08']
GOLD = ['sarnıçta', 'sütunda', 'anahtar', 'deliği', 'sütun', 'kırmızı', 'daire', 'işareti', 'delik', 'pirinç', 'oturdu', 'çevirdim', 'duvarın', 'ses']
SFX = [('boom', 'H00', 0.0), ('shimmer', 'L02', 0.2), ('paper', 'L04', 0.2), ('boom', 'L05', 0.3), ('clink', 'L07', 0.3), ('stone', 'L08', 1.0), ('boom', 'L08', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'column_mark.png', punch((1.5, .5, .47), (1.1, .5, .48), .3), {'shake': [0.0]}),
 ('L01', 'hatch_open.png', lin((1.05, .5, .55), (1.4, .5, .56)), {}),
 ('L02', 'cistern.png', lin((1.0, .5, .5), (1.2, .5, .42)), {}),
 ('L04', 'map_finger.png', punch((1.1, .5, .55), (1.5, .55, .62), .3), {}),
 ('L05', 'column_mark.png', punch((1.0, .5, .5), (1.3, .5, .47), .3), {'flash': [0.0]}),
 ('L06', 'column_mark.png', lin((1.6, .5, .46), (2.2, .5, .45)), {}),
 ('L07', 'key.png', lin((1.05, .5, .5), (1.3, .5, .48)), {}),
 ('L08', 'column_key.png', punch((1.1, .5, .52), (1.6, .5, .48), .3), {'flash': [0.0], 'shake': [0.0]}),
]
