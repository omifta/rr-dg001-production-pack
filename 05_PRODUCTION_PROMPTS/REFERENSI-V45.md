# V4.5 · Produksi dari referensi · 26 Desember 2026

> **V4.6 · SC03** · [Panduan FIN dan hasil uji](SC03/FIN-V46.md). CL003 memakai DORIAN_GRAY_FIN, slot 1 Basil P02 kiri dan slot 2 Dorian P01 kanan. Urutan ini khusus CL003. Pertahankan rute lain.

Kandidat untuk 10 scene. Berlaku pada kartu produksi dan tutorial. Arsip render, prompt pembuatan master, narasi dan deskripsi QC tetap menjadi catatan terpisah.

## Identitas

1. Pilih gambar master yang benar untuk karakter dan kostum adegan. Jika kostum berbeda, siapkan dan tinjau referensi yang sesuai dahulu. Jangan memperbaiki penampilan lewat deskripsi teks.
2. Salin hanya blok prompt. Pertahankan nama untuk pemetaan slot, aksi, posisi, ekspresi, cahaya, framing dan interaksi benda. Hilangkan usia, warna, anatomi khas, rambut dan rincian pakaian dari teks generator. Pertahankan status lukisan sebagai benda cerita.
3. Untuk I2V gunakan opening terpilih. Periksa tampilan terhadap referensi pada awal, sekitar cut dan akhir. Catat ID sumber, metode dan hasil QC. Prompt baru belum diuji render.

## Multi-shot dan alternatif tanpa cut internal

Gunakan MS pada pasangan di bawah bila semua wajah terlihat dekat, tajam dan terpisah di opening yang sama. Periksa mata, hidung, mulut dan garis dagu pada ukuran tayang. Jika ada wajah kecil atau tertutup, langsung buka dua kartu SS. Bila MS gagal identitas, posisi atau timing, buang take itu dan rakit kedua SS pada batas editorial yang sama. Jangan mengantrekan kedua jalur sekaligus.

|Multi-shot|SS pertama|SS kedua|
|---|---|---|
|[SC03 CL003](SC03/RR_DG001_SC03_CL003.md)|[SC03 SH03](SC03/RR_DG001_SC03_SH03.md)|[SC03 SH04](SC03/RR_DG001_SC03_SH04.md)|
|[SC04 CL006](SC04/RR_DG001_SC04_CL006.md)|[SC04 SH06](SC04/RR_DG001_SC04_SH06.md)|[SC04 SH07](SC04/RR_DG001_SC04_SH07.md)|
|[SC06 CL001](SC06/RR_DG001_SC06_CL001.md)|[SC06 SH01](SC06/RR_DG001_SC06_SH01.md)|[SC06 SH02](SC06/RR_DG001_SC06_SH02.md)|
|[SC07 CL002](SC07/RR_DG001_SC07_CL002.md)|[SC07 SH02](SC07/RR_DG001_SC07_SH02.md)|[SC07 SH03](SC07/RR_DG001_SC07_SH03.md)|
|[SC07 CL003](SC07/RR_DG001_SC07_CL003.md)|[SC07 SH04](SC07/RR_DG001_SC07_SH04.md)|[SC07 SH05](SC07/RR_DG001_SC07_SH05.md)|

SC03 CL003 memakai slot 1 P02 kiri lalu slot 2 P01 kanan. Urutan shot tetap SH03 Dorian lalu SH04 Basil. Minta 10 detik dengan satu cut pada +3,628 detik. Pakai 9,251 detik. Jika gagal, pakai P01 selama 3,628 detik dari permintaan 4 detik dan P02 selama 5,623 detik dari permintaan 6 detik. Cut absolut 00:00:49.278. Manifest tetap memuat SS sebagai dasar penjadwalan. Saat CL003 lolos, gantikan kedua baris itu sebelum menjalankan antrean. CL011 tetap satu pengambilan kontinu dengan perubahan crop di editor. Kartu REVIEW memerlukan keputusan terpisah.

## Penjadwalan eksklusif

Baca [manifest dasar](../04_STORYBOARD_SHOTLIST/GENERATION_CLIPS.csv) bersama [lima keputusan V4.5](../04_STORYBOARD_SHOTLIST/CONDITIONAL_ROUTES.csv). Pisahkan daftar dengan tanda pipa. Urutan slot dan SS mengikuti urutan kolom masing-masing. ID kartu MS adalah nama berkas di folder scene. Untuk SS lepaskan akhiran `_SS`. Semua angka waktu adalah rencana.

1. Tahan semua `base_clip_ids` yang terdaftar. Untuk setiap pasangan gunakan fungsi `select_route` di [validator](../04_STORYBOARD_SHOTLIST/validate_v43.py). Jangan menambahkan hasil ke antrean lama. Ganti seluruh kelompok di posisi awalnya.
2. `ALL_CLEAR_CLOSEUP` berarti semua `required_faces` cocok dengan master, besar, tajam, utuh dan tanpa halangan dalam satu close-up pembuka yang disetujui. Status belum diperiksa menahan antrean. Jika satu wajah gagal, pilih `SS_ONLY`. Bila semua lolos, kirim hanya MS.
3. Tunggu hasil. Jika identitas, gerak atau timing gagal, catat penolakan dan ganti MS dengan kedua SS berurutan. Bila lolos, simpan hanya MS dan lewati SS. Jangan kirim ulang ID yang sudah diproses. Periksa batas cut dengan VO sebelum menerima hasil. Pilihan rute tidak memberi approval.
4. REVIEW dan pilot berada di luar antrean. CL011 tetap satu SS 9 detik dengan crop editorial pada +2449 ms. SH13_CROP tetap tanpa panggilan video. Dengan crop itu, kelima MS yang lolos memberi 118 video unik, semua pasangan SS memberi 123, sebelum retry dan reuse lain.
