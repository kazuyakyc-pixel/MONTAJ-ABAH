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

> Gambar, aset dan video **tidak** dimuat naik ke repo ini kerana repo bersifat *public* dan gambar mengandungi wajah individu.

## Cara render semula

```bash
cd produksi
python3 -I sediakan_aset.py <folder_gambar_drive> assets
python3 -I muzik.py ../output/muzik.wav
node render.js ../output/video_tanpa_audio.mp4 30 1 0 120 3
ffmpeg -i ../output/video_tanpa_audio.mp4 -i ../output/muzik.wav -c:v copy -c:a aac -b:a 192k -shortest ../output/montaj_spem.mp4
```

## Progres

- [x] Konsep & prompt induk
- [x] Semakan & kurasi gambar Google Drive (±70 gambar, 1 zip 15 MB tidak dapat dimuat turun)
- [x] Skrip suara latar bertanda masa (2:00) + SRT
- [x] Muzik latar instrumental
- [x] Render draf 1 (tanpa suara latar) — visual diluluskan 15/12/2026
- [x] Sorotan Abah (Roslan Saad, USAS) disahkan; ayat At-Taubah:18 disemak (Tanzil + Quran.com)
- [ ] Rakaman suara latar (oleh pihak penganjur)
- [ ] Render akhir
