N = 19
TITLE = "Mesaj"
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
HOOK_TEXT = 'İKİNCİ YARI?'
NEXT_TEXT = 'BÖLÜM 20 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L04': 0.3, 'L08': 1.2}
FAST_FROM = 'L02'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
GOLD = ['bilinmeyen', 'numara', 'ikinci', 'yarısı', 'bende', 'titreyen', 'telefonu', 'yüksek', 'sesle', 'altıda', "galata'da", 'yırtıktı', 'yarımmış', 'tuzak', 'tek', 'kelime', 'bekçi']
SFX = [('boom', 'H00', 0.0), ('shimmer', 'L03', 0.0), ('boom', 'L04', 0.0), ('boom', 'L06', 0.0), ('boom', 'L08', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'phone_full.png', punch((1.6, .5, .4), (1.2, .5, .42), .3), {'shake': [0.0]}),
 ('L01', 'emre_taxi_serious.png', lin((1.05, .5, .45), (1.4, .48, .4)), {}),
 ('L02', 'phone_full.png', lin((1.0, .5, .5), (1.25, .5, .45)), {}),
 ('L03', 'phone_full.png', lin((1.4, .48, .4), (1.75, .46, .38)), {}),
 ('L04', 'galata.png', punch((1.0, .5, .5), (1.25, .5, .38), .3), {'shake': [0.0]}),
 ('L05', 'leyla_back.png', lin((1.05, .5, .55), (1.35, .5, .7)), {}),
 ('L06', 'map_torn.png', punch((1.0, .5, .5), (1.4, .62, .55), .3), {'shake': [0.0]}),
 ('L07', 'emre_taxi_serious.png', lin((1.3, .48, .38), (1.6, .47, .36)), {}),
 ('L08', 'phone_bekci.png', lin((1.1, .5, .55), (1.5, .5, .6)), {'shake': [0.0]}),
]
