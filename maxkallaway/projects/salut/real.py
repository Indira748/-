"""Төртінші видео (15 с): шынайы кадрлар. python3 real.py preview | video
src/fw.webm  — «Close-up fireworks during Lunar New Year celebration in Zhongshan, China, 2026», JaydenChao, CC BY 4.0 (Wikimedia Commons)
src/hand.jpg — Jamie Street, CC0 (Unsplash / Wikimedia Commons)"""
import sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import make as M
from make import W, H, WHT, YEL, font, fit
FPS, END = 30, 15.0
# басы, соңы, түрі, дерек (видеода — бастапқы секунд; фотода — камера), мәтін жолдары, y
S = [(0, 3.2, 'v', 0, ['Балаларыңызды', 'қуантыңыз'], 420),
     (3.2, 5.4, 'h', None, ['Жаңа жыл түні', 'есте қалсын'], 420),
     (5.4, 7.4, 'v', 0, ['Отбасыңызбен', 'тамашалаңыз'], 420),
     (7.4, 8.7, 'p', (5805, (625, 1720, 1330)), ['Эмир Бухарский', '13 залп'], 330),
     (8.7, 9.9, 'p', (5806, (790, 1700, 1330)), ['Алабай', '16 залп'], 330),
     (9.9, 11.1, 'p', (5808, (692, 1150, 1380)), ['Freaky Lights', '50 залп'], 330),
     (11.1, 15, 'v', 0, None, 0)]
VS = {0: 4.0, 2: 20.0, 6: 40.0}          # видеоның қай жерінен алынады
CX = {0: .5, 2: .5, 6: .5}               # тік қиманың ортасы (0..1)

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
    mid(d, 1180, 'Салютты тек ересектер жағады', font(42, 'SemiBold')); mid(d, 1250, 'Видео: JaydenChao, CC BY 4.0', font(24, 'Medium'), (190, 190, 190))
L = [lab(s) if s[4] else text(cta) for s in S]
HAND = ImageOps.exif_transpose(Image.open('src/hand.jpg')).convert('RGB')

def clip(i):
    a, b = S[i][:2]; n = round((b - a) * FPS)
    vf = f'fps={FPS},crop=trunc(ih*9/16/2)*2:ih:(iw-ow)*{CX[i]}:0,scale={W}:{H}'
    return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', str(VS[i]), '-i', 'src/fw.webm', '-vf', vf, '-frames:v', str(n + 2), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
def shake(t, amp):                        # қолмен түсіргендей сәл тербеліс
    return amp * (math.sin(t * 2.1) + .5 * math.sin(t * 3.7 + 1)), amp * (math.sin(t * 1.7 + 2) + .5 * math.sin(t * 4.3))
YY = np.arange(H, dtype=np.float32)[:, None, None]
def still(i, t):
    s = S[i]; u = (t - s[0]) / (s[1] - s[0]); dx, dy = shake(t, 5)
    if s[2] == 'h':
        w = HAND.width * (.70 - .04 * u); h = w * 16 / 9; k = HAND.width / 1080
        x = min(max(HAND.width * .47 - w / 2 + dx * k, 0), HAND.width - w); y = min(max(HAND.height * .5 - h / 2 + dy * k, 0), max(0, HAND.height - h)); h = min(h, HAND.height)
        return HAND.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))
    n, (cx, cy, w) = s[3]; return M.view(n, (cx + dx, cy + dy, w * (1 - .03 * u)), .60)
def finish(im, i, t):
    s = S[i]; u = t - s[0]; a = np.asarray(im, np.float32)
    top = .55 if s[2] == 'p' else .25 if s[2] == 'h' else 0
    if top: a = a * (1 - top * np.clip((760 - YY) / 420, 0, 1))
    if i == 6: a = a * .62
    im = Image.fromarray(a.astype(np.uint8)); p = 1 if i == 0 else min(1, u / .2); T = L[i]
    if p < 1: T = T.copy(); T.putalpha(T.getchannel('A').point(lambda v: int(v * p)))
    im.paste(T, (0, 0), T); return im

if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        sh = Image.new('RGB', (7 * 360, 640))
        for i, s in enumerate(S):
            t = s[0] + .9
            if s[2] == 'v':
                p = clip(i); 
                for _ in range(27): b = p.stdout.read(W * H * 3)
                p.kill(); im = Image.frombytes('RGB', (W, H), b)
            else: im = still(i, t)
            sh.paste(finish(im, i, t).resize((360, 640), Image.LANCZOS), (i * 360, 0))
        sh.save('out/preview4.png'); sys.exit()
    # дыбыс: нақты салют дыбысы + ақырын жаңа жылдық әуен
    M.B = []; M.S = [(0,)]; M.audio('out/music4.wav')
    ac = ''.join(f'[1:a]atrim={VS[i]}:{VS[i] + S[i][1] - S[i][0] + .5},asetpts=PTS-STARTPTS,afade=t=in:d=.05,afade=t=out:st={S[i][1] - S[i][0]}:d=.5,adelay={int(S[i][0] * 1000)}:all=1[a{i}];' for i in VS)
    fc = f'[0:v]scale=out_color_matrix=bt709:out_range=tv[v];{ac}[a0][a2][a6]amix=3:normalize=0,loudnorm=I=-16[r];[2:a]volume=.22[m];[r][m]amix=2:normalize=0:duration=longest,afade=t=out:st=14.3:d=.7,loudnorm=I=-14:TP=-1.5[a]'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', 'src/fw.webm', '-i', 'out/music4.wav', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
        '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(END), 'out/salut_target4.mp4'], stdin=subprocess.PIPE)
    P = {}
    for k in range(int(END * FPS)):
        t = k / FPS; i = max(j for j, s in enumerate(S) if t >= s[0] - 1e-6)
        if S[i][2] == 'v':
            P.setdefault(i, clip(i)); im = Image.frombytes('RGB', (W, H), P[i].stdout.read(W * H * 3))
        else: im = still(i, t)
        ff.stdin.write(finish(im, i, t).tobytes())
    for p in P.values(): p.kill()
    ff.stdin.close(); sys.exit(ff.wait())
