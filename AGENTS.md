# AI collaboration instructions

## Start every session
1. Read README.md, PROGRESS.md, ROADMAP.md, docs/PRODUCTION-STANDARD.md, docs/ASSET-MANIFEST.md and CHANGELOG.md.
2. Inspect actual repository files and existing task status. Treat conversation-derived statuses as reported, not proof of assets on disk.
3. Select the next unfinished task. Do not regenerate accepted assets or redesign the locked template without owner approval.
4. Work in small verifiable batches. Render actual PDFs; review every label against its object and proofread English, British IPA, connected speech and grammar.
5. Record checks performed, issues found, remaining limitations, source files, paths and version. Update PROGRESS.md, manifest and CHANGELOG.md before committing. Never claim checks or uploads that did not occur.
6. Keep changes scoped; preserve accepted originals. Prefer an atomic commit or reviewable PR. Never force-push. Do not publish private or unlicensed content.

## Resume priority
Continue verified legacy binary import in batches; use the recovered portable renderer and complete missing structured scene sources. Then validate the audio sample, finish Volume 03 audio, backfill Volumes 01–02 companions and audio, and produce Volumes 04–06 using the same template. Owner may reprioritize.

## Output language
Learner-facing print and companion pages: English only, British spelling and IPA. Project communication may be in Chinese. Follow the production standard; no invented file links, placeholder photos or fictitious completion.

## Direct GitHub delivery (owner requirement)
- Every execution must begin with the current main branch and end with a verified GitHub commit for completed work. The owner does not want routine manual uploads.
- Commit actual source data, scripts, and reasonable-sized binary deliverables; prefer GitHub Releases or build artifacts for larger generated files when supported. Avoid repeated binary versions in ordinary Git history.
- A direct binary transfer is now proven: transfer exact bytes, create a Git blob, check its SHA-1 against the locally calculated Git blob ID, include it in an atomic commit, and verify the main-branch path. Check SHA-256 in the asset manifest as well. Do not commit intermediate transport encodings.
- Work in manageable batches; confirm each remote object exists before marking it uploaded. If an upload cannot be completed, retain the source and record the precise blocker; do not falsely claim a Release, ask the owner to perform routine uploads, or mark a missing binary complete.
- New visual scene production uses scripts/render_scene.py and scripts/check_layout.py. Read docs/RENDERER-QA.md for measured coordinates, regression evidence and the limits of the recovered template.

## Latest verified handoff
Read [remote build QA](docs/REMOTE-BUILD-QA.md): first remote preview artifact EN-028–030 is verified. Next priority is recovering/importing remaining original assets and structured sources; do not repeat initial artifact verification unless a new build needs it. Temporary artifacts do not count as durable releases.

Volume 03 draft audio scripts now exist; read [audio script QA](docs/AUDIO-SCRIPT-QA.md). If original binaries are inaccessible, advance independent text/QA tasks without changing the original-asset status. Do not confuse script completion with audio acceptance.

EN-021 has a reproducible offline synthetic pilot and technical QA. Read [audio pilot QA](docs/AUDIO-PILOT-QA.md); verify the remote audio artifact and select a natural en-GB voice before batch synthesis. Never count the robotic candidate as accepted audio.

Remote eSpeak artifact verified. Next read [neural pilot plan](docs/NEURAL-AUDIO-PILOT.md) and verify the Piper workflow's actual output before listening approval. No need to repeat the baseline download.

Neural pilot generation and independent technical QA now passed; do not repeat the initial download unless checking a new build. Review docs/EN-021-LISTENING-REVIEW.md for actual auditory acceptance; model revision/checksums are pinned. While listening approval is pending, advance independent companion/source recovery tasks rather than batch unapproved audio.

## Parallel sessions
See [workstream board](docs/WORKSTREAMS.md). Independent workers use scoped branches and handoff reports; only the coordinator updates shared progress, manifest and changelog. Do not imply that any worker is running unless a real session was started. Pinned Piper workflow run succeeded; listening still pending. EDU-03 has reviewed and compiled Volumes 01–02 companions; see docs/handoffs/EDU-03.md.

## Completion planning
Use [completion plan](docs/COMPLETION-PLAN.md) as the detailed task register. Worker scope clarified: EDU owns companions for all volumes, AUD owns audio for all volumes, VIS owns new visual scenes EN-031–060, RES historical visuals EN-001–030. Coordinator owns shared docs and releases. Targets are conditional planning dates, not automatic executions. Recalibrate after first five new scenes. Do not repeat solved infrastructure tasks or block unrelated deliverables.

## Single-task session mode (owner instruction)
Complete one task register ID per chat; verify deliverables, update status and handoff, commit, then stop. In a sequential coordinator session commit directly to main with expected-head check. For genuinely concurrent workers retain scoped branches/PRs. Give the next task ID and a copyable prompt for the owner to open a new chat; do not claim to open chats automatically. EDU-01 and EDU-02 complete at draft scope; EDU-03 complete at editorial and digital PDF QA scope. Next VIS-04. See docs/handoffs/EDU-03.md.

## VIS-04 blocked delivery state
VIS-04 remains BLOCKED on final delivery/physical evidence; local digital and bounded editorial work complete in v1.1. See latest status below.
Use [current handoff](docs/handoffs/VIS-04.md), [photo queue](docs/VIS-04-PHOTO-QUEUE.md), and [verified checkpoint](docs/VIS-04-CHECKPOINT.json). Preserve existing originals. Do not repeat solved checker recovery, fabricate progress from generated dashboard images, or claim a binary import until exact remote paths are verified. Earlier VIS-04 milestones remain in the handoff history and per-scene QA records.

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


VIS-04: tested v1.1 staging tool and [delivery QA](docs/VIS-04-DELIVERY-v1.1-QA.json) now available. Do not repeat unchanged staging, language checks, or visual production while the delivery/physical gates remain blocked. Resume only with new evidence; independent READY work remains subject to the task register and owner scope.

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

Current VIS-06 checkpoint: EN-051–057 digital samples complete; EN-057 source and exact photo/PDF blobs in Git draft paths. Continue EN-058 only; preserve all 45 previous ZIP members and check SHA-256. Do not repeat EN-051–057 generation. VIS-04 blocked, VIS-05 suspended unchanged. See [Checkpoint](docs/VIS-06-CHECKPOINT.json) · [EN-057 QA](docs/VIS-06-EN-057-QA.json) · [Handoff](docs/handoffs/VIS-06.md).

## VIS-06 — EN-058 Mobile phone shop, 2026-12-16

Current VIS-06 checkpoint: EN-051–058 digital samples complete; EN-057–058 sources and exact photo/PDF blobs in Git draft paths. Continue EN-059 only; preserve all 51 previous ZIP members and check SHA-256. Do not regenerate EN-051–058. VIS-04 blocked, VIS-05 suspended unchanged. See [Checkpoint](docs/VIS-06-CHECKPOINT.json) · [EN-058 QA](docs/VIS-06-EN-058-QA.json) · [Handoff](docs/handoffs/VIS-06.md).
