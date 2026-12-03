"""Tạo hàng loạt MP3 giọng VieNeu từ các tệp JSON {file, lines, voice} trong SPEC_DIR.
SHARD/NSHARD chia việc cho nhiều job song song. Xuất WAV vào OUT (ffmpeg đổi sang MP3 sau)."""
import os, sys, json, glob, time
import numpy as np, soundfile as sf
from vieneu import Vieneu
SPEC = os.environ.get("SPEC_DIR", "tools/tam-than-adam"); OUT = os.path.abspath(os.environ.get("OUT", "out"))
SH, NS = int(os.environ.get("SHARD", "0")), int(os.environ.get("NSHARD", "1"))
os.makedirs(OUT, exist_ok=True)
files = sorted(glob.glob(f"{SPEC}/*.json"))[SH::NS]
t0 = time.time(); tts = Vieneu(); print("tải mô hình:", round(time.time() - t0), "s", flush=True)
for fp in files:
    c = json.load(open(fp, encoding="utf-8")); v = c.get("voice", "Adam"); t = time.time(); parts = []; sr = 24000
    for ln in c["lines"]:
        try:
            a = tts.infer(ln, voice=v); p = f"{OUT}/_tmp.wav"; tts.save(a, p)
            x, sr = sf.read(p, dtype="float32")
            if x.ndim > 1: x = x.mean(axis=1)
            parts += [x, np.zeros(int(0.4 * sr), dtype="float32")]
        except Exception as e:
            print("LỖI dòng:", ln[:80], repr(e)[:200], flush=True)
    name = c["file"].replace(".mp3", ".wav")
    sf.write(f"{OUT}/{name}", np.concatenate(parts), sr)
    print(c["file"], "audio", round(sum(len(p) for p in parts) / sr), "s, tạo", round(time.time() - t), "s", flush=True)
if os.path.exists(f"{OUT}/_tmp.wav"): os.remove(f"{OUT}/_tmp.wav")
