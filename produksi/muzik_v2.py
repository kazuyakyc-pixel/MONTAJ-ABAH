"""Muzik latar v2 — lebih dinamik: degupan jantung pada hook, 'BOOM' sinematik,
riser, whoosh, taiko sepanjang perjalanan, hi-hat pada statistik dan
pendedahan SPEM yang lebih cerah. Disintesis sepenuhnya (bebas hak cipta).

Semua titik impak dibaca daripada fail garis masa (garis_masa_v2.py), jadi
muzik sentiasa selari dengan suara latar & visual.

Guna: python3 -I muzik_v2.py <garis_masa.json> <output.wav>
"""
import sys, json, wave
import numpy as np

G = json.load(open(sys.argv[1]))
C, E = G['cue'], G['ev']
SR = 44100
DUR = float(G['total'])
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(26)
S = lambda k: C[k][0]
T = lambda k: C[k][1]

def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)

def lengkung(pts):
    x, y = zip(*sorted(pts))
    return np.interp(t, x, y)

def tampal(buf, mula, x, g=1.0):
    i0 = int(mula * SR)
    if i0 >= N:
        return
    if i0 < 0:
        x = x[-i0:]; i0 = 0
    L = min(len(x), N - i0)
    buf[i0:i0 + L] += g * x[:L]

def lpf(x, k):          # penapis laluan rendah ringkas (purata bergerak)
    return np.convolve(x, np.ones(k) / k, mode='same')

def hpf(x, k):
    return x - lpf(x, k)

# ---------------- titik masa utama ----------------
TAJUK, SPEM, AKHIR = E['tajuk'], E['spem'], E['akhir']
H2 = TAJUK - 0.4                      # 'blackout' sebelum tajuk
JALAN0, JALAN1 = S('S05') - .3, T('S12') + .6
EKO0, EKO1 = S('S09') - .2, T('S10') + .4
STAT0 = S('S13') - .3
INILAH = S('S14')
BPM = 92.0
BEAT = 60 / BPM

# ---------------- progresi kord ----------------
GELAP = [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [41, 53, 57, 60, 65], [48, 55, 60, 64, 67]]   # Dm Bb F C
CERAH = [[46, 58, 62, 65, 70], [48, 60, 64, 67, 72], [50, 62, 65, 69, 74], [41, 57, 60, 65, 69]]   # Bb C Dm F (naik)
AKHIRK = [38, 50, 57, 62, 64, 69, 74]

pad = np.zeros(N); bass = np.zeros(N)
def kord(nota, a, b, kuat=0.15, xf=1.2, bs=0.33):
    a0 = max(0.0, a - xf / 2); b0 = min(DUR, b + xf / 2)
    i0, i1 = int(a0 * SR), int(b0 * SR)
    tt = t[i0:i1]
    e = np.clip((tt - a0) / xf, 0, 1) * np.clip((b0 - tt) / xf, 0, 1)
    e = np.sin(e * np.pi / 2) ** 2
    s = np.zeros(len(tt))
    for m in nota:
        f = hz(m)
        for d in (-.0018, 0, .0018):
            ph = rng.uniform(0, 6.28)
            for h, amp in ((1, 1), (2, .3), (3, .12), (4, .05)):
                s += amp * np.sin(2 * np.pi * f * (1 + d) * h * tt + ph * h)
    pad[i0:i1] += e * s / 3 * kuat
    bass[i0:i1] += e * (np.sin(2 * np.pi * hz(nota[0] - 12) * tt) + .25 * np.sin(2 * np.pi * hz(nota[0]) * tt)) * bs

PJ = 6 * BEAT                          # satu kord = 6 ketukan
# hook: dron Dm sahaja
kord([38, 50, 57, 62], 0, H2, kuat=.12, xf=2.5, bs=.25)
x = TAJUK; i = 0
while x < SPEM - 3.0:
    kord(GELAP[i % 4], x, min(x + PJ, SPEM - 3.0), xf=1.0); x += PJ; i += 1
# 'Inilah dia' — gantung pada kord V (A) untuk tegang
kord([45, 52, 57, 61, 64], SPEM - 3.0, SPEM, kuat=.12, xf=.8)
x = SPEM; i = 0
while x < AKHIR:
    kord(CERAH[i % 4], x, min(x + PJ, AKHIR), kuat=.17, xf=.8); x += PJ; i += 1
kord(AKHIRK, AKHIR, DUR, kuat=.17, xf=1.0, bs=.38)

int_pad = lengkung([(0, 0), (2.5, .7), (H2, .9), (H2 + .1, 0), (TAJUK, 0), (TAJUK + .05, .8), (S('S04'), .7),
                    (JALAN0, .75), (STAT0, .9), (INILAH, .6), (SPEM - .1, .8), (SPEM, 1.0), (DUR - 4, .9), (DUR, 0)])
pad *= int_pad; bass *= int_pad

# ---------------- arpeggio ----------------
arp = np.zeros(N)
def petik(mula, f, kuat):
    L = int(2.6 * SR); tt = np.arange(L) / SR
    nada = np.sin(2 * np.pi * f * tt) + .35 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 3) + .1 * np.sin(6 * np.pi * f * tt) * np.exp(-tt * 6)
    tampal(arp, mula, nada * np.exp(-tt * 1.8) * np.clip(tt / .004, 0, 1), kuat)

corak = [0, 2, 3, 4, 3, 2, 4, 3]
x = TAJUK + .2
while x < DUR - 3:
    if INILAH - .2 < x < SPEM:
        x += BEAT / 2; continue
    lajur = CERAH if x >= SPEM else GELAP
    k0 = TAJUK if x < SPEM else SPEM
    k = AKHIRK[1:] if x >= AKHIR else lajur[int((x - k0) // PJ) % 4]
    n = corak[int(round((x - k0) / (BEAT / 2))) % len(corak)] % len(k)
    okt = 24 if x >= SPEM else 12
    petik(x, hz(k[n] + okt), .085 * (.85 + .3 * rng.random()))
    # jalan cerita: lebih rapat (1/4 ketukan) semasa statistik & selepas SPEM
    x += BEAT / 4 if (STAT0 < x < INILAH or SPEM < x < AKHIR) else BEAT / 2
arp *= lengkung([(0, 0), (TAJUK, 0), (TAJUK + .1, .5), (S('S04'), .6), (JALAN0, .8), (EKO0, .55), (EKO1, .8),
                 (STAT0, 1), (INILAH, .4), (SPEM, 1), (AKHIR, .8), (DUR - 2, 0), (DUR, 0)])

# ---------------- dram ----------------
dram = np.zeros(N)
def taiko(mula, kuat, f0=88):
    L = int(.7 * SR); tt = np.arange(L) / SR
    f = f0 * (1 + 1.2 * np.exp(-tt * 28))
    b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 6.5)
    klik = lpf(rng.standard_normal(L), 6) * np.exp(-tt * 60) * .6
    tampal(dram, mula, b + klik, kuat)

def hihat(mula, kuat):
    L = int(.09 * SR); tt = np.arange(L) / SR
    tampal(dram, mula, hpf(rng.standard_normal(L), 4) * np.exp(-tt * 55), kuat)

def jantung(mula, kuat):
    for d, g in ((0, 1), (.2, .7)):
        L = int(.5 * SR); tt = np.arange(L) / SR
        f = 48 * (1 + .6 * np.exp(-tt * 30))
        tampal(dram, mula + d, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9), kuat * g)

# hook: degupan jantung yang semakin laju menuju tajuk
x = 0.6
while x < H2 - .3:
    jantung(x, .55 * min(1, .4 + x / H2))
    x += 1.0 - .35 * (x / H2)
# corak taiko 1 bar (4 ketukan): kedudukan & aksen
CORAK = [(0, 1.0), (1.5, .55), (2, .8), (3, .6), (3.5, .7)]
SEPARUH = [(0, .9), (2.5, .5)]
def bar_dram(a, b, corak, g, hat=False):
    x = a
    while x < b - .05:
        for p, kk in corak:
            if x + p * BEAT < b:
                taiko(x + p * BEAT, g * kk * (.9 + .2 * rng.random()))
        if hat:
            for q in range(16):
                hihat(x + q * BEAT / 4, g * (.22 if q % 4 == 0 else .12))
        x += 4 * BEAT

bar_dram(JALAN0, EKO0, CORAK, .5)
bar_dram(EKO0, EKO1, SEPARUH, .4)
bar_dram(EKO1, STAT0, CORAK, .6)
bar_dram(STAT0, INILAH - .1, CORAK, .75, hat=True)
bar_dram(SPEM, AKHIR - .2, CORAK + [(2.75, .5)], .85, hat=True)
# lengkung fade dram mengikut pengenalan bahagian
dram *= lengkung([(0, 1), (JALAN0, .5), (S('S06'), 1), (DUR, 1)])

# ---------------- boom 'braam', hentakan, riser, whoosh ----------------
fx = np.zeros(N)
def boom(mula, kuat):
    L = int(5 * SR); tt = np.arange(L) / SR
    f = 62 * np.exp(-tt * .7) + 30
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.1)
    braam = np.zeros(L)
    for m in (26, 38, 45, 50):                    # D & A rendah — bunyi 'brass' gelap
        ff = hz(m)
        for h in range(1, 9):
            braam += np.sin(2 * np.pi * ff * h * tt * (1 + .002 * h)) / h
    braam = lpf(braam, 14) * np.exp(-tt * .9) * np.clip(tt / .03, 0, 1) * .35
    hiss = lpf(rng.standard_normal(L), 20) * np.exp(-tt * 4) * .45
    tampal(fx, mula, sub + braam + hiss, kuat)

def hentak(mula, kuat):
    taiko(mula, kuat * 1.2, f0=62)
    L = int(1.5 * SR); tt = np.arange(L) / SR
    tampal(fx, mula, np.sin(2 * np.pi * 41 * tt) * np.exp(-tt * 3.2), kuat * .8)

def riser(a, b, kuat):
    L = int((b - a) * SR); tt = np.arange(L) / SR; p = tt / (b - a)
    n = rng.standard_normal(L)
    terang = hpf(n, 3) * p ** 2 + lpf(n, 12) * p * .6
    f = 180 + 1400 * p ** 2
    sweep = np.sin(2 * np.pi * np.cumsum(f) / SR) * p ** 3 * .25
    tampal(fx, a, (terang + sweep) * p ** 1.5, kuat)

def whoosh(tengah, kuat, d=.9):
    L = int(d * SR); tt = np.arange(L) / SR
    e = np.sin(np.pi * tt / d) ** 3
    n = rng.standard_normal(L)
    a = lpf(n, 4); b = lpf(n, 16)
    w = a * (1 - tt / d) + b * (tt / d)
    tampal(fx, tengah - d / 2, w * e, kuat)

KUAT_BOOM = {TAJUK: 1.0, SPEM: 1.15, AKHIR: .95}
for b in E['boom']:
    boom(b, KUAT_BOOM.get(b, .7))
    whoosh(b - .35, .35)
for h in E['hentak']:
    hentak(h, .55)
for a, b in E['riser']:
    riser(a, b, .32)
for k in ('S05', 'S07', 'S08', 'S09', 'S10', 'S12', 'S13', 'S15', 'S16'):
    whoosh(S(k) - .2, .22)

# ---------------- gabung ----------------
shimmer = (np.sin(2 * np.pi * hz(86) * t) + np.sin(2 * np.pi * hz(81) * t * 1.001)) * .01 \
          * (.5 + .5 * np.sin(2 * np.pi * .11 * t)) * lengkung([(0, 0), (4, 1), (DUR - 2, 1), (DUR, 0)])
muzikal = pad + bass + arp + shimmer

def reverb(x, dur=3.0, seed=0):
    r = np.random.default_rng(seed)
    L = int(dur * SR); tt = np.arange(L) / SR
    ir = lpf(r.standard_normal(L) * np.exp(-tt * 2.3), 6)
    ir /= np.sqrt((ir ** 2).sum())
    n = 1 << int(np.ceil(np.log2(len(x) + L)))
    return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)]

kering = muzikal + dram * .9 + fx
basah_l = reverb(muzikal + .35 * dram + .5 * fx, seed=1)
basah_r = reverb(muzikal + .35 * dram + .5 * fx, seed=2)
L_ = .75 * kering + .5 * basah_l
R_ = .75 * kering + .5 * basah_r
# 'sedutan' senyap sejenak sebelum tajuk (kesan blackout)
sedut = lengkung([(0, 1), (H2 - .05, 1), (H2 + .1, .05), (TAJUK - .02, .05), (TAJUK, 1), (DUR, 1)])
st = np.stack([L_ * sedut, R_ * sedut], 1)
st = np.tanh(st / np.abs(st).max() * 1.6) * .9
st *= .12 / np.sqrt((st ** 2).mean())
st = np.clip(st, -.98, .98)
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype('<i2').tobytes())
print('Siap:', sys.argv[2], f'{DUR:.2f}s')
