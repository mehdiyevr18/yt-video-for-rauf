N = 21
TITLE = "İkinci Yarı"
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
HOOK_TEXT = 'İKİ YARI BİRLEŞTİ'
NEXT_TEXT = 'BÖLÜM 22 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L02': 0.3, 'L08': 1.2}
FAST_FROM = 'L03'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08']
GOLD = ['iki', 'yarıyı', 'yeni', 'yol', 'belirdi', 'ilk', 'satırı', 'bilerek', 'sakladım', 'rıza', 'kayıp', 'yarısını', 'birleşti', 'sarnıçtan', 'derine', 'kapı', 'fotoğrafını', 'gizlice']
SFX = [('boom', 'H00', 0.0), ('shimmer', 'L02', 0.0), ('boom', 'L03', 0.0), ('boom', 'L05', 0.0), ('shimmer', 'L06', 0.0), ('boom', 'L07', 0.0), ('boom', 'L08', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'map_joined.png', punch((1.7, .56, .72), (1.3, .55, .68), .3), {'shake': [0.0]}),
 ('L01', 'letter_open.png', lin((1.0, .5, .5), (1.2, .5, .4)), {}),
 ('L02', 'letter_line.png', lin((1.1, .45, .3), (1.4, .42, .28)), {}),
 ('L03', 'riza_half.png', punch((1.0, .5, .5), (1.3, .45, .68), .3), {'shake': [0.0]}),
 ('L04', 'halves.png', lin((1.0, .5, .5), (1.15, .5, .5)), {}),
 ('L05', 'map_joined.png', punch((1.0, .5, .5), (1.2, .5, .52), .3), {'shake': [0.0]}),
 ('L06', 'map_joined.png', lin((1.3, .5, .6), (1.8, .56, .74)), {}),
 ('L07', 'map_door.png', lin((1.0, .5, .5), (1.3, .5, .56)), {'shake': [0.0]}),
 ('L08', 'leyla_photo.png', lin((1.1, .5, .5), (1.45, .62, .72)), {'shake': [0.0]}),
]
