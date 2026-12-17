# Asset manifest — 2026-12-13

Status is per actual Git path, not conversation history. All source photos were recovered locally in the verified archive; remaining binary import is in progress. See [legacy recovery](LEGACY-RECOVERY.md) and [renderer QA](RENDERER-QA.md).

| Resource | Count | Status |
|---|---:|---|
| Legacy visual page text extracts | 30 | In Git |
| Legacy study notes | 7 | In Git |
| Structured visual JSON | 3 | In Git, EN-028–030 |
| Original photos | 3/30 | In Git, EN-028–030; remaining 27 recovered locally |
| Original Volume 01–03 full visual PDFs | 0/3 | Recovered locally; remote import pending |
| Volume 03 companion PDF | 1 | In Git; exact original |
| EN-021 listening pilot | 1 | In Git; not formal accepted audio |
| Portable renderer and QA script | 2 | In Git; tested on three scenes |
| Historical scripts / complete legacy ZIP | — | Recovered locally; remote import pending |
| Rebuilt EN-028–030 visual PDFs | 3/3 previews | Verified temporary Actions artifact; 0/3 durable Git/Release imports |

## Current Volume 04 checkpoint (local only)

VIS-04 remains BLOCKED on final delivery/physical evidence; local digital production and bounded editorial review complete. See current revision status below.
[Machine-readable checkpoint](VIS-04-CHECKPOINT.json) records 30 core assets, two exact scripts, the ten-page complete PDF, the full ZIP SHA-256, and twelve remote text/script paths. A local hash is not evidence of a remote binary. Historical import records below remain unchanged.

## Verified binary paths

All paths below are relative to `volumes/volume-03-shopping-and-dining/`. Bytes and SHA-256 refer to the original file; Git blob SHA was independently matched during upload.

| Path | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| photos/EN-028.png | 2708244 | 91336f935e233aeb1deea6884b59fbaa005173952320813187bfd706027822fb | eee334f246994d8d24916a8078e33366052fd535 |
| photos/EN-029.png | 2682589 | 8015b7269766b83c9f968b6807cfcdc9356bab3e291bb76cca7fe9b082c0b483 | d20379e9ae8730e435e92670c624269156828633 |
| photos/EN-030.png | 2821981 | 38700e413fd8db3198fc809f9902d8eb53a84b1b42a92b47c621a260d1a12333 | e2269acb100cc80b4cca4f66fc7ff94073fc16b0 |
| companion/Real-Life-English_Volume-03_Speaking-and-IPA_Companion_A4.pdf | 92034 | 820605769f6111b90e1609c7874200dbafd5c2fae7551280cc043d8846ab09e7 | d0ef1f9ab35de030bb9f623bfd3b768f80ea65af |
| audio/EN-021_British-English_Listening_Demo.mp3 | 194986 | 219afd19a3a1a271a58db03a59a25b49d9686824574b058dc42b7845dc7c06ac | 9d07cd02612eb2997afd609ad264d278dc03b5a3 |

Provenance: recovered from the prior Lingora/Real-Life English production archive; photos match the polished PDF image pixels. The original companion PDF was not regenerated. Audio is a synthetic pilot awaiting auditory acceptance. No additional licence is asserted.

## Import policy
Each new verified item must record path, exact byte size, SHA-256, Git blob or release identifier, provenance, rights status and QA status. Do not place temporary file links or transfer encodings in Git. Keep legacy accepted materials unchanged and record any new derived assets separately.

## Verified temporary build artifact

See [remote build QA](REMOTE-BUILD-QA.md) for exact ZIP and member PDF hashes, expiry and inspection evidence. These previews are not original full-volume PDFs or durable releases.

## Audio source scripts
Volume 03 `audio/track-scripts.json`: 10 scene drafts and 50 planned tracks; source blob IDs and counts verified. No new audio files accepted. See [audio script QA](AUDIO-SCRIPT-QA.md).

EN-021 offline candidate: five local generated MP3s and manifest, hashes in [audio pilot QA](AUDIO-PILOT-QA.md). Remote temporary artifact 16650664092 independently verified; neural candidate artifact 16663943834 independently verified. Not durable Git binary imports or approved audio.

Piper candidate: five MP3s, artifact 16663943834, expires 2027-01-12 UTC. See [neural QA](NEURAL-AUDIO-PILOT.md) for exact hashes, provenance and technical checks. Five track roles, two engine variants; 0 approved. No new durable Git binaries.

Six new derived speaking/IPA Markdown drafts EN-007–012 in companion directories; source blob IDs in each file. Not legacy notes or final companion PDFs. Pinned Piper rerun 49115078996 succeeded; artifact metadata ID 16676975678 observed, not independently downloaded. Existing verified candidate remains prior artifact 16663943834.

EDU-01: six derived English-only Markdown drafts EN-001–006, in Volume 01 companion paths; source blob IDs and verification in [handoff](handoffs/EDU-01.md). Twelve drafts EN-001–012 total. No new PDFs or binary assets; old notes preserved.

## EDU-02 derived companion drafts

Eight new UTF-8 Markdown drafts, all in `volumes/volume-02-transport-and-travel/companion/`. Derived from the same-ID legacy visual text extracts in Git; source blob IDs recorded in each draft. Original assets unchanged; original English teaching content retained, no new licence asserted. Status: source and structural QA passed, full dictionary and print QA pending. SHA-256 calculated from retrieved UTF-8 Git blob content, byte counts matched Git tree sizes.

| Path | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| EN-013_Speaking-IPA.md | 2573 | 9aba879bfdc9e8d3d76b8821ab858055decbffd5433fd66c8c449d976e6d89e8 | d398701cdbe6c97a52230d86d203aff409f29a0d |
| EN-014_Speaking-IPA.md | 2547 | 43cffec502b0f04f0fffb6a8da2501854f6289ab5da4b56844ab8190f0157b29 | b4f09a756fd2216cfa6fe7c591d04453504e9035 |
| EN-015_Speaking-IPA.md | 2466 | 4af84807abf9ed80caa890c062e1fa32a9f2ab95e4c3532ae4abaeb2f371eeb6 | 5efe6263ffd06c903a6ab51599f3ba9edf52c80e |
| EN-016_Speaking-IPA.md | 2571 | 300b49e65f751010941f49b60776aa674912bcb9b9bb4914907fedffcf317d45 | b6e63ed483305c15e5cfcbff7027735acba109bb |
| EN-017_Speaking-IPA.md | 2374 | 6b55b5cdc5737002a1b25545b353316973b5f84d6ebed0940422056df40187af | 8762aa0b9a679bb34c2ed1b130fb52c4cb23834d |
| EN-018_Speaking-IPA.md | 2469 | 922dfdd0fce2f67fc62bda3673fc04a1d9a526489e8efe1cad69a6addb553f2b | 85b5800ec76f34c702339301dfb121468b3f7385 |
| EN-019_Speaking-IPA.md | 2592 | 1ac228fee432dfcffd27ae2478f292a1a549a64ca1c4a3979f2ed2672bf8f65e | b6731d5952ac083e7b6d36aff5f3cef8ba30b8b2 |
| EN-020_Speaking-IPA.md | 2422 | 41cd5f2076b30c4430776a674b43062bd3d3f2e0fe380acd9eba8f145aeae19c | 0bd16aea88fa86139e348cd8b1da5e1833a307e0 |

20 draft companions EN-001–020; no new PDFs, audio or other binary assets. See [EDU-02 handoff](handoffs/EDU-02.md).

## EDU-03 reviewed companion PDFs — 2026-12-13
Actual remote build, 20 rasterised pages inspected; exact PDF bytes fetched and verified against SHA-256 and Git blob. See [handoff](handoffs/EDU-03.md) and [QA data](EDU-03-QA.json). No original assets replaced. Previous EDU draft checksums above are historical snapshots; eight reviewed source revisions below.

| Path | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| volumes/volume-01-home-and-daily-life/companion/Lingora_Volume-01_Speaking-and-IPA_Companion_A4.pdf | 82602 | 52f8d69cc32a4cad0b2fea0da5ca24629a11ba2845d16daaf15c7acedfed2973 | 553d0d54bd065ee40b073e730a9497844de5cd20 |
| volumes/volume-02-transport-and-travel/companion/Lingora_Volume-02_Speaking-and-IPA_Companion_A4.pdf | 82962 | ab334941c45f1d14b686aa5cf1234a523bb7c132a83702eda35aca41dab2daf4 | 90d0122f5db9275a9a7df249096b78966c935e62 |

Reviewed source Git blobs:
- `volumes/volume-01-home-and-daily-life/companion/EN-006_Speaking-IPA.md`: `c2e50113485f5a475f032724860af092186dceb9`
- `volumes/volume-01-home-and-daily-life/companion/EN-007_Speaking-IPA.md`: `e11887216c25c9d6bbd5c1281144e7404fdacc79`
- `volumes/volume-01-home-and-daily-life/companion/EN-009_Speaking-IPA.md`: `b7a94dff620bde44dea5c203414dd085a7b365d0`
- `volumes/volume-02-transport-and-travel/companion/EN-012_Speaking-IPA.md`: `61d3fc88328acd6c8f2b3fd9609e8b97dd7ef0cd`
- `volumes/volume-02-transport-and-travel/companion/EN-013_Speaking-IPA.md`: `335966d5b6ba8474f89fbaca1b59f74b7ae323c9`
- `volumes/volume-02-transport-and-travel/companion/EN-016_Speaking-IPA.md`: `5bd9196e3967aa6d6e6a238e4e44c40945752647`
- `volumes/volume-02-transport-and-travel/companion/EN-017_Speaking-IPA.md`: `5dafba3f496d9fd93bd7691dfe195aa2ac56c93e`
- `volumes/volume-02-transport-and-travel/companion/EN-019_Speaking-IPA.md`: `60ddaf366184c850ebac7c35d0e18c033976805b`

Generated companion PDF coverage 30/60. No final release or audio/physical-print acceptance claimed.

## VIS-04 partial source delivery
Ten Volume 04 draft records under `volumes/volume-04-work-and-study/drafts/`: EN-031 anchored to an actual local generated photo; EN-032–040 proposed teaching text only. Exact local photo/PDF SHA-256 and calculated Git blob IDs recorded in [VIS-04 handoff](handoffs/VIS-04.md); not remote binary paths. No new canonical source, approved visual PDF or photo counted in Git. No license asserted.

VIS-04 continuation: EN-032 anchored source draft stored in Git, exact local render-input blob `5b96315a9e7724deda070edd4fe1c8baefe4d3e9`. Original generated photo, single-page PDF and two-page preview exact hashes recorded in [QA](VIS-04-EN-032-QA.json); local only. EN-031 original hashes reverified. No new durable binary or canonical source count.

VIS-04 continuation: EN-033 anchored draft stored in Git; exact local render-input blob `3bf69101f7d652bf8da319e11cd4cb3d0a532706`. See [EN-033 QA](VIS-04-EN-033-QA.json) for exact local photo, PDF, JSON, preview byte sizes and hashes. EN-031–032 original hashes reverified; new three-page preview passed pixel parity. No new durable binary or canonical source count.

## VIS-04 draft review — 2026-12-14
Seven revised draft JSON records EN-034–040; previous blobs and count checks in [review](VIS-04-DRAFT-REVIEW.json). These are prospective vocabulary and reviewed teaching text, not canonical visual sources. No new durable binary or local sample count. Exact checker blob verified, previous three sample pages unchanged.

## VIS-04 EN-034 local sample
Anchored draft in Git, exact local render input blob `d255cdd83f610e5275d9cb7b5a787fcf191ae983`. Local photo, PDF and four-page preview byte sizes and hashes in [QA](VIS-04-EN-034-QA.json). Prior nine original assets SHA-256 matched. No new durable binary or canonical source count.

## VIS-04 EN-035 local sample
Anchored draft in Git, exact local render-input blob `a32dabadeee75b6de48420843a48d115a6799d06`. Local image/PDF and five-page preview sizes and hashes in [QA](VIS-04-EN-035-QA.json). Prior twelve core assets matched SHA-256. No new durable binary or canonical source count.

## VIS-04 EN-036 local sample
Anchored draft in Git, exact local render-input blob `bc2ab414965d4637a8bc5dbb9f8a08d9ca05daaa`. Local original photo, JSON, PDF, raster and six-page preview hashes in [QA](VIS-04-EN-036-QA.json). Fifteen prior core assets verified by SHA-256; no new durable binary or canonical source count.

## VIS-04 EN-037 local sample
Anchored draft in Git, exact local render-input blob `e98dac8f86946b3906e5cf1d0c37e9c03be71046`. Local photo, JSON, PDF, raster and seven-page preview hashes in [QA](VIS-04-EN-037-QA.json). Eighteen prior core assets verified by SHA-256; no new durable binary or canonical source count.

## VIS-04 EN-038 local sample
Exact render-input draft blob `43fe8ad29d0b4ac8d645342b105fe39c7441b1f0`. [QA](VIS-04-EN-038-QA.json) records local photo, PDF and preview hashes; [checkpoint](VIS-04-CHECKPOINT.json) is current. No new durable binary or canonical source count.

## VIS-04 EN-039 local sample
Exact render-input draft blob `75dd49c1876187a92c096aeedab1f9c3796e137a`. [QA](VIS-04-EN-039-QA.json) records local photo, PDF and preview hashes; [checkpoint](VIS-04-CHECKPOINT.json) is current. No new durable binary or canonical source count.

## VIS-04 complete local volume
Exact EN-040 render-input draft blob `5aa68ce8238f7715b3b42fde6362524c8e148918`. [Final volume QA](VIS-04-VOLUME-QA.json) and [checkpoint](VIS-04-CHECKPOINT.json) record the final local PDF and all source hashes. Ten anchored drafts in Git; no new durable binary or canonical source count.

## VIS-04 final acceptance preparation
VIS-04 final acceptance preparation: 62 bundle members and 33 asset IDs verified; ten-page PDF geometry unchanged. 200 vocabulary occurrences/131 distinct pairs screened with eSpeak UK, nine segment differences independently checked, and 30 connected-speech examples matched source sentences. Offline import tool prepared 21 exact files; local Git commit/push/readback to isolated bare repository passed all 21 hashes. No actual GitHub binary delivery or canonical promotion. Remaining independent dictionary/stress/listening, physical print, and remote delivery gates remain open.

[Delivery runbook](VIS-04-DELIVERY.md) · [Language screening](VIS-04-LANGUAGE-SCREENING.json) · [Delivery QA](VIS-04-DELIVERY-QA.json). Next: remaining independent language and physical acceptance plus verified GitHub binary transfer. Do not regenerate images or repeat unchanged local staging.

## VIS-04 independent dictionary review
Independent dictionary review batch 1 (2026-12-14): explicit UK IPA evidence for 42 distinct pairs (38 matches, four secondary-stress notation differences); nine prior targeted segment adjudications tracked separately, 80 pairs pending under the new ledger. All ten title IPAs examined (four direct, six component-only references), 30 connected-speech annotations textually reviewed and source-matched. No actual listening test. The ten local source blob IDs equal the remote draft IDs and original final PDF SHA-256 is unchanged. Preserve exact originals; assess the four optional stress notation improvements together after remaining dictionary review. No new remote binary or physical acceptance; VIS-04 remains open.

[Dictionary evidence ledger](VIS-04-DICTIONARY-REVIEW.json). Next: review only pending direct-reference rows, verify remaining whole-compound stress, then decide a single versioned notation revision if warranted. No further image generation or unchanged local staging tests needed.

## VIS-04 dictionary review batch 2
Dictionary batch 2: 59 new whole-entry UK IPA references (58 matches and one secondary-stress difference); remaining 21 entries have component/inflection segment evidence, not whole-entry stress verification. Cumulative 110/131 distinct pairs with direct or prior targeted evidence (177/200 occurrences); all 131 have segment evidence or derivation. Five secondary-stress differences and one Job interview title stress variant are recorded for a consolidated revision. Five titles still component-only. Source and PDF unchanged; listening, physical printing, canonical promotion and remote binary delivery remain open. VIS-04 not closed.

[Updated evidence ledger](VIS-04-DICTIONARY-REVIEW.json). Next: resolve remaining whole-entry or phrase-stress evidence, review prior nine segment adjudications for stress, decide revision policy, and address outstanding actual delivery/print gates. Do not repeat accepted visual production.

## VIS-04 — v1.1 revision and bounded editorial completion
VIS-04 local digital production and bounded editorial review are complete; v1.1 is a separate digitally validated candidate, not a released or canonical volume. All 131 distinct word–IPA pairs (200 occurrences), ten title IPAs and 30 connected-speech annotations have editorial decisions. Evidence: 104 direct whole-expression references plus nine prior targeted adjudications (113/131, covering 180/200 occurrences); 18 vocabulary entries and five titles retain explicit component/inflection-rule evidence, not whole-entry independent verification. Six stress notation changes across five pages; original v1.0 source/photo/PDF bytes preserved. v1.1 geometry 10/10, 30/30 merged raster comparisons, and 5/5 original unaffected pages pixel-identical; only six IPA strings differ in extracted teaching text. No new remote binary, physical-print, rights/distribution or independent listening acceptance. Preserve original acceptance requirements and do not count either version as durably delivered. No further scene generation or repeated broad dictionary searches without new evidence.

[v1.1 revision manifest](VIS-04-REVISION-v1.1.json) · [Updated language evidence](VIS-04-DICTIONARY-REVIEW.json).


## VIS-04 v1.1 proposed delivery paths
[Delivery QA](VIS-04-DELIVERY-v1.1-QA.json) lists the 21 proposed canonical files and their exact hashes. All 34 archive members verified; no change to remote binary/canonical counts. Original v1.0 inventory remains unchanged.

## VIS-05 current execution — 2026-12-14
VIS-05 is now active (partial): EN-041 Park, one independent local RGB 1536×1024 photo, anchored draft JSON, actual one-page A4 PDF and eight-member sample ZIP verified. Twenty anchors, fixed 0.15 pt geometry, extracted teaching text, two embedded fonts and actual Poppler review passed. Corrected cloud anchor and contextual for‿a linking r; selected UK dictionary evidence recorded. Remaining EN-042–050, whole-volume independent language and physical/listening QA, actual binary delivery and canonical pairing pending. VIS-04 remains BLOCKED; no change to durable asset or audio counts. Resume EN-042 Gym in VIS-05.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 is active (partial): two locally rendered and digitally checked pages EN-041–042 (Park, Gym), 40 vocabulary anchors, 24 phrases, 12 sentences and two matching anchored drafts in Git. EN-042 uses an independent generated 1536×1024 RGB photograph; mirror and mat anchors corrected after actual visual review. All seven prior EN-041 asset/script hashes matched; 0.15 pt geometry, all teaching text, embedded fonts and six raster comparisons passed. Selected UK IPA evidence for barbell, rowing machine and skipping rope recorded; full independent dictionary/listening/physical and remote binary delivery still pending. Resume EN-043 Swimming pool; eight scenes remain. VIS-04 remains BLOCKED; no change to remote canonical/photo/PDF counts or audio acceptance.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 is active (partial): three locally rendered and digitally checked pages EN-041–043 (Park, Gym, Swimming pool), 60 vocabulary anchors, 36 phrases, 18 sentences and three matching anchored drafts in Git. EN-043 uses an independent generated 1536×1024 RGB photograph; towel label overlap and lifebuoy/tile positions corrected after visual review. All 15 prior ZIP members were byte-identical before assembly, prior per-scene hashes matched, 0.15 pt geometry, all teaching text, embedded fonts and nine raster comparisons passed. Selected UK IPA evidence for starting block, kickboard and lifebuoy recorded. Complete independent dictionary/listening/physical review and remote binary delivery pending. Resume EN-044 Basketball court; seven scenes remain. VIS-04 remains BLOCKED; no change to remote canonical/photo/PDF counts or audio acceptance.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 is active (partial): four locally rendered and digitally checked pages EN-041–044 (Park, Gym, Swimming pool, Basketball court), 80 vocabulary anchors, 48 phrases, 24 sentences and four matching anchored drafts in Git. EN-044 uses an independent generated 1536×1024 RGB photo; all 20 anchors and actual Poppler output inspected, no visible overlap or clipping. Prior 21-member ZIP SHA-256 verified, all extracted members matched before assembly, and all prior asset hashes matched. New bundle preserves 20 non-preview members and replaces the combined preview. 0.15 pt geometry, teaching text, embedded fonts and 12 raster comparisons passed. Selected UK IPA for backboard, hoop, basketball and court verified; title compound stress editorial. Complete independent dictionary/listening/physical review and remote binary delivery pending. Resume EN-045 Beach; six scenes remain. VIS-04 remains BLOCKED; no change to remote canonical/photo/PDF counts or audio acceptance.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 is active (partial): five locally rendered and digitally checked pages EN-041–045 (Park, Gym, Swimming pool, Basketball court, Beach), 100 vocabulary anchors, 60 phrases, 30 sentences and five matching anchored drafts in Git. EN-045 uses an independent generated 1536×1024 RGB photo; cloud anchor refined and sunglasses IPA adjusted to Cambridge UK /ŋ/ after review. Prior 27-member ZIP SHA-256 verified, all extracted members matched before assembly, and all prior asset hashes matched. New bundle preserves 26 non-preview members and replaces the combined preview. 0.15 pt geometry, teaching text, embedded fonts and 15 raster comparisons passed. Selected UK IPA for beach ball, sun cream, sunglasses, deckchair and beach verified. Complete independent dictionary/listening/physical review and remote binary delivery pending. Resume EN-046 Hiking trail; five scenes remain. VIS-04 remains BLOCKED; no change to remote canonical/photo/PDF counts or audio acceptance.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 active (partial): five actual digitally checked local pages EN-041–045; ten teaching drafts in Git (five measured/anchored, five prospective). Two EN-046 raw-image generation requests returned RPC errors, so no new photo, anchor set or page accepted. Prepared EN-046–050 English-only prospective drafts with 100 candidate words, 60 phrases, 30 sentences, 15 connected-speech examples and 20 alternative words; counts, unique words and all 15 sentence matches passed. Six selected UK IPA entries evidenced; no full dictionary or new layout acceptance. Existing 33-member bundle SHA-256/CRC and existing five-page PDF SHA-256/exact 0.15 pt geometry revalidated. Original files unchanged. Resume EN-046 photo, adapt prospective vocabulary to actual visible objects, then render. VIS-04 stays BLOCKED; no change to remote canonical, binary or audio counts.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Draft QA](VIS-05-DRAFT-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 remains 5/10 actual local pages and 10/10 teaching drafts. EN-046 image service returned two more RPC errors; no new photo/page. Added advisory anchor geometry checker (scripts/check_anchors.py), using exact v1 font metrics and photo coordinates; scanned 100 anchors on EN-041–045. Four conservative near-label warnings (locker, swimming pool, water bottle, centre circle) reviewed on actual raster crops; all four dots visible. Six synthetic/negative tests passed. Original preview and bundle SHA-256 unchanged. Do not treat this tool as object-identity or full leader-crossing detection; actual photo/raster inspection and locked renderer/checker remain mandatory. Resume EN-046 photo when service is available. VIS-04 remains BLOCKED; no new delivery or physical/listening acceptance.

[Anchor QA](VIS-05-ANCHOR-QA.json) · [Checkpoint](VIS-05-CHECKPOINT.json).

## VIS-05 current execution — 2026-12-14
VIS-05 active (partial): six actual locally rendered and digitally checked pages EN-041–046; ten teaching drafts in Git (six anchored, four prospective), 120 measured vocabulary anchors, 72 phrases, 36 sentences. EN-046 raw image generation recovered after prior RPC failures. Replaced absent signpost with visible branch; adapted one image-dependent question; retained all phrases, sentences and connected-speech examples. Corrected initial log marker collision and branch anchor, 20 anchors passed advisory with zero warnings; actual Poppler 144 DPI visually inspected. Exact 0.15 pt geometry, extracted teaching text, embedded fonts, 18 raster comparisons and prior 33-member ZIP checks passed; 32 original non-preview members preserved and existing check_anchors.py added. Selected UK dictionary evidence for footbridge, rucksack and binoculars recorded. Resume EN-047 Countryside using existing prospective draft. Whole-volume dictionary/listening/physical acceptance and binary delivery remain pending. VIS-04 remains BLOCKED; remote canonical and audio counts unchanged.

[Checkpoint](VIS-05-CHECKPOINT.json) · [EN-046 QA](VIS-05-EN-046-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 active (partial): seven actual locally rendered and digitally checked pages EN-041–047; ten teaching drafts in Git (seven anchored, three prospective), 140 measured vocabulary anchors, 84 phrases, 42 sentences. EN-047 uses all 20 prospective words; all phrases, sentences and connected speech retained. Farmhouse anchor moved away from scarecrow label; one question shortened to fit; wheelbarrow secondary stress added to match Cambridge UK. Final advisory zero warnings, actual Poppler 144 DPI visual review, 0.15 pt geometry, teaching text extraction, embedded Noto Sans fonts and 21 raster comparisons passed. Prior 40-member ZIP verified, 39 non-preview members preserved; new 46-member archive CRC passed. Selected UK dictionary evidence for farmhouse, scarecrow and wheelbarrow recorded. Resume EN-048 Cinema. Whole-volume independent dictionary/listening/physical acceptance and remote binary delivery remain pending. VIS-04 remains BLOCKED; remote canonical and audio counts unchanged.

[Checkpoint](VIS-05-CHECKPOINT.json) · [EN-047 QA](VIS-05-EN-047-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 active (partial): eight actual locally rendered and digitally checked pages EN-041–048; ten teaching drafts in Git (eight anchored, two prospective), 160 measured vocabulary anchors, 96 phrases, 48 sentences. EN-048 Cinema uses an independent generated 1536×1024 RGB auditorium photo, blank screen; replaced drink (contents not visible, redundant with cup) with clearly visible ceiling and shortened the third question. All phrases, sentences and connected speech retained. Final advisory zero warnings; actual Poppler 144 DPI visual review, exact 0.15 pt geometry, teaching text extraction, embedded Noto Sans fonts and 24 raster comparisons passed. Prior 46-member ZIP verified, 45 non-preview members preserved; new 52-member archive CRC passed. Selected UK dictionary evidence for aisle, armrest, handrail recorded. Resume EN-049 Zoo. Whole-volume independent dictionary/listening/physical acceptance and remote binary delivery remain pending. VIS-04 remains BLOCKED; remote canonical and audio counts unchanged.

[Checkpoint](VIS-05-CHECKPOINT.json) · [EN-048 QA](VIS-05-EN-048-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 active (partial): nine actual locally rendered and digitally checked pages EN-041–049; ten teaching drafts in Git (nine anchored, one prospective), 180 measured vocabulary anchors, 108 phrases, 54 sentences. EN-049 uses an independent generated 1536×1024 RGB zoo image, not a named real zoo. All 20 prospective vocabulary items, phrases, sentences and connected speech retained. Giraffe label moved clear of head; enclosure anchor refined to habitat ground; third question and challenge shortened. Advisory zero warnings, actual Poppler 144 DPI visual inspection, 0.15 pt geometry, teaching text extraction, embedded Noto Sans fonts and 27 raster comparisons passed. Prior 52-member ZIP verified, 51 non-preview members preserved; new 58-member archive CRC passed. Selected Cambridge UK IPA for giraffe, zebra and enclosure recorded. Resume EN-050 Campsite. Whole-volume independent dictionary/listening/physical acceptance and remote binary delivery remain pending. VIS-04 remains BLOCKED; remote canonical and audio counts unchanged.

[Checkpoint](VIS-05-CHECKPOINT.json) · [EN-049 QA](VIS-05-EN-049-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 all ten local digital pages complete EN-041–050. Ten anchored drafts in Git; no prospective drafts remain. 200 vocabulary occurrences (159 distinct word–IPA pairs), 120 phrases, 60 sentences, 30 adjective pairs, 40 prepositions, 30 connected-speech examples, 30 questions, ten challenges. EN-050 retained all 20 prospective words; two flame-containing candidate images rejected; accepted daytime image no visible flame. Initial chair and groundsheet anchor occlusion corrected; final advisory zero warnings and actual Poppler 144 DPI inspected. Ten-page exact geometry, 30/30 single-to-merged raster comparisons, nine prior preview pages exact 2x pixel parity, all extracted teaching fields and embedded Noto Sans fonts used by text, all 30 connected-speech source matches passed. Prior 58-member ZIP verified; 57 non-preview members preserved; new 65-member archive CRC passed. Four historical near-label advisory warnings remain reviewed/accepted, no new ones. 34 historical selected dictionary/rule records gathered, not full independent IPA verification. Full bounded language review, physical print/listening, rights/release evidence and actual binary transfer still pending; no canonical promotion. VIS-04 stays BLOCKED. Next VIS-05 language review; do not start VIS-06 or EDU-05 automatically.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Volume QA](VIS-05-VOLUME-QA.json) · [EN-050 QA](VIS-05-EN-050-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).

## VIS-05 current execution — 2026-12-14
VIS-05 ten local digital pages complete; bounded editorial language review and separately versioned v1.1 candidate complete. All 159 distinct vocabulary pairs (200 occurrences) screened with eSpeak en-gb: 145 normalized segment matches, 14 differences individually adjudicated using recorded dictionary evidence. 57 whole-entry reference records (72 occurrences) include historical VIS-04/VIS-05 evidence; 17 newly retrieved/rechecked entries this session. Other 102 pairs retained after machine screening and editorial review, not independent whole-entry/stress verification. Ten title IPAs, 120 phrases, 60 sentences, 30 connected-speech annotations and remaining teaching fields reviewed editorially; no listening or CEFR certification. Four secondary-stress refinements (resistance band, cool box, guy rope, tent peg) in EN-042/050; original version and all photos retained. Two pages re-rendered and visually inspected; 8/8 other pages exact pixel parity, 30/30 single-to-merged parity, 10/10 fixed geometry, extracted text differs only by four IPA substitutions. Four previously reviewed near-label warnings remain; no new warnings. v1.1 has a 35-member local archive with exact manifest. Ten versioned source JSONs under revisions/v1.1/scenes, no canonical promotion. Actual binary delivery, physical print, applicable independent listening and rights/release evidence still pending; independent reference coverage incomplete. VIS-04 remains BLOCKED. No repeat of unchanged segment checks or image production; next VIS-05 action should address the outstanding evidence/delivery gates.

[Language register](VIS-05-DICTIONARY-REVIEW.json) · [Revision manifest](VIS-05-REVISION-v1.1.json) · [Checkpoint](VIS-05-CHECKPOINT.json).

## VIS-05 dictionary evidence batch 2 — 2026-12-14

Reviewed 26 previously outstanding word–IPA pairs: 22 new whole-expression UK IPA records (29 occurrences), 4 component/regular-inflection records. Cumulative whole-entry reference coverage 79/159 (101/200 occurrences), 80 still without whole-entry IPA (including the four new component records). Of the 22 new whole-entry records, 12 match after notation normalisation, six are proposed stress changes (four primary allocation, two secondary marks), three provide segments without explicit stress, and one (exit sign) has a component-supported voiced variant but no exact whole-expression match. Candidates: foam roller, exercise ball, hiking boot, beach umbrella, centre circle, halfway line. No source or binary changed; v1.1 remains the immutable local candidate, no v1.2 rendered. Local original binary inputs unavailable in this session; physical print, independent listening, canonical promotion, rights/release and authenticated binary delivery remain open. VIS-04 unchanged; VIS-05 remains READY for remaining evidence. Next: work only on remaining evidence rows and unresolved stress/variant decisions, then consolidate any approved notation changes into a separate version with actual rendering and QA when exact inputs are available. See docs/VIS-05-DICTIONARY-REVIEW.json (batch_2). No visual scene count increase.

## VIS-05 — reconciled language evidence status

VIS-05 language evidence batch 2 reconciled: 88/159 complete-entry reference records (113/200 occurrences), up from 57; 31 unique added across two concurrent evidence batches. Seven additional component/lemma-only records (not whole-entry coverage); 71 lack whole-entry evidence, 64 lack either type of explicit reference record. Eight of ten titles have direct evidence, two component-only. Seven stress proposals on EN-042, EN-044, EN-045 and EN-046 (including beach umbrella as an alternative phrase stress requiring adjudication); all seven preconditions matched exact v1.1 source blobs. No new PDF or source revision rendered; preserve original and v1.1. Main changed during execution; merged evidence without overwriting the concurrent commit. Next finish finite remaining reference register, consolidate a single revision, then actual release/print/listening/rights/transfer gates. VIS-04 remains BLOCKED; no new scene or task.

[Language register](VIS-05-DICTIONARY-REVIEW.json) · [Proposal queue](VIS-05-IPA-PROPOSALS.json) · [Checkpoint](VIS-05-CHECKPOINT.json).


## VIS-05 dictionary evidence batch 3 — 2026-12-14

Added 28 whole-entry UK IPA records (34 occurrences): 27 normalized matches and one supported pronunciation variant (helmet: retain /ˈhelmɪt/ per Collins/Oxford; Cambridge /ˈhelmət/ also valid). Added 2 component-only records (gym bag, picnic blanket). Cumulative 116/159 whole-entry records (147/200 occurrences); 43 remain, 9 component/lemma-supported and 34 without either. Direct page opens failed; explicit indexed IPA results used, not audio. Seven prior stress proposals remain pending; no new source or PDF version, no original asset changes, no canonical pairing or remote binary delivery, no physical print/listening/rights acceptance. VIS-04 remains BLOCKED. Continue only the remaining register, then adjudicate proposals and render once when exact inputs are available. See docs/VIS-05-DICTIONARY-REVIEW.json and docs/VIS-05-IPA-PROPOSALS.json.


## VIS-05 bounded final reference review and stress adjudication — 2026-12-14

All 43 previously outstanding vocabulary pairs reviewed: 28 newly recorded complete-entry UK IPA matches (37 occurrences), 7 new component-only records, 8 prior lemma/component records retained. Cumulative 144/159 whole-entry records (184/200 occurrences), 15 component/lemma-only, zero without either. These are evidence coverage counts, not exact stress-match or independent listener certification. Nine of ten title whole-expression references (eight dictionary plus Pearson teaching-publisher word list verified in PDF screenshot, basketball court; secondary stress editorial), hiking trail component-only. Seven stress candidates adjudicated: adopt six Cambridge-supported forms (foam roller, exercise ball, centre circle, halfway line, hiking boot, wildflower), retain beach umbrella current form because the alternative is not mandatory and its explicit IPA was not re-established in this batch. All seven preconditions verified against exact v1.1 Git blobs and word/IPA pairs. No source, photo or PDF changed; no v1.2 yet. Bounded editorial evidence review closed; do not repeat broad dictionary searches. Next: obtain exact original inputs, apply only six approved changes in a separately versioned render with regression QA, then actual binary delivery, physical print, applicable listening, rights/release and canonical pairing. VIS-04 remains BLOCKED; no new visual/audio counts.


## VIS-05 v1.2 source preparation and recovery checkpoint

Prepared ten separate v1.2 scene JSON snapshots, verified all ten base Git blob IDs, and applied exactly six approved IPA substitutions on EN-042, EN-044 and EN-046; seven unchanged source files byte-identical. Beach umbrella and all other teaching text, anchors and photo references preserved. Library metadata located the exact-size original and v1.1 archives/PDFs, but raw-byte materialization was refused; GitHub has no VIS-05 release or listed artifact, and the sampled EN-041 photo blob returned 404. No original binary SHA-256 revalidation, render, visual QA or binary upload occurred. Added a fail-closed reproducible builder with local syntax and five isolated helper assertions; full real-input execution pending. See docs/VIS-05-REVISION-v1.2-SOURCE.json and scripts/build_vis05_v12.py. VIS-05 remains BLOCKED on exact original bytes and release gates; no new dictionary review or generated replacement images. VIS-04 unchanged.


## VIS-06 active — owner-authorised switch, 2026-12-14

VIS-05 explicitly SUSPENDED/BLOCKED by owner; retain its exact v1.0/v1.1 metadata, ten v1.2 source snapshots, six applied IPA changes and recovery builder. No repeat of dictionary review or speculative binary work. VIS-04 unchanged. VIS-06 EN-051 Hospital now has one independent AI-generated photorealistic RGB 1536×1024 image, twenty measured anchors, twelve phrases, six sentences, three connected-speech examples, and an actual one-page A4 PDF using the byte-identical locked renderer/checkers. Corrected unsupported adjective-pair arrow glyph to hyphen. Actual Poppler 144 DPI inspected; 0 anchor advisories, 77/77 extracted fields, three source-sentence matches, embedded Noto fonts used by text, 0.15 pt geometry and 3/3 single-to-merged pixel parity. Five selected UK IPA references (title plus four terms); not full independent review. Source JSON in Git; local 9-member ZIP CRC passed, preview 4417657 bytes. Binary photo/PDF not uploaded (container network resolution failed; connector has no file-reference upload); no canonical or release promotion, audio or physical acceptance. Next EN-052 Pharmacy within VIS-06. See docs/VIS-06-CHECKPOINT.json and docs/handoffs/VIS-06.md.


## VIS-06 — EN-052 Pharmacy, 2026-12-14

Two local digital pages EN-051–052, two matching anchored drafts in Git. Recovered exact EN-051 ZIP (SHA-256 verified), seven registered core members matched; all nine prior member bytes preserved in new ZIP. The archive's original preview identity matched; mounted standalone preview differed in container hash but had exact raster parity at 1.7x/2x/3x. Used verified original single-page PDF for merge, no regeneration. EN-052 independent 1536×1024 RGB photo; corrected initial paper bag label overlap; actual Poppler 144 DPI inspected, twenty anchors, zero advisory warnings, 77/77 extracted fields, three connected speech matches, two embedded Noto text fonts; selected seven Cambridge UK reference entries (including title, lemma and phrase vocabulary), remaining independent review pending. Two-page geometry at 0.15 pt and six single-to-merged raster comparisons passed. Combined PDF 8929421 bytes; 15-member ZIP 25451248 bytes, CRC passed. No binary transfer, canonical promotion, physical print or listening acceptance. VIS-04 remains blocked; VIS-05 remains suspended. Next EN-053 Bank. See docs/VIS-06-CHECKPOINT.json and docs/handoffs/VIS-06.md.


## VIS-06 — EN-053 Bank, 2026-12-14

Three local digital pages EN-051–053; three matching anchored drafts in Git. Exact previous 15-member ZIP SHA-256 and prior merged PDF SHA-256 matched; all 15 member bytes preserved, six prior-page raster comparisons matched. Independent AI-generated RGB 1536×1024 bank image; 20 actual object anchors reviewed in Poppler 144 DPI, zero advisory warnings, 77/77 extracted teaching fields, three connected speech source matches, two embedded Noto text fonts. Clarified weak are with linking /r/ before in. Six selected Cambridge UK IPA records (title + five labels); indexed reference evidence, no audio or exhaustive dictionary review. Fixed 0.15 pt geometry 3/3, single-to-merged raster parity 9/9 at 1.7x, 2x, 3x. Three-page PDF 13484272 bytes and 21-member ZIP 43839727 bytes, CRC passed. No GitHub binary transfer, canonical promotion, print or listening acceptance. VIS-04 blocked, VIS-05 suspended unchanged. Next EN-054 Hotel. See docs/VIS-06-CHECKPOINT.json and docs/handoffs/VIS-06.md.


## VIS-06 — EN-054 Hotel, 2026-12-14

Four local digital pages EN-051–054; four matching anchored drafts in Git. Previous 21-member ZIP SHA-256 and prior merged PDF SHA-256 matched; all 21 member bytes preserved, nine prior-page raster comparisons matched. Independent AI-generated RGB 1536×1024 hotel lobby image; 20 actual object anchors reviewed in Poppler 144 DPI; moved vase anchor from flowers to bottle body, zero advisory warnings, 77/77 extracted teaching fields, three connected speech source matches, two embedded Noto text fonts. Six selected Cambridge UK IPA records (title + five labels); indexed reference evidence, no audio or exhaustive dictionary review. Fixed 0.15 pt geometry 4/4, single-to-merged raster parity 12/12 at 1.7x, 2x, 3x. Four-page PDF 18270023 bytes and 27-member ZIP 66536986 bytes, CRC passed. No GitHub binary transfer, canonical promotion, print or listening acceptance. VIS-04 blocked, VIS-05 suspended unchanged. Next EN-055 Barber's shop. See docs/VIS-06-CHECKPOINT.json and docs/handoffs/VIS-06.md.


## VIS-06 — EN-055 Barber's shop, 2026-12-14

Five local digital pages EN-051–055; five matching anchored drafts in Git. Previous 27-member ZIP SHA-256 and archive-contained prior merged PDF SHA-256 matched; all 27 member bytes preserved, twelve prior-page raster comparisons matched. Independent AI-generated RGB 1536×1024 barber shop image; 20 actual object anchors reviewed in Poppler 144 DPI; adjusted bowl label to avoid shaving brush label overlap, zero advisory warnings, 77/77 extracted teaching fields, three connected speech source matches, two embedded Noto text fonts. Six whole-word Cambridge UK IPA records plus barber title component; possessive and phrase stress editorial; no audio or exhaustive dictionary review. Fixed 0.15 pt geometry 5/5, single-to-merged raster parity 15/15 at 1.7x, 2x, 3x. Five-page PDF 23501194 bytes and 33-member ZIP 93963183 bytes, CRC passed. No GitHub binary transfer, canonical promotion, print or listening acceptance. VIS-04 blocked, VIS-05 suspended unchanged. Next EN-056 Post office. See docs/VIS-06-CHECKPOINT.json and docs/handoffs/VIS-06.md.


## VIS-06 — EN-056 Post office, 2026-12-15

Six local digital pages EN-051–056; six matching anchored drafts in Git. Previous 33-member ZIP SHA-256 and archive-contained prior merged PDF SHA-256 matched; all 33 member bytes preserved, fifteen prior-page raster comparisons matched. Independent AI-generated RGB 1536×1024 post office image; actual Poppler 144 DPI inspected, all 20 anchors visible, corrected card reader label/bin marker overlap, zero advisory warnings, 77/77 extracted teaching fields, three connected speech source matches and two embedded Noto text fonts. Seven selected Cambridge UK IPA reference records (six whole entries including title, one lemma with regular plural); no audio or exhaustive independent review. Fixed 0.15 pt geometry 6/6, single-to-merged raster parity 18/18 at 1.7x, 2x, 3x. Six-page PDF 28160969 bytes and 39-member ZIP 124291219 bytes, CRC passed. No GitHub binary transfer, canonical promotion, print or listening acceptance. VIS-04 blocked, VIS-05 suspended unchanged. Next EN-057 Repair shop. See docs/VIS-06-CHECKPOINT.json and docs/handoffs/VIS-06.md.

## VIS-06 — EN-057 Repair shop, 2026-12-16

EN-057 exact draft assets (not canonical):

| Git path | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| `volumes/volume-06-social-and-practical-life/drafts/photos/EN-057.png` | 2779977 | 9c9cb6c537104a0b1c03f73327490c9989ee301b050fc37b5696dddd5a2c2384 | 55de45af9107010fbe7874a87bf666627ee2f726 |
| `volumes/volume-06-social-and-practical-life/drafts/EN-057.json` | 4015 | 62647b7a0eed4ca679e4fe0f098c25333ec58930f495e045260c97bb0e57fecd | 42b57eb7a96f6a66e0b6d62a16c787fca0442d8a |
| `volumes/volume-06-social-and-practical-life/drafts/render/EN-057.pdf` | 5206752 | f067566b25ebd55c75004d57221f661ec1676f93785e854e2187748a9eb2afb2 | d30f4ee63f4c87265e8a799764f3935318a3dd99 |

Library checkpoint files: `Lingora_VIS-06_EN-051-057_samples.zip` (159971100 bytes, SHA-256 `e4b047ba498825c874ab9aa42cc07d7a96bdc4f938e9139220a5ccb3b8c6763a`, 45 members, CRC and exact readback pass) and `Lingora_Volume-06_EN-051-057_Preview_A4.pdf` (33434868 bytes, SHA-256 `739e99ad16ad1c16da7d8914f5a83ddb1844cb365041d560378a6f46c496f621`, seven pages, exact readback pass). No GitHub release or canonical promotion. See [checkpoint](VIS-06-CHECKPOINT.json).

## VIS-06 — EN-058 Mobile phone shop, 2026-12-16

EN-058 exact draft assets (not canonical):

| Git path | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| `volumes/volume-06-social-and-practical-life/drafts/photos/EN-058.png` | 2346452 | 5f2070f71638a3d965531cc07aafa36edbba297afeaa1b9d9c4fd661c7ae1f55 | b90b28b3586e06c28b1eb53922615e844739aa51 |
| `volumes/volume-06-social-and-practical-life/drafts/EN-058.json` | 4194 | c5d6eab8e90559c6f98a1172ceb4a657c6f32d86600f22709b4148b5426114dc | 0556cb5e462aa8b27bc4325245c232326feb1d64 |
| `volumes/volume-06-social-and-practical-life/drafts/render/EN-058.pdf` | 4633550 | cd71eeaf58608e0dba679c0bf13ef8053adb476703f384b7953a9dabf011fc96 | f1c93a98a4741e8d65e956a2947a31259f18510a |

Library checkpoint files: `Lingora_VIS-06_EN-051-058_samples.zip` (198313834 bytes, SHA-256 `3954704d62c8f7421f3d61a17328bed8ac4a522055822c8e016bebfd3a65c8d1`, 51 members, CRC and exact readback pass) and `Lingora_Volume-06_EN-051-058_Preview_A4.pdf` (38067463 bytes, SHA-256 `ffc6af0cca70f5f2b4313a10dcbd59430bca9bfa5311905df9651a288b830eac`, eight pages, exact readback pass). No GitHub release or canonical promotion. See [checkpoint](VIS-06-CHECKPOINT.json).
