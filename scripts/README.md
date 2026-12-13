# Visual generation and QA

Python 3, dependencies in ../requirements.txt. Install Noto Sans Regular/Bold using your operating system package manager (Ubuntu: fonts-noto-core); the default font directory is /usr/share/fonts/truetype/noto. No fonts are bundled. Run from the repository root.

```sh
python -m pip install -r requirements.txt
V=volumes/volume-03-shopping-and-dining
python scripts/render_scene.py "$V/scenes/EN-030.json" --photos "$V/photos" --output build/EN-030.pdf
python scripts/check_layout.py build/EN-030.pdf --start 30
```

EN-028 and EN-029 work in the same way. To perform exact comparison with a local copy of the polished legacy volume, add `--reference /path/to/volume-03.pdf --reference-page 10` to the check command. Use reference pages 8 and 9 for EN-028 and EN-029. Rebuilding may change PDF metadata or file bytes; rendered pixel parity was demonstrated with the local fonts and pinned dependencies, not guaranteed across systems.

The renderer checks section counts, unique vocabulary, IPA delimiter syntax, coordinate ranges, photo dimensions, text widths and label/number-box collisions. The preflight checks page count, scene ID, image dimensions/frame, heading positions and text safe area. Visual inspection remains mandatory. Neither script is an automatic language or object recogniser. An offline pilot-only audio generator is now available; see below.

## GitHub build
The workflow `.github/workflows/visual-build.yml` builds every structured JSON scene against its committed original photo, runs preflight, and uploads PDF previews as a 30-day `lingora-visual-previews` Actions artifact. It is configured for main-branch source changes and manual dispatch. The workflow is committed; the first remote run and downloaded artifact have been independently verified. Artifacts are previews, not durable final Releases.

First remote run [#49054278515](https://github.com/kunlong-luo/lingora/actions/runs/49054278515): build/preflight/upload succeeded; actual ZIP and all three PDF previews independently verified. Artifact expires 2027-01-12 UTC; not a final release. See [remote build QA](../docs/REMOTE-BUILD-QA.md).

## Offline audio pilot
Install espeak and ffmpeg, then run `python3 scripts/render_audio.py volumes/volume-03-shopping-and-dining/audio/track-scripts.json --output build/audio/EN-021`. The provisional voice is robotic and not accepted; see [audio QA](../docs/AUDIO-PILOT-QA.md). The audio-pilot workflow uploads temporary candidates; verify the actual artifact before marking remote delivery complete.

Optional neural candidate: install piper-tts==1.9.0, obtain the documented model/config/card, then pass --piper-model to the same EN-021 renderer. See [neural pilot plan](../docs/NEURAL-AUDIO-PILOT.md). Not locally tested; initial connected runner build and downloaded output verified. The model revision and hashes are now pinned in the workflow, pending a new run.

## Companion PDF build (EDU-03)
On Linux with DejaVu Sans fonts installed at `/usr/share/fonts/truetype/dejavu`, run `python -m pip install reportlab==4.4.4 PyMuPDF==1.26.5 Pillow==11.3.0 fonttools==4.59.2` then `python scripts/render_companion.py`. Produces Volume 01 and 02 PDFs in each companion folder, and `build/edu03/` page images, contact sheets and QA JSON. Do not overwrite the accepted binary without versioning and review. See [EDU-03 handoff](../docs/handoffs/EDU-03.md) for remote evidence.
