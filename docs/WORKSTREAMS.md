# Parallel workstreams — Lingora

Status: ready for independent ChatGPT project chats or other explicitly started workers. No worker sessions have been created by this document. The main coordinator owns shared status and integration.

| ID | Scope | Writable paths (worker branch) | Next action | State |
|---|---|---|---|---|
| VIS | Visual curriculum EN-031–060 | new visual scene/photo/PDF paths in volumes 04–06; not companion/audio paths | Produce EN-031 photo and canonical scene, render and inspect | Ready |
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
Owner requests one task ID per chat. After completion, commit verified output and update docs/handoffs/<task-id>.md and shared status as coordinator. Stop and give next-task prompt for a new owner-opened chat. Direct main only if no overlapping active worker, using expected-head update; otherwise follow branch/PR rules above. Current active ID: VIS-05 (bounded whole-volume language review); VIS-04 remains BLOCKED. No automatic chat creation implied.

## VIS-05 current execution — 2026-12-14
VIS-05 all ten local digital pages complete EN-041–050. Ten anchored drafts in Git; no prospective drafts remain. 200 vocabulary occurrences (159 distinct word–IPA pairs), 120 phrases, 60 sentences, 30 adjective pairs, 40 prepositions, 30 connected-speech examples, 30 questions, ten challenges. EN-050 retained all 20 prospective words; two flame-containing candidate images rejected; accepted daytime image no visible flame. Initial chair and groundsheet anchor occlusion corrected; final advisory zero warnings and actual Poppler 144 DPI inspected. Ten-page exact geometry, 30/30 single-to-merged raster comparisons, nine prior preview pages exact 2x pixel parity, all extracted teaching fields and embedded Noto Sans fonts used by text, all 30 connected-speech source matches passed. Prior 58-member ZIP verified; 57 non-preview members preserved; new 65-member archive CRC passed. Four historical near-label advisory warnings remain reviewed/accepted, no new ones. 34 historical selected dictionary/rule records gathered, not full independent IPA verification. Full bounded language review, physical print/listening, rights/release evidence and actual binary transfer still pending; no canonical promotion. VIS-04 stays BLOCKED. Next VIS-05 language review; do not start VIS-06 or EDU-05 automatically.

[Checkpoint](VIS-05-CHECKPOINT.json) · [Volume QA](VIS-05-VOLUME-QA.json) · [EN-050 QA](VIS-05-EN-050-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).
