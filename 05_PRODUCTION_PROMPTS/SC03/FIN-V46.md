# SC03 · Panduan FIN V4.6

27 Desember 2026 · Mulai dari [tutorial](Tutorial-SC03.md). Kartu [CL003](RR_DG001_SC03_CL003.md) memuat dua prompt siap salin. Gunakan [SH03](RR_DG001_SC03_SH03.md) dan [SH04](RR_DG001_SC03_SH04.md) bila MS gagal.

1. Cek stok take A sebelum membuat ulang. Jangan masukkan video kontrol ke antrean produksi.
2. Untuk gambar baru, pilih DORIAN_GRAY_FIN. P02 Basil slot 1 kiri berdiri. P01 Dorian slot 2 kanan duduk. Dua batch dengan urutan sebaliknya menukar posisi. Satu batch dengan urutan ini berhasil. Jangan generalisasi ke scene lain.
3. Pakai satu blok video A. Pertahankan target 3628 ms. Tinjau kedua sisi cut pada fps aktual. Pada A, kedua tokoh menunduk terlalu dini. Pastikan ekspresi cocok dengan VO.
4. Jika A gagal QC, catat alasan dan gunakan kedua SS. C lalu close-up A hanya opsi edit manual untuk dibandingkan di luar antrean. Sambungan itu belum diuji. CL011 tetap kontinu.
5. Tabel di bawah memuat hasil pengamatan sampel. Timing pemutar tidak memastikan frame cut persis. Tidak ada approval render atau ekspor baru.

|Take|ID Video|Pengamatan|
|---|---|---|
|A|c7639164-65a7-4595-b89e-65b227b852ca|Kandidat untuk QC. Pada 3,581 dtk dua tokoh masih terlihat, pada 3,627 dtk sudah close-up Basil. Sebelum cut keduanya menunduk, ekspresi Dorian terlihat berubah.|
|B|e857e67e-c470-4acd-9cb0-28aff578fb54|Dua wajah masih terlihat di 4,073 dan 5,075 dtk. Pada 7,172 dtk kamera sudah sangat dekat. Wajah Dorian menutupi kanan layar di akhir. Hindari untuk cut ke Basil.|
|C|4b03ae83-7b11-4a6e-b3b7-6fe903d045c7|Kontrol tanpa cut. Tatapan Dorian ke kiri terjaga di 1,810 dan 3,535 dtk. Kamera tetap mendekat sampai akhir. Coba bagian awal sebagai SH03.|
|A2|664d5268-d9c6-461d-a7a0-eed2318e9a7a|Ditolak karena dissolve. Prompt sama dengan A. Dua wajah bersih di 3,196 dtk, gambar bertumpuk pada 3,581, 3,627 dan 4,305 dtk. Basil terlihat sendiri di 5,013 dtk. Dissolve tidak sesuai hard cut.|

## Stok sesi awal FIN

### SH02 · P02
- Image `e8c4ea17-e589-491e-a399-cbf26684f44e`
- Video `34febd03-a3a2-4660-a873-2dfdf00a46d9`
### CL003 · P02 → P01
- Image `d7dcf25d-9a44-4c21-886e-0de6a0646dd7`
- Video `44f7306f-a261-4a46-a7f5-53967fa99af4` · B sesi awal ditolak. Dorian membuka mulut dan kursi sudah kosong pada 2,46 dtk. Video ini berbeda dari B pada tabel uji cut.
### SH03 · P01
- Image `ba0b89e6-e281-4d22-9008-56c82e84bbf5`
- Video `e88482dc-17d3-4a0f-bdd1-ffc53e5d5c98`
### SH04 · P02
- Image `2ebe1522-ae61-4a86-bb83-591a8bad962c`
- Video `73eb55c0-ce7b-4140-88cc-a61e097b3162`
