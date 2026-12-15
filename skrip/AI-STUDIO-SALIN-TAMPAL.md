# Salin-Tampal untuk Google AI Studio → Generate Speech

## Langkah

1. Buka AI Studio → **Generate speech** → pilih model TTS.
2. Mode: **Single-speaker audio**. Suara: **Charon** (cadangan). Dengar sampel dahulu; alternatif **Algieba** atau **Iapetus**.
3. Tampal **Kotak 1** di ruang *Style instructions*.
4. Tampal **Kotak 2** di ruang teks utama.
5. Tekan **Run** dan dengar. Jika ada perkataan tersalah sebut, jana semula.
6. Muat turun audio, kemudian muat naik ke folder Google Drive yang sama dengan nama **`suara_latar_penuh.wav`**.

Saya akan potong audio ikut jeda dan letakkan setiap perenggan pada slot masanya dalam video.

---

### Kotak 1 — Style instructions

```
Baca dalam Bahasa Melayu Malaysia standard, bukan loghat Indonesia. Suara lelaki yang tenang, hangat, khusyuk dan berwibawa, seperti pencerita dokumentari untuk majlis rasmi agensi agama Islam. Tempo perlahan dan tenang. Jeda pendek pada koma, jeda lebih panjang pada elipsis dan noktah. Jangan dramatik berlebihan. Sangat penting: berhenti senyap selama tiga saat penuh di antara setiap perenggan.
```

### Kotak 2 — Teks

```
Hanyasanya yang layak memakmurkan masjid-masjid Allah itu, ialah orang-orang yang beriman kepada Allah dan hari akhirat.

Masjid… dibina dengan kasih, didirikan dengan doa.

Namun pernah satu peringatan menyentak hati kita: jangan biar masjid jadi monumen sepi.

Pada dua puluh lima Mei, dua ribu dua puluh empat, kebimbangan itu dibawa ke Persidangan Majlis Perundingan Masjid Negeri Perak, sebagai satu usul.

Usul itu disambut. Kumpulan kerja strategik dibentuk, menyatukan Jabatan Agama Islam Perak, Majlis Agama Islam Perak, dan Universiti Sultan Azlan Shah.

Tiga institusi. Satu hala tuju.

Setiap langkah disandarkan pada ilmu. Bersama CIAST dan Jabatan Pembangunan Kemahiran, kajian dijalankan berpandukan Standard Kemahiran Pekerjaan Kebangsaan.

Di sebalik setiap kajian, ada insan yang tidak jemu memberi masa, tenaga dan fikiran.

Dan pada lapan Disember, dua ribu dua puluh lima, laporan kajian dibentangkan.

Pada dua puluh empat Februari, dua ribu dua puluh enam, Program Rintis Pemerkasaan Modal Insan diluluskan.

Dan di barisan hadapannya… Skim Pengkaderan Eksekutif Masjid Negeri Perak.

Hari ini, kader-kader pertama melangkah masuk, membawa amanah agar masjid tidak lagi sepi, tetapi terus hidup dan dimakmurkan.

Bersama melaksana, transformasi ummah terjana. Selamat datang.
```

---

## Nota

- Ada **13 perenggan**. Saya akan semak bilangan potongan selepas audio diterima.
- Jika AI Studio tidak memberi jeda yang cukup panjang (perenggan bercantum), jana setiap perenggan secara berasingan dan namakan `N01.wav` … `N13.wav` ikut susunan di atas.
- "CIAST" biasanya disebut *Si-Ai-Ast*. Jika TTS menyebutnya pelik, tukar kepada *Pusat Latihan Pengajar dan Kemahiran Lanjutan* (tetapi ayat N07 akan jadi lebih panjang).
- Teks perenggan pertama ialah terjemahan Surah At-Taubah ayat 18 (petikan) daripada Tafsir Pimpinan Ar-Rahman. Jangan ubah lafaznya.
