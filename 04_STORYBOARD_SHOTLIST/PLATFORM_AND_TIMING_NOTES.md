# G4 timing, capabilities and operating limits

**Kandidat V4.4** · [Manifest](GENERATION_CLIPS.csv) mengatur slot dan detik permintaan. SHOT_LIST dan SCENE_SUMMARY menyimpan baseline kandidat. Batas workflow dua referensi per tahap dan 3–10 detik manual mengikuti sesi, periksa mode sebelum render. Nilai 0 untuk CROP berarti tanpa I2V. [Bukti SC03](../06_RENDER_QC/SC03-FIELD-20261225.md) mencatat 18 permintaan eksperimen. Catatan publik dan anggaran di bawah bersifat historis.

## Timing authority
Production manifest reports 00:08:55.720 (535.720 s), 24 kHz, 12,857,280 frames. 28 cue-level in/out offsets are carried unchanged. REV_007 verified all 28 cue PCM payloads against the local master at their cue-sheet offsets. Cue-to-shot phrase divisions are exact text slices, not measured speech timestamps. Internal boundaries use a weighted word-count allocation (55% phrase word share, 45% equal shot share), then rounding to milliseconds. First shot includes 0.5 s head; last shot of each cue covers following gap; last shot includes 1.5 s tail. All picture slots cover 0–535.720 with no gaps or overlaps. Re-conform cuts while listening to the master in the editor, especially intra-cue splits, then snap picture cuts to dominant source fps; do not alter narration audio.

## Render budget
REV_007 routes all 125 slots as I2V candidates with editorial still fallbacks. Historical V0.4 routing was 78 I2V and 47 stills. The 535.720 s plan contains 30 slots longer than 5 s, including eight longer than 6 s. Select an available mode after listening conform, with trimming handles where practical. Budget only shots selected for a motion test. Stop rule: one candidate plus one controlled retry per failing approach. No render count or credits measured.

## Public platform verification (8 Dec 2026)
- Official VideoExpress product page: https://videoexpress.ai/ — advertises image-to-video and prompt-directed camera movement. These are instructions, not deterministic controls.
- Official guide updated 30 Nov 2026: https://videoexpress.ai/blog/image-to-video-ai-first-last-frame/ — describes single image I2V, 5-second Basic and 10-second All-Access clips, first/last-frame availability with All-Access. The account/mode used in prior RecapsReads pilot produced about six seconds (RRCH §08); inspect selected mode and actual generated duration. Do not assert plan entitlement or an exact duration for this account.
- Official help: https://videoexpress.ai/knowledge-base/getting-started/ — describes first/last-frame and outpainting; neither required by this pack.
- Official tutorials: https://videoexpress.ai/tutorials/ — tutorials for prompt creation and editing. Confirm reference slot count, image ratio, output FPS, audio muting and export limits in account before render.

Method B default; Method C only for small supported brush action. Method A not required for this independent coverage plan. D/R deferred by RRCH; no dual-frame morph, camera orbit, multiple native shots, lip-sync or native narration. Use ordinary editor for master timeline, overlays, crop and sound mix. Two-reference routing is conservative RRCH baseline, not a verified current universal platform cap. If account supports only one, use primary authority, describe room via text, QC. No account access or new renderer test performed.
