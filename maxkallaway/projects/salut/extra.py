"""Екінші видео (10 с, таңдау форматы) + 6 баннер. python3 extra.py photos | preview | video"""
import sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import make as M
from make import W, YEL, WHT, RED, font, fit, pill, chips, centered, ease, city
P = {  # атауы, залп, фото, қорап шекарасы (1449 ендік координатада)
 'emir': ('ЭМИР БУХАРСКИЙ', '13 ЗАЛП', 5805, (200, 1250, 1118, 2325)), 'freaky': ('FREAKY LIGHTS', '50 ЗАЛП', 5808, (225, 755, 1160, 1330)),
 'groz': ('ГРОЗДЬЯ САПЕРАВИ', '25 ЗАЛП', 5806, (178, 1000, 755, 1605)), 'fine': ('FINE VIEW', '20 ЗАЛП', 5807, (728, 785, 1430, 1520)),
 'hink': ('ХИНКАЛИ', '20 ЗАЛП', 5806, (770, 990, 1395, 1630)), 'kal': ('KALEIDOSCOPE', '20 ЗАЛП', 5807, (700, 1545, 1300, 2235))}
DARK = (14, 20, 52)

def crop(n, b):
    im = M.IM[n]; k = im.width / 1449; return im.crop([int(v * k) for v in b])
def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); im = im.convert('RGBA'); im.putalpha(m); return im
def card(key, w, h, num=None):
    s = 2; w, h = w * s, h * s; name, shots, n, b = P[key]; lab = int(h * .27); pad = int(w * .025)
    c = Image.new('RGB', (w, h), WHT); d = ImageDraw.Draw(c); bw, bh = w - 2 * pad, h - lab - pad
    src = crop(n, b); bg = ImageOps.fit(src, (bw, bh)).filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .55))
    src = ImageOps.contain(src, (bw, bh), Image.LANCZOS); bg.paste(src, ((bw - src.width) // 2, (bh - src.height) // 2)); c.paste(bg, (pad, pad))
    d.text((w / 2, h - lab * .70), name, font=fit(name, int(lab * .30), w * .9), fill=DARK, anchor='mm')
    d.text((w / 2, h - lab * .30), shots, font=fit(shots, int(lab * .46), w * .9), fill=RED, anchor='mm')
    if num:
        r = int(w * .078); d.ellipse((pad * 2, pad * 2, pad * 2 + 2 * r, pad * 2 + 2 * r), fill=YEL); d.text((pad * 2 + r, pad * 2 + r), str(num), font=font(int(r * 1.35)), fill=DARK, anchor='mm')
    return rounded(c, int(w * .06)).resize((w // s, h // s), Image.LANCZOS)

def night(h, seed=1):
    r = np.random.default_rng(seed); y = np.linspace(0, 1, h)[:, None, None]
    im = Image.fromarray(np.broadcast_to(np.array([24, 34, 96]) * (1 - y) + np.array([8, 10, 32]) * y, (h, W, 3)).astype(np.uint8))
    bo = Image.new('RGB', (W, h)); d = ImageDraw.Draw(bo)
    for _ in range(34):
        x, yy, q = r.integers(0, W), r.integers(0, h), r.integers(8, 42); d.ellipse((x - q, yy - q, x + q, yy + q), fill=tuple(int(v * r.uniform(.1, .4)) for v in (255, 190, 80)))
    return Image.fromarray(np.clip(np.asarray(im, int) + np.asarray(bo.filter(ImageFilter.GaussianBlur(7)), int), 0, 255).astype(np.uint8))
SN = np.random.default_rng(5).uniform(0, 1, (110, 4))
def snow(im, t=0):
    d = ImageDraw.Draw(im)
    for x, y, v, s in SN:
        r = 2 + 4 * s; yy = (y + t * (.05 + .1 * v)) % 1 * im.height; xx = x * W + 18 * math.sin(t * 1.5 + v * 9); c = int(130 + 110 * s); d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(c, c, c))
def contact(d, y):
    pill(d, y, 'WhatsApp', font(44, 'Bold'), (37, 190, 95), WHT, 34, 13); centered(d, y + 92, M.PHONE, fit(M.PHONE, 108, 900), WHT)
def put(im, L): im.paste(L, (0, 0), L)

def photos():
    for h, tag in ((1350, '4x5'), (1920, '9x16')):
        st = h == 1920
        # 1: Эмир, толық фото
        k = 1080 / 1449; im = M.IM[5805].resize((1080, 1920), Image.LANCZOS); im = im if st else im.crop((0, 570, 1080, 1920))
        a = np.asarray(im, np.float32); y = np.arange(h)
        sh = np.interp(y, [0, 780, 960], [.85, .85, 0]) if st else np.interp(y, [0, 290, 400, 1090, 1170, h], [.85, .8, 0, 0, .85, .92])
        im = Image.fromarray((a * (1 - sh[:, None, None])).astype(np.uint8)); d = ImageDraw.Draw(im)
        c, t1, t2, w = (275, 405, 555, 700) if st else (62, 163, 277, 1190)
        put(im, city(c, 72 if st else 50)); centered(d, t1, 'ЖАҢА ЖЫЛҒА', font(120 if st else 92), WHT); centered(d, t2, 'САЛЮТ АЛЫҢЫЗ', fit('САЛЮТ АЛЫҢЫЗ', 140 if st else 116, 960), YEL); contact(d, w)
        im.save(f'out/foto1_{tag}.jpg', quality=94)
        # 2: алты түрі
        im = night(h, 2); snow(im); d = ImageDraw.Draw(im); c, t1, g, w = (275, 400, 490, 1385) if st else (68, 178, 256, 1160)
        put(im, city(c, 64 if st else 52)); centered(d, t1, 'ҚАЙСЫСЫН ТАҢДАЙСЫЗ?', fit('ҚАЙСЫСЫН ТАҢДАЙСЫЗ?', 110, 980), WHT)
        for i, key in enumerate(P):
            q = card(key, 322, 405); im.paste(q, (37 + i % 3 * 342, g + i // 3 * 425), q)
        contact(d, w); im.save(f'out/foto2_{tag}.jpg', quality=94)
        # 3: 50 залп
        im = night(h, 3); snow(im); d = ImageDraw.Draw(im); c, t0, t1, g, t2, w = (275, 390, 535, 660, 1318, 1425) if st else (62, 165, 300, 415, 1068, 1168)
        put(im, city(c, 64 if st else 52)); centered(d, t0, 'FREAKY LIGHTS', font(82), WHT); centered(d, t1, '50 ЗАЛП', font(180), YEL)
        q = rounded(crop(5808, (170, 735, 1215, 1345)).resize((980, 572), Image.LANCZOS), 40)
        d.rounded_rectangle((42, g - 8, 1038, g + 580), 46, fill=WHT); im.paste(q, (50, g), q); chips(d, t2, ['биіктігі 15 м', '35 секунд'])
        contact(d, w); im.save(f'out/foto3_{tag}.jpg', quality=94)

# --- видео 2: дыбысы make.py музыкасының 8–18 с бөлігі, ауысулар соған сай ---
KEYS = ['emir', 'freaky', 'groz', 'fine']; CUT = [2.0, 3.0, 4.5, 5.5, 6.5]; END = 10.0
if sys.argv[1:] and sys.argv[1] != 'photos':
    BIG = [card(k, 860, 980, i + 1) for i, k in enumerate(KEYS)]; SM = [card(k, 440, 425, i + 1) for i, k in enumerate(KEYS)]; TH = [card(k, 235, 270, i + 1) for i, k in enumerate(KEYS)]
    BGN = night(1920, 4); HEAD = M.layer(lambda d: (centered(d, 345, 'ҚАЙ САЛЮТТЫ', fit('ҚАЙ САЛЮТТЫ', 130, 960), WHT), centered(d, 475, 'ТАҢДАЙСЫЗ?', fit('ТАҢДАЙСЫЗ?', 150, 960), YEL)))
    C1, C2 = city(215, 60), city(300, 84); Q1 = M.layer(lambda d: centered(d, 440, 'ТАҢДАДЫҢЫЗ БА?', fit('ТАҢДАДЫҢЫЗ БА?', 130, 960), WHT)); Q2 = M.layer(lambda d: centered(d, 590, 'БІЗГЕ ЖАЗЫҢЫЗ!', fit('БІЗГЕ ЖАЗЫҢЫЗ!', 140, 960), YEL))
    CON = M.layer(lambda d: (pill(d, 740, 'WhatsApp', font(56, 'Bold'), (37, 190, 95), WHT, 40, 16), centered(d, 865, M.PHONE, fit(M.PHONE, 140, 980), WHT)))
    NOTE = M.layer(lambda d: centered(d, 1300, 'Салютты нұсқаулыққа сай қолданыңыз', font(34, 'Medium'), (215, 215, 230)))
def stamp(im, c, cx, cy, s, a=1):
    c = c.resize((max(2, int(c.width * s)), max(2, int(c.height * s))), Image.BILINEAR)
    if a < 1: c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    im.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)
def frame(t):
    im = BGN.copy(); snow(im, t)
    sp = M.sparks(t + 8)
    if sp is not None: im = Image.fromarray(np.clip(np.asarray(im, np.float32) + sp * .8, 0, 255).astype(np.uint8))
    if t < CUT[-1]:
        put(im, C1); put(im, HEAD)
        for i, c in enumerate(SM):
            p = (t - i * .25 + .2) / .25                      # бірінші кадрдан-ақ бірінші карта көрінеді
            if p > 0: stamp(im, c, 310 + i % 2 * 460, 790 + i // 2 * 445, .7 + .3 * ease(p), ease(p))
        if t >= CUT[0]:
            i = next(k for k in range(4) if t < CUT[k + 1]); u = t - CUT[i]
            im = Image.fromarray((np.asarray(im, np.float32) * (1 - .65 * min(1, (t - CUT[0]) / .2))).astype(np.uint8)); put(im, C1); put(im, HEAD)
            stamp(im, BIG[i], 540, 1080, .72 + .24 * ease(u / .25) + .03 * u, ease(u / .12))
    else:
        u = t - CUT[-1]; put(im, C2); M.paste(im, Q1.copy(), (u + .05) / .2, 440); M.paste(im, Q2.copy(), (u - .1) / .2, 590); M.paste(im, CON.copy(), (u - .3) / .2, 850)
        for i, c in enumerate(TH): stamp(im, c, 142 + i * 265, 1100, .8 + .2 * ease((u - .5 - i * .1) / .25), ease((u - .5 - i * .1) / .25))
        M.paste(im, NOTE.copy(), (u - 1) / .25, 1300)
    return im
def raw(k): return frame(k / 30).tobytes()

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'photos': photos()
    elif m == 'preview':
        sh = Image.new('RGB', (2520, 640))
        for k, t in enumerate((0, 1.5, 2.5, 3.8, 5, 6.2, 8.5)): sh.paste(frame(t).resize((360, 640)), (k * 360, 0))
        sh.save('out/preview2.png')
    else:
        M.audio('out/music.wav')
        ff = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -ss 8 -t 10 -i out/music.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 19 -pix_fmt yuv420p '
            '-colorspace bt709 -color_primaries bt709 -color_trc bt709 -af afade=t=in:d=0.02,loudnorm=I=-14:TP=-1.5 -ar 48000 -ac 2 -c:a aac -b:a 192k -movflags +faststart -t 10 out/salut_target2.mp4'.split(), stdin=subprocess.PIPE)
        from multiprocessing import Pool
        with Pool(4) as pool:
            for f in pool.imap(raw, range(300), 6): ff.stdin.write(f)
        ff.stdin.close(); sys.exit(ff.wait())
