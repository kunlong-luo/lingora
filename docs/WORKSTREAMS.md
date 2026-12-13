# Parallel workstreams — Lingora

Status: ready for independent ChatGPT project chats or other explicitly started workers. No worker sessions have been created by this document. The main coordinator owns shared status and integration.

| ID | Scope | Writable paths (worker branch) | Next action | State |
|---|---|---|---|---|
| VIS | Visual curriculum EN-031–060 | new visual scene/photo/PDF paths in volumes 04–06; not companion/audio paths | Produce EN-031 photo and canonical scene, render and inspect | Ready |
| AUD | Audio EN-001–060 | audio/ paths in all volumes, audio scripts/workflows, audio-specific QA | Actual EN-021 listening review; prepare EN-001–020 scripts independently | Listening blocked; scripts ready |
| EDU | Companion EN-001–060 | companion directories in all volumes | EDU-03 review EN-001–020 and compile two companion PDFs; new volumes after canonical text handoff | Ready; EN-001–020 drafts completed |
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
Owner requests one task ID per chat. After completion, commit verified output and update docs/handoffs/<task-id>.md and shared status as coordinator. Stop and give next-task prompt for a new owner-opened chat. Direct main only if no overlapping active worker, using expected-head update; otherwise follow branch/PR rules above. Current next ID: EDU-03. No automatic chat creation implied.
