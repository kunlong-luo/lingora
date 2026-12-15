# Lingora completion plan — baseline 2026-12-13

## Scope and status
Target: 60 scenes, 6 ten-page A4 visual PDFs, 6 ten-page English-only speaking/IPA companions, 60 original/generated scene photographs, 60 canonical visual sources, 60 audio-script scene records, 300 approved MP3 tracks, durable release inventory. Curriculum contains 1200 vocabulary entries (not necessarily unique across scenes), 720 phrases, 360 sentences with IPA and speech notes, 180 grammar patterns, 180 adjective pairs, 240 preposition phrases. QR is optional, only after stable hosting. No new app, website, redesign or additional scene scope before v1 delivery.

Baseline main: 29f5a0b2a6965dbe49ef2ef9fe1cfe2d7792f1d1. Repository branch/PR inspection found only main and no open PRs; no active child chats are established by this inspection. Historical visuals 30/60, companion PDF coverage 10/60 (Volume 03), six additional draft companion scenes EN-007–012. 30 legacy text extracts, 7 historical Markdown notes, 3/60 canonical visual JSON, 3/60 photos in Git, 0/3 original full-volume visual PDFs in Git. 50/300 audio script roles drafted, 5/300 distinct Piper candidate roles technically verified (alternate eSpeak versions do not increase count), 0/300 audio accepted. No final six-volume release.

## Task register
Status: READY, BLOCKED, or DONE for the specific scope. Dates below are planning targets, not commitments or scheduled executions.

| ID | Owner | Scope / remaining quantity | Dependency | Status | Acceptance |
|---|---|---|---|---|---|
| RES-01 | RES | Recover original PDF/ZIP bytes, rights check | Raw access | BLOCKED | Original hashes verified; import 27 remaining original photos, 3 original full PDFs and recoverable scripts/ZIP inventory, or explicitly approve a separately versioned reconstruction |
| RES-02 | RES | EN-001–027 canonical visual sources | Original photos/geometry evidence | BLOCKED on full anchor recovery | 27 JSONs, exact label/number mapping, renderer and visual QA; may prepare partial text data without fabricated coordinates |
| EDU-01 | EDU | English-only EN-001–006 from notes | Existing notes/text | DONE | 6 full drafts, preserve original sentences |
| EDU-02 | EDU | EN-013–020 companion drafts | Existing text | DONE | 8 drafts, original sentences matched |
| EDU-03 | EDU | Review EN-001–020 including 6 existing drafts | EDU-01, EDU-02 | DONE | Dictionary/proofreading, 2 ten-page companion PDFs rendered and inspected |
| VIS-04 | VIS | EN-031–040 | Locked renderer | BLOCKED (local v1.1 digital/editorial complete; delivery/physical evidence pending) | 10 photos, canonical JSON, label/linguistic QA, 10-page PDF |
| VIS-05 | VIS | EN-041–050 | Locked renderer | SUSPENDED/BLOCKED by owner (v1.2 sources complete; exact original binaries unavailable; render/release pending) | Same |
| VIS-06 | VIS | EN-051–060 | Locked renderer | ACTIVE (EN-051–054 local digital samples; 4/10; remote binaries pending) | Same |
| EDU-04 | EDU | EN-031–040 companions | VIS-04 canonical text (per scene) | READY after text handoff | 10 reviewed companion pages |
| EDU-05 | EDU | EN-041–050 companions | VIS-05 canonical text (per scene) | READY after text handoff | 10 reviewed companion pages |
| EDU-06 | EDU | EN-051–060 companions | VIS-06 canonical text (per scene) | READY after text handoff | 10 reviewed companion pages |
| AUD-01 | AUD | Actual EN-021 listening review | Proficient listener | BLOCKED pending review | 5 track verdicts, voice/revision approved |
| AUD-02 | AUD | Volume 03 remaining 45 tracks + approve pilot | AUD-01 | BLOCKED | 50 accepted MP3s, manifests, actual listening |
| AUD-03 | AUD | EN-001–020 scripts (100 roles) and audio | Legacy text; AUD-01 for generation | READY for scripts | 20 source-matched scene scripts, 100 accepted MP3s after gate |
| AUD-04 | AUD | EN-031–060 scripts (150 roles) and audio | VIS canonical text; AUD-01 | READY after text handoff | 30 source-matched scene scripts, 150 accepted MP3s |
| QA-01 | Coordinator/RES | All 60 visual and companion pages + 300 tracks | Per-volume output | READY for existing material | Per-scene QA, 12 full PDFs, actual audio listening, physical duplex sample, no unreviewed items represented as approved |
| REL-01 | Coordinator | Six immutable release packages and manifest | QA-01, rights, durable storage | BLOCKED | Versioned stable files, verified hashes and download access; no temporary artifact presented as durable release |
| QR-01 | Coordinator | Optional 60 QR links | REL-01 stable hosting | Optional | Test links; omit rather than block v1 |

New scene workers write canonical visual source and photo only. EDU owns companion paths in all six volumes; AUD owns audio paths in all six volumes; RES handles historical visual/photo paths EN-001–030; coordinator owns shared documents, releases, integration and conflict resolution. Separate branches per batch (e.g. work/vis-en031-035, work/edu-en013-016), no force pushes. Existing accepted assets must remain unchanged. Recheck main at integration. Use docs/WORKSTREAMS.md for worker handoffs.

## Conditional schedule (not a background-work promise)
Assumptions: work is actively initiated each workday, 2–3 fully checked new visual scenes per productive day (30 new scenes = 10–15 productive visual days before retries), EDU and AUD receive scene text progressively, a proficient listener reviews the five pilot tracks promptly and participates in later audio review, original file access is restored or owner authorizes a separate reconstruction, and durable distribution is available. These are planning assumptions, not measured production throughput. Recalibrate after EN-031–035.

| Window | Milestone / target |
|---|---|
| Dec 13–16 | EDU-01 and EDU-02 drafts; VIS EN-031–035; AUD-01 listening gate + AUD-03 script work; RES recovery attempt |
| Dec 17–21 | VIS-04 and EDU-03/04; AUD-02 after pilot approval; RES original imports and structured sources if access restored |
| Dec 22–26 | VIS-05, EDU-05; AUD-03 and progressive AUD-04; per-volume review |
| Dec 27–31 | VIS-06, EDU-06, all audio candidate production and outstanding structured sources; content-completion target, not final acceptance |
| Jan 1–10, 2027 | Whole-curriculum language/audio/visual checks, physical print sample, fixes, durable release manifest and publication if all gates pass |

At 2 visual scenes/day, 15 active days are needed for visuals alone; at 3/day, 10. If actual throughput is 1/day, visuals alone require 30 productive days. Parallel chats help overlap independent work; they cannot remove access, generation quotas, review or release dependencies. No exact completion date is defensible until blockers are resolved. A full 60-scene release is conditional on recovered originals or approved replacements; no silent substitution. Prioritize a usable approved first-volume release where possible instead of waiting for all six.

## Progress metrics
Track each deliverable independently (draft, generated, technically verified, accepted, durably published); do not average percentages or inflate counts with alternative engines. Mark DONE only after evidence and actual remote paths are checked. For time forecasts, report productive-day throughput and active workdays; update target windows after the first 5-scene batch and each volume. An artifact expiry is not a release deadline; download/persist approved materials separately.

## Next concrete work
- Coordinator: use this plan as the task register; merge verified scoped PRs and update status only with evidence.
- VIS: preserve the v1.0 original and digitally checked v1.1 candidate. Complete VIS-04 only upon new evidence for outstanding delivery/acceptance gates. Do not regenerate or repeat the completed bounded editorial review.
- EDU: EDU-03 complete at editorial and digital PDF QA scope; EDU-04 awaits canonical VIS-04 text. See [EDU-03 handoff](handoffs/EDU-03.md).
- AUD: listen to the five EN-021 candidate tracks; separately prepare EN-001–020 source-matched audio scripts without batch generation.
- RES: recover original raw bytes; if denied, record blocker once and progress independent QA. No repeated identical searches or infrastructure work without new evidence.

## Latest execution status
EDU-01 DONE at defined draft scope; six new drafts, twelve total EN-001–012. No final PDF count change. Owner requests one task per session with commit and handoff; next EDU-02. Baseline dates remain planning targets, not new completion evidence.

EDU-02 DONE at defined draft scope: eight additional drafts, 20/20 EN-001–020 drafts, 48/48 source sentences matched. EDU-03 READY; no final PDF or accepted audio count change. See [handoff](handoffs/EDU-02.md).

EDU-03 DONE at editorial/technical PDF scope: two 10-page PDFs actual render and visual review passed, source and checksum evidence in [handoff](handoffs/EDU-03.md). Generated companion PDF coverage 30/60; final independent language and physical printing QA still pending. Next sequential ID: VIS-04. No audio/visual production status change.

VIS-04 remains BLOCKED on final delivery/physical evidence; local digital production and bounded editorial review complete. See current revision status below.
Ten-page local volume digital QA passed; durable binary delivery, independent linguistic and print acceptance are remaining gates. No new daily throughput evidence or revised completion forecast. See [checkpoint](VIS-04-CHECKPOINT.json) and [handoff](handoffs/VIS-04.md). All downstream acceptance gates unchanged.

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


VIS-04 v1.1 staging tool tested; actual transfer and acceptance still blocked. See [delivery QA](VIS-04-DELIVERY-v1.1-QA.json). Do not repeat unchanged local tasks; independently READY VIS-05 may be selected separately if the owner chooses, without closing VIS-04 or advancing EDU-04's canonical dependency.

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
