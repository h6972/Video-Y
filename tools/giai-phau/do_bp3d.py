"""Đo BodyParts3D bằng Blender: khung bao từng bộ phận và đường giữa cảnh trong → chủ trên (mm, toạ độ gốc).
Chạy: blender -b --factory-startup -P tools/giai-phau/do_bp3d.py -- <thư mục obj>"""
import bpy, sys, os
import numpy as np
O = sys.argv[sys.argv.index("--") + 1]
PARTS = dict(ra="FJ2424", rv="FJ2423", lv="FJ2422", la="FJ2425", wra="FJ2439", wrv1="FJ2419", wrv2="FJ2430", wrv3="FJ2437",
 wlv1="FJ2418", wlv2="FJ2429", wlv3="FJ2435", wla="FJ2438", tri1="FJ2421", tri2="FJ2433", tri3="FJ2436", ao1="FJ1931", ao2="FJ1932", ao3="FJ3411", ao4="FJ3413", ao5="FJ3427",
 pt="FJ2966", svc="FJ3645", ijv="FJ3585", rbcv="FJ3583", lbcv="FJ3482", rscv="FJ3587", cca="FJ3564", rcl="FJ3362", lcl="FJ3237", st1="FJ3153", st2="FJ3178", st3="FJ3290")
P = {}
for k, f in PARTS.items():
    p = os.path.join(O, f + ".obj")
    if not os.path.exists(p): print("THIEU", k, f); continue
    v, n = [], 0
    for l in open(p, encoding="utf-8", errors="replace"):
        if l.startswith("v "): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith("f "): n += 1
    v = np.array(v); P[k] = v
    print(f"{k:5s} {f} dinh {len(v):6d} mat {n:6d}  min {np.round(v.min(0),1)} max {np.round(v.max(0),1)}")
for k in ("ijv", "rbcv", "svc"):
    v = P[k]; z0, z1 = v[:, 2].min(), v[:, 2].max(); print(k)
    for z in np.linspace(z0 + 2, z1 - 2, 9):
        s = v[abs(v[:, 2] - z) < 3]
        if len(s): print("  z %.0f tam %s rong %s" % (z, np.round((s.min(0) + s.max(0)) / 2, 1)[:2], np.round(s.max(0) - s.min(0), 1)[:2]))
