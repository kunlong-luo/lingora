# EN-021 audio candidate — technical QA (2026-12-12)

## Scope
Five offline synthetic candidate tracks generated using eSpeak 1.48.15, en-gb voice, base 165 WPM, and FFmpeg 7.1.5 (64 kbps mono MP3, 22050 Hz). The local input fixture reproduces EN-021 strings, source blob and five profiles from the committed Volume 03 script; it is a subset of that JSON, so its whole-file hash differs. The GitHub workflow uses the complete committed script. No approved natural speech voice is available in this session. Preserve the earlier demo; these candidates are separate, not final teaching audio.

| Track | Utterances | Seconds | Bytes | SHA-256 |
|---|---:|---:|---:|---|
| 01-vocabulary | 40 | 100.258 | 802315 | 35048e0814f634094251fc65df85a82147a2c58f57c997837398132eecba0d5f |
| 02-phrases | 24 | 71.497 | 572229 | 58a572e23635fff3f6bf5dcdb3c1d093009e3e88754991e6e22b8a9ca5001f04 |
| 03-slow-sentences | 12 | 54.805 | 438691 | f4437f40e059594d88d9da6bb34af68d265790d8830fd6177baa220a3d319a88 |
| 04-natural-sentences | 6 | 21.185 | 169734 | be524d08397f76c547d1c0a813f63885f0cd4bebf84fbbcfdf4b8ba8dfc319e6 |
| 05-shadowing | 12 | 74.710 | 597933 | 935afb72f8d854526e966c03ee719f1efcb56af3b839f1cef293ee5d48ad0868 |

Local total: 94 utterances, 322.456 seconds. The renderer verified nonempty PCM, consistent format, MP3 codec/mono and duration against the PCM timeline within 0.15 s, and decoded each entire MP3 without error. The ZIP containing five MP3s and manifest passed CRC. The manifest records text, sample offsets, added silence and hashes. The added silence excludes any internal engine pauses. No human or model listening assessment, speech recognition alignment, dictionary verification, or naturalness acceptance was performed. eSpeak is a robotic baseline, not a recommended final pronunciation model.

## Reproduce
On Ubuntu install espeak and ffmpeg. Run from repo root:

```sh
python3 scripts/render_audio.py volumes/volume-03-shopping-and-dining/audio/track-scripts.json --output build/audio/EN-021
```

The pilot-only CLI deliberately prevents bulk generation before approval. The GitHub Actions audio-pilot workflow builds the same five tracks and stores a temporary 30-day artifact; remote execution and artifact download have not yet been verified at initial commit. Different engine/encoder versions may change bytes; retain the manifest rather than claim equality.

## Acceptance gate
Before batch production, select an appropriately licensed natural British English voice, record voice ID and version, regenerate the five pilot tracks, then listen to every utterance against the printed source and companion. Check clarity, stress, weak forms, linking, pace, no omissions, and adequate practice silence. Record per-track pass/fail and corrected versions. Formal accepted audio remains 0/300 until these checks pass. Do not publish QR links to temporary artifacts. No additional original photo or full-volume PDF has been recovered here.

## Remote technical verification — 2026-12-13 UTC
Run [49055685517](https://github.com/kunlong-luo/lingora/actions/runs/49055685517), job 150895073811: success. [Artifact 16650664092](https://github.com/kunlong-luo/lingora/actions/runs/49055685517/artifacts/16650664092), 812262 bytes, expires 2027-01-12 02:19:14 UTC. Downloaded ZIP SHA-256 independently matches GitHub: 426e58cf96e697d3b894bc51461c617e99caf5aadccfe90fd1e61525ac68ac72. CRC passed; exact membership five MP3s and manifest. Each MP3 hash/size matches manifest; each fully decoded with FFmpeg and probed as mono MP3 22050 Hz. All 94 timeline text/repeat/pause entries match earlier local pilot, and frame offsets are contiguous. This checks manifest alignment, not spoken phonemes. Remote encoder FFmpeg 8.0.1 differs from local 7.1.5; MP3 bytes differ. Independent ffprobe durations total 322.455510 s; manifest duration total 322.148753 s (individual differences under 0.08 s).
 
| Track | SHA-256 (remote) |
|---|---|
| 01 | ae07ea0b90f4a0769d2cb74be5b4127baf61698a681c2c640d31406976a6d81b |
| 02 | b7ca8c2f75a52aa06e6f04648b137c683d8ac2f553531f5aa52b3e92b57704e2 |
| 03 | a236306ac9fd04865fec9efe93ae60ed492945685585b7ecc6f52e60bfe3502b |
| 04 | dfa94206d356dad88cf48830af9904548da9f23e8f814b489989f31580b8c53c |
| 05 | d7fcaf3cb5be98f8dc775a15284ddbde6a4c43d709737786b02216cd87bb57e6 |

Temporary remote delivery verified, but no accepted audio or durable new MP3 import. See [neural pilot plan](NEURAL-AUDIO-PILOT.md).
