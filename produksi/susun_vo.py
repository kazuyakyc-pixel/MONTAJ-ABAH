"""Susun suara latar yang dijana sekali harung (satu fail) ke garis masa video.
Beza dengan `suara.py susun`: jeda dalaman yang terlalu panjang dipendekkan, dan klip yang
lebih panjang daripada slotnya dibenarkan melimpah ke ruang kosong selepasnya (klip seterusnya
diundur sedikit) dan hanya dipercepat sedikit jika perlu. Masa sebenar setiap klip disimpan ke
JSON supaya muzik boleh di-'duck' tepat pada masa suara.
Guna: python3 -I susun_vo.py <folder_klip> <out.wav> <out_masa.json>
"""
import json, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import SLOT

SR = 48000
JEDA_MAKS = 0.50      # jeda dalaman maksimum (s)
SELANG = 0.35         # jarak minimum antara dua klip (s)
TEMPO_MAKS = 1.08     # had percepatan (tidak ketara pada telinga)
HUJUNG = 119.3        # suara mesti tamat sebelum ini

def baca(f):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()

def kemas(x):
    hop = SR // 100
    n = len(x) // hop
    db = 20 * np.log10(np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    bunyi = db > -42
    idx = np.where(bunyi)[0]
    a, b = max(idx[0] - 3, 0), min(idx[-1] + 8, n)   # buang senyap hujung, simpan sedikit ekor
    keping, i = [], a
    while i < b:
        if not bunyi[i]:
            j = i
            while j < b and not bunyi[j]: j += 1
            pjg = (j - i) / 100
            if pjg > JEDA_MAKS and j < b:
                keep = int(JEDA_MAKS * 100)
                keping.append(x[i * hop:(i + keep // 2) * hop]); keping.append(x[(j - keep // 2) * hop:j * hop])
            else:
                keping.append(x[i * hop:j * hop])
            i = j
        else:
            j = i
            while j < b and bunyi[j]: j += 1
            keping.append(x[i * hop:j * hop]); i = j
    y = np.concatenate(keping)
    f = int(0.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f * 4:] *= np.linspace(1, 0, f * 4)
    return y

def tempo(x, t):
    if abs(t - 1) < 1e-3: return x
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", f"atempo={t:.4f}", "-f", "f32le", "-"], input=x.tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32)

folder, out, out_json = sys.argv[1:4]
klip = [kemas(baca(os.path.join(folder, s[0] + ".wav"))) for s in SLOT]
mula_slot = [s[1] for s in SLOT]
had = [mula_slot[i + 1] - SELANG for i in range(len(SLOT) - 1)] + [HUJUNG]

# Laluan 1: percepat hanya klip yang tidak muat walaupun melimpah ke slot seterusnya
t_klip = [1.0] * len(SLOT)
for _ in range(3):
    mula, akhir, pos = [], [], 0
    for i, x in enumerate(klip):
        m = max(mula_slot[i], pos)
        d = len(x) / SR / t_klip[i]
        mula.append(m); akhir.append(m + d); pos = m + d + SELANG
    for i in range(len(SLOT) - 1):
        lewat = akhir[i] + SELANG - (mula_slot[i + 1] + 1.2)    # benarkan klip seterusnya lewat <=1.2 s
        if lewat > 0:
            d = len(klip[i]) / SR
            t_klip[i] = min(TEMPO_MAKS, d / max(d / t_klip[i] - lewat, 0.1))
klip = [tempo(x, t) for x, t in zip(klip, t_klip)]
mula, pos, jadual = [], 0, []
for i, x in enumerate(klip):
    m = max(mula_slot[i], pos); d = len(x) / SR
    mula.append(m); pos = m + d + SELANG
    jadual.append({"id": SLOT[i][0], "mula": round(m, 2), "tamat": round(m + d, 2), "slot": [SLOT[i][1], SLOT[i][2]],
                   "lewat": round(m - SLOT[i][1], 2), "tempo": round(t_klip[i], 3)})
    print(f"{SLOT[i][0]}: {m:6.2f}–{m + d:6.2f}  (slot {SLOT[i][1]:5.1f}–{SLOT[i][2]:5.1f})  lewat {m - SLOT[i][1]:+.2f}s  tempo x{t_klip[i]:.3f}"
          + ("   <-- MELEPASI HAD" if m + d > had[i] + 1.2 else ""))
mix = np.zeros(SR * 120, np.float32)
for m, x in zip(mula, klip):
    a = int(m * SR); b = min(a + len(x), len(mix)); mix[a:b] += x[: b - a]
tmp = out + ".mentah.wav"
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
                "-ac", "2", "-ar", "48000", out], check=True)
os.remove(tmp)
json.dump(jadual, open(out_json, "w"), indent=1)
print("Siap:", out)
