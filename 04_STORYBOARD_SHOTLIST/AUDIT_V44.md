# RR_DG001_REV_SC03_FIELD_TEST_V4_4 · audit kandidat

25 Desember 2026 · baseline main `1c13654ae924c730a119e9be57edb3cc0fc410f6` · [V4.3](AUDIT_V43.md) · [Manifest kerja](GENERATION_CLIPS.csv) · [Tutorial](../05_PRODUCTION_PROMPTS/SC03/Tutorial-SC03.md) · [Bukti](../06_RENDER_QC/SC03-FIELD-20261225.md)

## Perubahan dan bukti

Tutorial lepas identik dengan salinan di ZIP. Pemeriksaan `git apply --check` lulus. Patch hanya menambahkan pengantar pada kartu lama, jadi integrasi dilakukan selektif. Log mempertahankan semua byte riwayat dan menambahkan 56 baris FIELD dari overlay sekali. Catatan lapangan menyimpan UUID dan 37 blok asli dari 19 batch termasuk 11a tanpa video. Prompt produksi mengadaptasi hasil sesi dengan DNA RR-S01 V1.2 lengkap. Semua prompt gambar produksi merupakan adaptasi. Teks video SH01, SH03, SH05–07, SH10, CL011, cadangan SH13 dan SH14–16 identik dengan blok uji. SH02, SH04, SH08r dan SH09r mendapat penguatan untuk opening, kontak, identitas atau kontinuitas. Kedua SS cadangan CL011 mempertahankan teks video V4.3. Gunakan Git pada commit baseline untuk melihat kartu V4.3.

|Bagian|V4.3|V4.4 kandidat|
|---|---|---|
|SH01–02|L01, lalu P02 dan O08|Rangka dan kain belakang, tirai tipis, cut ke sisi cat. P02 tunggal dengan O08 untuk cek alat. Bandingkan V02/CL001 V01 dan V06-B/CL002 V02-A.|
|SH03–04|CL003 MS-2, 10 detik|Janggut Basil hilang pada kontrol. Aktifkan ID SS lama SH03_SS 4 detik dan SH04_SS 6 detik. Cut di 00:00:49.278.|
|SH05–07|Tiga SS|P03 lalu P03 dan P01. Pertahankan elipsis, singkirkan duplikat dan jaga arah mata.|
|SH08–09|Dua SS|08r/09r menggantikan 08/09 yang gagal. Simpan still sebelum I2V. Periksa posisi mawar dan kursi.|
|SH10|PS-00 dengan L01|PS-00 tunggal, geometri dibandingkan dengan master. Reveal di SC03, simpan opening untuk detail.|
|SH11–12|CL011 SS, strategi Experiment G|Tetap 9 detik, 8101 ms bersih, dinding polos. CU ke MCU pada +2449 ms di 00:01:18.506. Review frame batas.|
|SH13|CL012 4 detik|SH13_CROP memakai still SH10 atau PS-00. CL012 cadangan karena risiko perubahan bingkai.|
|SH14–16|Tiga SS|P01, O12, P01. Jaga keseriusan, mawar cocok SH08, mata turun.|

## Cara membaca CSV

SHOT_LIST, SCENE_SUMMARY, cue map dan tracker mempertahankan baseline REV_007. Gunakan GENERATION_CLIPS untuk rute kandidat dan PANDUAN untuk eksekusi. Kolom CSV tetap sama. Hanya baris SC03 yang berubah.

- Satu baris per unit editorial. `production_mode=CROP` berarti sumber still, tanpa panggilan generator. Pembaca manifest harus melewati CROP saat membuat antrean. `internal_shot_count`, `generation_duration_seconds`, `trim_allowance_ms` dan `image_stages` bernilai nol. Durasi editorial dan usable tetap positif. `master_image_id` menunjuk opening CL010, cek PS-00 bila resolusi kurang. ID rencana tidak menjamin berkas tersedia.
- Untuk SS SC03, `reference_asset_ids` berisi slot unggahan. Untuk CROP, PS-00 adalah otoritas visual. `critical_prop_ids` tetap mencatat O08 meski dibandingkan di luar slot. L01 dan L01-D dicatat sebagai lingkungan dan look. CL011 mencakup dua shot tanpa cut generator. SS penggantinya dan CL012 hanya diaktifkan setelah jalur utama gagal. CL003 dan REVIEW_SC03_SH06 tidak masuk antrean.
- V4.3 memakai 14 unit dan 71 detik permintaan SC03. V4.4 memakai 16 shot logis dalam 15 unit, 14 SS unik dan satu penggunaan ulang jika memakai still SH10. Permintaan 67 detik sebelum retry, atau 15 video dan 71 detik bila CL012 diperlukan. Simpan still dan video SH10 secara terpisah walau satu asal. Seluruh film kini 120 unit, 119 permintaan video, 117 tahap gambar baru dan satu crop sebelum reuse tambahan. Keberhasilan riil dan biaya belum dapat diprediksi.
- Sesi lapangan berdiri sendiri. Dua video pengganti termasuk dalam 16 hasil dari 18 permintaan. Pilihan gambar, thumbnail, sampel gerak, penolakan dan persetujuan adalah keputusan berbeda.

## Validasi dan batasnya

Jalankan dari root dengan riwayat Git lengkap. Nama skrip dipertahankan untuk pemanggil V4.3.

```sh
python3 -B 04_STORYBOARD_SHOTLIST/test_v43.py -v
python3 -B 04_STORYBOARD_SHOTLIST/validate_v43.py
git diff --check
git diff --cached --check
```

Sepuluh tes regresi dan validator lulus pada revisi ini. Pemeriksaan statis mencakup waktu 40140–99230 ms, 59090 ms tanpa celah, 125 shot, 28 cue, 10 scene, 535720 ms, prompt dan tutorial, ID dan riwayat eksperimen, target referensi, tautan lokal serta pagar kode. Saat revisi ini master WAV lokal memiliki 12857280 frame pada 24 kHz dan 28 payload PCM cocok di offset cue. Pemeriksaan PCM tidak menetapkan onset kata.

Menunggu review produser. Tidak ada login atau render baru. Verifikasi berkas master dan L01-D, ketajaman crop, identitas di seluruh gerak, kontak, sambungan, audio asli, hak komersial, fps aktual, listening conform G4.1 dan pemeriksaan G7. Jangan mengisi ledger atau menyetujui gate dari hasil skrip.
