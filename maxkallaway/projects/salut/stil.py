"""Тағы екі стиль: 3 — сары плакат, 4 — түнгі салют. python3 stil.py
src/sky.png — «Free Stock Footage: Fireworks», Mário J.R. Matos, CC BY 4.0 видеосының кадры"""
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import make as M, extra as X
from make import W, WHT, font, fit
from real import text
from optom import mid, pin, GRN
INK, Y, R = (20, 20, 22), (255, 205, 28), (214, 24, 38)

def yellow(h):
    st = h > 1500; im = Image.new('RGB', (W, h), Y); d = ImageDraw.Draw(im); o = 215 if st else 40; g = 1.12 if st else 1
    d.rectangle((0, 0, W, o + 78), fill=INK); mid(d, 540, o + 36, 'АҚТАУ ҚАЛАСЫ', font(52, 'ExtraBold'), Y)
    y = o + 78
    mid(d, 540, y + 78 * g, 'Жаңа жылға', fit('Жаңа жылға', int(104 * g), 980), INK); mid(d, 540, y + 200 * g, 'салюттер бар!', fit('салюттер бар!', 150, 990), R)
    y += int(290 * g); d.rectangle((0, y, W, y + 104), fill=R); mid(d, 540, y + 52, 'ОПТОМ БАҒАДА  •  АРЗАН БАҒАДА', fit('ОПТОМ БАҒАДА  •  АРЗАН БАҒАДА', 64, 1000, 'ExtraBold'), WHT); y += 104
    end = h - (330 if st else 214); rows = 2; gap = 12; n = list(X.P); ch = (end - y - gap * (rows + 1)) // rows; cw = (W - gap * 4) // 3
    for i, k in enumerate(n):                         # нақты фотолар, рамкасыз
        name, shots, p, b = X.P[k]; bx, by = gap + i % 3 * (cw + gap), y + gap + i // 3 * (ch + gap); cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        ih = ch - 62; w = min(1449, max(b[2] - b[0], (b[3] - b[1]) * cw / ih) * 1.03); hh = w * ih / cw; x0 = min(max(cx - w / 2, 0), 1449 - w); y0 = cy - hh / 2
        im.paste(X.crop(p, (x0, y0, x0 + w, y0 + hh)).resize((cw, ih), Image.LANCZOS), (bx, by)); d.rectangle((bx, by + ih, bx + cw, by + ch), fill=INK); mid(d, bx + cw / 2, by + ih + 31, shots, font(42, 'ExtraBold'), Y)
    d.rectangle((0, end, W, h), fill=GRN); mid(d, 540, end + 54, 'WhatsApp-қа жазыңыз', font(54, 'Bold'), WHT); mid(d, 540, end + 142, M.PHONE, fit(M.PHONE, 122, 980, 'ExtraBold'), WHT); return im

def night(h):
    st = h > 1500; o = 250 if st else 66; box = 1000 if st else 640   # box — Freaky Lights қорабының жоғарғы шеті
    s = Image.open('src/sky.png').convert('RGB').resize((1300, 1080)); im = Image.new('RGB', (W, h), (4, 3, 4)); im.paste(s, (-110, (60 if st else -140)))
    ph = M.IM[5808]; q = ph.width / 1449; cw = 1449; z = 1080 / cw; y0 = 755 - box / z   # фото қиығы
    p = ph.crop([int(v * q) for v in (0, max(0, y0), cw, min(2576, y0 + h / z))]); p = p.resize((1080, int(p.height / q * z)), Image.LANCZOS); top = int((max(0, y0) - y0) * z)
    full = im.copy(); full.paste(p, (0, top)); y = np.arange(h); a = np.interp(y, [box - 230, box - 10], [0, 1])[:, None, None]
    im = Image.fromarray((np.asarray(im, np.float32) * .72 * (1 - a) + np.asarray(full, np.float32) * a).astype(np.uint8))
    end = h - (330 if st else 205); e = np.interp(y, [end - 110, end + 10], [0, .93])[:, None, None]; im = Image.fromarray((np.asarray(im, np.float32) * (1 - e)).astype(np.uint8))
    def f(d):
        pin(d, o, 56, 'Ақтау қаласы'); mid(d, 540, o + 112, 'Жаңа жылға', font(116, 'ExtraBold'), WHT); mid(d, 540, o + 240, 'салюттер бар!', font(128, 'ExtraBold'), WHT); mid(d, 540, o + 366, 'Оптом бағада, арзан бағада', fit('Оптом бағада, арзан бағада', 74, 980, 'Bold'), Y)
        mid(d, 540, end + 34, 'WhatsApp-қа жазыңыз', font(52, 'SemiBold'), WHT); mid(d, 540, end + 118, M.PHONE, font(118, 'ExtraBold'), (70, 225, 125)); mid(d, 540, h - (110 if st else 16), 'Салют кадры: Mário J.R. Matos, CC BY 4.0', font(19, 'Medium'), (150, 150, 150))
    L = text(f).crop((0, 0, W, h)); im.paste(L, (0, 0), L); return im
A = []
for n, fn in ((3, yellow), (4, night)):
    for h, s in ((1350, '4x5'), (1920, '9x16')): a = fn(h); a.save(f'out/optom{n}_{s}.jpg', quality=95, subsampling=0); A.append(a)
sh = Image.new('RGB', (2000, 860), 'gray')
for i, a in enumerate(A): a = a.copy(); a.thumbnail((480, 853)); sh.paste(a, (i * 500, 0))
sh.save('out/stil.png')
