# Lingora

**See. Listen. Speak. Think.**

Lingora (formerly Real-Life English) is a British English immersive learning curriculum built around 60 realistic everyday scenes, initially for A1–A2 learners.

## Start here

- [Completion plan](docs/COMPLETION-PLAN.md): remaining task IDs, dependencies, acceptance gates and conditional target windows.

- [Parallel workstreams](docs/WORKSTREAMS.md): task ownership and integration rules.
- [AGENTS.md](AGENTS.md): instructions for AI collaborators and handoffs.
- [PROGRESS.md](PROGRESS.md): per-scene status and next tasks.
- [ROADMAP.md](ROADMAP.md): six-volume curriculum and delivery plan.
- [Production standard](docs/PRODUCTION-STANDARD.md): fixed print, teaching, audio and quality standards.
- [Asset manifest](docs/ASSET-MANIFEST.md): legacy resource import and verification status.
- [CHANGELOG.md](CHANGELOG.md): recorded changes.

## Deliverables

Each volume contains 10 scenes, a 10-page A4 landscape visual PDF, a separate 10-page speaking/IPA companion, structured study notes, original photographs and eventually 50 audio tracks. No placeholder or unverified asset counts as an accepted release.

Project documentation is public at initialization. Review visibility, asset rights and distribution permissions before publishing binary materials. No license is granted by this README.

## Reproducible visual pages
EN-028–030 have verified structured JSON, original photos and a portable renderer in Git. See [build instructions](scripts/README.md) and [renderer QA](docs/RENDERER-QA.md). Volume 03 companion PDF and EN-021 listening demo are also in Git; see the asset manifest for exact paths. Full-volume print PDFs and other original photos are not yet remotely imported.

The first remote build has produced and passed independent checks of three temporary PDF previews. See [remote build QA](docs/REMOTE-BUILD-QA.md) for the artifact, hashes, expiry and outstanding acceptance gates.

Volume 03 now has draft [audio track scripts](volumes/volume-03-shopping-and-dining/audio/track-scripts.json) for all ten scenes; [audio script QA](docs/AUDIO-SCRIPT-QA.md) records the source checks and pilot gate. These are not generated MP3s.

The first five EN-021 offline audio candidates have been generated locally and technically checked. See [audio candidate QA](docs/AUDIO-PILOT-QA.md); the synthetic baseline is not approved teaching audio.

The five offline candidates are now verified in GitHub Actions. A separate [Piper neural candidate](docs/NEURAL-AUDIO-PILOT.md) has produced five independently verified MP3s. [Listening review](docs/EN-021-LISTENING-REVIEW.md) is pending. Both engines cover the same five track roles, not ten accepted curriculum tracks.

Six new English-only speaking/IPA companion drafts cover EN-007–012. These are not yet dictionary-reviewed or compiled PDFs.

EDU-01: six English-only companion drafts EN-001–006 recovered from historical notes; twelve new companion drafts now cover EN-001–012. See [handoff](docs/handoffs/EDU-01.md). Next task EDU-02.

EDU-02: eight additional EN-013–020 speaking/IPA drafts; all 20 scenes in Volumes 01–02 have companion Markdown drafts. See [handoff](docs/handoffs/EDU-02.md). Next EDU-03: linguistic review and two print-ready companion PDFs, subject to QA.

EDU-03: EN-001–020 reviewed and compiled into two actual ten-page English-only A4 landscape PDFs. Digital QA and checksums passed; original visual-page verification, comprehensive independent dictionary/listening and physical-print checks remain. See [EDU-03 handoff](docs/handoffs/EDU-03.md) and [QA data](docs/EDU-03-QA.json). Next VIS-04.

## Volume 04 — blocked delivery history

VIS-04 remains BLOCKED on final delivery/physical evidence; local digital and bounded editorial work complete in v1.1. See latest status below.

[Current handoff](docs/handoffs/VIS-04.md) · [Checkpoint manifest](docs/VIS-04-CHECKPOINT.json) · [Photo queue](docs/VIS-04-PHOTO-QUEUE.md). Historical execution details are retained in the handoff and CHANGELOG.

## VIS-04 final acceptance preparation
VIS-04 final acceptance continuation: verified the exact complete 62-member bundle, 33 checkpoint asset identities and ten-page geometry. Screened 200 vocabulary occurrences (131 unique pairs) against eSpeak UK; 122 normalized segment matches and nine differences adjudicated with selected dictionaries. All 30 connected-speech examples matched source sentences. Added repeatable offline staging tool; 21 proposed files pushed to an isolated local bare Git repository and read back with exact hashes. This is not GitHub binary delivery. All original assets unchanged. Full independent language, physical print and actual binary upload remain pending.

See [delivery runbook](docs/VIS-04-DELIVERY.md), [language screening](docs/VIS-04-LANGUAGE-SCREENING.json) and [delivery QA](docs/VIS-04-DELIVERY-QA.json).

## VIS-04 independent dictionary review
Independent dictionary review batch 1 (2026-12-14): 42 of 131 distinct word–IPA pairs obtained explicit UK dictionary evidence in this batch; 38 match after normalising syllable separators and conditional final r, four differ only by omitted secondary stress (hard hat, newspaper, pencil case, screwdriver). Nine previously adjudicated segment differences tracked separately, 80 pairs still pending under the new evidence ledger. All 10 titles reviewed: four whole-title references, six component-only reviews; whole-compound stress remains open for six. All 30 connected-speech annotations reviewed textually with source-sentence checks; no listening test. Ten local source blob IDs match remote drafts and complete PDF SHA-256 remains unchanged. Preserve originals; consider consolidated notation revision after full review. No actual binary upload or physical print. VIS-04 remains open.

[Dictionary evidence ledger](docs/VIS-04-DICTIONARY-REVIEW.json). Continue only the pending evidence rows; do not restart image production or unchanged staging tests.

## VIS-04 dictionary review batch 2
Independent dictionary review batch 2 (2026-12-14): of the 80 previously pending pairs, 59 obtained explicit whole-entry UK IPA (58 matches, one secondary-stress difference: indicator light), and 21 obtained component or regular-inflection segment evidence only. Cumulative 110/131 distinct pairs have direct or prior targeted evidence, covering 177/200 occurrences; 96 reference matches, five secondary-stress notation differences, nine prior targeted adjudications. All 131 pairs have segment evidence or derivation, not complete phrase-level stress acceptance. The remaining 21 whole-entry references and five component-only titles remain open; Job interview now has a Collins whole-phrase reference with different stress allocation. Preserve original source/PDF bytes; decide a consolidated notation revision only after remaining review. No new audio/listening, binary delivery or physical print acceptance. VIS-04 remains open.

[Updated evidence ledger](docs/VIS-04-DICTIONARY-REVIEW.json). Continue the remaining whole-entry/phrase-stress checks rather than repeating accepted image production or unchanged staging tests.

## VIS-04 — v1.1 revision and bounded editorial completion
VIS-04 — current status (2026-12-14): local digital production and bounded editorial language review complete; separately versioned v1.1 candidate digitally validated. All 131 distinct vocabulary pairs (200 occurrences), all ten title IPAs and 30 connected-speech notes have editorial decisions. 104 whole-expression direct references plus nine prior targeted adjudications (113/131, 180/200 occurrences); 18 entries and five titles rely on component/inflection evidence and general stress guidance, not full-entry independent verification. Six stress-notation revisions on five pages; all photos, anchors and original v1.0 files preserved. v1.1 ten-page geometry and 30 raster parity checks passed, five unaffected pages exactly pixel-identical, revised teaching text differs only by six IPA substitutions. Versioned source snapshot under volumes/volume-04-work-and-study/revisions/v1.1/scenes/; still not canonical paired assets. Neither version has verified remote photo/PDF binaries. Actual print, distribution/rights and independent listening as applicable remain pending. Task remains open/blocked on release evidence; no further image production or repeated general dictionary searches without new evidence.

[v1.1 revision manifest](docs/VIS-04-REVISION-v1.1.json) · [language evidence](docs/VIS-04-DICTIONARY-REVIEW.json) · [delivery runbook](docs/VIS-04-DELIVERY.md).


VIS-04 v1.1 delivery preparation complete at local scope; see [current runbook](docs/VIS-04-DELIVERY.md) and [delivery QA](docs/VIS-04-DELIVERY-v1.1-QA.json). Actual binary delivery remains blocked.

## VIS-05 current execution — 2026-12-14
VIS-05 ten local digital pages complete; bounded editorial language review and separately versioned v1.1 candidate complete. All 159 distinct vocabulary pairs (200 occurrences) screened with eSpeak en-gb: 145 normalized segment matches, 14 differences individually adjudicated using recorded dictionary evidence. 57 whole-entry reference records (72 occurrences) include historical VIS-04/VIS-05 evidence; 17 newly retrieved/rechecked entries this session. Other 102 pairs retained after machine screening and editorial review, not independent whole-entry/stress verification. Ten title IPAs, 120 phrases, 60 sentences, 30 connected-speech annotations and remaining teaching fields reviewed editorially; no listening or CEFR certification. Four secondary-stress refinements (resistance band, cool box, guy rope, tent peg) in EN-042/050; original version and all photos retained. Two pages re-rendered and visually inspected; 8/8 other pages exact pixel parity, 30/30 single-to-merged parity, 10/10 fixed geometry, extracted text differs only by four IPA substitutions. Four previously reviewed near-label warnings remain; no new warnings. v1.1 has a 35-member local archive with exact manifest. Ten versioned source JSONs under revisions/v1.1/scenes, no canonical promotion. Actual binary delivery, physical print, applicable independent listening and rights/release evidence still pending; independent reference coverage incomplete. VIS-04 remains BLOCKED. No repeat of unchanged segment checks or image production; next VIS-05 action should address the outstanding evidence/delivery gates.

[Language register](docs/VIS-05-DICTIONARY-REVIEW.json) · [Revision manifest](docs/VIS-05-REVISION-v1.1.json) · [Checkpoint](docs/VIS-05-CHECKPOINT.json).

## VIS-05 — reconciled language evidence status

VIS-05 language evidence batch 2 reconciled: 88/159 complete-entry reference records (113/200 occurrences), up from 57; 31 unique added across two concurrent evidence batches. Seven additional component/lemma-only records (not whole-entry coverage); 71 lack whole-entry evidence, 64 lack either type of explicit reference record. Eight of ten titles have direct evidence, two component-only. Seven stress proposals on EN-042, EN-044, EN-045 and EN-046 (including beach umbrella as an alternative phrase stress requiring adjudication); all seven preconditions matched exact v1.1 source blobs. No new PDF or source revision rendered; preserve original and v1.1. Main changed during execution; merged evidence without overwriting the concurrent commit. Next finish finite remaining reference register, consolidate a single revision, then actual release/print/listening/rights/transfer gates. VIS-04 remains BLOCKED; no new scene or task.

[Language register](docs/VIS-05-DICTIONARY-REVIEW.json) · [Proposal queue](docs/VIS-05-IPA-PROPOSALS.json) · [Checkpoint](docs/VIS-05-CHECKPOINT.json).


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

Volume 06 digital sample coverage is 7/10; the broader curriculum has 57/60 reported visual scenes (not released or all independently accepted). EN-057 is digitally reviewed; its draft JSON, photo and single-page PDF are in Git. Exact seven-scene package and preview are saved in the owner's Library. Next EN-058. [Checkpoint](docs/VIS-06-CHECKPOINT.json) · [EN-057 QA](docs/VIS-06-EN-057-QA.json) · [Handoff](docs/handoffs/VIS-06.md).

## VIS-06 — EN-058 Mobile phone shop, 2026-12-16

Volume 06 digital sample coverage is 8/10; the broader curriculum has 58/60 reported visual scenes (not released or all independently accepted). EN-057–058 draft JSON, photos and single-page PDFs are in Git. Exact eight-scene package and preview saved and read back in the owner's Library. Next EN-059. [Checkpoint](docs/VIS-06-CHECKPOINT.json) · [EN-058 QA](docs/VIS-06-EN-058-QA.json) · [Handoff](docs/handoffs/VIS-06.md).
