# Audit dan efisiensi V4.3

Baseline 7c02334 · 10 scene, 28 cue, 125 shot, 535,720 detik. V4.2 menamai beberapa beat terkunci MS-A, memakai framing sangat rapat dan menawarkan 8 detik untuk 8,101 detik. Kartu V4.3 membedakan cut kamera dari beat, memberi ruang di sekitar wajah dan mengalokasikan handle terpisah. Panduan lama mencampur durasi single dan sumber bersama. [Manifest](GENERATION_CLIPS.csv) memisahkan primer dan pemulihan.

| Rencana tanpa retry | Video | Sambungan antarklip | Cut native | Sambungan crop G |
|---|---:|---:|---:|---:|
| Semua single | 125 | 124 | 0 | 0 |
| V4.2 bila MS-A bersama diterima satu bidang | 124 | 123 | 0 | 0 |
| V4.3 | 121 | 120 | 3 | 1 |

V4.3 memerlukan 121 sambungan manual termasuk G. Terhadap semua single, turun 4/125 video (3,20%) dan 3/124 sambungan manual (2,42%). Terhadap skenario V4.2 turun 3/124 video (2,42%) dan 2/123 sambungan manual (1,63%). Pilihan dua single V4.2 mengikuti baris pertama. Tidak ada data biaya, retry, waktu edit atau penghematan aktual.

118 SS, 2 MS-1, 1 MS-2, 0 MS-3+, 0 MS-P. Sepuluh rangkaian HY menandai bagian yang dirakit terpisah tanpa menambah video. 119 tahap gambar bila mulai dari master tanpa reuse lain, termasuk satu two-shot dan nol grup tiga wajah. Dua restorasi memakai komposit asli. Empat pasangan gagal seluruhnya memerlukan delapan SS pengganti, total 129 percobaan bila semua primer sudah dibuat sebelum fallback, tanpa retry. Still tidak menambah video.

## Risiko dan cakupan

- SC01 · pantulan dan teaser PS-02
- SC02 · judul di post dan pergantian objek
- SC03 · kontak kuas, elipsis duduk dan crop G
- SC04 · footlight, penolakan dan PS-01
- SC05 · relokasi, lompatan tahun dan kunci
- SC06 · identitas, surat dan kilas balik PS-01
- SC07 · arah tatapan dan jeda pelepasan
- SC08 · motif dan ekspresi PS-04
- SC09 · restorasi, tangan kanan dan cincin
- SC10 · kontras memori dan ruang teks post

Tidak ada pembuka tiga wajah atau tiga bidang yang memenuhi syarat. SC03 SH06 meminta single Henry. SC04 SH09 dan SH16 secara eksplisit menyembunyikan lawan main. SC06 SH08 menaruh surat di luar crop dan ketiga slot Alan melampaui 10 detik. SC07 SH04 mempertahankan reveal wajah muda. SC06 SH01 menguji satu perubahan framing dengan review karena kedua tokoh sudah berada dalam konfrontasi. Jika ditolak, pertahankan dua single. Semua kelompok lebih panjang harus lolos setiap sambungan dan batas total.

## Semua batas dalam scene

| Batas | Jumlah ms | Keputusan atau kendala utama |
|---|---:|---|
| SC01_SH01 → SH02 | 9315 | Ruang atau cahaya berbeda |
| SC01_SH02 → SH03 | 6655 | Kunci state dan waktu insert kanvas |
| SC01_SH03 → SH04 | 8295 | Ruang atau cahaya berbeda |
| SC02_SH01 → SH02 | 8294 | Kunci state dan waktu insert kanvas |
| SC02_SH02 → SH03 | 8557 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC02_SH03 → SH04 | 8821 | Ruang atau cahaya berbeda |
| SC02_SH04 → SH05 | 10222 | Lebih dari 10 detik |
| SC03_SH01 → SH02 | 5510 | Opening single tidak mengikat wajah berikutnya |
| SC03_SH02 → SH03 | 6508 | Opening single tidak mengikat wajah berikutnya |
| SC03_SH03 → SH04 | 9251 | Opening single tidak mengikat wajah berikutnya |
| SC03_SH04 → SH05 | 9452 | Opening single tidak mengikat wajah berikutnya |
| SC03_SH05 → SH06 | 6640 | Pisahkan batas cue dan elipsis |
| SC03_SH06 → SH07 | 7109 | Opening single tidak mengikat wajah berikutnya |
| SC03_SH07 → SH08 | 7109 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC03_SH08 → SH09 | 7311 | Opening single tidak mengikat wajah berikutnya |
| SC03_SH09 → SH10 | 7407 | Pisahkan batas cue dan elipsis |
| SC03_SH10 → SH11 | 5356 | Kunci state dan waktu insert kanvas |
| SC03_SH11 → SH12 | 8101 | Satu sumber untuk dua ukuran ala Experiment G. Potong di editor pada emosi yang berlanjut. |
| SC03_SH12 → SH13 | 9016 | Kunci state dan waktu insert kanvas |
| SC03_SH13 → SH14 | 6492 | Kunci state dan waktu insert kanvas |
| SC03_SH14 → SH15 | 6060 | Pisahkan batas cue dan elipsis |
| SC03_SH15 → SH16 | 8580 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH01 → SH02 | 6719 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH02 → SH03 | 7178 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH03 → SH04 | 6251 | Ruang atau cahaya berbeda |
| SC04_SH04 → SH05 | 7196 | Ruang atau cahaya berbeda |
| SC04_SH05 → SH06 | 8544 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH06 → SH07 | 9298 | Satu panggung dan kostum. Perubahan ukuran memperjelas keraguan tanpa mengulang gerak. |
| SC04_SH07 → SH08 | 8293 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH08 → SH09 | 6785 | Ruang atau cahaya berbeda |
| SC04_SH09 → SH10 | 8743 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH10 → SH11 | 8839 | Ruang atau cahaya berbeda |
| SC04_SH11 → SH12 | 6686 | Kunci state dan waktu insert kanvas |
| SC04_SH12 → SH13 | 5391 | Kunci state dan waktu insert kanvas |
| SC04_SH13 → SH14 | 6169 | Ruang atau cahaya berbeda |
| SC04_SH14 → SH15 | 6618 | Ruang atau cahaya berbeda |
| SC04_SH15 → SH16 | 7143 | Ruang atau cahaya berbeda |
| SC04_SH16 → SH17 | 8845 | Opening single tidak mengikat wajah berikutnya |
| SC04_SH17 → SH18 | 8633 | Kunci state dan waktu insert kanvas |
| SC04_SH18 → SH19 | 7785 | Ruang atau cahaya berbeda |
| SC04_SH19 → SH20 | 9609 | Ruang atau cahaya berbeda |
| SC05_SH01 → SH02 | 6393 | Kunci state dan waktu insert kanvas |
| SC05_SH02 → SH03 | 6164 | Ruang atau cahaya berbeda |
| SC05_SH03 → SH04 | 8217 | Opening single tidak mengikat wajah berikutnya |
| SC05_SH04 → SH05 | 7619 | Ruang atau cahaya berbeda |
| SC05_SH05 → SH06 | 6767 | Ruang atau cahaya berbeda |
| SC05_SH06 → SH07 | 8967 | Opening single tidak mengikat wajah berikutnya |
| SC05_SH07 → SH08 | 10537 | Lebih dari 10 detik |
| SC05_SH08 → SH09 | 10222 | Lebih dari 10 detik |
| SC05_SH09 → SH10 | 9416 | Ruang atau cahaya berbeda |
| SC05_SH10 → SH11 | 11856 | Lebih dari 10 detik |
| SC05_SH11 → SH12 | 11765 | Lebih dari 10 detik |
| SC05_SH12 → SH13 | 10465 | Lebih dari 10 detik |
| SC05_SH13 → SH14 | 10915 | Lebih dari 10 detik |
| SC05_SH14 → SH15 | 10543 | Lebih dari 10 detik |
| SC05_SH15 → SH16 | 8970 | Ruang atau cahaya berbeda |
| SC05_SH16 → SH17 | 7437 | Ruang atau cahaya berbeda |
| SC05_SH17 → SH18 | 7960 | Kunci state dan waktu insert kanvas |
| SC06_SH01 → SH02 | 8761 | Basil mendominasi MCU, Dorian sudah terbaca di kanan. Review produser untuk opening berdua sebelum uji. Jika wajib single, langsung HY. |
| SC06_SH02 → SH03 | 8473 | Ruang atau cahaya berbeda |
| SC06_SH03 → SH04 | 9049 | Kunci state dan waktu insert kanvas |
| SC06_SH04 → SH05 | 8635 | Kunci state dan waktu insert kanvas |
| SC06_SH05 → SH06 | 7608 | Pisahkan batas cue dan elipsis |
| SC06_SH06 → SH07 | 7710 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC06_SH07 → SH08 | 8187 | Ruang atau cahaya berbeda |
| SC06_SH08 → SH09 | 6759 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC06_SH09 → SH10 | 6495 | Opening single tidak mengikat wajah berikutnya |
| SC06_SH10 → SH11 | 7305 | Ruang atau cahaya berbeda |
| SC06_SH11 → SH12 | 7188 | Ruang atau cahaya berbeda |
| SC06_SH12 → SH13 | 8714 | Ruang atau cahaya berbeda |
| SC06_SH13 → SH14 | 9477 | Opening single tidak mengikat wajah berikutnya |
| SC06_SH14 → SH15 | 7188 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC06_SH15 → SH16 | 6934 | Kunci state dan waktu insert kanvas |
| SC06_SH16 → SH17 | 10114 | Lebih dari 10 detik |
| SC07_SH01 → SH02 | 7537 | Opening single tidak mengikat wajah berikutnya |
| SC07_SH02 → SH03 | 7754 | James di sisi dan cahaya yang sama. Dekatkan bidang untuk pengenalan tanpa mempercepat kemunculan Dorian. |
| SC07_SH03 → SH04 | 8188 | Opening single tidak mengikat wajah berikutnya |
| SC07_SH04 → SH05 | 7972 | Opening single tidak mengikat wajah berikutnya |
| SC07_SH05 → SH06 | 10375 | Lebih dari 10 detik |
| SC07_SH06 → SH07 | 11616 | Lebih dari 10 detik |
| SC07_SH07 → SH08 | 9370 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC07_SH08 → SH09 | 7417 | Opening single tidak mengikat wajah berikutnya |
| SC07_SH09 → SH10 | 7650 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC07_SH10 → SH11 | 7999 | Pisahkan batas cue dan elipsis |
| SC07_SH11 → SH12 | 7898 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC07_SH12 → SH13 | 11001 | Lebih dari 10 detik |
| SC08_SH01 → SH02 | 8514 | Ruang atau cahaya berbeda |
| SC08_SH02 → SH03 | 7636 | Opening single tidak mengikat wajah berikutnya |
| SC08_SH03 → SH04 | 8306 | Ruang atau cahaya berbeda |
| SC08_SH04 → SH05 | 9866 | Ruang atau cahaya berbeda |
| SC08_SH05 → SH06 | 9927 | Kunci state dan waktu insert kanvas |
| SC08_SH06 → SH07 | 9927 | Kunci state dan waktu insert kanvas |
| SC08_SH07 → SH08 | 8673 | Kunci state dan waktu insert kanvas |
| SC08_SH08 → SH09 | 8756 | Ruang atau cahaya berbeda |
| SC08_SH09 → SH10 | 9366 | Ruang atau cahaya berbeda |
| SC08_SH10 → SH11 | 11007 | Lebih dari 10 detik |
| SC09_SH01 → SH02 | 6971 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC09_SH02 → SH03 | 7684 | Kunci state dan waktu insert kanvas |
| SC09_SH03 → SH04 | 8609 | Kunci state dan waktu insert kanvas |
| SC09_SH04 → SH05 | 6979 | Ruang atau cahaya berbeda |
| SC09_SH05 → SH06 | 8704 | Kunci state dan waktu insert kanvas |
| SC09_SH06 → SH07 | 10336 | Lebih dari 10 detik |
| SC09_SH07 → SH08 | 9520 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC09_SH08 → SH09 | 9248 | Opening single tidak mengikat wajah berikutnya |
| SC09_SH09 → SH10 | 10376 | Lebih dari 10 detik |
| SC10_SH01 → SH02 | 8208 | Kunci state dan waktu insert kanvas |
| SC10_SH02 → SH03 | 8681 | Kunci state dan waktu insert kanvas |
| SC10_SH03 → SH04 | 8445 | Ruang atau cahaya berbeda |
| SC10_SH04 → SH05 | 9605 | Ruang atau cahaya berbeda |
| SC10_SH05 → SH06 | 10259 | Lebih dari 10 detik |
| SC10_SH06 → SH07 | 7881 | Ruang atau cahaya berbeda |
| SC10_SH07 → SH08 | 9028 | Ruang atau cahaya berbeda |
| SC10_SH08 → SH09 | 12494 | Lebih dari 10 detik |
| SC10_SH09 → SH10 | 12184 | Lebih dari 10 detik |
| SC10_SH10 → SH11 | 12805 | Lebih dari 10 detik |

## Pemeriksaan ulang

Jalankan `python3 04_STORYBOARD_SHOTLIST/validate_v43.py` dari root dengan riwayat Git baseline tersedia, lalu `git diff --cached --check` setelah staging. Skrip membaca CSV, mencocokkan urutan, cue, offset, durasi dan anchor, memeriksa file terkunci, tautan, blok prompt, DNA dan perintah cut. Pemeriksaan manusia tetap diperlukan untuk identitas visual, framing, aksi, kontinuitas, makna cut, audio, ketajaman dan persetujuan.
