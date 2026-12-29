"""Төртінші видео (15 с): шынайы кадрлар. python3 real.py preview | video
src/fw.mp4 — «Free Stock Footage: Fireworks», Mário J.R. Matos, CC BY 4.0 (archive.org/details/royalty-free-stock-footage-fireworks)"""
import sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import make as M
from make import W, H, WHT, YEL, font, fit
FPS, END = 30, 14.0
# басы, соңы, түрі, дерек (видеода — қай секундынан; фотода — камера), мәтін жолдары, y
S = [(0, 2.3, 'v', .25, ['Балаларыңызды', 'қуантыңыз'], 420),
     (2.3, 4.7, 'v', 2.45, ['Жаңа жыл түні', 'есте қалсын'], 420),
     (4.7, 6.3, 'p', (5806, (724, 1250, 1430)), ['Салюттың', 'түрі көп'], 330),
     (6.3, 7.5, 'p', (5805, (625, 1720, 1330)), ['Эмир Бухарский', '13 залп'], 330),
     (7.5, 8.7, 'p', (5808, (692, 1150, 1380)), ['Freaky Lights', '50 залп'], 330),
     (8.7, 9.9, 'p', (5807, (1040, 1150, 1000)), ['Fine View', '20 залп'], 330),
     (9.9, 11.6, 'v', 4.85, None, 0), (11.6, 14, 'v', 8.5, None, 0)]
# нақты гүрсілдер: (түсірілімдегі басы, соңы, видеодағы орны)
BOOM = [(2.9, 5.0, .1), (2.45, 5.0, 2.3), (4.85, 7.0, 9.9), (8.5, 11.0, 11.6)]

def text(fn):
    """Мәтін: рамкасыз, тек жұмсақ көлеңке"""
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(L)); a = L.getchannel('A')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, int(v * 1.1)))); sh.alpha_composite(L); return sh
mid = lambda d, y, t, f, c=WHT: d.text((W / 2, y), t, font=f, fill=c, anchor='mm')
def pin(d, y, size):
    t = 'Ақтау'; f = font(size, 'Bold'); w = f.getlength(t); g = size * .8; x = (W - w - g) / 2; r = size * .27; cx, cy = x + r, y - size * .1
    d.polygon([(cx - r * .92, cy + r * .4), (cx + r * .92, cy + r * .4), (cx, y + size * .42)], fill=(235, 50, 55)); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(235, 50, 55)); d.ellipse((cx - r * .38, cy - r * .38, cx + r * .38, cy + r * .38), fill=WHT)
    d.text((x + g, y), t, font=f, fill=WHT, anchor='lm')
def lab(s):
    def f(d):
        a, b = s[4]; y = s[5]; pin(d, y - 120, 58)
        z = 112 if s[2] != 'p' else 84
        mid(d, y, a, fit(a, z, 940, 'Bold')); mid(d, y + z * 1.2, b, fit(b, z, 940, 'Bold'), WHT if s[2] != 'p' else YEL)
    return text(f)
def cta(d):
    pin(d, 430, 84); mid(d, 590, 'Тапсырыс беру үшін', font(66, 'SemiBold')); mid(d, 672, 'WhatsApp-қа жазыңыз', font(66, 'SemiBold')); mid(d, 810, M.PHONE, fit(M.PHONE, 132, 960, 'Bold'))
    mid(d, 1180, 'Салютты тек ересектер жағады', font(42, 'SemiBold')); mid(d, 1250, 'Салют видеосы: Mário J.R. Matos, CC BY 4.0', font(24, 'Medium'), (190, 190, 190))
L = [lab(s) if s[4] else text(cta) for s in S]

def clip(i):
    n = round((S[i][1] - S[i][0]) * FPS)
    return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', str(S[i][3]), '-i', 'src/fw.mp4', '-vf', f'fps={FPS},crop=1080:1080', '-frames:v', str(n + 2), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
Y0 = 640; e = np.clip(np.minimum(np.arange(1080), 1079 - np.arange(1080)) / 130, 0, 1)[:, None, None]
def sky(p):                               # түнгі аспан: кадрдың өзі өзгеріссіз, үсті-асты қараңғыға сіңеді
    c = np.zeros((H, W, 3), np.uint8); c[Y0:Y0 + 1080] = np.frombuffer(p.stdout.read(1080 * 1080 * 3), np.uint8).reshape(1080, 1080, 3) * e; return Image.fromarray(c)
def shake(t, amp):                        # қолмен түсіргендей сәл тербеліс
    return amp * (math.sin(t * 2.1) + .5 * math.sin(t * 3.7 + 1)), amp * (math.sin(t * 1.7 + 2) + .5 * math.sin(t * 4.3))
YY = np.arange(H, dtype=np.float32)[:, None, None]
def still(i, t):
    s = S[i]; u = (t - s[0]) / (s[1] - s[0]); dx, dy = shake(t, 5)
    n, (cx, cy, w) = s[3]; return M.view(n, (cx + dx, cy + dy, w * (1 - .03 * u)), .60)
def finish(im, i, t):
    s = S[i]; u = t - s[0]; a = np.asarray(im, np.float32)
    top = .6 if s[2] == 'p' else 0
    if top: a = a * (1 - top * np.clip((760 - YY) / 420, 0, 1))
    if i >= 6: a = a * .62
    im = Image.fromarray(a.astype(np.uint8)); p = 1 if i in (0, 7) else min(1, u / .2); T = L[i]
    if p < 1: T = T.copy(); T.putalpha(T.getchannel('A').point(lambda v: int(v * p)))
    im.paste(T, (0, 0), T); return im

if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        sh = Image.new('RGB', (8 * 300, 533))
        for i, s in enumerate(S):
            t = s[0] + .6
            if s[2] == 'v':
                p = clip(i)
                for _ in range(18): im = sky(p)
                p.kill()
            else: im = still(i, t)
            sh.paste(finish(im, i, t).resize((300, 533), Image.LANCZOS), (i * 300, 0))
        sh.save('out/preview4.png'); sys.exit()
    # дыбыс: түсірілімнің өз гүрсілі + ақырын жаңа жылдық әуен
    M.S = [(0,)]; M.B = []; M.audio('out/music4.wav')
    ac = ''.join(f'[2:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={b - a - .4:.2f}:d=0.4,adelay={int(p * 1000)}:all=1[b{k}];' for k, (a, b, p) in enumerate(BOOM))
    fc = f'[0:v]scale=out_color_matrix=bt709:out_range=tv[v];{ac}[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.45[m];[m][b0][b1][b2][b3]amix=5:normalize=0:duration=first,afade=t=out:st=13.3:d=0.7,loudnorm=I=-14:TP=-1.5[a]'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', 'out/music4.wav', '-i', 'src/fw.mp4', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(END), 'out/salut_target4.mp4'], stdin=subprocess.PIPE)
    P = {}
    for k in range(int(END * FPS)):
        t = k / FPS; i = max(j for j, s in enumerate(S) if t >= s[0] - 1e-6)
        if S[i][2] == 'v':
            if i not in P: P[i] = clip(i)
            im = sky(P[i])
        else: im = still(i, t)
        ff.stdin.write(finish(im, i, t).tobytes())
    for p in P.values(): p.kill()
    ff.stdin.close(); sys.exit(ff.wait())
