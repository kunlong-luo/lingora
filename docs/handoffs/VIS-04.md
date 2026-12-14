# VIS-04 — partial, 2026-12-13

Base main `48088488610e0aefdad63bc51d6d1bc6222553f2`. Scope EN-031–040 only. VIS-04 remains READY to resume; not DONE. No VIS-05, EDU-04 or audio task was started.

## Current state — resume EN-035

EN-031–033: three independent local photorealistic scenes, anchored JSON, actual one-page PDFs and three-page preview checked. Ten teaching drafts in Git, three measured anchor sets. Seven independent photos and full ten-page PDF pending. Remote binary and canonical counts unchanged. Resume EN-034, not VIS-05 or EDU-04.

Current local bundle `Lingora_VIS-04_EN-031-033_samples.zip` (18 files, ZIP integrity test passed). Current preview `Lingora_Volume-04_EN-031-033_Preview_A4.pdf` (3 pages). EN-033 exact local source and asset hashes: [QA](../VIS-04-EN-033-QA.json). Prior samples below are historical execution records, not current counts.

## Actual local output

EN-031 Office: independently AI-generated photorealistic RGB PNG, 1536 × 1024, original bytes retained; 20 visible vocabulary terms (13 direct labels, 7 numbered anchors), 12 phrases, 6 sentences, 3 adjective pairs, 4 prepositions, 3 connected-speech examples, 3 questions and challenge. Actual one-page A4 landscape PDF rendered with a local text copy of main's v1 renderer; no intentional template change. Structural preflight reproduced the repository coordinate checks at 0.15 pt: page, one image at fixed frame, seven headings and safe text bounds passed. PyMuPDF 2x raster visually inspected: all 20 anchors point to the intended objects, labels do not overlap, no visible clipping; exact teaching text extraction and embedded Noto Sans fonts checked. Approx. 205 effective PPI, not native 300. Physical print not tested.

Selected Cambridge UK entries checked: [bookcase](https://dictionary.cambridge.org/pronunciation/english/bookcase), [filing cabinet](https://dictionary.cambridge.org/pronunciation/english/filing-cabinet), [noticeboard](https://dictionary.cambridge.org/pronunciation/english/noticeboard), [ring binder](https://dictionary.cambridge.org/pronunciation/english/ring-binder), [wastepaper basket](https://dictionary.cambridge.org/dictionary/english/wastepaper-basket) (UK wastepaper bin variant). Editorial review, not exhaustive independent dictionary QA.

| Local asset | Bytes | SHA-256 | Git blob ID calculated locally (not uploaded) |
|---|---:|---|---|
| EN-031.png | 2704245 | 554e62ab518cb0dfe03319c1c66d206f216f63aef1d6e1efc18cde9ad2b63ef6 | 8e3ff2906f2244aadec5ba0c67e159b98316f32e |
| EN-031.pdf | 4562428 | afa29c0bd0703dff1970e38d7758c04bf7de41cd7cae6480c7f4701408846508 | 482a4bbb4003365d397cd0d314aeebd54f1b8523 |
| EN-031.json | 2244 | ac3ef900a899be351a99f4cef1c87654ea2357ae74882b84053497435bf1ee70 | 641b9537169369a9a0fa42611ffd878283afe9c1 |

Local sample bundle: Lingora_VIS-04_EN-031_sample.zip (original photo, JSON, PDF, raster preview, QA JSON). Local container DNS cannot resolve github.com. GitHub connector accepts text/base64 content, not local file references; exact binary transfer unavailable in this session. No claim of remote binary import. No manual owner upload requested. No additional license asserted; generated photo is not a camera original.

## Draft source delivery

All ten scene source drafts are under `volumes/volume-04-work-and-study/drafts/`, deliberately outside `scenes/` to avoid triggering builds without actual photos. EN-031 includes measured anchors; EN-032–040 include prospective vocabulary with broad British IPA, photo brief and all teaching sections, structurally checked for counts and distinct words, but not yet matched to actual photographs or independently dictionary-reviewed. Do not treat the nine records as canonical or as nine generated pages. Replace proposed words if they are not visible, add actual measured anchors, then promote JSON and matching PNG together.

Batch image generation produced unrelated portrait teaching posters instead of independent 3:2 photos. Single-scene retry produced a misleading project-completion collage with fictitious Git/QA assertions. These rejected images are NOT stored, used or accepted as project deliverables. No fabricated commit/PR or QA.

## Resume VIS-04 only

1. Recover exact EN-031–033 original bytes from latest sample bundle if needed; verify against prior SHA-256 and Git blob IDs before direct binary import. If unavailable, record blocker; never silently substitute a different image.
2. Generate EN-034–040 one at a time from scene-specific briefs; require independent 1536×1024 RGB photo, no overlays. Inspect actual photo before creating anchors. Do not batch through an image generator that emits posters.
3. Promote each matched source/photo pair, render using main scripts, run check_layout.py, inspect all 20 anchors, text, IPA and actual page. Build/inspect ten-page A4 landscape PDF with sequence EN-031–040.
4. Verify remote objects and update manifest, progress, changelog and handoff. Keep VIS-04 open until ten photos, ten canonical JSONs and actual ten-page PDF pass digital QA. Physical print and comprehensive independent dictionary QA remain explicit gates. EDU-04 only after canonical text handoff; do not move to VIS-05 yet.

## VIS-04 continuation — EN-032 local sample
EN-031 original photo, PDF and JSON were recovered unchanged; all three SHA-256 and Git blob IDs matched the previous handoff. EN-032 Meeting room now has an independent generated 1536 × 1024 RGB photo, anchored teaching JSON and actual A4 sample, using the unchanged renderer (local renderer blob matched main). After visual review, corrected a hidden meeting-table anchor, renamed folder to ring binder, and clarified suggested sentence stress. Both pages pass reproduced repository geometry checks at 0.15 pt. A two-page preview preserves both single-page 2x raster outputs exactly; all EN-032 teaching fields extracted, embedded fonts checked. See [EN-032 QA](../VIS-04-EN-032-QA.json) for exact local binary hashes. EN-032 draft Git blob equals local render input. No new comprehensive independent dictionary or physical-print QA. EN-033 image attempts returned incorrect labelled Office posters, excluded. Local DNS still cannot resolve GitHub; no binary transfer claimed. Two local verified samples, ten draft records, eight remaining independent photos. Remote canonical and binary counts unchanged. Resume VIS-04 at EN-033; recover/upload EN-031–032 exact bytes before promotion. Local bundle: Lingora_VIS-04_EN-031-032_samples.zip; two-page PDF is a preview, not completed Volume 04.

## VIS-04 continuation — EN-033 local sample
EN-033 Developer workspace generated as independent 1536×1024 RGB photo. All 20 anchors visually checked, final page rendered in Poppler and PyMuPDF, selected Cambridge entries checked and mouse mat secondary stress added. All 3 page geometry and 2x raster parity checks passed; all prior local photo/JSON/PDF hashes matched. Exact renderer source matched main, local reproduced checker blob differs from main. Two EN-034 attempts returned an incorrect lesson poster and a misleading completion graphic; both rejected. Local network still cannot resolve github.com; no new binary transfer method available. No claimed upload, physical print, or full-volume acceptance. Resume EN-034.

## 2026-12-14 — Draft review and exact checker revalidation
2026-12-14: EN-034–040 editorially reviewed (140 proposed vocabulary entries, 84 phrases, 42 sentences and 21 connected-speech examples; original sentences and phrases preserved and speech examples source-matched). Selected Cambridge UK entries checked; not exhaustive. Three off-spec labelled worksheet images rejected. EN-031–033 exact main checker recovered and Git blob verified; 0.15 pt geometry and all nine 1.7x/2x/3x single-vs-combined raster comparisons passed. Previous checker differed only in CLI argument declaration line grouping. Local checked visual pages remain 3/10; seven independent photos, complete ten-page PDF and binary import pending.
Use [photo queue](../VIS-04-PHOTO-QUEUE.md) and [review evidence](../VIS-04-DRAFT-REVIEW.json). Keep existing three-page bundle. Do not repeat checker recovery. Generate one independent raw photo per remaining scene; reject educational overlays and keep draft outside canonical path until paired with verified photo. No VIS-05, EDU-04 or audio work started. No remote binary claimed.

## Latest continuation — EN-034 local sample
EN-031–034: four independent local photos, anchored JSON, actual one-page PDFs and four-page preview digitally checked. Ten draft records in Git, four measured anchor sets. Six photos and full ten-page PDF pending. Remote canonical and binary counts unchanged. Resume EN-035; do not start VIS-05 or EDU-04.
EN-034 Server room: generated an independent 1536×1024 RGB original; retained all 12 phrases and six sentences, adapted visible object vocabulary and prepositions. Initial render rejected security camera IPA width, shortened to camera without changing template. British extension lead verified alongside selected Cambridge entries. Actual final Poppler render inspected; exact renderer/checker blobs matched main; 0.15 pt geometry, teaching-text extraction and embedded font checks passed. All nine prior source/photo/PDF SHA-256 matched; twelve single-to-combined RGB comparisons passed at 1.7x, 2x, 3x. Local bundle Lingora_VIS-04_EN-031-034_samples.zip (24 entries; ZIP integrity passed); preview Lingora_Volume-04_EN-031-034_Preview_A4.pdf. No new remote photo/PDF import: local GitHub DNS still unavailable and connector accepts text/base64, not local file references. No exhaustive dictionary review or physical print. [QA](../VIS-04-EN-034-QA.json). Use [photo queue](../VIS-04-PHOTO-QUEUE.md) for EN-035–040. Earlier entries are historical, not current status.
