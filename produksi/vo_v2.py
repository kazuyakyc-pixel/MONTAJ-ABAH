"""Suara latar v2: kemaskan klip dan letakkan pada garis masa.

  python3 -I vo_v2.py kemas <folder_klip_mentah> <folder_klip_kemas>
      buang senyap hujung, pendekkan jeda dalaman > 0.6 s, fade ringkas
  python3 -I vo_v2.py letak <folder_klip_kemas> <garis_masa.json> <vo.wav>
      letak setiap S01..S17 tepat pada masa mula cue (hasil garis_masa_v2.py klip)

Aliran penuh:
  jajar_v2.py penuh.wav klip_mentah  ->  vo_v2.py kemas  ->  garis_masa_v2.py klip  ->  vo_v2.py letak
"""
import json, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skrip_v2 import BARIS

SR = 48000
JEDA_MAKS = 0.60


def baca(f):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()


def tulis(f, x, ch=1):
    x = np.clip(x, -1, 1)
    with wave.open(f, "wb") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def kemas(x):
    hop = SR // 100; n = len(x) // hop
    db = 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    bunyi = db > -42
    idx = np.where(bunyi)[0]
    a, b = max(idx[0] - 3, 0), min(idx[-1] + 10, n)
    keping, i = [], a
    while i < b:
        j = i
        while j < b and bunyi[j] == bunyi[i]:
            j += 1
        if not bunyi[i] and (j - i) / 100 > JEDA_MAKS and j < b:
            k = int(JEDA_MAKS * 100) // 2
            keping += [x[i * hop:(i + k) * hop], x[(j - k) * hop:j * hop]]
        else:
            keping.append(x[i * hop:j * hop])
        i = j
    y = np.concatenate(keping)
    f = int(.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-4 * f:] *= np.linspace(1, 0, 4 * f)
    return y


mod = sys.argv[1]
if mod == "kemas":
    src, dst = sys.argv[2:4]
    os.makedirs(dst, exist_ok=True)
    for sid, *_ in BARIS:
        y = kemas(baca(os.path.join(src, sid + ".wav")))
        tulis(os.path.join(dst, sid + ".wav"), y)
        print(f"{sid}: {len(y) / SR:5.2f}s")
elif mod == "letak":
    folder, js, out = sys.argv[2:5]
    g = json.load(open(js))
    vo = np.zeros(int(g["total"] * SR) + SR)
    senyap = set(os.environ.get("SENYAP", "").split(","))   # cth. SENYAP=S01: biar ayat itu tanpa suara
    for sid, *_ in BARIS:
        if sid in senyap:
            print(sid, "dibiarkan senyap"); continue
        y = baca(os.path.join(folder, sid + ".wav"))
        i0 = int(g["cue"][sid][0] * SR)
        vo[i0:i0 + len(y)] += y[:len(vo) - i0]
    tulis(out, vo[:int(g["total"] * SR)])
    print("Siap:", out)
else:
    sys.exit(__doc__)
