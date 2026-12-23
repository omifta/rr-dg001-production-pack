# RR_DG001_SC03_SH11 — CHARACTER / REACTION

## VideoExpress v4.2 · MS-A bersama

**CUE_005 · 00:01:16.057 – 00:01:18.506 · 2.449 dtk rencana · L01-D · DOR-C01**

> admiration turns into fear.

Jalur uji utama. MS-A · Dorian → SH12. Jika satu bidang kontinu diterima, gunakan satu opening dan satu video 8 detik untuk dua frasa. Frasa lanjutan “He wishes that the picture could grow old instead of him, even if the price were his soul.” Untuk take bersama pakai GAMBAR MS-A dan ganti GERAK single dengan GERAK MS-A. Ikuti durasi MS-A. Bila wajib ganti ukuran shot atau durasi kurang, pakai single per kartu. Untuk mengulang uji, pilih still uji yang identitas, ketersediaan dan persetujuannya telah diverifikasi jika cocok atau buat GAMBAR MS-A dengan P01 saja, slot 2 kosong, Other + Creative + Consistent Character ON. Create Video From Prompt → Landscape 16:9. Matikan public gallery dan kedua auto-enhance. Tempel GAMBAR MS-A di Image Prompt → Create Image hanya jika perlu. Pilih still langsung atau Use from Library → Images → Choose, cek thumbnail. Advanced Mode dan Video Only ON → Manual Video Length 8 detik → GERAK MS-A di Video and Audio Prompt → Create Video sekali. Catatan sumber: Experiment G dan MS-A merupakan dua take berbeda. Experiment G memakai 194 frame hasil trim dari sumber 217 frame pada 24 fps, dengan rentang SH11 [0,59) dan SH12 [59,194). MS-A menghasilkan 193 frame pada 24 fps atau 8,041667 detik. Dibandingkan alokasi uji 194 frame, MS-A memiliki selisih satu frame sekitar 41,67 ms. Utamakan MS-A untuk jalur continuous emotional performance apabila hasilnya lolos QC. Verifikasi jumlah frame setiap render baru dan selaraskan dengan VO melalui review conform. Jika diperlukan, evaluasi hold satu frame pada endpoint yang stabil atau penyesuaian boundary melalui persetujuan produser. Jangan mengubah timing baseline secara otomatis.

### GAMBAR MS-A · P01 saja

```text
TIGHT CINEMATIC CLOSE-UP, landscape 16:9. A single oversized face in the composition, framed from the top of the hair to the collar knot. His head fills almost the entire frame HEIGHT. Minimal headroom. Outer shoulders cropped by the sides, no chest or hands visible. Both eyes and chin fully visible. Eye-level three-quarter view slightly right of center, looking offscreen left. Reference 1 is the sole authority for Dorian Gray's identity, facial proportions, hairstyle and rendering style.

Premium cinematic painterly stylized realism. A still from a sophisticated hand-painted 3D animated feature. Sculpted three-dimensional planes of the face with subtle visible gouache brushwork across the cheekbones and temples. Expressive naturally sized eyes, softly painted skin, sculpted locks of hair with broken brush highlights, rich painted fabric. Believable adult proportions, subtle asymmetry, dimensional soft light. Avoid photographic live action, plastic gloss, exaggerated cartoon eyes and flat illustration.

He admires something beautiful just offscreen left. A faint delighted closed-mouth smile, relaxed smooth brow and bright absorbed eyes. Chin level. A glimpse of black coat collar, white shirt and dark cravat at the very bottom. Warm daylight from the left models his features. Only a softly blurred ivory wall and a thin suggestion of window light behind him. No other person, artwork, reflection, lettering or watermark.
```

### GERAK MS-A · 8 detik

```text
[REFERENCE USE]
Use the supplied still as the exact first frame. One continuous painterly 3D animated close-up. Preserve the original facial proportions, costume, brushwork, framing and light.
[ACTION 0-2s]
His faint closed-mouth smile softens as he admires the portrait offscreen left.
[ACTION 2-5s]
The smile disappears. His inner brows draw together slightly in quiet apprehension. Keep his head still.
[ACTION 5-8s]
His worried expression continues. His gaze slowly lowers toward the lower left and settles. Hold.
[CAMERA]
Locked at eye level. No cut, zoom, speech, music, visible text or returning smile.
```

### Single cadangan

1. Jalur single terpisah saja. Cek My Media → Recap Reads dan registry. Reference Photo = P01. Reference Photo 2 = L01 tanpa wajah, siluet atau pantulan manusia. Jika still adegan sudah lolos gaya dan framing, langsung ke I2V.
2. Create with AI → Create Video From Prompt → Landscape 16:9 → Other → Use Creative mode ON. Matikan public gallery dan auto-enhance gambar. Use Consistent Character ON untuk memasang referensi tadi. Tempel GAMBAR ke Image Prompt → Create Image. Pilih still yang lolos.
3. Bandingkan dengan L01-D dan master. Cek sapuan kuas, volume, tekstur matte, posisi dan arah cahaya. Tolak tampilan foto, plastik atau kartun. Pilih senyum kecil tertutup, tanpa gigi. Pertahankan tatapan kiri. Bandingkan rambut, mata dan kerah dengan SH03 serta SH09.
4. I2V · Aktifkan still terpilih langsung atau Use from Library → Images → Choose. Verifikasi thumbnail. Untuk still jadi, matikan Consistent Character jika tersedia. Jangan buat gambar lagi. Advanced Mode ON, auto-enhance video dan galeri publik OFF, Video Only ON. Manual Video Length 5 detik untuk single bila tersedia. Tempel GERAK ke Video and Audio Prompt → Create Video.
5. My AI Videos → Details → Download. Cek awal, tengah, akhir dan enam frame di tiap sisi cut. Mute audio bawaan. Trim sesuai VO. Simpan take RR_DG001_SC03_SH11_T01 dan catat ID, fps, IN dan OUT. Bila gagal, satu retry terarah lalu review.

Jika referensi kedua merusak hasil, lepaskan foto kedua dan pakai GAMBAR alternatif dengan P01 saja.

**Sambungan** · Dari SC03_SH10 · Tinggalkan kanvas saat diam. Kembalikan ekspresi tokoh sesuai frasa tanpa animasi transformasi. Ke SC03_SH12 · Jika memakai take bersama, lanjutkan waktu sumber tanpa overlap atau pengulangan.

[Urutan scene](PANDUAN.md) · [Panduan semua scene](../MULAI-v4.2.md)

## OPERATOR ONLY — JANGAN DICOPAS
- Kartu v4.2 · RRCH V1.3 kandidat, baseline V1.2. Asal prompt: RRCH V1.0 / Pack V0.4 / prompt V0.2; B / MAIN / PRIMARY.
- Cue CUE_005, actual cue audio in/out 00:01:13.150 – 00:01:30.200; full exact cue: When Dorian sees the finished portrait, admiration turns into fear. He wishes that the picture could grow old instead of him, even if the price were his soul. No supernatural figure appears to accept the bargain. Yet the wish changes everything.
- Intended phrase (not word-aligned): admiration turns into fear.
- Planned picture slot 00:01:16.057 – 00:01:18.506 (2.449 s); conform using master audio.
- Generator: 5 s if mode available; trim to usable slot. Actual usable duration: NOT RENDERED.
- Ref IDs: P01 / L01; exact filenames unresolved until approved asset registry. Active image = approved start image. Never use two references containing human faces for one living character.
- RR-S01 V1.2 / L01-D / P01 / DOR-C01.
- Opening: Dorian stands on studio right looking left at portrait, face quietly impressed.
- Action and endpoint: His brow tightens slightly as admiration gives way to apprehension; locked camera. Hold final described state; no subsequent action
- Camera: CU, eye level; Locked camera; narration only, silent performance.
- Continuity: L01-D / LK-A; preserve exact approved appearance, wardrobe, prop state, room landmarks and physical light. This is independent coverage; cut in editor, no chain. Respect cue chronology.
- Dependencies: P01 approved; L01 approved if used; look anchor L01-D approved; actual filename registered
- Actual previous state: UNKNOWN until footage review; independent coverage, no frame chaining.
- Fallback: If motion fails, retain the approved opening still with a subtle editorial crop or hold where the narration supports it; otherwise generate a clean alternate single/insert from the same approved anchors. One targeted retry, then reroute.

## CREATE IMAGE — COPY-PASTE · SINGLE CADANGAN
```text
[REFERENCE AUTHORITY — HIGHEST PRIORITY]
Reference 1: approved P01 master, sole authority for Dorian Gray facial identity and rendering style. Reference 2: approved face-free L01 plate, for object or spatial and lighting cues only.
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
Cinematic painterly 3D animated feature frame. Sculpted facial planes, restrained gouache strokes on cheeks and hair, naturally sized eyes and matte woven cloth. Match the same painted finish in the background. Tight close-up with minimal headroom, eyes and chin fully visible, outer shoulders cropped.

[VISIBLE SUBJECT AND OPENING STATE]
Exactly one visible living human face: Dorian Gray; youthful golden-blond wavy hair, blue-grey eyes, clean-shaven, refined oval face; no physical ageing. Costume: black tailored coat, charcoal waistcoat, white shirt and dark cravat. No other visible face, no person in reflection.
Dorian stands on studio right looking left at portrait, faint closed-mouth smile, relaxed brows and bright absorbed eyes.

[ENVIRONMENT AND COMPOSITION]
Late Victorian England, Basil’s studio. Tall window on left wall, easel near center-left, posing chair right, walnut worktable at rear. Cream plaster, walnut, subdued green textiles. Show only angle-appropriate elements; approved plate overrides proposed layout.
Horizontal 16:9 animated feature-film frame, CU, eye level. Clear visual hierarchy, sufficient headroom and relevant support/contact visibility.

[LIGHT AND COLOR]
Warm-neutral daylight from tall left window, soft shadows, gentle highlights, ivory and walnut, moderate contrast.

[RESTRICTIONS]
Original fictional designs only; no actor likeness, no modern objects, no extra face or duplicate prop, no unsupported posture, no unintended wardrobe changes, no graphic violence or self-harm imagery, no text, logo or watermark. No photographic skin or photographic background, no glossy plastic or exaggerated cartoon.
```

## CREATE IMAGE — FALLBACK SINGLE REFERENCE (COPY-PASTE)
Operator: use only Ref 1; never attach the second reference.
```text
[REFERENCE AUTHORITY — HIGHEST PRIORITY]
Reference 1: approved P01 master, sole authority for Dorian Gray facial identity and rendering style.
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
Cinematic painterly 3D animated feature frame. Sculpted facial planes, restrained gouache strokes on cheeks and hair, naturally sized eyes and matte woven cloth. Match the same painted finish in the background. Tight close-up with minimal headroom, eyes and chin fully visible, outer shoulders cropped.

[VISIBLE SUBJECT AND OPENING STATE]
Exactly one visible living human face: Dorian Gray; youthful golden-blond wavy hair, blue-grey eyes, clean-shaven, refined oval face; no physical ageing. Costume: black tailored coat, charcoal waistcoat, white shirt and dark cravat. No other visible face, no person in reflection.
Dorian stands on studio right looking left at portrait, faint closed-mouth smile, relaxed brows and bright absorbed eyes.

[ENVIRONMENT AND COMPOSITION]
Late Victorian England, Basil’s studio. Tall window on left wall, easel near center-left, posing chair right, walnut worktable at rear. Cream plaster, walnut, subdued green textiles. Show only angle-appropriate elements; follow the stated room layout.
Horizontal 16:9 animated feature-film frame, CU, eye level. Clear visual hierarchy, sufficient headroom and relevant support/contact visibility.

[LIGHT AND COLOR]
Warm-neutral daylight from tall left window, soft shadows, gentle highlights, ivory and walnut, moderate contrast.

[RESTRICTIONS]
Original fictional designs only; no actor likeness, no modern objects, no extra face or duplicate prop, no unsupported posture, no unintended wardrobe changes, no graphic violence or self-harm imagery, no text, logo or watermark. No photographic skin or photographic background, no glossy plastic or exaggerated cartoon.
```

## IMAGE QC — OPERATOR ONLY
Compare face and style to master; verify visible count, period costume, props and support, scene geometry, look, portrait chronology and safe framing. Reject hard failures before I2V.

## GENERATE VIDEO — COPY-PASTE · SINGLE CADANGAN
```text
Use the selected image as the exact opening frame. One continuous painterly 3D animated shot. Locked camera. His faint smile fades. The inner brows lift and draw together slightly in quiet fear. He holds the leftward gaze, chin level, lips closed. Keep the shoulders steady. Preserve identity, painted shading, lighting and background. No speech, music, text or cuts.
```

## VIDEO QC & HANDOFF — OPERATOR ONLY
- Actual trim / usable duration: NOT RENDERED
- Check opening, middle and closing, full motion, face, painterly style, scale, camera, environment, contact, native audio and cut boundary.
- Actual endpoint / LCF filename and timestamp: NOT RENDERED
- QC PASS / AMBER / REJECT: NOT TESTED
- Next shot: check actual edit continuity, never assume planned state is achieved.
