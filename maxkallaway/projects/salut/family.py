"""Үшінші видео (14 с): «Балаларыңызды қуантыңыз». python3 family.py preview | video"""
import sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import make as M, extra as X
from make import W, H, YEL, WHT, font, fit, pill, centered, ease, city, layer, paste
X.P['alabai'] = ('АЛАБАЙ', '16 ЗАЛП', 5806, (296, 1612, 772, 2172))
OFF, END, CUT = 4, 14.0, [0, 3.5, 6, 7.5, 9, 10]            # OFF: музыканың басталатын секунды
M.S = [(c + OFF,) for c in CUT]
M.B = [(t + OFF, x, y, k) for t, x, y, k in [(-.35, 540, 760, 1.3), (.5, 230, 640, 1), (1, 860, 700, 1.1), (1.6, 430, 330, 1), (2.2, 760, 800, 1.2), (2.8, 220, 780, 1),
       (3.5, 540, 780, 1.45), (4, 850, 640, 1.1), (4.5, 210, 700, 1.1), (5, 620, 820, 1.2), (10, 540, 330, 1.3), (10.8, 200, 420, 1), (11.5, 880, 380, 1.1), (12.2, 420, 260, 1), (12.9, 760, 450, 1)]]
rng = np.random.default_rng(11); M.BUR = []
for j, (t0, x, y, k) in enumerate(M.B):
    n = 170; a = rng.uniform(0, 2 * np.pi, n); z = rng.uniform(-1, 1, n); r = np.sqrt(1 - z * z) * rng.uniform(.8, 1.05, n) * 420 * k
    M.BUR.append((t0, x, y, np.cos(a) * r, np.sin(a) * r, M.COL[j % 6] * .75 + M.COL[(j + 5) % 6] * .25))

def person(d, x, y, h, coat, hat, up=0, long=False, pom=False, hair=None, scarf=None):
    """Арт жағынан тұрған адам; y — аяғы, h — бойы"""
    u = h / 100; R = lambda a, b, c, e, r, f: d.rounded_rectangle((x + a * u, y - b * u, x + c * u, y - e * u), r * u, fill=f)
    kid = pom; hr = 13 if kid else 8.5; top = 100 - hr * 2; hip = 24 if kid else (22 if long else 42)
    for s in (-1, 1): R(min(s * 2, s * 9), hip + 6, max(s * 2, s * 9), 0, 2, (24, 26, 48)); R(min(s * 1, s * 11), 5, max(s * 1, s * 11), 0, 2, (12, 12, 26))
    sw = 17 if kid else 14.5; bot = sw + (5 if long or kid else 1)
    dark = tuple(int(v * .78) for v in coat)
    for s in (-1, 1):                                          # қолдары
        w = int(7.5 * u if kid else 6.5 * u); sx, sy = x + s * (sw - 3) * u, y - (top - 6) * u
        ex, ey = (x + s * (sw + 11) * u, y - (top + 20) * u) if up in (s, 2) else (x + s * (sw + 4) * u, y - (top - 34 if not kid else top - 30) * u)
        d.line((sx, sy, ex, ey), fill=dark, width=w); q = w * .56; d.ellipse((ex - q, ey - q, ex + q, ey + q), fill=hat); d.ellipse((sx - w / 2, sy - w / 2, sx + w / 2, sy + w / 2), fill=dark)
    d.polygon([(x - sw * u + 4 * u, y - top * u), (x + sw * u - 4 * u, y - top * u), (x + sw * u, y - (top - 6) * u), (x + bot * u, y - hip * u), (x - bot * u, y - hip * u), (x - sw * u, y - (top - 6) * u)], fill=coat)
    d.line((x, y - (top - 8) * u, x, y - hip * u), fill=dark, width=max(2, int(u)))
    cy = y - (100 - hr) * u; rr = hr * u
    if hair: d.rounded_rectangle((x - rr * 1.02, cy - rr * .3, x + rr * 1.02, cy + rr * 2.3), rr * .6, fill=hair)
    d.ellipse((x - rr, cy - rr, x + rr, cy + rr), fill=hair or (70, 46, 36))
    d.pieslice((x - rr * 1.1, cy - rr * 1.15, x + rr * 1.1, cy + rr * 1.15), 180, 360, fill=hat); d.rounded_rectangle((x - rr * 1.15, cy - rr * .22, x + rr * 1.15, cy + rr * .22), rr * .2, fill=tuple(min(255, int(v * 1.25)) for v in hat))
    if pom: d.ellipse((x - rr * .38, cy - rr * 1.65, x + rr * .38, cy - rr * .9), fill=WHT)
    if scarf: d.rounded_rectangle((x - rr * 1.0, cy + rr * .72, x + rr * 1.0, cy + rr * 1.22), rr * .25, fill=scarf)

def scene():
    s = 2; bg = X.night(H, 8).resize((W * s, H * s)); d = ImageDraw.Draw(bg); r = np.random.default_rng(21); x = 0
    while x < W * s:                                           # алыстағы қала
        w, h = int(r.integers(70, 150)) * s, int(r.integers(90, 300)) * s; y0 = 1330 * s - h; d.rectangle((x, y0, x + w, 1500 * s), fill=(17, 21, 56))
        for wx in range(x + 12 * s, x + w - 16 * s, 24 * s):
            for wy in range(y0 + 16 * s, 1330 * s, 30 * s):
                if r.random() < .38: d.rectangle((wx, wy, wx + 9 * s, wy + 13 * s), fill=(214, 164, 84))
        x += w + int(r.integers(0, 14)) * s
    d.ellipse((-700 * s, 1290 * s, 1000 * s, 2700 * s), fill=(150, 166, 214)); d.ellipse((-300 * s, 1330 * s, 1900 * s, 2900 * s), fill=(196, 208, 240))
    P = [(250, 1500, 470, (38, 62, 120), (30, 34, 60), 0, False, False, None, (190, 60, 60)), (455, 1520, 262, (240, 176, 40), (214, 44, 60), 2, False, True, None, (240, 240, 250)),
         (640, 1530, 225, (40, 170, 160), (246, 200, 60), 1, False, True, (60, 36, 28), (240, 90, 110)), (845, 1505, 430, (150, 40, 70), (236, 226, 220), 0, True, False, (52, 30, 26), None)]
    sh = Image.new('L', bg.size, 0); q = ImageDraw.Draw(sh)
    for p in P: w = p[2] * .3; q.ellipse(((p[0] - w) * s, (p[1] - 14) * s, (p[0] + w) * s, (p[1] + 34) * s), fill=110)
    bg.paste((60, 74, 130), (0, 0), sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(bg)
    for a, b, c, *o in P: person(d, a * s, b * s, c * s, *o)
    fg = Image.new('L', bg.size, 0); return bg.resize((W, H), Image.LANCZOS)
SC = scene(); NIGHT = X.night(H, 4)
T = lambda y, t, sz, c: (layer(lambda d: centered(d, y, t, fit(t, sz, 970), c)), y)
A = [T(400, 'БАЛАЛАРЫҢЫЗДЫ', 150, WHT), T(545, 'ҚУАНТЫҢЫЗ!', 170, YEL)]
B2 = [T(400, 'ЖАҢА ЖЫЛ ТҮНІ', 150, WHT), T(545, 'ЕСТЕ ҚАЛСЫН!', 160, YEL)]
HD = [T(355, 'ОТБАСЫҢЫЗБЕН', 130, WHT), T(480, 'ТАМАШАЛАҢЫЗ!', 130, YEL)]
CI, CIs = city(270, 80), city(215, 60)
CON = layer(lambda d: (pill(d, 700, 'WhatsApp', font(56, 'Bold'), (37, 190, 95), WHT, 40, 16), centered(d, 825, M.PHONE, fit(M.PHONE, 140, 980), WHT)))
SAFE = layer(lambda d: pill(d, 1700, 'Салютты тек ересектер жағады!', font(44, 'Bold'), (14, 20, 52), WHT, 40, 20))
SAFE = SAFE.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, 765))   # y=935-ке көтеру
CARDS = [X.card(k, 860, 980) for k in ('alabai', 'emir', 'freaky')]

def frame(t):
    i = max(k for k, c in enumerate(CUT) if t >= c); u = t - CUT[i]
    if i in (0, 1, 5):
        z = 1 + (.05 * t / 3.5 if i == 0 else .10 + .06 * u / 2.5 if i == 1 else .03 * u / 4); w, h = W / z, H / z
        im = SC.resize((W, H), Image.BILINEAR, box=((W - w) / 2, 1500 - 1500 / z, (W + w) / 2, 1500 - 1500 / z + h))
    else: im = NIGHT.copy()
    sp = M.sparks(t + OFF)
    if sp is not None:
        glow = min(1, float(sp.mean()) / 14); a = np.asarray(im, np.float32) * (1 + .22 * glow)      # салют жарығы түседі
        if i in (0, 1, 5): sp = sp * np.interp(np.arange(H), [1120, 1330], [1, .12])[:, None, None]
        im = Image.fromarray(np.clip(a + sp, 0, 255).astype(np.uint8))
    X.snow(im, t)
    if i in (0, 1):
        im.paste(CI, (0, 0), CI)
        for k, (L, y) in enumerate((A, B2)[i]): paste(im, L.copy(), (u - k * .1 + (.3 if i == 0 else .04)) / .22, y)
    elif i < 5:
        im.paste(CIs, (0, 0), CIs)
        for k, (L, y) in enumerate(HD): paste(im, L.copy(), (t - 6 - k * .1 + .04) / .22, y)
        X.stamp(im, CARDS[i - 2], 540, 1070, .72 + .24 * ease(u / .25) + .03 * u, ease(u / .12))
    else:
        im.paste(CI, (0, 0), CI)
        for k, (L, y) in enumerate(A): paste(im, L.copy(), (u - k * .1 + .04) / .22, y)
        paste(im, CON.copy(), (u - .25) / .2, 800); paste(im, SAFE.copy(), (u - .7) / .25, 935)
    return im
def raw(k): return frame(k / 30).tobytes()

if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        sh = Image.new('RGB', (2520, 640))
        for k, t in enumerate((0, 1.4, 4.4, 6.8, 8.5, 9.7, 12.6)): sh.paste(frame(t).resize((360, 640), Image.LANCZOS), (k * 360, 0))
        sh.save('out/preview3.png'); sys.exit()
    M.audio('out/music3.wav')
    ff = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -ss {OFF} -t 14 -i out/music3.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 19 -pix_fmt yuv420p '
        '-colorspace bt709 -color_primaries bt709 -color_trc bt709 -af afade=t=in:d=0.02,loudnorm=I=-14:TP=-1.5 -ar 48000 -ac 2 -c:a aac -b:a 192k -movflags +faststart -t 14 out/salut_target3.mp4'.split(), stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(4) as pool:
        for f in pool.imap(raw, range(420), 6): ff.stdin.write(f)
    ff.stdin.close(); sys.exit(ff.wait())
