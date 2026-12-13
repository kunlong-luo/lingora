#!/usr/bin/env python3
"""Build provisional Lingora audio tracks with offline eSpeak and FFmpeg."""
import argparse
import hashlib
import json
import subprocess
import tempfile
import wave
from pathlib import Path


def run(*args):
    return subprocess.check_output(args, stderr=subprocess.PIPE)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(source, scene_id, out, model=None):
    data = json.loads(source.read_text(encoding='utf-8'))
    if data['language'] != 'en-GB':
        raise ValueError('Expected en-GB source')
    scene, = [s for s in data['scenes'] if s['scene_id'] == scene_id]
    for key, count in [('vocabulary', 20), ('phrases', 12), ('sentences', 6)]:
        if len(scene[key]) != count or len(set(scene[key])) != count:
            raise ValueError(f'Invalid {key} count or duplicate')
    if len(data['track_profiles']) != 5:
        raise ValueError('Expected five track profiles')
    out.mkdir(parents=True, exist_ok=True)
    report = {'scene_id': scene_id, 'status': 'synthetic-candidate-not-approved',
              'source_sha256': sha256(source), 'source_blob': scene['source_blob'],
              'engine': run('espeak', '--version').decode().strip() if model is None else 'Piper',
              'encoder': run('ffmpeg', '-version').decode().splitlines()[0],
              'voice': 'en-gb', 'base_wpm': 165, 'tracks': []}
    voice = None
    if model is not None:
        from importlib.metadata import version
        from piper_tts import PiperVoice, SynthesisConfig
        config = Path(str(model) + '.json')
        card = model.parent / 'MODEL_CARD'
        if model.name != 'en_GB-cori-medium.onnx':
            raise ValueError('Only the documented British candidate is permitted')
        provenance = card.read_text(encoding='utf-8')
        if 'CC BY 4.0' not in provenance or 'hifi_tts_92' not in provenance or 'en-gb-x-rp' not in provenance:
            raise ValueError('Unexpected voice provenance; review model card')
        voice = PiperVoice.load(str(model))
        report.update(engine='Piper ' + version('piper-tts'), voice=model.stem, base_wpm=None,
                      model_sha256=sha256(model), config_sha256=sha256(config), model_card_sha256=sha256(card))
        (out / 'MODEL_CARD').write_bytes(card.read_bytes())
        (out / 'ATTRIBUTION.txt').write_text('Synthetic speech using Piper en_GB-cori-medium, based on Cori Samuel recordings and Hi-Fi Multi-Speaker English TTS Dataset (NVIDIA Corporation), CC BY 4.0: https://www.openslr.org/109/ ; https://creativecommons.org/licenses/by/4.0/ . Audio generated and assembled by Lingora. No endorsement implied.\n', encoding='utf-8')
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for profile in data['track_profiles']:
            items = scene[profile['source']]
            speed = round(165 * profile['rate'])
            chunks, timeline, pos, format_ = [], [], 0, None
            for i, item in enumerate(items):
                wav_path = tmp / 'utterance.wav'
                if voice is None:
                    run('espeak', '-v', 'en-gb', '-s', str(speed), '-w', str(wav_path), '--', item)
                else:
                    with wave.open(str(wav_path), 'wb') as w:
                        voice.synthesize_wav(item, w, syn_config=SynthesisConfig(length_scale=1.0 / profile['rate'], volume=0.8))
                with wave.open(str(wav_path), 'rb') as w:
                    params = (w.getnchannels(), w.getsampwidth(), w.getframerate())
                    frames = w.getnframes()
                    pcm = w.readframes(frames)
                if format_ is None:
                    format_ = params
                if params != format_ or params[0:2] != (1, 2) or frames == 0 or not any(pcm):
                    raise ValueError('Invalid speech PCM')
                rate = params[2]
                silence_frames = round(rate * profile['pause_ms'] / 1000)
                for repeat in range(profile['repeat']):
                    timeline.append({'item': i + 1, 'repeat': repeat + 1, 'text': item,
                                     'start_frame': pos, 'speech_frames': frames,
                                     'pause_frames': silence_frames})
                    chunks.extend([pcm, bytes(silence_frames * 2)])
                    pos += frames + silence_frames
            combined = tmp / 'track.wav'
            with wave.open(str(combined), 'wb') as w:
                w.setparams((*format_, 0, 'NONE', 'not compressed'))
                w.writeframes(b''.join(chunks))
            target = out / f"{scene_id}_{profile['id']}.mp3"
            run('ffmpeg', '-v', 'error', '-y', '-i', str(combined), '-codec:a', 'libmp3lame', '-b:a', '64k', str(target))
            probe = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(target)))
            stream, = probe['streams']
            duration = float(probe['format']['duration'])
            if stream['codec_name'] != 'mp3' or stream['channels'] != 1 or abs(duration - pos / rate) > 0.15:
                raise ValueError('Unexpected MP3 format or duration')
            run('ffmpeg', '-v', 'error', '-xerror', '-i', str(target), '-f', 'null', '-')
            report['tracks'].append({'file': target.name, 'bytes': target.stat().st_size,
                                     'sha256': sha256(target), 'duration_seconds': duration,
                                     'sample_rate': rate, 'wpm': speed if voice is None else None, 'profile': profile,
                                     'utterances': len(timeline), 'timeline': timeline})
    (out / 'manifest.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('--scene', default='EN-021', choices=['EN-021'], help='Pilot only until listening acceptance')
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--piper-model', type=Path, help='Optional unapproved neural voice candidate')
    a = p.parse_args()
    for track in build(a.source, a.scene, a.output, a.piper_model)['tracks']:
        print(track['file'], track['utterances'], track['duration_seconds'], track['sha256'])
