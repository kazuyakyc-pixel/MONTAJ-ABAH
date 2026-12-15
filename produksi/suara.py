"""Jana suara latar dengan Gemini TTS dan susun ikut slot masa video.

Kunci API TIDAK disimpan dalam kod: ia disuntik oleh proxy persekitaran
(header x-goog-api-key untuk generativelanguage.googleapis.com).

Guna:
  python3 -I suara.py jana  <model> <suara> <folder_out> [N01,N02,...]
  python3 -I suara.py pecah <fail_penuh.wav> <folder_klip>   # potong audio AI Studio ikut jeda senyap
  python3 -I suara.py susun <folder_klip> <output.wav>
"""
import sys, json, base64, wave, os, urllib.request, subprocess

GAYA = ("Baca dalam Bahasa Melayu Malaysia standard (bukan loghat Indonesia). Nada tenang, hangat, khusyuk "
        "dan berwibawa, seperti pencerita dokumentari untuk majlis rasmi agensi agama Islam. Tempo perlahan. "
        "Beri jeda pendek pada koma dan jeda lebih panjang pada elipsis serta noktah. Jangan dramatik berlebihan.")

# (id, mula_saat, tamat_saat, teks)
SLOT = [
    ("N01", 1.0, 9.4, "Hanyasanya yang layak memakmurkan masjid-masjid Allah itu, ialah orang-orang yang beriman kepada Allah dan hari akhirat."),
    ("N02", 10.5, 15.0, "Masjid… dibina dengan kasih, didirikan dengan doa."),
    ("N03", 16.5, 23.5, "Namun pernah satu peringatan menyentak hati kita: jangan biar masjid jadi monumen sepi."),
    ("N04", 25.0, 33.5, "Pada dua puluh lima Mei, dua ribu dua puluh empat, kebimbangan itu dibawa ke Persidangan Majlis Perundingan Masjid Negeri Perak, sebagai satu usul."),
    ("N05", 41.0, 49.0, "Usul itu disambut. Kumpulan kerja strategik dibentuk, menyatukan Jabatan Agama Islam Perak, Majlis Agama Islam Perak, dan Universiti Sultan Azlan Shah."),
    ("N06", 51.5, 55.5, "Tiga institusi. Satu hala tuju."),
    ("N07", 57.0, 65.5, "Setiap langkah disandarkan pada ilmu. Bersama CIAST dan Jabatan Pembangunan Kemahiran, kajian dijalankan berpandukan Standard Kemahiran Pekerjaan Kebangsaan."),
    ("N08", 67.0, 74.5, "Di sebalik setiap kajian, ada insan yang tidak jemu memberi masa, tenaga dan fikiran."),
    ("N09", 75.5, 79.8, "Dan pada lapan Disember, dua ribu dua puluh lima, laporan kajian dibentangkan."),
    ("N10", 81.0, 88.0, "Pada dua puluh empat Februari, dua ribu dua puluh enam, Program Rintis Pemerkasaan Modal Insan diluluskan."),
    ("N11", 95.0, 100.5, "Dan di barisan hadapannya… Skim Pengkaderan Eksekutif Masjid Negeri Perak."),
    ("N12", 101.5, 109.5, "Hari ini, kader-kader pertama melangkah masuk, membawa amanah agar masjid tidak lagi sepi, tetapi terus hidup dan dimakmurkan."),
    ("N13", 111.0, 118.4, "Bersama melaksana, transformasi ummah terjana. Selamat datang."),
]
SR = 24000


def jana(model, suara, out, pilih=None):
    os.makedirs(out, exist_ok=True)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for sid, a, b, teks in SLOT:
        if pilih and sid not in pilih:
            continue
        badan = {
            "contents": [{"parts": [{"text": f"{GAYA}\n\nTeks:\n{teks}"}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "temperature": 0.7,
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": suara}}},
            },
        }
        req = urllib.request.Request(url, json.dumps(badan).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as r:
            d = json.load(r)
        pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        f = os.path.join(out, sid + ".wav")
        with wave.open(f, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
        print(f"{sid}: {len(pcm) / 2 / SR:5.2f} s (slot {b - a:4.1f} s)", flush=True)


def tempoh(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                       capture_output=True, text=True)
    return float(o.stdout)


def susun(folder, out):
    """Buang senyap hujung, laraskan tempo jika melebihi slot (maks 12%), dan letak pada masa slot."""
    masuk, penapis = [], []
    for i, (sid, a, b, _) in enumerate(SLOT):
        f = os.path.join(folder, sid + ".wav")
        masuk += ["-i", f]
        bersih = f"{folder}/{sid}_bersih.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-af",
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse", bersih], check=True)
        d, ruang = tempoh(bersih), b - a
        tempo = max(1.0, d / ruang)
        nota = ""
        if tempo > 1.12:
            nota = "  <-- MELEBIHI SLOT walaupun dipercepat 12%"
            tempo = 1.12
        print(f"{sid}: {d:5.2f} s / slot {ruang:4.1f} s, tempo x{tempo:.3f}{nota}")
        masuk[-1] = bersih
        penapis.append(f"[{i}:a]atempo={tempo:.4f},adelay={int(a * 1000)}|{int(a * 1000)},aresample=48000[v{i}]")
    gabung = "".join(f"[v{i}]" for i in range(len(SLOT)))
    penapis.append(f"{gabung}amix=inputs={len(SLOT)}:normalize=0,apad=whole_dur=120,"
                   f"loudnorm=I=-16:TP=-1.5:LRA=11[vo]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *masuk, "-filter_complex", ";".join(penapis),
                    "-map", "[vo]", "-ac", "2", "-t", "120", out], check=True)
    print("Siap:", out)


def pecah(fail, out, min_senyap=1.2):
    """Potong satu fail narasi penuh kepada 13 klip berdasarkan jeda senyap terpanjang."""
    import re
    os.makedirs(out, exist_ok=True)
    jumlah = tempoh(fail)
    for ambang in (-40, -35, -45, -30):
        o = subprocess.run(["ffmpeg", "-i", fail, "-af", f"silencedetect=noise={ambang}dB:d={min_senyap}", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        mula = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]
        tamat = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
        jeda = [(a, b) for a, b in zip(mula, tamat) if a > 0.3 and b < jumlah - 0.3]
        if len(jeda) >= len(SLOT) - 1:
            break
    if len(jeda) < len(SLOT) - 1:
        sys.exit(f"Hanya {len(jeda) + 1} potongan dikesan (perlu {len(SLOT)}). Jana setiap perenggan berasingan.")
    jeda = sorted(sorted(jeda, key=lambda j: j[1] - j[0], reverse=True)[: len(SLOT) - 1])
    titik = [0.0] + [(a + b) / 2 for a, b in jeda] + [jumlah]
    for i, (sid, *_r) in enumerate(SLOT):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", fail, "-ss", f"{titik[i]:.3f}", "-to", f"{titik[i + 1]:.3f}",
                        os.path.join(out, sid + ".wav")], check=True)
        print(f"{sid}: {titik[i]:6.2f} – {titik[i + 1]:6.2f} s")


if __name__ == "__main__":
    if sys.argv[1] == "jana":
        jana(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5].split(",") if len(sys.argv) > 5 else None)
    elif sys.argv[1] == "pecah":
        pecah(sys.argv[2], sys.argv[3])
    else:
        susun(sys.argv[2], sys.argv[3])
