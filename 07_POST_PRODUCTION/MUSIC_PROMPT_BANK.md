# RR_DG001 — Gemini App Music Prompt Bank V1.1

Status: episode-specific library workflow authorized for documentation (RR_DG001_REV_005; editorial update REV_006); mood variants are proposed for producer audition, not approved audio. Based on [SOUND_DESIGN_BIBLE V1.2](SOUND_DESIGN_BIBLE.md), [SOUND_CUE_MAP](SOUND_CUE_MAP.csv) (28 cues) and [AUDIO_ASSET_REGISTRY](AUDIO_ASSET_REGISTRY.csv). Keep parent IDs M01/M02/M03; variant IDs below are proposed. No new timing, rights clearance or cue approval.

## Operating rules

Generate three core candidates first (M01-B, M02-B, M03-A); only generate a variant if existing approved material cannot serve the required mood. M01 reprise should reuse the actual opening motif if practical; a fresh prompt does not guarantee the same melody. Music-only, no ambience or foley. Use instrumental music generation in Gemini App if available in the account, choose the actual supported duration, preserve original audio, and audition under locked Sadaltager VO. If the feature is unavailable, stop and report; no API setup, software development or invented capability is required. Download audio separately, not a mixed VO track. Do not generate per shot. No named artist, film score or recognizable tune. Confirm commercial synchronization, editing, reuse and distribution rights, including Content ID restrictions, before release. A02 stays pending until evidence is verified.

## Editorial flexibility — use actual Gemini App duration

Producer reports approximately one minute or longer per generation on the current account. Do not request a forced 30-second SC01 track. Use the available duration and original format; source duration is independent of the timeline excerpt. The eight prompts below contain edit-friendly wording. Audition the whole result, choose a stable or musically complete passage, and trim/fade in the editor. See [MUSIC_SPOTTING_PLAN.csv](MUSIC_SPOTTING_PLAN.csv) and Bible §5.1–5.2. Never assume a fixed source timestamp, repeat a track blindly or regenerate per scene. The reviewed producer mixing guide suggests 70–90 BPM for reflective narration; audition as an optional choice, not a mandatory tempo or a reason to change the VO. Reject vocal/overdense candidates. Prefer quieter passages to heavy processing. A new prompt does not reproduce an existing melody. Music-only, not a combined narration/ambience/foley mix. Reuse rights must be verified.

## M01-A — Elegant Beauty

Cues: CUE_002–004 (SC02–SC03). Optional if M01-B is too dark.

```text
Original instrumental neo-classical chamber underscore for a refined Victorian literary drama. Soft felt piano and warm solo cello, delicate sparse melodic phrases, gentle consonant harmonies with a hint of unresolved tension. Elegant, luminous, intimate and quietly alluring. Slow unhurried phrasing, natural acoustic reverb and restrained dynamics. Spacious music bed for spoken narration, with clean editable passages and a gentle ending. Instrumental only; no vocals, percussion, sound effects or fanfare. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M01-B — Mysterious Contemplation

Cues: CUE_001, CUE_005–006 (SC01, SC03). First core candidate; one continuous passage for SC01.

```text
Original instrumental Victorian gothic psychological drama underscore. Sparse felt piano notes and a warm sustained cello, a delicate recurring motif with gently unresolved harmony. Quiet beauty with a subtle hidden unease, introspective and sophisticated. Let the harmony gradually darken without increasing loudness, then settle into a restrained contemplative hold. Slow pacing, ample space for literary narration, clean editable passages. No vocals, percussion, sound effects, sudden stingers or dramatic climax. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M01-C — Philosophical Reflection

Cues: CUE_026–028 (SC10); first try an edited reprise of actual M01-B or M01-A.

```text
Original instrumental intimate neo-classical chamber underscore. Soft felt piano, warm lyrical cello and spacious gentle harmony. Thoughtful, lucid and quietly reflective, with a trace of melancholy but less tension than a gothic opening. Begin with sparse reflective notes, then develop into a gentle emotional swell through harmonic and instrumental expression without becoming loud or triumphant. Preserve generous room for philosophical narration, a final question and spoken closing invitation. End with restrained harmonic resolution and soft natural decay. No vocals, percussion, triumphant climax or promotional jingle. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M02-A — Tender Romance

Cues: CUE_007–008, CUE_021 (SC04, SC08); use only tender sections; transition as the narrative changes.

```text
Original instrumental Victorian chamber underscore with soft felt piano, delicate cello and restrained viola. Tender romantic warmth, fragile hope and emotional vulnerability, with a subtle unresolved undertone. Slow lyrical phrases, understated dynamics, natural intimate acoustics and ample breathing room for narration. No vocals, percussion, theatrical crescendos, sentimental excess or sound effects. Clean gentle ending. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M02-B — Melancholy & Loss

Cues: CUE_008–010 (SC04). Reduce or remove score for sad news and analysis; first core candidate for M02.

```text
Original instrumental intimate chamber underscore for a Victorian psychological tragedy. Fragile solo cello, gentle viola and occasional isolated felt piano notes. Restrained sorrow, emotional distance and quiet regret, compassionate rather than melodramatic. Sparse unresolved harmonies, soft dynamics, long pauses and natural acoustic texture, leaving narration fully exposed. No vocals, percussion, dramatic impacts, theatrical climax or sound effects. Subdued ending. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M03-A — Hidden Secrets

Cues: CUE_011–014, CUE_022–023 (SC05, SC08). First core candidate for M03.

```text
Original instrumental gothic psychological chamber underscore. Low sustained cello and viola, sparse felt piano and gently dissonant unresolved harmony. Refined surface elegance concealing secrecy, decadence and accumulating moral unease. Slow, restrained, intimate and acoustically natural, with minimal melodic activity and long spaces for spoken narration. No vocals, percussion, horror stingers, sound effects or loud climax. Clean quiet ending. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M03-B — Psychological Dread

Cues: CUE_015–020 (SC06–SC07). Optional if M03-A cannot serve; near silence around harm and aftermath, reduce on analysis.

```text
Original instrumental restrained gothic psychological tension underscore. Low bowed cello and viola textures, subtle sustained dissonance, almost no melody. Cold, enclosed, uneasy and psychologically intimate. Build tension through harmonic ambiguity and silence, never increased loudness or rhythmic urgency. Slow evolving texture, gentle dynamics and ample room for narration. No vocals, percussion, screams, sound effects, horror stingers or trailer impacts. Recede quietly. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## M03-C — Dark Reckoning

Cues: CUE_024–025 (SC09). Optional; prefer fading existing M03 material into room tone and silence.

```text
Original instrumental minimalist chamber underscore for the moral aftermath of a Victorian gothic tragedy. Sparse low cello and viola, a few isolated soft piano tones, unresolved harmony and gradually thinning texture. Solemn, dignified, restrained and contemplative, with tension receding toward silence. Avoid spectacle; leave generous space for spoken narration and the restored portrait reveal. No vocals, percussion, screams, impacts, horror stingers, sound effects or triumphant resolution. Quiet fade-friendly ending. Use the available generation duration. Establish the motif early, keep a consistent emotional palette with gentle development, clear musical phrases, quiet sustained passages and natural transition points suitable for editorial trimming, crossfading and reuse. Maintain controlled dynamics and a fade-friendly ending.
```

## Reusable library and naming (proposed, local only)

```text
RECAPSREADS_AUDIO_LIBRARY/
  MUSIC/
    M01_BEAUTY/
    M02_FRACTURE/
    M03_CORRUPTION/
  AMBIENCE/
  FOLEY/
  LICENSES/
```

Example candidate: `RR_DG001_M01-B_MYSTERIOUS_CONTEMPLATION_T01` plus actual extension. Store once, reference from multiple timelines; do not duplicate binaries or overwrite source. Save actual provider/model (if shown), prompt, duration, filename, generation date, license evidence and approval in AUDIO_ASSET_REGISTRY.csv; add actual selected IDs in SOUND_CUE_MAP.csv only after review. Use approved candidate IDs, preserve parent family and rejected history. Library files stay local/approved storage, not GitHub. Reuse across episodes requires applicable rights and artistic fit. No guaranteed copyright clearance. Music can bridge cues, repeat with clean phrase edits, fade or stop; no forced music through every scene. Check transitions and speech clarity in SC01 first.

## Operator workflow — Generate Once, Reuse Intelligently

1. Baca cue dan fungsi naratif; cek kandidat existing di library sebelum membuka Gemini. Kategori mood bukan perintah untuk menghasilkan file baru.
2. Pilih audio yang sudah lolos review dan haknya mencakup penggunaan yang dituju. Untuk pilot, kandidat tanpa clearance final hanya boleh diuji lokal sesuai ketentuan layanan; jangan rilis sebelum verifikasi.
3. Jika tidak cocok, copas satu blok English di atas ke Gemini App. Target durasi mengikuti mode nyata di akun. Untuk SC01 pilih passage sesuai spotting: contoh rencana sekitar 13 detik sampai sebelum pertanyaan, bukan wajib mengisi 17.610 detik. Cari handle dan fade yang natural; titik final berdasarkan audio aktual, bukan memaksa durasi model.
4. Simpan original dengan ID unik, ekstensi asli dan metadata nyata. Untuk file lintas episode, pertahankan ID/nama asal agar tidak duplikat; episode map mereferensikan aset itu. Catat model/plan jika terlihat, versi prompt, full prompt atau referensi blok, tanggal, checksum file bila tersedia, durasi dan bukti hak di registry notes atau sidecar lokal. Jangan merekam kredensial.
5. QC solo lalu di bawah VO (terutama HP dan headphone). Jangan mengisi field aktual sampai kandidat nyata tersedia; append baris kandidat dengan parent mood/family yang benar, status QC dan approval sesuai bukti.
6. Trim pada frasa musik, fade/automation, bridge, atau hening. Catat source IN/OUT terpisah dari global timeline IN/OUT sesuai spotting plan; contoh dalam Bible bukan trim aktual. Jangan loop paksa atau mempercepat VO; jangan mengubah musik hanya karena cut gambar. Untuk reprise SC10 coba kembali audio M01 yang sama terlebih dahulu.
7. Catat actual asset ID dan penempatan di cue map setelah edit review; satu baris cue hanya summary, clip-level timing/automation tetap di editor. A02 tetap PENDING hingga verifikasi hak yang sesuai.

Contoh registry **hipotetis**: `RR_DG001_M01-B_T01` → parent `M01-B` → parent family `M01`. Filename, durasi, provider/model, lisensi dan approval belum diketahui. Jangan memasukkan contoh ini sebagai hasil render. Untuk episode berikutnya, pilih aset berdasarkan mood dan kesesuaian cerita, bukan memaksakan Sonic DNA Dorian Gray pada semua buku.
