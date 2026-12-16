# Arahan untuk Claude in Chrome — jana suara latar SPEM di Google AI Studio

Salin SEMUA teks dalam kotak di bawah dan tampal ke panel Claude in Chrome.

````
Tolong jana audio suara latar di Google AI Studio untuk saya. Ikut langkah ini dengan tepat. Jangan ubah teks, jangan kongsi apa-apa, dan jangan tekan butang selain yang disebut.

1. Buka tab baharu: https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-tts
   - Saya dah log masuk ke akaun Google saya. Jika diminta log masuk atau bersetuju dengan terma, berhenti dan beritahu saya.
2. Pastikan model di panel tetapan ialah Gemini TTS yang sama dengan link di atas (gemini-3.8-flash-tts). Jika lain, pilih model itu.
3. Pilih mod "Single-speaker audio" (seorang pencerita).
4. Buka "Speaker settings" / pilihan suara:
   - BUANG semua penapis (Language, Gender, Low/pitch, Style, Use case) supaya senarai penuh.
   - Taip "Charon" di kotak carian dan pilih suara Charon.
   - Jika Charon langsung tidak wujud, BERHENTI dan beritahu saya nama model yang dipilih serta 10 nama suara pertama yang dipaparkan. Jangan pilih suara lain sendiri.
5. Jika ada pilihan "Style", pilih "Energetic". Jika tiada, biarkan.
6. Dalam ruang "Style instructions" (arahan gaya), padam teks lama dan tampal teks di antara GAYA-MULA dan GAYA-TAMAT (tanpa penanda itu):

GAYA-MULA
Baca dalam Bahasa Melayu Malaysia standard, bukan loghat Indonesia. Suara lelaki yang dalam, berwibawa dan bersemangat, seperti pencerita treler filem epik atau dokumentari sinematik untuk majlis perasmian besar. Penuh emosi dan keyakinan, langsung tidak mendatar. Ayat pertama dibaca perlahan, berat dan dramatik, dengan tekanan kuat pada "Tujuh ratus tiga belas". Ayat Al-Quran dibaca khusyuk, tenang dan penuh hormat. Mulai "Usul itu disambut", tempo semakin laju dan bertenaga seperti kisah perjuangan. Setiap angka disebut dengan tegas dan bangga: "Enam belas bulan", "Lima puluh peserta", "Tiga bulan", "Dua sijil". Pada "akhirnya diluluskan", suara naik dengan rasa lega dan kemenangan. Pada "Inilah dia…" berhenti dua saat, kemudian sebut "Skim Pengkaderan Eksekutif Masjid Negeri Perak" dengan lantang, megah dan penuh kebanggaan, seperti pengumuman besar. Ayat "Dan ini baru permulaan" dibaca dengan semangat memandang ke hadapan. Ayat penutup dibaca perlahan, hangat dan menyentuh hati. Jeda pada elipsis lebih panjang daripada koma. Berhenti senyap sekurang-kurangnya dua saat di antara setiap perenggan.
GAYA-TAMAT

7. Dalam ruang teks utama (teks yang akan dibaca), padam teks lama dan tampal teks di antara TEKS-MULA dan TEKS-TAMAT (tanpa penanda itu). Kekalkan baris kosong antara perenggan:

TEKS-MULA
Tujuh ratus tiga belas buah masjid, di seluruh Negeri Perak.

Setiap satu menanti tangan yang mampu memakmurkannya.

Hanyasanya yang layak memakmurkan masjid-masjid Allah itu, ialah orang-orang yang beriman kepada Allah dan hari akhirat.

Namun satu peringatan pernah menyentak hati kita… jangan biar masjid jadi monumen sepi.

Dari keresahan itu… lahirlah satu usul.

Usul itu disambut. Tiga institusi bersatu, dalam satu kumpulan kerja strategik.

Enam belas bulan kajian. Bersama CIAST dan Jabatan Pembangunan Kemahiran, setiap langkah disandarkan pada standard kemahiran kebangsaan.

Melalui bengkel dan perbincangan berfokus, pandangan dari lapangan dikumpul… dan diperhalusi.

Kerana masjid bukan sekadar tempat solat. Ia nadi komuniti, pendidikan, dakwah, khidmat sosial, dan ekonomi ummah.

Di sebalik setiap kajian, ada insan yang tidak jemu memberi masa, tenaga dan fikiran.

Laporan kajian dibentangkan. Dan program rintis… akhirnya diluluskan.

Sepanjang dua ribu dua puluh enam, program ini dibawa dari pentas ke pentas.

Lima puluh peserta. Tiga bulan latihan intensif. Dua sijil profesional.

Inilah dia… Skim Pengkaderan Eksekutif Masjid Negeri Perak.

Hari ini, kader-kader pertama melangkah masuk, membawa amanah agar masjid terus hidup dan dimakmurkan.

Dan ini baru permulaan… menuju Program Transformasi Masjid Negeri Perak, dua ribu dua puluh tujuh.

Bersama melaksana, transformasi ummah terjana. Selamat datang.
TEKS-TAMAT

8. Semak sekali lagi: suara = Charon, Style = Energetic (jika ada), arahan gaya dan teks lengkap 17 perenggan, perenggan pertama bermula "Tujuh ratus tiga belas buah masjid".
9. Tekan "Run" (atau "Generate"). Tunggu sehingga audio siap sepenuhnya (biasanya 1–3 minit untuk teks panjang).
10. Muat turun audio (ikon muat turun / Download). Simpan di folder Downloads.
11. Ulang langkah 9–10 dua kali lagi supaya ada 3 versi berbeza (jangan ubah tetapan atau teks antara versi).
12. Bila selesai, beritahu saya:
   - nama 3 fail yang dimuat turun,
   - tempoh setiap audio (jika dipaparkan),
   - nama model dan suara yang benar-benar digunakan,
   - apa-apa amaran atau ralat yang keluar.
Jangan tutup tab AI Studio.
````

Selepas itu, muat naik ketiga-tiga fail WAV ke sesi Claude Code. Claude akan ukur pic setiap versi dan pilih yang paling sepadan dengan rakaman asal.
