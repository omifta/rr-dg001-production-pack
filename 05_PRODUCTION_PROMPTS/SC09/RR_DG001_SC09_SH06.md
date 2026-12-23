# RR_DG001_SC09_SH06 — INSERT

## VideoExpress v4.2 · Restorasi PS-00

**CUE_025 · 00:07:34.950 – 00:07:40.254 · 5.304 dtk rencana · L04-F · Tanpa kostum**

> they find the portrait restored to the radiant beauty Basil originally painted.

Gunakan langsung still pemulihan PS-00 yang disetujui. Lewati Create Image. Jika tidak tersedia, siapkan pelat ruang L04 dan komposit PS-00 persis dengan review produser sebelum I2V. Gunakan hanya GERAK single dengan sumber tersebut.

### Langkah single

1. Cek My Media → Recap Reads dan registry. Gunakan langsung still pemulihan PS-00 yang disetujui. Lewati Create Image. Jika tidak tersedia, siapkan pelat ruang L04 dan komposit PS-00 persis dengan review produser sebelum I2V. Jika still adegan sudah lolos gaya dan framing, langsung ke I2V.
2. Create with AI → Create Video From Prompt → Landscape 16:9 → Other. Matikan galeri publik. Bandingkan dengan L04-F dan master. Cek sapuan kuas, volume, tekstur matte, posisi dan arah cahaya. Tolak tampilan foto, plastik atau kartun. Gunakan PS-00 persis untuk pemulihan. Jangan generate ulang wajah atau mengganti PS-00 dengan PS-04.
3. I2V · Aktifkan still terpilih langsung atau Use from Library → Images → Choose. Verifikasi thumbnail. Untuk still jadi, matikan Consistent Character jika tersedia. Jangan buat gambar lagi. Advanced Mode ON, auto-enhance video dan galeri publik OFF, Video Only ON. Manual Video Length 6 detik untuk single bila tersedia. Tempel GERAK ke Video and Audio Prompt → Create Video.
4. My AI Videos → Details → Download. Cek awal, tengah, akhir dan enam frame di tiap sisi cut. Mute audio bawaan. Trim sesuai VO. Simpan take RR_DG001_SC09_SH06_T01 dan catat ID, fps, IN dan OUT. Bila gagal, satu retry terarah lalu review.

Jika sumber salah, perbaiki pilihan aset sebelum render.

**Sambungan** · Dari SC09_SH05 · Potong ke PS-00 saat perhatian beralih. Pertahankan arah cahaya dan bingkai. Ke SC09_SH07 · Tinggalkan kanvas saat diam. Kembalikan ekspresi tokoh sesuai frasa tanpa animasi transformasi.

[Urutan scene](PANDUAN.md) · [Panduan semua scene](../MULAI-v4.2.md)

## OPERATOR ONLY — JANGAN DICOPAS
- Kartu v4.2 · RRCH V1.3 kandidat, baseline V1.2. Asal prompt: RRCH V1.0 / Pack V0.4 / prompt V0.3; B / MAIN / PRIMARY.
- Revisi 12 Desember 2026: produser mengotorisasi I2V untuk shot yang semula POST STILL; aset, footage, dan cut tetap memerlukan review.
- Cue CUE_025, actual cue audio in/out 00:07:31.550 – 00:07:58.750; full exact cue: When the servants finally enter, they find the portrait restored to the radiant beauty Basil originally painted. On the floor lies a dead man, withered and scarcely recognisable. Only his rings reveal that he is Dorian Gray. The outward marks of his hidden life return to him. Destroying the image has not destroyed the truth.
- Intended phrase (not word-aligned): they find the portrait restored to the radiant beauty Basil originally painted.
- Planned picture slot 00:07:34.950 – 00:07:40.254 (5.304 s); conform using master audio.
- Generator: I2V; pilih durasi yang tersedia setidaknya sepanjang slot hasil conform, dengan handle bila memungkinkan. Waktu slot masih rencana; actual usable duration: NOT RENDERED.
- Ref IDs: PS-00 / L04; exact filenames unresolved until approved asset registry. Active image = approved start image. Never use two references containing human faces for one living character.
- RR-S01 V1.2 / L04-F / no living face / N/A.
- Opening: Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.
- Action and endpoint: A very slow, slight forward camera push; subject and all depicted states remain unchanged. Settle and hold a clean edit point.
- Camera: MS, frontal; Very slow, slight forward camera push; narration only, silent performance.
- Continuity: L04-F / LK-G; preserve exact approved appearance, wardrobe, prop state, room landmarks and physical light. This is independent coverage; cut in editor, no chain. Respect cue chronology.
- Dependencies: PS-00 approved; L04 approved if used; look anchor L04-F approved; actual filename registered
- Actual previous state: UNKNOWN until footage review; independent coverage, no frame chaining.
- Fallback: Bila I2V gagal, lakukan satu targeted retry. Jika tetap gagal, gunakan approved opening still dengan crop konservatif setelah review; jangan ubah state atau menambah aksi.

## CREATE IMAGE — OPTIONAL ROOM PLATE / EXACT PS-00 REUSE FOR I2V OPENING
Primary: crop the approved PS-00 artwork itself, without regenerating it; approve this crop or composite as the I2V opening image. If room context is essential, use a clean room plate and composite the exact original artwork in the editor. The prompt below is optional reference coverage, never the authority for restored artwork.
```text
[REFERENCE AUTHORITY — HIGHEST PRIORITY]
Reference 1: approved PS-00 artwork, sole authority for painted identity, pose, frame and canvas. Reference 2: approved face-free L04 environment plate. Preserve painting as an inanimate object.
Preserve the approved references' identity, degree of stylization and established geometry; never copy studio lighting into a different scene.

[RECAPSREADS VISUAL STYLE DNA — RR-S01 V1.2]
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

[PAINTERLY 3D FINISH]
Cinematic painterly 3D animated feature frame. Keep the exact fixed oil artwork, frame and pigment texture. Preserve the dimensional painted finish of all visible surroundings. The painted subject stays flat on canvas.

[VISIBLE SUBJECT AND OPENING STATE]
Exactly one inanimate painted figure, exact original PS-00 painting restored, reuse the approved artwork pixels; do not regenerate the painted face. No visible living human figure. No additional portrait or reflected face.
Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.

[ENVIRONMENT AND COMPOSITION]
Inside the hidden schoolroom, the portrait position is left of the small window and covered furniture lines the right wall. Keep the artwork in its fixed wall position and show only elements visible from this angle.
Horizontal 16:9 animated feature-film frame, MS, frontal. Clear visual hierarchy, sufficient headroom and relevant support/contact visibility.

[LIGHT AND COLOR]
Same schoolroom geometry, restrained dawn-neutral window light and warm ambient bounce; severe but readable contrast, no flicker.

[RESTRICTIONS]
Original fictional designs only; no actor likeness, no modern objects, no extra face or duplicate prop, no unsupported posture, no unintended wardrobe changes, no graphic violence or self-harm imagery, no text, logo or watermark. No photographic skin or photographic background, no glossy plastic or exaggerated cartoon.
```

## CREATE IMAGE — FALLBACK SINGLE REFERENCE (COPY-PASTE)
Operator: use only Ref 1; never attach the second reference.
```text
[REFERENCE AUTHORITY — HIGHEST PRIORITY]
Reference 1: approved PS-00 artwork, sole authority for painted identity, pose, frame and canvas.
Preserve the approved reference's identity, degree of stylization and established geometry; never copy studio lighting into a different scene.

[RECAPSREADS VISUAL STYLE DNA — RR-S01 V1.2]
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

[PAINTERLY 3D FINISH]
Cinematic painterly 3D animated feature frame. Keep the exact fixed oil artwork, frame and pigment texture. Preserve the dimensional painted finish of all visible surroundings. The painted subject stays flat on canvas.

[VISIBLE SUBJECT AND OPENING STATE]
Exactly one inanimate painted figure, exact original PS-00 painting restored, reuse the approved artwork pixels; do not regenerate the painted face. No visible living human figure. No additional portrait or reflected face.
Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.

[ENVIRONMENT AND COMPOSITION]
Inside the hidden schoolroom, the portrait position is left of the small window and covered furniture lines the right wall. Keep the artwork in its fixed wall position and show only elements visible from this angle.
Horizontal 16:9 animated feature-film frame, MS, frontal. Clear visual hierarchy, sufficient headroom and relevant support/contact visibility.

[LIGHT AND COLOR]
Same schoolroom geometry, restrained dawn-neutral window light and warm ambient bounce; severe but readable contrast, no flicker.

[RESTRICTIONS]
Original fictional designs only; no actor likeness, no modern objects, no extra face or duplicate prop, no unsupported posture, no unintended wardrobe changes, no graphic violence or self-harm imagery, no text, logo or watermark. No photographic skin or photographic background, no glossy plastic or exaggerated cartoon.
```

**Operator:** Gunakan crop karya PS-00 asli yang disetujui. Untuk shot ruang, siapkan plate tanpa wajah bila diperlukan lalu kompositkan PS-00 di editor. Periksa pose, kostum, frame dan identitas lukisan sebelum I2V. Jika gerak mendistorsi karya, gunakan still approved.

## IMAGE QC — OPERATOR ONLY
Compare face and style to master; verify visible count, period costume, props and support, scene geometry, look, portrait chronology and safe framing. Reject hard failures before I2V.

## GENERATE VIDEO — COPY-PASTE
```text
Start on the exact approved image. One continuous painterly 3D animated shot. Hold briefly, then make a very slow, slight forward camera push while keeping the established subject clear and preserving the opening axis. The portrait is inanimate. Its painted eyes, mouth, expression, canvas, frame and artwork remain fixed; no blinking, breathing, morphing, aging or facial movement. Use the exact approved PS-00 artwork in the opening image; do not regenerate or transform the portrait. Preserve identity, painterly style, light and geometry. Settle and hold. No new subjects, cuts, speech, music or text.
```

## VIDEO QC & HANDOFF — OPERATOR ONLY
- Periksa setiap frame usable terhadap PS-00; jika I2V mengubah artwork asli atau detailnya, reject dan gunakan approved still setelah review.
- Actual trim / usable duration: NOT RENDERED
- Check opening, middle and closing, full motion, face, painterly style, scale, camera, environment, contact, native audio and cut boundary.
- Actual endpoint / LCF filename and timestamp: NOT RENDERED
- QC PASS / AMBER / REJECT: NOT TESTED
- Next shot: check actual edit continuity, never assume planned state is achieved.
