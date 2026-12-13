# Asset manifest — 2026-12-13

Status is per actual Git path, not conversation history. All source photos were recovered locally in the verified archive; remaining binary import is in progress. See [legacy recovery](LEGACY-RECOVERY.md) and [renderer QA](RENDERER-QA.md).

| Resource | Count | Status |
|---|---:|---|
| Legacy visual page text extracts | 30 | In Git |
| Legacy study notes | 7 | In Git |
| Structured visual JSON | 3 | In Git, EN-028–030 |
| Original photos | 3/30 | In Git, EN-028–030; remaining 27 recovered locally |
| Original Volume 01–03 full visual PDFs | 0/3 | Recovered locally; remote import pending |
| Volume 03 companion PDF | 1 | In Git; exact original |
| EN-021 listening pilot | 1 | In Git; not formal accepted audio |
| Portable renderer and QA script | 2 | In Git; tested on three scenes |
| Historical scripts / complete legacy ZIP | — | Recovered locally; remote import pending |
| Rebuilt EN-028–030 visual PDFs | 3/3 previews | Verified temporary Actions artifact; 0/3 durable Git/Release imports |

## Verified binary paths

All paths below are relative to `volumes/volume-03-shopping-and-dining/`. Bytes and SHA-256 refer to the original file; Git blob SHA was independently matched during upload.

| Path | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| photos/EN-028.png | 2708244 | 91336f935e233aeb1deea6884b59fbaa005173952320813187bfd706027822fb | eee334f246994d8d24916a8078e33366052fd535 |
| photos/EN-029.png | 2682589 | 8015b7269766b83c9f968b6807cfcdc9356bab3e291bb76cca7fe9b082c0b483 | d20379e9ae8730e435e92670c624269156828633 |
| photos/EN-030.png | 2821981 | 38700e413fd8db3198fc809f9902d8eb53a84b1b42a92b47c621a260d1a12333 | e2269acb100cc80b4cca4f66fc7ff94073fc16b0 |
| companion/Real-Life-English_Volume-03_Speaking-and-IPA_Companion_A4.pdf | 92034 | 820605769f6111b90e1609c7874200dbafd5c2fae7551280cc043d8846ab09e7 | d0ef1f9ab35de030bb9f623bfd3b768f80ea65af |
| audio/EN-021_British-English_Listening_Demo.mp3 | 194986 | 219afd19a3a1a271a58db03a59a25b49d9686824574b058dc42b7845dc7c06ac | 9d07cd02612eb2997afd609ad264d278dc03b5a3 |

Provenance: recovered from the prior Lingora/Real-Life English production archive; photos match the polished PDF image pixels. The original companion PDF was not regenerated. Audio is a synthetic pilot awaiting auditory acceptance. No additional licence is asserted.

## Import policy
Each new verified item must record path, exact byte size, SHA-256, Git blob or release identifier, provenance, rights status and QA status. Do not place temporary file links or transfer encodings in Git. Keep legacy accepted materials unchanged and record any new derived assets separately.

## Verified temporary build artifact

See [remote build QA](REMOTE-BUILD-QA.md) for exact ZIP and member PDF hashes, expiry and inspection evidence. These previews are not original full-volume PDFs or durable releases.

## Audio source scripts
Volume 03 `audio/track-scripts.json`: 10 scene drafts and 50 planned tracks; source blob IDs and counts verified. No new audio files accepted. See [audio script QA](AUDIO-SCRIPT-QA.md).

EN-021 offline candidate: five local generated MP3s and manifest, hashes in [audio pilot QA](AUDIO-PILOT-QA.md). Remote temporary artifact 16650664092 independently verified; neural candidate artifact 16663943834 independently verified. Not durable Git binary imports or approved audio.

Piper candidate: five MP3s, artifact 16663943834, expires 2027-01-12 UTC. See [neural QA](NEURAL-AUDIO-PILOT.md) for exact hashes, provenance and technical checks. Five track roles, two engine variants; 0 approved. No new durable Git binaries.

Six new derived speaking/IPA Markdown drafts EN-007–012 in companion directories; source blob IDs in each file. Not legacy notes or final companion PDFs. Pinned Piper rerun 49115078996 succeeded; artifact metadata ID 16676975678 observed, not independently downloaded. Existing verified candidate remains prior artifact 16663943834.

EDU-01: six derived English-only Markdown drafts EN-001–006, in Volume 01 companion paths; source blob IDs and verification in [handoff](handoffs/EDU-01.md). Twelve drafts EN-001–012 total. No new PDFs or binary assets; old notes preserved.
