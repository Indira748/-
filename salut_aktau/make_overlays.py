# Салют жарнамасы — мәтін қабаттарын (PNG) жасау
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
GOLD = (255, 200, 40)
WHITE = (255, 255, 255)
out = sys.argv[1]

def font(p, s): return ImageFont.truetype(p, s)

def fit(text, path, size, maxw):
    f = font(path, size)
    while f.getlength(text) > maxw and size > 20:
        size -= 2; f = font(path, size)
    return f

def card(lines, y, name, panel=True):
    """lines: [(text, fontpath, size, color)] — центрленген блок, y = блок жоғарғы шеті"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fs = [fit(t, p, s, W - 140) for t, p, s, c in lines]
    hs = [f.getbbox(t)[3] - f.getbbox(t)[1] for f, (t, *_ ) in zip(fs, lines)]
    gap = 22
    total = sum(hs) + gap * (len(lines) - 1)
    if panel:
        wmax = max(f.getlength(t) for f, (t, *_ ) in zip(fs, lines))
        pad = 44
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle(
            [(W - wmax) / 2 - pad, y - pad, (W + wmax) / 2 + pad, y + total + pad],
            radius=40, fill=(10, 8, 30, 175))
        im = Image.alpha_composite(im, sh); d = ImageDraw.Draw(im)
    cy = y
    for f, h, (t, p, s, c) in zip(fs, hs, lines):
        top = f.getbbox(t)[1]
        x = (W - f.getlength(t)) / 2
        d.text((x, cy - top), t, font=f, fill=c, stroke_width=max(3, f.size // 18), stroke_fill=(0, 0, 0))
        cy += h + gap
    im.save(f'{out}/{name}.png')

PH = '8 708 265 67 95'
# 1-сахна: видео үстіндегі мәтіндер
card([('ЖАҢА ЖЫЛҒА', BLACK, 120, GOLD), ('САЛЮТ', BLACK, 150, WHITE), ('Ақтауда іздеп жүрсіз бе?', BOLD, 62, WHITE)], 300, 't1')
card([('САЛЮТТІҢ', BLACK, 110, WHITE), ('ТҮР-ТҮРІ БАР!', BLACK, 116, GOLD), ('кішкентайынан үлкеніне дейін', BOLD, 54, WHITE), ('Жаңа жыл · Той · Туған күн', BOLD, 58, GOLD)], 300, 't2')
card([('Жаңа жыл түні', BLACK, 100, WHITE), ('аспанды жарқыратыңыз', BLACK, 84, GOLD), ('отбасыңызбен бірге', BOLD, 58, WHITE)], 300, 't3')
card([('САЛЮТТАР', BLACK, 110, WHITE), ('400 теңгеден', BLACK, 116, GOLD), ('18 000 теңгеге дейін', BLACK, 96, GOLD), ('Жеткізу — 500 теңге', BOLD, 60, WHITE)], 300, 't4')
# 2-сахна: фото үстіндегі әдемі сөздер
for i, (a, b) in enumerate([('Жаңа жыл', 'жарқын басталсын'), ('Әр жарқыл —', 'бір қуаныш'),
                            ('Жаңа жыл түні', 'есте қалсын'), ('Ең жарқын сәттер', 'сізбен бірге')]):
    card([(a, BLACK, 96, WHITE), (b, BLACK, 96, GOLD)], 230, f'p{i+1}')
# Төменгі тұрақты жолақ (телефон)
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([70, 1640, W - 70, 1800], radius=80, fill=GOLD)
f1 = font(BLACK, 70); f2 = font(BOLD, 36)
t = PH; d.text(((W - f1.getlength(t)) / 2, 1655), t, font=f1, fill=(20, 15, 40))
t = 'Ақтау · жеткізу 500 теңге'; d.text(((W - f2.getlength(t)) / 2, 1745), t, font=f2, fill=(20, 15, 40))
im.save(f'{out}/bar.png')
# Соңғы кадр
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
def c(t, f, y, col, sw=4):
    while f.getlength(t) > W - 120: f = font(f.path, f.size - 2)
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0))
c('Жаңа жылды', font(BLACK, 110), 320, WHITE)
c('салютпен қарсы алыңыз!', font(BLACK, 100), 450, GOLD)
c('Салюттің түр-түрі бар', font(BOLD, 62), 640, WHITE, 3)
d.rounded_rectangle([140, 790, W - 140, 960], radius=30, fill=(220, 30, 60))
c('400 – 18 000 теңге', font(BLACK, 76), 830, WHITE, 0)
c('Жеткізу 500 теңге · Ақтау', font(BOLD, 56), 1000, WHITE, 3)
d.rounded_rectangle([70, 1180, W - 70, 1400], radius=110, fill=GOLD)
f = fit(PH, BLACK, 118, W - 200); d.text(((W - f.getlength(PH)) / 2, 1290 - (f.getbbox(PH)[1] + f.getbbox(PH)[3]) / 2), PH, font=f, fill=(20, 15, 40))
c('Қоңырау шалыңыз немесе жазыңыз', font(BOLD, 50), 1450, WHITE, 3)
im.save(f'{out}/end.png')
