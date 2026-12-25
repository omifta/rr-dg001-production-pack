# RR_DG001 — SOUND DESIGN BIBLE V1.2

11 December 2026 | RRCH V1.1 | Production Pack V0.4 supplement | RR_DG001_REV_004 / REV_005 / REV_006 (music spotting and editorial integration)

**Status:** Producer authorized preparation of this episode-specific sound plan. Creative cues, candidate audio, licenses, mix and final release remain pending review. This document is not an approval of a soundtrack, a new handbook version or a change to narration/picture locks.

## 1. Authority and purpose

Read [AGENTS](../AGENTS.md), [RRCH V1.1 §10](../00_HANDBOOK/RecapsReads_Production_Handbook_V1.1.md), [Style and Look Bible](../03_VISUAL_BIBLE/STYLE_AND_LOOK_BIBLE.md), [scene summary](../04_STORYBOARD_SHOTLIST/SCENE_SUMMARY.csv), [cue sheet](../02_EDITORIAL/NARRATION_CUE_SHEET.csv), [conform SOP](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM_SOP.md), [conform tracker](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM.csv), [edit timeline](EDIT_TIMELINE.md), and [rights ledger](../01_RESEARCH_RIGHTS/SOURCE_RIGHTS_LEDGER.csv). Original sound-plan baseline inspected on main commit `31a0e663c6422563ec70ef959cbe1906ec4bf9c6`; library revision checked against main `6c002a16e5a538a5118229109c94aeac42e9dac9`; REV_006 source snapshot `e8270076e1e62aa96abdf3e4e66c24101cb8007d`.

Narration tells the story; visuals reveal the world; music reveals emotion; silence gives it meaning. Gothic psychological tragedy, aristocratic elegance and cumulative moral decay. Music supports the narrator, never competes with him. Preserve selected RR-N01 Sadaltager VO, cue offsets, script, RR-S01 style and shot order. Mute every native I2V audio track in edit; if the image visibly contains unwanted speech, apply existing visual QC, not merely mute. No synthetic character dialogue. Use restrained non-graphic sound design; no sensational stingers, graphic reenactment sounds or literal screams for the ending. Do not add sounds for actions not present in footage.

### Kandidat V4.4 · Foley dari video

Gunakan Video Only (No Sound) dan biarkan track asli dimute saat edit. Keberadaan audio sendiri tidak menggugurkan visual. Solo berkas mentah untuk memeriksa bunyi kuas, kain, langkah kaki, gesekan perabot atau lingkungan yang sesuai aksi. Tolak dialog, musik tak direncanakan, suara buatan, noise mengganggu dan bunyi yang tidak cocok. Periksa kontak per frame, kewajaran, noise, clipping, kesinambungan antarklip, kejelasan narasi dan mix akhir. Pada SH02 pastikan gesekan berhenti saat kuas berhenti. Suara V02-A baru dilaporkan.

Hanya setelah pemeriksaan hak dan persetujuan produser, ekstrak bagian bersih ke track Foley terpisah. Jangan gandakan dengan efek perpustakaan. Pertahankan kontrol independen VO, ambience dan mix. Catat ID take, rentang, hasil QC, keputusan dan alasan di notes RENDER_LOG sebagai Foley opsional. Bila ragu, biarkan hening.

## 2. Sonic DNA and audio architecture

Intimate, acoustic, late-Victorian-inspired neo-classical chamber palette (not a claim of historical musical authenticity): felt piano, warm cello, restrained viola, sparse sustained low strings. Slow or unmetered phrasing, simple motifs, gentle dynamics, controlled reverb and no busy lead instrument. No vocals, choral lyrics, epic percussion, trailer hits, horror clichés or modern electronic beats. Beauty before corruption; darkness comes from reduced melody, harmonic tension and negative space, not increasingly loud music.

| Track | Role | Rule |
|---|---|---|
| A1 VO_MASTER | Locked narration | One master; source untouched, no cut/stretch/reorder or new silence. Use verified selected cues at global offsets only if master unavailable; avoid duplicating gaps. |
| A2 MUSIC_UNDERSCORE | Emotion / leitmotif | Reuse related motifs across scenes; not a new track per shot. Fade/automate and allow intentional pauses. |
| A3 AMBIENCE | Space / room tone | Quiet, loopable atmosphere matched to actual visible setting or purposeful audio bridge. Fog itself makes no sound. |
| A4 FOLEY | Physical contact / selected detail | Optional, synchronized to actual approved action. No redundant or speculative sound. |

Four logical buses; editor may use more source tracks for crossfades while maintaining these roles. Silence means the absence of score (room tone may remain), not muting the locked VO. Use J/L bridges for music and ambience only, leaving narration timing intact. For analysis passages, reduce arrangement density and allow words to lead.

## 3. Three related music motifs — sourcing/generation brief

IDs are **proposed asset families**, not actual licensed tracks. Select/create only 2–3 cohesive cues initially; seek shared instrumentation and related musical contour. M01 reprise should recall the initial motif rather than simply adding unrelated piano. If the music generator cannot reliably vary an existing motif, use the same approved cue or a carefully edited reprise. Do not imitate named artists, film scores or recognizable copyrighted melodies. Generate/export longer clean material with usable fades or natural loop points if the chosen service permits; audition under VO. Do not assert commercial rights merely because output is AI-generated.

### M01 — The Beauty (elegant, reflective)

```text
Instrumental underscore for an elegant Victorian gothic psychological drama. Intimate neo-classical chamber music with soft felt piano and warm solo cello. A sparse, memorable, gently unresolved motif, refined aristocratic atmosphere, subtle melancholy beneath youthful beauty. Spacious phrasing, controlled low dynamics, slow unhurried pacing, delicate natural room reverb. Leave space for spoken literary narration; no dense lead melody. No vocals, percussion, epic climax or sudden stingers. Clean, restrained ending.
```

### M02 — The Fracture (melancholy, fragile)

```text
Instrumental intimate chamber underscore for a Victorian psychological tragedy, sharing the restrained acoustic palette of the main felt-piano and cello motif. Fragile solo cello, gentle viola textures and occasional soft piano notes. Quiet sorrow, emotional vulnerability and unresolved harmony, sparse phrases and delicate natural acoustics. Leave generous space for spoken narration. No vocals, percussion, theatrical crescendos or dramatic impacts. Clean understated ending.
```

### M03 — The Corruption (concealed dread)

```text
Instrumental gothic psychological tension underscore for a refined Victorian literary tragedy. Low sustained cello and viola textures, restrained bowed strings, sparse mildly dissonant harmony and long spaces between musical events. Gradual moral decay and concealed dread, intimate acoustic character, controlled low dynamic intensity. Minimal melodic activity, designed to sit beneath spoken narration. No vocals, jumpscare stingers, horror clichés, trailer percussion, sudden impacts or epic escalation. Quiet clean ending.
```

## 3.1 Reusable Music Library — Generate Once, Reuse Intelligently

[MUSIC_PROMPT_BANK.md](MUSIC_PROMPT_BANK.md) supplies eight copy-ready English mood prompts for Gemini App. M01/M02/M03 remain parent families and the original three prompts remain available. Mood IDs are catalog concepts, not generated tracks, licenses or approved cue assignments. `music_mood_options` in [SOUND_CUE_MAP.csv](SOUND_CUE_MAP.csv) is an advisory column; a semicolon denotes alternatives or successive moods, never a requirement to generate or layer all of them. The original family options and planned cue windows remain authoritative for the existing plan.

| Mood ID | Parent | Narrative function | Generation priority |
|---|---|---|---|
| M01-A | M01 | Elegant Beauty | Optional; if M01-B is too dark |
| M01-B | M01 | Mysterious Contemplation | Core; SC01 first |
| M01-C | M01 | Philosophical Reflection | Optional; first try actual M01 reprise |
| M02-A | M02 | Tender Romance | Optional; use only if an existing tender passage is inadequate |
| M02-B | M02 | Melancholy & Loss | Core |
| M03-A | M03 | Hidden Secrets | Core |
| M03-B | M03 | Psychological Dread | Optional; first try M03-A |
| M03-C | M03 | Dark Reckoning | Optional; first try M03 fading to silence |

Operator sequence: identify the cue's emotional function; search existing music; audition usable passages under the locked VO; trim/fade/automate or use silence; generate a new candidate only if there is a material mood/quality gap. Start M01-B with SC01 and review; then M02-B and M03-A if needed. Use Gemini App music generation if the feature is available in the actual account. No fixed model, duration, output format, API or commercial entitlement is assumed. Music-only, no narration/ambience/foley. Check original audio quality and permitted use before adoption. A fresh prompt does not reproduce the actual melody; SC10 should first reuse the selected opening motif (even if the preferred mood label is M01-C).

Keep shared audio binaries in a local/approved `RECAPSREADS_AUDIO_LIBRARY/` outside the episode repo (MUSIC/M01_BEAUTY, M02_FRACTURE, M03_CORRUPTION; AMBIENCE; FOLEY; LICENSES). Preserve originals, unique asset IDs and backup; reference the same audio from multiple timelines without copying or overwriting. Keep episode metadata in the existing registry. Parent → mood → actual candidate is a catalog relationship: e.g. M01 → M01-B → `RR_DG001_M01-B_T01` (example only). The eight mood rows are `NOT SELECTED`, with no actual filename, measured duration, provider or approval. Actual candidate rows are appended only when a file exists; their `parent_family` can point to a mood ID or directly to an existing family, with lineage traceable. Record actual provider/model/plan if displayed, prompt version/block or exact prompt reference, date, unique filename, actual duration/format and evidence in existing registry fields/notes or a referenced local sidecar. Reuse across episodes requires fit and permission for commercial synchronization/editing, reuse and distribution; no AI output is presumed copyright-free. No audio binaries, secrets or account details committed. See §8 for rights and review.

## 4. Ambience and foley palette

| ID | Asset concept | Intended use / constraint |
|---|---|---|
| AM01 | Quiet refined Victorian interior | L02/L05 salon/residence; no obvious clock unless supported or deliberately approved as offscreen ambience. |
| AM02 | Warm quiet artist studio | L01; soft room air, distant outdoor hush; no invented brush sounds. |
| AM03 | Old theatre interior | L03; soft large-room air; no intelligible crowd voices, performance dialogue or copyrighted stage music. |
| AM04 | Still enclosed schoolroom | L04; dry subdued room tone, no ghosts, footsteps or door action implied. |
| AM05 | Foggy London night atmosphere | L06; muted distant street air, no modern traffic, no fictional sound of fog itself. |
| AM06 | Quiet country estate/countryside | L08/L09; soft outdoor air or separate quiet interior variant as visible, no London street bed in country setting. |
| F01 | Fabric/paper contact | Optional if approved image/motion shows actual contact and sound helps. |
| F02 | Key/door/wood contact | Optional only with actual contact/movement; SC01_SH02 is stationary, no opening/lock click. |
| F03 | Footsteps | Optional only for visible or narratively justified approved offscreen movement; avoid generic loops over static shots. |

**English ambience brief template (not a generator-specific control):** `Quiet, seamless-feeling natural room tone of [describe the actual approved space], subtle air and spatial depth, steady low dynamics, no intelligible voices, no music, no conspicuous events, no modern sounds, clean beginning and ending.` Replace bracketed text with actual location before using. Candidate length and format depend on available service. Source or generate individual foley only after footage QC. No foley required in SC01 by default.

## 5. Phase direction and timing

All times are global planned picture ranges from SCENE_SUMMARY.csv, not music edit points or measured phrase timings. [SOUND_CUE_MAP.csv](SOUND_CUE_MAP.csv) has one planning row per actual narration cue; music/ambience may cross cue or scene boundaries. `planned_window_in/out` are coverage/ownership windows, not playback instructions. Multiple IDs separated by semicolons are alternatives or successive textures, not a requirement to layer them. Use the approved visual conform and actual VO listening before assigning asset instances and final timeline times.

| Phase / scene | Planned picture range | Sound intention |
|---|---|---|
| A SC01 | 00:00.000–00:17.610 | M01 sparse; briefly darken texture toward portrait; let question breathe. |
| A SC02 | 00:17.610–00:40.140 | M01 understated introduction; no fanfare. |
| A SC03 | 00:40.140–01:39.230 | M01 warm studio palette; subtle harmonic tension at wish; reduced bed on interpretation. |
| B SC04 | 01:39.230–02:56.020 | M02 tender to fractured; theatre/residence ambience as visible; near silence at first alteration and sad news. |
| C SC05 | 02:56.020–04:16.960 | M03 sparse, increasingly uneasy; contrast luxury and hidden room without increasing volume. |
| D SC06 | 04:16.960–05:26.670 | M03 minimal, recede at offscreen harm; no impact/weapon/graphic sound; quiet for responsibility analysis. |
| D SC07 | 05:26.670–06:24.740 | M03 colder; London atmosphere distinct from country estate. No sensational accident sound. |
| E SC08 | 06:24.740–07:15.970 | M02 briefly softer in countryside; return M03 at hypocrisy; analysis breathes. |
| F SC09 | 07:15.970–08:00.150 | M03 recedes toward restrained room tone; avoid literal reenactment, scream or loud sting. |
| F SC10 | 08:00.150–08:55.720 | Return M01 motif more open/contemplative; reduce under key question and CTA; clean fade through final 1.500 s tail. |

## 5.1 Music spotting — music on meaning, silence with purpose

[MUSIC_SPOTTING_PLAN.csv](MUSIC_SPOTTING_PLAN.csv) is an advisory score map with grouped semantic windows covering the 535.720 s planned picture. It does not change cue or shot timing. `SOUND_CUE_MAP.csv` remains one row per narration cue; its new spotting IDs and intent link to this plan. Windows are coverage proposals; the score may start late, finish early, bridge or be omitted. `NO_SCORE` means no music, not removal of the locked VO or necessary ambience. `OPTIONAL_SCORE` means audition and omit if unnecessary. `SCORE_CANDIDATE` means try an existing eligible track first, not a requirement to generate or play it throughout. Mood alternatives are not a layering instruction.

Operator: lock VO, read cue text, listen and mark actual spoken anchors, then choose score IN, OUT and dynamic beats around those anchors. A window boundary is not a measured word onset. Use actual listening and conform to choose edit boundaries; do not insert gaps or move VO. When two blocks share the same asset, one continuous source clip may serve both. A change of shot/scene does not force a new music clip. A long cue may contain several transitions, or no score at all. Keep detailed overlapping clips, fades and gain keyframes in the editor or a local edit log. If one spotting row needs multiple clips, log each separately with its source and global timeline intervals; do not enter misleading single intervals or overwrite plans.

| Narrative beat | Music action |
|---|---|
| Establish warmth / beauty / romance | Gentle entry; light consonant passage, never automatically upbeat at every smiling face. |
| Hidden threat / dread | Thin melody, lower sustained strings, mild dissonance, gentle build in texture; avoid generic horror stings and volume escalation. |
| Loss / human consequence | Compassionate restrained passage or no score; no sensational reenactment. |
| Reveal / moral analysis | Fade or stop before the key line; let VO and optional room tone carry it. |
| Final reflection | Reprise actual opening motif; gentle emotional development; duck under question and CTA; resolve with clean decay. |

Choose music for the intended audience emotion, not just literal action; contrast can be intentional if it supports the story. Do not score every shot, add music over every pause or manufacture tension where the narration needs clarity. No fixed percentage of score coverage. For Dorian Gray prioritize restrained psychological tension over jump scares or cheerful/epic scoring. No additional paid service or music generation is needed if library footage/score or narration-only works; all soundtrack assets still require applicable rights.

### 5.2 Source duration versus timeline duration — Gemini App editorial workflow

The producer reports current Gemini App output is around one minute or longer; this is account experience, not a universal platform minimum. Use the actual available generation duration and original file format; previously discussed 30 s pilot suggestion is not a generation requirement, not an edit duration. A 60 s source is reusable raw material, not a 60 s mandatory scene. Keep original untouched in shared local library, ID and source metadata; edit non-destructively. No API or software project required.

1. Audition whole track solo and label clean musical phrases (opening motif, quiet sustain, darker variation, natural ending) using actual source timecodes. Listen under the intended locked cue. Identify a usable start/end at a phrase or stable sustained texture; choose a musical downbeat when appropriate, do not force every cut to a beat.
2. Mark desired global timeline entry/exit by listening to VO. Choose source IN/OUT with sufficient usable length including fades. Distinguish source timestamps from global timeline timestamps. At normal playback, source duration equals clip duration before overlaps; retain source handles when available. Trim using source handles, split or slip-edit; do not stretch VO or speed up music to fit. Avoid chopping an attack, sustained reverb tail or harmonic phrase abruptly; fade or select another passage.
3. If a passage is too short, use a clean musically compatible phrase edit/loop with auditioned seam and crossfade only if rights permit; otherwise choose another existing track, leave room tone/no score or generate only for a real gap. Never force endless looping or new music per scene. Compare neighboring tracks for harmony/tempo and avoid overlapping incompatible tonal material. A clean fade to silence can be better than a crossfade.
4. Store selected candidate ID and actual source IN/OUT, global timeline IN/OUT, fade durations and edit-log reference after review. `actual_*` remain blank until measured; a no-score window uses no asset/source range, but may have actual reviewed timeline bounds and approval. Multiple clips/automation use detailed local log; one planning row is not a substitute for an editor timeline. Preserve planned columns and re-review changed boundaries. Keep rights status separate from editorial approval.

**SC01 hypothetical edit only:** 60 s source, auditioned 00:08–00:21 passage (13 s), placed at global 00:00–00:13.000 at normal speed, e.g. 0.5 s fade-in and 1.0 s fade-out within the clip. The planned question boundary 00:13.003 is not an actual spoken onset; adjust fade/position after listening. The remaining picture to 00:17.610 may carry VO/room tone alone. The 8–21 s source choice is invented solely to illustrate mechanics; never use it as an actual instruction before audition. No verified source file, waveform or usable interval for this example.

## 6. Pilot SC01 — practical first test

CUE_001 source window 00:00.500–00:16.210 (15.710 s). Picture 00:00.000–00:17.610; head 0.500 s, gap to SC02 1.400 s. Planned slots are not measured phrase boundaries. A single coherent music passage should bridge all four shots; no new track every cut. Use rough animatic/approved footage and actual VO. Do not assume exact dynamics or timestamps from this table.

| Shot | Planned window | Sound direction |
|---|---|---|
| SH01 | 00:00.000–00:06.348 | AM01 quiet residence; M01 soft isolated piano/cello onset during head or after VO begins, choose by listening. No smile cue, no invented contact. |
| SH02 | 00:06.348–00:09.315 | Maintain motif; subtle lower-string or tonal darkening, optional AM04 bridge. Stationary door: no latch/opening sound. |
| SH03 | 00:09.315–00:13.003 | Thin melody, let sustained cello/AM04 carry reveal. Still painting: no sound of morphing. |
| SH04 | 00:13.003–00:17.610 | Prefer score-free question; optional residence room tone. Fade before actual question onset, then re-enter/bridge SC02 only if natural. |

A/B listen: VO alone; VO + M01; VO + M01 and ambience. Select least intrusive option that deepens the story. Listen to normal-speed playback on headphones and phone speaker at matched playback volume. If underlay makes even one word harder to understand, reduce/reshape or remove it. Document producer review before expanding to other scenes.

## 7. Mixing — suggested starting points, not final locks

RRCH V1.1 §10 internal baseline: representative narration/dialogue about **-16 LUFS** where metering available; final **true peak ≤ -1 dBTP**. These are internal recommendations, not YouTube requirements. Preserve VO file and timing; if gain staging is needed, use non-destructive editor/bus controls, document adjustments and never overwrite source. Do not set a mandatory full-program integrated loudness target based solely on VO baseline.

| Control | Starting experiment | How to use |
|---|---|---|
| Music relative to VO | 18–24 dB lower | Compare representative levels over the same voiced interval using the same measurement method (e.g. RMS or short-term loudness where meaningful), then audition. Not a fixed track fader or absolute LUFS target. |
| Ambience relative to VO | 24–30 dB lower | Same comparison; may be inaudible or too strong depending on source. Adjust by ear. |
| Foley | As needed | Start quiet; no universal target. Match perspective/contact and speech clarity. |
| Optional ducking | 3–6 dB additional reduction | Only if needed; don't double-attenuate blindly. Automation often more natural; avoid audible pumping. |
| Audio crossfade | 0.3–1.0 s trial | Adjust to musical phrase, loop and room perspective. Not required at every visual cut. |
| Optional EQ | Gentle broad reduction in competing range | Only if masking is heard; try level and arrangement first. 1–4 kHz is a candidate speech-clarity region, not a compulsory notch. Avoid excessive low-end or harshness too. |

A fader at -20 dB is NOT proof of a 20 dB relative difference. LUFS and dBTP measure different properties; use true-peak meter on complete exported mix if available. Avoid clipping, over-compression, muddy bass and abrupt cutoffs. Check mono/phone audibility and stereo headphones; don't sacrifice narration to make music audible. Do not add arbitrary EQ/processing to the locked source VO. Leave no unsupported numeric measurements in tracker.

## 7.1 Practical narration/music balance — operator mixing pass (REV_006)

Source review completed 11 December 2026 (REV_006 R2): producer-supplied *Modul Latihan Pemula: Panduan Alur Kerja Menyeimbangkan Vokal dan Musik Latar Video Pertama Anda*, Modules 1–6, read via Google Docs (modified 11 December 2026; private source link retained in production conversation). The following is a RecapsReads adaptation, not a verbatim reproduction or approval of every number. RRCH V1.1 §10 remains authoritative. The module's BBC and Mayer & Moreno attributions were not independently verified; use the practical listening tests without claiming their provenance or a retention guarantee.

### 7.1.1 Source-to-production decisions

| Source module | RecapsReads application |
|---|---|
| 1 — Speech clarity, flat mix, frequency collision, inconsistent narration | Choose instrumental, sparse arrangement; listen to cue-level VO variation before music; silence for analytical beats when it helps. The module suggests 70–90 BPM for reflective narration (~140 WPM); optional trial only, not a tempo lock or required synchronization. Unmetered chamber score remains valid. Reject unwanted vocals rather than buying a vocal remover. |
| 2 — Voice-first levels | Module's track peak examples: VO -12 to -6 dBFS; score under VO -25 to -18 dBFS; score alone -14 to -10 dBFS; SFX -18 to -12 dBFS. These are illustrative peak-meter readings, not fader settings, LUFS values or universal requirements. Peak differences do not prove speech-to-music average separation; no mandatory SFX-over-score hierarchy. Preserve internal VO loudness guidance. |
| 3 — EQ carve | If lowering level or choosing a sparse passage is insufficient, audition a broad bell cut on the music in the 800 Hz–3 kHz region (start 1–3 dB, optionally 3–6 dB if masking remains). Choose center and Q by listening, not a fixed cut across the whole band. Module's VO HPF 80–100 Hz and presence lift 2–3 dB at 3–5 kHz are diagnostic options only, not default processing for locked Sadaltager. If genuine rumble or presence issue exists, request producer review for reversible bus processing; avoid thinning the voice or worsening sibilance. Never overwrite source. |
| 4 — Auto-ducking/manual keyframes | Module proposes 12–18 dB duck from exposed score and 3–8 dB compressor reduction, attack 100–250 ms, release 400–800 ms, hold 200–400 ms, manual recovery ~0.5 s. Use only as adjustable trials with distinct gain reference points. Manual automation first, optional sidechain if editor supports it. |
| 5 — Device testing/loudness | Low-volume phone speaker primary; laptop, headphone and mono checks. Module lists -14 LUFS integrated for YouTube; optional comparison reference, not mandatory upload target. True peak ceiling -1 dBTP stays internal; do not crush dynamics to chase loudness. |
| 6 — Six-step checklist | Use the short operator checklist in §7.1.3; no claim that a full film QC takes two minutes. |

The module refers to WCAG 1.4.7's 20 dB separation. Official [W3C Understanding SC 1.4.7](https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html) scopes that Level AAA criterion to qualifying prerecorded audio-only content. Adopt ~20 dB below VO as an accessibility-minded experiment for this video, not a universal YouTube or legal requirement. A 20 dB level difference means a 10:1 amplitude ratio; perceived loudness varies. Do not treat the module's peak ranges as proof of a fixed 12–18 dB difference.

### 7.1.2 Operator mixing pass

1. **VO first:** solo A1, check actual master integrity and speech clarity. Keep original source/selected takes and timing untouched. Establish a comfortable listening level; measure representative voiced material where available (internal target about -16 LUFS, not a mandatory master normalization or platform rule). Only non-destructive track/bus gain if needed and documented; no automatic reprocessing of locked VO.
2. **Music second:** solo A2 for artifacts and natural dynamics. Start with low fader, bring music up until emotional intent is perceptible, then back down if any syllable is less clear. Compare same voiced interval using same representative measure; trial music 18–24 dB below VO (start around 20 dB), not an absolute fader value or mandatory loudness ratio. For example, if measured comparable VO RMS is -20 dBFS and music RMS -14 dBFS, music gain of -26 dB yields about -40 dBFS RMS (20 dB below VO); this is arithmetic illustration only, not a prescribed setting. Gain alone is not proof of intelligibility.
3. **Automation before compression:** add keyframes around semantic beats: fade in when needed, hold under speech, reduce 3–6 dB as an optional trial for dense lines, then recover gently only where it helps. Avoid following every syllable or pumping between words. Example automation transition 0.3–1 s, adapt to actual narration and music phrase. If available, sidechain compressor on MUSIC bus keyed by VO is optional (not on locked VO). Trial attack 150 ms, release 600 ms, hold 300 ms if supported; set threshold/ratio to achieve only needed gain reduction (start 3–6 dB; compare module's 3–8 dB). Adjust to avoid clipping first words or audible pumping. Manual keyframes can anticipate actual speech onset by ~0.15 s and recover over ~0.5 s after a meaningful gap; do not lift between every short pause. A 12–18 dB duck is an alternative from an intentionally louder exposed music passage, not an extra mandatory reduction on an already quiet bed. If exposed score and desired speech bed differ by 12 dB, use a 12 dB change only when justified. Do not stack these with other ducking blindly. Use manual keyframes if editor lacks sidechain. Do not assume a tool/plugin or buy one.
4. **Frequency masking:** lower music or use sparser section first. If still masked, audition gentle broad EQ cut on music only (candidate 800 Hz–3 kHz within broader speech-clarity range, e.g. 1–3 dB reduction first, up to 3–6 dB only if needed). Adjust actual frequency/Q to observed masking; do not apply a fixed notch to every track. Avoid low-mid muddiness and excessive bass. No unnecessary VO EQ/compression.
5. **Ambience and foley last:** optional; start 24–30 dB below representative VO for room tone if helpful, adjust by listening; foley tied to visible/approved context. Remove rather than stack distracting audio. No native I2V audio. Keep separate buses so silence means score off only.
6. **Ending dynamics (SC10):** prefer actual M01 opening asset or compatible existing passage. Develop subtly on CUE_026–027 through musical texture, then duck on actual final question and CTA in CUE_028. A small post-word lift is optional only if clear and within existing tail (VO ends 00:08:54.220, picture ends 00:08:55.720). Use gain automation and natural phrase resolution; fade completely by locked endpoint. 1.500 s tail is short; if lift sounds abrupt, use simple fade instead. Never extend film, overpower speech or add a promotional jingle. Alternative M01-C in prompt bank only if reprise cannot work.
7. **QC:** compare VO alone, VO + music, full mix at matched playback loudness. Headphone, low-volume phone speaker (primary), laptop speaker and mono check; optionally compare an additional 4 dB reduction to MUSIC only, level-matched playback, keeping the quieter version if speech improves without losing emotion. Mute VO to hear whether the bed feels subordinate, but this is a sanity check, not proof of good mixing; every word understandable, no pumping, loop seam, hard cutoff or clipping. Check true peak of complete export (internal maximum -1 dBTP where meter available); reduce non-destructive bus/master gain as needed without altering source/timing. Record actual meter/method, settings, source/timeline intervals and results. No measured QC or rights approval inferred. If music cannot be made intelligible and effective, omit it.

### 7.1.3 Six-step operator checklist (adapted from source Module 6)

- [ ] Solo VO; inspect cue variation, use non-destructive gain only if needed, document settings. Check representative loudness and peak separately.
- [ ] Select sparse instrumental passage, set base level relative to actual VO; avoid fixed fader assumptions. Optional 70–90 BPM audition, never time-stretch VO.
- [ ] Place score using spotting plan, manual keyframes or optional sidechain; duck only as needed, no-score sections and meaningful recovery; verify first/last words.
- [ ] If masking persists, audition music-only EQ carve and compare bypass at similar loudness; no default VO HPF/presence boost. Keep changes reversible.
- [ ] Compare VO-only / full mix; phone at low volume, laptop, headphone, mono; optionally test music -4 dB vs current and inspect quiet passages. Listen for pumping, masking, fades and seams.
- [ ] Export/recheck whole-program integrated LUFS and true peak (internal ceiling -1 dBTP where available); record actual values, gain automation, devices and producer approval in existing logs. -14 LUFS is optional reference only. Do not adjust locked timing or add a tail. Rights A02 separate.

## 8. Asset clearance and workflow

1. Choose a service/library or original recording; obtain asset-specific rights for intended YouTube commercial use, synchronization/editing and distribution territories as applicable. AI provider/plan and terms must be checked at creation, not assumed. Verify attribution and Content ID restrictions, claim handling and any restrictions on reuse/looping. A public-domain composition does not automatically clear a modern recording.
2. Record source URL, creator/provider, track ID/version, license evidence location, acquisition date, rights notes and actual filename in [AUDIO_ASSET_REGISTRY.csv](AUDIO_ASSET_REGISTRY.csv). Keep actual files and evidence local/approved storage; do not commit media, private credentials or sensitive account details. Candidate IDs in this registry are not licenses.
3. A02 in rights ledger remains PENDING until evidence is verified and recorded via a separate authorized revision. Do not claim monetization or distribution clearance from this plan. If evidence is missing or contradictory, replace asset or block release of that mix.
4. Review candidate solo for quality and artifacts, then under VO. Append a unique candidate ID/version with clear parent mood or family; keep concept rows separate and unchanged. Update cue references/notes only after actual selection and review. Never erase rejected candidate history. Producer sign-off and rights verification are distinct.
5. Treat `music_mood_options` as planning guidance only. Fill cue-map actual music/ambience/foley IDs and actual global timeline interval only after real editorial review; cue-map one row per cue is a summary, detailed overlapping clips/fades/automation belong in editor timeline or linked local edit log. Record measured mix results only from actual meter/readings. Reopen changed boundaries, keep master unchanged.

## 9. G7 sound QC and release check

- [ ] VO intact, no duplicate speech or unwanted native audio; cue offsets unchanged.
- [ ] Every selected audio asset exists and has traceable licensing evidence; A02 cleared only with verified evidence, not file existence.
- [ ] Music emotionally coherent; no excessive stings, generic horror, or new track at every cut; silence intentional. Spotting and clip-level source/timeline IN/OUT, fades and automation reviewed against actual VO; ending fade covers existing tail without extending it.
- [ ] Ambience fits actual setting and bridges are motivated; foley only at justified events.
- [ ] Speech remains intelligible on phone/headphones; no pumping, clipping, distracting loops or abrupt cutoffs.
- [ ] Representative VO loudness and complete mix true peak checked where meter available; record actual settings and results; export rechecked.
- [ ] SC01 pilot approved before broad application; full film review and producer approval documented; all release rights checks remain required.

Limitations: no music/ambience candidates selected or generated, no license verified, no waveform/footage/mix inspected for this revision. Full master WAV remains unavailable for independent inspection. All sound choices and timing directions are proposals for operator review, not actual placement or measured QC. REV_005 adds the reusable library; REV_006 adds advisory spotting, trimming, ending and mixing instructions. R2 incorporates the reviewed producer-supplied six-module mixing guide; its numeric settings are trials and its third-party attributions are not independently verified except W3C scope. No actual placement or settings approved. No change to handbook, picture conform, render logs, script, VO or A02 rights status.
