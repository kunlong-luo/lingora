# EDU-03 — EN-001–020 companion review and compilation

Date: 2026-12-13. Base main `60e878dec06975d4ef2c65a6483f1a5897bbe27f`. Scoped build branch `work/edu03-render`, actual render commit `93ea3879d5152a86243dbe674a3af526abe9718a`. Main integration preserves original assets and copies only reviewed source changes, renderer, PDFs, QA data and shared documentation. Review branch is retained as evidence, not an active worker. No force-push.

## Language review

Reviewed all 120 source sentences, broad British IPA, 120 natural-speech examples/explanations, 60 grammar patterns and 120 substitutions from the twenty Markdown drafts. Original teaching sentences unchanged. Normalised literal matches to legacy visual text: 114/120 (EN-001 4/6, EN-002 4/6, EN-003 5/6, EN-004 5/6; all other scenes 6/6); all 36/36 sentences in historical notes EN-001–006 match, including the six interleaved visual-extract items. Original visual PDFs not available on main: actual photo/page match still pending.

Corrections: EN-006 weak some /səm/; EN-007 during /ˈdʒʊərɪŋ/ (Cambridge variant; previous /ˈdjʊərɪŋ/ also possible), possessive stress not mandatory; EN-009 linking /r/ in are‿on; EN-012/013/016/019 passenger vowel /ə/ aligns with Cambridge, /ɪ/ may occur in other accents; EN-013 clarify present-simple verb; EN-017 add are‿outside linking /r/ and weak /ər/ option. Retain EN-019 noun inside /ɪnˈsaɪd/. Broad IPA is illustrative; stress, weak forms and glides vary. Original spelling, punctuation and grammar examples retained except the documented explanation changes.

Dictionary evidence (Cambridge UK pronunciation results consulted, 2026-12-13; syllable separators omitted and non-rhotic final r omitted before consonants):
- [inside](https://dictionary.cambridge.org/pronunciation/english/inside)
- [double-decker](https://dictionary.cambridge.org/pronunciation/english/double-decker)
- [washing-machine](https://dictionary.cambridge.org/pronunciation/english/washing-machine)
- [passenger](https://dictionary.cambridge.org/pronunciation/english/passenger)
- [airer](https://dictionary.cambridge.org/pronunciation/english/airer)
- [dispenser](https://dictionary.cambridge.org/pronunciation/english/dispenser)
- [cafe](https://dictionary.cambridge.org/pronunciation/english/cafe)
- [during](https://dictionary.cambridge.org/pronunciation/english/during)
- [clothes](https://dictionary.cambridge.org/pronunciation/english/clothes)
- [fasten](https://dictionary.cambridge.org/pronunciation/english/fasten)
- [usually](https://dictionary.cambridge.org/pronunciation/english/usually)
- [underground](https://dictionary.cambridge.org/pronunciation/english/underground)
- [outside](https://dictionary.cambridge.org/pronunciation/english/outside)
- [wardrobe](https://dictionary.cambridge.org/pronunciation/english/wardrobe)
- [queuing](https://dictionary.cambridge.org/pronunciation/english/queuing)
- [remote-control](https://dictionary.cambridge.org/pronunciation/english/remote-control)
- [bedroom](https://dictionary.cambridge.org/pronunciation/english/bedroom)
- [kiosk](https://dictionary.cambridge.org/pronunciation/english/kiosk)
- [aisle](https://dictionary.cambridge.org/pronunciation/english/aisle)
- [microwave](https://dictionary.cambridge.org/pronunciation/english/microwave)
- [balcony](https://dictionary.cambridge.org/pronunciation/english/balcony)

Selected dictionary entries checked, not an exhaustive independent word-by-word dictionary audit of every token. Remaining words and sentence transcriptions have editorial review only; original page and proficient-listener verification remain QA-01 gates. No actual audio listening or physical printing performed.

## Actual PDF rendering and acceptance

- First [run 49117105150](https://github.com/kunlong-luo/lingora/actions/runs/49117105150) failed correctly on a 0.0874 pt card-height reserve shortfall in EN-001; corrected layout in `c957ff8710aba09c353b60a8130dc27c1ccaa1a3`.
- Second [run 49117167713](https://github.com/kunlong-luo/lingora/actions/runs/49117167713) completed successfully: ReportLab 4.4.4, PyMuPDF 1.26.5, Pillow 11.3.0, fonttools 4.59.2, DejaVu Sans regular/bold. Separate companion-specific layout uses standard palette and fixed 18 mm side margins; no visual template changes. A4 landscape, one scene per page, 10 pages each, vector text, unnumbered sentences.
- Script asserted exact parsed counts, glyph coverage in actual font cmap, fit within panels and safe bounding coordinates, 10 pages per PDF, expected page titles and every sentence/IPA/natural speech/note/grammar/substitution field present after extraction, embedded DejaVu font programs, no replacement characters, and rasterised all 20 pages using PyMuPDF at 1.8x. Source match counts recorded in [QA JSON](../EDU-03-QA.json).
- Retrieved and visually inspected all five actual 2×2 contact sheets from render commit: EN-001–004, 005–008, 009–012, 013–016, 017–020. All twenty page titles/sequence, text hierarchy, IPA glyphs, linking markers and margins visible; no visible clipping/overlap. Contact-sheet review is not a physical print test.
- Both PDF byte streams fetched from GitHub, independent SHA-256 calculated in connector runtime (algorithm tested against standard abc vector) and matched runner SHA-256 and exact Git blob ID/size. Local container could not resolve github.com, so build and visual review performed via remote runner and retrieved rendered images. No local PDF file claim.

| PDF | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| Volume 01 | 82602 | 52f8d69cc32a4cad0b2fea0da5ca24629a11ba2845d16daaf15c7acedfed2973 | 553d0d54bd065ee40b073e730a9497844de5cd20 |
| Volume 02 | 82962 | ab334941c45f1d14b686aa5cf1234a523bb7c132a83702eda35aca41dab2daf4 | 90d0122f5db9275a9a7df249096b78966c935e62 |

EDU-03 DONE at editorial review / actual PDF compilation and digital-layout QA scope. Generated companion PDF coverage 30/60 (including imported Volume 03). Not a final released or physically printed curriculum; final language/print/listening gates remain. No audio, photo or visual asset counts changed.

## Next session — VIS-04 only

Read AGENTS.md, PROGRESS.md, docs/COMPLETION-PLAN.md, docs/PRODUCTION-STANDARD.md, docs/RENDERER-QA.md and this handoff. Produce EN-031–040 using the locked visual renderer and independent scene photographs; validate actual source/labels, British IPA and visual geometry, render/inspect each page and ten-page volume PDF; commit verified output and update handoff. If unable to complete all ten, report actual partial progress without marking VIS-04 DONE. Do not start EDU-04 or audio generation in that session. Owner opens the next chat.
