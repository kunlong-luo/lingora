# Neural British English pilot — 2026-12-13

Candidate: Piper TTS 1.9.0, en_GB-cori-medium. This is a trial, not approved audio. Upstream [Python API](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md), [versioned package](https://pypi.org/project/piper-tts/1.9.0/), [model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_GB/cori/medium/MODEL_CARD) and [training-chain guidance](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md) reviewed. Engine GPL-3.0-or-later; model card identifies the Hi-Fi TTS dataset CC BY 4.0, Cori Samuel recordings, and British phonemization en-gb-x-rp. The engine is an external dependency, not vendored. Keep dataset credit, card and exact downloaded model/config hashes; do not claim a blanket license for Lingora or the voice model. No model weights committed.

The optional neural backend reuses the existing pilot renderer, all five profiles and exact source strings. Rate maps to inverse length scale rather than WPM. Download resolves a single upstream revision for model/config/card; records revision and hashes in artifact. Fail closed if expected provenance is absent. Run only EN-021; no batch or acceptance implied.

## Current limitation
Local piper-tts and model are absent; package discovery failed and Hugging Face DNS timed out. Neural synthesis has not been tested locally; GitHub workflow is configured for execution on a connected runner. Verify actual run, downloaded MP3s and manifest before claiming generated candidates. Then compare against eSpeak and listen to all utterances for British pronunciation, natural linking, weak forms, stress, intonation, clarity and practice intervals. Formal accepted audio remains 0/300. Existing legacy asset import remains blocked.

## Listening gate
Use the original text and companion side by side. For each track record reviewer/date, model hash, pronunciation, rhythm, omission/repetition, pause usability, and pass/fail. Any wrong word, misleading vowel/stress, forced reduction or missing segment requires correction. Never approve from automated codec checks alone.
