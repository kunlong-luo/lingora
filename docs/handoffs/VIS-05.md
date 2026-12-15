# VIS-05 — partial, 2026-12-14

Base main: `a98e8cb09587f203108def4680bec67ef9cb7ae4`. Scope only VIS-05. VIS-04 remains BLOCKED; EDU-04 awaits canonical handoff.

## Current state — resume EN-046 Hiking trail raw photo

Five local checked pages EN-041–045 (Park, Gym, Swimming pool, Basketball court, Beach), 100 measured anchors, 60 everyday phrases, 30 sentences and five matching draft JSONs. Five scenes remain for actual photo generation and rendering; all now have prospective teaching drafts in Git. Official name Outdoor & Leisure. No remote canonical pairing or full PDF.

## Actual outputs and QA

- Local bundle `Lingora_VIS-05_EN-041-045_samples.zip`, 78222375 bytes, SHA-256 `e6e06fec165f7000830612fb499e05b9adeb626d3092fa656a893129c5ae28ab`; 33 members, CRC passed.
- Five-page preview `Lingora_Volume-05_EN-041-045_Preview_A4.pdf`, 26291354 bytes, SHA-256 `4812cce17c75698f073fe2a62ddf6fc7c34f131877f3b8abeac970ea50a56f43`.
- [Checkpoint](../VIS-05-CHECKPOINT.json), [EN-041 QA](../VIS-05-EN-041-QA.json), [EN-042 QA](../VIS-05-EN-042-QA.json), [EN-043 QA](../VIS-05-EN-043-QA.json), [EN-044 QA](../VIS-05-EN-044-QA.json), [EN-045 QA](../VIS-05-EN-045-QA.json). Previous 27-member ZIP SHA-256 verified; all members byte-identical before assembly. New ZIP replaces combined preview, preserves 26 other members. All per-scene asset hashes matched. EN-045 cloud anchor refined; sunglasses IPA adjusted to Cambridge UK /ŋ/. Final Poppler 144 DPI visual inspection, text extraction, embedded fonts, 0.15 pt geometry and fifteen raster comparisons passed. Selected UK IPA evidence recorded. Complete independent dictionary/listening/physical review pending.


## Latest continuation — prospective teaching drafts

VIS-05 active (partial): five actual digitally checked local pages EN-041–045; ten teaching drafts in Git (five measured/anchored, five prospective). Two EN-046 raw-image generation requests returned RPC errors, so no new photo, anchor set or page accepted. Prepared EN-046–050 English-only prospective drafts with 100 candidate words, 60 phrases, 30 sentences, 15 connected-speech examples and 20 alternative words; counts, unique words and all 15 sentence matches passed. Six selected UK IPA entries evidenced; no full dictionary or new layout acceptance. Existing 33-member bundle SHA-256/CRC and existing five-page PDF SHA-256/exact 0.15 pt geometry revalidated. Original files unchanged. Resume EN-046 photo, adapt prospective vocabulary to actual visible objects, then render. VIS-04 stays BLOCKED; no change to remote canonical, binary or audio counts.

[Draft QA](../VIS-05-DRAFT-QA.json) lists all five source blob IDs, selected dictionary evidence and limitations. Preserve the existing 33-member bundle and five-page preview; no new local bundle was created in this continuation. Prior output details above are retained.

## Resume

1. Recover exact EN-041–045 files from the 33-member bundle; verify checkpoint hashes, preserve originals.
2. Generate EN-046 as one independent raw hiking trail photograph when the image service is available. Inspect actual objects; convert the prospective draft into 13 direct labels and seven numbered anchors. Adapt vocabulary and photo-dependent prompts where necessary; never invent coordinates. Follow [photo queue](../VIS-05-PHOTO-QUEUE.md).
3. Run advisory `python scripts/check_anchors.py scenes/EN-046.json`; review warnings. Use exact renderer/checker and visually inspect actual page; compile ordered six-page preview and verify earlier assets unchanged.
4. Continue same VIS-05 task ID until ten scenes and applicable QA/delivery gates pass. No new EDU/AUD task. Do not repeat blocked VIS-04 staging. Claim actual remote binary transfer only when verified.

## VIS-05 current execution — 2026-12-14
VIS-05 remains 5/10 actual local pages and 10/10 teaching drafts. EN-046 image service returned two more RPC errors; no new photo/page. Added advisory anchor geometry checker (scripts/check_anchors.py), using exact v1 font metrics and photo coordinates; scanned 100 anchors on EN-041–045. Four conservative near-label warnings (locker, swimming pool, water bottle, centre circle) reviewed on actual raster crops; all four dots visible. Six synthetic/negative tests passed. Original preview and bundle SHA-256 unchanged. Do not treat this tool as object-identity or full leader-crossing detection; actual photo/raster inspection and locked renderer/checker remain mandatory. Resume EN-046 photo when service is available. VIS-04 remains BLOCKED; no new delivery or physical/listening acceptance.

[Anchor QA](../VIS-05-ANCHOR-QA.json) · [Checkpoint](../VIS-05-CHECKPOINT.json).
