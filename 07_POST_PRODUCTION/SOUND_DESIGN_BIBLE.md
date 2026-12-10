# RR_DG001 — SOUND DESIGN BIBLE V1.1

10 December 2026 | RRCH V1.1 | Production Pack V0.4 supplement | Task RR_DG001_REV_004 baseline / RR_DG001_REV_005 library update

**Status:** Producer authorized preparation of this episode-specific sound plan. Creative cues, candidate audio, licenses, mix and final release remain pending review. This document is not an approval of a soundtrack, a new handbook version or a change to narration/picture locks.

## 1. Authority and purpose

Read [AGENTS](../AGENTS.md), [RRCH V1.1 §10](../00_HANDBOOK/RecapsReads_Production_Handbook_V1.1.md), [Style and Look Bible](../03_VISUAL_BIBLE/STYLE_AND_LOOK_BIBLE.md), [scene summary](../04_STORYBOARD_SHOTLIST/SCENE_SUMMARY.csv), [cue sheet](../02_EDITORIAL/NARRATION_CUE_SHEET.csv), [conform SOP](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM_SOP.md), [conform tracker](../04_STORYBOARD_SHOTLIST/AUDIO_TO_SHOT_CONFORM.csv), [edit timeline](EDIT_TIMELINE.md), and [rights ledger](../01_RESEARCH_RIGHTS/SOURCE_RIGHTS_LEDGER.csv). Original sound-plan baseline inspected on main commit `31a0e663c6422563ec70ef959cbe1906ec4bf9c6`; library revision checked against main `6c002a16e5a538a5118229109c94aeac42e9dac9`.

Narration tells the story; visuals reveal the world; music reveals emotion; silence gives it meaning. Gothic psychological tragedy, aristocratic elegance and cumulative moral decay. Music supports the narrator, never competes with him. Preserve selected RR-N01 Sadaltager VO, cue offsets, script, RR-S01 style and shot order. Mute every native I2V audio track in edit; if the image visibly contains unwanted speech, apply existing visual QC, not merely mute. No synthetic character dialogue. Use restrained non-graphic sound design; no sensational stingers, graphic reenactment sounds or literal screams for the ending. Do not add sounds for actions not present in footage.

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

## 6. Pilot SC01 — practical first test

CUE_001 source window 00:00.500–00:16.210 (15.710 s). Picture 00:00.000–00:17.610; head 0.500 s, gap to SC02 1.400 s. Planned slots are not measured phrase boundaries. A single coherent music passage should bridge all four shots; no new track every cut. Use rough animatic/approved footage and actual VO. Do not assume exact dynamics or timestamps from this table.

| Shot | Planned window | Sound direction |
|---|---|---|
| SH01 | 00:00.000–00:06.348 | AM01 quiet residence; M01 soft isolated piano/cello onset during head or after VO begins, choose by listening. No smile cue, no invented contact. |
| SH02 | 00:06.348–00:09.315 | Maintain motif; subtle lower-string or tonal darkening, optional AM04 bridge. Stationary door: no latch/opening sound. |
| SH03 | 00:09.315–00:13.003 | Thin melody, let sustained cello/AM04 carry reveal. Still painting: no sound of morphing. |
| SH04 | 00:13.003–00:17.610 | Return residence room tone if helpful; reduce score around question; hold atmosphere through gap, then bridge SC02. |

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

## 8. Asset clearance and workflow

1. Choose a service/library or original recording; obtain asset-specific rights for intended YouTube commercial use, synchronization/editing and distribution territories as applicable. AI provider/plan and terms must be checked at creation, not assumed. Verify attribution and Content ID restrictions, claim handling and any restrictions on reuse/looping. A public-domain composition does not automatically clear a modern recording.
2. Record source URL, creator/provider, track ID/version, license evidence location, acquisition date, rights notes and actual filename in [AUDIO_ASSET_REGISTRY.csv](AUDIO_ASSET_REGISTRY.csv). Keep actual files and evidence local/approved storage; do not commit media, private credentials or sensitive account details. Candidate IDs in this registry are not licenses.
3. A02 in rights ledger remains PENDING until evidence is verified and recorded via a separate authorized revision. Do not claim monetization or distribution clearance from this plan. If evidence is missing or contradictory, replace asset or block release of that mix.
4. Review candidate solo for quality and artifacts, then under VO. Append a unique candidate ID/version with clear parent mood or family; keep concept rows separate and unchanged. Update cue references/notes only after actual selection and review. Never erase rejected candidate history. Producer sign-off and rights verification are distinct.
5. Treat `music_mood_options` as planning guidance only. Fill cue-map actual music/ambience/foley IDs and actual global timeline interval only after real editorial review; cue-map one row per cue is a summary, detailed overlapping clips/fades/automation belong in editor timeline or linked local edit log. Record measured mix results only from actual meter/readings. Reopen changed boundaries, keep master unchanged.

## 9. G7 sound QC and release check

- [ ] VO intact, no duplicate speech or unwanted native audio; cue offsets unchanged.
- [ ] Every selected audio asset exists and has traceable licensing evidence; A02 cleared only with verified evidence, not file existence.
- [ ] Music emotionally coherent; no excessive stings, generic horror, or new track at every cut; silence intentional.
- [ ] Ambience fits actual setting and bridges are motivated; foley only at justified events.
- [ ] Speech remains intelligible on phone/headphones; no pumping, clipping, distracting loops or abrupt cutoffs.
- [ ] Representative VO loudness and complete mix true peak checked where meter available; record actual settings and results; export rechecked.
- [ ] SC01 pilot approved before broad application; full film review and producer approval documented; all release rights checks remain required.

Limitations: no music/ambience candidates selected or generated, no license verified, no waveform/footage/mix inspected for this revision. Full master WAV remains unavailable for independent inspection. All sound choices and timing directions are proposals for operator review, not actual placement or measured QC. Library update adds prompt bank, mood guidance and concept rows only. No change to handbook, picture conform, render logs, script, VO or A02 rights status.
