# Locked visual template v1

The executable template is ../scripts/render_scene.py. It reproduces the accepted Volume 03 pages EN-028–030 exactly at three tested render scales. See ../docs/RENDERER-QA.md for geometry and evidence.

Scene JSON schema (see EN-028–030 in the Volume 03 scenes directory):
- n: scene number 1–60, title: English title, ipa: title IPA, volume: uppercase volume title.
- photo: local filename; 1536 × 1024.
- labels: 13 entries [word, IPA, object anchor [x,y], label top-left [x,y]].
- nums: 7 entries [word, IPA, object anchor [x,y], number centre [x,y]].
- phrases: 12; adj: 3 pairs; prep: 4; sent: 6; cs: 3 [speech, explanation] pairs; q: 3 prompts; challenge: 1 string.
Coordinates for labels and anchors are original photo pixels, top-left origin. PDF units are points, top-left origin in the renderer; internal canvas transforms the y coordinate. Text-only legacy extracts are not canonical scene JSON. Do not fabricate anchor coordinates.
