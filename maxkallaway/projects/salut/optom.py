"""«Оптом бағада» баннері: 2 фото × 2 өлшем. python3 optom.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import make as M
from make import W, WHT, YEL, RED, font, fit
from real import text
DARK, GRN = (18, 18, 22), (18, 140, 74)
mid = lambda d, x, y, t, f, c: d.text((x, y), t, font=f, fill=c, anchor='mm')
def pin(d, y, s, t):
    f = font(s, 'Bold'); g = s * .8; x = (W - f.getlength(t) - g) / 2; r = s * .28; cx, cy = x + r, y - s * .1
    d.polygon([(cx - r * .92, cy + r * .4), (cx + r * .92, cy + r * .4), (cx, y + s * .44)], fill=(240, 52, 56)); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(240, 52, 56)); d.ellipse((cx - r * .38, cy - r * .38, cx + r * .38, cy + r * .38), fill=WHT)
    d.text((x + g, y), t, font=f, fill=WHT, anchor='lm')
def banner(n, top, h, out):
    """top — алдыңғы қораптардың жоғарғы шеті (1080 ендік фотода)"""
    st = h > 1500; box = 850 if st else 560; panel = 1610 if st else 1128
    ph = M.IM[n].resize((1080, 1920), Image.LANCZOS); dy = box - top; im = Image.new('RGB', (W, h), DARK)
    if dy > 0: im.paste(ph.crop((0, 0, 1080, 300)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(30)).crop((0, 300 - dy, 1080, 300)), (0, 0))
    im.paste(ph, (0, dy)); y = np.arange(h)
    sh = np.interp(y, [0, box - 130, box + 10], [.80, .68, 0])[:, None, None]
    im = Image.fromarray((np.asarray(im, np.float32) * (1 - sh)).astype(np.uint8)); d = ImageDraw.Draw(im)
    o = 245 if st else 70; k = 1.12 if st else 1
    def head(d):
        pin(d, o, int(54 * k), 'Ақтау қаласы'); mid(d, 540, o + 108 * k, 'Жаңа жылға', fit('Жаңа жылға', int(112 * k), 980, 'ExtraBold'), WHT); mid(d, 540, o + 228 * k, 'салюттер бар!', fit('салюттер бар!', int(124 * k), 980, 'ExtraBold'), WHT)
    L = text(head); im.paste(L.crop((0, 0, W, h)), (0, 0), L.crop((0, 0, W, h))); d = ImageDraw.Draw(im)
    y0 = o + 372 * k; f = font(62, 'ExtraBold')                          # баға белгілері
    for x0, x1, t, bg, c in ((45, 530, 'Оптом бағада', YEL, DARK), (550, 1035, 'Ең арзан баға', RED, WHT)):
        d.rounded_rectangle((x0, y0 - 56, x1, y0 + 56), 18, fill=bg); mid(d, (x0 + x1) / 2, y0, t, fit(t, 62, x1 - x0 - 44, 'ExtraBold'), c)
    d.rectangle((0, panel, W, h), fill=GRN)
    mid(d, 540, panel + 62, 'WhatsApp-қа жазыңыз', font(60, 'Bold'), WHT); mid(d, 540, panel + 157, M.PHONE, fit(M.PHONE, 124, 980, 'ExtraBold'), WHT)
    im.save(f'out/{out}.jpg', quality=95, subsampling=0); return im
if __name__ == '__main__':
    A = [banner(n, t, h, f'optom{v}_{s}') for v, n, t in ((1, 5807, 577), (2, 5806, 734)) for h, s in ((1350, '4x5'), (1920, '9x16'))]
    sh = Image.new('RGB', (2000, 860), 'gray')
    for i, a in enumerate(A): a = a.copy(); a.thumbnail((480, 853)); sh.paste(a, (i * 500, 0))
    sh.save('out/optom.png')
