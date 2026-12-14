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

VIS-04 is partially executed, not complete; read [VIS-04 handoff](docs/handoffs/VIS-04.md) and resume VIS-04 before starting VIS-05 or EDU-04. Ten teaching drafts are outside canonical build paths; EN-031–033 have actual local samples; resume EN-034. Do not treat generated summary graphics as evidence.

VIS-04 (2026-12-14): seven remaining teaching drafts editorially reviewed, no new photo or PDF accepted. Resume EN-034 using [photo queue](docs/VIS-04-PHOTO-QUEUE.md). Exact main checker recovered; do not repeat solved checker recovery. Remain within VIS-04.

VIS-04 latest continuation: four local checked sample pages EN-031–034; resume EN-035 using [photo queue](docs/VIS-04-PHOTO-QUEUE.md). Preserve originals and exact checker. Do not advance task ID or claim binary upload until verified.

VIS-04 latest: five local digitally checked samples EN-031–035; resume EN-036 using [photo queue](docs/VIS-04-PHOTO-QUEUE.md). Keep exact renderer/checker and originals. Do not advance task ID or claim remote binary delivery until verified.

VIS-04 latest: six local digitally checked samples EN-031–036; resume EN-037 using [photo queue](docs/VIS-04-PHOTO-QUEUE.md). Preserve originals and exact renderer/checker. Do not advance task ID or claim binary delivery until verified.

VIS-04 latest: seven local digitally checked samples EN-031–037; resume EN-038 using [photo queue](docs/VIS-04-PHOTO-QUEUE.md). Preserve originals and exact renderer/checker. Do not advance task ID or claim binary delivery until verified.
