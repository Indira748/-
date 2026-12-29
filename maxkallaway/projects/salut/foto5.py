"""Тағы үш баннер: 5 — Эмир, 6 — балаларға (Алабай), 7 — тізім. python3 foto5.py"""
from PIL import Image, ImageDraw
import make as M, extra as X
from make import W, WHT, font, fit
from optom import mid, GRN
INK, Y, R, G = (22, 22, 26), (255, 205, 28), (208, 22, 36), (95, 95, 102)

def pin(d, y, s, t, c, dot):
    f = font(s, 'Bold'); g = s * .8; x = (W - f.getlength(t) - g) / 2; r = s * .28; cx, cy = x + r, y - s * .1
    d.polygon([(cx - r * .92, cy + r * .4), (cx + r * .92, cy + r * .4), (cx, y + s * .44)], fill=dot[0]); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=dot[0]); d.ellipse((cx - r * .38, cy - r * .38, cx + r * .38, cy + r * .38), fill=dot[1]); d.text((x + g, y), t, font=f, fill=c, anchor='lm')
def contact(d, y, h):
    d.rectangle((0, y, W, h), fill=GRN); mid(d, 540, y + 48, 'WhatsApp-қа жазыңыз', font(50, 'Bold'), WHT); mid(d, 540, y + 132, M.PHONE, fit(M.PHONE, 116, 980, 'ExtraBold'), WHT)
def photo(im, n, x, y, w, ph): im.paste(X.crop(n, (x, y, x + w, y + w * ph / W)).resize((W, ph), Image.LANCZOS), (0, 0))

def emir(h):                                   # фото жоғарыда, ақ панель төменде
    st = h > 1500; ph = 1190 if st else 830; im = Image.new('RGB', (W, h), WHT); photo(im, 5805, 0, 775 if st else 1228, 1449, ph); d = ImageDraw.Draw(im)
    y = ph; k = 1.15 if st else 1
    pin(d, y + 52 * k, 46, 'Ақтау қаласы', INK, (R, WHT)); mid(d, 540, y + 140 * k, 'Жаңа жылға салюттер!', fit('Жаңа жылға салюттер!', 110, 1000), R); mid(d, 540, y + 235 * k, 'Оптом бағада, арзан бағада', fit('Оптом бағада, арзан бағада', 66, 960, 'Bold'), INK)
    contact(d, y + int(300 * k), h); return im
def alabai(h):                                 # қызыл фон, балаларға арналған
    st = h > 1500; o = 210 if st else 0; im = Image.new('RGB', (W, h), R); d = ImageDraw.Draw(im); k = 1.1 if st else 1
    pin(d, o + 56, 48, 'Ақтау қаласы', WHT, (Y, R)); mid(d, 540, o + 160 * k, 'Балаларыңызды', fit('Балаларыңызды', 118, 1000), WHT); mid(d, 540, o + 288 * k, 'қуантыңыз!', font(128), Y)
    t = o + int(380 * k); end = h - (330 if st else 200); band = 104; ph = end - band - t
    w = 1250 if st else 1190; b = 2300; y0 = b - w * ph / W + (30 if st else 0); q = X.crop(5806, (180 if st else 205, y0, (180 if st else 205) + w, y0 + w * ph / W)).resize((W, ph), Image.LANCZOS); im.paste(q, (0, t))
    d.rectangle((0, t + ph, W, end), fill=Y); s = 'Жаңа жылға салюттер оптом, арзан бағада'; mid(d, 540, t + ph + 36, s, fit(s, 52, 1010, 'ExtraBold'), INK); mid(d, 540, t + ph + 80, 'Салютты тек ересектер жағады', font(28, 'SemiBold'), INK)
    contact(d, end, h); return im
ROWS = [('emir', 'Эмир Бухарский', '13', '18–20 секунд'), ('freaky', 'Freaky Lights', '50', '35 секунд, биіктігі 15 м'), ('groz', 'Гроздья саперави', '25', '25–30 секунд'), ('hink', 'Хинкали', '20', '20–25 секунд'), ('fine', 'Fine View', '20', '20 секунд, биіктігі 20 м'), ('kal', 'Kaleidoscope', '20', '22 секунд, биіктігі 20 м')]
def table(h):                                  # прайс сияқты тізім
    st = h > 1500; o = 200 if st else 0; im = Image.new('RGB', (W, h), (246, 246, 244)); d = ImageDraw.Draw(im); hd = o + (300 if st else 246)
    d.rectangle((0, 0, W, hd), fill=INK); pin(d, o + 42, 42, 'Ақтау қаласы', WHT, ((240, 52, 56), WHT)); mid(d, 540, o + 122, 'Жаңа жылға салюттер!', fit('Жаңа жылға салюттер!', 100, 1000), Y); mid(d, 540, o + 204, 'Оптом бағада, арзан бағада', font(54, 'Bold'), WHT)
    end = h - (330 if st else 200); rh = (end - hd) / 6
    for i, (k, n, z, s) in enumerate(ROWS):
        y = hd + i * rh; p, b = X.P[k][2:]; iw, ih = 230, int(rh - 16); bw = min(1449, max(b[2] - b[0], (b[3] - b[1]) * iw / ih)); bh = bw * ih / iw; cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; x0 = min(max(0, cx - bw / 2), 1449 - bw)
        im.paste(X.crop(p, (x0, cy - bh / 2, x0 + bw, cy + bh / 2)).resize((iw, ih), Image.LANCZOS), (24, int(y + 8)))
        d.text((284, y + rh / 2 - 26), n, font=fit(n, 54, 500, 'ExtraBold'), fill=INK, anchor='lm'); d.text((284, y + rh / 2 + 32), s, font=font(36, 'Medium'), fill=G, anchor='lm')
        mid(d, 945, y + rh / 2 - 18, z, font(98), R); mid(d, 945, y + rh / 2 + 48, 'залп', font(36, 'Bold'), R)
        if i: d.line((24, y, W - 24, y), fill=(205, 205, 205), width=3)
    contact(d, int(end), h); return im
A = []
for n, fn in ((5, emir), (6, alabai), (7, table)):
    for h, s in ((1350, '4x5'), (1920, '9x16')): a = fn(h); a.save(f'out/optom{n}_{s}.jpg', quality=95, subsampling=0); A.append(a)
sh = Image.new('RGB', (2400, 700), 'gray')
for i, a in enumerate(A): a = a.copy(); a.thumbnail((390, 693)); sh.paste(a, (i * 400, 0))
sh.save('out/f5.png')
