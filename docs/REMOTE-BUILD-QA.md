# Remote visual build QA — 2026-12-12 (local), 2026-12-13 UTC

## Evidence
- Workflow run: [49054278515](https://github.com/kunlong-luo/lingora/actions/runs/49054278515), source commit `7423a1ae8d9a84a5b00fbb311fd2dfab0c258f0e`.
- Job 150890384784: completed/success; build/preflight and artifact upload steps both successful.
- Artifact: [lingora-visual-previews](https://github.com/kunlong-luo/lingora/actions/runs/49054278515/artifacts/16650508732), ID 16650508732, 12,118,960 bytes, expires 2027-01-12 02:03:20 UTC.
- Independently calculated ZIP SHA-256 matches the GitHub digest: `6718401877ea1242f85d35f9ec03b1b4557364b6d5b625a6207e3cf5ec34ce06`. ZIP CRC check passed; exact membership: three PDFs in volume-03-shopping-and-dining/.

| PDF | Bytes | SHA-256 |
|---|---:|---|
| EN-028.pdf | 5218185 | b3eea821041f0678892800d89bcfdceec9a2e56f2c0a2716540fb599631404cf |
| EN-029.pdf | 4810844 | c0559bd305b02303fe5266cc4697d2f33dda367bc33e66dabb4b2bfb22659b5b |
| EN-030.pdf | 4893986 | 9dba55835426327a42175bdfd75998c054211ed75a9564c34c896bd487a8b884 |

## Independent PDF inspection
PyMuPDF opened each PDF and extracted the expected scene ID and title. Each has exactly one page measuring 841.88977 × 595.27557 pt (A4 landscape), one 1536 × 1024 image, and Noto Sans Regular/Bold subset fonts listed in page resources. All three rendered at 1.2×; overview inspection found no obvious clipping, missing photos or broken main panel layout.

## Acceptance limits
This verifies delivery and structural/overview QA, not new dictionary verification, individual anchor correctness, pixel parity against the unavailable legacy reference in this session, full font-embedding audit, or a physical print test. No full-volume PDF or additional original photo was imported. The artifact is temporary, not a final release. Its bytes may differ on later builds; record new hashes rather than overwrite historical evidence.

## Resume
1. Recover the original legacy archive or original production files from their existing source; do not regenerate accepted photos as substitutes.
2. Import remaining original assets in verified small batches and recover structured sources EN-001–027. The archive was not present in the current runtime at the start of this session.
3. Rebuild full volumes, verify ordered ten-page A4 PDFs, then publish durable approved releases. Audio pilot acceptance and remaining volumes follow the roadmap.
