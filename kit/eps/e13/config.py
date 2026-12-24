N = 13
TITLE = 'İşaretin Anlamı'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07']
HOOK_TEXT = 'GİZLİ CEMİYET'
NEXT_TEXT = 'BÖLÜM 14 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L04': 0.3, 'L07': 1.2}
FAST_FROM = 'L06'
RAIN_BASE = 0.05
RAIN = []
CAP_LOW = ['L01', 'L02', 'L05', 'L06', 'L07', 'H00']
GOLD = ['cemiyet', 'yüz', 'otuz', 'haritamın', 'mühür', 'mührü', 'doksan', 'yedi', 'yemin', 'kırmızı', 'dairenin', 'sarnıç', 'altındaki']
SFX = [('boom', 'H00', 0.0), ('paper', 'L01', 0.2), ('shimmer', 'L03', 0.2), ('boom', 'L04', 0.0), ('paper', 'L05', 0.1), ('clink', 'L06', 0.2), ('boom', 'L07', ('word', 6)), ('boom', 'L07', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'society.png', punch((1.35, .5, .42), (1.05, .5, .45), .3), {'shake': [0.0]}),
 ('L01', 'seal_hand.png', lin((1.1, .5, .55), (1.35, .5, .56)), {}),
 ('L02', 'leyla_wreck.png', punch((1.0, .5, .45), (1.25, .5, .42), .3), {}),
 ('L03', 'society.png', lin((1.1, .5, .5), (1.4, .5, .5)), {}),
 ('L04', 'society.png', punch((1.0, .5, .4), (1.8, .5, .32), .3), {'flash': [0.0]}),
 ('L05', 'map_finger.png', lin((1.0, .5, .5), (1.45, .5, .6)), {}),
 ('L06', 'leyla_wreck.png', lin((1.2, .5, .43), (1.4, .5, .41)), {'dark': 0.75}),
 ('L07', 'map_sarnic.png', punch((1.15, .5, .62), (1.3, .5, .62), .3), {'flash': [0.0], 'shake': [0.0]}),
]
