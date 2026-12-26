# RR_DG001_SC03_SH12 · V4.4 kandidat

[Urutan](PANDUAN.md) · [Tutorial](Tutorial-SC03.md) · [Bukti sesi](../../06_RENDER_QC/SC03-FIELD-20261225.md) · [Pengaturan dan QC](../MULAI-v4.3.md)

**Sebelum I2V** · Verifikasi master dan persetujuan opening. Simpan still, cek gambar aktif, matikan kedua auto-enhance. Lewati generasi bila memakai ulang sumber.

**Jalankan [CL011](RR_DG001_SC03_CL011.md) sekali untuk kedua shot.** Prompt primer berada di kartu sumber. Blok di bawah hanya untuk penggantian berpasangan.

### SH12 · Harga sebuah keinginan

**RR_DG001_SC03_SH12** · CUE_005 · metode B · Pertahankan rasa takut saat Dorian membayangkan harga keinginannya.

> He wishes that the picture could grow old instead of him, even if the price were his soul.

PRIMARY · RR_DG001_SC03_CL011 · SS bersama · **9 dtk sekali di SH11** · MCU penuh 2449–8101 ms · lewati generasi · pakai **5652 ms**.

- Absolut IN → OUT · 00:01:18.506 → 00:01:24.158
- Lokal IN → OUT · 00:00:38.366 → 00:00:44.018
- Slot 1 **P01** · slot 2 kosong pada sumber SH11, tanpa unggahan baru · DOR-C01 · cocokkan dengan L01 dan L01-D secara visual.
- **Opening diterima** · Teruskan kekhawatiran SH11 pada frame berurutan, posisi dan kerah sama, tangan di luar bingkai.
- **Tolak** · Ekspresi kembali kagum, badan meloncat, bingkai berulang, bibir terbuka atau lukisan muncul.
- **Gerak, akhir dan transisi** · Kamera terkunci. Kembali ke MCU penuh, mata turun sedikit ke kiri lalu diam. Cut ke detail cat SH13.
- **Pemulihan** · Cek urutan frame dan skala. Jika tidak cukup 8101 ms bersih, pakai pasangan SS cadangan setelah review.
- **Bukti sesi VE2512-11** · THUMBNAIL CONFIRMED. Bagian kedua batch 11. Tidak ada permintaan terpisah untuk SH12. QC gerak, suara dan keputusan produser masih tertunda.
- **Audio** · Video Only (No Sound). Mute sumber, pisahkan Foley hanya setelah QC dan persetujuan.

Gunakan frame berikut dari CL011. Tidak ada IMAGE PROMPT atau VIDEO PROMPT baru untuk jalur utama.

### SH12 · FALLBACK ONLY · RR_DG001_SC03_SH12_SS

Hanya jika CL011 gagal dan penggantian disetujui. Buat pasangan SS secara berurutan. Slot 1 P01, slot 2 kosong. Minta **6 dtk**, pakai 5652 ms. Ikuti timing, QC dan audio SH12. Cocokkan dinding, cahaya, dagu, ekspresi khawatir dan pandangan kiri di cut 00:01:18.506. Bila gagal, ajukan still approved untuk review.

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

Dorian alone, 20–22, golden blond waves, blue-grey eyes, clean-shaven oval face. Black coat, charcoal waistcoat, white shirt and dark cravat. Standing on the right looking off left in quiet fear, inner brows drawn together, chin level, no smile. Eye-level three-quarter chest-up view, hands below frame. Basil’s late Victorian London studio. Landscape 16:9. Only an uninterrupted softly blurred plain ivory wall behind him. Empty space at left. No paintings, furniture or windows in view. Warm-neutral daylight from the left, soft shadows, moderate contrast. Both eyes visible, hair and chin intact, lips naturally closed. No other people, reflections or visible artwork. No modern objects, text, logo or watermark.
```

#### VIDEO PROMPT

```text
Use the selected image as the exact opening frame. One continuous painterly 3D animated shot. Locked camera. He holds the worried expression for a breath. Only his gaze lowers slightly along the same leftward line and settles. Keep the chin level and brow tension unchanged. Keep lips closed and shoulders steady. Preserve identity, painted shading, lighting and background. No speech, music, text or cuts.
```
