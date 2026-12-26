# RR_DG001_SC03_SH13 · V4.4 kandidat

[Urutan](PANDUAN.md) · [Tutorial](Tutorial-SC03.md) · [Bukti sesi](../../06_RENDER_QC/SC03-FIELD-20261225.md) · [Pengaturan dan QC](../MULAI-v4.3.md)

**Sebelum I2V** · Verifikasi master dan persetujuan opening. Simpan still, cek gambar aktif, matikan kedua auto-enhance. Lewati generasi bila memakai ulang sumber.

### SH13 · Cat yang tetap diam

**RR_DG001_SC03_SH13** · CUE_005 · metode B · Tunjukkan tidak ada sosok gaib yang menyambut permohonan itu.

> No supernatural figure appears to accept the bargain.

PRIMARY · RR_DG001_SC03_SH13_CROP · **0 dtk** generasi · gunakan still CL010_OPEN yang lolos atau PS-00 · pakai **3364 ms**.

- Absolut IN → OUT · 00:01:24.158 → 00:01:27.522
- Lokal IN → OUT · 00:00:44.018 → 00:00:47.382
- Tanpa unggahan untuk crop · hanya untuk cadangan CL012 gunakan slot 1 **PS-00** · slot 2 kosong · cocokkan dengan L01 dan L01-D secara visual.
- **Opening diterima** · Detail frontal mata dan mulut PS-00 dari opening SH10, arah mata, pigmen, proporsi dan tekstur sama.
- **Tolak** · Resolusi pecah, lukisan baru, bingkai horizontal, wajah hidup atau bentuk berubah.
- **Gerak, akhir dan transisi** · Tahan detail 3364 ms. Bila perlu beri push-in kecil di editor tanpa mengubah rasio. Cut ke wajah hidup SH14.
- **Pemulihan** · Uji crop pada ukuran tayang. Bila SH10 kurang tajam, coba PS-00 approved asli. Hanya bila keduanya gagal gunakan CL012.
- **Bukti sesi VE2512-13** · THUMBNAIL CONFIRMED. Uji generasi mandiri 13 mengubah geometri bingkai. Status video merujuk ke eksperimen itu. QC gerak, suara dan keputusan produser masih tertunda.
- **Audio** · Tanpa audio sumber. Pertahankan VO dan ambience terpisah.

#### Hanya jika kedua crop gagal · RR_DG001_SC03_CL012 · SS 4 dtk untuk 3364 ms

Jangan kirim blok berikut jika detail sudah memadai. Tolak perubahan bingkai atau pigmen. Jika fallback gagal, kembali ke produser.

#### IMAGE PROMPT

```text
Use Reference 1 to preserve the original inanimate portrait, face, costume, artwork and frame geometry.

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

Extreme frontal detail of the original painted eyes and mouth filling the frame. Keep the exact youthful expression, pigment, canvas weave and brushwork. Do not reshape the frame or repaint any detail. No new border, living person or reflection. Basil’s late Victorian London studio. Landscape 16:9. Warm-neutral daylight from the left, soft shadows, moderate contrast. No modern objects, text, logo or watermark.
```

#### VIDEO PROMPT

```text
Use the selected image as the exact opening frame. One continuous painterly 3D animated shot. A tiny slow forward camera push eases to a stop. Every painted feature remains inert. Preserve the original gaze, color and brushwork. No blinking or transformation. No people enter. Preserve identity, painterly style, lighting and background. No speech, music, text or cuts.
```
