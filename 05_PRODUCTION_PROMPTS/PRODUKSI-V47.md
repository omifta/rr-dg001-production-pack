# V4.7 · Panduan produksi dari SC03 R2

Produser menerima SC03 R2 sebagai acuan kualitas dengan variasi visual kecil. Terapkan cara mengambil keputusan di bawah pada SC01–SC10. Setiap scene tetap mengikuti master, blocking, cue, status potret dan jalur yang tertera di kartunya. Persetujuan ini tidak mengubah registri master, conform, hak penggunaan atau izin rilis.

## Dari master ke take

1. Kunci VO dan baca kartu shot bersama akhir shot sebelumnya. Cek frame bersih terakhir, posisi, arah mata, cahaya, tangan, properti serta apa yang belum boleh terlihat. Untuk sudut serupa dengan gerak berlanjut, gunakan frame bersih bila jalur mengizinkan. Untuk sudut baru, cocokkan sumbu dan arah pandang dengan master lokasi.
2. Di VideoExpress pilih landscape 16:9. Gunakan maksimal dua gambar terverifikasi sesuai urutan kartu. Ikat identitas dan kostum ke slot referensi. Tulis aksi, komposisi, ekspresi dan batas frame tanpa mengulang ciri fisik. Pertahankan DNA RR-S01. Matikan auto-enhance gambar dan video. Simpan still pilihan, periksa gambar aktif sebelum I2V.
3. Bandingkan kandidat dengan master dan shot tetangga. Prioritaskan wajah utuh dan terbaca untuk reaksi. Pertahankan wide untuk geografi dan insert untuk properti. Jika muncul orang tambahan, arahkan mata ke sisi frame dan jelaskan ruang kosong. Ubah satu penyebab dan catat hasilnya.
4. Untuk rute MS yang diizinkan, semua pemeran harus sudah terlihat bersama dengan wajah besar, tajam dan tidak tertutup di opening. Periksa identitas, sisi layar dan timing sebelum dan sesudah cut. Jika gagal, gunakan fallback SS tiap shot dan potong di editor. Jangan rangkai jalur utama dan cadangan untuk beat yang sama.
5. Pilih Video Only, durasi manual sesuai slot dengan ruang trim hingga batas 10 detik. Gunakan akting tanpa dialog. Jika foley muncul, dengarkan di bawah VO. Pertahankan hanya bila sesuai aksi, bersih dan tidak menutupi kata. Bisukan jika ada suara bicara, musik tak diinginkan atau gangguan.

## Keputusan QC

|Temuan|Tindakan|
|---|---|
|Tekstur, kadar painterly, cahaya atau detail latar sedikit berubah|Putar sambungan pada kecepatan normal. Terima dan catat jika gaya, identitas, ruang dan makna tetap terbaca.|
|Identitas bergeser, orang tambahan, properti utama berubah atau potret terbuka dini|Tolak take. Perbaiki slot, framing atau opening sebelum I2V.|
|Arah gerak patah, anatomi rusak, flicker atau morphing mencolok|Trim ke frame bersih bila beat masih lengkap. Jika gagal gunakan fallback kartu.|
|Kata tertutup, aksi melawan narasi atau tepi hitam muncul|Perbaiki audio klip, cut gambar atau crop. Pertahankan VO asli dan ekspor ulang untuk diperiksa.|

Catat ID shot, slot master, versi prompt, kandidat, ID media, durasi aktual, trim, keputusan dan alasan. Simpan penolakan di log render dan keadaan teramati pada ledger sesuai SOP. Tandai data yang belum diketahui. Periksa semua shot di timeline sebelum ekspor. Tonton MP4 dan dengarkan VO penuh sebelum keputusan rilis.

## Contoh kerja · Studio Basil

Proyek RR_DG001_SC03_FIN_V46_20261227, ekspor R2. [Tutorial lengkap](SC03/Tutorial-SC03.md) dan [eksperimen awal](SC03/FIN-V46.md). DORIAN_GRAY_FIN adalah folder sesi ini. Dua belas render baru ditambah dua take lama menghasilkan 14 sumber untuk 16 shot.

|Shot|Keputusan R2|
|---|---|
|01–02|Studio B menampilkan belakang kanvas. Pakai ulang Basil P02 sendiri. Tahan wajah lukisan sampai SH10.|
|03–04|CL003 A. Basil P02 kiri slot 1, Dorian P01 kanan slot 2. Target cut internal 3,628 detik. A2 ditolak karena dissolve. Periksa tatapan yang turun dini.|
|05–06|Henry A masuk lalu B duduk. Jaga arah pandang kanan. Pintu masih tampak pada B.|
|07–09|Dua gambar awal SH07 memunculkan orang kedua. A ulang memakai ruang kiri kosong. Sisipkan mawar B lalu Dorian B dengan arah mata tetap kiri.|
|10|PS-00 A memperlihatkan bingkai emas utuh.|
|11–12|Satu CL011 A selama 9 detik. Ambil 8,101 detik bersih. Potong pada 2,449 detik relatif terhadap trim masuk. Perbesar bagian awal sekitar 26% dan lanjutkan 5,652 detik pada skala asli tanpa frame berulang.|
|13|Crop SH10 tetap pilihan utama. Detail wajah terlalu kecil pada sumber ini sehingga R2 menggunakan alternatif CL012 A dari PS-00. Tepi bingkai masih terlihat. Periksa ekspresi dan tatapan lukisan tetap diam.|
|14–16|Dorian B, mawar A, Dorian B. Pertahankan mawar segar kiri dan layu kanan. Sudut mawar R2 mirip dengan SH08.|

### Merakit dan memeriksa ekspor

- My Media → DORIAN_GRAY_FIN → More → Vo-sh03 → Add to Timeline. Geser VO ke track 2 mulai nol. Susun visual di track 1. Jika klip muncul setelah audio, pindahkan awal visual ke nol. Trim terhadap batas kumulatif. Dengarkan perubahan makna dan gunakan grid frame aktual untuk conform.
- Pada CL011 gunakan Cut lalu Resize and move hanya untuk SH11. Simpan filter dan proyek. Periksa empat tepi, mata, dahi dan dagu. Ada 15 bagian visual karena CL003 memuat dua shot dan CL011 dibelah dua.
- Export Video → High → FullHD → MP4. Periksa hasil di My Videos. Pada ekspor pertama garis hitam muncul di atas SH11. Geser gambar ke atas secukupnya. Koreksi sesi ini 14 piksel pada panel 760 × 428. Ekspor R2 menunjukkan tepi bersih di sampel 36,86 detik.
- Pemutar R2 melaporkan 1920 × 1080 dan 59,094785 detik. Rencana SC03 tetap 59,090 detik. Pemeriksaan visual dilakukan dengan sampel. Verifikasi kata VO, foley dan batas frame penuh tetap terpisah.
