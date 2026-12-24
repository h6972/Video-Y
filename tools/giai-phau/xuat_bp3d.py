"""Làm mịn, giảm lưới BodyParts3D bằng Blender rồi xuất engine/vendor/bodyparts3d/nguc.js (toạ độ của theme thu-thuat, cm).
Chạy: blender -b --factory-startup -P tools/giai-phau/xuat_bp3d.py -- <thư mục obj> <tệp ra .js>
Nguồn: BodyParts3D, © The Database Center for Life Science, CC BY 4.0. Đã chỉnh sửa: làm mịn, giảm lưới, phóng 1,18 lần,
dời để tĩnh mạch cảnh trong phải khớp khối cổ; lớp cơ tim (epi) dựng bằng cách nới lòng các buồng tim, không có trong dữ liệu gốc."""
import bpy, sys, os, base64, json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
O, OUT = sys.argv[sys.argv.index("--") + 1:][:2]
K, Z0 = .118, 1417.0                      # mm -> cm cảnh; mức điểm vào da (c = -1,10)
def sc(v): v = np.asarray(v, float); return np.stack([-v[..., 0]*K - 26.7*K, -v[..., 1]*K - 118*K - 1.52, -(v[..., 2]-Z0)*K - 1.10], -1)

def load(fs):
    V, F = [], []
    for f in fs:
        n = len(V)
        for l in open(os.path.join(O, f + ".obj"), encoding="utf-8", errors="replace"):
            if l.startswith("v "): V.append([float(x) for x in l.split()[1:4]])
            elif l.startswith("f "): F.append([int(a.split("/")[0]) - 1 + n for a in l.split()[1:]])
    me = bpy.data.meshes.new("m"); me.from_pydata(V, [], F); me.validate()
    ob = bpy.data.objects.new("o", me); bpy.context.scene.collection.objects.link(ob); return ob
def mod(ob, *ms):
    for t, kw in ms:
        m = ob.modifiers.new(t, t)
        for k, v in kw.items(): setattr(m, k, v)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.clear(); ob.data = me; return ob
def weld(ob):
    import bmesh
    b = bmesh.new(); b.from_mesh(ob.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.02); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(ob.data); b.free(); return ob
def remesh(ob, vx, it, tris, infl=0):
    ms = []
    if infl: ms.append(("DISPLACE", dict(strength=infl, mid_level=0)))
    ms += [("REMESH", dict(mode="VOXEL", voxel_size=vx)), ("SMOOTH", dict(factor=.5, iterations=it))]
    mod(ob, *ms); n = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    if n > tris: mod(ob, ("DECIMATE", dict(ratio=tris / n)))
    return ob
R = {}
def out(name, ob):
    ob.data.calc_loop_triangles(); v = np.array([x.co for x in ob.data.vertices]); f = np.array([t.vertices for t in ob.data.loop_triangles])
    p = sc(v); f = f[:, ::1]
    q = np.round(p * 800).astype("<i2"); assert abs(p).max() < 40
    big = len(p) > 65535; R[name] = dict(p=base64.b64encode(q.tobytes()).decode(), i=base64.b64encode(f.astype("<u4" if big else "<u2").tobytes()).decode(), b=int(big))
    print(f"{name:6s} dinh {len(p):6d} tam giac {len(f):6d}  min {np.round(p.min(0),1)} max {np.round(p.max(0),1)}"); return ob
for n, f in dict(rcl="FJ3362", lcl="FJ3237").items(): out(n, remesh(weld(load([f])), 1.1, 10, 7000))
out("st", remesh(weld(load(["FJ3178", "FJ3290", "FJ3153"])), 1.3, 8, 9000))
cav = {k: weld(load([f])) for k, f in dict(ra="FJ2424", rv="FJ2423", lv="FJ2422", la="FJ2425").items()}
BV = {k: BVHTree.FromPolygons([v.co for v in o.data.vertices], [p.vertices for p in o.data.polygons]) for k, o in cav.items()}
# cơ tim: nới từng buồng rồi hợp lại
ep = []
for k, t in dict(ra=3, la=3, rv=4.5, lv=10).items():
    c = cav[k].copy(); c.data = c.data.copy(); bpy.context.scene.collection.objects.link(c); ep.append(remesh(c, 1.8, 6, 10**7, t))
bpy.ops.object.select_all(action="DESELECT")
for o in ep: o.select_set(True)
bpy.context.view_layer.objects.active = ep[0]; bpy.ops.object.join(); out("epi", remesh(ep[0], 1.8, 14, 16000))
for k, o in cav.items(): out(k, remesh(o, 1.4, 6, 7000))
out("tri", remesh(weld(load(["FJ2421", "FJ2433", "FJ2436"])), .7, 3, 7000))
out("ao", remesh(weld(load(["FJ1931", "FJ3411", "FJ3413"])), 1.4, 6, 8000)); out("pt", remesh(weld(load(["FJ2966"])), 1.2, 6, 5000))
out("lbcv", remesh(weld(load(["FJ3482"])), 1.0, 5, 4000)); out("rscv", remesh(weld(load(["FJ3587"])), 1.0, 5, 3500))
# đường dây dẫn: kiểm các điểm có nằm trong lòng buồng tim không
def inside(k, p):
    d = Vector((.013, .021, 1)).normalized(); o = Vector(p); n = 0
    for _ in range(60):
        h = BV[k].ray_cast(o, d)
        if h[0] is None: break
        n += 1; o = h[0] + d * 1e-3
    return n % 2 == 1
def lead(k, p): h = BV[k].find_nearest(Vector(p)); return round(h[3], 1)
tv = np.array([v.co for v in weld(load(["FJ2421", "FJ2433", "FJ2436"])).data.vertices]); print("van ba la tam", np.round((tv.min(0) + tv.max(0)) / 2, 1), "tb", np.round(tv.mean(0), 1))
for nm, p in [("cho noi", (-15.4, -115, 1277)), ("nhi1", (-14, -122, 1258)), ("nhi2", (-10, -127, 1238)), ("van", (1, -134, 1218)), ("that1", (14, -145, 1208)), ("that2", (26, -155, 1202)), ("that3", (37, -161, 1198)), ("that4", (46, -163, 1194))]:
    print(f"{nm:8s}", p, "->", np.round(sc(p), 2), {k: (inside(k, p), lead(k, p)) for k in ("ra", "rv")})
print("cho noi chu tren-nhi, c =", sc((-15.4, -115, 1277))[2])
open(OUT, "w", encoding="utf-8", newline="\n").write("/* BodyParts3D, © The Database Center for Life Science, CC BY 4.0 · đã chỉnh sửa, xem tools/giai-phau/xuat_bp3d.py */\nwindow.BP3D=" + json.dumps(R) + ";\n")
print("->", OUT, os.path.getsize(OUT) // 1024, "KB")
