# Renderer v1 — local verification, 2026-12-12

## Verified reconstruction
The original EN-028–030 data was recovered from historical scripts, including the polished shelf and balcony anchor edits and the EN-030 connected-speech correction. A portable renderer accepts JSON, original PNG, output path and font directory; it no longer requires historical absolute paths or imports. Exact source blobs were verified before commit.

| Scene | Reference | Structural preflight | Pixel parity (1.7x, 2x, 3x) |
|---|---|---|---|
| EN-028 | Volume 03 Polished page 8 | Pass | Pass / Pass / Pass |
| EN-029 | Volume 03 Polished page 9 | Pass | Pass / Pass / Pass |
| EN-030 | Volume 03 Polished page 10 | Pass | Pass / Pass / Pass |

Local test: PyMuPDF 1.26.7, Pillow 12.3.0, ReportLab 4.4.9, system NotoSans-Regular.ttf and NotoSans-Bold.ttf. Pixel equality compares decoded rendered RGB samples, not byte identity of PDF containers. No revalidation of language or original photographs was claimed. Rebuilt PDFs were generated locally; the combined remote upload attempt timed out, and the expected objects were absent from Git.

## Geometry (points, top-left origin)
| Element | x | y | width | height |
|---|---:|---:|---:|---:|
| Page | 0 | 0 | 841.88977 | 595.27557 |
| Header | 51.024 | 28.346 | 739.842 | 36.85 |
| Photo | 51.024 | 76.535 | 538.583 | 359.055 |
| More vocabulary header | 600.94 | 76.535 | 189.92 | 17.5 |
| Everyday phrases header | 600.94 | 189.9 | 189.92 | 17.5 |
| Adjectives header | 600.94 | 334.5 | 189.92 | 17.5 |
| Prepositions header | 600.94 | 394 | 189.92 | 17.5 |
| Speaking panel | 51.024 | 447.87 | 266.46 | 119.06 |
| Connected speech panel | 328.82 | 447.87 | 255.1 | 119.06 |
| Think in English panel | 595.275 | 447.87 | 195.59 | 119.06 |

## Legacy recheck
Volume 02 and Volume 03: all 20 pages passed at 0.15 pt. Volume 01: 9 of 10 pages passed strict heading positions; EN-005 has heading offsets around 0.22 pt (approximately 0.08 mm). All 10 passed a 0.25 pt legacy tolerance. The difference does not warrant reprinting solely on that basis; preserve the original. No physical print test was conducted.

## Remaining work
- Recover structured sources for 27 other existing scenes; the current renderer is proven on three, not all thirty.
- Check anchor semantics, leader crossings, actual page readability and IPA independently.
- Complete original visual PDF and remaining photo uploads; keep large generated outputs out of repeated Git history.
- Publish durable final full-volume releases after complete source recovery and QA; initial remote preview build is verified.

## Remote build follow-up
The GitHub Actions workflow is committed and configured to build all structured scene sources, preflight them and upload PDF previews. The first run and downloaded output are now independently verified. Local render parity above remains valid.

First remote run [#49054278515](https://github.com/kunlong-luo/lingora/actions/runs/49054278515): build/preflight/upload succeeded; actual ZIP and all three PDF previews independently verified. Artifact expires 2027-01-12 UTC; not a final release. See [remote build QA](REMOTE-BUILD-QA.md).

## VIS-04 partial sample
EN-031 Office actual local one-page render using unchanged v1 layout (local text copy of renderer): 0.15 pt page/frame/heading/bounds checks passed, 2x raster inspected, 20 anchors and extracted teaching text checked, embedded Noto Sans fonts. No pixel parity claim for this new scene; no full volume/physical test. See [VIS-04 handoff](handoffs/VIS-04.md).

## VIS-04 EN-032 sample
Actual A4 page generated using unchanged renderer, exact renderer source blob checked. Corrected hidden table anchor and reviewed final 2x raster. EN-031 and EN-032 combined PDF passes reproduced geometry checks at 0.15 pt and both pages match original single-page raster samples exactly at 2x. See [QA](VIS-04-EN-032-QA.json). No physical print or full-volume acceptance.

## VIS-04 EN-033 sample
Actual local EN-033 page uses exact main renderer blob `f4008e395848b96f9f31af1b347000f1b42fd64b`. Initial PyMuPDF 2x and final Poppler 144 DPI render inspected; all teaching text extracted, two Noto Sans fonts embedded, local reproduced coordinate checks passed at 0.15 pt. Three-page preview exact 2x RGB parity with each single page. The local checker blob differs from main; recorded as reproduced coordinate check, not exact checker source parity. No full-volume, exhaustive dictionary or physical acceptance. See [QA](VIS-04-EN-033-QA.json).

## 2026-12-14 — Exact checker revalidation EN-031–033
Recovered `scripts/check_layout.py` via GitHub base64; local Git blob `c71bf59c06b77580440e9b085855263752737d44` matches main. Previous `23f5171fde095aa58e5c89b3d9f895377e8121b3` differed only in CLI argument declaration line grouping. Exact checker ran on the three-page preview and each single page at 0.15 pt; all passed. Single-vs-combined page comparison at 1.7x, 2x, 3x passed all nine RGB raster checks. No template changes or new page/physical acceptance. See [review evidence](VIS-04-DRAFT-REVIEW.json).

## VIS-04 EN-034 sample
EN-034 Server room: generated an independent 1536×1024 RGB original; retained all 12 phrases and six sentences, adapted visible object vocabulary and prepositions. Initial render rejected security camera IPA width, shortened to camera without changing template. British extension lead verified alongside selected Cambridge entries. Actual final Poppler render inspected; exact renderer/checker blobs matched main; 0.15 pt geometry, teaching-text extraction and embedded font checks passed. All nine prior source/photo/PDF SHA-256 matched; twelve single-to-combined RGB comparisons passed at 1.7x, 2x, 3x. Local bundle Lingora_VIS-04_EN-031-034_samples.zip (24 entries; ZIP integrity passed); preview Lingora_Volume-04_EN-031-034_Preview_A4.pdf. No new remote photo/PDF import: local GitHub DNS still unavailable and connector accepts text/base64, not local file references. No exhaustive dictionary review or physical print. See [QA](VIS-04-EN-034-QA.json).

## VIS-04 EN-035 sample
EN-035 Job interview: independent generated 1536×1024 RGB scene; all 20 reviewed vocabulary items, 12 phrases and six sentences retained. Exact renderer rejected opposite the candidate for width; changed to across the table. Repositioned candidate, interviewer and door callouts to keep faces clear and avoid a covered leader. Final Poppler 144 DPI render inspected, 20 anchors checked, no visible clipping. Exact renderer/checker blobs matched main, 0.15 pt geometry, teaching-text extraction and embedded font checks passed; all 12 prior source/photo/PDF SHA-256 matched; 15 single-page-to-combined RGB comparisons at 1.7x, 2x, 3x passed. Local bundle Lingora_VIS-04_EN-031-035_samples.zip (30 entries, 59656183 bytes, ZIP integrity passed); preview Lingora_Volume-04_EN-031-035_Preview_A4.pdf (21893547 bytes). No new remote photo/PDF import. Local DNS still cannot resolve github.com; connector does not accept local file references for binary blob upload. Prior editorial/selected dictionary checks retained; comprehensive dictionary/listening and physical print tests pending. See [QA](VIS-04-EN-035-QA.json).

## VIS-04 EN-036 sample
EN-036 Reception: independent generated 1536×1024 RGB image; replaced prospective computer with monitor and magazine with window to match visible objects. Retained all 12 phrases, six sentences and other teaching fields. Final Poppler 144 DPI inspected, 20 anchors checked, no visible clipping. Exact renderer/checker blobs matched main; 0.15 pt geometry, teaching-text extraction, and embedded fonts passed. All 15 prior source/photo/PDF SHA-256 values matched; all 18 single-to-combined RGB raster comparisons at 1.7x, 2x, 3x passed. Local bundle Lingora_VIS-04_EN-031-036_samples.zip (36 entries, 72731177 bytes, ZIP integrity passed); preview Lingora_Volume-04_EN-031-036_Preview_A4.pdf (26439133 bytes). Local DNS lookup of github.com returned no address; connector cannot accept local file references for binary blob upload. No new remote binary import. Comprehensive independent dictionary/listening and physical print remain untested. See [QA](VIS-04-EN-036-QA.json).

## VIS-04 EN-037 sample
EN-037 Break room: independent generated 1536×1024 RGB image. Replaced prospective teabag with plant because only the tea tag is visible, not the bag itself. Retained all 12 phrases, six sentences and other teaching fields. Final Poppler 144 DPI inspected, 20 anchors checked, no visible clipping or overlap. Exact renderer/checker blobs matched main; 0.15 pt geometry, teaching-text extraction and embedded fonts passed. All 18 prior source/photo/PDF SHA-256 values matched; 21 single-to-combined RGB raster comparisons at 1.7x, 2x, 3x passed. Local bundle Lingora_VIS-04_EN-031-037_samples.zip (42 entries, 85732494 bytes, ZIP integrity passed); preview Lingora_Volume-04_EN-031-037_Preview_A4.pdf (31088580 bytes). Local DNS lookup of github.com returned no address; connector cannot accept local file references for binary blob upload. No new remote binary import. Comprehensive independent dictionary/listening and physical print remain untested. See [QA](VIS-04-EN-037-QA.json).

## VIS-04 seven-page checkpoint recovery
Checkpoint recovery verified the existing 42-member ZIP by CRC, calculated SHA-256 and Git blob IDs for 21 core files, two scripts and the combined PDF, compared all seven draft blobs and both script blobs to main (9/9 exact matches), confirmed RGB 1536×1024 source images and single-page PDF structure, and ran the exact repository checker on the seven-page preview (0.15 pt pass). The standalone preview bytes match the ZIP member. The local bundle is `Lingora_VIS-04_EN-031-037_samples.zip` (85732494 bytes); preview `Lingora_Volume-04_EN-031-037_Preview_A4.pdf` (31088580 bytes). No new pages accepted: two EN-038 image attempts and one EN-039 attempt returned misleading EN-038 progress dashboards. All rejected. Local GitHub DNS resolution unavailable; gh executable absent; no connector local-file binary transfer. No new remote binary, dictionary, listening or print acceptance.
This is an integrity/geometry revalidation of the already visually reviewed pages, not a fresh anchor-by-anchor or independent language acceptance. [Checkpoint evidence](VIS-04-CHECKPOINT.json).

## VIS-04 EN-038 sample
EN-038 Library: independent generated RGB 1536×1024 photo. Replaced prospective library card, computer, keyboard and dictionary with plant, monitor, printer and backpack; retained all 12 phrases and six sentences. Initial notebook/trolley overlap corrected; actual Poppler raster inspected. All 20 anchors, teaching-text extraction, embedded Noto fonts and exact checker geometry at 0.15 pt passed. All 21 prior core assets matched previous ZIP bytes. All 24 single-to-combined raster comparisons at 1.7x, 2x, 3x passed. Local bundle Lingora_VIS-04_EN-031-038_samples.zip (48 entries, 100256671 bytes, CRC passed), preview Lingora_Volume-04_EN-031-038_Preview_A4.pdf (36061732 bytes). Local GitHub DNS lookup failed; no binary import. No new exhaustive independent dictionary, listening or physical print acceptance. See [QA](VIS-04-EN-038-QA.json).

## VIS-04 EN-039 sample
EN-039 Classroom: independent generated RGB 1536×1024 photo. All 20 original vocabulary items, 12 phrases, six sentences and other teaching fields retained. First actual render passed; Poppler 144 DPI inspected, all anchors checked, no visible label overlap or clipping. Exact renderer/checker blobs verified; all teaching text extracted, two fonts embedded, 0.15 pt geometry passed. All 24 prior core source/photo/PDF files matched previous ZIP bytes. All 27 single-to-combined raster comparisons at 1.7x, 2x, 3x passed. Local bundle Lingora_VIS-04_EN-031-039_samples.zip (54 entries, 113322067 bytes, CRC passed), preview Lingora_Volume-04_EN-031-039_Preview_A4.pdf (40540133 bytes). Local GitHub DNS lookup failed; no binary import. Prior editorial review retained; no new exhaustive independent dictionary, listening or physical print acceptance. See [QA](VIS-04-EN-039-QA.json).

## VIS-04 complete local ten-page volume
EN-040 Factory workshop: independent generated RGB 1536×1024 photo; all original teaching fields retained. Actual Poppler 144 DPI page inspected; all twenty anchors checked, no visible overlap or clipping. Complete ten-page PDF compiled using unchanged renderer. Exact checker at 0.15 pt passed all pages; all teaching text extracted and fonts embedded, 30 raster comparisons at 1.7x, 2x, 3x passed, 27 prior core assets unchanged. Ten actual merged page thumbnails visually reviewed; all ten source texts reread editorially, selected Cambridge UK entries checked. Local final Lingora_Volume-04_Work-and-Study_A4.pdf (45566135 bytes), local source bundle Lingora_VIS-04_EN-031-040_complete_source.zip (62 entries, 131326567 bytes, CRC passed). Effective photo PPI about 205. No remote binary transfer, exhaustive independent dictionary/listening approval or physical print acceptance. See [EN-040 QA](VIS-04-EN-040-QA.json) and [volume QA](VIS-04-VOLUME-QA.json).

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

Run the optional pre-render geometry advisory alongside the unchanged locked scripts:

```sh
python scripts/check_anchors.py scenes/EN-041.json
```

Review any warning on the actual rendered page. This tool rejects prospective drafts and coordinates outside the photo; it is not a replacement for check_layout.py or visual QA. The six synthetic/negative tests exercised a covered anchor, marker overlap, photo edge, coincident anchors, prospective input, and invalid coordinate.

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

## VIS-05 — reconciled language evidence status

VIS-05 language evidence batch 2 reconciled: 88/159 complete-entry reference records (113/200 occurrences), up from 57; 31 unique added across two concurrent evidence batches. Seven additional component/lemma-only records (not whole-entry coverage); 71 lack whole-entry evidence, 64 lack either type of explicit reference record. Eight of ten titles have direct evidence, two component-only. Seven stress proposals on EN-042, EN-044, EN-045 and EN-046 (including beach umbrella as an alternative phrase stress requiring adjudication); all seven preconditions matched exact v1.1 source blobs. No new PDF or source revision rendered; preserve original and v1.1. Main changed during execution; merged evidence without overwriting the concurrent commit. Next finish finite remaining reference register, consolidate a single revision, then actual release/print/listening/rights/transfer gates. VIS-04 remains BLOCKED; no new scene or task.

[Language register](VIS-05-DICTIONARY-REVIEW.json) · [Proposal queue](VIS-05-IPA-PROPOSALS.json) · [Checkpoint](VIS-05-CHECKPOINT.json).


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

Locked scripts matched the checkpoint exactly; 7/7 page geometry at 0.15 pt, 21/21 single-to-merged parity and 18/18 previous-preview parity at 1.7x/2x/3x, actual EN-057 Poppler 144 DPI review, zero anchor advisories, 77/77 extracted fields, NotoSans-Regular and Bold embedded and used. Library standalone has a differing container but identical three-scale raster and geometry. See [QA record](VIS-06-EN-057-QA.json).

## VIS-06 — EN-058 Mobile phone shop, 2026-12-16

Locked scripts matched the checkpoint exactly; 8/8 geometry at 0.15 pt, 24/24 single-to-merged parity and 21/21 previous-preview parity at 1.7x/2x/3x, actual EN-058 Poppler 144 DPI review, zero anchor advisories, 77/77 extracted fields, NotoSans-Regular and Bold embedded and used. Library standalone differs in container bytes but has identical three-scale raster and geometry. See [QA record](VIS-06-EN-058-QA.json).
