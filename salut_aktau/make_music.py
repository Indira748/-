# Жаңажылдық көңілді музыка (синтез, авторлық құқықсыз).
# Әуен: "Jingle Bells" (J. Pierpont, 1857 — қоғамдық игілік).
# Темп 137.14 BPM: 1 такт = 1.75 с → drop 3.5 с-та (видеодағы 2-кадрмен бірге).
# Usage: python3 make_music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
DUR = 25.5
BAR = 1.75
BEAT = BAR / 4
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)


def t_(d): return np.arange(int(SR * d)) / SR
def f(n): return 440.0 * 2 ** ((n - 69) / 12)          # MIDI → Hz
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)


def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    s = sig[:N - i] * gain
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414


def saw(fr, d, det=0.0):
    t = t_(d); ph = (fr * (1 + det)) * t
    return 2 * (ph - np.floor(ph + 0.5))


def env(d, a=0.005, dec=0.2, sus=0.0, rel=0.05):
    t = t_(d); e = np.minimum(t / a, 1.0)
    e = e * (sus + (1 - sus) * np.exp(-t / dec))
    r = int(rel * SR)
    if r and len(e) > r: e[-r:] *= np.linspace(1, 0, r)
    return e


# ---- drums ----
def kick():
    t = t_(0.45)
    fr = 45 + 110 * np.exp(-t / 0.04)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    s = np.sin(ph) * np.exp(-t / 0.18)
    s[:200] += rng.standard_normal(200) * np.linspace(0.6, 0, 200)
    return np.tanh(s * 1.8)


def clap():
    d = 0.25; t = t_(d); n = rng.standard_normal(len(t))
    e = np.exp(-t / 0.07)
    for k in (0.0, 0.011, 0.022):
        i = int(k * SR); e[i:i + 150] += 0.8
    return bp(n, 900, 4500) * e * 0.9


def hat(d=0.05):
    t = t_(d); return hp(rng.standard_normal(len(t)), 7000, 4) * np.exp(-t / (d / 3))


def crash(d=3.0):
    t = t_(d); n = rng.standard_normal(len(t))
    return hp(n, 4000, 2) * np.exp(-t / 0.9) * 0.7


def bells():  # сылдырмақ қоңырау (sleigh bells)
    d = 0.18; t = t_(d); s = np.zeros(len(t))
    for fr in (5300, 6650, 7900, 9400):
        s += np.sin(2 * np.pi * fr * (1 + rng.uniform(-.01, .01)) * t)
    s = s / 4 + hp(rng.standard_normal(len(t)), 6000) * 0.6
    return s * np.exp(-t / 0.045)


def riser(d):
    t = t_(d); n = rng.standard_normal(len(t)); k = (t / d)
    s = bp(n, 300, 1500) * (1 - k) + bp(n, 2000, 9000) * k
    s += saw(200, d) * 0  # орын
    sweep = np.sin(2 * np.pi * np.cumsum(300 + 1500 * k ** 2) / SR) * 0.25
    return (s + sweep) * k ** 2


def boom():  # салют жарылысы
    t = t_(2.0); n = rng.standard_normal(len(t))
    low = lp(n, 180, 2) * np.exp(-t / 0.35) * 3
    crack = np.zeros(len(t))
    for _ in range(40):
        i = int(rng.uniform(0.15, 1.6) * SR); w = int(0.004 * SR)
        crack[i:i + w] += rng.standard_normal(w) * rng.uniform(.2, .6)
    return np.tanh(low) + hp(crack, 2500) * np.exp(-t / 0.8)


# ---- tonal ----
def pluck(n, d):
    fr = f(n); s = saw(fr, d) * 0.5 + saw(fr, d, 0.006) * 0.5 + 0.4 * np.sign(np.sin(2 * np.pi * 2 * fr * t_(d)))
    return lp(s, 5200) * env(d, 0.003, 0.22, 0.25, 0.04)


def pad(notes, d):
    s = np.zeros(int(SR * d))
    for n in notes:
        for det in (-0.012, -0.006, 0, 0.006, 0.012):
            s += saw(f(n), d, det)
    return lp(s / (len(notes) * 5), 2600) * env(d, 0.05, 10, 1.0, 0.1)


def bass(n, d):
    s = saw(f(n), d) + 0.5 * np.sin(2 * np.pi * f(n - 12) * t_(d))
    return lp(s, 900) * env(d, 0.004, 0.12, 0.6, 0.03)


# Әуен: (MIDI, ұзақтығы бітпен). C dur, E5=76.
E, G, C, D, Fn, Gl = 76, 79, 72, 74, 77, 67
A = [(E,1),(E,1),(E,2), (E,1),(E,1),(E,2), (E,1),(G,1),(C,1.5),(D,.5), (E,4),
     (Fn,1),(Fn,1),(Fn,1.5),(Fn,.5), (Fn,1),(E,1),(E,1),(E,.5),(E,.5), (E,1),(D,1),(D,1),(E,1), (D,2),(G,2)]
B = [(Fn,1),(Fn,1),(Fn,1.5),(Fn,.5), (Fn,1),(E,1),(E,1),(E,.5),(E,.5), (G,1),(G,1),(Fn,1),(D,1), (C,4)]
mel = A + B                                   # 12 такт = 21 с
chords = {'C': [60, 64, 67], 'F': [60, 65, 69], 'G': [59, 62, 67]}
prog = ['C', 'C', 'C', 'C', 'F', 'C', 'G', 'G', 'F', 'C', 'G', 'C']
root = {'C': 36, 'F': 41, 'G': 43}

DROP = 2 * BAR          # 3.5 с
END = 12 * BAR          # 21 с

# сайдчейн (кик тұсында басқа дыбыстар сәл басылады)
duck = np.ones(N)
for b in range(int(DROP / BEAT), int(END / BEAT)):
    i = int(b * BEAT * SR); w = int(0.22 * SR)
    duck[i:i + w] = np.minimum(duck[i:i + w], 0.35 + 0.65 * np.linspace(0, 1, w) ** 0.6)

music_L = np.zeros(N); music_R = np.zeros(N)
def addm(sig, start, gain, pan=0.0):
    global L, R
    sL, sR = L, R
    L, R = music_L, music_R
    add(sig, start, gain, pan)
    L, R = sL, sR

# әуен
pos = 0.0
for n, beats in mel:
    d = beats * BEAT
    g = 0.30 if pos >= DROP else 0.30
    sig = pluck(n, d + 0.05)
    if pos < DROP: sig = lp(sig, 3000)
    addm(sig, pos, g, -0.1)
    addm(pluck(n + 12, d + 0.05) * 0.35, pos, g, 0.25)
    addm(sig * 0.35, pos + BEAT * 0.75, g, 0.6)          # delay
    pos += d

# аккордтар + бас
for i, c in enumerate(prog):
    st = i * BAR
    addm(pad(chords[c], BAR + 0.1), st, 0.32 if st >= DROP else 0.40, -0.3)
    addm(pad([x + 12 for x in chords[c]], BAR + 0.1), st, 0.12, 0.3)
    if st >= DROP:
        for k in range(4):
            addm(bass(root[c], BEAT / 2), st + k * BEAT + BEAT / 2, 0.5)
# соңғы аккорд
addm(pad([48, 60, 64, 67, 72], DUR - END) * np.linspace(1, 0, int(SR * (DUR - END))) ** 0.7, END, 0.5)
addm(pluck(84, 3.0), END, 0.35); addm(pluck(79, 3.0), END, 0.25, 0.3)

music_L *= duck; music_R *= duck
L += music_L; R += music_R

# барабандар
for b in range(int(DROP / BEAT), int(END / BEAT)):
    st = b * BEAT
    add(kick(), st, 0.95)
    if b % 4 in (1, 3): add(clap(), st, 0.5, 0.05)
    add(hat(0.12), st + BEAT / 2, 0.22, 0.3)                # ашық хэт офбитте
    add(hat(0.03), st + BEAT / 4, 0.10, -0.3)
    add(hat(0.03), st + 3 * BEAT / 4, 0.10, -0.3)
# сылдырмақ қоңырау — басынан аяғына дейін
for k in range(int(END / (BEAT / 2))):
    st = k * BEAT / 2 + (0.03 if k % 2 else 0)
    add(bells(), st, (0.22 if k % 2 == 0 else 0.13) * (1.6 if st < DROP else 1), 0.4 * (-1) ** k)
# интро: райзер + снейр-ролл, drop-та крэш пен жарылыс
add(riser(DROP), 0, 0.25)
for k in range(16):
    st = BAR + k * BAR / 16
    add(clap(), st, 0.10 + 0.25 * k / 15)
add(crash(), DROP, 0.45); add(boom(), DROP, 0.5)
# фото бөлімінде (14 с) крэш, соңына райзер
add(crash(), 8 * BAR, 0.3)
add(riser(1.75), END - 1.75, 0.22)
add(crash(4.0), END, 0.5); add(boom(), END, 0.6); add(boom(), END + 1.0, 0.4, 0.5)

mix = np.stack([L, R], 1)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
fade = int(0.8 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
from scipy.io import wavfile
wavfile.write(sys.argv[1], SR, (mix * 32767).astype(np.int16))
print('ok', mix.shape)
