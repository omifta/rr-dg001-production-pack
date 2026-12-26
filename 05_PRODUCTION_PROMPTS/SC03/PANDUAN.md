# SC03 · Studio Basil · V4.4 kandidat

[Tutorial mandiri](Tutorial-SC03.md) · [Mulai dan QC](../MULAI-v4.3.md) · [Manifest](../../04_STORYBOARD_SHOTLIST/GENERATION_CLIPS.csv) · [Bukti sesi](../../06_RENDER_QC/SC03-FIELD-20261225.md)

Ikuti 15 baris untuk 16 shot. SS berarti satu take tanpa cut internal. HY menyambung sumber independen di editor. Simpan still yang lolos sebelum I2V. Gunakan slot sesuai tabel, cek O08 untuk kuas SH02 dan L01 untuk geometri di luar slot. L01-D memakai cahaya hangat netral dari jendela kiri, bayangan lembut, gading dan walnut. Gunakan SH11 yang disetujui sebagai pembanding tekstur bila tersedia.

|Primer|Shot|Cue|Mode|Ref 1 / 2 atau sumber|Detik diminta|Cut internal|Rangkaian|
|---|---|---|---|---|---:|---|---|
| [CL001](RR_DG001_SC03_SH01.md) | SH01 | CUE_003 | SS | L01 / kosong | 3 | — | — |
| [CL002](RR_DG001_SC03_SH02.md) | SH02 | CUE_003 | SS | P02 / kosong | 4 | — | — |
| [SH03_SS](RR_DG001_SC03_SH03.md) | SH03 | CUE_003 | SS | P01 / kosong | 4 | — | — |
| [SH04_SS](RR_DG001_SC03_SH04.md) | SH04 | CUE_003 | SS | P02 / kosong | 6 | — | — |
| [CL005](RR_DG001_SC03_SH05.md) | SH05 | CUE_003 | SS | P03 / kosong | 5 | — | SC03-HY01 |
| [CL006](RR_DG001_SC03_SH06.md) | SH06 | CUE_004 | SS | P03 / kosong | 4 | — | SC03-HY01 |
| [CL007](RR_DG001_SC03_SH07.md) | SH07 | CUE_004 | SS | P01 / kosong | 5 | — | SC03-HY01 |
| [CL008](RR_DG001_SC03_SH08.md) | SH08 | CUE_004 | SS | O12 / kosong | 4 | — | — |
| [CL009](RR_DG001_SC03_SH09.md) | SH09 | CUE_004 | SS | P01 / kosong | 5 | — | — |
| [CL010](RR_DG001_SC03_SH10.md) | SH10 | CUE_005 | SS | PS-00 / kosong | 4 | — | — |
| [CL011](RR_DG001_SC03_CL011.md) | SH11 + SH12 | CUE_005 | SS | P01 / kosong | 9 | — | — |
| [SH13_CROP](RR_DG001_SC03_SH13.md) | SH13 | CUE_005 | CROP | still CL010_OPEN atau PS-00 | 0 | — | — |
| [CL013](RR_DG001_SC03_SH14.md) | SH14 | CUE_005 | SS | P01 / kosong | 4 | — | — |
| [CL014](RR_DG001_SC03_SH15.md) | SH15 | CUE_006 | SS | O12 / kosong | 4 | — | — |
| [CL015](RR_DG001_SC03_SH16.md) | SH16 | CUE_006 | SS | P01 / kosong | 6 | — | — |

- SH03_SS → SH04_SS di 00:00:49.278. [CL003](RR_DG001_SC03_CL003.md) hanya arsip kontrol gagal. [Review SH06–07](REVIEW_SC03_SH06.md) eksperimen opsional. Lewati keduanya.
- CL011 sekali untuk 8101 ms. Crop CU → MCU penuh pada +2449 ms di editor. Bila gagal, [SH11 SS](RR_DG001_SC03_SH11.md) dan [SH12 SS](RR_DG001_SC03_SH12.md) menggantikan seluruh pasangan setelah review.
- SH13_CROP memakai still 3364 ms. CL012 4 detik hanya cadangan bila kedua crop gagal. Jika memakai SH10, rencana 14 video unik, 67 detik permintaan sebelum retry. QC aktual tetap wajib.

Kartu pada kolom primer adalah sumber prompt. Dua kartu SS cadangan CL011 memasok lampiran tutorial. Jalankan `python3 -B 04_STORYBOARD_SHOTLIST/validate_v43.py` dari root untuk memeriksa sinkronisasi setelah perubahan.
