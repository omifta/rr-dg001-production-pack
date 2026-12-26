# Audit dan efisiensi V4.3

> Arsip pada `1c13654`. Hitungan dan kelayakan CL003 di bawah berlaku untuk V4.3. Manifest kerja dan validator telah beralih ke [V4.4 kandidat](AUDIT_V44.md).

Baseline 7c02334 · 10 scene, 28 cue, 125 shot, 535,720 detik. V4.2 menamai beberapa beat terkunci MS-A, memakai framing sangat rapat dan menawarkan 8 detik untuk 8,101 detik. Kartu V4.3 membedakan cut kamera dari beat, memberi ruang di sekitar wajah dan mengalokasikan handle terpisah. Panduan lama mencampur durasi single dan sumber bersama. [Manifest](GENERATION_CLIPS.csv) memisahkan primer dan pemulihan.

## PR15 review fix 01 · 24 Desember 2026

A memakai rencana konservatif commit 536f3b1 termasuk syarat review SC06. B adalah [manifest primer](GENERATION_CLIPS.csv) dengan tambahan SC03 SH03–04 dan SC07 SH04–05. C menggantikan enam SS di B dengan tiga pasangan review tanpa irisan. Seluruh angka merupakan rencana sebelum retry, belum ada pengukuran penghematan aktual.

| Skenario | Klip | Tahap gambar | SS | MS-1 | MS-2 | MS-3+ | MS-P | Tiga bidang | Cut internal | Join manual | Hemat video vs 125 | Risiko utama |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A |121|119|118|2|1|0|0|0|3|121|4 (3,20%)|Dorian dalam opening Basil|
| B |119|117|114|2|3|0|0|0|5|119|6 (4,80%)|tinggi mata studio dan onset keraguan James|
| C |116|114|108|2|6|0|0|0|8|116|9 (7,20%)|hilangnya isolasi Henry, Sibyl dan Dorian|

Dua restorasi memakai PS-00 persis. Tahap gambar = klip dikurangi dua, tanpa reuse lain. Join manual = klip dikurangi satu ditambah satu crop G. Terhadap 124 join seluruh single, hemat 3/5/8 join. B punya 10 rangkaian HY dan 12 SS cadangan untuk enam pasangan. Jika semuanya gagal setelah dicoba, 131 video sebelum retry. Jika hanya CL001 SC06 diganti dua SS sebelum render, tambahkan satu video dan satu join ke masing-masing rencana.

| Scene | SH | Klip A/B/C | Tahap A/B/C | SS A/B/C | MS-1 | MS-2 A/B/C | Cut A/B/C | Join dalam scene A/B/C | Hemat video A/B/C |
|---|---:|---|---|---|---:|---|---|---|---|
| SC01 | 4 | 4/4/4 | 4/4/4 | 4/4/4 | 0 | 0/0/0 | 0/0/0 | 3/3/3 | 0/0/0 |
| SC02 | 5 | 5/5/5 | 5/5/5 | 5/5/5 | 0 | 0/0/0 | 0/0/0 | 4/4/4 | 0/0/0 |
| SC03 | 16 | 15/14/13 | 15/14/13 | 15/13/11 | 0 | 0/1/2 | 0/1/2 | 15/14/13 | 1/2/3 |
| SC04 | 20 | 19/19/17 | 19/19/17 | 18/18/14 | 1 | 0/0/2 | 1/1/3 | 18/18/16 | 1/1/3 |
| SC05 | 18 | 18/18/18 | 18/18/18 | 18/18/18 | 0 | 0/0/0 | 0/0/0 | 17/17/17 | 0/0/0 |
| SC06 | 17 | 16/16/16 | 16/16/16 | 15/15/15 | 0 | 1/1/1 | 1/1/1 | 15/15/15 | 1/1/1 |
| SC07 | 13 | 12/11/11 | 12/11/11 | 11/9/9 | 1 | 0/1/1 | 1/2/2 | 11/10/10 | 1/2/2 |
| SC08 | 11 | 11/11/11 | 11/11/11 | 11/11/11 | 0 | 0/0/0 | 0/0/0 | 10/10/10 | 0/0/0 |
| SC09 | 10 | 10/10/10 | 8/8/8 | 10/10/10 | 0 | 0/0/0 | 0/0/0 | 9/9/9 | 0/0/0 |
| SC10 | 11 | 11/11/11 | 11/11/11 | 11/11/11 | 0 | 0/0/0 | 0/0/0 | 10/10/10 | 0/0/0 |

Tambahkan sembilan sambungan antarscene. MS-3+, MS-P dan tiga bidang nol di tiap scene. Pilot E04 atau OTS menggantikan versi bersih SC06 saja. E04 menambah satu cut internal tanpa penghematan generasi tambahan.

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

## Evaluasi E04

Seluruh 115 batas dalam scene diperiksa. Dari 105 triple berurutan, hanya sembilan yang muat 10 detik. SC03 mulai SH01 memerlukan studio kosong dan kontak kuas, SH06 berakhir pada mawar, SH09 memerlukan reveal PS-00, SH13 berpindah dari kanvas ke Dorian lalu mawar. SC04 mulai SH02 berpindah panggung–kursi–backstage, SH11 dan SH12 memerlukan PS-01, SH13 beralih hari lalu panggung kosong. SC05 mulai SH01 berganti portrait–kunci–buku dan lokasi. Tidak ada triple yang sudah menyediakan pola dua tokoh dan dua OTS.

Untuk dua bidang, OTS ke tokoh dominan pertama akan menghabiskan slot reaksi lawan. OTS ke tokoh kedua layak pada Henry–Dorian dan Basil–Dorian. Reverse bersih menjaga wajah Basil, James dan Sibyl bebas bahu, juga mempertahankan MCU Henry di salon. [Pilot E04 dan alternatif OTS](../05_PRODUCTION_PROMPTS/SC06/SC06_E04.md) membagi SH01 secara eksperimental tanpa menggeser SH02. Review terpisah untuk [Henry](../05_PRODUCTION_PROMPTS/SC03/REVIEW_SC03_SH06.md), [Sibyl](../05_PRODUCTION_PROMPTS/SC04/REVIEW_SC04_SH09.md) dan [duka Dorian](../05_PRODUCTION_PROMPTS/SC04/REVIEW_SC04_SH16.md).

## 23 rancangan ulang

Dua layak primer, tiga perlu review, 18 ditolak. Setiap baris menguji master baru. Semua muat 10 detik dan SS asli tetap tersedia. Pertahankan kostum masing-masing kartu, sumbu dan cahaya yang dicantumkan. L dan look menjadi acuan QC jika dua slot sudah penuh. Risiko dan kompatibilitas narasi dijelaskan pada kolom akhir.

| Batas | Awal | Rancangan | Aset | ms | Keputusan | Alasan dan risiko |
|---|---|---|---|---:|---|---|
| SC03_SH01–SH02 | Studio kosong | Basil dekat easel dalam wide | L01, P02, L01-D | 5510 | INELIGIBLE_NARRATIVE | Menghilangkan jeda ruang kosong dan membalik sisi kanvas sebelum kontak kuas. |
| SC03_SH02–SH03 | Basil menyapu cat | Basil dominan, Dorian kanan di kursi | P02, P01, L01, L01-D, O08 | 6508 | INELIGIBLE_CRITICAL_PROP | Dua wajah dan kontak bulu kuas pada sisi depan memerlukan plate O08 tambahan. Membuka sumbu agar keduanya terbaca berisiko memperlihatkan lukisan sebelum waktunya. |
| SC03_SH03–SH04 | Dorian di kursi | MCU Dorian kanan, Basil kiri di tepi easel | P01, P02, L01, L01-D | 9251 | ELIGIBLE_PRIMARY | Basil sudah dikenal. Tangan dan kanvas keluar crop setelah sapuan. Tatapan naik mengantar CU Basil tanpa membuka Henry. |
| SC03_SH04–SH05 | Basil kagum | Henry sekunder di pintu kiri | P02, P03, L01, L01-D | 9452 | INELIGIBLE_REVEAL | Henry hadir sebelum frasa masuknya dan mengalihkan pengakuan batin Basil. |
| SC03_SH06–SH07 | Henry duduk | Henry kiri dominan, Dorian kanan lalu OTS | P03, P01, L01, L01-D | 7109 | ELIGIBLE_WITH_PRODUCER_REVIEW | Arah mata sesuai, tetapi single duduk tercatat eksplisit. Tinjau elipsis dari pintu dan pengaruh bahu pada reaksi. |
| SC03_SH08–SH09 | Sepasang mawar | Mawar dekat lensa, Dorian di belakang | O12, P01, L01, L01-D | 7311 | INELIGIBLE_CRITICAL_PROP | Wajah tajam mengurangi kontras segar dan layu pada insert pendek. Letak kursi terhadap meja belum mengikat keduanya. |
| SC03_SH15–SH16 | Mawar ulangan | Dorian menunduk di balik meja | O12, P01, L01, L01-D | 8580 | INELIGIBLE_NARRATIVE | Insert simbolis menutup jeda sumber. Wajah kontinu menyiratkan tatapan kepada mawar dan menghapus jeda. |
| SC04_SH01–SH02 | Teater kosong | Sibyl kecil dalam wide | L03, P04, L03-S | 6719 | INELIGIBLE_REVEAL | Kemunculan aktris mendahului perkenalan dan wajah jauh tak mendukung MCU panggung. |
| SC04_SH02–SH03 | Sibyl di panggung | Sibyl besar, Dorian di kursi gelap | P04, P01, L03, L03-S | 7178 | INELIGIBLE_VISUAL_CONTINUITY | Arah pandang penonton ke atas dan beda kedalaman membuat dua wajah tiga perempat tidak terbaca bersama tanpa memindahkan kursi. |
| SC04_SH05–SH06 | Basil di kursi | Basil depan, Sibyl jauh di panggung | P02, P04, L03, L03-S | 8544 | INELIGIBLE_VISUAL_CONTINUITY | Pandangan Basil ke panggung memberi belakang kepala atau profil. Menyorot Sibyl lebih awal membocorkan kegagalannya. |
| SC04_SH07–SH08 | Keraguan Sibyl | Sibyl dekat, Dorian di bawah panggung | P04, P01, L03, L03-S | 8293 | INELIGIBLE_VISUAL_CONTINUITY | CU footlight tidak memuat mata penonton di arah balik. Juga bertumpang tindih dengan MS-1 SH06–07. |
| SC04_SH09–SH10 | Dorian di koridor | Dorian kiri dominan, Sibyl di kanan | P01, P04, L03, L03-B | 8743 | ELIGIBLE_WITH_PRODUCER_REVIEW | Keduanya bisa berdiri segaris. Sibyl semula offscreen sehingga luka hati harus ditahan sampai CU. |
| SC04_SH16–SH17 | Dorian berduka | CU Dorian kanan dan Henry kiri | P01, P03, L05, L05-D | 8845 | ELIGIBLE_WITH_PRODUCER_REVIEW | Cahaya pagi cocok. Henry semula di luar bidang dan kehadirannya bisa mengurangi isolasi duka. |
| SC05_SH03–SH04 | Buku kuning di meja | Buku depan, Dorian membaca di belakang | O03, P01, L05, L05-A | 8217 | INELIGIBLE_CRITICAL_PROP | Insert sampul dan buku sudah terbuka di bawah crop berikutnya memerlukan elipsis, hindari perubahan halaman spontan. |
| SC05_SH06–SH07 | Koleksi di meja | Dorian di atas susunan benda | O07, P01, L05, L05-A | 8967 | INELIGIBLE_CRITICAL_PROP | Mempertahankan kotak, satu botol dan lipatan kain dalam CU meja sekaligus wajah tegak akan mengubah sudut dan skala inventaris. |
| SC06_SH09–SH10 | Surat terlipat | Alan kiri di atas meja surat | O05, P06, L05, L05-D | 6495 | INELIGIBLE_CRITICAL_PROP | CU surat tanpa tangan harus tetap anonim. Wajah Alan dan kedalaman meja mengganggu pemisahan insert dari reaksi yang menunduk. |
| SC06_SH13–SH14 | Dorian sendirian | Basil di kiri ruang sekolah | P01, P02, L04, L04-N | 9477 | INELIGIBLE_NARRATIVE | Basil telah meninggal. Reaksi terdahulu adalah kilas balik dan tidak boleh menempatkannya kembali dalam ruang saat ini. |
| SC07_SH01–SH02 | Jalan kosong | James kecil di bawah lampu | L06, P05, L06-N | 7537 | INELIGIBLE_REVEAL | Membuka identitas ancaman sebelum namanya dan memerlukan wajah lebih besar daripada wide jalan. |
| SC07_SH03–SH04 | James mengenali nama | Dorian sekunder kanan | P05, P01, L06, L06-N | 8188 | INELIGIBLE_REVEAL | Wajah muda menjawab keraguan sebelum frasa pembalik. SH03 juga bagian MS-1 sebelumnya. |
| SC07_SH04–SH05 | Wajah muda Dorian | CU dominan Dorian kanan, James kiri | P01, P05, L06, L06-N | 7972 | ELIGIBLE_PRIMARY | Kemunculan tepat SH04. James sudah dikenal. Pertahankan curiga sampai CU bingung dan jangan bocorkan pelepasan. |
| SC07_SH08–SH09 | Hutan kosong | Dorian di depan lapangan | L08, P01, L08-D | 7417 | INELIGIBLE_NARRATIVE | Menjadikan Dorian saksi saat insiden mengubah urutan penemuan dan fungsi kekerasan di luar layar. |
| SC08_SH02–SH03 | Jalan desa kosong | Hetty di samping pagar | L09, P07, L09-D | 7636 | INELIGIBLE_REVEAL | Jembatan memori berubah menjadi perkenalan sebelum nama. Wide tidak cukup untuk identitas berikutnya. |
| SC09_SH08–SH09 | Tangan kanan bercincin | Pelayan di ambang belakang tangan | O06, P08, L04, L04-F | 9248 | INELIGIBLE_CRITICAL_PROP | ECU wajib menjaga dua cincin dan orientasi tangan. Wajah di pintu terlalu jauh dan sudut lantai berisiko membuka tubuh. |

## Semua batas dalam scene

| Batas | Jumlah ms | Keputusan atau kendala utama |
|---|---:|---|
| SC01_SH01 → SH02 | 9315 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC01_SH02 → SH03 | 6655 | Kunci state dan waktu insert kanvas |
| SC01_SH03 → SH04 | 8295 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC02_SH01 → SH02 | 8294 | Kunci state dan waktu insert kanvas |
| SC02_SH02 → SH03 | 8557 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC02_SH03 → SH04 | 8821 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC02_SH04 → SH05 | 10222 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC03_SH01 → SH02 | 5510 | INELIGIBLE_NARRATIVE |
| SC03_SH02 → SH03 | 6508 | INELIGIBLE_CRITICAL_PROP |
| SC03_SH03 → SH04 | 9251 | ELIGIBLE_PRIMARY |
| SC03_SH04 → SH05 | 9452 | INELIGIBLE_REVEAL |
| SC03_SH05 → SH06 | 6640 | Pisahkan batas cue dan elipsis |
| SC03_SH06 → SH07 | 7109 | ELIGIBLE_WITH_PRODUCER_REVIEW |
| SC03_SH07 → SH08 | 7109 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC03_SH08 → SH09 | 7311 | INELIGIBLE_CRITICAL_PROP |
| SC03_SH09 → SH10 | 7407 | Pisahkan batas cue dan elipsis |
| SC03_SH10 → SH11 | 5356 | Kunci state dan waktu insert kanvas |
| SC03_SH11 → SH12 | 8101 | Satu sumber untuk dua ukuran ala Experiment G. Potong di editor pada emosi yang berlanjut. |
| SC03_SH12 → SH13 | 9016 | Kunci state dan waktu insert kanvas |
| SC03_SH13 → SH14 | 6492 | Kunci state dan waktu insert kanvas |
| SC03_SH14 → SH15 | 6060 | Pisahkan batas cue dan elipsis |
| SC03_SH15 → SH16 | 8580 | INELIGIBLE_NARRATIVE |
| SC04_SH01 → SH02 | 6719 | INELIGIBLE_REVEAL |
| SC04_SH02 → SH03 | 7178 | INELIGIBLE_VISUAL_CONTINUITY |
| SC04_SH03 → SH04 | 6251 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH04 → SH05 | 7196 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH05 → SH06 | 8544 | INELIGIBLE_VISUAL_CONTINUITY |
| SC04_SH06 → SH07 | 9298 | Satu panggung dan kostum. Perubahan ukuran memperjelas keraguan tanpa mengulang gerak. |
| SC04_SH07 → SH08 | 8293 | INELIGIBLE_VISUAL_CONTINUITY |
| SC04_SH08 → SH09 | 6785 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH09 → SH10 | 8743 | ELIGIBLE_WITH_PRODUCER_REVIEW |
| SC04_SH10 → SH11 | 8839 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH11 → SH12 | 6686 | Kunci state dan waktu insert kanvas |
| SC04_SH12 → SH13 | 5391 | Kunci state dan waktu insert kanvas |
| SC04_SH13 → SH14 | 6169 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH14 → SH15 | 6618 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH15 → SH16 | 7143 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH16 → SH17 | 8845 | ELIGIBLE_WITH_PRODUCER_REVIEW |
| SC04_SH17 → SH18 | 8633 | Kunci state dan waktu insert kanvas |
| SC04_SH18 → SH19 | 7785 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC04_SH19 → SH20 | 9609 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH01 → SH02 | 6393 | Kunci state dan waktu insert kanvas |
| SC05_SH02 → SH03 | 6164 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH03 → SH04 | 8217 | INELIGIBLE_CRITICAL_PROP |
| SC05_SH04 → SH05 | 7619 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH05 → SH06 | 6767 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH06 → SH07 | 8967 | INELIGIBLE_CRITICAL_PROP |
| SC05_SH07 → SH08 | 10537 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH08 → SH09 | 10222 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH09 → SH10 | 9416 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH10 → SH11 | 11856 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH11 → SH12 | 11765 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH12 → SH13 | 10465 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH13 → SH14 | 10915 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH14 → SH15 | 10543 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC05_SH15 → SH16 | 8970 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH16 → SH17 | 7437 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC05_SH17 → SH18 | 7960 | Kunci state dan waktu insert kanvas |
| SC06_SH01 → SH02 | 8761 | Basil mendominasi MCU, Dorian sudah terbaca di kanan. Review produser untuk opening berdua sebelum uji. Jika wajib single, langsung HY. |
| SC06_SH02 → SH03 | 8473 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC06_SH03 → SH04 | 9049 | Kunci state dan waktu insert kanvas |
| SC06_SH04 → SH05 | 8635 | Kunci state dan waktu insert kanvas |
| SC06_SH05 → SH06 | 7608 | Pisahkan batas cue dan elipsis |
| SC06_SH06 → SH07 | 7710 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC06_SH07 → SH08 | 8187 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC06_SH08 → SH09 | 6759 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC06_SH09 → SH10 | 6495 | INELIGIBLE_CRITICAL_PROP |
| SC06_SH10 → SH11 | 7305 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC06_SH11 → SH12 | 7188 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC06_SH12 → SH13 | 8714 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC06_SH13 → SH14 | 9477 | INELIGIBLE_NARRATIVE |
| SC06_SH14 → SH15 | 7188 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC06_SH15 → SH16 | 6934 | Kunci state dan waktu insert kanvas |
| SC06_SH16 → SH17 | 10114 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC07_SH01 → SH02 | 7537 | INELIGIBLE_REVEAL |
| SC07_SH02 → SH03 | 7754 | James di sisi dan cahaya yang sama. Dekatkan bidang untuk pengenalan tanpa mempercepat kemunculan Dorian. |
| SC07_SH03 → SH04 | 8188 | INELIGIBLE_REVEAL |
| SC07_SH04 → SH05 | 7972 | ELIGIBLE_PRIMARY |
| SC07_SH05 → SH06 | 10375 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC07_SH06 → SH07 | 11616 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC07_SH07 → SH08 | 9370 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC07_SH08 → SH09 | 7417 | INELIGIBLE_NARRATIVE |
| SC07_SH09 → SH10 | 7650 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC07_SH10 → SH11 | 7999 | Pisahkan batas cue dan elipsis |
| SC07_SH11 → SH12 | 7898 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC07_SH12 → SH13 | 11001 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC08_SH01 → SH02 | 8514 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC08_SH02 → SH03 | 7636 | INELIGIBLE_REVEAL |
| SC08_SH03 → SH04 | 8306 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC08_SH04 → SH05 | 9866 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC08_SH05 → SH06 | 9927 | Kunci state dan waktu insert kanvas |
| SC08_SH06 → SH07 | 9927 | Kunci state dan waktu insert kanvas |
| SC08_SH07 → SH08 | 8673 | Kunci state dan waktu insert kanvas |
| SC08_SH08 → SH09 | 8756 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC08_SH09 → SH10 | 9366 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC08_SH10 → SH11 | 11007 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC09_SH01 → SH02 | 6971 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC09_SH02 → SH03 | 7684 | Kunci state dan waktu insert kanvas |
| SC09_SH03 → SH04 | 8609 | Kunci state dan waktu insert kanvas |
| SC09_SH04 → SH05 | 6979 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC09_SH05 → SH06 | 8704 | Kunci state dan waktu insert kanvas |
| SC09_SH06 → SH07 | 10336 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC09_SH07 → SH08 | 9520 | Jaga komposisi, batas aksi dan reveal terpisah |
| SC09_SH08 → SH09 | 9248 | INELIGIBLE_CRITICAL_PROP |
| SC09_SH09 → SH10 | 10376 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC10_SH01 → SH02 | 8208 | Kunci state dan waktu insert kanvas |
| SC10_SH02 → SH03 | 8681 | Kunci state dan waktu insert kanvas |
| SC10_SH03 → SH04 | 8445 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC10_SH04 → SH05 | 9605 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC10_SH05 → SH06 | 10259 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC10_SH06 → SH07 | 7881 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC10_SH07 → SH08 | 9028 | INELIGIBLE_LOCATION · zona atau look berbeda |
| SC10_SH08 → SH09 | 12494 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC10_SH09 → SH10 | 12184 | INELIGIBLE_TIMING · lebih dari 10 detik |
| SC10_SH10 → SH11 | 12805 | INELIGIBLE_TIMING · lebih dari 10 detik |

## Pemeriksaan ulang

Jalankan `python3 04_STORYBOARD_SHOTLIST/validate_v43.py` dari root dengan riwayat Git baseline tersedia, lalu `git diff --cached --check` setelah staging. Skrip membaca CSV, mencocokkan urutan, cue, offset, durasi dan anchor, memeriksa file terkunci, tautan, blok prompt, DNA dan perintah cut. Pemeriksaan manusia tetap diperlukan untuk identitas visual, framing, aksi, kontinuitas, makna cut, audio, ketajaman dan persetujuan.

## Kontrak validator dan regresi

Jalankan `python3 -B 04_STORYBOARD_SHOTLIST/test_v43.py -v`. Gunakan HARD CUT sekali per transisi. Di manifest pisahkan offset dengan pipa seperti `3000|6000`, di tabel panduan dengan koma dan spasi. Pada breakdown gunakan rentang relatif tanpa celah, label opening lalu HARD CUT, atau lanjut untuk batas editorial tanpa cut. Ulangi ID bila dua bidang berada dalam satu SH. Lihat [contoh pilot](../05_PRODUCTION_PROMPTS/SC06/SC06_E04.md).

Daftar referensi manifest memuat semua aset asal. Untuk master bertahap dokumentasikan setiap tahap dalam bentuk `Stage A · P01|P03 → APPROVED · bukti` lalu `Stage B · A|P02 → APPROVED · bukti`. Ganti bukti dengan rujukan persetujuan aktual dan jangan tandai APPROVED sebelum verifikasi. Tiap tahap menerima maksimal dua input. Identitas tambahan di luar baris shot memerlukan catatan Opening identities · diikuti ID berurutan dipisah pipa. MS-P memerlukan Opening prop · dengan format ID yang sama. Pemeriksaan sintaks tidak membuktikan approval atau keterbacaan visual.
