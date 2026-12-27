N = 16
TITLE = 'Açılan Duvar'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L05', 'L06', 'L07', 'L08']
HOOK_TEXT = 'DUVAR AÇILDI'
NEXT_TEXT = 'BÖLÜM 17 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L03': 0.3, 'L08': 1.2}
FAST_FROM = 'L07'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L03', 'L05', 'L06', 'L07', 'L08']
GOLD = ['duvarı', 'açıldı', 'gizli', 'merdiven', 'çark', 'duvar', 'kaydı', 'basamaklar', 'toz', 'biri', 'ayak', 'sesleri', 'suyun', 'yürüyordu']
SFX = [('boom', 'H00', 0.0), ('stone', 'L01', 0.2), ('stone', 'L02', 0.3), ('shimmer', 'L03', 0.3), ('boom', 'L07', 0.2), ('boom', 'L08', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'wall_open.png', punch((1.5, .45, .45), (1.1, .5, .5), .3), {'shake': [0.0]}),
 ('L01', 'column_key.png', lin((1.1, .5, .5), (1.4, .5, .47)), {'shake': [0.2]}),
 ('L02', 'wall_open.png', lin((1.0, .5, .5), (1.15, .5, .48)), {}),
 ('L03', 'wall_open.png', lin((1.5, .48, .55), (2.0, .48, .6)), {}),
 ('L05', 'steps_clean.png', punch((1.05, .5, .55), (1.4, .5, .62), .3), {}),
 ('L06', 'steps_clean.png', lin((1.6, .52, .62), (2.1, .54, .6)), {}),
 ('L07', 'cistern.png', punch((1.0, .5, .5), (1.3, .5, .55), .3), {'flash': [0.0], 'shake': [0.0]}),
 ('L08', 'cistern_figure.png', lin((1.05, .5, .5), (1.45, .52, .42)), {'shake': [0.0]}),
]
