"""Verify and stage the immutable VIS-04 v1.1 candidate (not publication)."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

PREFIX = Path('volumes/volume-04-work-and-study')
IDS = [f'EN-{n:03}' for n in range(31, 41)]
PDF = 'Lingora_Volume-04_Work-and-Study_A4_v1.1.pdf'
SCRIPTS = ('scripts/check_layout.py', 'scripts/render_scene.py')
QA = 'REVISION-QA.json'


def digest(data):
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()}


def check(data, expected, name):
    actual = digest(data)
    for key in actual:
        if actual[key] != expected[key]:
            raise ValueError(f'{name}: {key} mismatch')
    return actual


def verify(bundle, manifest, output=None):
    m = json.loads(manifest.read_text(encoding='utf-8'))
    if m['version'] != 'v1.1':
        raise ValueError('Expected the v1.1 manifest')
    c = m['candidate']
    if c['pdf']['name'] != PDF or c['local_qa_json']['name'] != QA:
        raise ValueError('Wrong candidate identity')
    if bundle.stat().st_size != c['bundle']['bytes'] or hashlib.sha256(bundle.read_bytes()).hexdigest() != c['bundle']['sha256']:
        raise ValueError('Bundle size or SHA-256 mismatch')
    scenes = {a['scene']: a for a in m['assets']}
    if set(scenes) != set(IDS) or len(m['assets']) != 10:
        raise ValueError('Expected ten unique scenes')
    expected = {PDF: c['pdf'], QA: c['local_qa_json']}
    for i in IDS:
        for path, key in [(f'photos/{i}.png', 'photo'), (f'scenes/{i}.json', 'source'), (f'render/{i}.pdf', 'single_pdf')]:
            expected[path] = scenes[i][key]
    names = set(expected) | set(SCRIPTS)
    staged = {}
    verified = {}
    with ZipFile(bundle) as z:
        if len(z.namelist()) != 34 or c['bundle']['members'] != 34 or set(z.namelist()) != names or z.testzip() is not None:
            raise ValueError('ZIP member set, count, duplicate or CRC failure')
        for path, info in expected.items():
            data = z.read(path)
            verified[path] = check(data, info, path)
            if path.startswith(('photos/', 'scenes/')) or path == PDF:
                dest = PREFIX / ('visual/' + PDF if path == PDF else path)
                staged[dest] = data
        for path, key in zip(SCRIPTS, ('checker_git_blob', 'renderer_git_blob')):
            actual = digest(z.read(path))
            if actual['git_blob'] != m['qa'][key]:
                raise ValueError(f'{path}: script Git blob mismatch')
            verified[path] = actual
        for i in IDS:
            s = json.loads(z.read(f'scenes/{i}.json'))
            if s['n'] != int(i[-3:]) or s['photo'] != f'{i}.png':
                raise ValueError(f'{i}: scene/photo pairing mismatch')
    if len(staged) != 21:
        raise ValueError('Expected 21 proposed files')
    if output is not None:
        output.mkdir(parents=True, exist_ok=False)
        for dest, data in staged.items():
            target = output / dest
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as f:
                f.write(data)
    return {'version': 'v1.1', 'verified_members': len(verified),
            'archive_sha256': c['bundle']['sha256'], 'proposed_files': len(staged),
            'output': str(output) if output else None, 'remote_uploaded': False,
            'members': verified, 'paths': [{'path': p.as_posix(), **digest(b)} for p, b in staged.items()]}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('bundle', type=Path)
    p.add_argument('--manifest', type=Path, default=Path('docs/VIS-04-REVISION-v1.1.json'))
    p.add_argument('--output', type=Path, help='New staging directory; omit for verification only')
    a = p.parse_args()
    print(json.dumps(verify(a.bundle, a.manifest, a.output), indent=2, ensure_ascii=False))
