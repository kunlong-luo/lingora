# Production standard — v1 baseline

## Locked print layout
A4 landscape 297 × 210 mm; left/right safe margins 18 mm, top/bottom 10 mm. Photo frame 190 × 126.67 mm, left 18 mm, top 27 mm. Fixed header, right-hand teaching modules and three bottom modules; use the recovered v1 renderer; see docs/RENDERER-QA.md for the fixed measured coordinates and regression evidence. Use navy #142D4E, blue #315780, pale #E7EDF4 and white; clear sans-serif type supporting IPA. Keep type sizes and geometry consistent; shorten text rather than change panel dimensions. Do not stretch photographs. 1536 × 1024 independent photorealistic assets (about 205 effective PPI at the fixed frame) are the accepted working baseline; native 300 PPI remains a quality target. Never upscale and claim native detail. PNG export target 3508 × 2480 pixels, 300 DPI; vector text in PDF. One scene per page; ten pages per volume; odd page front and next even page back. No Speaking Practice sentence numbering; retain scene and object identifiers.

## Teaching content
Per scene: 20 distinct practical visible vocabulary items with British IPA (13 direct labels and seven numbered photo anchors matched to the More vocabulary list); 12 everyday phrases; six natural sentences; three adjective pairs; four preposition phrases; three connected-speech examples in print; three Think in English prompts; a one-minute free speaking task.
Separate companion: six full sentence transcriptions, six natural speech annotations, three grammatical breakdowns and substitution exercises, linked to original sentences. English only. Use ‿ for linking, capitals for suggested stress, /ə/ for schwa, | for optional grouping; distinguish optional elision, weak forms and contractions from careful pronunciation. Never force deletion of sounds. Use reputable British English dictionaries for word IPA, document variants and any unverified entries.

## Audio
Five tracks per scene (50 per volume): vocabulary, everyday phrases, slow sentences, natural sentences and shadowing. English only; use same canonical text. Pilot and listen before batching. Record voice/engine, accent, speed, pauses and review status. MP3 is the intended delivery format. Do not call synthetic output native-quality without evidence. QR links optional, only after stable hosting is available.

## QA gate
Inspect actual source photo, each anchor, label collisions, text width, spelling, IPA, sentences, stress and weak forms. Confirm sequence, geometry, effective photo PPI, embedded fonts, no clipping and actual page rendering. Record which tools, pages and tests were used; distinguish visual/dictionary/physical print checks. Physical baseline: PdfCraft, A4 landscape, Actual size 100%, RGB, Normal, Plain, one-sided manual duplex; verify paper feed using a test sheet. A file is not accepted solely because it was generated.

## Tooling baseline
Use scripts/render_scene.py with canonical JSON and 1536 × 1024 RGB photo input. Use scripts/check_layout.py for structural preflight. Default heading/geometry tolerance 0.15 pt; the historical first volume may be checked with 0.25 pt, documenting the EN-005 deviation. This tolerance is not permission to move new layouts. Exact visual parity requires the same font and rendering library versions. Automated checks do not replace visual object-anchor review, dictionary verification or paper tests.
