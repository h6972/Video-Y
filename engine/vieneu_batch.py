"""Tạo hàng loạt MP3 giọng VieNeu từ các tệp JSON {file, lines, voice} trong SPEC_DIR.
Mỗi dòng được tách thêm theo dấu phẩy/chấm phẩy/hai chấm; chèn khoảng lặng theo dấu câu
(PAUSE_COMMA, PAUSE_COLON, PAUSE_END, PAUSE_ITEM giây). SHARD/NSHARD chia việc song song."""
import os, re, json, glob, time
import numpy as np, soundfile as sf
from vieneu import Vieneu
SPEC = os.environ.get("SPEC_DIR", "tools/tam-than-adam"); OUT = os.path.abspath(os.environ.get("OUT", "out"))
SH, NS = int(os.environ.get("SHARD", "0")), int(os.environ.get("NSHARD", "1"))
P_COMMA = float(os.environ.get("PAUSE_COMMA", "0.35")); P_COLON = float(os.environ.get("PAUSE_COLON", "0.55"))
P_END = float(os.environ.get("PAUSE_END", "0.9")); P_ITEM = float(os.environ.get("PAUSE_ITEM", "1.3"))
os.makedirs(OUT, exist_ok=True)

def segments(line):
    """Tách 1 dòng thành [(đoạn, khoảng lặng sau)]; gộp đoạn quá ngắn để giọng không bị vấp."""
    parts = [p.strip() for p in re.split(r"(?<=[,;:.?!])\s+", line.strip()) if p.strip()]
    merged = []
    for p in parts:
        if merged and len(merged[-1]) < 8 and not merged[-1].endswith((".", "?", "!")): merged[-1] += " " + p
        else: merged.append(p)
    out = []
    for k, p in enumerate(merged):
        last = k == len(merged) - 1
        if last: gap = P_ITEM if re.match(r"^(Ý \d+|Câu \d+|Mẹo nhớ|Các ý chính|Hết câu)", line) else P_END
        elif re.match(r"^(Ý \d+|Câu \d+|Hết câu \d+)\.$", p): gap = 0.6
        elif p.endswith((".", "?", "!")): gap = P_END
        elif p.endswith((";", ":")): gap = P_COLON
        else: gap = P_COMMA
        out.append((p.rstrip(",;"), gap))
    return out

def trim(x, sr, thr=0.008):
    """Cắt bớt im lặng sẵn có ở đầu/cuối đoạn để khoảng ngừng đúng như cài đặt."""
    idx = np.where(np.abs(x) > thr)[0]
    if not len(idx): return x
    pad = int(0.04 * sr); return x[max(0, idx[0] - pad): idx[-1] + pad]

files = sorted(glob.glob(f"{SPEC}/*.json"))[SH::NS]
t0 = time.time(); tts = Vieneu(); print("tải mô hình:", round(time.time() - t0), "s", flush=True)
for fp in files:
    c = json.load(open(fp, encoding="utf-8")); v = c.get("voice", "Adam"); t = time.time(); parts = []; sr = 24000
    for ln in c["lines"]:
        for seg, gap in segments(ln):
            try:
                a = tts.infer(seg, voice=v); p = f"{OUT}/_tmp.wav"; tts.save(a, p)
                x, sr = sf.read(p, dtype="float32")
                if x.ndim > 1: x = x.mean(axis=1)
                parts += [trim(x, sr), np.zeros(int(gap * sr), dtype="float32")]
            except Exception as e:
                print("LỖI đoạn:", seg[:80], repr(e)[:200], flush=True)
    name = c["file"].replace(".mp3", ".wav")
    sf.write(f"{OUT}/{name}", np.concatenate(parts), sr)
    print(c["file"], "audio", round(sum(len(p) for p in parts) / sr), "s, tạo", round(time.time() - t), "s", flush=True)
if os.path.exists(f"{OUT}/_tmp.wav"): os.remove(f"{OUT}/_tmp.wav")
