# VIS-04 final acceptance and delivery

The ten-page digital volume is complete; VIS-04 remains open. Do not regenerate accepted images.

## Evidence
- [Checkpoint](VIS-04-CHECKPOINT.json): exact bundle and asset identities.
- [Volume QA](VIS-04-VOLUME-QA.json): actual page review.
- [Language screening](VIS-04-LANGUAGE-SCREENING.json): 200 occurrences, 131 engine outputs, 9 dictionary-adjudicated differences. Segment matches ignore stress and are not dictionary approvals.
- [Delivery QA](VIS-04-DELIVERY-QA.json): offline staging, negative checks and isolated local Git readback.

## Repeatable staging
From a trusted checkout with the unchanged complete bundle:

```sh
python scripts/prepare_vis04_import.py /path/to/Lingora_VIS-04_EN-031-040_complete_source.zip --checkpoint docs/VIS-04-CHECKPOINT.json --output /path/to/new-vis04-stage
```

Omit --output for verification only. The output directory must not exist. The tool checks archive identity, CRC, duplicates, 33 exact asset hashes and scene/photo pairing, then prepares 21 files. The proposed visual/ directory keeps the full visual PDF distinct from companion/ PDFs. No automatic commit, push, overwrite or re-encoding. Local bare-Git push and readback matched all 21 files; a tampered manifest and existing output were rejected.

When authenticated GitHub access and the exact bundle are available together, check current main and path collisions, stage the exact proposed files, commit atomically, push normally without force, and verify remote paths and blob identities against delivery QA. Only then promote canonical sources and update actual remote counts. Do not confuse local staging or draft JSONs with delivery. Preserve existing history; review rights and visibility before publication. No routine owner upload requested.

## Physical print (not performed)
PdfCraft, A4 landscape, actual size 100%, RGB, Normal, Plain, one-sided manual duplex as specified in the production standard. Test EN-031/032 first to confirm feed/orientation, margins, legible labels and IPA, and no clipping. Record actual printer, driver, paper, settings, date, pages, outcome and defects; do not infer print acceptance from digital geometry.

## Remaining acceptance gates
- Independent complete dictionary/stress/compound/title IPA and connected-speech/listening checks, with supported variants retained.
- Exact GitHub binary delivery and canonical source pairing.
- Physical print evidence and final rights/visibility review.
- Update checkpoint and close VIS-04 only after applicable gates pass. Do not begin downstream task IDs before the handoff.

## VIS-04 independent dictionary review
Independent dictionary review batch 1 (2026-12-14): explicit UK IPA evidence for 42 distinct pairs (38 matches, four secondary-stress notation differences); nine prior targeted segment adjudications tracked separately, 80 pairs pending under the new ledger. All ten title IPAs examined (four direct, six component-only references), 30 connected-speech annotations textually reviewed and source-matched. No actual listening test. The ten local source blob IDs equal the remote draft IDs and original final PDF SHA-256 is unchanged. Preserve exact originals; assess the four optional stress notation improvements together after remaining dictionary review. No new remote binary or physical acceptance; VIS-04 remains open.

[Dictionary evidence ledger](VIS-04-DICTIONARY-REVIEW.json). Next: review only pending direct-reference rows, verify remaining whole-compound stress, then decide a single versioned notation revision if warranted. No further image generation or unchanged local staging tests needed.

## VIS-04 dictionary review batch 2
Dictionary batch 2: 59 new whole-entry UK IPA references (58 matches and one secondary-stress difference); remaining 21 entries have component/inflection segment evidence, not whole-entry stress verification. Cumulative 110/131 distinct pairs with direct or prior targeted evidence (177/200 occurrences); all 131 have segment evidence or derivation. Five secondary-stress differences and one Job interview title stress variant are recorded for a consolidated revision. Five titles still component-only. Source and PDF unchanged; listening, physical printing, canonical promotion and remote binary delivery remain open. VIS-04 not closed.

[Updated evidence ledger](VIS-04-DICTIONARY-REVIEW.json). Next: resolve remaining whole-entry or phrase-stress evidence, review prior nine segment adjudications for stress, decide revision policy, and address outstanding actual delivery/print gates. Do not repeat accepted visual production.

## VIS-04 — v1.1 revision and bounded editorial completion
VIS-04 local digital production and bounded editorial review are complete; v1.1 is a separate digitally validated candidate, not a released or canonical volume. All 131 distinct word–IPA pairs (200 occurrences), ten title IPAs and 30 connected-speech annotations have editorial decisions. Evidence: 104 direct whole-expression references plus nine prior targeted adjudications (113/131, covering 180/200 occurrences); 18 vocabulary entries and five titles retain explicit component/inflection-rule evidence, not whole-entry independent verification. Six stress notation changes across five pages; original v1.0 source/photo/PDF bytes preserved. v1.1 geometry 10/10, 30/30 merged raster comparisons, and 5/5 original unaffected pages pixel-identical; only six IPA strings differ in extracted teaching text. No new remote binary, physical-print, rights/distribution or independent listening acceptance. Preserve original acceptance requirements and do not count either version as durably delivered. No further scene generation or repeated broad dictionary searches without new evidence.

[v1.1 revision manifest](VIS-04-REVISION-v1.1.json) · [Updated language evidence](VIS-04-DICTIONARY-REVIEW.json).

### Version-aware delivery
`scripts/prepare_vis04_import.py` and the original delivery QA remain v1.0-specific; do not feed the v1.1 ZIP into that original manifest. v1.1 has its own 34-member archive and manifest. Verify the v1.1 archive SHA-256, CRC, exact ten photo/ten JSON/ten single-page PDF member hashes, the candidate full-PDF hash and exact source blob IDs in the v1.1 revision manifest. Before canonical promotion select one release candidate explicitly, review the actual print sample and rights/distribution evidence, then transfer its exact binaries to the verified target paths. Do not overwrite v1.0 originals or mix versioned source with the other PDF. No remote transfer claimed.


## v1.1 tested staging tool — current delivery entry point
v1.1 delivery preparation (2026-12-14): supplied 98,754,357-byte archive matches the revision manifest; 34/34 member Git blob IDs match, including the two scripts and QA record. New `scripts/prepare_vis04_v11_import.py` verifies the exact v1.1 ZIP, stages 21 proposed files and refuses wrong version, incorrect archive/member hashes and existing output. Local staged readback 21/21 passed. Tests used the local manifest projection cross-checked against all remote member IDs; this is not actual GitHub binary delivery. Current main still has ten v1.1 versioned JSONs and zero canonical photos/scenes/full PDFs for Volume 04. No new network/authenticated transfer channel or actual print/listening evidence. VIS-04 stays BLOCKED; do not repeat completed local checks without changed inputs. No downstream task started in this session.

```sh
python scripts/prepare_vis04_v11_import.py /path/to/Lingora_VIS-04_EN-031-040_v1.1_source.zip --manifest docs/VIS-04-REVISION-v1.1.json --output /path/to/new-vis04-v11-stage
```

Omit `--output` for verification only. Use a new staging directory; the script never pushes, promotes sources or changes existing files. The proposed canonical paths are listed with exact hashes in [v1.1 delivery QA](VIS-04-DELIVERY-v1.1-QA.json). Do not run the v1.0 tool on the v1.1 archive. A future authenticated delivery must verify actual remote paths and preserve both original versions. Physical print is still untested. If neither delivery nor acceptance evidence is available, leave this task blocked rather than generating more staging reports.
