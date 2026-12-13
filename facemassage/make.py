import math, os, sys
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont

U = '/root/.claude/uploads/089821a9-8879-5341-bf29-a63c3c97268b/'
FD = '/tmp/claude-0/s/535202267355/scratchpad/fonts/'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/535202267355/scratchpad/out'
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
SS = 1.288  # 1500-scale -> original px

# eye (iris) centres measured in 1500-wide space
PHOTOS = {
    'before': (U + '64891b10-image.jpg', [(567, 816), (894, 810)]),
    'after':  (U + 'a5efac34-image.jpg', [(487, 725), (844, 728)]),
}

# palette (in the salon's style: warm beige, taupe, deep brown, soft gold)
BEIGE = (239, 233, 225)
CREAM = (248, 245, 240)
TAUPE = (140, 123, 107)
BROWN = (62, 48, 41)
GOLD = (184, 149, 106)
WHITE = (255, 255, 255)

# ---------- fonts with per-glyph subset fallback ----------
class Font:
    def __init__(self, family, weight, style='normal', size=40):
        self.fonts = []
        for sub in ('cyrillic-ext', 'cyrillic', 'latin', 'latin-ext'):
            base = {'cg': 'fontsource-cormorant-garamond-5.3.1/files/cormorant-garamond',
                    'ms': [d for d in os.listdir(FD) if d.startswith('fontsource-montserrat') and os.path.isdir(FD + d)][0]
                    + '/files/montserrat'}[family]
            p = f'{FD}{base}-{sub}-{weight}-{style}.woff'
            if os.path.exists(p):
                cmap = set(TTFont(p).getBestCmap().keys())
                self.fonts.append((ImageFont.truetype(p, size), cmap))

    def pick(self, ch):
        for f, cm in self.fonts:
            if ord(ch) in cm:
                return f
        return self.fonts[0][0]

    def runs(self, text):
        out = []
        for ch in text:
            f = self.pick(ch)
            if out and out[-1][0] is f:
                out[-1][1] += ch
            else:
                out.append([f, ch])
        return out

    def width(self, text, tracking=0):
        w = 0
        for f, s in self.runs(text):
            if tracking:
                for ch in s:
                    w += f.getlength(ch) + tracking
            else:
                w += f.getlength(s)
        return w - (tracking if tracking and text else 0)


def text(d, xy, s, font, fill, anchor='l', tracking=0):
    x, y = xy
    w = font.width(s, tracking)
    if anchor == 'c':
        x -= w / 2
    elif anchor == 'r':
        x -= w
    for f, run in font.runs(s):
        if tracking:
            for ch in run:
                d.text((x, y), ch, font=f, fill=fill, anchor='ls')
                x += f.getlength(ch) + tracking
        else:
            d.text((x, y), run, font=f, fill=fill, anchor='ls')
            x += f.getlength(run)
    return w


# ---------- star ----------
def star_points(cx, cy, R, r_ratio=0.46, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        rr = R if i % 2 == 0 else R * r_ratio
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def draw_stars(img, centers, R):
    """White 5-point stars with a soft shadow, supersampled for smooth edges."""
    k = 4
    layer = Image.new('L', (img.width * k, img.height * k), 0)
    ld = ImageDraw.Draw(layer)
    for (x, y) in centers:
        ld.polygon(star_points(x * k, y * k, R * k), fill=255)
        ld.ellipse([x * k - R * k * 0.36, y * k - R * k * 0.36, x * k + R * k * 0.36, y * k + R * k * 0.36], fill=255)
    mask = layer.resize(img.size, Image.LANCZOS)
    shadow = mask.filter(ImageFilter.GaussianBlur(max(2, R * 0.12)))
    img.paste(Image.new('RGB', img.size, (0, 0, 0)), (0, 0), shadow.point(lambda v: int(v * 0.28)))
    img.paste(Image.new('RGB', img.size, WHITE), (0, 0), mask)


# ---------- face framing ----------
def load(name):
    path, eyes = PHOTOS[name]
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    eyes = [(x * SS, y * SS) for x, y in eyes]
    return im, eyes


def frame(name, w, h, iod, eye_y, mid_x=0.5, star_k=0.175, stars=True):
    """Scale/crop the photo so the inter-eye distance = iod px and the eye line sits at eye_y*h."""
    im, eyes = load(name)
    (x1, y1), (x2, y2) = eyes
    s = iod / math.hypot(x2 - x1, y2 - y1)
    ex, ey = (x1 + x2) / 2 * s, (y1 + y2) / 2 * s
    big = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    left, top = ex - mid_x * w, ey - eye_y * h
    left = min(max(left, 0), big.width - w)
    top = min(max(top, 0), big.height - h)
    out = big.crop((round(left), round(top), round(left) + w, round(top) + h))
    if stars:
        draw_stars(out, [(x * s - round(left), y * s - round(top)) for x, y in eyes], iod * star_k)
    return out


def gradient(w, h, color, top_alpha, bottom_alpha):
    g = Image.new('L', (1, h))
    for y in range(h):
        t = y / (h - 1)
        g.putpixel((0, y), int(top_alpha + (bottom_alpha - top_alpha) * (t ** 1.6)))
    return Image.new('RGB', (w, h), color), g.resize((w, h))


def ornament(d, cx, y, half, color, width=2):
    d.line([(cx - half, y), (cx - 14, y)], fill=color, width=width)
    d.line([(cx + 14, y), (cx + half, y)], fill=color, width=width)
    d.polygon([(cx, y - 7), (cx + 7, y), (cx, y + 7), (cx - 7, y)], fill=color)


def pill(d, cx, cy, label, font, fg, bg=None, outline=None, padx=30, h=58, tracking=4):
    w = font.width(label, tracking) + padx * 2
    box = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
    d.rounded_rectangle(box, radius=h / 2, fill=bg, outline=outline, width=2)
    text(d, (cx, cy + font.fonts[0][0].size * 0.36), label, font, fg, 'c', tracking)


def counter(d, n, total, color):
    f = Font('ms', 500, size=22)
    text(d, (W - 48, 62), f'{n:02d} / {total:02d}', f, color, 'r', 2)


TOTAL = 5

# ---------- slide 1: cover ----------
def slide1():
    img = Image.new('RGB', (W, H), BEIGE)
    d = ImageDraw.Draw(img)
    counter(d, 1, TOTAL, TAUPE)
    f_kicker = Font('ms', 500, size=24)
    text(d, (W / 2, 120), 'БЕТ КҮТІМІ  ·  АҚТАУ', f_kicker, TAUPE, 'c', 6)
    f_title = Font('cg', 500, size=118)
    text(d, (W / 2, 238), 'ФЕЙСМАССАЖ', f_title, BROWN, 'c', 3)
    f_it = Font('cg', 500, 'italic', size=54)
    text(d, (W / 2, 318), 'небәрі 1 сеанстан кейін', f_it, GOLD, 'c')

    pw, ph, gap, top = 470, 780, 20, 380
    lx = (W - 2 * pw - gap) // 2
    for i, name in enumerate(['before', 'after']):
        p = frame(name, pw, ph, iod=205, eye_y=0.40)
        m = Image.new('L', (pw, ph), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, pw - 1, ph - 1], radius=28, fill=255)
        img.paste(p, (lx + i * (pw + gap), top), m)
    d = ImageDraw.Draw(img)
    f_pill = Font('ms', 600, size=24)
    pill(d, lx + pw / 2, top + ph - 50, 'ДО', f_pill, BROWN, bg=CREAM, padx=34)
    pill(d, lx + pw + gap + pw / 2, top + ph - 50, 'ПОСЛЕ', f_pill, WHITE, bg=GOLD, padx=34)

    f_sub = Font('ms', 400, size=27)
    text(d, (W / 2, 1222), 'Көз маңындағы әжімдерге қараңыз', f_sub, BROWN, 'c')
    ornament(d, W / 2, 1262, 150, GOLD)
    f_sw = Font('ms', 500, size=22)
    tw = text(d, (W / 2 - 22, 1310), 'ТОЛЫҒЫРАҚ', f_sw, TAUPE, 'c', 5)
    ax = W / 2 - 22 + tw / 2 + 18
    d.line([(ax, 1302), (ax + 30, 1302)], fill=TAUPE, width=2)
    d.line([(ax + 22, 1295), (ax + 30, 1302), (ax + 22, 1309)], fill=TAUPE, width=2)
    return img


# ---------- slides 2/3: full photo ----------
def slide_full(name, n, label, sub, caption):
    img = frame(name, W, H, iod=300, eye_y=0.40)
    col, mask = gradient(W, 470, (40, 30, 25), 0, 205)
    img.paste(col, (0, H - 470), mask)
    col, mask = gradient(W, 200, (40, 30, 25), 0, 120)
    img.paste(col, (0, 0), mask.transpose(Image.FLIP_TOP_BOTTOM))
    d = ImageDraw.Draw(img)
    counter(d, n, TOTAL, WHITE)
    f_k = Font('ms', 500, size=24)
    text(d, (48, 62), 'ФЕЙСМАССАЖ', f_k, WHITE, 'l', 6)

    f_big = Font('cg', 500, size=150)
    text(d, (64, H - 205), label, f_big, WHITE, 'l', 4)
    f_it = Font('cg', 500, 'italic', size=52)
    lw = Font('cg', 500, size=150).width(label, 4)
    text(d, (64 + lw + 26, H - 210), sub, f_it, (235, 214, 180), 'l')
    d.line([(68, H - 170), (300, H - 170)], fill=GOLD, width=2)
    f_c = Font('ms', 400, size=29)
    for i, line in enumerate(caption):
        text(d, (66, H - 118 + i * 42), line, f_c, WHITE)
    return img


# ---------- slide 4: eye-zone close-up ----------
def slide_eyes():
    img = Image.new('RGB', (W, H), CREAM)
    d = ImageDraw.Draw(img)
    counter(d, 4, TOTAL, TAUPE)
    f_k = Font('ms', 500, size=24)
    text(d, (48, 62), 'ФЕЙСМАССАЖ', f_k, TAUPE, 'l', 6)
    f_t = Font('cg', 500, size=78)
    text(d, (W / 2, 175), 'Көз маңы жақыннан', f_t, BROWN, 'c')
    f_it = Font('cg', 500, 'italic', size=40)
    text(d, (W / 2, 228), 'әжімдердің айырмашылығы', f_it, GOLD, 'c')

    pw, ph = W - 96, 470
    for i, (name, lab) in enumerate([('before', 'ДО'), ('after', 'ПОСЛЕ')]):
        y = 275 + i * (ph + 24)
        p = frame(name, pw, ph, iod=520, eye_y=0.46, star_k=0.165)
        m = Image.new('L', (pw, ph), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, pw - 1, ph - 1], radius=26, fill=255)
        img.paste(p, (48, y), m)
        d = ImageDraw.Draw(img)
        f_pill = Font('ms', 600, size=22)
        if i == 0:
            pill(d, 48 + 30 + 60, y + 46, lab, f_pill, BROWN, bg=CREAM, padx=28, h=52)
        else:
            pill(d, 48 + 30 + 80, y + 46, lab, f_pill, WHITE, bg=GOLD, padx=28, h=52)
    f_s = Font('ms', 400, size=26)
    text(d, (W / 2, 1310), 'Табиғи нәтиже — инъекциясыз, тек қолмен', f_s, BROWN, 'c')
    return img


# ---------- slide 5: CTA ----------
def slide_cta():
    img = Image.new('RGB', (W, H), BEIGE)
    # faded after-photo strip at top
    p = frame('after', W, 640, iod=300, eye_y=0.52)
    col, mask = gradient(W, 640, BEIGE, 0, 255)
    p.paste(col, (0, 0), mask)
    img.paste(p, (0, 0))
    d = ImageDraw.Draw(img)
    counter(d, 5, TOTAL, WHITE)
    ornament(d, W / 2, 690, 170, GOLD)
    f_t = Font('cg', 500, size=104)
    text(d, (W / 2, 810), 'ФЕЙСМАССАЖ', f_t, BROWN, 'c', 3)
    f_it = Font('cg', 500, 'italic', size=50)
    text(d, (W / 2, 880), 'бетіңізге жастық пен жарқырау', f_it, GOLD, 'c')

    f_l = Font('ms', 400, size=30)
    items = ['Әжімдерді жұмсартады', 'Ісінуді кетіреді', 'Бет сопағын тартады', 'Терінің түсін жақсартады']
    for i, it in enumerate(items):
        y = 960 + i * 52
        d.ellipse([330, y - 16, 342, y - 4], fill=GOLD)
        text(d, (362, y), it, f_l, BROWN)
    f_b = Font('ms', 600, size=26)
    pill(d, W / 2, 1255, 'ЖАЗЫЛУ ҮШІН — ДИРЕКТКЕ', f_b, WHITE, bg=BROWN, padx=46, h=78, tracking=3)
    return img


slides = [
    slide1(),
    slide_full('before', 2, 'ДО', 'сеансқа дейін',
               ['Көз маңында ұсақ әжімдер,', 'ісіну және шаршаған көрініс']),
    slide_full('after', 3, 'ПОСЛЕ', '1 сеанстан кейін',
               ['Әжімдер жұмсарды, ісіну кетті,', 'тері сергіп, жарқырап тұр']),
    slide_eyes(),
    slide_cta(),
]
for i, s in enumerate(slides, 1):
    s.save(f'{OUT}/facemassage_{i:02d}.jpg', quality=95)
print('ok')
