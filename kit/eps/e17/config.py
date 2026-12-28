N = 17
TITLE = 'Kaçış'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
HOOK_TEXT = 'ÜÇ ADAM'
NEXT_TEXT = 'BÖLÜM 18 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L02': 0.3, 'L08': 1.2}
FAST_FROM = 'L03'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
GOLD = ['üç', 'adam', 'siyah', 'paltolar', 'kuzgun\'un', 'adamlarıydı', 'koşun', 'basamaklara', 'koştuk', 'kapağı', 'kapattı', 'taksiye', 'gaza', 'dikiz', 'aynasında', 'iki', 'far', 'söndü']
SFX = [('boom', 'H00', 0.0), ('shimmer', 'L02', 0.2), ('boom', 'L03', 0.0), ('stone', 'L05', 0.4), ('boom', 'L08', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'cistern_men.png', punch((1.5, .5, .45), (1.1, .5, .5), .3), {'shake': [0.0]}),
 ('L01', 'cistern_men.png', lin((1.1, .5, .5), (1.5, .5, .4)), {}),
 ('L02', 'kuzgun.png', lin((1.05, .5, .5), (1.35, .5, .42)), {}),
 ('L03', 'emre_shout.png', punch((1.0, .5, .5), (1.3, .5, .42), .3), {'flash': [0.0], 'shake': [0.0]}),
 ('L04', 'run_up.png', lin((1.05, .5, .6), (1.4, .5, .4)), {'shake': [0.1]}),
 ('L05', 'courtyard.png', punch((1.0, .5, .6), (1.3, .5, .75), .3), {'shake': [0.4]}),
 ('L06', 'taxi_in.png', lin((1.05, .5, .5), (1.3, .5, .45)), {}),
 ('L07', 'chase.png', lin((1.05, .5, .6), (1.35, .5, .7)), {'shake': [0.2]}),
 ('L08', 'taxi_in_lights.png', lin((1.05, .5, .5), (1.6, .45, .12)), {'shake': [0.0]}),
]
