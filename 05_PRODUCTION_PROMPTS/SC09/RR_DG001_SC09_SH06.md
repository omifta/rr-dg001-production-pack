# RR_DG001_SC09_SH06 — INSERT

## OPERATOR ONLY — JANGAN DICOPAS
- Tata kelola aktif RRCH V1.1. Asal prompt: RRCH V1.0 / Pack V0.4 / prompt V0.2; B / MAIN / PRIMARY.
- Revisi 12 Desember 2026: produser mengotorisasi I2V untuk shot yang semula POST STILL; aset, footage, dan cut tetap memerlukan review.
- Cue CUE_025, actual cue audio in/out 00:07:31.550 – 00:07:58.750; full exact cue: When the servants finally enter, they find the portrait restored to the radiant beauty Basil originally painted. On the floor lies a dead man, withered and scarcely recognisable. Only his rings reveal that he is Dorian Gray. The outward marks of his hidden life return to him. Destroying the image has not destroyed the truth.
- Intended phrase (not word-aligned): they find the portrait restored to the radiant beauty Basil originally painted.
- Planned picture slot 00:07:34.950 – 00:07:40.254 (5.304 s); conform using master audio.
- Generator: I2V; pilih durasi yang tersedia setidaknya sepanjang slot hasil conform, dengan handle bila memungkinkan. Waktu slot masih rencana; actual usable duration: NOT RENDERED.
- Ref IDs: PS-00 / L04; exact filenames unresolved until approved asset registry. Active image = approved start image. Never use two references containing human faces for one living character.
- RR-S01 V1.2 / L04-F / no living face / N/A.
- Opening: Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.
- Action and endpoint: A very slow, slight forward camera push; subject and all depicted states remain unchanged. Settle and hold a clean edit point.
- Camera: MS, frontal; One restrained motion or editorial crop as described; narration only, silent performance.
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

[VISIBLE SUBJECT AND OPENING STATE]
Exactly one inanimate painted figure, exact original PS-00 painting restored, reuse the approved artwork pixels; do not regenerate the painted face. No visible living human figure. No additional portrait or reflected face.
Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.

[ENVIRONMENT AND COMPOSITION]
Late Victorian England, Hidden schoolroom / upper landing. Proposed fixed geometry: oak door opens from landing into room, covered furniture along right wall, reserved portrait wall position left of small window; room camera angles respect layout. Purple hanging only beside/over portrait as explicitly called for. Show only angle-appropriate elements; approved plate overrides proposed layout. Portrait stays on fixed rear wall; close crops may exclude room.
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

[VISIBLE SUBJECT AND OPENING STATE]
Exactly one inanimate painted figure, exact original PS-00 painting restored, reuse the approved artwork pixels; do not regenerate the painted face. No visible living human figure. No additional portrait or reflected face.
Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.

[ENVIRONMENT AND COMPOSITION]
Late Victorian England, Hidden schoolroom / upper landing. Proposed fixed geometry: oak door opens from landing into room, covered furniture along right wall, reserved portrait wall position left of small window; room camera angles respect layout. Purple hanging only beside/over portrait as explicitly called for. Show only angle-appropriate elements; follow the stated room layout. Portrait stays on fixed rear wall; close crops may exclude room.
Horizontal 16:9 animated feature-film frame, MS, frontal. Clear visual hierarchy, sufficient headroom and relevant support/contact visibility.

[LIGHT AND COLOR]
Same schoolroom geometry, restrained dawn-neutral window light and warm ambient bounce; severe but readable contrast, no flicker.

[RESTRICTIONS]
Original fictional designs only; no actor likeness, no modern objects, no extra face or duplicate prop, no unsupported posture, no unintended wardrobe changes, no graphic violence or self-harm imagery, no text, logo or watermark. No photographic skin or photographic background, no glossy plastic or exaggerated cartoon.
```

## IMAGE QC — OPERATOR ONLY
Compare face and style to master; verify visible count, period costume, props and support, scene geometry, look, portrait chronology and safe framing. Reject hard failures before I2V.

## GENERATE VIDEO — COPY-PASTE
```text
[OPENING FRAME AND STYLE LOCK — HIGHEST PRIORITY]
Use the selected approved opening image as the exact first frame and sole visual authority. Preserve its cinematic painterly stylized realism, subject identity, composition, proportions, materials, object geometry, lighting and background. Opening state: Original PS-00 artwork restored exactly, frame on fixed schoolroom wall, no other figure.

[ACTION AND CAMERA]
One continuous shot. Early: hold the exact opening image briefly. Middle: make a very slow, slight forward camera push while keeping the established subject clear and preserving the opening axis. Final: gently settle and hold the resulting composition for a clean edit point. No other action.

[CONTINUITY AND RESTRICTIONS]
The portrait is inanimate: painted eyes, mouth, expression, canvas, frame and artwork remain fixed; no blinking, breathing, morphing, aging or facial movement. Use the exact approved PS-00 artwork in the opening image; do not regenerate or transform the portrait. No new figures, props, cuts, abrupt zoom, orbit, flicker, relighting, warping, identity drift or style change. No speech, narration, music, subtitles or generated text. Mute any native audio in editing.
```

## VIDEO QC & HANDOFF — OPERATOR ONLY
- Periksa setiap frame usable terhadap PS-00; jika I2V mengubah artwork asli atau detailnya, reject dan gunakan approved still setelah review.
- Actual trim / usable duration: NOT RENDERED
- Check opening, middle and closing, full motion, face, painterly style, scale, camera, environment, contact, native audio and cut boundary.
- Actual endpoint / LCF filename and timestamp: NOT RENDERED
- QC PASS / AMBER / REJECT: NOT TESTED
- Next shot: check actual edit continuity, never assume planned state is achieved.
