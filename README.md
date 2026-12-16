# Montaj Pembukaan Majlis — SPEM

Video montaj pembukaan (2:00) Majlis Sesi Pendaftaran dan Kursus Induksi Skim Pengkaderan Eksekutif Masjid (SPEM), di bawah Pelan Transformasi Masjid Negeri Perak.

## Kandungan

| Fail | Keterangan |
|------|------------|
| `docs/01-KONSEP-DAN-PROMPT.md` | Prompt induk, konsep, identiti visual |
| `docs/02-SOALAN-PENGESAHAN.md` | Soalan & jawapan pengesahan |
| `skrip/SKRIP-SUARA-LATAR.md` | **Skrip suara latar bertanda masa** + panduan rakaman + sumber fakta |
| `skrip/suara_latar.srt` | Sari kata / panduan masa suara latar (boleh diimport ke editor video) |
| `produksi/montaj.html` | Enjin montaj — garis masa 120 s (HTML/CSS/JS) |
| `produksi/sediakan_aset.py` | Proses gambar mentah → bingkai 1920×1080 bergred warna |
| `produksi/muzik.py` | Jana muzik latar instrumental (disintesis, bebas hak cipta) |
| `produksi/render.js` | Render bingkai demi bingkai (Playwright + ffmpeg) |
| `produksi/jajar.py` | Potong narasi sekali harung (AI Studio) kepada 13 perenggan ikut jeda + anggaran suku kata |
| `produksi/susun_vo.py` | Susun 13 klip pada garis masa (pendekkan jeda panjang, limpahan terkawal, tempo ≤1.08×) |
| `skrip/masa_suara_latar.json` | Masa sebenar setiap klip suara dalam video akhir |

> Gambar, aset dan video **tidak** dimuat naik ke repo ini kerana repo bersifat *public* dan gambar mengandungi wajah individu.

## Cara render semula

```bash
cd produksi
python3 -I sediakan_aset.py <folder_gambar_drive> assets
python3 -I muzik.py ../output/muzik.wav
node render.js ../output/video_tanpa_audio.mp4 30 1 0 120 3
# suara latar (fail penuh dari AI Studio)
python3 -I jajar.py ../output/suara/suara_latar_penuh.wav ../output/suara/klip
python3 -I susun_vo.py ../output/suara/klip ../output/suara/vo.wav ../output/suara/masa_vo.json
# campur: muzik di-'duck' automatik (sidechain) bila suara bercakap
cd ../output
ffmpeg -i muzik.wav -i suara/vo.wav -filter_complex "[1:a]asplit=2[vo][key];[0:a]volume=0.9[m];[m][key]sidechaincompress=threshold=0.025:ratio=3:attack=60:release=700[md];[md][vo]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[a]" -map "[a]" -ac 2 -t 120 audio_akhir.wav
ffmpeg -i video_tanpa_audio.mp4 -i audio_akhir.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 9M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 120 montaj_spem_akhir.mp4
```

## Progres

- [x] Konsep & prompt induk
- [x] Semakan & kurasi gambar Google Drive (±70 gambar, 1 zip 15 MB tidak dapat dimuat turun)
- [x] Skrip suara latar bertanda masa (2:00) + SRT
- [x] Muzik latar instrumental
- [x] Render draf 1 (tanpa suara latar) — visual diluluskan 15/12/2026
- [x] Sorotan Abah (Roslan Saad, USAS) disahkan; ayat At-Taubah:18 disemak (Tanzil + Quran.com)
- [x] Rakaman suara latar — dijana di AI Studio (Gemini TTS), dimuat naik 15/12/2026
- [x] Render akhir 15/12/2026, disahkan penganjur — `montaj_spem_akhir.mp4` (1080p, 120 s, suara + muzik). Video tidak disimpan di repo (repo awam)

## Versi 2 (penambahbaikan selepas maklum balas JK SPEM, 16/12/2026)

Maklum balas yang ditangani: latar suara mendatar, tiada "boom"/wow factor, tiada data statistik, gambar terlalu sedikit, mesej tidak jelas, tulisan kecil & tenggelam, "2026" terpotong.

| Perubahan | Cara |
|---|---|
| Hook 10 s pertama | Kaunter **713 buah masjid** (data terkini penganjur) → montaj pantas 6 gambar → *blackout* → BOOM tajuk "DARI USUL KE TRANSFORMASI" |
| Visual ikut suara | Semua babak & impak dibaca daripada `cue.js` (masa sebenar setiap ayat); muzik guna fail masa yang sama |
| Kurang sebutan tarikh | Tarikh dipapar besar di skrin, tidak dibaca oleh suara latar |
| Lebih gambar & gerak | ±45 aset, potongan pantas, *punch-in*, goncangan kamera & kilatan pada boom, tipografi kinetik |
| Data & statistik | 713 masjid · 16 bulan kajian · 50 peserta · 3 bulan · 2 sijil profesional (kaunter animasi) |
| Gambar FGD | Kapsyen penuh "Ahli Pasukan Kajian Penyelidikan bersama Ahli Focus Group Discussion (FGD)" |
| Infografik ekosistem | Dilukis semula sebagai rajah animasi (5 nod muncul ikut perkataan) |
| Saiz teks | Minimum 26 px (sumber), badan 34–56 px, tajuk 84–150 px, nombor 250–330 px; panel pejal & skrim gelap |
| Suara & muzik | Arahan gaya trailer sinematik untuk AI Studio; muzik: degupan jantung, braam, riser, whoosh, taiko, hi-hat |

| Fail v2 | Keterangan |
|---|---|
| `produksi/skrip_v2.py` | 17 baris skrip (S01–S17) + jeda yang direka |
| `skrip/AI-STUDIO-SALIN-TAMPAL-v2.md` | Arahan gaya + teks untuk dijana di AI Studio |
| `produksi/sediakan_aset_v2.py` | Aset v2 (cover / kad berlatar kabur) |
| `produksi/garis_masa_v2.py` | Garis masa → `cue.js` (anggaran atau tempoh klip sebenar) |
| `produksi/montaj2.html` | Enjin montaj v2 |
| `produksi/muzik_v2.py` | Muzik v2 ikut garis masa |
| `produksi/jajar_v2.py`, `produksi/vo_v2.py` | Pecah narasi penuh → 17 klip, kemas & letak pada garis masa |

```bash
cd produksi
python3 -I sediakan_aset_v2.py
python3 -I jajar_v2.py ../output/suara2/penuh.wav ../output/suara2/mentah
python3 -I vo_v2.py kemas ../output/suara2/mentah ../output/suara2/klip
python3 -I garis_masa_v2.py klip ../output/suara2/klip ../output/garis_masa_v2.json   # tulis cue.js
python3 -I vo_v2.py letak ../output/suara2/klip ../output/garis_masa_v2.json ../output/suara2/vo.wav
python3 -I muzik_v2.py ../output/garis_masa_v2.json ../output/muzik_v2.wav
HTML=montaj2.html node render.js ../output/v2_video.mp4 30 1 0 <total> 3
cd ../output
ffmpeg -i muzik_v2.wav -i suara2/vo.wav -filter_complex "[1:a]aresample=44100,asplit=2[vo][key];[0:a]volume=0.8[m];[m][key]sidechaincompress=threshold=0.08:ratio=2.5:attack=40:release=600[md];[vo]acompressor=threshold=0.2:ratio=2.5:attack=5:release=120[v];[md][v]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[a]" -map "[a]" -ac 2 -t <total> audio_v2_akhir.wav
ffmpeg -i v2_video_akhir.mp4 -i audio_v2_akhir.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 9M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t <total> montaj_spem_v2_akhir.mp4
```

- [x] 16/12/2026: bilangan masjid dikemas kini kepada 713 (data penganjur). Rakaman semula ayat 1 tidak sepadan dengan suara asal, jadi ayat 1 dibiarkan tanpa suara (`SENYAP=S01 python3 -I vo_v2.py letak ...`); kaunter 713 dipapar di skrin. Nama Abah: Roslan Bin Mohd. Saad, Penyelaras Program SPEM-TMNP.
- [x] Render v2 akhir 16/12/2026 — suara Charon (AI Studio), 1:59 (118.8 s), muzik di-*duck* ±14 dB di bawah suara. Video tidak disimpan di repo.
