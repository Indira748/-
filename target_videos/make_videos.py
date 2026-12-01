"""Generates vertical 1080x1920 ad videos (Reels/Stories) for a cosmetology studio in Aktau.

Usage: python3 make_videos.py   -> writes *.mp4 next to this script.
"""
import math, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
OUT = os.path.dirname(os.path.abspath(__file__))
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
INSTA = "@laila_kendebaeva"


def font(path, size):
    return ImageFont.truetype(path, size)


def gradient(top, bottom):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


def wrap(text, fnt, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split(" "):
            test = (cur + " " + word).strip()
            if fnt.getlength(test) <= maxw:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def text_layer(text, path, size, color, maxw=940, align="center", spacing=1.18, shadow=True, max_lines=None):
    if max_lines is None:
        max_lines = text.count("\n") + 1
    while True:
        fnt = font(path, size)
        lines = wrap(text, fnt, maxw)
        if len(lines) <= max_lines and all(fnt.getlength(l) <= maxw for l in lines):
            break
        size -= 2
    lh = int(size * spacing)
    h = lh * len(lines) + 20
    img = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        lw = fnt.getlength(ln)
        x = (W - lw) / 2 if align == "center" else 90
        if shadow:
            d.text((x + 3, i * lh + 4), ln, font=fnt, fill=(0, 0, 0, 70))
        d.text((x, i * lh), ln, font=fnt, fill=color)
    return img


def pill(text, size, bg, fg, padx=50, pady=26):
    fnt = font(BOLD, size)
    tw = fnt.getlength(text)
    w, h = int(tw + padx * 2), int(size + pady * 2)
    img = Image.new("RGBA", (W, h + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0 = (W - w) // 2
    d.rounded_rectangle([x0 + 4, 10, x0 + w + 4, h + 10], radius=h // 2, fill=(0, 0, 0, 60))
    d.rounded_rectangle([x0, 0, x0 + w, h], radius=h // 2, fill=bg)
    d.text((x0 + padx, pady - size * 0.08), text, font=fnt, fill=fg)
    return img


def gift_icon(size, color, ribbon):
    img = Image.new("RGBA", (W, size + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = W // 2
    s = size
    d.rounded_rectangle([cx - s * .45, s * .38, cx + s * .45, s], radius=12, fill=color)
    d.rounded_rectangle([cx - s * .52, s * .25, cx + s * .52, s * .42], radius=10, fill=color)
    d.rectangle([cx - s * .07, s * .25, cx + s * .07, s], fill=ribbon)
    d.ellipse([cx - s * .40, 0, cx - s * .02, s * .28], outline=ribbon, width=int(s * .07))
    d.ellipse([cx + s * .02, 0, cx + s * .40, s * .28], outline=ribbon, width=int(s * .07))
    return img


def check_list(items, size, color, accent, fit=None):
    while max(font(BOLD, size).getlength(it) for it in (fit or items)) > W - 110 - size * 1.7 - 80:
        size -= 2
    fnt = font(BOLD, size)
    lh = int(size * 1.75)
    img = Image.new("RGBA", (W, lh * len(items) + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, it in enumerate(items):
        y = i * lh
        d.ellipse([110, y, 110 + size * 1.3, y + size * 1.3], fill=accent)
        d.text((110 + size * .27, y + size * .12), "✓", font=fnt, fill=(255, 255, 255))
        d.text((110 + size * 1.7, y + size * .12), it, font=fnt, fill=color)
    return img


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


class Bokeh:
    def __init__(self, seed, color):
        rnd = random.Random(seed)
        self.p = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(40, 170), rnd.uniform(0.2, 0.7),
                   rnd.uniform(0, 6.28)) for _ in range(16)]
        self.color = color

    def draw(self, base, t):
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for x, y, r, sp, ph in self.p:
            yy = (y - t * sp * 60) % (H + 400) - 200
            xx = x + math.sin(t * .6 + ph) * 40
            a = int(40 + 30 * math.sin(t * 1.3 + ph))
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=self.color + (a,))
        ov = ov.filter(ImageFilter.GaussianBlur(18))
        base.alpha_composite(ov)


def render(name, scenes, palette):
    """scenes: list of (duration, [ (layer_img, y, delay, kind) ])"""
    bg = gradient(palette["top"], palette["bottom"]).convert("RGBA")
    bokeh = Bokeh(hash(name) & 0xffff, palette["bokeh"])
    total = sum(s[0] for s in scenes)
    path = os.path.join(OUT, name + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path],
                          stdin=subprocess.PIPE)
    frames = int(total * FPS)
    starts, acc = [], 0
    for s in scenes:
        starts.append(acc)
        acc += s[0]
    for f in range(frames):
        t = f / FPS
        frame = bg.copy()
        bokeh.draw(frame, t)
        # top brand bar + progress
        frame.alpha_composite(BRAND[name.split("_")[0]], (0, 70))
        ImageDraw.Draw(frame).rectangle([0, H - 14, int(W * t / total), H], fill=palette["accent"] + (255,))
        for si, (dur, layers) in enumerate(scenes):
            st = starts[si]
            if not (st - 0.01 <= t < st + dur):
                continue
            lt = t - st
            out = ease((dur - lt) / 0.35) if si < len(scenes) - 1 else 1.0
            for img, y, delay, kind in layers:
                p = ease((lt - delay) / 0.55)
                if p <= 0:
                    continue
                alpha = p * out
                dy = int((1 - p) * 90)
                lay = img
                if kind == "pulse":
                    sc = 1 + 0.04 * math.sin((lt - delay) * 5) if p >= 1 else 0.7 + 0.3 * p
                    lay = img.resize((int(img.width * sc), int(img.height * sc)), Image.LANCZOS)
                    x = (W - lay.width) // 2
                    yy = y - (lay.height - img.height) // 2
                    dy = 0
                else:
                    x, yy = 0, y
                if alpha < 1:
                    lay = lay.copy()
                    a = lay.getchannel("A").point(lambda v: int(v * alpha))
                    lay.putalpha(a)
                frame.alpha_composite(lay, (x, yy + dy))
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", path)


PAL_PLASMA = dict(top=(250, 232, 225), bottom=(214, 160, 160), bokeh=(255, 255, 255),
                  accent=(176, 92, 104), dark=(74, 38, 48), gold=(201, 150, 70))
PAL_CLEAN = dict(top=(232, 244, 246), bottom=(150, 196, 204), bokeh=(255, 255, 255),
                 accent=(46, 128, 140), dark=(22, 58, 66), gold=(201, 150, 70))


def brand_bar(pal, label):
    img = Image.new("RGBA", (W, 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(BOLD, 34)
    txt = label
    tw = f.getlength(txt)
    d.rounded_rectangle([(W - tw) / 2 - 34, 8, (W + tw) / 2 + 34, 78], radius=35, fill=(255, 255, 255, 170))
    d.text(((W - tw) / 2, 22), txt, font=f, fill=pal["dark"])
    return img


BRAND = {}


def plasma(lang):
    P = PAL_PLASMA
    dk, ac = P["dark"] + (255,), P["accent"] + (255,)
    T = {
        "ru": dict(hook="Акне, пигментация,\nтусклая кожа?", hook2="Есть решение!",
                   name="ПЛАЗМОТЕРАПИЯ", sub="Омоложение собственной плазмой — натурально и безопасно",
                   items=["Сужает поры", "Выравнивает тон", "Убирает постакне", "Сияние и упругость"],
                   offer="Плазмотерапия", plus="+ ЧИСТКА ЛИЦА", gift="В ПОДАРОК",
                   price="11 900 ₸", city="г. АКТАУ", cta="Запишитесь в Direct", cta2="Количество мест ограничено!",
                   brand="ЭСТЕТИКА ЛИЦА · АКТАУ"),
        "kz": dict(hook="Безеу, дақтар,\nсолғын тері?", hook2="Шешімі бар!",
                   name="ПЛАЗМОТЕРАПИЯ", sub="Өз плазмаңызбен жасару — табиғи әрі қауіпсіз",
                   items=["Кеуектерді тарылтады", "Тері түсін теңестіреді", "Безеу іздерін кетіреді",
                          "Жарқырау мен серпімділік"],
                   offer="Плазмотерапия", plus="+ БЕТ ТАЗАЛАУ", gift="СЫЙЛЫҚҚА",
                   price="11 900 ₸", city="АҚТАУ ҚАЛАСЫ", cta="Директке жазылыңыз", cta2="Орын саны шектеулі!",
                   brand="БЕТ ЭСТЕТИКАСЫ · АҚТАУ"),
    }[lang]
    name = f"plasma_{lang}"
    BRAND["plasma"] = brand_bar(P, T["brand"])
    scenes = [
        (3.5, [(text_layer(T["hook"], BOLD, 104, dk), 780, 0.1, "up"),
               (text_layer(T["hook2"], SERIF, 92, ac), 1160, 0.9, "up")]),
        (4.5, [(text_layer(T["name"], SERIF, 104, ac), 520, 0.0, "up"),
               (text_layer(T["sub"], REG, 46, dk, maxw=880, max_lines=2), 680, 0.35, "up"),
               (check_list(T["items"][:2], 54, dk, ac, fit=T["items"]), 980, 0.9, "up"),
               (check_list(T["items"][2:], 54, dk, ac, fit=T["items"]), 1170, 1.5, "up")]),
        (4.5, [(text_layer(T["offer"], BOLD, 88, dk), 520, 0.0, "up"),
               (text_layer(T["plus"], BOLD, 80, ac), 650, 0.4, "up"),
               (gift_icon(200, P["gold"] + (255,), ac), 810, 0.8, "pulse"),
               (pill(T["gift"], 64, P["gold"] + (255,), (255, 255, 255)), 1050, 1.1, "up"),
               (pill(T["price"], 130, ac, (255, 255, 255)), 1280, 1.6, "pulse")]),
        (4.0, [(text_layer(T["city"], SERIF, 96, ac), 660, 0.0, "up"),
               (text_layer(T["cta"], BOLD, 72, dk), 860, 0.4, "up"),
               (pill(INSTA, 56, (255, 255, 255, 235), ac), 1060, 0.8, "pulse"),
               (text_layer(T["cta2"], BOLD, 50, ac), 1300, 1.3, "up")]),
    ]
    render(name, scenes, P)


def clean(lang):
    P = PAL_CLEAN
    dk, ac = P["dark"] + (255,), P["accent"] + (255,)
    T = {
        "ru": dict(hook="Чёрные точки?\nРасширенные поры?", hook2="Пора на чистку!",
                   name="ЧИСТКА ЛИЦА", sub="Глубокое профессиональное очищение кожи",
                   items=["Чистые поры", "Без чёрных точек", "Кожа дышит", "Свежий вид сразу"],
                   offer="Чистка лица", only="всего за",
                   price="7 990 ₸", city="г. АКТАУ", cta="Запишитесь в Direct", cta2="Подарите коже свежесть!",
                   brand="ЭСТЕТИКА ЛИЦА · АКТАУ"),
        "kz": dict(hook="Қара нүктелер?\nКеңейген кеуектер?", hook2="Бет тазалау уақыты!",
                   name="БЕТ ТАЗАЛАУ", sub="Теріні терең кәсіби тазалау",
                   items=["Таза кеуектер", "Қара нүктесіз", "Тері тыныс алады", "Бірден сергек көрініс"],
                   offer="Бет тазалау", only="бар болғаны",
                   price="7 990 ₸", city="АҚТАУ ҚАЛАСЫ", cta="Директке жазылыңыз", cta2="Теріңізге сергектік сыйлаңыз!",
                   brand="БЕТ ЭСТЕТИКАСЫ · АҚТАУ"),
    }[lang]
    name = f"clean_{lang}"
    BRAND["clean"] = brand_bar(P, T["brand"])
    scenes = [
        (3.5, [(text_layer(T["hook"], BOLD, 96, dk), 780, 0.1, "up"),
               (text_layer(T["hook2"], SERIF, 88, ac), 1160, 0.9, "up")]),
        (4.5, [(text_layer(T["name"], SERIF, 108, ac), 520, 0.0, "up"),
               (text_layer(T["sub"], REG, 46, dk, maxw=880, max_lines=2), 680, 0.35, "up"),
               (check_list(T["items"][:2], 56, dk, ac, fit=T["items"]), 940, 0.9, "up"),
               (check_list(T["items"][2:], 56, dk, ac, fit=T["items"]), 1135, 1.5, "up")]),
        (4.0, [(text_layer(T["offer"], BOLD, 96, dk), 680, 0.0, "up"),
               (text_layer(T["only"], REG, 60, dk), 860, 0.4, "up"),
               (pill(T["price"], 150, ac, (255, 255, 255)), 1000, 0.8, "pulse")]),
        (4.0, [(text_layer(T["city"], SERIF, 96, ac), 660, 0.0, "up"),
               (text_layer(T["cta"], BOLD, 72, dk), 860, 0.4, "up"),
               (pill(INSTA, 56, (255, 255, 255, 235), ac), 1060, 0.8, "pulse"),
               (text_layer(T["cta2"], BOLD, 50, ac, maxw=900, max_lines=2), 1300, 1.3, "up")]),
    ]
    render(name, scenes, P)


if __name__ == "__main__":
    for lang in ("kz", "ru"):
        plasma(lang)
        clean(lang)
