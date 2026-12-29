N = 18
TITLE = "Emre'nin Planı"
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08', 'L09']
HOOK_TEXT = 'PEŞİMİZDE'
NEXT_TEXT = 'BÖLÜM 19 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L05': 0.3, 'L09': 1.2}
FAST_FROM = 'L02'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08', 'L09']
GOLD = ['siyah', 'araba', 'peşimizi', 'sıkı', 'tutunun', 'dar', 'sokağa', 'farları', 'söndürdü', 'geçip', 'nefesimizi', 'kaybettik', 'telefonu', 'titredi', 'bilinmeyen', 'numaradan', 'mesaj', 'adımdı']
SFX = [('boom', 'H00', 0.0), ('boom', 'L02', 0.0), ('shimmer', 'L05', 0.2), ('boom', 'L07', 0.0), ('boom', 'L09', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'chase.png', punch((1.5, .5, .72), (1.1, .5, .62), .3), {'shake': [0.0]}),
 ('L01', 'taxi_in_lights.png', lin((1.1, .4, .45), (1.45, .3, .52)), {}),
 ('L02', 'alley_dark.png', punch((1.0, .5, .5), (1.2, .5, .6), .3), {'shake': [0.0]}),
 ('L03', 'alley_dark.png', lin((1.25, .48, .75), (1.6, .47, .85)), {}),
 ('L04', 'car_pass.png', punch((1.0, .5, .45), (1.4, .48, .4), .3), {'flash': [0.0], 'shake': [0.1]}),
 ('L05', 'alley_dark.png', lin((1.4, .47, .8), (1.05, .5, .55)), {}),
 ('L06', 'emre_taxi_grin.png', lin((1.05, .5, .5), (1.4, .48, .42)), {}),
 ('L07', 'phone_msg_buzz.png', punch((1.0, .5, .5), (1.2, .5, .45), .3), {'shake': [0.0, 0.3]}),
 ('L08', 'phone_msg.png', lin((1.15, .5, .45), (1.45, .48, .45)), {}),
 ('L09', 'phone_msg.png', lin((1.5, .47, .48), (2.2, .42, .5)), {'shake': [0.0]}),
]
