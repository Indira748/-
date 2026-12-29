"""Салют таргет видеосы: 4 фото -> 1080x1920, 30fps, 18 c. Іске қосу: python3 make.py [preview]"""
import sys, subprocess, wave, math
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
W, H, FPS, DUR, SR = 1080, 1920, 30, 18.0, 44100
F = '/usr/share/fonts/opentype/inter/'
font = lambda s, w='Black': ImageFont.truetype(f'{F}Inter-{w}.otf', s)
IM = {}
for n in (5805, 5806, 5807, 5808):
    IM[n] = ImageOps.exif_transpose(Image.open(f'src/{n}.jpg')).convert('RGB')
YEL, WHT, RED = (255, 208, 40), (255, 255, 255), (226, 28, 44)

# басы, соңы, фото, камера (cx, cy, ені) бастапқы -> соңғы (1449 ендік координатада), атауы, үлкен сан, қосымша
S = [
 (0.0,  2.5,  5805, (724, 1288, 1449), (724, 1400, 1300), None, None, None),
 (2.5,  5.0,  5805, (625, 1790, 1400), (625, 1790, 1220), 'ЭМИР БУХАРСКИЙ', '13 ЗАЛП', ['калибр 1.2"', '18–20 секунд']),
 (5.0,  7.0,  5808, (692, 1040, 1400), (692, 1040, 1230), 'FREAKY LIGHTS', '50 ЗАЛП', ['биіктігі 15 м', '35 секунд']),
 (7.0,  8.5,  5808, (740, 1730, 1400), (740, 1730, 1290), 'WONDERFUL', '19 ЗАЛП', ['биіктігі 25 м', '37 секунд']),
 (8.5,  10.0, 5806, (480, 1300, 1000), (480, 1300, 880),  'ГРОЗДЬЯ САПЕРАВИ', '25 ЗАЛП', ['25–30 секунд']),
 (10.0, 11.0, 5806, (1080, 1310, 960), (1080, 1310, 880), 'ХИНКАЛИ', '20 ЗАЛП', ['20–25 секунд']),
 (11.0, 12.5, 5806, (790, 1930, 1200), (790, 1930, 1080), 'АЛАБАЙ', '16 ЗАЛП', ['15–20 секунд']),
 (12.5, 13.5, 5807, (1070, 1150, 1000), (1070, 1150, 900), 'FINE VIEW', '20 ЗАЛП', ['биіктігі 20 м', '20 секунд']),
 (13.5, 14.5, 5807, (1000, 1890, 1000), (1000, 1890, 920), 'KALEIDOSCOPE', '20 ЗАЛП', ['биіктігі 20 м', '22 секунд']),
 (14.5, 18.0, 5807, (724, 1288, 1449), (724, 1288, 1300), None, None, None),
]
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3

def view(n, c, anchor=.58):
    im = IM[n]; k = im.width / 1449; cx, cy, w = c; h = w * 16 / 9
    x = min(max(cx - w / 2, 0), 1449 - w); y = min(max(cy - h * anchor, 0), 2576 - h)
    return im.resize((W, H), Image.BICUBIC, box=(x * k, y * k, (x + w) * k, (y + h) * k))

def grad(top, bot, a0, a1, base=0):
    y = np.arange(H, dtype=np.float32)
    g = np.interp(y, [0, top, bot, H], [a0, a0, a1, a1]) + base
    return np.clip(1 - g, 0, 1)[:, None, None]
SHADE = grad(560, 760, .88, 0)
SHADE_HOOK = grad(720, 960, .80, .04)
SHADE_CTA = np.full((H, 1, 1), .40, np.float32)

def fit(txt, size, maxw, w='Black'):
    while font(size, w).getlength(txt) > maxw: size -= 2
    return font(size, w)

def layer(draw_fn):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(L)); return L

def paste(base, L, p, cy, dy=0):
    """p: 0..1 пайда болу (масштаб + мөлдірлік)"""
    if p <= 0: return base
    e = ease(p); s = 1.25 - .25 * e
    if s > 1.001:
        w, h = W / s, H / s
        L = L.resize((W, H), Image.BILINEAR, box=((W - w) / 2, cy - cy / s, (W - w) / 2 + w, cy - cy / s + h))
    if e < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * e)))
    base.paste(L, (0, 0), L); return base

def centered(d, y, t, f, fill): d.text((W / 2, y), t, font=f, fill=fill, anchor='mm')
def pill(d, y, t, f, fill, col, px=44, py=24):
    w = f.getlength(t); a = f.size
    d.rounded_rectangle((W/2 - w/2 - px, y - a/2 - py, W/2 + w/2 + px, y + a/2 + py), 999, fill=fill)
    centered(d, y, t, f, col)
def chips(d, y, items):
    f = font(46, 'Bold'); ws = [f.getlength(t) + 64 for t in items]; x = (W - sum(ws) - 24 * (len(ws) - 1)) / 2
    for t, w in zip(items, ws):
        d.rounded_rectangle((x, y - 44, x + w, y + 44), 44, fill=(255, 255, 255, 240))
        d.text((x + w / 2, y), t, font=f, fill=(15, 20, 45), anchor='mm'); x += w + 24

L_ = {}
for i, s in enumerate(S):
    if s[5]:
        L_[i, 0] = layer(lambda d: centered(d, 300, s[5], fit(s[5], 92, 960), WHT))
        L_[i, 1] = layer(lambda d: centered(d, 436, s[6], font(176), YEL))
        L_[i, 2] = layer(lambda d: chips(d, 590, s[7]))
HK = [(layer(lambda d: centered(d, 420, 'ЖАҢА ЖЫЛДЫ', fit('ЖАҢА ЖЫЛДЫ', 150, 960), WHT)), 0, 420),
      (layer(lambda d: centered(d, 600, 'САЛЮТПЕН', fit('САЛЮТПЕН', 200, 960), YEL)), .08, 600),
      (layer(lambda d: centered(d, 770, 'ҚАРСЫ АЛЫҢЫЗ!', fit('ҚАРСЫ АЛЫҢЫЗ!', 150, 960), WHT)), .16, 770)]
CT = [(layer(lambda d: centered(d, 470, 'ТҮРІ КӨП,', font(150), WHT)), 0, 470),
      (layer(lambda d: centered(d, 640, 'ТАҢДАУ СІЗДЕ!', fit('ТАҢДАУ СІЗДЕ!', 150, 960), YEL)), .25, 640),
      (layer(lambda d: centered(d, 1244, 'Салютты нұсқаулыққа сай қолданыңыз', font(34, 'Medium'), (225, 225, 230))), .9, 1244)]
BTN = layer(lambda d: pill(d, 880, 'ТАПСЫРЫС БЕРІҢІЗ', fit('ТАПСЫРЫС БЕРІҢІЗ', 84, 800), RED, WHT, 50, 40))
PHONE = open('src/phone.txt').read().strip()   # git-ке кірмейді
def phone(d):
    pill(d, 1022, 'WhatsApp', font(50, 'Bold'), (37, 190, 95), WHT, 36, 14)
    centered(d, 1132, PHONE, fit(PHONE, 130, 960), WHT)
PH = layer(phone)
def city(y, size):
    def f(d):
        t = 'АҚТАУ'; fo = font(size); w = fo.getlength(t); g = size * .95; x = (W - w - g) / 2; r = size * .30; cx, cy = x + r, y - size * .12
        d.rounded_rectangle((x - size * .7, y - size * .82, x + g + w + size * .7, y + size * .82), 999, fill=RED)
        d.polygon([(cx - r * .92, cy + r * .4), (cx + r * .92, cy + r * .4), (cx, y + size * .48)], fill=WHT)   # геобелгі
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHT); d.ellipse((cx - r * .4, cy - r * .4, cx + r * .4, cy + r * .4), fill=RED)
        d.text((x + g, y), t, font=fo, fill=WHT, anchor='lm')
    return layer(f)
CITY = {'hook': city(270, 84), 'item': city(196, 56), 'cta': city(310, 92)}   # қала барлық кадрда тұрады

# --- отшашу бөлшектері ---
rng = np.random.default_rng(7)
COL = np.array([[255, 190, 70], [255, 80, 70], [90, 170, 255], [120, 255, 130], [255, 110, 220], [255, 240, 200]], np.float32)
B = [(0.0, 540, 500, 1.3), (.5, 220, 330, 1), (.9, 860, 380, 1.1), (1.4, 420, 250, 1), (1.8, 760, 620, 1),
     (14.5, 540, 420, 1.35), (15.0, 200, 300, 1), (15.5, 880, 340, 1.1), (16.0, 480, 240, 1), (16.5, 780, 560, 1.1), (17.0, 260, 480, 1.1)]
BUR = []
for j, (t0, x, y, k) in enumerate(B):
    n = 150; a = rng.uniform(0, 2 * np.pi, n); z = rng.uniform(-1, 1, n); r = np.sqrt(1 - z * z) * rng.uniform(.8, 1.05, n) * 420 * k
    BUR.append((t0, x, y, np.cos(a) * r, np.sin(a) * r, COL[j % 6] * .75 + COL[(j + 5) % 6] * .25))
def sparks(t):
    h2, w2 = H // 2, W // 2; buf = np.zeros((h2, w2, 3), np.float32); hit = False
    for t0, x, y, vx, vy, c in BUR:
        a = t - t0
        if not 0 <= a < 1.7: continue
        hit = True
        for q in range(16):
            u = a - q * .016
            if u < 0: break
            d = 1 - math.exp(-2.6 * u); px = (x + vx * d) / 2; py = (y + vy * d + 95 * u * u) / 2
            f = (1 - a / 1.7) ** 1.2 * (1 - q / 16) * 1.5
            tw = 1 if a < .8 else rng.uniform(.3, 1.2, len(vx))
            ix, iy = px.astype(int), py.astype(int); m = (ix >= 0) & (ix < w2 - 1) & (iy >= 0) & (iy < h2 - 1)
            v = (c[None] * f * (tw if np.isscalar(tw) else tw[:, None]) * np.ones((len(vx), 1)))[m]
            for ox, oy in ((0, 0), (1, 0), (0, 1)): np.add.at(buf, (iy[m] + oy, ix[m] + ox), v * .6)
    if not hit: return None
    im = Image.fromarray(np.clip(buf, 0, 255).astype(np.uint8))
    g = np.asarray(im.filter(ImageFilter.GaussianBlur(9)), np.float32) * 1.6 + np.asarray(im, np.float32)
    return np.asarray(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)

BG = {i: view(S[i][2], S[i][3]).filter(ImageFilter.GaussianBlur(14)) for i in (len(S) - 1,)}
def frame(t):
    i = next(k for k, s in enumerate(S) if s[0] <= t < s[1]); a, b, n, c0, c1, name, *_ = S[i]
    u = t - a; p = u / (b - a); last = i == len(S) - 1
    e = .75 * ease(u / .45) + .25 * p                      # тез жақындау, сосын баяу
    im = BG[i] if last else view(n, [x + (y - x) * e for x, y in zip(c0, c1)], .5 if i == 0 else .58)
    ar = np.asarray(im, np.float32) * (SHADE_CTA if last else SHADE_HOOK if i == 0 else SHADE)
    sp = sparks(t)
    if sp is not None: ar = ar + sp * (.8 if i == 0 else .7)
    if i and u < .13: ar = ar + 150 * (1 - u / .13)         # ауысу жарқылы
    im = Image.fromarray(np.clip(ar, 0, 255).astype(np.uint8))
    C = CITY['item' if name else 'hook' if i == 0 else 'cta']; im.paste(C, (0, 0), C)
    if name:
        for k, (dl, cy) in enumerate(((0, 300), (.1, 436), (.25, 590))): paste(im, L_[i, k].copy(), (u - dl + .04) / .22, cy)
    elif i == 0:
        for L, dl, cy in HK: paste(im, L.copy(), (u - dl + .3) / .25, cy)
    else:
        for L, dl, cy in CT: paste(im, L.copy(), (u - dl + .04) / .25, cy)
        paste(im, PH.copy(), (u - .3) / .25, 1100)
        if u > .5:
            s = 1 + .035 * max(0, math.sin((u - .5) * 2 * math.pi)); w, h = W / s, H / s
            Lb = BTN.resize((W, H), Image.BILINEAR, box=((W - w) / 2, 880 - 880 / s, (W + w) / 2, 880 - 880 / s + h))
            paste(im, Lb, (u - .5) / .25, 880)
    return im

def raw(k): return frame(k / FPS).tobytes()

def audio(path):
    N = int(DUR * SR); m = np.zeros(N + SR * 3); r = np.random.default_rng(3)
    def add(t, x, g):
        k = int(t * SR)
        if 0 <= k < N: m[k:k + len(x)] += x[:len(m) - k] * g
    T = lambda d: np.arange(int(d * SR)) / SR
    def lp(x, c):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (f / c) ** 4), len(x))
    t = T(.3); kick = np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 11)
    t = T(.16); ns = r.normal(size=len(t)); clap = (ns - lp(ns, 1200)) * np.exp(-t * 26)
    t = T(.05); ns = r.normal(size=len(t)); hat = (ns - lp(ns, 7000)) * np.exp(-t * 80)
    def note(f, d, dec): t = T(d); return sum(np.sin(2 * np.pi * f * h * t) / h ** 1.6 for h in range(1, 6)) * np.exp(-t * dec) * np.minimum(t * 200, 1)
    mid = lambda n: 440 * 2 ** ((n - 69) / 12)
    # Jingle Bells (J. Pierpont, 1857, қоғамдық игілік), 120 bpm, 1 такт = 2 c; (нота, ұзақтығы бит)
    def bell(f, d=1.6):
        t = T(d); return sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dc) for k, g, dc in ((1, 1, 3), (2, .55, 4.5), (3, .22, 7), (4.2, .16, 11), (5.4, .08, 16))) * np.minimum(t * 400, 1)
    MEL = [(76,1),(76,1),(76,2), (76,1),(76,1),(76,2), (76,1),(79,1),(72,1.5),(74,.5), (76,4),
           (77,1),(77,1),(77,1.5),(77,.5), (77,1),(76,1),(76,1),(76,.5),(76,.5), (79,1),(79,1),(77,1),(74,1), (72,2),(79,1),(84,1)]
    q = 0
    for n, d in MEL:
        add(q * .5, bell(mid(n + 12)), .20); add(q * .5, bell(mid(n)), .22); q += d
    for k, n in enumerate((72, 76, 79, 84, 88, 91)): add(16 + k * .06, bell(mid(n), 2), .16)      # финал
    CH = [(48, 52, 55)] * 4 + [(53, 57, 60), (48, 52, 55), (55, 59, 65), (48, 52, 55)]
    t = T(.12); ns = r.normal(size=len(t)); jing = ((ns - lp(ns, 5000)) * .5 + sum(np.sin(2 * np.pi * f * t) for f in (5230, 6410, 7830, 9170)) * .25) * np.exp(-t * 32) * np.minimum(t * 300, 1)
    for b in range(32):
        q = b * .5; c = CH[b // 4]
        add(q, kick, .55)
        if b % 2: add(q, clap, .18)
        add(q, note(mid((c[0] if b % 2 == 0 else c[0] + 7) - 12), .45, 4), .26)
        for n in c: add(q + .25, note(mid(n + 12), .2, 12), .07)
        for h in range(2): add(q + h * .25, jing, .20 if h == 0 else .12)
    add(16, kick, .7); add(16, note(mid(36), 1.8, 1.8), .3)
    for h in range(12): add(16 + h * .125, jing, .15 * (1 - h / 12))
    def boom(g):
        t = T(1.6); n = r.normal(size=len(t)); x = lp(n, 260) * np.exp(-t * 4) * 3.2 + np.sin(2 * np.pi * 42 * t) * np.exp(-t * 6) * .7
        k = r.random(len(t)) > .9985; cr = np.convolve(k * r.normal(size=len(t)), np.exp(-np.arange(500) / 70), 'same') * np.exp(-((t - .5) / .35) ** 2)
        return (x + cr * .5) * g
    for t0, *_x, k in B: add(t0, boom(k), .26)
    t = T(.35); wh = r.normal(size=len(t)); wh = (wh - lp(wh, 900)) * (t / .35) ** 3
    for s in S[1:]: add(s[0] - .35, wh, .08)
    m = m[:N]; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR)); m = np.tanh(m * 1.1); m *= .89 / abs(m).max()
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    if sys.argv[1:] == ['preview']:
        ts = [.0, 1.2, 4, 6, 8, 9.5, 10.7, 12, 13.2, 14.2, 15.4, 17]; sh = Image.new('RGB', (6 * 360, 2 * 640))
        for k, t in enumerate(ts): sh.paste(frame(t).resize((360, 640)), (k % 6 * 360, k // 6 * 640))
        sh.save('out/preview.png'); sys.exit()
    audio('out/music.wav')
    if sys.argv[1:] == ['audio']:   # тек дыбысты ауыстыру
        sys.exit(subprocess.call('ffmpeg -y -loglevel error -i out/salut_target.mp4 -i out/music.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 '
            '-ar 48000 -ac 2 -c:a aac -b:a 192k -movflags +faststart -t 18 out/tmp.mp4 && mv out/tmp.mp4 out/salut_target.mp4', shell=True))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', 'out/music.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2',
        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', 'out/salut_target.mp4'], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(4) as pool:
        for f in pool.imap(raw, range(int(DUR * FPS)), 6): ff.stdin.write(f)
    ff.stdin.close(); sys.exit(ff.wait())
