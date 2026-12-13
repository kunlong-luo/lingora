# Legacy material recovery — 2026-12-12

The three original visual PDFs were recovered, opened and verified to have 10 A4 landscape pages each, with identifiers EN-001–030 in order. Every embedded photo is 1536 × 1024 and exactly matches a recovered original PNG by decoded pixel SHA-256.

## In Git
- 30 per-page text extracts from the current visual PDFs, normalised for whitespace only. These are legacy source extracts, not canonical structured scene data: layout reading order must be reviewed.
- Seven recovered Markdown note files: EN-001–006 and Volume 03 companion.
- The archive inventory and original PDF checksums below.

## Recovered locally, not uploaded
The archive `Lingora-Legacy-Assets.zip` (248651285 bytes; SHA-256 `6615331e17ab7a01ab26450e7da60931488fd800fca489ff9182a3ea4d82044d`) was constructed and CRC-tested; its 77 manifest-listed assets were individually SHA-256 verified. It contains the three original PDFs, 30 exact original photographs, 30 page-text extracts, seven original Markdown notes, Volume 03 companion PDF, one EN-021 MP3 demo, four historical scripts and the pre-polish Volume 03 PDF dependency. Its text notes and PDF extracts are retained as locally recovered files; Git text was imported through text extraction, so byte equality is not asserted for Git text.

| Original PDF | Bytes | SHA-256 |
|---|---:|---|
| Volume 01 Final | 49752877 | 518e95f5640f32d830bfd069c75eb0e9ce8f49d6a303b660bc183be6703aff77 |
| Volume 02 Revised | 48698518 | 34c8d0fa0a061ea8c8038c8172399bac719158b64892ea158be4604c875394f6 |
| Volume 03 Polished | 52198456 | 988be6f79f4b30871e70bc74377e25ee2dcfc4fafa43b4dfa84a1e0a0d76250d |
| Volume 03 companion | 92034 | 820605769f6111b90e1609c7874200dbafd5c2fae7551280cc043d8846ab09e7 |

No GitHub release or binary upload occurred. The connected GitHub operations support text and blob content but do not transfer local archive bytes; authenticated Git CLI is not available in the file container. The owner can upload the ZIP to a release after reviewing public visibility and distribution rights, or use authenticated GitHub CLI:

```sh
gh release create legacy-v0.1 Lingora-Legacy-Assets.zip --repo kunlong-luo/lingora --title "Legacy materials v0.1" --notes "Verified legacy archive; audio pilot only."
```

The historical scripts are not a complete portable generator. No fresh linguistic or physical print QA was undertaken. Do not count the audio sample as formal audio.

## Follow-up: direct binary transfer now verified

The earlier no-binary-upload statement described the initial import only. A verified Git blob transfer now works for the three original photos (EN-028–030), original Volume 03 companion PDF and audio demo; see ASSET-MANIFEST.md. The complete ZIP and three full-volume visual PDFs are still not present remotely. The owner requires direct delivery, not routine manual uploads; the older CLI instruction is historical and is not a task assigned to the owner. Rebuilt visual PDF batch upload timed out, so it is not counted. Continue with small verified batches or repository-side builds.

## Current access check
The Library search located the Volume 03 Polished PDF record with the matching historical size; raw-byte materialization returned no authorized path. No checksum or upload was performed in this session. Keep the original import task open.
