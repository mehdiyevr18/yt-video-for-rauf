N = 22
TITLE = "Leyla'nın Telefonu"
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
HOOK_TEXT = 'HARİTA BENDE'
NEXT_TEXT = 'BÖLÜM 23 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L06': 0.3, 'L08': 1.2}
FAST_FROM = 'L03'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
GOLD = ['gece', 'ikide', 'fısıldadı', 'harita', 'bende', 'fotoğrafı', 'sessizce', 'peşinden', 'telefonda', 'net', 'yarın', 'getiriyorum', 'nefes', "emre'ydi", 'duymuştu']
SFX = [('boom', 'H00', 0.0), ('shimmer', 'L01', 0.0), ('boom', 'L03', 0.0), ('shimmer', 'L05', 0.0), ('boom', 'L06', 0.0), ('boom', 'L07', 0.0), ('boom', 'L08', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'leyla_call.png', punch((1.5, .5, .53), (1.2, .5, .5), .3), {'shake': [0.0]}),
 ('L01', 'leyla_photo.png', lin((1.0, .5, .5), (1.25, .62, .72)), {}),
 ('L02', 'shop_open.png', lin((1.0, .5, .5), (1.2, .5, .6)), {}),
 ('L03', 'shop_door_night.png', punch((1.0, .5, .5), (1.25, .68, .55), .3), {}),
 ('L04', 'deniz_follow.png', lin((1.0, .5, .5), (1.25, .5, .5)), {}),
 ('L05', 'leyla_call_far.png', lin((1.0, .55, .55), (1.5, .59, .64)), {}),
 ('L06', 'leyla_call.png', lin((1.2, .5, .47), (1.6, .5, .45)), {'shake': [0.0]}),
 ('L07', 'deniz_breath.png', punch((1.0, .5, .5), (1.2, .55, .45), .3), {'shake': [0.0]}),
 ('L08', 'emre_dark.png', lin((1.1, .5, .5), (1.45, .5, .45)), {'shake': [0.0]}),
]
