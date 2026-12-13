# G4 validation report

- 28/28 production cue IDs present, 10 scenes, 1,154 spoken words.
- Original G1 narration normalized whitespace matches all cue text in order (spoken paragraphs). Source Markdown SHA-256: b6321e5961b2e3f134d007c1597ee8b1dc9b96febaadf535b62b2681f79b1e10. Source files copied unchanged from V0.3 archive.
- Actual production cue sheet and manifest byte-identical to supplied files. No audio regenerated.
- 125 unique shot IDs; all narration phrases reconstruct corresponding cue exactly; no picture slot gaps or overlaps; total 535.720 seconds.
- 125 individual prompt files; 78 motion / 47 post-only stills; no claim of measured within-cue alignment.
- Five WAV durations independently reopened and checked:
- CUE_001: 15.710 s, expected 15.710 s, 24000 Hz / 1 channel / 16 bit
- CUE_002: 21.130 s, expected 21.130 s, 24000 Hz / 1 channel / 16 bit
- CUE_003: 18.140 s, expected 18.140 s, 24000 Hz / 1 channel / 16 bit
- CUE_004: 13.970 s, expected 13.970 s, 24000 Hz / 1 channel / 16 bit
- CUE_005: 17.050 s, expected 17.050 s, 24000 Hz / 1 channel / 16 bit

- Master WAV missing; no independent whole-episode audio or word-level alignment. No images, footage or account features tested.

## REV_007 · 13 December 2026

Active routing covers 125 I2V candidates with editorial still fallbacks. Planned coverage totals 535.720 s. Thirty slots exceed 5 s and eight exceed 6 s. The local mono 24 kHz, 16-bit master contains 12,857,280 PCM frames. All 28 cue WAV payloads match the master at their cue-sheet offsets. Phrase onset, frame-grid cuts and rendered alignment remain UNVERIFIED. The results above are the original V0.4 validation.
