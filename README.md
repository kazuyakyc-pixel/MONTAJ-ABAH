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
