"""Chép ảnh mới và sinh lại script.json, không chạy TTS.

Dùng: python tools/chep-anh-ai.py <thư mục chứa canh.json> <thư mục dự án>
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('project', type=Path)
    args = parser.parse_args()
    source = args.source / 'canh.json' if args.source.is_dir() else args.source
    data = json.loads(source.read_text(encoding='utf-8-sig'))
    images = args.project / 'img'
    images.mkdir(parents=True, exist_ok=True)
    placeholder = images / 'giu-cho.svg'
    placeholder.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs><radialGradient id="a"><stop stop-color="#30221c"/><stop offset="1" stop-color="#100c0b"/></radialGradient></defs><path fill="url(#a)" d="M0 0h1080v1920H0z"/></svg>', encoding='utf-8')
    scenes = []
    copied = 0
    for scene in data['canh']:
        sid = str(scene['id'])
        if not re.fullmatch(r'[\w-]+', sid):
            raise ValueError(f'ID cảnh không hợp lệ: {sid}')
        original = source.parent / 'anh' / f'{sid}.jpg'
        target = images / f'{sid}.jpg'
        if original.is_file():
            shutil.copy2(original, target)
            copied += 1
        scenes.append({'id': sid, 'layout': 'photo', 'lines': [scene['loi']],
                       'nhan': scene.get('nhan', ''),
                       'chuyen_dong': scene['chuyen_dong'],
                       'image': f'img/{sid}.jpg' if target.is_file() else 'img/giu-cho.svg',
                       **({'endcard': scene['endcard']} if scene.get('endcard') else {})})
    script = {'title': data.get('tieu_de', 'Bí ẩn cơ thể'), 'format': 'vertical',
              'theme': 'anh-ai', 'gsap': True, 'tts': 'vieneu',
              'vieneu': {'voice': 'Adam', 'tempo': 1.05},
              'voice': 'vi-VN-NamMinhNeural', 'rate': '+0%', 'head': 0.2, 'tail': 0.45}
    old = args.project / 'script.json'
    if old.is_file():  # giữ các cài đặt đã chỉnh tay (giọng, head/tail, lexicon...)
        script.update({k: v for k, v in json.loads(old.read_text(encoding='utf-8-sig')).items() if k != 'scenes'})
    script['scenes'] = scenes
    (args.project / 'script.json').write_text(json.dumps(script, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(f'{len(scenes)} cảnh; chép {copied} ảnh; {sum(s["image"].endswith(".svg") for s in scenes)} ảnh giữ chỗ.')


if __name__ == '__main__':
    main()
