"""Verify the complete VIS-04 bundle and stage exact original bytes, offline.

No network, Git mutation, overwrite or automatic publication is performed.
Run from a trusted checkout with its current checkpoint manifest.
"""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

PREFIX = Path('volumes/volume-04-work-and-study')
PDF = 'Lingora_Volume-04_Work-and-Study_A4.pdf'
IDS = [f'EN-{n:03}' for n in range(31, 41)]
CORE = {f'photos/{i}.png' for i in IDS} | {f'scenes/{i}.json' for i in IDS}
REQUIRED = CORE | {f'render/{i}.pdf' for i in IDS} | {
    'scripts/render_scene.py', 'scripts/check_layout.py', PDF}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def verify(bundle, checkpoint, output=None):
    manifest = json.loads(checkpoint.read_text(encoding='utf-8'))
    info = manifest['local_bundle']
    if bundle.stat().st_size != info['bytes'] or sha(bundle.read_bytes()) != info['sha256']:
        raise ValueError('Bundle size or SHA-256 mismatch')
    assets = {a['path']: a for a in manifest['assets']}
    if len(assets) != len(manifest['assets']) or set(assets) != REQUIRED:
        raise ValueError('Expected exactly 33 unique checkpoint assets')
    staged = {}
    with ZipFile(bundle) as z:
        names = z.namelist()
        if len(names) != info['members'] or len(set(names)) != len(names) or z.testzip() is not None:
            raise ValueError('Bundle member count, duplicate path or CRC failure')
        for path in sorted(REQUIRED):
            data = z.read(path)
            a = assets[path]
            if (len(data), sha(data), blob(data)) != (a['bytes'], a['sha256'], a['git_blob']):
                raise ValueError(f'Asset hash mismatch: {path}')
            if path in CORE or path == PDF:
                dest = PREFIX / ('visual/' + PDF if path == PDF else path)
                staged[dest] = (data, a)
        for i in IDS:
            source = json.loads(z.read(f'scenes/{i}.json'))
            if source['n'] != int(i[-3:]) or source['photo'] != f'{i}.png':
                raise ValueError(f'Scene/photo pairing mismatch: {i}')
    if output is not None:
        # Never overwrite an existing directory, checkout, or previously staged file.
        output.mkdir(parents=True, exist_ok=False)
        for dest, (data, _) in staged.items():
            target = output / dest
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as f:
                f.write(data)
    return {'bundle_sha256': info['sha256'], 'verified_members': info['members'],
            'verified_assets': len(REQUIRED), 'staged_files': len(staged),
            'output': str(output) if output else None, 'remote_uploaded': False,
            'files': [{'path': dest.as_posix(), 'bytes': a['bytes'],
                       'sha256': a['sha256'], 'git_blob': a['git_blob']}
                      for dest, (_, a) in staged.items()]}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('bundle', type=Path)
    p.add_argument('--checkpoint', type=Path, default=Path('docs/VIS-04-CHECKPOINT.json'))
    p.add_argument('--output', type=Path, help='New staging directory; omit for verification only')
    a = p.parse_args()
    print(json.dumps(verify(a.bundle, a.checkpoint, a.output), indent=2, ensure_ascii=False))
