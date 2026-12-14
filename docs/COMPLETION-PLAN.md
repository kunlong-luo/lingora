# Lingora completion plan — baseline 2026-12-13

## Scope and status
Target: 60 scenes, 6 ten-page A4 visual PDFs, 6 ten-page English-only speaking/IPA companions, 60 original/generated scene photographs, 60 canonical visual sources, 60 audio-script scene records, 300 approved MP3 tracks, durable release inventory. Curriculum contains 1200 vocabulary entries (not necessarily unique across scenes), 720 phrases, 360 sentences with IPA and speech notes, 180 grammar patterns, 180 adjective pairs, 240 preposition phrases. QR is optional, only after stable hosting. No new app, website, redesign or additional scene scope before v1 delivery.

Baseline main: 29f5a0b2a6965dbe49ef2ef9fe1cfe2d7792f1d1. Repository branch/PR inspection found only main and no open PRs; no active child chats are established by this inspection. Historical visuals 30/60, companion PDF coverage 10/60 (Volume 03), six additional draft companion scenes EN-007–012. 30 legacy text extracts, 7 historical Markdown notes, 3/60 canonical visual JSON, 3/60 photos in Git, 0/3 original full-volume visual PDFs in Git. 50/300 audio script roles drafted, 5/300 distinct Piper candidate roles technically verified (alternate eSpeak versions do not increase count), 0/300 audio accepted. No final six-volume release.

## Task register
Status: READY, BLOCKED, or DONE for the specific scope. Dates below are planning targets, not commitments or scheduled executions.

| ID | Owner | Scope / remaining quantity | Dependency | Status | Acceptance |
|---|---|---|---|---|---|
| RES-01 | RES | Recover original PDF/ZIP bytes, rights check | Raw access | BLOCKED | Original hashes verified; import 27 remaining original photos, 3 original full PDFs and recoverable scripts/ZIP inventory, or explicitly approve a separately versioned reconstruction |
| RES-02 | RES | EN-001–027 canonical visual sources | Original photos/geometry evidence | BLOCKED on full anchor recovery | 27 JSONs, exact label/number mapping, renderer and visual QA; may prepare partial text data without fabricated coordinates |
| EDU-01 | EDU | English-only EN-001–006 from notes | Existing notes/text | DONE | 6 full drafts, preserve original sentences |
| EDU-02 | EDU | EN-013–020 companion drafts | Existing text | DONE | 8 drafts, original sentences matched |
| EDU-03 | EDU | Review EN-001–020 including 6 existing drafts | EDU-01, EDU-02 | DONE | Dictionary/proofreading, 2 ten-page companion PDFs rendered and inspected |
| VIS-04 | VIS | EN-031–040 | Locked renderer | READY (partial) | 10 photos, canonical JSON, label/linguistic QA, 10-page PDF |
| VIS-05 | VIS | EN-041–050 | Locked renderer | READY | Same |
| VIS-06 | VIS | EN-051–060 | Locked renderer | READY | Same |
| EDU-04 | EDU | EN-031–040 companions | VIS-04 canonical text (per scene) | READY after text handoff | 10 reviewed companion pages |
| EDU-05 | EDU | EN-041–050 companions | VIS-05 canonical text (per scene) | READY after text handoff | 10 reviewed companion pages |
| EDU-06 | EDU | EN-051–060 companions | VIS-06 canonical text (per scene) | READY after text handoff | 10 reviewed companion pages |
| AUD-01 | AUD | Actual EN-021 listening review | Proficient listener | BLOCKED pending review | 5 track verdicts, voice/revision approved |
| AUD-02 | AUD | Volume 03 remaining 45 tracks + approve pilot | AUD-01 | BLOCKED | 50 accepted MP3s, manifests, actual listening |
| AUD-03 | AUD | EN-001–020 scripts (100 roles) and audio | Legacy text; AUD-01 for generation | READY for scripts | 20 source-matched scene scripts, 100 accepted MP3s after gate |
| AUD-04 | AUD | EN-031–060 scripts (150 roles) and audio | VIS canonical text; AUD-01 | READY after text handoff | 30 source-matched scene scripts, 150 accepted MP3s |
| QA-01 | Coordinator/RES | All 60 visual and companion pages + 300 tracks | Per-volume output | READY for existing material | Per-scene QA, 12 full PDFs, actual audio listening, physical duplex sample, no unreviewed items represented as approved |
| REL-01 | Coordinator | Six immutable release packages and manifest | QA-01, rights, durable storage | BLOCKED | Versioned stable files, verified hashes and download access; no temporary artifact presented as durable release |
| QR-01 | Coordinator | Optional 60 QR links | REL-01 stable hosting | Optional | Test links; omit rather than block v1 |

New scene workers write canonical visual source and photo only. EDU owns companion paths in all six volumes; AUD owns audio paths in all six volumes; RES handles historical visual/photo paths EN-001–030; coordinator owns shared documents, releases, integration and conflict resolution. Separate branches per batch (e.g. work/vis-en031-035, work/edu-en013-016), no force pushes. Existing accepted assets must remain unchanged. Recheck main at integration. Use docs/WORKSTREAMS.md for worker handoffs.

## Conditional schedule (not a background-work promise)
Assumptions: work is actively initiated each workday, 2–3 fully checked new visual scenes per productive day (30 new scenes = 10–15 productive visual days before retries), EDU and AUD receive scene text progressively, a proficient listener reviews the five pilot tracks promptly and participates in later audio review, original file access is restored or owner authorizes a separate reconstruction, and durable distribution is available. These are planning assumptions, not measured production throughput. Recalibrate after EN-031–035.

| Window | Milestone / target |
|---|---|
| Dec 13–16 | EDU-01 and EDU-02 drafts; VIS EN-031–035; AUD-01 listening gate + AUD-03 script work; RES recovery attempt |
| Dec 17–21 | VIS-04 and EDU-03/04; AUD-02 after pilot approval; RES original imports and structured sources if access restored |
| Dec 22–26 | VIS-05, EDU-05; AUD-03 and progressive AUD-04; per-volume review |
| Dec 27–31 | VIS-06, EDU-06, all audio candidate production and outstanding structured sources; content-completion target, not final acceptance |
| Jan 1–10, 2027 | Whole-curriculum language/audio/visual checks, physical print sample, fixes, durable release manifest and publication if all gates pass |

At 2 visual scenes/day, 15 active days are needed for visuals alone; at 3/day, 10. If actual throughput is 1/day, visuals alone require 30 productive days. Parallel chats help overlap independent work; they cannot remove access, generation quotas, review or release dependencies. No exact completion date is defensible until blockers are resolved. A full 60-scene release is conditional on recovered originals or approved replacements; no silent substitution. Prioritize a usable approved first-volume release where possible instead of waiting for all six.

## Progress metrics
Track each deliverable independently (draft, generated, technically verified, accepted, durably published); do not average percentages or inflate counts with alternative engines. Mark DONE only after evidence and actual remote paths are checked. For time forecasts, report productive-day throughput and active workdays; update target windows after the first 5-scene batch and each volume. An artifact expiry is not a release deadline; download/persist approved materials separately.

## Next concrete work
- Coordinator: use this plan as the task register; merge verified scoped PRs and update status only with evidence.
- VIS: resume EN-034–040; preserve fixed A4 template and EN-031–033 local checked originals.
- EDU: EDU-03 complete at editorial and digital PDF QA scope; EDU-04 awaits canonical VIS-04 text. See [EDU-03 handoff](handoffs/EDU-03.md).
- AUD: listen to the five EN-021 candidate tracks; separately prepare EN-001–020 source-matched audio scripts without batch generation.
- RES: recover original raw bytes; if denied, record blocker once and progress independent QA. No repeated identical searches or infrastructure work without new evidence.

## Latest execution status
EDU-01 DONE at defined draft scope; six new drafts, twelve total EN-001–012. No final PDF count change. Owner requests one task per session with commit and handoff; next EDU-02. Baseline dates remain planning targets, not new completion evidence.

EDU-02 DONE at defined draft scope: eight additional drafts, 20/20 EN-001–020 drafts, 48/48 source sentences matched. EDU-03 READY; no final PDF or accepted audio count change. See [handoff](handoffs/EDU-02.md).

EDU-03 DONE at editorial/technical PDF scope: two 10-page PDFs actual render and visual review passed, source and checksum evidence in [handoff](handoffs/EDU-03.md). Generated companion PDF coverage 30/60; final independent language and physical printing QA still pending. Next sequential ID: VIS-04. No audio/visual production status change.

VIS-04 remains READY (partial): EN-031–033: three independent local photorealistic scenes, anchored JSON, actual one-page PDFs and three-page preview checked. Ten teaching drafts in Git, three measured anchor sets. Seven independent photos and full ten-page PDF pending. Remote binary and canonical counts unchanged. Resume EN-034, not VIS-05 or EDU-04. No change to downstream task gates or conditional forecast; see [handoff](handoffs/VIS-04.md).

VIS-04 remains READY (partial). 2026-12-14: EN-034–040 editorially reviewed (140 proposed vocabulary entries, 84 phrases, 42 sentences and 21 connected-speech examples; original sentences and phrases preserved and speech examples source-matched). Selected Cambridge UK entries checked; not exhaustive. Three off-spec labelled worksheet images rejected. EN-031–033 exact main checker recovered and Git blob verified; 0.15 pt geometry and all nine 1.7x/2x/3x single-vs-combined raster comparisons passed. Previous checker differed only in CLI argument declaration line grouping. Local checked visual pages remain 3/10; seven independent photos, complete ten-page PDF and binary import pending. No change to downstream gates or forecast. Resume EN-034, or another remaining scene within VIS-04 if generation fails.

VIS-04 remains READY (partial). EN-031–034: four independent local photos, anchored JSON, actual one-page PDFs and four-page preview digitally checked. Ten draft records in Git, four measured anchor sets. Six photos and full ten-page PDF pending. Remote canonical and binary counts unchanged. Resume EN-035; do not start VIS-05 or EDU-04. Conditional schedule unchanged; no downstream gate passed.

VIS-04 remains READY (partial). EN-031–035: five independent local photorealistic scene images, anchored JSON, actual single-page PDFs and a five-page preview digitally checked. Ten draft records in Git, five measured anchor sets (100 items). Five photos and full ten-page PDF pending. Remote canonical and binary counts unchanged. Resume EN-036; do not start VIS-05 or EDU-04. Five-page digital milestone reached; observed work is split across repeated sessions and generation retries, not measured active production days. No evidence-based daily throughput estimate or revised completion date yet. Downstream gates unchanged.

VIS-04 remains READY (partial). EN-031–036: six independent local photos, anchored JSON, actual single-page PDFs and six-page preview digitally checked. Ten draft records in Git, six measured anchor sets (120 items). Four photos and full ten-page PDF pending. Remote canonical and binary counts unchanged. Resume EN-037; do not start VIS-05 or EDU-04. Downstream gates and conditional forecast unchanged.

VIS-04 remains READY (partial). EN-031–037: seven independent local photos, anchored JSON, actual single-page PDFs and seven-page preview digitally checked. Ten draft records in Git, seven measured anchor sets (140 items). Three photos and full ten-page PDF pending. Remote canonical and binary counts unchanged. Resume EN-038; do not start VIS-05 or EDU-04. Downstream gates and conditional forecast unchanged.
