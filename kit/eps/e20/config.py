N = 20
TITLE = "Şafak"
ORDER = ['H00', 'L01', 'L02', 'L04', 'L05', 'L06', 'L07', 'L08', 'L09']
HOOK_TEXT = 'BEKÇİ KİM?'
NEXT_TEXT = 'BÖLÜM 21 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L04': 0.3, 'L09': 1.2}
FAST_FROM = 'L02'
RAIN_BASE = 0.0
RAIN = []
CAP_LOW = ['H00', 'L01', 'L02', 'L04', 'L05', 'L06', 'L07', 'L08', 'L09']
GOLD = ['altıda', 'dedemin', 'en', 'eski', 'dostuydu', 'şafak', 'galata', 'yaşlı', 'adam', 'rıza', "bey'di", 'kırk', 'bekçi', 'benim', 'yarısı', 'bende', 'zarf', 'el', 'yazısı', 'ilk', 'satırını', 'titredi']
SFX = [('boom', 'H00', 0.0), ('shimmer', 'L02', 0.0), ('boom', 'L04', 0.0), ('boom', 'L06', 0.0), ('shimmer', 'L08', 0.0), ('boom', 'L09', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'riza.png', punch((1.6, .52, .42), (1.25, .52, .44), .3), {'shake': [0.0]}),
 ('L01', 'galata_dawn.png', lin((1.0, .5, .5), (1.2, .5, .4)), {}),
 ('L02', 'galata_man.png', lin((1.1, .6, .7), (1.5, .66, .78)), {}),
 ('L04', 'riza.png', punch((1.0, .5, .5), (1.4, .53, .43), .3), {'shake': [0.0]}),
 ('L05', 'riza.png', lin((1.4, .53, .45), (1.15, .5, .5)), {}),
 ('L06', 'riza_bekci.png', punch((1.1, .53, .5), (1.6, .53, .42), .3), {'shake': [0.0]}),
 ('L07', 'envelope.png', lin((1.0, .5, .5), (1.2, .5, .5)), {}),
 ('L08', 'envelope.png', lin((1.3, .48, .56), (1.7, .44, .58)), {}),
 ('L09', 'letter_open.png', lin((1.1, .5, .35), (1.55, .45, .3)), {'shake': [0.0]}),
]
