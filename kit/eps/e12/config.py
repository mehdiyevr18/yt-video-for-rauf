N = 12
TITLE = 'Mühür'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08', 'L09']
HOOK_TEXT = 'KIRMIZI MÜHÜR'
NEXT_TEXT = 'BÖLÜM 13 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'L07': 0.4, 'L09': 1.2}
FAST_FROM = 'L08'
RAIN_BASE = 0.05
RAIN = []
CAP_LOW = ['L02', 'L03', 'L05', 'L06', 'L07', 'L08', 'L09', 'H00']
GOLD = ['kırmızı', 'mühür', 'işaret', 'daire', 'haç', 'çizgi', 'haritadaki', 'yüzükteki', 'bembeyaz', 'imza', 'uyarı', 'tanıyor', 'tarih', 'doksan']
SFX = [('boom', 'H00', 0.0), ('paper', 'L01', 0.2), ('shimmer', 'L02', 0.2), ('boom', 'L04', 0.0), ('boom', 'L06', ('word', 5)), ('clink', 'L08', 0.2), ('boom', 'L09', 0.0), ('boom', 'L09', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'seal_close.png', punch((1.3, .5, .5), (1.0, .5, .5), .3), {'shake': [0.0]}),
 ('L01', 'floor_glint.png', lin((1.2, .54, .57), (1.5, .54, .59)), {}),
 ('L02', 'seal_hand.png', punch((1.0, .5, .5), (1.3, .5, .53), .3), {}),
 ('L03', 'seal_close.png', lin((1.0, .5, .5), (1.25, .5, .5)), {}),
 ('L04', 'ring.png', punch((1.0, .5, .5), (1.6, .72, .48), .3), {'flash': [0.0]}),
 ('L05', 'leyla_wreck_shock.png', punch((1.0, .5, .45), (1.25, .5, .42), .3), {}),
 ('L06', 'leyla_wreck.png', lin((1.0, .5, .45), (1.15, .5, .43)), {}),
 ('L07', 'leyla_wreck.png', lin((1.2, .5, .43), (1.4, .5, .41)), {'dark': 0.75}),
 ('L08', 'seal_hand.png', lin((1.1, .5, .53), (1.3, .5, .55)), {}),
 ('L09', 'seal_back.png', punch((1.0, .5, .5), (1.3, .5, .5), .3), {'flash': [0.0], 'shake': [0.0]}),
]
