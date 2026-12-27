# RecapsReads Production Handbook — CHANGELOG

## 27 Desember 2026 · V4.7

[SC03 R2](../05_PRODUCTION_PROMPTS/PRODUKSI-V47.md) diterima produser sebagai acuan visual. Koreksi figur tambahan SH07, fallback dan pemeriksaan ekspor. Conform dan izin rilis tetap terpisah.

## 27 Desember 2026 · SC03 FIN V4.6

[Uji FIN](../05_PRODUCTION_PROMPTS/SC03/FIN-V46.md) mencatat pertukaran posisi dan variasi cut. Khusus CL003, pasang Basil P02 kiri lalu Dorian P01 kanan. Urutan editorial tetap Dorian lalu Basil. Take A menunggu QC, A2 ditolak karena dissolve. Uji statis melalui test_v43.py dan validate_v43.py. Belum ada persetujuan final.

## 26 Desember 2026 · RR_DG001_REFERENCE_ONLY_MULTISHOT_V45

Kandidat [V4.5](../05_PRODUCTION_PROMPTS/REFERENSI-V45.md) menempatkan identitas pada master dan menetapkan lima pasangan MS bersyarat dengan dua SS cadangan. Kegagalan identitas CL003 lama tetap tercatat. Uji statis melalui validate_v43.py dan test_v43.py. Belum ada render atau persetujuan baru.

## V4.4 kandidat · 26 Desember 2026 · PR #16

Produser mengizinkan revisi desain P07 Hetty Merton. Selaraskan wajah, kepang di bahu kanan dan gaun HET-C01 pada kedua prompt gambar SC08 SH03. Validator membatasi perubahan pada dua berkas P07 ke versi persis yang ditinjau. Di SC03 SH01, pergeseran easel dalam uji lapangan mendasari penegasan posisi, orientasi dan skala relatif terhadap perabot L01 pada kartu dan tutorial. Validasi statis melalui `validate_v43.py` dan `test_v43.py`. QC visual dan persetujuan hasil render masih tertunda.

## V4.4 kandidat · 25 Desember 2026 · RR_DG001_REV_SC03_FIELD_TEST_V4_4

[Uji lapangan](../06_RENDER_QC/SC03-FIELD-20261225.md) menunjukkan drift identitas pada CL003, kegagalan render dan risiko geometri. Perbarui RRCH V1.4 kandidat §07.11, panduan, kartu, [tutorial](../05_PRODUCTION_PROMPTS/SC03/Tutorial-SC03.md), QC Foley dan manifest. [Audit V4.4](../04_STORYBOARD_SHOTLIST/AUDIT_V44.md) menjelaskan hitungan dan validasi statis. Menunggu review produser, verifikasi master, gerak, audio dan conform. RRCH V1.2 tetap aktif.

## V1.4 · 24 Desember 2026 · RR_DG001_REV_I2V_NATIVE_MULTISHOT_V4_3

Kandidat menunggu approval dan merge aktivasi. Produser membuka aturan native cut untuk penyusunan kandidat. Laporan E01–E08 dan koreksi G/MS-A mendasari §07.10, kartu V4.3, manifest, QC dan [audit efisiensi](../04_STORYBOARD_SHOTLIST/AUDIT_V43.md). Validasi statis melalui validate_v43.py. Render, listening conform dan keputusan gate tetap terpisah.

## V1.3 — 23 December 2026 · RR_DG001_PAINTERLY_42

Candidate pending producer approval and merge. SC03 revealed mixed rendering styles and unreliable native cuts. Add §§07.8–07.9, scene routes, 125 operator cards, painterly image and motion guidance and a shared-take pilot. Static review only for revised prompts. Preserve V1.2, all gates, cue times and source approvals.

Review correction: the handoff reports 193 source frames against a 194-frame planned allocation, while the preserved SC03 case study records source ranges [0,59) and [59,194). Flag the discrepancy for source and conform review rather than treating either as a new measurement. Replace the unregistered still identifier with a requirement to verify the actual still and its approval. Static checks only; footage, audio and producer approval remain pending.

## V1.2 — 20 December 2026

**Task:** RR_DG001_REV_HANDBOOK_V1_2 · Image First and production workflow refinement; RR_DG001_REV_HANDBOOK_V1_2_MINOR_FIX · chapter 13 title and activation clarity.
**Status:** V1.2 becomes the authoritative production handbook upon producer approval and merge of PR #13 into `main`. Until both conditions are satisfied, RRCH V1.1 remains authoritative. Following activation, V1.2 governs new production work and future episode development; V1.1 and V1.0 remain preserved as historical archives. Existing episode-specific approved decisions, production locks and historical records remain valid unless explicitly superseded by an authorized revision. No asset, footage, cut, gate or release approval is implied by this revision or its PR.

**Evidence:** producer-reported SC03 production experiment and Experiment G, external I2V Guide V4.0 chapters 41–42, template V4.0 and supplied SC03 notes/mapping. Footage and audio were not independently inspected for this revision. See [case study](CASE_STUDIES/SC03_I2V_V4_VALIDATION.md).

**Change:** Image First and motion-focused I2V; shared-source editorial shots and Frame Relay; emotional and physical continuity, editorial motion, source mapping and frame rounding; VideoExpress checks, failure diagnosis, boundary/scene QC and future shot template. Handbook, AGENTS and README describe activation upon producer approval and merge of PR #13 into `main`; chapter 13 title corrected to V1.0–V1.2. Version numbering remains independent.

**Preserved:** V1.0 and V1.1 archives, RR-S01 core, narration/VO, timing, shot IDs, routing, assets, rights requirements, gates and existing episode records; no mass migration. Future source-mapping tracker and protected episode documentation synchronization require separate authorization.

**Validation:** static scope, archive, section, link, fence and consistency checks including chapter 13 heading and activation wording; no new generation, footage review, listening conform, live platform or rights verification. Producer approval and merge of PR #13 are required for activation and are not implied by this entry.

## V1.1 — 10 December 2026

**Task:** RR_DG001_REV_003 · Workflow Refinement & Visual Narrative Alignment Update.
**Status:** prepared for producer review. V1.1 becomes active only upon producer approval and merge of the activation PR. No gate, cut, master, or footage approval is implied.

| Area | Change | Evidence / status |
|---|---|---|
| §00, §12 | Version authority, GitHub/Codex handoff, approval and safe repo operations | PR #2 merged; PR #3 tutorial in main; governance baseline, not automatic access |
| §02.1, §10.1, §11 | G4.1 Audio-to-Shot Conform, frame grid, timing tracker, rough animatic and final conform | RR_DG001 SOP/tracker installed via PR #2; phrase/cut timing still needs actual review |
| §05.3–05.4 | Visual Narrative Alignment, semantic cuts, meaningful coverage, continuity and audio bridges | Generalized editorial workflow; not an asset approval |
| §06.4 | Opening image responsibility, optional single-reference fallback | Clarifies existing routing and operator practice |
| §07.6, §09.2 | Minimum Effective Prompt, positive observable motion, feasible generator duration/handles, POST STILL | Producer-reported SH01 result; footage and causal explanation not independently verified |
| §08.5, §13 | Episode learning and limitations | Producer reports unwanted smile at end of candidate I2V and preference for previous prompt; no fabricated take/QC or global proof |
| AGENTS.md / README | Version references, historical provenance and G4.1 links | Exact previous repo files checked against Git blob SHA; no other episode file changed |

**Preserved:** original RRCH V1.0 archive byte-for-byte; exact RR-S01 V1.2 core DNA; HCBS and editorial mix; A/B/C routing and D/R deferred; original pilot evidence; audio/export/growth baselines; source/rights requirements. RR_DG001 Pack V0.4, 125 planned shots, 28 cues, 10 scenes, 535.720 s planned span, script/VO/wardrobe/visual decisions and all existing production records stay unchanged. Historical prompt/pack references to V1.0 are not stale instructions to rewrite files.

**Validation limits:** static document/diff, preserved text blocks, baseline hashes and package hashes; no new render, listening alignment, current platform feature or commercial-rights verification. Producer approval and subsequent merge not performed by this package.

## V1.0 — 6 December 2026

Original operational baseline: [archived original](RecapsReads_Production_Handbook_V1.0.md). Style D chosen; workflow and cross-shot validation still in progress. Original status and historical source notes preserved exactly.
