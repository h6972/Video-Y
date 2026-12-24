"""Dựng hình: chụp từng khung video.html -> MP4 (song song nhiều tiến trình).
Dùng: capture.py <thư mục dự án> video [số luồng]
      capture.py <thư mục dự án> stills t1 t2 ..."""
import sys, os, subprocess, json, multiprocessing as mp
from playwright.sync_api import sync_playwright
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
FPS = 25

def open_page(p, D, overlay=False):
    tl = json.load(open(f'{D}/timeline.json', encoding='utf-8'))
    # cảnh 3D: dùng card đồ hoạ khi có (Windows); máy không có card thì Chromium tự dựng bằng CPU, chậm hơn
    gl = (['--use-angle=d3d11'] if os.name == 'nt' else []) + ['--enable-gpu', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader']
    b = p.chromium.launch(args=gl if tl.get('webgl') else [])
    v = tl.get('format') == 'vertical'
    pg = b.new_page(viewport={'width': 1080, 'height': 1920} if v else {'width': 1920, 'height': 1080})
    pg.goto(f'file://{D}/video.html?capture' + ('&overlay' if overlay else ''));  pg.evaluate('FONTS_READY'); pg.wait_for_timeout(500)
    return b, pg

def seg(args):
    D, k, f0, f1, overlay = args
    fps = 30 if overlay else FPS
    out = f'{D}/_seg{k:02d}.mov' if overlay else f'{D}/_seg{k:02d}.mp4'
    ff = subprocess.Popen([os.environ.get('VIDEO_Y_FFMPEG', 'ffmpeg'), '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
                           *(['-c:v', 'qtrle', '-pix_fmt', 'argb'] if overlay else ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'veryfast']), out],
                          stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b, pg = open_page(p, D, overlay)
        for i in range(f0, f1):
            pg.evaluate(f'render({i / fps})')
            ff.stdin.write(pg.screenshot(type='png', omit_background=True) if overlay else pg.screenshot(type='jpeg', quality=90))
            if (i - f0) % 1000 == 0: print(f'luồng {k}: {i - f0}/{f1 - f0}', flush=True)
        b.close()
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError(f'FFmpeg th?t b?i khi ghi {out}')
    return out

if __name__ == '__main__':
    D = os.path.abspath(sys.argv[1]); mode = sys.argv[2]
    if mode == 'overlay': FPS = 30
    if mode == 'stills':
        with sync_playwright() as p:
            b, pg = open_page(p, D)
            for t in map(float, sys.argv[3:]):
                pg.evaluate(f'render({t})'); pg.screenshot(path=f'{D}/still_{t:06.1f}.png')
            b.close()
        sys.exit()
    total = json.load(open(f'{D}/timeline.json', encoding='utf-8'))['total']
    n = int(total * FPS) + 1
    W = int(sys.argv[3]) if len(sys.argv) > 3 else max(1, min(4, os.cpu_count() or 1))
    step = -(-n // W)
    jobs = [(D, k, k * step, min(n, (k + 1) * step), mode == 'overlay') for k in range(W) if k * step < n]
    with mp.Pool(len(jobs)) as pool:
        segs = pool.map(seg, jobs)
    lst = f'{D}/_segs.txt'
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    subprocess.run([os.environ.get('VIDEO_Y_FFMPEG', 'ffmpeg'), '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    f"{D}/{'overlay.mov' if mode == 'overlay' else 'video-silent.mp4'}"], check=True)
    for s in segs + [lst]: os.remove(s)
    print('->', 'overlay.mov' if mode == 'overlay' else 'video-silent.mp4', n, 'khung,', len(jobs), 'luồng')
