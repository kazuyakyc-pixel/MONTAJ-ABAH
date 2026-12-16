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

MULA = 2.6        # suara pertama bermula (degup jantung sebelum itu)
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


def w(i, kata):  # masa mutlak perkataan dalam ayat i
    a, b = cue[i]
    return round(a + (b - a) * pecahan(T[i], kata), 3)


ev = {
    "tajuk": round(cue["S02"][1] + 0.45, 3),
    "petikan": w("S04", "jangan"),
    "kad": w("S06", "Tiga institusi"),
    "kajian": cue["S07"][0],
    "eko": [w("S09", k) for k in ("komuniti", "pendidikan", "dakwah", "khidmat", "ekonomi")],
    "eko0": w("S09", "Ia nadi"),
    "lapor": cue["S11"][0],
    "lulus": w("S11", "diluluskan"),
    "rintis": w("S11", "Dan program"),
    "statistik": [w("S13", "Lima puluh"), w("S13", "Tiga bulan"), w("S13", "Dua sijil")],
    "inilah": cue["S14"][0],
    "spem": w("S14", "Skim"),
    "tahun": w("S16", "menuju"),
    "akhir": cue["S17"][0],
    "selamat": w("S17", "Selamat datang"),
}
ev["boom"] = [ev["tajuk"], ev["petikan"], ev["kad"], ev["lulus"], ev["spem"], ev["akhir"]]
ev["hentak"] = [ev["kajian"]] + ev["statistik"] + [ev["tahun"]]
ev["riser"] = [[round(ev["tajuk"] - 2.2, 3), ev["tajuk"]], [round(ev["spem"] - 3.0, 3), ev["spem"]]]
data = {"total": TOTAL, "cue": cue, "ev": ev, "mod": mod}
json.dump(data, open(out, "w"), indent=1)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cue.js"), "w").write("window.CUE=" + json.dumps(data) + ";\n")
for i in cue: print(i, cue[i])
print("JUMLAH", TOTAL, "s")
