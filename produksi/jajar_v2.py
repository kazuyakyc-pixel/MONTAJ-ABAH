"""Pecahkan narasi penuh AI Studio (satu fail) kepada 17 klip S01..S17 mengikut skrip_v2.
Kaedah sama seperti jajar.py: cari jeda (silencedetect), anggar tempoh setiap baris
daripada suku kata, kemudian pilih 16 titik jeda terbaik dengan pengaturcaraan dinamik.

Guna: python3 -I jajar_v2.py <fail_penuh.wav> <folder_klip>
Seterusnya: python3 -I garis_masa_v2.py klip <folder_klip> <out.json>
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skrip_v2 import BARIS


def suku(t):
    t = t.lower(); t = re.sub(r"(ai|au|oi)", "A", t)
    return len(re.findall(r"[aeiouA]+", t))


def tempoh(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


fail, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
jumlah = tempoh(fail)
o = subprocess.run(["ffmpeg", "-i", fail, "-af", "silencedetect=noise=-40dB:d=0.12", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]
e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
if len(e) < len(s):
    e.append(jumlah)
# gabung senyap bersebelahan (silencedetect kadang-kadang memecah satu jeda kepada dua)
gab = []
for a, b in zip(s, e):
    if gab and a - gab[-1][1] < 0.1:
        gab[-1] = (gab[-1][0], b)
    else:
        gab.append((a, b))
s, e = [a for a, _ in gab], [b for _, b in gab]
jeda = [(a, b) for a, b in zip(s, e) if a > 0.3 and b < jumlah - 0.3 and b - a >= 0.3]
mula_cakap = e[0] if s and s[0] < 0.05 else 0.0
akhir_cakap = s[-1] if s and e[-1] >= jumlah - 0.05 else jumlah

pts = [(mula_cakap, mula_cakap)] + jeda + [(akhir_cakap, akhir_cakap)]
M, K = len(pts), len(BARIS)
if M - 1 < K:
    sys.exit(f"Hanya {M - 1} segmen ditemui untuk {K} baris — pastikan ada jeda antara perenggan.")


def cakap(p, q):
    return pts[q][0] - pts[p][1] - sum(b - a for a, b in pts[p + 1:q])


syl = [suku(b[1]) for b in BARIS]
total = cakap(0, M - 1)
jangka = [total * x / sum(syl) for x in syl]
INF = 1e18
dp = [[INF] * M for _ in range(K + 1)]; dari = [[-1] * M for _ in range(K + 1)]
dp[0][0] = 0
for k in range(1, K + 1):
    for q in range(1, M):
        for p in range(q):
            if dp[k - 1][p] >= INF:
                continue
            kos = ((cakap(p, q) - jangka[k - 1]) / jangka[k - 1]) ** 2
            if q < M - 1:
                kos -= 0.15 * (pts[q][1] - pts[q][0])      # jeda panjang lebih mungkin sempadan baris
            if dp[k - 1][p] + kos < dp[k][q]:
                dp[k][q] = dp[k - 1][p] + kos; dari[k][q] = p
q, potong = M - 1, []
for k in range(K, 0, -1):
    p = dari[k][q]; potong.append((p, q)); q = p
potong.reverse()
for k, ((p, q), (sid, teks, _, _)) in enumerate(zip(potong, BARIS)):
    t0 = max(0, pts[p][1] - 0.05); t1 = min(jumlah, pts[q][0] + 0.15)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", fail, "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}",
                    os.path.join(out, sid + ".wav")], check=True)
    print(f"{sid}: {t0:6.2f}–{t1:6.2f}  cakap {cakap(p, q):5.2f}s  jangka {jangka[k]:5.2f}s | {teks[:55]}")
