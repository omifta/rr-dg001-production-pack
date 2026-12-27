# RECAPSREADS — COMPLETE FILM PRODUCTION TUTORIAL V1.0

> [V4.7 · Standar produksi dan contoh R2](../05_PRODUCTION_PROMPTS/PRODUKSI-V47.md) · Variasi visual kecil diterima selama identitas, ruang dan aksi tetap konsisten.

> **V4.6 · SC03** · [Panduan FIN dan hasil uji](../05_PRODUCTION_PROMPTS/SC03/FIN-V46.md). CL003 memakai DORIAN_GRAY_FIN, slot 1 Basil P02 kiri dan slot 2 Dorian P01 kanan. Urutan ini khusus CL003. Pertahankan rute lain.

**RR_DG001_REV_002 · 9 Desember 2026 · Bahasa operator: Indonesia**

Manual kerja untuk *The Picture of Dorian Gray*, novel revisi 1891 karya Oscar Wilde. Status sumber adalah snapshot `main` pada merge PR #2 (`b98773f`); periksa keputusan produser terbaru sebelum produksi. Manual ini tidak menyetujui aset, cut, hak, atau gate. Jika instruksi bertentangan, ikuti [AGENTS.md](../AGENTS.md) dan minta keputusan produser; jangan mendesain ulang diam-diam.

**Pembaruan kandidat V4.5** · Ikuti [aturan referensi dan MS bersyarat](../05_PRODUCTION_PROMPTS/REFERENSI-V45.md) sebelum memakai contoh SS di bawah. Untuk SC03 gunakan [tutorial mandiri](../05_PRODUCTION_PROMPTS/SC03/Tutorial-SC03.md) dan [manifest](../04_STORYBOARD_SHOTLIST/GENERATION_CLIPS.csv) untuk slot, durasi dan prompt. Tabel M/S di bawah merekam baseline. Simpan still sebelum I2V. Mute sumber dan hanya gunakan Foley terpisah setelah [review](SOUND_DESIGN_BIBLE.md).

## Bab 01 — Gambaran produksi

HCBS adalah ringkasan dan analisis sinematik dengan narasi asli bahasa Inggris, acting diam tanpa dialog karakter, dan gambar 16:9. **Audio First** berarti narasi yang sudah disetujui menjadi landasan durasi dan makna; gambar mengikuti audio, bukan sebaliknya. `M` adalah kandidat image-to-video (I2V), `S` adalah still untuk editor. Rencana berisi 125 kandidat M dengan fallback still editorial (V0.4 historis: 78 M dan 47 S), 28 cue, 10 scene, sepanjang 535.720 detik. Angka ini rencana, bukan hasil conform atau pengukuran audio baru.

```mermaid
flowchart LR
  A[Script dan VO terkunci] --> B[Review G4 dan dependensi aset]
  B --> C[Master dan anchor disetujui]
  C --> D[G4.1 dengar audio dan conform]
  D --> E[Pilot SC01 dan QC]
  E --> F[Produksi scene bertahap]
  F --> G[Edit dan QC G7 dengan footage]
  G --> H[Review produser dan pemeriksaan rilis]
```

| Keadaan berdasarkan [status pack](../00_README_AND_STATUS.md) | Makna operasional |
|---|---|
| G0 conditional GO; G1 approved | Pertahankan script V0.1. |
| G2 approved / conditional handoff | RR-N01 Sadaltager dan selected takes terkunci; integritas PCM master dan 28 cue telah diperiksa. Listening conform dan bukti hak komersial masih terbuka. Jangan regenerate. |
| G3 konsep approved | Itu bukan persetujuan master hasil render. Registry pada baseline menunjukkan aset belum dihasilkan/diverifikasi. |
| G4 ready for review | Shot list belum disetujui sebagai gate; jangan bulk render. |
| G4.1 workflow diotorisasi, PR #2 merged | SOP dan tracker ada di main; masing-masing cut masih pending. |
| G5–G9 pending | Hasil gambar, motion, edit dan rilis perlu QC dan keputusan produser. |

ChatGPT membantu menyiapkan arahan dan handoff untuk keputusan produser; Codex menerapkan perubahan repository yang diotorisasi; GitHub menyimpan versi dan PR untuk review; VideoExpress menghasilkan kandidat visual; editor menyusun gambar dan audio. Produser memutuskan approval. Jangan menafsirkan PASS teknis sebagai persetujuan produser.

## Bab 02 — Persiapan produksi

1. **Wajib:** buka [README/status](../00_README_AND_STATUS.md), [storyboard](../04_STORYBOARD_SHOTLIST/STORYBOARD.md), [shot list](../04_STORYBOARD_SHOTLIST/SHOT_LIST.csv), [cue map](../04_STORYBOARD_SHOTLIST/CUE_TO_SHOT_MAP.csv), [cue sheet](../02_EDITORIAL/NARRATION_CUE_SHEET.csv), dan [registry](../04_STORYBOARD_SHOTLIST/ASSET_REGISTRY.csv). Script dan offsets tetap utuh. Folder `01_RESEARCH_RIGHTS` menyimpan sumber dan hak; `03_VISUAL_BIBLE` desain; `05_PRODUCTION_PROMPTS` prompt per shot; `06_RENDER_QC` catatan take; `07_POST_PRODUCTION` edit.
2. Siapkan penyimpanan lokal yang dibackup untuk audio sumber, master disetujui, kandidat gambar, video, still, LCF, proyek editor, ekspor dan lisensi. **Contoh konvensi lokal, bukan nama file yang sudah ada:** `RR_DG001_SC01_SH01_IMG_T01` atau `RR_DG001_SC01_SH01_VID_T01`, tambahkan ekstensi aktual. Nama harus unik dan tercatat; jangan mengisi filename registry sebelum file nyata ada. Jangan commit WAV atau media besar.
3. Dapatkan master VO produser yang benar atau selected cue WAV beserta manifest dan offset; cek versi/trim. [manifest.json](../02_EDITORIAL/manifest.json) dan cue sheet adalah metadata, bukan bukti mendengarkan master. Full master tidak tersedia untuk pemeriksaan independen pada penyusunan pack. Hak komersial voice/account juga perlu bukti; [rights ledger](../01_RESEARCH_RIGHTS/SOURCE_RIGHTS_LEDGER.csv) mencatat item yang harus dicek ulang dan sebagian barisnya lebih lama dari status G2. Jangan menyimpulkan VO belum dipilih dari baris lama tersebut.
4. **Tidak perlu diulang:** G1, G2, script, model suara, cue offsets dan style lock. Konsep REV_007A sudah disetujui. Gunakan handbook aktif RRCH V1.1 dan periksa master aktual.
5. Buka [SC01 start](../04_STORYBOARD_SHOTLIST/START_HERE_SC01.md) dan [G4 checklist](../04_STORYBOARD_SHOTLIST/G4_APPROVAL_CHECKLIST.md). Review G4 dan [addendum](../04_STORYBOARD_SHOTLIST/G3_CONTROLLED_ASSET_ADDENDUM.md) bersama produser. Konsep dan keputusan REV_007A tercatat dalam addendum. Periksa approval master aktual di registry.

## Bab 03 — Produksi master aset

**Tujuan:** menghasilkan acuan berulang, bukan merender semua shot. Mulai P01, keputusan PS-00, L05/L04 dan pilot SC01. Gunakan [G3 checklist](../03_VISUAL_BIBLE/G3_APPROVAL_CHECKLIST.md), [style bible](../03_VISUAL_BIBLE/STYLE_AND_LOOK_BIBLE.md), dan [reference routing](../03_VISUAL_BIBLE/VISUAL_REFERENCE_ROUTING.md).

1. **Karakter:** buka [character prompts](../03_VISUAL_BIBLE/CHARACTER_MASTER_PROMPTS.md), pilih blok karakter P01–P07 yang disetujui; baca [character bible](../03_VISUAL_BIBLE/CHARACTER_BIBLE.md). Portrait master 9:16, identitas orisinal, bibir tertutup. Salin blok English lengkap yang berlaku, termasuk full RR-S01 V1.2 yang disetujui dari pack; jangan menganggap ringkasan gaya sebagai penggantinya. Jika blok master dan style lock tidak selaras, berhenti dan minta handoff koreksi, bukan menebak. Review usia tampak, wajah, rambut, anatomi dan tekstur painterly; produser memilih master.
2. **Lingkungan:** [environment prompts](../03_VISUAL_BIBLE/ENVIRONMENT_MASTER_PROMPTS.md) dan [location bible](../03_VISUAL_BIBLE/LOCATION_BIBLE.md) menentukan geometri. Buat plate face-free untuk penggunaan bersama karakter; pastikan tidak ada orang, bayangan atau refleksi manusia. Bandingkan letak jendela, pintu, arah cahaya, warna dan skala. Lokasi/anchor yang belum memiliki prompt atau persetujuan lengkap harus ditanyakan, bukan direka.
3. **Prop:** buka [prop prompts](../03_VISUAL_BIBLE/PROP_MASTER_PROMPTS.md) dan [prop bible](../03_VISUAL_BIBLE/PROP_BIBLE.md). Pilih ID yang diperlukan, pertahankan jumlah dan bentuk. O02 mirror dan O04 lock penting untuk pilot. Gunakan konsep REV_007A dan periksa master aktual.
4. **Portrait states:** baca [portrait system](../03_VISUAL_BIBLE/PORTRAIT_EVOLUTION_SYSTEM.md) dan [prompts](../03_VISUAL_BIBLE/PORTRAIT_MASTER_PROMPTS.md). Setelah master full-length PS-00 lolos QC, buat state terpisah PS-01, PS-02, PS-03, PS-04 dengan frame, pose, kostum dan identitas lukisan tetap. PS-00R memakai master PS-00 asli. PS-01 adalah perubahan awal, PS-02 sebelum kematian Basil, PS-03 sesudahnya, PS-04 kemunafikan. Jangan morph dalam shot atau memakai wajah lukisan rusak sebagai identitas Dorian hidup. PS-02 di SC01 adalah flash-forward simbolik.
5. **Wardrobe:** gunakan [wardrobe continuity](../03_VISUAL_BIBLE/WARDROBE_CONTINUITY.md) dan ID di shot. Master karakter mengunci identitas dan gaya, bukan pencahayaan studio untuk scene. Dorian tetap muda; kostum berganti hanya sesuai konteks yang disetujui. **Look anchor:** cocokkan [lighting bible](../03_VISUAL_BIBLE/LIGHTING_AND_COLOUR_BIBLE.md), anchor di shot list, dan addendum yang relevan; buat atau pilih gambar aktual setelah keputusan desain. L05-A adalah acuan warm residence dan L04-N schoolroom dingin. Jangan menganggap anchor teks sebagai gambar yang sudah approved.
6. Untuk setiap kandidat, simpan versi dan referensi aktual; periksa pada ukuran penuh, catat kegagalan dan minta produser memilih. Isi `actual_filename`, status dan `approved_by` di registry hanya berdasarkan hasil nyata dan sign-off. Lanjut ke shot yang bergantung padanya setelah identitas, style, prop dan anchor relevan disetujui. Jika gagal, satu candidate dan satu targeted retry per pendekatan; setelah itu hentikan dan minta approval sebelum mengubah coverage/metode. Jangan mengganti master approved hanya karena prompt baru ada.

## Bab 04 — Audio-to-Shot Conform

Sumber kerja: [SOP](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM_SOP.md), [tracker](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM.csv), cue sheet dan [timing notes](../04_STORYBOARD_SHOTLIST/PLATFORM_AND_TIMING_NOTES.md). **Wajib sebelum mengunci durasi generator**, dilakukan per scene; G7 memeriksa ulang dengan footage terpilih.

1. Import master VO yang benar ke editor, tempatkan pada timeline master dan lock track. Jika hanya cue WAV terverifikasi tersedia, tempatkan pada offset global cue sheet; jangan menambahkan head/gap dua kali. Master penuh tetap acuan final. Jangan trim, stretch, regenerate, atau menggeser offset VO.
2. Tetapkan fps aktual berdasarkan output editor yang dipilih, bukan asumsi. Dengarkan berulang sambil melihat waveform; tentukan onset frase yang benar-benar didengar. Waveform saja tidak mengidentifikasi kata. Catat `source_audio` dan `measured_phrase_start` global; gunakan N/A untuk awal gambar tanpa speech jika relevan.
3. Pilih cut bermotivasi makna/reaksi, tidak wajib pada akhir kalimat. Snap satu shared boundary ke grid; `conformed_out` shot sebelumnya = `conformed_in` berikutnya. Catat `timeline_fps`, `in_frame` nol-based, `out_frame_exclusive`, dan `conformed_seconds = (out − in) / fps`. Pastikan picture mencakup audio termasuk head, gap dan tail; frame terakhir menutupi endpoint audio. Catat selisih sub-frame, jangan retime VO.
4. Isi `cut_reason` dan notes, pertahankan semua `planned_*` dan `actual_audio_*`. Setelah lengkap gunakan `CONFORMED — REVIEW`; `APPROVED` hanya setelah sign-off produser. Saat boundary berubah, update kedua sisi dan review tetangga. Tanpa WAV atau keputusan edit, biarkan field terukur kosong dan `PENDING CONFORM`.

| Istilah | Arti |
|---|---|
| Audio cue | Durasi selected WAV/interval cue; ukur sumber yang benar. |
| Planned picture | Alokasi estimasi dalam shot list, termasuk gap; bukan onset ucapan. |
| Conformed picture | Durasi frame yang dipilih dan direview pada fps aktual. |
| Generator duration | Mode yang benar-benar tersedia di akun; pilih cukup untuk slot dan idealnya handle 0,5–1 detik jika ekonomis. |
| Usable footage | Bagian hasil aktual yang bersih setelah QC, dapat lebih pendek dari output. |

Contoh hipotetis SOP: slot 2,967 detik dapat memakai 4 detik **jika tersedia**, lalu trim; 3 detik juga mungkin tetapi handle tipis. Mode tidak selalu menyediakan angka bulat yang diinginkan. Untuk POST STILL durasi ditentukan di editor; tidak ada I2V. Jika footage pendek, jangan paksa freeze pada aksi penting atau ubah VO; evaluasi coverage yang diotorisasi.

## Bab 05 — Create Image di VideoExpress.ai

1. Buka file shot di `05_PRODUCTION_PROMPTS/SCxx`, cocokkan `ref1/ref2`, wardrobe, anchor, opening dan dependency dengan shot list dan registry. Upload **file aktual yang sudah approved**, bukan nama yang ditebak. Satu aktor: master identitas + plate face-free opsional; dua aktor: dua master berbeda; tiga wajah atau lebih default split coverage. Insert memakai prop/room; portrait insert memakai state portrait. Dua referensi adalah baseline konservatif, bukan klaim batas platform.
2. Pilih rasio frame shot 16:9 jika tersedia, lalu salin **seluruh isi blok** `CREATE IMAGE — COPY-PASTE` dari file shot, termasuk reference authority dan RR-S01 V1.2. Teks `OPERATOR ONLY`, tabel cue, instruksi QC dan label Markdown di luar blok bukan prompt. Jangan salin kedua blok primary dan fallback sekaligus. Bila primary gagal, fallback satu referensi adalah pilihan, bukan render tambahan wajib; upload hanya referensi yang disebut blok fallback.
3. Verifikasi di akun aktual mode, jumlah slot referensi, rasio, durasi, output fps, opsi audio dan hak akun sebelum menekan generate; jangan mengasumsikan kontrol atau entitlement. Tinjau hasil pada ukuran penuh: wajah tepat, style painterly, kostum, prop, cahaya, komposisi, anatomi dan tidak ada wajah/refleksi tambahan. Simpan dengan ID shot/take, log hasil nyata. Setelah satu retry terarah gagal, hentikan pendekatan dan review coverage dengan produser.
4. Contoh copy-ready untuk produksi adalah blok English lengkap pada [SH01](../05_PRODUCTION_PROMPTS/SC01/RR_DG001_SC01_SH01.md); salin langsung dari bagian `CREATE IMAGE — COPY-PASTE` setelah P01/O02 dan L05-A tersedia dan disetujui. Jangan menyusun ulang atau mengganti style DNA. Hasil yang lolos QC masih memerlukan pilihan/approval produser sebelum dipakai sebagai opening frame.

## Bab 06 — Generate Video

- **B — default:** satu shot independen yang berpijak pada master dan opening image approved, lalu dipotong di editor. Ini bukan rantai fisik antar-shot.
- **C — hanya bila cocok dan diizinkan:** satu aksi termotivasi dengan kontak/tumpuan terlihat dan kamera terkunci; lebih aman satu aktor. Periksa metode di shot list, jangan mengganti routing sendiri.
- **A — hanya bila direct continuation memang diperlukan:** mulai dari Last Clean Frame (LCF) approved dari trim yang usable, kamera dan state terkunci; evaluasi setelah satu continuation. Jangan memakainya hanya untuk menghubungkan semua shot. Metode D/R ditunda.

Untuk M: gunakan **exact approved opening image**, salin `GENERATE VIDEO — COPY-PASTE` shot yang sama, verifikasi mode dan pilih durasi yang cukup setelah conform. Pertahankan satu aksi dominan, satu shot kontinu, awal–tengah–akhir, kamera sesuai prompt, bibir alami tertutup dan hold endpoint bersih. Mute native audio di edit; tidak ada narasi/musik native. Hasil gerak dan durasi tidak dijamin. Periksa awal, tengah dan akhir; satu retry terarah bila gagal, lalu hentikan/reroute dengan approval bila mengubah coverage. Untuk S, gunakan still approved dan gerakan crop halus di editor sesuai shot; **tidak** kirim ke I2V.

**Contoh copy-ready English — video SH02**, hanya setelah opening image approved dan mode akun diverifikasi. Ini adalah blok asli dari prompt SH02:

```text
[OPENING FRAME AND STYLE LOCK — HIGHEST PRIORITY]
Use the selected approved image as the exact opening frame and sole visual authority. Preserve the approved cinematic painterly 3D rendering, facial identity if present, body and head proportions, hair, costume, materials, object geometry, room, perspective and lighting. Never convert this scene to live-action.

[SILENT PERFORMANCE AND ACTION]
Closed dark oak schoolroom door with brass lock, no person, shadow across floor.
All visible people remain silent, with naturally closed lips. If no human is visible, no human enters. Early: establish the exact opening state. Middle: A slow, very slight camera advance toward the stationary lock; no door movement. Final: settle in the resulting state and hold a clean edit point. Do not initiate another action.

[CAMERA AND CONTINUITY]
One continuous shot. Very slow advance toward the lock. Preserve the established framing and axis; keep the subject readable and any required physical contact visible. Maintain the original source light, exposure, white balance, contrast, saturation, shadow softness and painterly textures. No new angle, cut, orbit, abrupt zoom, relighting, flicker, warp, identity drift, object duplication or body morph.

[CLOSING STATE]
Hold the final described gaze, position or environmental state without additional motion. Keep all unmentioned objects and figures unchanged. No graphic violence, speech, narration, music, subtitles or text. Quiet ambience only if native audio is generated; mute native audio in edit.
```


## Bab 07 — QC render dan pencatatan

1. **Image:** PASS jika identitas, style, prop, jumlah wajah, anatomi, kostum dan geometri sesuai approved reference; REJECT jika jari ekstra, wajah bergeser, material plastik/foto, frame lukisan berubah, refleksi manusia tidak diminta, atau kontak mustahil. AMBER untuk keraguan yang perlu review, bukan approval.
2. **Motion:** tonton normal speed dari awal sampai akhir. PASS bila opening cocok, gerak terbatas dan hold usable; REJECT jika bibir bergerak seperti bicara, wajah/tangan morph, kamera meloncat, aksi kedua muncul atau prop berduplikasi. Periksa cut terhadap tetangga dan satu scene dengan VO. Tidak ada QC visual/audio aktual yang diklaim manual ini.
3. Dalam [RENDER_LOG.csv](../06_RENDER_QC/RENDER_LOG.csv), catat setiap take dengan `shot_id`, `take_id` unik per jenis aset, `asset_type`, `method`, `variant`, versi prompt, referensi aktual, `render_seconds`, `usable_seconds`, biaya jika diketahui, hasil kolom QC yang relevan, status, sebab gagal dan notes. Simpan riwayat REJECT; append take baru, jangan timpa. Gunakan nilai yang terukur saja.
4. Dalam [ACTUAL_STATE_LEDGER.csv](../06_RENDER_QC/ACTUAL_STATE_LEDGER.csv), catat take terpilih dan trim aktual, pose, posisi layar, eyeline, tangan, wardrobe, prop terlihat, axis, anchor, cahaya, audio, endpoint dan opening berikutnya. Off-crop = UNKNOWN atau INFERRED sesuai bukti; jangan menulis yang tidak terlihat sebagai observasi. Isi `approval` hanya setelah keputusan produser.
5. LCF adalah frame bersih terakhir **dalam trim usable**, bukan otomatis frame terakhir file mentah. Ekspor dan catat filename serta timestamp hanya bila relevan untuk continuity/Method A. Still tidak memerlukan video LCF; gunakan N/A bila tidak relevan. Jangan chain SC01 yang direncanakan B.

## Bab 08 — Editing sinematik dan transisi

Gunakan [edit plan](EDIT_TIMELINE.md), shot list dan audio actual. Contoh di bawah adalah teknik editorial, bukan izin mengubah shot atau metode. Hard cut adalah default.

| Teknik | Cara praktis dan kapan dipakai |
|---|---|
| Cut on Meaning | Dengarkan perubahan fokus; potong ke pintu saat makna pintu muncul, setelah marker didengar. |
| Hard Cut | Sambung dua frame langsung; pilih pada perubahan informasi atau reaksi, bukan otomatis tiap akhir kalimat. |
| Cutaway / insert | Potong ke lock atau portrait untuk memberi konteks dan menyembunyikan perpindahan waktu yang tidak perlu. |
| Reaction | Setelah informasi, tampilkan respons yang relevan agar penonton mengerti akibatnya. |
| Match Cut | Hubungkan bentuk/komposisi yang sepadan, misalnya wajah hidup ke wajah lukisan, hanya jika maknanya jelas. |
| Cut on Action | Potong pada gerakan yang secara fisik cocok; gunakan hanya jika kedua take benar-benar kompatibel dan aksi penting tidak hilang. |
| Eyeline Match | Arah pandang karakter dan posisi objek/reverse harus masuk akal; lihat hasil tetangga, bukan hanya rencana. |
| Screen Direction | Pertahankan arah gerak dan posisi relatif dalam aksi berlanjut; establishing/ellipsis yang jelas dapat menjelaskan perubahan. |
| 180-degree rule | Bayangkan garis antara subjek; pertahankan sisi kamera untuk arah pandang yang konsisten, atau jelaskan perpindahan. |
| 30-degree rule | Sebagai panduan, ubah sudut atau ukuran framing secara cukup nyata agar dua gambar serupa tidak meloncat; bukan angka wajib tanpa kamera nyata. |
| Editorial Ellipsis | Lewati waktu/perjalanan yang tidak penting dengan insert atau perubahan lokasi bermotivasi, tanpa menghilangkan beat cerita. |
| Audio Bridge | Biarkan narasi/ambience yang sesuai berlanjut di atas dua gambar untuk menyatukan ruang atau ide. |
| J-cut / L-cut | J: audio berikutnya mulai sebelum gambarnya; L: audio sebelumnya berlanjut setelah cut. Gunakan ambience berlisensi; VO terkunci dan offset tidak berubah. |
| Motivated Cross Dissolve | Opsional untuk perubahan waktu atau ingatan yang jelas; bukan perbaikan untuk kontinuitas rusak. |
| Fade to Black | Opsional pada akhir atau transisi waktu yang disetujui, jangan menutupi shot yang gagal. |

Shot independen dapat koheren bila makna, arah pandang, wardrobe, cahaya dan geography cocok. Contoh SC01 adalah rangkaian simbolik: tidak perlu Dorian berjalan dari cermin ke schoolroom. Sebaliknya, aksi dengan kontak atau perpindahan fisik penting memerlukan bukti state dan boundary yang cocok; bila footage tidak mendukungnya, jangan menyamarkan cerita yang hilang—minta keputusan coverage.

## Bab 09 — Praktik lengkap SC01

Baca empat file shot, [SC01 start](../04_STORYBOARD_SHOTLIST/START_HERE_SC01.md) dan SOP. Semua berikut adalah **rencana**, bukan timestamp frasa hasil listening. `CUE_001` audio tercatat 00:00:00.500–00:00:16.210 = 15,710 detik. Gambar mulai 00:00:00.000 dan berlanjut ke cue berikutnya pada 00:00:17.610: head 0,500 + audio 15,710 + gap 1,400 = 17,610 detik. Angka dalam shot dibagi dengan estimasi 55% word share dan 45% equal-shot share, bukan pengukuran kata.

```mermaid
flowchart LR
  A[00:00.000 SH01 cermin] -->|06.348| B[SH02 pintu]
  B -->|09.315| C[SH03 ECU portrait / I2V]
  C -->|13.003| D[SH04 reaksi]
  D -->|17.610| E[SC02]
```

**Semua boundary diagram dalam mm:ss.sss dan planned.** VO CUE_001 dimulai 00:00.500 dan berakhir 00:16.210; gap sampai 00:17.610. Setelah mendengar WAV, keputusan conform dapat berbeda tanpa menggeser cue. Sebelum mulai, produser review G4/addendum dengan konsep portrait full-length; approved P01, PS-00 lalu PS-01 dan PS-02, O02/O04, L05-A dan L04-N, serta catat nama file aktual. Tidak ada filename master yang dapat diasumsikan dari registry.

### SH01 — Dorian dan mirror

- [Prompt SH01](../05_PRODUCTION_PROMPTS/SC01/RR_DG001_SC01_SH01.md); frase: “Imagine looking into a mirror and seeing the same young face for the rest of your life.” Slot 00:00:00.000–00:00:06.348, 6,348 detik; B / M. Ref 1 P01, ref 2 O02 face-free; anchor L05-A, wardrobe DOR-C04. O02 bila dipakai harus approved; cek registry dan file aktual.
- **Create Image:** upload P01 dan O02 approved sesuai primary; salin seluruh blok `CREATE IMAGE — COPY-PASTE`. Dorian duduk di sisi cermin, wajah terlihat langsung, hanya ruangan kosong dalam refleksi. QC identitas, style, tangan/tumpuan, wardrobe, cermin dan tidak ada wajah duplikat. Fallback single P01 hanya jika primary gagal.
- **Generate Video:** pakai still approved sebagai opening, salin blok video SH01; tatapan mempelajari cermin lalu settle, kamera locked, bibir diam. Periksa mode lebih panjang yang tersedia dan cukup untuk slot conform. Jika hanya mode 5 detik tersedia, pilot menyarankan hold still singkat yang termotivasi **hanya jika alami** atau split/reconform setelah audio; perubahan coverage/timing perlu review/approval. Jangan loop atau mengubah kecepatan. Ukur usable aktual.
- **Edit/QC:** mulai picture pada head, cek mata, pantulan, exposure dan hold. Hard cut bermakna ke insert pintu setelah mendengar audio; lokasi berikut simbolik. Catat setiap image/video take di render log, state/trim approved di ledger dan keputusan marker/boundary pada tracker conform.

### SH02 — pintu dan lock

- [Prompt SH02](../05_PRODUCTION_PROMPTS/SC01/RR_DG001_SC01_SH02.md); frase: “Somewhere behind a locked door,”. 00:00:06.348–00:00:09.315, 2,967 detik; B / M. Ref O04, L04 bila dipakai; anchor L04-N. Pintu oak tertutup dan brass lock, tanpa orang.
- **Create Image:** upload O04 approved dan L04 face-free bila dipakai sesuai primary; salin blok image SH02. QC geometri pintu/lock, cahaya dan absennya figur/bayangan manusia. Fallback satu referensi sesuai blok shot bila perlu.
- **Generate Video:** exact opening image, salin blok video SH02: advance kamera sangat kecil menuju lock yang diam, tanpa pintu bergerak, lalu hold. 5 detik adalah saran prompt **jika tersedia**; pilih mode cukup setelah conform dan trim footage yang bersih. Bila gerak gagal, still approved/crop editorial yang termotivasi adalah fallback yang disebut shot; jangan mengubah rencana tanpa review yang sesuai.
- **Edit/QC:** cek tidak ada warp, orang atau perubahan lock. Hard cut ke portrait sebagai reveal, bukan bukti bahwa kamera melewati pintu. Catat take, state aktual dan boundary conform pada tiga CSV yang relevan.

### SH03 — portrait rusak, I2V

- [Prompt SH03](../05_PRODUCTION_PROMPTS/SC01/RR_DG001_SC01_SH03.md); frase: “a portrait grows older, darker, and more cruel.” 00:00:09.315–00:00:13.003, 3,688 detik; B / M. PS-02 approved sebagai referensi utama; L04 bila dipakai, L04-N anchor. Ini flash-forward simbolik, bukan penuaan Dorian hidup.
- **Create Image:** gunakan crop approved PS-02 atau buat still sesuai blok image SH03 dengan PS-02 dan L04 approved jika dibutuhkan. QC identitas lukisan, pose, frame, tekstur kanvas dan kondisi PS-02; jangan munculkan wajah hidup. Jika crop tidak cocok, regenerate still dari approved asset sesuai shot, bukan ubah desain.
- **Video:** Gunakan ECU frontal PS-02 dengan kedua mata dan mulut terbaca. Sisakan margin untuk push maju sangat perlahan. Jaga lukisan diam hingga clean hold. Jika artwork atau framing bergeser, gunakan still approved. Catat take dan cut hasil conform.

### SH04 — reaksi

- [Prompt SH04](../05_PRODUCTION_PROMPTS/SC01/RR_DG001_SC01_SH04.md); frase: “Would you still want that gift?” 00:00:13.003–00:00:17.610, 4,607 detik; B / M. P01 dan L05 face-free bila dipakai, L05-A, DOR-C04. Close-up tanpa mirror di crop.
- **Create Image:** upload P01 dan L05 approved sesuai blok primary; salin blok image SH04. QC wajah muda, kostum, cahaya dan posisi mata; fallback P01 saja sesuai blok bila primary gagal.
- **Generate Video:** gunakan opening approved dan blok video SH04: gaze settle dengan ketidakpastian tertahan, kamera locked, bibir diam. Prompt menyarankan 5 detik **jika mode tersedia**; cek durasi aktual dan cukupnya handle setelah conform. Jika gagal, satu retry lalu still/crop yang didukung prompt atau review coverage.
- **Edit/QC:** hard cut dari portrait menuju reaksi untuk mengembalikan fokus ke pertanyaan; tahan melalui gap ke SC02 bila sesuai audio. Catat take, trim/endpoint, approval dan shared boundary. Bandingkan P01/wardrobe dengan SH01 tanpa memaksa continuity fisik.

**Checklist pilot:**

- [ ] G4 dan keputusan desain yang relevan direview; master, props dan anchor aktual diapprove dan diregister.
- [ ] Selected cue/master didengar pada offset yang benar; fps dan shared cuts dicatat, VO tidak berubah.
- [ ] SH01 image dan motion diuji dahulu; SH02/SH04 independen; SH03 menguji push perlahan pada PS-02 yang diam.
- [ ] Setiap take dicatat termasuk yang gagal; produser memilih, ledger diisi dari footage nyata.
- [ ] Tonton pilot normal speed dan di ponsel dengan VO, cek identitas/refleksi/continuity; produser review sebelum memperluas produksi.

## Bab 10 — Roadmap SC02–SC10

Jumlah, cue, durasi dan referensi berikut diturunkan dari shot list; **durasi adalah planned picture**, termasuk gap, bukan durasi ucapan. Daftar referensi adalah gabungan kebutuhan seluruh scene, bukan instruksi upload semuanya sekaligus. Untuk tiap shot gunakan `ref1/ref2`, prompt dan dependency aktual. Konsep O11, O12 dan P08 telah disahkan. File master tetap perlu QC.

| Scene dan tujuan | Cue | Slot / detik | M / S | Referensi dari shot list; cek approval & anchor |
|---|---|---:|---:|---|
| SC02 — perkenalan buku dan spoiler | CUE_002–CUE_002 | 5 / 22.530 | 5 / 0 | L01, L04, L05, O04, O08, O11, P01, PS-00; anchor L01-D, L04-N, L05-A |
| SC03 — pertemuan dan permohonan Dorian | CUE_003–CUE_006 | 16 / 59.090 | 16 / 0 | L01, O08, O12, P01, P02, P03, PS-00; anchor L01-D |
| SC04 — Sibyl dan konsekuensi penolakan | CUE_007–CUE_010 | 20 / 76.790 | 20 / 0 | L03, L05, P01, P02, P03, P04, PS-01; anchor L03-B, L03-E, L03-S, L05-A, L05-D |
| SC05 — tahun tersembunyi dan potret | CUE_011–CUE_014 | 18 / 80.940 | 18 / 0 | L02, L04, L05, O02, O03, O04, O06, O07, P01, P03, PS-01, PS-02; anchor L02-A, L04-N, L05-A, L05-D |
| SC06 — Basil dan rahasia | CUE_015–CUE_017 | 17 / 69.710 | 17 / 0 | L03, L04, L05, O04, O05, P01, P02, P06, PS-01, PS-02, PS-03; anchor L03-E, L04-N, L05-A, L05-D |
| SC07 — masa lalu kembali | CUE_018–CUE_020 | 13 / 58.070 | 13 / 0 | L06, L08, P01, P05; anchor L06-N, L08-D |
| SC08 — pertobatan semu | CUE_021–CUE_023 | 11 / 51.230 | 11 / 0 | L02, L04, L05, L09, O02, P01, P07, PS-04; anchor L02-A, L04-N, L05-A, L09-D |
| SC09 — akhir dan pemulihan portrait | CUE_024–CUE_025 | 10 / 44.180 | 10 / 0 | L04, O04, O06, P01, P08, PS-00, PS-04; anchor L04-F, L04-N |
| SC10 — interpretasi dan CTA | CUE_026–CUE_028 | 11 / 55.570 | 11 / 0 | L01, L03, L04, L05, O02, O11, P01, P02, P04, PS-00, PS-02; anchor L01-D, L03-S, L04-N, L05-A |

### Urutan kerja dan risiko scene

- **SC02:** title, author, tanggal dan spoiler ditambahkan di editor; pastikan teks sesuai script, bukan tulisan hasil AI. P01/PS-00 dan room/props harus tersedia untuk shot terkait. Cocokkan referensi visual per insert.
- **SC03:** bangun studio L01-D, P01/P02/P03, PS-00 dan alat artis; perhatikan eyeline studio, costume dan portrait pristine. Konsep O12 sudah tercatat di REV_007A. Verifikasi berkas dan approval sebelum dipakai.
- **SC04:** P04 dan P01/P02/P03; bedakan SIB-C01 offstage dan SIB-C02 stage, arah pandang penonton/panggung dan L03-S/B/E. Pertama kali PS-01 muncul; lokasi dan chronology harus sesuai keputusan produser. Perlakukan peristiwa sensitif secara non-grafis.
- **SC05:** schoolroom, salon dan tahun tersembunyi; jaga Dorian muda, PS-01/PS-02, O03/O04/O06/O07 dan state prop. Relokasi lukisan harus terbaca tanpa tampil di dua ruangan sekaligus; perubahan pertama terjadi di L05 sebelum relokasi ke L04.
- **SC06:** P01/P02/P06 dan portrait PS-02/PS-03; cek urutan sebelum/sesudah Basil, keputusan lokasi Alan serta kesinambungan pintu, cahaya dan arah pandang. Hindari aksi/kekerasan grafis; catat perbedaan sumber untuk produser.
- **SC07:** P01/P05, L06-N/L08-D; jaga usia/desain James yang akhirnya disetujui, kabut, lampu dan screen direction. Desain pelaut berusia tampak pertengahan tiga puluhan sudah disahkan. Master aktual menunggu QC.
- **SC08:** P01/P07, L02/L09/L04 dan PS-04; bedakan kenangan countryside dari schoolroom, pertahankan portrait yang sama dan kondisi hypocrisy, tanpa morph.
- **SC09:** P01, P08, O04/O06, PS-04 dan PS-00; pintu dan reaksi menyiratkan kejadian non-grafis. Gunakan konsep P08 dan penempatan O06 yang telah disahkan; cocokkan cincin awal/akhir dan gunakan PS-00 approved yang sama untuk restorasi.
- **SC10:** P01/P02/P04, studio/panggung dan insert O11, O02, PS-00/PS-02; beda visual recall dari chronology literal. Tambahkan text dan CTA di editor; master aktual O11 menunggu QC.

**Checklist untuk masing-masing scene:**

- [ ] Buka prompt dan dependency setiap shot; selesaikan konflik atau keputusan desain dengan produser.
- [ ] Approved master, wardrobe, props dan anchor untuk shot terkait tersedia dan diregister; dengarkan cue dan conform.
- [ ] Buat M hanya untuk slot M; siapkan still untuk S; QC dan catat setiap take, trim dan state.
- [ ] Periksa rangkaian scene dengan VO, cut tetangga dan risiko di atas; serahkan untuk review produser sebelum lanjut.

## Bab 11 — Post-production

1. **Wajib:** di editor buat proyek 16:9 dan tetapkan fps berdasarkan output yang benar-benar dipilih. Rekomendasi RRCH V1.0: 1080p bila footage sumber mendukung dan fps sumber dominan; pilot sebelumnya memakai 24 fps, bukan asumsi untuk episode ini. [Edit plan](EDIT_TIMELINE.md) juga menyarankan 1080p bila didukung dan fps sumber dominan. Pengaturan final episode tetap menunggu persetujuan produser. Import VO approved, lock track dan pilih footage approved dengan ID/trim dari ledger. Susun berdasarkan shared conform boundaries, sisakan head/gap/tail. Jangan mengubah VO.
2. Set durasi still di timeline dan gunakan keyframe crop/push ringan hanya sesuai shot; hindari crop yang mengubah geometri, memotong informasi atau mensimulasikan portrait morph. Sesuaikan warna ringan antarshot dalam batas style dan anchor; grade tidak memperbaiki identitas, anatomi atau continuity yang rusak.
3. Mute audio native. Tambahkan ambience/foley/musik secara terpisah hanya dengan lisensi yang sesuai dan keputusan produser; nada dan level harus mendukung VO. Peristiwa sensitif ditangani non-grafis dengan suara tertahan. Utamakan kejelasan narasi; pada G7, gunakan loudness representatif narasi/dialogue sekitar **−16 LUFS** bila metering tersedia. Periksa final true peak agar tidak lebih tinggi dari **−1 dBTP**. Ini baseline produksi internal RRCH V1.0 §10, bukan persyaratan wajib platform YouTube. Dokumentasikan hasil pengukuran dan pengaturan final yang disetujui produser.
4. Tambahkan title, author, tanggal, spoiler dan CTA di editor; subtitle dari script terkunci, periksa ejaan dan sinkronisasi dengan audio aktual tanpa menulis ulang narasi. Gunakan font dan grafik yang berlisensi. Review setiap scene normal speed dan ulangi G7 dengan footage terpilih; edit setelah cut berubah harus memperbarui kedua sisi boundary dan alasan.

## Bab 12 — Final QC dan persiapan YouTube

1. Tonton film utuh dengan headphone dan speaker, serta layar ponsel. Periksa cerita dan analisis sesuai script, continuity wajah/wardrobe/prop/portrait, eyeline, frame hitam, gap/overlap, teks dan timing. Dengarkan VO hingga akhir untuk intelligibility, clipping, musik berlebihan dan sinkronisasi; producer sign-off tetap terpisah dari QC.
2. Rekomendasi ekspor RRCH V1.0: **16:9**, **1080p bila sumber mendukung**, fps sumber dominan (pilot sebelumnya 24 fps), container **MP4**, video **H.264**, audio **AAC 48 kHz bila tersedia**, dan subtitle ditambahkan di post-production. Jangan mengklaim footage yang di-upscale memiliki detail native. Ini rekomendasi handbook; pengaturan ekspor final episode tetap memerlukan persetujuan produser. Ekspor salinan review sesuai pengaturan yang dipilih; putar kembali dan verifikasi resolusi, rasio, fps, durasi, audio, frame pertama/akhir dan subtitle. Simpan master/versi dan catatan pengujian aktual.
3. Periksa [rights ledger](../01_RESEARCH_RIGHTS/SOURCE_RIGHTS_LEDGER.csv): sumber novel/edisi, wilayah, hak suara, akun/model VideoExpress, input referensi, musik/SFX, font dan gambar thumbnail. Simpan bukti lisensi aktual; hak novel tidak otomatis mencakup edisi modern atau adaptasi. Jangan gunakan likeness aktor atau footage adaptasi tanpa hak. Integritas PCM master telah diperiksa. Listening conform dan bukti hak voice/komersial masih terbuka.
4. Siapkan thumbnail orisinal dengan aset yang disetujui dan tipografi di editor, judul/deskripsi akurat, spoiler dan kredit yang diperlukan. Review kebijakan YouTube dan disclosure konten sintetis pada saat upload menggunakan tautan ledger; tentukan toggle berdasarkan output akhir. Jangan mengklaim clearance atau kelayakan monetisasi. Upload/publish hanya setelah keputusan produser dan pemeriksaan rilis.

### G9 Learn — evaluasi setelah rilis

Setelah rilis yang disetujui, catat periode pengamatan dan bandingkan impressions serta CTR, retensi 30 detik pertama, average view duration dan average percentage viewed, watch hours serta perubahan subscriber. Tinjau sumber traffic dan komentar penonton untuk memahami konteks angka. Dari catatan produksi, hitung render usable rate dan rangkum biaya produksi serta waktu operator yang benar-benar tercatat; bedakan data yang belum tersedia dari nol. Diskusikan hasil dan lessons learned yang dapat diterapkan pada episode RecapsReads berikutnya.

Sebagai **baseline eksperimental RRCH V1.0, bukan jaminan hasil**, gunakan CTR 5–8%, retensi 30 detik pertama minimal 70%, average percentage viewed 45–55%, dan render usable rate minimal 75%. Nilai tersebut adalah tolok ukur pembelajaran, bukan approval otomatis atau persyaratan platform.

## Bab 13 — Troubleshooting

| Masalah | Kemungkinan penyebab | Langkah operator |
|---|---|---|
| Identitas karakter drift | Master salah/konflik referensi | Bandingkan approved master; ulang satu kali secara terarah dengan referensi benar. |
| Style drift | Style DNA tidak lengkap atau lighting menggeser rendering | Gunakan full RR-S01 V1.2 dan master approved; jangan perbaiki identitas dengan grade. |
| Reference conflict | Dua wajah untuk satu karakter atau plate berisi orang | Pakai routing benar dan plate face-free; coba fallback single sesuai prompt. |
| Gerak tubuh tidak alami | Terlalu banyak aksi atau kontak tak terlihat | Pertahankan satu aksi, kontak dan dukungan; satu retry terarah. |
| Mulut bergerak | Native performance menafsirkan ucapan | Pakai instruksi silent/closed lips; tolak jika seperti bicara, cek awal–akhir. |
| Jari/anggota ekstra | Anatomi generatif gagal | Tolak frame, retry terarah; jangan menutupi aksi penting secara menyesatkan. |
| Refleksi cermin salah | Wajah ganda atau geometri tidak sesuai | Gunakan O02 face-free, cermin angled sesuai shot; reject duplikasi. |
| Portrait state salah | Referensi atau urutan state tertukar | Cek PS ID, geometri PS-00 dan keputusan chronology; jangan morph atau redesign. |
| Footage terlalu pendek | Mode/usable trim lebih singkat dari slot | Ukur hasil, cek conform dan mode tersedia; handle/coverage sesuai SOP dan approval, jangan stretch VO. |
| Jump cut | Framing mirip tetapi pose berubah | Periksa eyeline, ukuran dan timing; gunakan insert/reaction yang direncanakan, bukan dissolve untuk menutupi kesalahan. |
| Kontinuitas rusak | Props, wardrobe, cahaya atau state off-crop diasumsikan | Bandingkan ledger/anchor aktual; catat UNKNOWN dan review boundary. |
| Narasi dan visual tidak cocok | Estimasi dikira timestamp speech | Dengarkan audio, tempatkan marker global, pilih shared frame boundary dan review dengan produser. |

Untuk semua kegagalan: simpan dan log kandidat, satu targeted retry per pendekatan, lalu hentikan. Fallback single-reference hanya bila sesuai blok shot. Perubahan coverage atau metode memerlukan approval yang sesuai; jangan menambah metode D/R.

## Bab 14 — Checklist produksi harian

**Sebelum mulai**

- [ ] Periksa status terbaru, approval, referensi aktual dan lisensi; backup sumber dan proyek.
- [ ] Pilih scene/shot; buka cue sheet, storyboard, shot list, prompt, wardrobe, registry dan anchor.
- [ ] Dapatkan audio yang benar; tetapkan fps aktual, dengarkan dan review conform tanpa mengubah VO.

**Untuk setiap shot**

- [ ] Pastikan metode, M/S, opening, state, anchor, wardrobe dan reference ID; upload hanya file approved yang relevan.
- [ ] Salin blok image English penuh; verifikasi mode/rasio di akun; simpan kandidat dan catat QC/take aktual.
- [ ] Untuk M saja: gunakan opening approved, blok video shot, durasi tersedia dan satu aksi; untuk S set durasi di editor.
- [ ] Tonton awal/tengah/akhir, cek silent performance dan endpoint; log PASS/AMBER/REJECT serta retry tanpa menghapus kegagalan.
- [ ] Pilih trim setelah review, isi ledger dari state terlihat; ekspor LCF hanya jika relevan. Catat UNKNOWN untuk off-crop.

**Untuk setiap scene dan akhir hari**

- [ ] Cek shared boundaries, audio dan footage berdampingan; lihat narasi, eyeline, axis, wardrobe, prop dan warna.
- [ ] Tandai tracker sesuai bukti; hanya produser menyetujui. Catat keputusan, blocker dan pekerjaan lanjutan.
- [ ] Backup file, manifest take, lisensi dan proyek; jangan menimpa master atau mengklaim gate selesai tanpa sign-off.
