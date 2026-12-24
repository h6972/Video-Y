"""Kokoro ONNX CPU: python engine/tts_kokoro.py projects/<du-an>."""
import json
import os
import subprocess
import sys
import time
import wave
from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / 'models' / 'kokoro'


def duration(path):
    with wave.open(str(path), 'rb') as audio:
        return audio.getnframes() / audio.getframerate()


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Dùng: python engine/tts_kokoro.py projects/<du-an>')
    project = Path(sys.argv[1]).resolve()
    with (project / 'script.json').open(encoding='utf-8') as f:
        script = json.load(f)
    cfg = {'voice': 'am_michael', 'speed': 1.0, 'lang': 'en-us'}
    cfg.update(script.get('kokoro', {}))
    lexicon = script.get('lexicon', {})
    model = MODEL / 'kokoro-v1.0.onnx'
    voices = MODEL / 'voices-v1.0.bin'
    if not model.is_file() or not voices.is_file():
        raise SystemExit(f'Thiếu model hoặc voices trong {MODEL}; xem README.md.')
    tts = Kokoro(str(model), str(voices))
    out = project / 'audio'
    out.mkdir(exist_ok=True)
    total = sum(len(scene['lines']) for scene in script['scenes'])
    count = 0
    start = time.time()
    for scene in script['scenes']:
        paths = []
        created = []
        for index, line in enumerate(scene['lines'], 1):
            count += 1
            path = out / f"{scene['id']}_{index}.wav"
            paths.append(path)
            if path.exists():
                continue
            for source, replacement in lexicon.items():
                line = line.replace(source, replacement)
            samples, rate = tts.create(line, voice=cfg['voice'], speed=float(cfg['speed']), lang=cfg['lang'])
            sf.write(str(path), samples, rate)
            created.append(path)
            print(f"[{count}/{total}] {scene['id']}_{index} ({round(time.time()-start)} giây)", flush=True)
        target = scene.get('target_dur')
        if target is None or not paths or not created:
            continue
        target = float(target)
        if target <= 0:
            print(f"Cảnh báo {scene['id']}: target_dur phải lớn hơn 0.", flush=True)
            continue
        original = sum(duration(path) for path in paths)
        if abs(original / target - 1) <= .03:
            continue
        if len(created) != len(paths):
            print(f"Cảnh báo {scene['id']}: có file đã tồn tại; không đổi thời lượng để bảo toàn audio.", flush=True)
            continue
        tempo = original / target
        if not .88 <= tempo <= 1.15:
            print(f"Cảnh báo {scene['id']}: cần atempo={tempo:.3f}, ngoài khoảng 0.88–1.15; giữ nguyên.", flush=True)
            continue
        for path in created:
            tmp = path.with_name(path.stem + '_t.wav')
            try:
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(path), '-af', f'atempo={tempo:.8f}', str(tmp)], check=True)
                os.replace(tmp, path)
            finally:
                if tmp.exists():
                    tmp.unlink()
        actual = sum(duration(path) for path in paths)
        if abs(actual / target - 1) > .03:
            print(f"Cảnh báo {scene['id']}: sau atempo đạt {actual:.2f}s, mục tiêu {target:.2f}s.", flush=True)


if __name__ == '__main__':
    main()
