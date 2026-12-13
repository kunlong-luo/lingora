# Volume 03 audio script preparation

The draft [track scripts](../volumes/volume-03-shopping-and-dining/audio/track-scripts.json) contain 10 scenes EN-021–030, 200 vocabulary entries, 120 phrases and 60 speaking sentences (50 planned tracks). EN-021–027 were manually recovered from the legacy PDF text extracts; phrase bullets extracted in source order and all words and sentences checked for literal presence. EN-028–030 were copied directly from canonical visual JSON. Source blob IDs are recorded. The 13 direct labels are in selected reading order for legacy scenes, followed by the seven numbered words. No new vocabulary or sentences were intended. The original IPA is intentionally not passed as spoken text; use companion/reference IPA when reviewing the voice. This is script QA, not dictionary, anchor, sound or pronunciation QA.

## Track contract
Each scene has five planned MP3 files: vocabulary, phrases, slow sentences, natural sentences and shadowing. Use the exact canonical strings, one utterance per item, in order. Rate is relative to the selected voice's normal rate; repeat means total utterances per item; pause_ms means silence after each utterance (including before repeating). These draft timing values are adjustable after the EN-021 pilot; no engine or voice has been approved. Use English-only en-GB speech, natural weak forms and linking, and no spoken IPA, track IDs or narration. Shadowing has longer repeat pauses; review actual timing before approval.

## Verification and next steps
- Count and uniqueness checks passed for all 10 scenes (20 distinct vocabulary entries, 12 phrases, six sentences).
- Legacy words and sentences were checked for exact substring presence; this does not certify original label placement or IPA. JSON-derived arrays match the existing source.
- No MP3 was generated or listened to in this task. The historical EN-021 demo remains unaccepted; formal audio remains 0/300.
- Next: review EN-021 pilot with a British English listener, choose voice/engine and rate/pause settings, generate five sample tracks, listen and verify text alignment, then batch the remaining nine scenes.

## Legacy asset blocker
The library search located the original Volume 03 Polished PDF record (52,198,456 bytes), but raw-byte materialization was denied by the available Project file access path. The complete recovery ZIP and remaining original photos were not available in the current runtime. No binary was uploaded in this task. Preserve the original assets rather than substitute newly generated photos. Resume verified original recovery/import when access is available.

## Follow-up: technical audio pilot
Five EN-021 candidate tracks now exist locally and pass format/duration/decode checks. See [audio pilot QA](AUDIO-PILOT-QA.md). The previous statement of no generated MP3 referred to script preparation only. Listening and natural voice approval remain open.
