# Parallel workstreams — Lingora

Status: ready for independent ChatGPT project chats or other explicitly started workers. No worker sessions have been created by this document. The main coordinator owns shared status and integration.

| ID | Scope | Writable paths (worker branch) | Next action | State |
|---|---|---|---|---|
| VIS | Visual curriculum EN-031–060 | new visual scene/photo/PDF paths in volumes 04–06; not companion/audio paths | VIS-06 EN-056 Post office, preserving EN-051–055 | Active |
| AUD | Audio EN-001–060 | audio/ paths in all volumes, audio scripts/workflows, audio-specific QA | Actual EN-021 listening review; prepare EN-001–020 scripts independently | Listening blocked; scripts ready |
| EDU | Companion EN-001–060 | companion directories in all volumes | EDU-04 after VIS-04 canonical text handoff | EDU-03 complete at editorial/digital PDF scope |
| RES | Legacy assets, integration QA | historical visual/photo paths EN-001–030, recovery-specific reports | Find original bytes; verify hashes before import | Blocked on raw access; other independent checks ready |

## Coordination rules
1. Start each chat by reading AGENTS.md, PROGRESS.md, this board, and the relevant production standard. Choose one ID and one small batch. Read current main and inspect existing files.
2. Use a unique branch such as work/edu-en013-016. Check active branches/PRs for overlaps before starting; do not overwrite another worker's work. Each worker changes only assigned files and its own evidence file (docs/handoffs/<task-id>.md); coordinator alone updates shared progress/manifest/changelog and merges. Never force-push. Do not create empty PRs.
3. Verify source matches and actual outputs. Preserve accepted original assets; distinguish drafts, technical verification, linguistic/listening acceptance, durable releases. If blocked, record exact blocker and choose an independent task. Do not repeat already verified work.
4. Each handoff includes task ID, base commit, branch/commit/PR, changed paths, tests and actual results, blockers, pending acceptance and next action. Coordinator rechecks main and integrates nonconflicting changes after review; update shared docs atomically. If direct main delivery is used in a single active session, use expected-head checks.
5. The workstream states describe readiness, not running agents. Users may launch separate chats in the English project; no automatic session creation or background execution is implied.

## Copyable worker prompt
Continue Lingora task <ID> from https://github.com/kunlong-luo/lingora. Read AGENTS.md, PROGRESS.md, docs/WORKSTREAMS.md and the production standard. Work only on assigned paths on a separate branch, verify actual artifacts, commit and open a reviewable PR, write a handoff report. Do not alter shared project status or claim unfinished checks as complete.

Task IDs, dates and detailed acceptance: [completion plan](COMPLETION-PLAN.md). VIS hands off canonical text per scene to EDU and AUD; no conflicting ownership of companion/audio paths. The coordinator integrates and controls release scope.

## Sequential handoff
Owner requests one task ID per chat. After completion, commit verified output and update docs/handoffs/<task-id>.md and shared status as coordinator. Stop and give next-task prompt for a new owner-opened chat. Direct main only if no overlapping active worker, using expected-head update; otherwise follow branch/PR rules above. Current active ID: VIS-06 (EN-051–055 local samples complete; EN-056 next); VIS-05 SUSPENDED/BLOCKED by owner; VIS-04 remains BLOCKED. No automatic chat creation implied.

## VIS-05 current execution — 2026-12-14
VIS-05 ten local digital pages complete; bounded editorial language review and separately versioned v1.1 candidate complete. All 159 distinct vocabulary pairs (200 occurrences) screened with eSpeak en-gb: 145 normalized segment matches, 14 differences individually adjudicated using recorded dictionary evidence. 57 whole-entry reference records (72 occurrences) include historical VIS-04/VIS-05 evidence; 17 newly retrieved/rechecked entries this session. Other 102 pairs retained after machine screening and editorial review, not independent whole-entry/stress verification. Ten title IPAs, 120 phrases, 60 sentences, 30 connected-speech annotations and remaining teaching fields reviewed editorially; no listening or CEFR certification. Four secondary-stress refinements (resistance band, cool box, guy rope, tent peg) in EN-042/050; original version and all photos retained. Two pages re-rendered and visually inspected; 8/8 other pages exact pixel parity, 30/30 single-to-merged parity, 10/10 fixed geometry, extracted text differs only by four IPA substitutions. Four previously reviewed near-label warnings remain; no new warnings. v1.1 has a 35-member local archive with exact manifest. Ten versioned source JSONs under revisions/v1.1/scenes, no canonical promotion. Actual binary delivery, physical print, applicable independent listening and rights/release evidence still pending; independent reference coverage incomplete. VIS-04 remains BLOCKED. No repeat of unchanged segment checks or image production; next VIS-05 action should address the outstanding evidence/delivery gates.

[Language register](VIS-05-DICTIONARY-REVIEW.json) · [Revision manifest](VIS-05-REVISION-v1.1.json) · [Checkpoint](VIS-05-CHECKPOINT.json).

## VIS-05 — reconciled language evidence status

VIS-05 language evidence batch 2 reconciled: 88/159 complete-entry reference records (113/200 occurrences), up from 57; 31 unique added across two concurrent evidence batches. Seven additional component/lemma-only records (not whole-entry coverage); 71 lack whole-entry evidence, 64 lack either type of explicit reference record. Eight of ten titles have direct evidence, two component-only. Seven stress proposals on EN-042, EN-044, EN-045 and EN-046 (including beach umbrella as an alternative phrase stress requiring adjudication); all seven preconditions matched exact v1.1 source blobs. No new PDF or source revision rendered; preserve original and v1.1. Main changed during execution; merged evidence without overwriting the concurrent commit. Next finish finite remaining reference register, consolidate a single revision, then actual release/print/listening/rights/transfer gates. VIS-04 remains BLOCKED; no new scene or task.

[Language register](VIS-05-DICTIONARY-REVIEW.json) · [Proposal queue](VIS-05-IPA-PROPOSALS.json) · [Checkpoint](VIS-05-CHECKPOINT.json).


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
