"""Build a VIS-05 v1.2 digital candidate from the exact archived v1.1 inputs.

Run from a complete Lingora checkout; no network or placeholder photos.
Visual inspection, physical print and actual remote delivery remain separate.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VOLUME = ROOT / 'volumes/volume-05-outdoor-and-leisure/revisions'


def identity(data):
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()}


def require(data, expected, label):
    actual = identity(data)
    if any(actual[k] != expected[k] for k in actual):
        raise ValueError(f'Identity mismatch: {label}')
    return data


def member(z, record, label):
    for item in z.infolist():
        if not item.is_dir() and item.file_size == record['bytes']:
            data = z.read(item)
            if identity(data)['sha256'] == record['sha256']:
                return require(data, record, label)
    raise ValueError(f'Exact member missing: {label}')


def revised(old, edits):
    data = json.loads(old)
    for edit in edits:
        hits = [row for row in data['labels'] + data['nums']
                if row[0] == edit['word'] and row[1] == edit['before']]
        if len(hits) != 1:
            raise ValueError(f"Invalid change precondition: {edit['word']}")
        hits[0][1] = edit['after']
    return data


def build(archive, output, fonts):
    import fitz
    from PIL import Image
    from render_scene import render
    from check_layout import check, compare
    from check_anchors import audit

    rev = json.loads((ROOT/'docs/VIS-05-REVISION-v1.1.json').read_text())
    proposals = json.loads((ROOT/'docs/VIS-05-IPA-PROPOSALS.json').read_text())
    approved = [x for x in proposals['changes'] if x['adjudication'] == 'adopt_for_next_version']
    if len(approved) != 6 or {s for x in approved for s in x['scenes']} != {'EN-042', 'EN-044', 'EN-046'}:
        raise ValueError('Expected six approved edits on three pages')
    require(archive.read_bytes(), rev['candidate']['bundle'], 'v1.1 archive')
    for record in rev['qa']['scripts']:
        require((ROOT/record['path']).read_bytes(), record, record['path'])
    if output.exists():
        raise FileExistsError(f'Output already exists: {output}')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='vis05-v12-', dir=output.parent) as tmp:
        work = Path(tmp)/'candidate'
        for folder in ('photos', 'scenes', 'render', 'review', 'scripts'):
            (work/folder).mkdir(parents=True)
        qa = {'scope': 'digital automated checks only; human raster review pending', 'pages': [], 'changes': approved,
              'physical_print': False, 'listening': False, 'remote_binary': False}
        with zipfile.ZipFile(archive) as z:
            if len(z.infolist()) != rev['candidate']['bundle']['members'] or z.testzip() is not None:
                raise ValueError('Archive member count or CRC failure')
            base_pdf = Path(tmp)/'v1.1.pdf'
            base_pdf.write_bytes(member(z, rev['candidate']['pdf'], 'v1.1 merged PDF'))
            check(base_pdf, 41, 10)
            merged = fitz.open()
            with fitz.open(base_pdf) as base:
                for idx, a in enumerate(rev['assets']):
                    scene = a['scene']
                    edits = [x for x in approved if scene in x['scenes']]
                    photo = work/'photos'/f'{scene}.png'
                    photo.write_bytes(member(z, a['photo'], scene+' photo'))
                    with Image.open(photo) as im:
                        if im.size != (1536, 1024) or im.mode != 'RGB':
                            raise ValueError(f'Invalid original photo: {scene}')
                    old = member(z, a['source'], scene+' source')
                    require((ROOT/a['source_path']).read_bytes(), a['source'], scene+' repo source')
                    new = (VOLUME/'v1.2/scenes'/f'{scene}.json').read_bytes()
                    if json.loads(new) != revised(old, edits) or (not edits and new != old):
                        raise ValueError(f'Unexpected source change: {scene}')
                    (work/'scenes'/f'{scene}.json').write_bytes(new)
                    original = Path(tmp)/f'{scene}.pdf'
                    original.write_bytes(member(z, a['single_pdf'], scene+' single PDF'))
                    compare(original, base_pdf, idx)
                    single = work/'render'/f'{scene}.pdf'
                    if edits:
                        render(json.loads(new), work/'photos', single, fonts)
                    else:
                        shutil.copyfile(original, single)
                    check(single, 41+idx, 1)
                    with fitz.open(single) as doc:
                        p, old_p = doc[0], base[idx]
                        expected = old_p.get_text()
                        # Match exact IPA substrings once; fail if extraction is ambiguous.
                        for e in edits:
                            if expected.count(e['before']) != 1:
                                raise ValueError(f"Ambiguous extracted IPA: {e['word']}")
                            expected = expected.replace(e['before'], e['after'], 1)
                        if p.get_text() != expected:
                            raise ValueError(f'Unexpected text change: {scene}')
                        if p.get_image_info(hashes=True)[0]['digest'] != old_p.get_image_info(hashes=True)[0]['digest']:
                            raise ValueError(f'Photo pixels changed: {scene}')
                        if not edits and p.get_pixmap(matrix=fitz.Matrix(2,2)).samples != old_p.get_pixmap(matrix=fitz.Matrix(2,2)).samples:
                            raise ValueError(f'Unchanged page differs: {scene}')
                        if edits:
                            for tag, page in [('before', old_p), ('after', p)]:
                                page.get_pixmap(matrix=fitz.Matrix(2,2)).save(work/'review'/f'{scene}-{tag}.png')
                        merged.insert_pdf(doc)
                    old_warnings = audit(json.loads(old), fonts)['warnings']
                    new_warnings = audit(json.loads(new), fonts)['warnings']
                    if any(w not in old_warnings for w in new_warnings):
                        raise ValueError(f'New advisory anchor warning: {scene}')
                    qa['pages'].append({'scene': scene, 'edits': len(edits), 'source': identity(new), 'photo': identity(photo.read_bytes()),
                                        'pdf': identity(single.read_bytes()), 'anchor_warnings': new_warnings,
                                        'text': 'pass', 'geometry': 'pass', 'photo_pixels': 'unchanged'})
            pdf = work/'Lingora_Volume-05_Outdoor-and-Leisure_A4_v1.2.pdf'
            merged.save(pdf, garbage=4, deflate=True)
            merged.close()
        check(pdf, 41, 10)
        for idx, row in enumerate(qa['pages']):
            compare(work/'render'/f"{row['scene']}.pdf", pdf, idx)
        qa.update({'merged': identity(pdf.read_bytes()), 'single_to_merged_parity_checks': 30,
                   'unchanged_page_pixel_checks': 7, 'human_raster_review': 'pending'})
        for record in rev['qa']['scripts']:
            shutil.copyfile(ROOT/record['path'], work/record['path'])
        shutil.copyfile(Path(__file__), work/'scripts'/Path(__file__).name)
        (work/'REVISION-QA.json').write_text(json.dumps(qa, ensure_ascii=False, indent=2)+'\n')
        work.rename(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--fonts', type=Path, default=Path('/usr/share/fonts/truetype/noto'))
    args = parser.parse_args()
    build(args.archive, args.output, args.fonts)
