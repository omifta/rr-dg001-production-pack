# RR_DG001 V4.3 — review SC03 SH11–SH12

**Status:** analisis dokumentasi; bukan keputusan cut, render, conform, atau persetujuan aset. Produser mengizinkan penyusunan kandidat yang membuka kembali larangan native cuts; implementasi dan penerimaan individual tetap memerlukan review. V1.2 tetap acuan aktif sampai revisi handbook terkait disetujui dan di-merge.

## Fungsi dan timing rencana

CUE_005 berjalan 00:01:13.150–00:01:30.200. SH11 (00:01:16.057–00:01:18.506; 2,449 detik) memperlihatkan kekaguman berubah menjadi takut. SH12 (00:01:18.506–00:01:24.158; 5,652 detik) menunjukkan keinginan Dorian terkait portrait dan harga yang mungkin dibayar. Jumlahnya **8,101 detik rencana**, bukan pengukuran phrase-onset. Jangan memampatkan timing untuk menyesuaikan generator; dengarkan audio dan tentukan boundary aktual dalam conform.

P01 mengatur identitas Dorian; L01/L01-D mengatur ruang dan look bila aset telah diverifikasi. Tatapan ke kiri menuju portrait offscreen; posisi tangan di luar crop tidak dapat dianggap teramati. SH13 beralih ke PS-00. Pastikan filename dan approval aktual di registry; jangan menganggap aset tersedia hanya karena ID tercantum.

## Klasifikasi dan pilihan

- **SS bersama:** prompt MS-A v4.2 adalah satu close-up kontinu dengan tiga action beat, bukan native Multi-Shot. Ia menjaga perkembangan ekspresi dari senyum tertutup ke cemas lalu pandangan menurun. Perubahan coverage rencana CU ke MCU harus direview; rute ini belum mengesahkan perubahan cut.
- **Native Multi-Shot:** transisi CU ke MCU dapat diusulkan, tetapi suatu internal cut yang timing-nya tidak deterministik berisiko memutus perkembangan emosi atau bergeser dari boundary narasi. Belum ada kandidat yang tervalidasi untuk pasangan ini. Tidak disarankan menjadikannya primary sebelum audit dan pilot.
- **Primer V4.3 mengikuti prinsip Experiment G:** satu take untuk dua penggunaan editorial, dengan crop dan bidang penuh sesuai [studi kasus](SC03_I2V_V4_VALIDATION.md). Ini bukan native internal cut. Sumber melaporkan [0,59) dan [59,194) pada 24 fps; itu bukan frame timeline episode atau bukti inspeksi baru. Koreksi 954c950 membedakan G (194 frame dari 217) dan MS-A (193 frame pada 24 fps). Verifikasi ulang sumber sebelum trim. [Kartu primer](../../05_PRODUCTION_PROMPTS/SC03/RR_DG001_SC03_CL011.md) memakai MCU untuk memungkinkan crop CU tanpa mengulang aksi. Review ketajaman crop, gerakan kepala/bibir, sumber aktif dan sambungan dengan narasi.
- **Fallback HY:** bila satu take tidak cocok, gunakan instruksi single pada [SH11](../../05_PRODUCTION_PROMPTS/SC03/RR_DG001_SC03_SH11.md) dan [SH12](../../05_PRODUCTION_PROMPTS/SC03/RR_DG001_SC03_SH12.md) dengan pembukaan emosional yang saling cocok, atau still yang approved sesuai kartu. Jangan mengaktifkan fallback sebagai generasi tambahan bila primary telah diterima.

Satu permintaan generator 9 detik secara aritmetika melebihi alokasi rencana 8,101 detik sebanyak 0,899 detik, tetapi durasi aktual, usable frames, tersedianya mode dan frame grid perlu diverifikasi. Alokasi bersama tidak membuktikan kedua ukuran shot tercapai dan tidak mengubah cut. Lakukan QC gambar, video dan conform dengan aset/audio nyata sebelum keputusan produser.
