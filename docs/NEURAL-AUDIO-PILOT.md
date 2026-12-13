# Neural British English pilot — 2026-12-13

Candidate: Piper TTS 1.9.0, en_GB-cori-medium. This is a trial, not approved audio. Upstream [Python API](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md), [versioned package](https://pypi.org/project/piper-tts/1.9.0/), [model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_GB/cori/medium/MODEL_CARD) and [training-chain guidance](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md) reviewed. Engine GPL-3.0-or-later; model card identifies the Hi-Fi TTS dataset CC BY 4.0, Cori Samuel recordings, and British phonemization en-gb-x-rp. The engine is an external dependency, not vendored. Keep dataset credit, card and exact downloaded model/config hashes; do not claim a blanket license for Lingora or the voice model. No model weights committed.

The optional neural backend reuses the existing pilot renderer, all five profiles and exact source strings. Rate maps to inverse length scale rather than WPM. Download resolves a single upstream revision for model/config/card; records revision and hashes in artifact. Fail closed if expected provenance is absent. Run only EN-021; no batch or acceptance implied.

## Historical local limitation (before remote verification)
Local piper-tts and model are absent; package discovery failed and Hugging Face DNS timed out. Neural synthesis has not been tested locally; GitHub workflow is configured for execution on a connected runner. Verify actual run, downloaded MP3s and manifest before claiming generated candidates. Then compare against eSpeak and listen to all utterances for British pronunciation, natural linking, weak forms, stress, intonation, clarity and practice intervals. Formal accepted audio remains 0/300. Existing legacy asset import remains blocked.

## Listening gate
Use the original text and companion side by side. For each track record reviewer/date, model hash, pronunciation, rhythm, omission/repetition, pause usability, and pass/fail. Any wrong word, misleading vowel/stress, forced reduction or missing segment requires correction. Never approve from automated codec checks alone.

## Remote neural pilot — independent verification, 2026-12-13

- [Run 49086540681](https://github.com/kunlong-luo/lingora/actions/runs/49086540681), job 150993152599, success; source commit `d5703911d88ee8942d25c96a25147418635e915c`.
- [Artifact 16663943834](https://github.com/kunlong-luo/lingora/actions/runs/49086540681/artifacts/16663943834), 963384 bytes, expires 2027-01-12 08:21:08 UTC.
- Downloaded ZIP SHA-256 `19d880607b9bb7ceb1c6595971250687a1bcdf67572c4a1215572c2cc0c4f898` matches GitHub digest; CRC passed. Exact membership: five MP3s, manifest.json, MODEL_CARD, ATTRIBUTION.txt, revision.txt.
- Engine Piper 1.9.0, encoder FFmpeg 8.0.1-3ubuntu2, voice en_GB-cori-medium; revision `787e2bde51f316fdd6727dbe37b765f37c766413`.
- Manifest model SHA-256 `2e0a55e140de672aa19b182602b407607bd2e6c35fc6020c0b1516053c02e995`, config SHA-256 `7204f5ead17759278419129290e51ebb414f09f7ac6cd0e567532592956bbbac`; these are runner-reported (weights/config not included in ZIP). Independently verified downloaded card SHA-256 `b1cdf93d1b0586941518677eb69c4ebd2db65573c57daeb7e45d3a658aae6cb8`. Attribution and British phonemization evidence present.
- Source blob EN-021 `65863ca783583c3a2f98505996b9c59183e544be`; manifest source SHA-256 `167557a17ba42d3e725bb1395391bc494b8f20a327afa536a0ffd7e730bb7f48` matches the earlier eSpeak artifact manifest. This is cross-artifact agreement, not an independent hash of the repository script bytes in this check.
- All five track hashes and byte lengths independently match manifest. Decoded via FFmpeg with -xerror to signed 16-bit PCM; ffprobe confirms mono MP3, 22050 Hz. All 94 text/repetition/pause manifest entries match the verified baseline, frame offsets contiguous, each decoded frame count equals the manifest timeline exactly.
- Every speech segment has nonzero signal; minimum RMS over segments per track below (normalized full scale). Every added pause has exact zero RMS after excluding 100 ms on each edge, so MP3 edge ringing is excluded. No decoded sample reaches absolute normalized amplitude 0.9999. These are signal/timing checks, not phoneme or speech recognition checks.

| Track | Bytes | ffprobe seconds | Decoded frames | Utterances | Min speech RMS | Peak amplitude | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---|
| Vocabulary | 732098 | 91.480816 | 2015600 | 40 | 0.07535 | 0.79178 | 13e3a7adac4a14a0607c314de25b08351aba7d4ed32e36cb55787bf042a6d2a6 |
| Phrases | 535030 | 66.847347 | 1472384 | 24 | 0.09552 | 0.77887 | 6d8e26f8f773e48ba3798333bd279f35cbf3989ab54bace987b66c1416a3773e |
| Slow sentences | 388118 | 48.483265 | 1067496 | 12 | 0.11367 | 0.77106 | acf61ad9e800eb0a65d1ad13141c22863d5ab8c946f4c33f035ea4dd0313e359 |
| Natural sentences | 158449 | 19.774694 | 434748 | 6 | 0.12554 | 0.77554 | 47a40c89526b27bf51b1b6d3a22fbac4645aa6437018d2a32015a87ac223a396 |
| Shadowing | 573900 | 71.706122 | 1579820 | 12 | 0.11767 | 0.77179 | a108aae89d4d3f9b36137e9b5710400fbde6d914aef52be43e4541896c155d87 |

Total: 298.292244 s (ffprobe container durations); manifest reports 297.961362 s. Differences per file are under 0.08 s. 94 utterances, 38 unique source items, 5 distinct track roles. The verified candidate is shorter than the eSpeak baseline (about 322.46 s); this does not establish superior naturalness.

### Remaining gate
A human listening review has not been performed. Use [EN-021 listening review](EN-021-LISTENING-REVIEW.md), preferably with a British English proficient reviewer. No formal MP3 acceptance, durable release, QR publication or bulk generation. The model revision and runner-reported hashes are now pinned in the workflow to prevent silent changes; this new pinned configuration has not yet run.

## Pinned workflow rerun
[Run 49115078996](https://github.com/kunlong-luo/lingora/actions/runs/49115078996), job 151083402380, completed successfully including fetch/provenance and build/upload steps. Artifact 16676975678, 970426 bytes, digest reported by GitHub sha256:16e548b0e0ec3099e4faccdd70737407fd158c4d64f71f9e2615bbbd529dbffe, expires 2027-01-12 13:25:04 UTC. The new ZIP was not downloaded in this session; previous independent technical verification remains attached to artifact 16663943834. Actual listening acceptance remains pending.
