# RR_DG001 — catatan eksperimen native Multi-Shot E01–E08

**Status:** laporan produser yang disediakan pada handoff V4.3; belum diperiksa secara independen. Video disampling melalui player, bukan diperiksa frame demi frame. Ini bukan persetujuan aset, shot, cut, gate, atau bukti penghematan produksi. Persetujuan produser dalam percakapan mengizinkan pembukaan kembali larangan native cuts untuk penyusunan kandidat V4.3; tidak mengaktifkan handbook atau mengesahkan hasil render.

## Tujuan dan kondisi

Menguji beberapa komposisi dan potongan kamera dalam satu output I2V agar dapat mengurangi generasi dan penyambungan, sambil menjaga identitas, ruang, performa diam, dan sinkronisasi narasi. Handoff melaporkan sepuluh video pada generasi sembilan detik dalam batch kedua; detail identitas file, pengaturan individual, dan footage tidak tersedia untuk verifikasi. Konfigurasi proyek yang disediakan: 16:9, Other, Creative dan Advanced ON, auto-enhance gambar dan video OFF, Video Only ON, Manual Video Length ON, public gallery OFF. Jangan menganggap seluruh pengaturan tersebut terbukti digunakan pada setiap percobaan tanpa log aktual.

Pada eksperimen awal, beberapa timestamp aksi dalam satu close-up terkunci bukan perpindahan kamera. Instruksi sudut kamera kadang memutar subjek, memotong terlalu dekat atau mengubah urutan; identitas tokoh yang hanya disebut lewat teks dan identitas portrait tanpa referensi visual dapat meleset. OTS dan reverse OTS dilaporkan menjanjikan.

| Uji | Observasi yang dilaporkan produser |
|---|---|
| E01 | Two-shot ke close-up Dorian berhasil berganti komposisi; wajah terlalu ketat dan senyum menetap. |
| E02 | Two-shot ke close-up Henry menghasilkan transisi gambar ganda sekitar detik ke-3. |
| E03 | Two-shot → Dorian → Henry mengikuti urutan yang diminta; beberapa framing terlalu ketat. |
| E04 | Two-shot → OTS Dorian → reverse OTS Henry menjadi kandidat keseluruhan terbaik. Identitas dikenali, tetapi Henry menunjukkan gerakan mulut yang tidak diinginkan. |
| E05 | Menempatkan portrait aktual dalam opening memperbaiki identitas portrait; lukisan belum sepenuhnya stabil dan komposisi akhir tidak seluruhnya sesuai. |
| E06 | Group shot berhasil memilih Basil untuk reaksi. Master tiga tokoh dibuat bertahap: Dorian–Henry, lalu hasil tersebut bersama master Basil. Upaya pertama memindahkan janggut Basil ke Henry; prompt pembeda kumis Henry dan janggut Basil menghasilkan gambar yang lebih terpisah. Cocokkan atribut dengan master yang benar. |
| E07 | Sudut frontal berganti ke three-quarter, tetapi kepala turun lebih awal dan framing terlalu terpotong. |
| E08 | Tiga generasi tambahan memakai prompt dan referensi E04 yang sama; ketiganya mengikuti urutan tiga komposisi. Performa, eyeline dan ekspresi bervariasi. |

E04 asli dan tiga pengulangan menunjukkan urutan yang diminta pada empat dari empat render yang dilaporkan; ini sampel kecil, bukan tingkat keberhasilan produksi yang terjamin. Dua perpindahan E04 dilaporkan sekitar 2,47–2,72 dan 5,24–5,51 detik, dibanding permintaan 3 dan 6 detik. Angka perkiraan dari player tersebut bukan marker conform.

## Prompt E04 asli yang diuji

```text
Open on the exact supplied two-shot. Blond Dorian on
left looks right, moustached Henry on right looks left.
Hold three seconds. HARD CUT over Henry's blurred dark
shoulder to Dorian looking right for three seconds.
HARD CUT over Dorian's blurred blond shoulder to Henry
looking left for three seconds. Keep head positions,
screen directions, distinct faces, costume and warm
painterly 3D style. No morphs, pan, text or audio.
```

Ini adalah baseline uji yang dilaporkan, bukan prompt produksi yang telah tervalidasi untuk semua scene. Susunan kiri/kanan tidak boleh disalin jika bertentangan dengan blocking scene.

## Implikasi dan langkah validasi

- Hipotesis kandidat: opening yang mengenalkan semua wajah yang harus dikenali, blocking dan axis yang jelas, serta hard cut sederhana dapat meningkatkan keterbacaan urutan. Tidak terbukti sebagai penyebab tunggal.
- Buat dan periksa master sebelum I2V; jangan menambahkan karakter penting hanya lewat teks. Pertahankan portrait dan state yang tepat; pilih coverage independen saat perubahan state, reveal atau timing kritis.
- Uji ulang prompt kandidat dengan wajah utuh dan headroom nyaman, mulut tertutup alami, eyeline terkendali, dan ekspresi tidak berubah tanpa motivasi. Periksa setiap shot, transisi, timing dan identitas; periksa narasi pada conform aktual. Kegagalan master diperbaiki sebelum retry video.
- Satu kandidat dan satu retry terarah per pendekatan; setelah itu evaluasi fallback SS/HY dan persetujuan coverage yang diperlukan. Jangan membuat klaim penghematan aktual sebelum render dan assembly.
- [Experiment G dan sumber SC03](SC03_I2V_V4_VALIDATION.md) tetap dipertahankan; [review SH11–SH12](RR_DG001_V43_SC03_SH11_SH12_REVIEW.md) memisahkan satu take kontinu dari native cuts.
