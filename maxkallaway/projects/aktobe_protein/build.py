# Актобе протеиновое выпрямление таргет-видео: карточкалар (PNG), музыка (WAV), ffmpeg монтаж.
import json, os, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = '/tmp/claude-0/s/698058695781/scratchpad'
S = f'{S}/p2'
OUT = f'{S}/cards'; os.makedirs(OUT, exist_ok=True)
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
PINK, WHITE, DARK, YEL = (132, 58, 214), (255, 255, 255), (30, 18, 40), (255, 221, 0)

def emoji(ch, size):
    f = ImageFont.truetype(EMO, 109)
    im = Image.new('RGBA', (160, 160)); ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * size / im.height), size), Image.LANCZOS)

def pill(text, size, fg, bg, emo=None, pad=(38, 22), radius=34, rot=0):
    while True:
        f = ImageFont.truetype(FONT, size)
        l, t, r, b = f.getbbox(text)
        if (r - l) + (size * 1.3 if emo else 0) + pad[0] * 2 <= 1000: break
        size -= 2
    tw, th = r - l, int(size * 0.78)
    e = emoji(emo, int(size * 1.05)) if emo else None
    ew = e.width + 18 if e else 0
    W, H = tw + ew + pad[0] * 2, th + pad[1] * 2
    im = Image.new('RGBA', (W + 40, H + 40))
    sh = Image.new('RGBA', im.size); ImageDraw.Draw(sh).rounded_rectangle((24, 28, W + 24, H + 28), radius, fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, W + 20, H + 20), radius, fill=bg)
    d.text((20 + pad[0] - l, 20 + pad[1] - (f.getbbox('Н')[1])), text, font=f, fill=fg)
    if e: im.alpha_composite(e, (20 + pad[0] + tw + 18, 20 + (H - e.height) // 2))
    return im.rotate(rot, Image.BICUBIC, expand=True) if rot else im

def save(name, im): im.save(f'{OUT}/{name}.png'); return f'{OUT}/{name}.png'

# (файл, басталуы, аяқталуы, y-орталығы, анимация)
C = [
 (save('hook1', pill('СТОП!', 160, WHITE, PINK, '✋', rot=-3)),                     0.00, 1.30, 560, 'pop'),
 (save('hook2a', pill('Мечтаете о гладких', 82, DARK, WHITE)),                     1.30, 4.50, 470, 'pop'),
 (save('hook2b', pill('и блестящих волосах?', 82, WHITE, PINK, '😍')),             1.55, 4.50, 600, 'pop'),
 (save('city', pill('АКТОБЕ', 64, DARK, YEL, '📍')),                              4.60, 8.50, 400, 'pop'),
 (save('pr1', pill('ПРОТЕИНОВОЕ', 112, WHITE, PINK, rot=-2)),                      4.85, 8.50, 545, 'pop'),
 (save('pr2', pill('ВЫПРЯМЛЕНИЕ', 112, DARK, WHITE, '✨', rot=-2)),                5.15, 8.50, 700, 'pop'),
 (save('b1', pill('Уменьшение пушистости', 60, DARK, WHITE, '💎')),                8.65, 13.0, 400, 'slide'),
 (save('b2', pill('Гладкость и мягкость', 60, DARK, WHITE, '💎')),                 9.25, 13.0, 520, 'slide'),
 (save('b3', pill('Красивый блеск', 60, DARK, WHITE, '💎')),                       9.85, 13.0, 640, 'slide'),
 (save('b4', pill('Лёгкое расчёсывание и укладка', 60, DARK, WHITE, '💎')),        10.45, 13.0, 760, 'slide'),
 (save('p1', pill('ЛЮБАЯ ДЛИНА', 70, WHITE, DARK)),                               13.05, 16.5, 450, 'pop'),
 (save('p2', pill('12 000 ₸', 170, DARK, YEL, '🔥', rot=-3)),                      13.30, 16.5, 625, 'pop'),
 (save('p3', pill('Кончики в подарок', 70, WHITE, PINK, '🎁')),                    13.90, 16.5, 800, 'pop'),
 (save('cta0', pill('12 000 ₸ — любая длина', 66, DARK, YEL)),        16.50, 20.3, 380, 'pop'),
 (save('cta1', pill('Актобе', 64, DARK, WHITE, '📍')),                            16.75, 20.3, 510, 'pop'),
 (save('cta2', pill('Записывайтесь в ДИРЕКТ', 64, WHITE, PINK, '👇')),            17.05, 20.3, 640, 'pop'),
 (save('cta3', pill('Места ограничены!', 64, WHITE, DARK, '⏳')),                  17.60, 20.3, 770, 'pop'),
]

# ---------------- музыка: 124 BPM көңілді поп-хаус луп + SFX ----------------
SR, BPM, DUR = 44100, 124, 20.3
N = int(SR * DUR); beat = 60 / BPM; out = np.zeros(N)
rng = np.random.default_rng(7)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N: out[i:j] += g * sig[:j - i]
def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
tt = lambda s: np.arange(int(SR * s)) / SR
kick = np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-tt(0.35) / 0.04)) / SR) * env(int(SR * .35), .001, .13)
clap = rng.normal(size=int(SR * .18)) * env(int(SR * .18), .001, .05)
clap = np.convolve(clap, np.ones(3) / 3, 'same')
hat = np.diff(rng.normal(size=int(SR * .06) + 1)) * env(int(SR * .06), .0005, .015)
ohat = np.diff(rng.normal(size=int(SR * .22) + 1)) * env(int(SR * .22), .001, .07)
n2f = lambda n: 440 * 2 ** ((n - 69) / 12)
def saw(f, s, d=0.25):
    t = tt(s); w = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9))
    return w * env(len(t), .004, d)
chords = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]  # C G Am F
roots = [36, 43, 45, 41]
melody = [72, 74, 76, 79, 76, 74, 72, 74, 71, 72, 74, 76, 72, 0, 69, 72]
bars = int(DUR / (4 * beat)) + 1
EXT = os.environ.get('MUSIC')  # сыртқы трек берілсе, синт-музыка орнына соны қосамыз
for b in (range(0) if EXT else range(bars)):
    t0 = b * 4 * beat; c = chords[b % 4]
    for q in range(4):
        tq = t0 + q * beat
        if tq > 1.3 or q == 0: add(kick, tq, 0.9)          # хук кезінде жеңіл, кейін толық
        if q in (1, 3): add(clap, tq, 0.35)
        add(ohat, tq + beat / 2, 0.12)
        for s in range(4): add(hat, tq + s * beat / 4, 0.05)
        add(saw(n2f(roots[b % 4]) / 2, beat / 2, .12), tq + beat / 2, 0.30)  # offbeat bass
        for n in c: add(saw(n2f(n), .18, .07), tq + beat * 0.5, 0.035)       # stab
        for n in c: add(saw(n2f(n), .18, .07), tq + beat * 0.75, 0.02)
    for k in range(8):
        n = melody[(b % 2) * 8 + k]
        if n and t0 > 1.4: add(np.sin(2 * np.pi * n2f(n) * tt(.2)) * env(int(SR * .2), .003, .09), t0 + k * beat / 2, 0.10)
# SFX: whoosh кадр ауысқанда, ding баға шыққанда, pop карточкаларға
def whoosh(s=0.45):
    x = rng.normal(size=int(SR * s)); t = tt(s)
    x = np.convolve(x, np.ones(25) / 25, 'same'); return x * np.sin(np.pi * t / s) ** 2
for t in (4.5, 8.5, 13.0, 16.5): add(whoosh(), t - 0.25, 0.5)
ding = sum(np.sin(2 * np.pi * f * tt(.9)) * a for f, a in ((1568, 1), (2093, .6), (3136, .25))) * env(int(SR * .9), .002, .3)
add(ding, 13.30, 0.25); add(ding, 16.5, 0.18)
pop = np.sin(2 * np.pi * np.cumsum(500 + 900 * tt(.08) / .08) / SR) * env(int(SR * .08), .001, .03)
for c in C: add(pop, c[1], 0.22)
if EXT:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', os.environ.get('MUSIC_START', '0'), '-t', str(DUR), '-i', EXT,
                          '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.int16).astype(float) / 32768
    m = m / (np.abs(m).max() + 1e-9) * 0.8
    m[:int(SR * .3)] *= np.linspace(0, 1, int(SR * .3))
    out[:len(m)] += m
out[-SR:] *= np.linspace(1, 0, SR)
out = np.tanh(out * (1.1 if EXT else 1.6)) * 0.9
pcm = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
with wave.open(f'{S}/music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ---------------- ffmpeg монтаж ----------------
segs = [f'{S}/seg/s{i}.mp4' for i in range(1, 6)]
args = ['ffmpeg', '-v', 'error', '-y']
for s in segs: args += ['-i', s]
for c in C: args += ['-loop', '1', '-t', f'{c[2]-c[1]:.2f}', '-framerate', '30', '-i', c[0]]
args += ['-i', f'{S}/music.wav']
fc = ''.join(f'[{i}:v]setpts=PTS-STARTPTS,trim=duration={[4.5,4,4.5,3.5,3.8][i]},setsar=1[v{i}];' for i in range(5))
# жеңіл zoom-in әр сегментке
fc += ''.join(f'[v{i}]scale=w=\'trunc(1080*(1+0.06*t/{[4.5,4,4.5,3.5,3.8][i]})/2)*2\':h=-2:eval=frame,crop=1080:1920[z{i}];' for i in range(5))
fc += ''.join(f'[z{i}]' for i in range(5)) + 'concat=n=5:v=1:a=0[base];'
prev = 'base'
for k, (png, st, en, y, an) in enumerate(C):
    i = 5 + k
    if an == 'pop':
        sc = "if(lt(t,0.12),0.4+0.75*t/0.12,if(lt(t,0.22),1.15-0.15*(t-0.12)/0.1,1))"
        fc += f"[{i}:v]format=rgba,scale=w='trunc(iw*{sc}/2)*2':h=-2:eval=frame,fade=in:st=0:d=0.08:alpha=1,fade=out:st={en-st-0.15:.2f}:d=0.15:alpha=1,setpts=PTS+{st}/TB[c{k}];"
        fc += f"[{prev}][c{k}]overlay=x='(W-w)/2':y='{y}-h/2':eof_action=pass:enable='between(t,{st},{en})'[o{k}];"
    else:
        fc += f"[{i}:v]format=rgba,fade=in:st=0:d=0.2:alpha=1,fade=out:st={en-st-0.15:.2f}:d=0.15:alpha=1,setpts=PTS+{st}/TB[c{k}];"
        fc += f"[{prev}][c{k}]overlay=x='(W-w)/2+max(0,1-(t-{st})/0.22)*-700':y='{y}-h/2':eof_action=pass:enable='between(t,{st},{en})'[o{k}];"
    prev = f'o{k}'
fc += f'[{prev}]fade=in:st=0:d=0.15,format=yuv420p[vout]'
args += ['-filter_complex', fc, '-map', '[vout]', '-map', f'{5+len(C)}:a', '-c:v', 'libx264', '-preset', 'medium',
         '-crf', '21', '-profile:v', 'high', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
         f'{S}/' + os.environ.get('OUTNAME', 'aktobe_protein_12000.mp4')]
subprocess.run(args, check=True)
print('done')
