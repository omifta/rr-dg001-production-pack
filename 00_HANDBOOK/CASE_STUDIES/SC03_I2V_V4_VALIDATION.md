# SC03 — Studi kasus uji produksi I2V V4.0

**Bukti dan status:** dokumen referensi lokal AI Film Production I2V Guide V4.0 bab 41–42, SC03-Uji/README, SC03.csv, G-notes dan prompt yang disediakan bersama handoff, 19 Desember 2026. Produser melaporkan menerima kualitas visual cut SC03 sebagai fondasi metode kanal dan Experiment G sebagai benchmark visual; ini bukan persetujuan final publikasi, shot, cut, aset atau gate. Laporan hasil di bawah berasal dari dokumen eksperimen; footage, audio dan asset asli tidak tersedia untuk inspeksi independen pada revisi handbook ini. Jangan menafsirkan laporan sumber sebagai pengukuran baru oleh penyusun handbook.

## Tujuan dan masalah

Uji 16 shot editorial menggunakan narasi asli pada cut independen sekitar 59,09 detik, 24 fps, deliverable eksperimental 1280×720. Tujuannya menjaga identitas, arah pandang dan emosi saat Dorian beralih dari kagum, menyadari konsekuensi, cemas, takut kehilangan muda hingga kontemplasi serius. Sumber menjelaskan percobaan reaksi terpisah dengan arah wajah dan latar tidak cocok; G menggunakan satu take dan dua bidang untuk menjaga perkembangan emosi. Penggunaan bersama sumber tidak menghapus shot ID.

## Pemetaan source dan keputusan edit yang dilaporkan

Indeks source dimulai nol, OUT eksklusif. Angka berikut adalah rentang source, bukan boundary timeline episode. Source yang sama dipakai dua kali tanpa menghitung dua render.

| Shot | Source uji | Source [in,out) | Perlakuan |
|---|---|---|---|
| SH03 / SH07 | take Dorian duduk | [2,89) / [97,200) | SH07 crop 1440×810 pada x394 y0; gap [89,97) disengaja, bukan kontinu. |
| SH11 / SH12 | Experiment G, 24 fps | [0,59) / [59,194) | SH11 crop 1120×630 pada x454 y130, SH12 bidang penuh. Frame 58 dan 59 bertetangga; tanpa frame duplikat atau hilang pada batas. |
| SH14 / SH16 | take penutup Dorian | [0,75) / [101,236) | Insert mawar menyembunyikan gap [75,101); SH16 crop 1680×946 pada x60 y20. |

G frame 193 digunakan sebagai opening source untuk generasi reaksi penutup: ini Frame Relay setelah pemeriksaan, berbeda dari SH11/SH12 yang hanya dua trim satu source. Setelah satu kelanjutan bandingkan kembali dengan master. Uji melaporkan 11 slot bersumber video dan lima still editorial: SH06, SH08, SH10, SH13 dan SH15. SH08/SH15 memakai sumber mawar O12 yang sama untuk menjaga bentuk dan freshness; SH10/SH13 memakai sumber PS-00 yang sama untuk menjaga identitas dan geometri lukisan. Ini pilihan uji, bukan kuota atau perubahan routing REV_007.

## Hasil dan batasan yang dilaporkan

- Basil SH02: koreksi framing mengurangi wajah kedua; kontak kuas sempat terlepas. Frame 41–85 dipilih dan diperpanjang dengan pengulangan menjadi 69 frame; kelancaran dan kontak masih perlu diperiksa. Dasi/mantel berbeda sedikit antara SH02 dan SH04.
- Henry berpindah berdiri ke duduk melalui jeda VO; ellipsis masih berisiko terbaca sebagai teleportasi. Koreksi Henry menghasilkan Dorian meskipun Henry dipilih di library. Penyebab tidak diisolasi; periksa thumbnail input aktif. SH06 memakai still Henry yang di-flip dan crop; periksa arah cahaya dan detail asimetris sebelum menyetujui penggunaannya.
- G melaporkan senyum memudar dan kekhawatiran terbaca sebelum cut, tetapi mata turun terlambat bersama kepala, bibir sempat merenggang dan kamera mendekat. G mengubah opening, prompt dan trim sekaligus; sebab setiap perbaikan tidak dapat dipisahkan.
- Take penutup kedua mengurangi senyum kembali dan mempertahankan pandangan rendah, tetapi kepala turun lebih jauh daripada rencana dan kedipan belum terkendali. Beberapa crop dari sumber uji memerlukan pemeriksaan ketajaman pada resolusi tayang.
- Audio dilaporkan 59,090 s. Gambar 1.418 frame / 24 = 59,083333 s, sekitar 6,67 ms lebih pendek. Untuk deliverable mandiri, misalnya tahan frame terakhir sampai 1.419 frame agar gambar mencakup akhir audio; dalam episode hitung batas frame dari timeline global. Jangan mengubah VO.

## Interpretasi dan praktik lanjutan

Gunakan opening approved untuk menetapkan emosi, identitas dan kontak, lalu prompt motion yang cukup untuk beat. Tinjau opsi reuse, still/crop dan cutaway sebelum render baru; cek ±2 detik di kedua sisi cut bila tersedia, dengan narasi dan tanpa suara. Frame Relay hanya untuk kelanjutan state, bukan pengganti master. Periksa sumber aktif, identitas, kontak, lampu, resolusi crop dan head motion pada hasil aktual; revisi atau review sesuai otorisasi. Efektivitas prompt dan penyebab insiden belum dibuktikan secara terisolasi. Approval individual, conform mendengarkan, release rights dan review gambar/footage tetap terpisah.
