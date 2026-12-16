"""Garis masa v2: letak klip suara berturutan (dengan jeda yang direka) dan kira masa
babak serta titik impak (boom, hentakan, riser) untuk visual dan muzik.

Guna:
  python3 -I garis_masa_v2.py anggar <out.json>                 # tempoh dianggar dari skrip
  python3 -I garis_masa_v2.py klip <folder_klip> <out.json>     # tempoh sebenar S01.wav..S17.wav
Hasil: <out.json> dan cue.js (window.CUE) di sebelah montaj2.html.
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skrip_v2 import BARIS

MULA = float(os.environ.get("MULA", 2.6))   # suara pertama bermula (degup jantung sebelum itu)
HUJUNG = 5.5      # tahan selepas ayat terakhir
KADAR = 5.56      # suku kata sesaat (diukur daripada suara v1)


def suku(t):
    t = t.lower(); t = re.sub(r"(ai|au|oi)", "A", t)
    return len(re.findall(r"[aeiouA]+", t))


def berat(t):  # anggaran 'masa' relatif dalam ayat: suku kata + jeda tanda baca
    return suku(t) + t.count("…") * 2.8 + t.count(".") * 1.2 + t.count(",") * 0.8 + t.count(":") * 1.0


def pecahan(teks, kata):
    """Kedudukan relatif (0..1) permulaan `kata` dalam ayat."""
    i = teks.lower().index(kata.lower())
    return berat(teks[:i]) / berat(teks)


def tempoh_anggar():
    return {i: suku(b) / KADAR + b.count("…") * 0.5 + b.count(".") * 0.25 for i, b, _, _ in BARIS}


def tempoh_klip(folder):
    d = {}
    for i, *_ in BARIS:
        o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            os.path.join(folder, i + ".wav")], capture_output=True, text=True).stdout
        d[i] = float(o)
    return d


mod = sys.argv[1]
dur = tempoh_anggar() if mod == "anggar" else tempoh_klip(sys.argv[2])
out = sys.argv[-1]

cue, t = {}, MULA
for i, teks, jeda, _ in BARIS:
    cue[i] = [round(t, 3), round(t + dur[i], 3)]
    t += dur[i] + jeda
TOTAL = round(cue["S17"][1] + HUJUNG, 2)
T = {i: b for i, b, _, _ in BARIS}


JEDA_KLIP = {}
if mod == "klip":   # jeda dalaman setiap klip, untuk 'snap' perkataan selepas tanda baca
    for i, *_ in BARIS:
        o = subprocess.run(["ffmpeg", "-i", os.path.join(sys.argv[2], i + ".wav"), "-af", "silencedetect=noise=-40dB:d=0.15",
                            "-f", "null", "-"], capture_output=True, text=True).stderr
        JEDA_KLIP[i] = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]


def w(i, kata, snap=False):  # masa mutlak perkataan dalam ayat i
    a, b = cue[i]
    t = a + (b - a) * pecahan(T[i], kata)
    if snap and JEDA_KLIP.get(i):
        calon = [a + x for x in JEDA_KLIP[i] if 0.2 < x < b - a - 0.2]
        if calon:
            c = min(calon, key=lambda x: abs(x - t))
            if abs(c - t) < 1.2:
                t = c - 0.03
    return round(t, 3)


ev = {
    "tajuk": round(cue["S02"][1] + 0.45, 3),
    "petikan": w("S04", "jangan", True),
    "kad": w("S06", "Tiga institusi", True),
    "kajian": cue["S07"][0],
    "eko": [w("S09", k) for k in ("komuniti", "pendidikan", "dakwah", "khidmat", "ekonomi")],
    "eko0": w("S09", "Ia nadi", True),
    "lapor": cue["S11"][0],
    "lulus": round(w("S11", "akhirnya", True) + 0.55, 3),
    "rintis": w("S11", "Dan program", True),
    "statistik": [w("S13", "Lima puluh"), w("S13", "Tiga bulan", True), w("S13", "Dua sijil", True)],
    "inilah": cue["S14"][0],
    "spem": w("S14", "Skim", True),
    "tahun": w("S16", "menuju", True),
    "akhir": cue["S17"][0],
    "selamat": w("S17", "Selamat datang", True),
}
ev["boom"] = [ev["tajuk"], ev["petikan"], ev["kad"], ev["lulus"], ev["spem"], ev["akhir"]]
ev["hentak"] = [ev["kajian"]] + ev["statistik"] + [ev["tahun"]]
ev["riser"] = [[round(ev["tajuk"] - 2.2, 3), ev["tajuk"]], [round(ev["spem"] - 3.0, 3), ev["spem"]]]
data = {"total": TOTAL, "cue": cue, "ev": ev, "mod": mod}
json.dump(data, open(out, "w"), indent=1)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cue.js"), "w").write("window.CUE=" + json.dumps(data) + ";\n")
for i in cue: print(i, cue[i])
print("JUMLAH", TOTAL, "s")
