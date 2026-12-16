N = 9
TITLE = 'Kuzgun'
ORDER = ['L01', 'L02', 'L03', 'K04', 'L05', 'K06', 'L07', 'L08', 'L09', 'K10', 'L11', 'L12', 'L13']
LEAD = {'L01': 0.3}
TAIL = {'L03': 0.3, 'K10': 0.4, 'L13': 1.2}
FAST_FROM = 'K10'
RAIN_BASE = 0.05
RAIN = []
CAP_LOW = ['L02', 'L03', 'L07', 'L12']
GOLD = ['siyah', 'paltolu', 'gümüş', 'yüzük', 'camdaki', 'iz', 'kapıdaki', 'adam', 'kibar', 'para', 'servet', 'kuzgun', 'kimsin', 'kapı', 'açıktı', 'kayboldu']
SFX = [('steps', 'L01', 0.0), ('boom', 'L01', 0.0), ('shimmer', 'L02', 0.3), ('boom', 'L03', 0.0), ('boom', 'L07', 0.0), ('boom', 'K10', 0.0), ('steps', 'L11', 1.2), ('creak', 'L13', ('word', 4)), ('boom', 'L13', 'end')]
def _shots0(lin, punch):
    return [
 ('L01', 'kuzgun.png', punch((1.0, .5, .5), (1.15, .5, .45), .3), {'flash': [0.0]}),
 ('L02', 'ring.png', punch((1.0, .5, .5), (1.6, .72, .48), .4), {}),
 ('L03', 'glass_mark.png', punch((1.4, .5, .47), (1.8, .5, .474), .3), {'flash': [0.0]}),
 ('K04', 'kuzgun.png', lin((1.3, .5, .36), (1.6, .5, .34)), {}),
 ('L05', 'kuzgun.png', lin((1.6, .5, .34), (1.8, .5, .34)), {}),
 ('K06', 'kuzgun_money.png', lin((1.0, .5, .5), (1.2, .45, .6)), {}),
 ('L07', 'money.png', punch((1.0, .5, .5), (1.3, .5, .5), .3), {'flash': [0.0]}),
 ('L08', 'duo.png', lin((1.0, .5, .5), (1.2, .5, .47)), {}),
 ('L09', 'kuzgun.png', lin((1.2, .5, .42), (1.4, .5, .38)), {'dark': 0.8}),
 ('K10', 'kuzgun_money.png', punch((1.4, .5, .36), (2.0, .5, .345), .3), {'shake': [0.0]}),
 ('L11', 'kuzgun.png', lin((1.0, .5, .5), (1.1, .5, .5)), {'dark': 0.55}),
 ('L12', 'money.png', lin((1.3, .5, .5), (1.5, .5, .5)), {'dark': 0.8}),
 ('L13', 'shop_open.png', punch((1.0, .5, .6), (1.5, .62, .72), .3), {'flash': [0.0], 'shake': [0.0]}),
]

ORDER = ['H00', 'L01', 'K04', 'K06', 'L09', 'K10', 'L11', 'L13']
HOOK_TEXT = 'KİMSİN SEN?'
NEXT_TEXT = 'BÖLÜM 10 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {k_: v_ for k_, v_ in TAIL.items() if k_ in ORDER}
TAIL['H00'] = 0.25
RAIN = [r_ for r_ in RAIN if r_[0] in ORDER and r_[1] in ORDER]
SFX = [('boom', 'H00', 0.0)] + [s_ for s_ in SFX if s_[1] in ORDER]
CAP_LOW = [c_ for c_ in CAP_LOW if c_ in ORDER]
def shots(lin, punch):
    base = [s_ for s_ in _shots0(lin, punch) if s_[0] in ORDER]
    return [('H00', 'kuzgun_money.png', punch((1.25, 0.5, 0.48), (1.0, 0.5, 0.5), 0.3), {'shake': [0.0]})] + base
