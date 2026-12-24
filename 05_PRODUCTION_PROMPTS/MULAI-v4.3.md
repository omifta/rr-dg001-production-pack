# RR_DG001 · Operator V4.3

Kandidat untuk review · [RRCH V1.4 §07.10](../00_HANDBOOK/RecapsReads_Production_Handbook_V1.4.md) · [Manifest](../04_STORYBOARD_SHOTLIST/GENERATION_CLIPS.csv) · [Audit dan hitungan](../04_STORYBOARD_SHOTLIST/AUDIT_V43.md). V1.2 tetap acuan aktif. Semua timing gambar masih rencana. Tunggu approval aset dan coverage, lalu conform sebelum produksi massal.

## Urutan

Periksa P01, PS-00, L05 dan L04 lebih dahulu. Setelah persetujuan, mulai [SC01 CL001](SC01/RR_DG001_SC01_SH01.md) sebagai kontrol cermin. Uji [Sibyl](SC04/RR_DG001_SC04_CL006.md), [James](SC07/RR_DG001_SC07_CL002.md), [Basil dan Dorian](SC06/RR_DG001_SC06_CL001.md) setelah review opening berdua, lalu [G](SC03/RR_DG001_SC03_CL011.md). Bandingkan dengan [hasil uji produser](../00_HANDBOOK/CASE_STUDIES/RR_DG001_MULTISHOT_E01_E08.md). Jangan ulangi pilot yang sudah diterima.

[SC01](SC01/PANDUAN.md) → [SC02](SC02/PANDUAN.md) → [SC03](SC03/PANDUAN.md) → [SC04](SC04/PANDUAN.md) → [SC05](SC05/PANDUAN.md) → [SC06](SC06/PANDUAN.md) → [SC07](SC07/PANDUAN.md) → [SC08](SC08/PANDUAN.md) → [SC09](SC09/PANDUAN.md) → [SC10](SC10/PANDUAN.md)

1. Buka satu baris primer sesuai urutan. Gunakan sumber approved yang cocok bila tersedia. ID berakhiran OPEN adalah rencana opening, bukan nama aset yang sudah ada. Kartu SH tunggal sekaligus kartu klip. Kartu CL memuat dua SH. Lewati seluruh FALLBACK ONLY selama primer lolos.
2. **Gate A · referensi**. Periksa filename dan persetujuan pada [registry](../04_STORYBOARD_SHOTLIST/ASSET_REGISTRY.csv). Opening ditulis slot 1 / slot 2. P untuk identitas dan gaya, O untuk benda, L untuk ruang, kode look untuk pembanding cahaya. Slot kedua single wajib bebas manusia termasuk bayangan dan pantulan. Dua master wajah hanya untuk MS-2. Semua opening baru satu tahap, tanpa tahap grup. Jika master belum siap, berhenti.
3. Create Video From Prompt → Landscape 16:9, target 1920×1080. Image Type Other, Creative ON, Consistent Character untuk gambar tokoh. Matikan kedua auto-enhance dan Public Gallery Sharing. Salin blok Create Image pertama ke Image Prompt. Alternatif satu referensi hanya jika slot kedua mengganggu dan geometri tetap benar. Lewati pembuatan jika still sudah disetujui.
4. **Gate B · gambar**. Cocokkan wajah, rambut, usia, ekspresi, pakaian, blocking, arah mata, ruang, cahaya, tumpuan, jumlah benda dan state. Setiap wajah penting jelas dan terpisah, dahi dan dagu utuh, frame alami. Tolak kolase, wajah hilang, terlalu kecil, tertutup, duplikat, transfer janggut atau crop berlebihan. Perbaiki master dan ulang QC sebelum video.
5. Pilih still approved, verifikasi thumbnail aktif. Advanced, Video Only (No Sound) dan Manual Video Length ON. Salin hanya blok Generate Video ke Video and Audio Prompt. Gunakan detik pada kartu sesuai UI yang dilaporkan, bilangan bulat 3–10. Jika mode berubah, periksa ulang. Simpan hasil dan metadata asli.
6. **Gate C · video**. Tonton seluruh take dan langkah per frame sekitar cut. SS harus kontinu. MS harus mengikuti setiap HARD CUT pada breakdown. Dua bidang memakai satu cut, tiga bidang memakai dua. Periksa wajah, ekspresi, arah mata, kostum, cahaya dan benda pada awal, tengah, akhir. Tolak morph, kepala berputar menggantikan kamera, bibir bicara, silang sumbu, crop ekstrem, kanvas hidup, transisi ganda, overlap atau dissolve. Cek audio dan mute sumber. Catat semua percobaan di [log](../06_RENDER_QC/RENDER_LOG.csv), sumber terpilih dan endpoint di [ledger](../06_RENDER_QC/ACTUAL_STATE_LEDGER.csv).
7. **Gate D · conform**. Kunci VO. Dengarkan sambil melihat waveform. Pisahkan onset dan cut di [tracker](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM.csv) sesuai [SOP](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM_SOP.md). Pertahankan cut internal jika sesuai. Trim handle, sambung klip di CapCut dengan hard cut. Periksa ±2 detik dan seluruh scene, tanpa gap, overlap atau gerak berulang. Gunakan fps aktual, frame global nol, OUT eksklusif sama dengan IN berikutnya, tutup endpoint 535,720 detik. Jangan geser VO. Catat source range tiap SH dan minta review cut.

## Master baru dan opsi review

Uji [Dorian dan Basil](SC03/RR_DG001_SC03_CL003.md) dan [Dorian dan James](SC07/RR_DG001_SC07_CL003.md) setelah Gate A–B. CL004 lama di kedua scene diserap CL003. ID berikutnya tetap. Pertahankan dua SS bila framing wajib terisolasi. [Pilot E04](SC06/SC06_E04.md) dan opsi review dalam panduan scene tidak termasuk primer.

## Jika gagal

- Identitas, rambut, kostum, benda atau state salah → periksa slot dan thumbnail, betulkan opening. Untuk wajah kecil atau terpotong, atur ulang ukuran dan ruang kepala.
- Sudut salah, kepala berputar, arah mata meleset atau bibir bicara → tegaskan bidang akhir, mata pada pasangan, kepala tetap dan bibir tertutup. Jika cut hilang, berlebih, melebur atau salah subjek, gunakan satu HARD CUT dengan subjek tujuan yang jelas.
- Jika timing meleset, cek handle dan kedua sisi terhadap VO. Jika tak cukup atau reveal bergeser, gunakan dua SS pada tautan fallback dan rakit HY. Jika lukisan bergerak, gunakan still approved. Jangan sembunyikan masalah dengan dissolve.
- Anggaran rekomendasi maksimal satu kandidat dan satu retry terarah per pendekatan. Kurangi bila perlu. Setelah gagal beralih ke fallback kartu, atau minta review bila coverage berubah. Catat penolakan dan pisahkan persetujuan produser.

## Kanvas

SC01 PS-02 adalah teaser. SC02–03 PS-00, SC04 PS-01 di salon lalu SC05 PS-01 di ruang atas sebelum PS-02. SC06 PS-02 sebelum kematian Basil, PS-03 sesudahnya, SH12 mengingat PS-01. SC08 dan kilasan SC09 SH03 memakai PS-04. SC09 SH06 dan SH10 memakai PS-00R, alias restorasi dengan piksel PS-00 persis. SC10 membandingkan PS-00 dan PS-02 sebagai ingatan. Jangan ubah usia Dorian hidup atau gerakkan wajah cat.
