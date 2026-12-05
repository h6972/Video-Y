# -*- coding: utf-8 -*-
"""Chụp still cuối mỗi cảnh (+ giữa đếm ngược) và ghép contact sheet 2 cột.
Dùng: python tools/kiem-stills.py projects/<dự án> <ảnh ra.png> [s05 s06 ...]  (bỏ trống = mọi cảnh)"""
import json, os, subprocess, sys, glob
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
P, OUT = sys.argv[1], sys.argv[2]
only = sys.argv[3:]
t = json.load(open(os.path.join(P, "timeline.json"), encoding="utf-8"))
ts = []
for s in t["scenes"]:
    if s["id"] in ("intro", "outro"):
        continue
    if only and s["id"] not in only:
        continue
    ts.append(round(s["start"] + s["dur"] - 1.5, 2))
    cd = s.get("countdown") or s.get("cd")
    if isinstance(cd, dict) and "t0" in cd:
        ts.append(round(s["start"] + cd["t0"] + 3, 2))
for f in glob.glob(os.path.join(P, "still_*")):
    os.remove(f)
subprocess.run([sys.executable, "engine/capture.py", P, "stills"] + [str(x) for x in ts], check=True)
fs = sorted(glob.glob(os.path.join(P, "still_*.png")), key=lambda f: float(os.path.basename(f)[6:-4]))
ims = [Image.open(f) for f in fs]
w, h = 960, int(960 * ims[0].height / ims[0].width)
cols = 2 if ims[0].width > ims[0].height else 4
if ims[0].height > ims[0].width:
    w, h = 400, int(400 * ims[0].height / ims[0].width)
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (cols * w, rows * h), "white")
for i, im in enumerate(ims):
    S.paste(im.convert("RGB").resize((w, h)), ((i % cols) * w, (i // cols) * h))
S.save(OUT)
for f in fs:
    os.remove(f)
print(len(ims), "ảnh →", OUT)
