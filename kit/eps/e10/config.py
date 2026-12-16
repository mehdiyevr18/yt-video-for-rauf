N = 10
TITLE = 'Ret'
ORDER = ['H00', 'L01', 'L02', 'L03', 'L04', 'K05', 'L06', 'L07', 'K08', 'L09']
HOOK_TEXT = 'KİM GİRDİ?'
NEXT_TEXT = 'BÖLÜM 11 İÇİN TAKİP ET'
LEAD = {'H00': 0.0}
TAIL = {'H00': 0.25, 'K05': 0.3, 'K08': 0.4, 'L09': 1.2}
FAST_FROM = 'K08'
RAIN_BASE = 0.05
RAIN = []
CAP_LOW = ['L01', 'L03', 'L06', 'L07', 'K05']
GOLD = ['darmadağın', 'darmadağındı', 'telefon', 'paramparçaydı', 'yabancı', 'kararınızı', 'asla', 'haritayı', 'yanlış', 'cevap', 'harita', 'hâlâ', 'burada']
SFX = [('boom', 'H00', 0.0), ('creak', 'L01', 0.0), ('paper', 'L02', 0.2), ('ring', 'L04', ('word', 6)), ('boom', 'L07', 0.0), ('boom', 'K08', 0.0), ('hangup', 'L09', 0.0), ('boom', 'L09', 'end')]
def shots(lin, punch):
    return [
 ('H00', 'shop_wreck.png', punch((1.0, .5, .5), (1.5, .59, .62), .3), {'shake': [0.0]}),
 ('L01', 'deniz_wreck.png', lin((1.0, .5, .45), (1.2, .5, .42)), {}),
 ('L02', 'books_floor.png', punch((1.0, .5, .5), (1.3, .5, .5), .3), {'flash': [0.0]}),
 ('L03', 'emre_wreck.png', lin((1.0, .5, .45), (1.2, .5, .42)), {}),
 ('L04', 'phone_unknown.png', punch((1.0, .5, .5), (1.2, .5, .47), .3), {}),
 ('K05', 'kuzgun.png', lin((1.2, .5, .42), (1.45, .5, .38)), {'dark': 0.8}),
 ('L06', 'deniz_phone_firm.png', lin((1.0, .5, .45), (1.15, .5, .43)), {}),
 ('L07', 'deniz_phone_firm.png', punch((1.2, .5, .43), (1.45, .52, .41), .3), {'flash': [0.0]}),
 ('K08', 'ring.png', punch((1.0, .5, .5), (1.5, .72, .48), .3), {'shake': [0.0]}),
 ('L09', 'shelf_top.png', punch((1.0, .5, .45), (1.6, .5, .32), .4), {'flash': [0.0]}),
]
