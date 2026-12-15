"""Jana muzik latar instrumental (120 s) untuk montaj SPEM — disintesis sepenuhnya,
jadi bebas hak cipta. Muzik di-'duck' (direndahkan) pada slot suara latar
supaya suara yang dirakam kemudian boleh terus diletakkan di atasnya.

Guna: python3 -I muzik.py <output.wav>
"""
import sys, wave
import numpy as np

SR = 44100
DUR = 120.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(18)

def hz(m):  # nombor nota MIDI -> Hz
    return 440.0 * 2 ** ((m - 69) / 12)

# Progresi D minor: Dm – Bb – F – C  (i – VI – III – VII), 4 s setiap kord
KORD = [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [41, 53, 57, 60, 65], [48, 55, 60, 64, 67]]
KORD_AKHIR = [38, 50, 57, 62, 64, 69]   # Dm(add9) untuk penutup

def env_kord(i, panjang=4.0, xf=1.6):
    """Sampul kord ke-i dengan crossfade lembut."""
    a = i * panjang - xf / 2
    b = (i + 1) * panjang + xf / 2
    e = np.clip((t - a) / xf, 0, 1) * np.clip((b - t) / xf, 0, 1)
    return np.sin(e * np.pi / 2) ** 2

def pad_nada(f, det=0.0018):
    s = np.zeros(N)
    for d in (-det, 0, det):
        ph = rng.uniform(0, 2 * np.pi)
        for h, a in ((1, 1.0), (2, .32), (3, .14), (4, .06)):
            s += a * np.sin(2 * np.pi * f * (1 + d) * h * t + ph * h)
    return s / 3

# ---- lengkung intensiti keseluruhan (0..1) ----
def lengkung(pts):
    x, y = zip(*pts)
    return np.interp(t, x, y)

int_pad = lengkung([(0, 0), (3, .55), (10, .6), (24, .7), (50, .8), (56, .75), (80, .85), (94, 1.0), (100, 1.0), (110, .8), (116, .7), (120, 0)])
int_arp = lengkung([(0, 0), (9.5, 0), (12, .55), (50, .7), (56, .8), (94, 1.0), (100, .9), (110, .5), (117, 0), (120, 0)])
int_bass = lengkung([(0, 0), (24, 0), (28, .5), (56, .7), (94, 1.0), (101, .9), (112, .6), (120, 0)])

pad = np.zeros(N)
bass = np.zeros(N)
nkord = int(np.ceil(112 / 4))
for i in range(nkord):
    k = KORD[i % 4]
    e = env_kord(i)
    for m in k:
        pad += e * pad_nada(hz(m)) * 0.16
    bass += e * np.sin(2 * np.pi * hz(k[0] - 12) * t) * 0.35
# kord penutup dari 110 s
e_akhir = np.clip((t - 109) / 2.5, 0, 1) * np.clip((120 - t) / 6, 0, 1)
for m in KORD_AKHIR:
    pad += e_akhir * pad_nada(hz(m)) * 0.16
bass += e_akhir * np.sin(2 * np.pi * hz(38 - 12) * t) * 0.35
pad *= int_pad
bass *= int_bass

# ---- arpeggio gaya piano / celesta ----
arp = np.zeros(N)
def petik(mula, f, kuat):
    i0 = int(mula * SR)
    L = min(int(3.0 * SR), N - i0)
    if L <= 0:
        return
    tt = np.arange(L) / SR
    nada = (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 3)
            + .12 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt * 5))
    sampul = np.exp(-tt * 1.6) * np.clip(tt / 0.004, 0, 1)
    arp[i0:i0 + L] += kuat * nada * sampul

corak = [0, 2, 3, 4, 3, 2]   # indeks nota dalam kord
langkah = 0.5
mula = 10.0
while mula < 114:
    i = int(mula // 4)
    k = KORD[i % 4] if mula < 110 else KORD_AKHIR[1:]
    n = corak[int((mula - 10) / langkah) % len(corak)] % len(k)
    petik(mula, hz(k[n] + 12), 0.10 * (0.85 + 0.3 * rng.random()))
    mula += langkah
arp *= int_arp

# ---- shimmer tinggi (oktaf atas, sangat lembut) ----
shimmer = (np.sin(2 * np.pi * hz(86) * t) + np.sin(2 * np.pi * hz(81) * t * 1.001)) * 0.012
shimmer *= (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t)) * lengkung([(0, 0), (4, 1), (118, 1), (120, 0)])

# ---- hentakan sinematik (boom) pada titik penting ----
hit = np.zeros(N)
for s, kuat in ((9.4, .55), (50.3, .45), (94.5, .9), (110.6, .7)):
    i0 = int(s * SR); L = int(4 * SR); tt = np.arange(L) / SR
    f = 55 * np.exp(-tt * 0.6) + 32
    ph = 2 * np.pi * np.cumsum(f) / SR
    b = np.sin(ph) * np.exp(-tt * 1.3)
    hiss = rng.standard_normal(L)
    hiss = np.convolve(hiss, np.ones(30) / 30, mode='same') * np.exp(-tt * 3.5) * 0.5
    hit[i0:i0 + L] += kuat * (b + hiss)[: N - i0]
# 'riser' sebelum pendedahan SPEM
r0, r1 = 91.5, 94.5
m = (t > r0) & (t < r1)
riser = np.zeros(N)
riser[m] = rng.standard_normal(m.sum()) * ((t[m] - r0) / (r1 - r0)) ** 2 * 0.10
riser = np.convolve(riser, np.ones(8) / 8, mode='same')

kering = pad + bass + arp + shimmer + hit + riser

# ---- reverb (konvolusi dengan IR hingar menyusut) ----
def reverb(x, dur=3.2, seed=0):
    r = np.random.default_rng(seed)
    L = int(dur * SR); tt = np.arange(L) / SR
    ir = r.standard_normal(L) * np.exp(-tt * 2.2)
    ir = np.convolve(ir, np.ones(6) / 6, mode='same')
    ir /= np.sqrt((ir ** 2).sum())
    n = 1 << int(np.ceil(np.log2(len(x) + L)))
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[: len(x)]
    return y

kiri = 0.72 * kering + 0.55 * reverb(kering, seed=1)
kanan = 0.72 * kering + 0.55 * reverb(kering, seed=2)

# ---- ducking pada slot suara latar (rujuk skrip bertanda masa) ----
SLOT = [(1.5, 9.0), (10.5, 15.0), (16.5, 23.5), (25.0, 33.5), (41.0, 49.0), (51.5, 55.5), (57.0, 65.5),
        (67.0, 74.5), (75.5, 79.8), (81.0, 88.0), (95.0, 100.5), (101.5, 109.5), (111.0, 118.4)]
duck = np.ones(N)
for a, b in SLOT:
    e = np.clip((t - (a - 0.6)) / 0.6, 0, 1) * np.clip(((b + 0.6) - t) / 0.6, 0, 1)
    duck = np.minimum(duck, 1 - 0.38 * e)   # ~ -4 dB
kiri *= duck; kanan *= duck

st = np.stack([kiri, kanan], 1)
st = np.tanh(st / np.abs(st).max() * 1.3) * 0.85   # had lembut
st *= 0.5 / np.sqrt((st ** 2).mean())  * 0.25      # anggaran aras
st = np.clip(st, -0.98, 0.98)

with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype('<i2').tobytes())
print('Siap:', sys.argv[1])
