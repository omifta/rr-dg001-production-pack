# RR_DG001 · Operator V4.5 · kandidat

> [V4.7 · Standar produksi dan contoh R2](PRODUKSI-V47.md) · Variasi visual kecil diterima selama identitas, ruang dan aksi tetap konsisten.

> **V4.6 · SC03** · [Panduan FIN dan hasil uji](SC03/FIN-V46.md). CL003 memakai DORIAN_GRAY_FIN, slot 1 Basil P02 kiri dan slot 2 Dorian P01 kanan. Urutan ini khusus CL003. Pertahankan rute lain.

> [V4.5 · Identitas dari master](REFERENSI-V45.md) · Gunakan master sesuai kostum. **V4.5 · MS bersyarat** · Jalankan MS jika semua wajah sudah hadir bersama dalam close-up pembuka, tajam, utuh, tidak tertutup dan sesuai master. Jika gagal saat inspeksi atau identitas berubah setelah cut, pakai satu SS per shot dan potong di editor. Pilih satu jalur saja.

Kandidat untuk review · [RRCH V1.4 §§07.10–07.12](../00_HANDBOOK/RecapsReads_Production_Handbook_V1.4.md) · [Manifest](../04_STORYBOARD_SHOTLIST/GENERATION_CLIPS.csv) · [Arsip hitungan V4.4](../04_STORYBOARD_SHOTLIST/AUDIT_V44.md). V1.2 tetap acuan aktif. Semua timing gambar masih rencana. Tunggu approval aset dan coverage, lalu conform sebelum produksi massal.

Alamat panduan dipertahankan untuk kartu V4.3. [Tutorial SC03](SC03/Tutorial-SC03.md) memuat langkah lengkap, termasuk pemulihan Failed. Terapkan [manifest bersyarat](../04_STORYBOARD_SHOTLIST/CONDITIONAL_ROUTES.csv) sebelum menjadwalkan video dari manifest dasar. Maksimal dua slot per tahap. Prioritaskan wajah utama, wajah kedua, properti kritis lalu ruang. Satu master sering cukup untuk single yang sensitif terhadap identitas. Periksa geometri dengan plate di luar slot. Jangan menganggap satu referensi selalu lebih baik.

## Urutan

Periksa P01, PS-00, L05 dan L04 lebih dahulu. Setelah persetujuan, mulai [SC01 CL001](SC01/RR_DG001_SC01_SH01.md) sebagai kontrol cermin. Uji [Sibyl](SC04/RR_DG001_SC04_CL006.md), [James](SC07/RR_DG001_SC07_CL002.md), [Basil dan Dorian](SC06/RR_DG001_SC06_CL001.md) setelah review opening berdua, lalu [G](SC03/RR_DG001_SC03_CL011.md). Bandingkan dengan [hasil uji produser](../00_HANDBOOK/CASE_STUDIES/RR_DG001_MULTISHOT_E01_E08.md). Jangan ulangi pilot yang sudah diterima.

[SC01](SC01/PANDUAN.md) → [SC02](SC02/PANDUAN.md) → [SC03](SC03/PANDUAN.md) → [SC04](SC04/PANDUAN.md) → [SC05](SC05/PANDUAN.md) → [SC06](SC06/PANDUAN.md) → [SC07](SC07/PANDUAN.md) → [SC08](SC08/PANDUAN.md) → [SC09](SC09/PANDUAN.md) → [SC10](SC10/PANDUAN.md)

1. Pilih satu jalur per pasangan sebelum membuka baris basis. Gunakan sumber approved yang cocok bila tersedia. ID berakhiran OPEN adalah rencana opening, bukan nama aset yang sudah ada. Kartu SH tunggal sekaligus kartu klip. Kartu CL bersama memuat dua SH. Mode CROP memakai still di editor tanpa permintaan video. Lewati seluruh FALLBACK ONLY selama primer lolos.
2. **Gate A · referensi**. Periksa filename dan persetujuan pada [registry](../04_STORYBOARD_SHOTLIST/ASSET_REGISTRY.csv). Opening ditulis slot 1 / slot 2. P untuk identitas dan gaya, O untuk benda, L untuk ruang, kode look untuk pembanding cahaya. Slot kedua single wajib bebas manusia termasuk bayangan dan pantulan. Dua master wajah hanya untuk MS-2. Semua opening baru satu tahap, tanpa tahap grup. Jika master belum siap, berhenti.
3. Create Video From Prompt → Landscape 16:9, target 1920×1080. Image Type Other, Creative ON, Consistent Character untuk gambar tokoh. Matikan kedua auto-enhance dan Public Gallery Sharing. Salin blok Create Image pertama ke Image Prompt. Alternatif satu referensi hanya jika slot kedua mengganggu dan geometri tetap benar. Lewati pembuatan jika still sudah disetujui.
4. **Gate B · gambar**. Cocokkan wajah, rambut, usia, ekspresi, pakaian, blocking, arah mata, ruang, cahaya, tumpuan, jumlah benda dan state. Setiap wajah penting jelas dan terpisah, dahi dan dagu utuh, frame alami. Tolak kolase, wajah hilang, terlalu kecil, tertutup, duplikat, transfer janggut atau crop berlebihan. Jika opening MS gagal, gunakan dua SS. Untuk SS, periksa pilihan master dan ulang QC gambar sebelum video.
5. Simpan still approved beserta ID dan salinan resolusi penuh sebelum I2V, lalu verifikasi thumbnail aktif. Advanced, Video Only (No Sound) dan Manual Video Length ON. Salin hanya blok Generate Video ke Video and Audio Prompt. Gunakan detik pada kartu sesuai UI yang dilaporkan, bilangan bulat 3–10. Jika mode berubah, periksa ulang. Simpan hasil dan metadata asli.
6. **Gate C · video**. Tonton seluruh take dan langkah per frame sekitar cut. SS harus kontinu. MS harus mengikuti setiap HARD CUT pada breakdown. Dua bidang memakai satu cut, tiga bidang memakai dua. Periksa wajah, ekspresi, arah mata, kostum, cahaya dan benda pada awal, tengah, akhir. Tolak morph, kepala berputar menggantikan kamera, bibir bicara, silang sumbu, crop ekstrem, kanvas hidup, transisi ganda, overlap atau dissolve. Mute sumber. Track audio saja tidak menggugurkan visual. Pisahkan Foley opsional setelah [QC audio](../07_POST_PRODUCTION/SOUND_DESIGN_BIBLE.md) dan persetujuan. Catat semua percobaan di [log](../06_RENDER_QC/RENDER_LOG.csv), sumber terpilih dan endpoint di [ledger](../06_RENDER_QC/ACTUAL_STATE_LEDGER.csv).
7. **Gate D · conform**. Kunci VO. Dengarkan sambil melihat waveform. Pisahkan onset dan cut di [tracker](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM.csv) sesuai [SOP](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM_SOP.md). Pertahankan cut internal jika sesuai. Trim handle, sambung klip di CapCut dengan hard cut. Periksa ±2 detik dan seluruh scene, tanpa gap, overlap atau gerak berulang. Gunakan fps aktual, frame global nol, OUT eksklusif sama dengan IN berikutnya, tutup endpoint 535,720 detik. Jangan geser VO. Catat source range tiap SH dan minta review cut.

## Master baru dan opsi review

Untuk [SC03](SC03/PANDUAN.md) uji CL003 bila kedua wajah lolos close-up. Cadangan SH03_SS lalu SH04_SS. CL004 lama tidak diaktifkan kembali. Di SC07 uji [Dorian dan James](SC07/RR_DG001_SC07_CL003.md) setelah Gate A–B. CL004 SC07 tetap diserap CL003. ID berikutnya tetap. Pertahankan dua SS bila framing wajib terisolasi. [Pilot E04](SC06/SC06_E04.md) dan opsi review dalam panduan scene tidak termasuk primer.

## Jika gagal

- Semua tokoh berulang harus sudah jelas di opening MS. Ini tidak menjamin stabilitas. Bila identitas, geometri wajah, rambut, janggut atau busana berubah, muncul duplikat atau orang baru, atau timing cut tak terkendali, langsung beralih ke SS terpisah.
- Bila render Failed, cek status dan batas Retry. Saat membuat pengganti gunakan still tersimpan, ubah satu variabel bila diperlukan. Tanpa still, ulang QC gambar dan catat ID baru. Jangan menggandakan antrean.

- Identitas, rambut, kostum, benda atau state salah → periksa slot dan thumbnail, betulkan opening. Untuk wajah kecil atau terpotong, atur ulang ukuran dan ruang kepala.
- Sudut salah, kepala berputar, arah mata meleset atau bibir bicara → tegaskan bidang akhir, mata pada pasangan, kepala tetap dan bibir tertutup. Jika cut gagal, pindah ke kedua SS.
- Jika timing meleset, cek handle dan kedua sisi terhadap VO. Jika tak cukup atau reveal bergeser, gunakan dua SS pada tautan fallback dan rakit HY. Jika lukisan bergerak, gunakan still approved. Jangan sembunyikan masalah dengan dissolve.
- Anggaran rekomendasi maksimal satu kandidat dan satu retry terarah per pendekatan. Kurangi bila perlu. Setelah gagal beralih ke fallback kartu, atau minta review bila coverage berubah. Catat penolakan dan pisahkan persetujuan produser.

## Kanvas

SC01 PS-02 adalah teaser. SC02–03 PS-00, SC04 PS-01 di salon lalu SC05 PS-01 di ruang atas sebelum PS-02. SC06 PS-02 sebelum kematian Basil, PS-03 sesudahnya, SH12 mengingat PS-01. SC08 dan kilasan SC09 SH03 memakai PS-04. SC09 SH06 dan SH10 memakai PS-00R, alias restorasi dengan piksel PS-00 persis. SC10 membandingkan PS-00 dan PS-02 sebagai ingatan. Jangan ubah usia Dorian hidup atau gerakkan wajah cat.
