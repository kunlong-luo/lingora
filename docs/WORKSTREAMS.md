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
Owner requests one task ID per chat. After completion, commit verified output and update docs/handoffs/<task-id>.md and shared status as coordinator. Stop and give next-task prompt for a new owner-opened chat. Direct main only if no overlapping active worker, using expected-head update; otherwise follow branch/PR rules above. Current active ID: VIS-05 (resume EN-050); VIS-04 remains BLOCKED. No automatic chat creation implied.

## VIS-05 current execution — 2026-12-14
VIS-05 active (partial): nine actual locally rendered and digitally checked pages EN-041–049; ten teaching drafts in Git (nine anchored, one prospective), 180 measured vocabulary anchors, 108 phrases, 54 sentences. EN-049 uses an independent generated 1536×1024 RGB zoo image, not a named real zoo. All 20 prospective vocabulary items, phrases, sentences and connected speech retained. Giraffe label moved clear of head; enclosure anchor refined to habitat ground; third question and challenge shortened. Advisory zero warnings, actual Poppler 144 DPI visual inspection, 0.15 pt geometry, teaching text extraction, embedded Noto Sans fonts and 27 raster comparisons passed. Prior 52-member ZIP verified, 51 non-preview members preserved; new 58-member archive CRC passed. Selected Cambridge UK IPA for giraffe, zebra and enclosure recorded. Resume EN-050 Campsite. Whole-volume independent dictionary/listening/physical acceptance and remote binary delivery remain pending. VIS-04 remains BLOCKED; remote canonical and audio counts unchanged.

[Checkpoint](VIS-05-CHECKPOINT.json) · [EN-049 QA](VIS-05-EN-049-QA.json) · [Photo queue](VIS-05-PHOTO-QUEUE.md) · [Handoff](handoffs/VIS-05.md).
