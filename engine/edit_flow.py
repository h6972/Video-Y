"""Dựng video dọc từ clip Flow, ảnh dự phòng và lớp chữ anh-ai."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

FPS = 30
FADE = .4
ROOT = Path(__file__).resolve().parent


def run(cmd):
    subprocess.run([str(x) for x in cmd], check=True)


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--clips', type=Path, required=True)
    parser.add_argument('--images', type=Path, required=True)
    parser.add_argument('--music', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--reuse-overlay', action='store_true')
    parser.add_argument('--no-grade', action='store_true')
    args = parser.parse_args()
    project = args.project.resolve()
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        try:
            import imageio_ffmpeg
            ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            parser.error('Cần cài FFmpeg và thêm vào PATH.')
    # capture.py cũng gọi ffmpeg bằng PATH.
    os.environ['PATH'] = str(Path(ffmpeg).parent) + os.pathsep + os.environ['PATH']
    os.environ['VIDEO_Y_FFMPEG'] = ffmpeg
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    data = json.loads((project / 'timeline.json').read_text(encoding='utf-8'))
    if data.get('theme') != 'anh-ai' or data.get('format') != 'vertical':
        parser.error('Chỉ hỗ trợ theme anh-ai và định dạng vertical.')
    scenes = data['scenes']
    total = data['total']
    print('\nCảnh | Nguồn', flush=True)
    ids = {sc['id']: i for i, sc in enumerate(scenes)}
    groups, occupied = {}, {}
    for clip in sorted(args.clips.glob('*.mp4')):
        matches = [(a, b) for a in ids for b in ids if clip.stem == f'{a}-{b}']
        if not matches:
            continue
        if len(matches) != 1:
            parser.error(f'Tên clip nhóm không xác định duy nhất: {clip.name}')
        a, b = matches[0]
        first, last = ids[a], ids[b]
        if first >= last:
            parser.error(f'Clip nhóm {clip.name}: cảnh đầu phải đứng trước cảnh cuối.')
        for index in range(first, last + 1):
            if index in occupied:
                parser.error(f'Clip nhóm chồng lấn tại {scenes[index]["id"]}: {occupied[index].name} và {clip.name}')
            occupied[index] = clip
            if (args.clips / (scenes[index]['id'] + '.mp4')).is_file():
                print(f'Cảnh báo: {scenes[index]["id"]} có clip đơn; ưu tiên {clip.name}.', flush=True)
        groups[first] = (last, clip)
    units = []
    i = 0
    while i < len(scenes):
        last, clip = groups.get(i, (i, args.clips / (scenes[i]['id'] + '.mp4')))
        units.append((i, last, clip))
        i = last + 1
    segments = []
    temp_dir = tempfile.TemporaryDirectory(prefix='video-y-flow-')
    for unit_index, (i, last, clip) in enumerate(units):
        sc = scenes[i]
        ident = sc['id']
        img = args.images / (ident + '.jpg')
        duration = scenes[last]['start'] + scenes[last]['dur'] - sc['start'] + (FADE if last < len(scenes) - 1 else 0)
        out = Path(temp_dir.name) / f'{unit_index:03d}.mp4'
        segments.append(out)
        common = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1'
        if clip.is_file():
            probe = subprocess.run([ffmpeg, '-hide_banner', '-i', str(clip)], capture_output=True, text=True, errors='replace')
            match = re.search(r'Duration: (\d+):(\d+):(\d+(?:\.\d+)?)', probe.stderr)
            if not match:
                raise RuntimeError(f'Không đọc được thời lượng {clip}')
            h, m, sec = map(float, match.groups())
            available = max(.001, h * 3600 + m * 60 + sec - .3)
            speed = min(1.6, max(1, duration / available))
            grade = '' if args.no_grade else ',eq=contrast=1.02:saturation=0.98:brightness=0.005,colorbalance=rs=0.015:bs=-0.01'
            vf = f'{common},setpts=(PTS-STARTPTS)*{speed:.8f},fps={FPS},tpad=stop_mode=clone:stop_duration={duration:.6f},trim=duration={duration:.6f},setpts=PTS-STARTPTS{grade},format=yuv420p'
            inputs = ['-ss', '0.3', '-i', clip]
            if last > i:
                for member in range(i, last + 1):
                    print(f'{scenes[member]["id"]} | clip {clip.name} ({member-i+1}/{last-i+1}, chậm {speed:.2f}×, giữ cuối {max(0,duration-available*speed):.2f} s)', flush=True)
            else:
                print(f'{ident} | clip {clip.name} (giãn {speed:.2f}×, giữ cuối {max(0,duration-available*speed):.2f} s)', flush=True)
        elif img.is_file():
            motion = sc.get('chuyen_dong', 'zoom-in')
            progress = f'(0.5-0.5*cos(PI*min(on/{max(1,duration*FPS):.6f},1)))'
            zoom = f'1+0.12*{progress}' if motion == 'zoom-in' else f'1.12-0.12*{progress}' if motion == 'zoom-out' else '1.12'
            x = '(iw-iw/zoom)/2'; y = '(ih-ih/zoom)/2'
            if motion in ('pan-left', 'pan-right'):
                sign = -1 if motion == 'pan-left' else 1
                x += f'+{sign}*iw*0.025*(2*{progress}-1)'
            if motion == 'drift-up': y += f'-ih*0.025*(2*{progress}-1)'
            vf = f"{common},zoompan=z='{zoom}':x='{x}':y='{y}':d=1:s=1080x1920:fps={FPS},trim=duration={duration:.6f},setpts=PTS-STARTPTS,format=yuv420p"
            inputs = ['-loop', '1', '-framerate', str(FPS), '-i', img]
            print(f'{ident} | ảnh ({motion})', flush=True)
        else:
            inputs = ['-f', 'lavfi', '-i', f'color=c=0x100c0b:s=1080x1920:r={FPS}']
            vf = f'trim=duration={duration:.6f},setpts=PTS-STARTPTS,format=yuv420p'
            print(f'{ident} | nền tối — thiếu clip và ảnh', flush=True)
        run([ffmpeg, '-y', '-loglevel', 'error', *inputs, '-an', '-vf', vf, '-t', f'{duration:.6f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out])
    if args.reuse_overlay:
        if not (project / 'overlay.mov').is_file():
            parser.error('Không tìm thấy overlay.mov để tái sử dụng.')
    else:
        run([sys.executable, ROOT / 'capture.py', project, 'overlay'])
    inputs = []
    for seg in segments: inputs += ['-i', seg]
    overlay_index = len(segments); inputs += ['-i', project / 'overlay.mov']
    filters = []
    current = '[0:v]'
    for i in range(1, len(units)):
        name = f'[x{i}]'
        filters.append(f'{current}[{i}:v]xfade=transition=fade:duration={FADE}:offset={scenes[units[i][0]]["start"]:.6f}{name}')
        current = name
    filters.append(f'{current}[{overlay_index}:v]overlay=shortest=1:format=auto,format=yuv420p[vout]')
    voices = []
    for sc in scenes:
        for line in sc['L']:
            audio = project / 'audio' / line['mp3']
            if audio.is_file():
                index = len(segments) + 1 + len(voices)
                inputs += ['-i', audio]
                delay = round((sc['start'] + line['t0']) * 1000)
                filters.append(f'[{index}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={delay}|{delay}[a{len(voices)}]')
                voices.append(f'[a{len(voices)}]')
    if not voices: raise RuntimeError('Không tìm thấy audio trong timeline.')
    filters.append(''.join(voices) + f'amix=inputs={len(voices)}:normalize=0,apad,atrim=0:{total}[voice]')
    if args.music:
        if not args.music.is_file(): raise FileNotFoundError(args.music)
        music_index = len(segments) + 1 + len(voices)
        inputs += ['-stream_loop', '-1', '-i', args.music]
        filters += [f'[{music_index}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-22dB,atrim=0:{total},afade=t=in:st=0:d=1,afade=t=out:st={max(0,total-1.5)}:d=1.5[music]', '[voice]asplit=2[vmain][side]', '[music][side]sidechaincompress=threshold=0.02:ratio=3:attack=30:release=500[duck]', '[vmain][duck]amix=inputs=2:normalize=0[mix]']
        source = '[mix]'
    else: source = '[voice]'
    filters.append(f'{source}loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]')
    output = args.out if args.out else project / 'video-final.mp4'
    output.parent.mkdir(parents=True, exist_ok=True)
    run([ffmpeg, '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(filters), '-map', '[vout]', '-map', '[aout]', '-t', str(total), '-r', str(FPS), '-c:v', 'libx264', '-profile:v', 'high', '-crf', '18', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', output])
    temp_dir.cleanup()
    print('Đã xuất:', output)


if __name__ == '__main__': main()
