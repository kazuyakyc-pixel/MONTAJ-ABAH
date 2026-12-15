# Prompt Gemini TTS — Suara Latar Montaj SPEM

Untuk digunakan di Google AI Studio → **Generate speech** (atau melalui API).

## Tetapan

| Tetapan | Cadangan |
|---------|----------|
| Mode | Single-speaker audio |
| Suara | **Charon** (gaya dokumentari, informatif) — alternatif: **Algieba** (lembut), **Iapetus** (jelas). Dengar sampel dahulu dalam AI Studio; nama suara mungkin berubah. |
| Temperature | Rendah (±0.6–0.8) supaya bacaan konsisten antara klip |

## Arahan gaya (tampal di ruang *Style instructions*)

```
Baca dalam Bahasa Melayu Malaysia standard (bukan loghat Indonesia). Nada tenang, hangat, khusyuk dan berwibawa, seperti pencerita dokumentari untuk majlis rasmi agensi agama Islam. Tempo perlahan, kira-kira dua patah perkataan sesaat. Beri jeda pendek pada tanda koma dan jeda lebih panjang pada elipsis (…) serta noktah. Jangan dramatik berlebihan.
```

## Teks — jana SATU klip bagi setiap baris

Namakan fail ikut nombor (`N01.wav` … `N13.wav`). Had masa = tempoh slot dalam video; klip boleh lebih pendek, jangan lebih panjang.

| Fail | Had | Teks |
|------|-----|------|
| N01 | 8.4 s | Hanyasanya yang layak memakmurkan masjid-masjid Allah itu, ialah orang-orang yang beriman kepada Allah dan hari akhirat. |
| N02 | 4.5 s | Masjid… dibina dengan kasih, didirikan dengan doa. |
| N03 | 7.0 s | Namun pernah satu peringatan menyentak hati kita: jangan biar masjid jadi monumen sepi. |
| N04 | 8.5 s | Pada dua puluh lima Mei, dua ribu dua puluh empat, kebimbangan itu dibawa ke Persidangan Majlis Perundingan Masjid Negeri Perak, sebagai satu usul. |
| N05 | 8.0 s | Usul itu disambut. Kumpulan kerja strategik dibentuk, menyatukan Jabatan Agama Islam Perak, Majlis Agama Islam Perak, dan Universiti Sultan Azlan Shah. |
| N06 | 4.0 s | Tiga institusi. Satu hala tuju. |
| N07 | 8.5 s | Setiap langkah disandarkan pada ilmu. Bersama CIAST dan Jabatan Pembangunan Kemahiran, kajian dijalankan berpandukan Standard Kemahiran Pekerjaan Kebangsaan. |
| N08 | 7.5 s | Di sebalik setiap kajian, ada insan yang tidak jemu memberi masa, tenaga dan fikiran. |
| N09 | 4.3 s | Dan pada lapan Disember, dua ribu dua puluh lima, laporan kajian dibentangkan. |
| N10 | 7.0 s | Pada dua puluh empat Februari, dua ribu dua puluh enam, Program Rintis Pemerkasaan Modal Insan diluluskan. |
| N11 | 5.5 s | Dan di barisan hadapannya… Skim Pengkaderan Eksekutif Masjid Negeri Perak. |
| N12 | 8.0 s | Hari ini, kader-kader pertama melangkah masuk, membawa amanah agar masjid tidak lagi sepi, tetapi terus hidup dan dimakmurkan. |
| N13 | 7.4 s | Bersama melaksana, transformasi ummah terjana. Selamat datang. |

> Nota: Tarikh ditulis dalam perkataan supaya TTS tidak tersalah sebut. Untuk N05, JAIPk/MAIPk ditulis penuh kerana TTS mungkin menyebut singkatan dengan pelik. (Nama penuh rasmi MAIPk ialah *Majlis Agama Islam dan Adat Melayu Perak*. Jika mahu disebut penuh, slot N05 mungkin melebihi 8 saat, jadi ringkaskan bahagian lain.)
>
> Jika N04 terlalu panjang untuk 8.5 s, buang "sebagai satu usul".
