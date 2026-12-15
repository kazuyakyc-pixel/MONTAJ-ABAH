"""Jajarkan narasi penuh (satu fail) kepada 13 perenggan bila jeda antara perenggan tidak cukup panjang.
Kaedah: kira suku kata setiap perenggan -> anggar tempoh -> pilih 12 titik jeda terbaik (pengaturcaraan dinamik).
Guna: python3 -I jajar.py <fail_penuh.wav> <folder_klip>
"""
import re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suara import SLOT, tempoh

def suku_kata(t):
    t = t.lower()
    t = re.sub(r"(ai|au|oi)", "A", t)
    return len(re.findall(r"[aeiouA]+", t))

fail, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
jumlah = tempoh(fail)
o = subprocess.run(["ffmpeg", "-i", fail, "-af", "silencedetect=noise=-40dB:d=0.5", "-f", "null", "-"], capture_output=True, text=True).stderr
s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]
e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
jeda = [(a, b) for a, b in zip(s, e) if a > 0.3 and b < jumlah - 0.3]
# senyap di awal/hujung
mula_cakap = e[0] if s and s[0] < 0.05 else 0.0
akhir_cakap = s[-1] if s and e[-1] >= jumlah - 0.05 else jumlah

syl = [suku_kata(x[3]) for x in SLOT]
cakap_total = (akhir_cakap - mula_cakap) - sum(b - a for a, b in jeda)
K = len(SLOT)
# titik calon: (indeks jeda); segmen i..j dikira dari hujung jeda kiri ke mula jeda kanan
pts = [(mula_cakap, mula_cakap)] + jeda + [(akhir_cakap, akhir_cakap)]
M = len(pts)
# masa cakap bersih antara titik p dan q
def cakap(p, q):
    d = pts[q][0] - pts[p][1]
    d -= sum(b - a for a, b in pts[p + 1:q])
    return d
jangka = [cakap_total * x / sum(syl) for x in syl]
INF = 1e18
dp = [[INF] * M for _ in range(K + 1)]; dari = [[-1] * M for _ in range(K + 1)]
dp[0][0] = 0
for k in range(1, K + 1):
    for q in range(1, M):
        for p in range(q):
            if dp[k - 1][p] >= INF: continue
            d = cakap(p, q)
            kos = ((d - jangka[k - 1]) / jangka[k - 1]) ** 2
            if q < M - 1:
                kos -= 0.15 * (pts[q][1] - pts[q][0])   # jeda panjang lebih mungkin sempadan
            if dp[k - 1][p] + kos < dp[k][q]:
                dp[k][q] = dp[k - 1][p] + kos; dari[k][q] = p
q = M - 1; potong = []
for k in range(K, 0, -1):
    p = dari[k][q]; potong.append((p, q)); q = p
potong.reverse()
for (p, q), (sid, a, b, teks) in zip(potong, SLOT):
    t0 = pts[p][1] - (0.05 if p else 0); t1 = pts[q][0] + 0.15
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", fail, "-ss", f"{max(0,t0):.3f}", "-to", f"{t1:.3f}", os.path.join(out, sid + ".wav")], check=True)
    print(f"{sid}: {t0:6.2f}–{t1:6.2f}  cakap {cakap(p,q):5.2f}s  jangka {jangka[int(sid[1:])-1]:5.2f}s  slot {b-a:4.1f}s | {teks[:55]}")
