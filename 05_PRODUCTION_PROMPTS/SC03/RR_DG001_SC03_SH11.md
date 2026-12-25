# RR_DG001_SC03_SH11 · V4.4 kandidat

[Urutan](PANDUAN.md) · [Tutorial](Tutorial-SC03.md) · [Bukti sesi](../../06_RENDER_QC/SC03-FIELD-20261225.md) · [Pengaturan dan QC](../MULAI-v4.3.md)

**Sebelum I2V** · Verifikasi master dan persetujuan opening. Simpan still, cek gambar aktif, matikan kedua auto-enhance. Lewati generasi bila memakai ulang sumber.

**Jalankan [CL011](RR_DG001_SC03_CL011.md) sekali untuk kedua shot.** Prompt primer berada di kartu sumber. Blok di bawah hanya untuk penggantian berpasangan.

### SH11 · Kagum menjadi takut

**RR_DG001_SC03_SH11** · CUE_005 · metode B · Baca perubahan emosi pada wajah Dorian dari jarak dekat.

> admiration turns into fear.

PRIMARY · RR_DG001_SC03_CL011 · SS bersama · **9 dtk sekali di SH11** · crop CU [0, 2449) ms · pakai **2449 ms**.

- Absolut IN → OUT · 00:01:16.057 → 00:01:18.506
- Lokal IN → OUT · 00:00:35.917 → 00:00:38.366
- Slot 1 **P01** · slot 2 kosong · DOR-C01 · cocokkan dengan L01 dan L01-D secara visual.
- **Opening diterima** · Dorian berdiri kanan, menatap kiri, senyum tertutup tipis, dinding gading polos, ruang aman untuk crop CU.
- **Tolak** · Lukisan latar, kabinet, dahi atau dagu terpotong, wajah melebur, zoom atau senyum kembali.
- **Gerak, akhir dan transisi** · Kamera terkunci. Senyum memudar, alis menegang, takut tertahan. Pada 00:01:18.506 pindah dari crop ke ukuran sumber SH12 tanpa jeda.
- **Pemulihan** · Jika latar ramai, batasi pada dinding polos. Bila crop atau akting gagal, gunakan pasangan SS cadangan setelah review.
- **Bukti sesi VE2512-11** · THUMBNAIL CONFIRMED. 11a ditolak sebelum video karena lukisan di kiri. Dinding polos pada 11 memberi ruang crop. QC gerak, suara dan keputusan produser masih tertunda.
- **Audio** · Video Only (No Sound). Mute sumber, pisahkan Foley hanya setelah QC dan persetujuan.

**CL011 · satu kali saja.** Pilih 8101 ms bersih dari 9 detik, sisa nominal 899 ms. Dari awal trim, gunakan [0, 2449) ms sebagai CU tanpa memotong dahi atau dagu. Lanjutkan [2449, 8101) ms pada skala asli dari frame berikut untuk SH12. Cut ukuran tepat di +2449 ms, tanpa frame berulang, lompatan posisi, dissolve atau zoom sumber. Periksa ketajaman, alis, arah mata, bibir dan akhir hold. Jangan ulangi SH12 di generator.

### SH11 · FALLBACK ONLY · RR_DG001_SC03_SH11_SS

Hanya jika CL011 gagal dan penggantian disetujui. Buat pasangan SS secara berurutan. Slot 1 P01, slot 2 kosong. Minta **3 dtk**, pakai 2449 ms. Ikuti timing, QC dan audio SH11. Cocokkan dinding, cahaya, dagu, ekspresi khawatir dan pandangan kiri di cut 00:01:18.506. Bila gagal, ajukan still approved untuk review.

#### IMAGE PROMPT

```text
Match Dorian Gray to Reference 1 for facial identity, costume and painterly style.

Premium cinematic painterly stylized realism.
Sophisticated three-dimensional animated storytelling with believable
human anatomy appropriate to each character's age, mature artistic
design and subtle facial stylization. Natural facial proportions,
moderately sized expressive eyes, subtle asymmetry and emotionally
authentic expressions.
Organic artistic skin shading, delicate surface variation and visible
brush-like treatment on hair, skin, fabric and environmental materials.
Sculpted painterly hair, rich tactile fabrics, dimensional forms and
handcrafted artistic rendering throughout the entire world.
A balanced fusion of cinematic realism, painterly digital art and
sophisticated 3D animation. Physically inspired cinematic lighting,
atmospheric depth, soft natural shadows, controlled highlights and
refined color grading. Preserve the approved degree of stylization
under every camera angle, expression and lighting condition.
Not photorealistic live-action, photographic skin or photographic
backgrounds. Not hyperrealistic CGI, exaggerated cartoon proportions,
doll-like faces, oversized eyes or heads, glossy plastic rendering,
excessive beauty retouching or flat 2D illustration.

Dorian alone, 20–22, golden blond waves, blue-grey eyes, clean-shaven oval face. Black coat, charcoal waistcoat, white shirt and dark cravat. Standing on the right looking off left with a faint closed smile of admiration. Eye-level three-quarter close-up. Keep the entire face inside the frame. Basil’s late Victorian London studio. Landscape 16:9. Only an uninterrupted softly blurred plain ivory wall behind him. Empty space at left. No paintings, furniture or windows in view. Warm-neutral daylight from the left, soft shadows, moderate contrast. Both eyes visible, hair and chin intact, lips naturally closed. No other people, reflections or visible artwork. No modern objects, text, logo or watermark.
```

#### VIDEO PROMPT

```text
Use the selected image as the exact opening frame. One continuous painterly 3D animated shot. Locked camera. His faint smile fades. The inner brows lift and draw together slightly in quiet fear. He holds the leftward gaze, chin level, lips closed. Keep the shoulders steady. Preserve identity, painted shading, lighting and background. No speech, music, text or cuts.
```
