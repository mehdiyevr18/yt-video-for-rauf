N = 14
TITLE = 'Sarnıç'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07']
HOOK_TEXT = 'GİZLİ SARNIÇ'
NEXT_TEXT = 'BÖLÜM 15 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L02': 0.3, 'L07': 1.2}
FAST_FROM = 'L06'
RAIN_BASE = 0.05
RAIN = []
CAP_LOW = ['L01', 'L02', 'L03', 'L04', 'L06', 'L07', 'H00']
GOLD = ['sarnıç', 'haritası', 'gizli', 'hiçbir', 'gece', 'yarısı', 'demir', 'kapak', 'işaret', 'basamaklar', 'su', 'sesi']
SFX = [('boom', 'H00', 0.0), ('paper', 'L01', 0.2), ('boom', 'L02', 0.0), ('shimmer', 'L05', 0.2), ('clink', 'L06', 0.3), ('boom', 'L07', ('word', 7)), ('boom', 'L07', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'hatch_open.png', punch((1.4, .5, .55), (1.08, .5, .54), .3), {'shake': [0.0]}),
 ('L01', 'plans.png', lin((1.05, .5, .5), (1.25, .5, .48)), {}),
 ('L02', 'plans.png', punch((1.2, .5, .45), (1.8, .48, .4), .3), {'flash': [0.0]}),
 ('L03', 'taxi_in.png', lin((1.05, .5, .5), (1.25, .45, .5)), {}),
 ('L04', 'courtyard.png', lin((1.0, .5, .55), (1.35, .5, .78)), {}),
 ('L05', 'hatch_mark.png', punch((1.0, .5, .5), (1.4, .5, .5), .3), {}),
 ('L06', 'emre_serious.png', lin((1.15, .5, .43), (1.35, .5, .41)), {'dark': 0.75}),
 ('L07', 'hatch_open.png', punch((1.1, .5, .55), (1.8, .5, .54), .3), {'flash': [0.0], 'shake': [0.0]}),
]
