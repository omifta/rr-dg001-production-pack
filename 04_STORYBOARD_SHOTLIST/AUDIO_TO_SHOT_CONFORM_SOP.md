# RR_DG001 — Audio-to-Shot Conform SOP V1.0

9 December 2026 | Production Pack V0.4 supplement | RRCH V1.0 | Producer approved addition of workflow; individual cuts pending approval.

## Purpose and authority

Insert **G4.1 Audio-to-Shot Conform** after the planned storyboard/shot list and before selecting final generator durations or bulk I2V. It can run scene by scene alongside master creation. G7 rechecks final conform against selected footage. This is a production workflow supplement, not a new handbook version, not an extra full gate, and not a change to the approved script, voice, cue offsets or visual style.

Authority: original `SCRIPT_EN.md`, current `NARRATION_CUE_SHEET.csv`, producer's approved `NARRATION_MASTER.wav` (local), and `manifest.json`. RR-N01 Sadaltager locked. Manifest runtime 535.720 seconds; 28 cues, 10 scenes. `SHOT_LIST.csv` remains the baseline 125 planned slots. `AUDIO_TO_SHOT_CONFORM.csv` holds the working and approved cut timing. Its 125 rows are copied from the current GitHub main shot-list blob `5214ddf48784fd00d38d4d006047fb8deeb5609c` (local copy verified against blob SHA). No measured phrase or conformed cut is populated until actual inspection.

## Operator workflow (Indonesia)

1. Import master VO ke timeline editor; lock audio track, jangan speed up, trim, regenerate atau menyisipkan jeda baru. Gunakan sample rate asli atau resampling transparan sesuai kebutuhan editor. Matikan native AI audio kecuali ada keputusan terpisah. Jika hanya punya WAV cue, gunakan offset master dari cue sheet, pastikan file selected take/trim sesuai export; jangan tambahkan head/gap dua kali. Master penuh tetap acuan final.
2. Tetapkan frame rate timeline berdasarkan output yang benar-benar dipilih (contoh 24 fps, bukan asumsi). Dengarkan cue berulang sambil lihat waveform; tandai kata/frasa yang mengubah fokus cerita. Waveform saja tidak membuktikan identitas kata. Pakai listening/verified alignment, bukan tebakan word count.
3. Catat `measured_phrase_start` sebagai timestamp global onset frasa yang didengar (bukan waktu relatif cue). Pilih `conformed_in` sesuai makna, ritme, dan kebutuhan reaksi; boleh sedikit mendahului atau mengikuti onset bila disengaja. Jangan wajib menunggu akhir kalimat. `conformed_out` = `conformed_in` shot berikutnya; pilih shared cut boundary sekali, lalu snap ke grid frame yang sama. Catat `timeline_fps`, `in_frame`, `out_frame_exclusive`, dan durasi = (out_frame_exclusive - in_frame)/fps. Untuk 24 fps, satu frame = 1/24 detik. Milidetik hanya tampilan; frame adalah otoritas picture cut. Jangan retime VO untuk membetulkan rounding. Final picture endpoint mencakup akhir audio dengan pembulatan ke frame yang menutupi audio; selisih sub-frame dicatat. Jangan mengubah cue offsets.
4. Sebelum render, buat rough animatic dengan master/placeholder still, dengarkan satu scene utuh. Gunakan hard cut sebagai default; pilih cutaway/insert/reaction, match eyeline, axis/screen direction, wardrobe, prop state, look anchor, atau purposeful ellipsis. Hindari jump cut dengan framing yang hampir sama tetapi pose berubah mendadak. Jangan menyembunyikan aksi yang penting untuk cerita. Dissolve untuk perubahan waktu/kenangan bila tepat; jangan otomatis untuk setiap shot. VO dan ambience yang sesuai tetap menyambung; musik ditambahkan di post. Catat alasan setiap cut.
5. Pilih durasi generator bulat yang benar-benar tersedia dan cukup untuk slot conform, idealnya sisakan handle 0.5–1 s bila ekonomis. Contoh slot 2.967 s: generate 4 s bila tersedia, lalu trim; 3 s juga mungkin tetapi cadangan tipis. POST STILL tidak memerlukan I2V; set durasi pada editor. Jangan paksa footage rusak, slow motion atau freeze pada aksi penting; gunakan alternate coverage sesuai RRCH. Satu candidate + satu targeted retry lalu reroute.
6. Setelah render: QC normal speed, isi RENDER_LOG per take, pilih trim bersih dan simpan LCF jika relevan, lalu isi ACTUAL_STATE_LEDGER berdasarkan state aktual, bukan rencana. Gunakan Method A hanya jika direct continuation benar-benar dibutuhkan, dengan LCF approved dan kamera/state terkunci; default Method B independent coverage + editorial cut. Off-crop UNKNOWN/INFERRED. POST STILL: N/A untuk motion/video LCF jika tidak relevan.
7. Review rangkaian dengan VO aktual, periksa tidak ada gap/overlap, semua cue tetap tercakup, makna dan continuity terjaga, slot cukup untuk take terpilih. Set `CONFORMED — REVIEW` setelah semua data lengkap; set `APPROVED` hanya setelah producer sign-off. Jika timing berubah, update kedua sisi boundary dan shot tetangga; catat alasan/revisi. G7 cek ulang dengan footage final, bukan menimpa planned baseline diam-diam.

## SC01 pilot (planned, not measured)

| Shot | Planned in | Planned out | Slot | Cue marker / purpose |
|---|---|---|---:|---|
| SH01 | 00:00.000 | 00:06.348 | 6.348 s | Start picture, mirror and youthful face |
| SH02 | 00:06.348 | 00:09.315 | 2.967 s | Somewhere behind a locked door |
| SH03 | 00:09.315 | 00:13.003 | 3.688 s | a portrait grows older; frontal PS-02 ECU, I2V candidate |
| SH04 | 00:13.003 | 00:17.610 | 4.607 s | Would you still want that gift?; reaction hold |

CUE_001 audio window 00:00.500–00:16.210 (15.710 s). Head 0.500 s + cue 15.710 s + gap 1.400 s = picture sequence 17.610 s. SH02 estimate uses 55% word share + 45% equal-shot share, not measured speech. Place actual markers first, then revise shared cut boundaries. Keep head and next cue intact. The cold open is symbolic coverage, not a continuous physical action requiring Dorian to walk from mirror to schoolroom. Use purposeful cuts.

## Tracker rules

- `planned_*`, `actual_audio_*`, `narration_phrase` and `render_mode` come from baseline, preserve for comparison. M = I2V candidate; S = editorial still.
- `marker_target` is a listening target, not an asserted time. `source_audio` names actual WAV/take or master revision; fill when inspected. `measured_phrase_start` is independently observed (may be N/A for purely non-speech picture start).
- Conformed fields are blank until measured/decided. `conformed_in/out` are global picture times, not source clip trim times. Frame index is zero-based, out exclusive. Use actual selected timeline fps, including rational rates if applicable.
- `cut_reason` records why visual changes, `approved_by` records producer sign-off; `notes` records handle/revision/uncertainty. Use PENDING CONFORM, CONFORMED — REVIEW, APPROVED, or REOPENED. Never infer approval from file existence.
- Source trims, QC, failed takes and LCF stay in existing render log/actual state ledger. This tracker does not replace them.

## Gate check

- [ ] Listen to the master or selected cue at its locked offset and record the phrase onsets heard.
- [ ] Frame rate fixed and global picture boundaries shared; no gaps/overlap.
- [ ] Semantic cuts and continuity reviewed with audio; not merely word-count estimates.
- [ ] Durations feasible for chosen generator or POST STILL; handles considered.
- [ ] Producer approves conform for the scene; final post conform rechecked.

REV_007 source inspection verified the local master and all 28 cue payloads. Semantic listening, actual timeline fps and picture review are pending. Do not regenerate VO or reopen software development.
