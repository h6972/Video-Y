"""Tính thời lượng từng câu/cảnh từ kịch bản (hoặc từ file MP3 thật nếu có) và
ghép vào template HTML -> video.html. Xuất thêm SSML cho Microsoft TTS."""
import json, re, os, sys, subprocess
from urllib.parse import quote
from xml.sax.saxutils import escape

D = os.path.abspath(sys.argv[1])  # thư mục dự án video
S = json.load(open(os.path.join(D, "script.json"), encoding="utf-8"))

SYL_PER_SEC = S.get("syl_per_sec", 4.0)      # tốc độ đọc ước tính khi chưa có audio thật
LINE_GAP = 0.35
HEAD, TAIL = S.get("head", 0.7), S.get("tail", 0.9)  # video ngắn: đặt nhỏ trong script.json

SUB = [
    ("từ hai trăm chín mươi nghìn đến sáu trăm năm mươi nghìn", "290.000–650.000"),
    ("ba đến năm triệu", "3–5 triệu"), ("một tỷ", "1 tỷ"),
    ("mười đến mười lăm phần trăm", "10–15%"), ("mười đến mười lăm phút", "10–15 phút"),
    ("H A", "HA"), ("N A", "NA"), ("bốn mươi tám giờ", "48 giờ"),
    ("ngày hai mươi tám", "ngày 28"), ("hai phẩy mười bảy phần trăm", "2,17%"),
    ("mười một phẩy bảy mươi sáu phần trăm", "11,76%"),
    ("ba mươi đến tám mươi ba phần trăm", "30–83%"),
]

SUB += [tuple(x) for x in S.get("display", [])]

def subtitle(text):
    for a, b in SUB:
        text = text.replace(a, b)
    return text

def chunks(text, maxc=88):
    """Chia câu dài thành các mảnh phụ đề, ưu tiên cắt ở dấu phẩy/hai chấm."""
    if len(text) <= maxc:
        return [text]
    parts = re.split(r"(?<=[,:;])\s+", text)
    out, cur = [], ""
    for p in parts:
        if cur and len(cur) + 1 + len(p) > maxc:
            out.append(cur); cur = p
        else:
            cur = (cur + " " + p).strip()
    if cur: out.append(cur)
    final = []
    for c in out:   # mảnh vẫn quá dài -> cắt theo từ
        while len(c) > maxc + 20:
            cut = c.rfind(" ", 0, maxc)
            final.append(c[:cut]); c = c[cut + 1:]
        final.append(c)
    return final

def audio_len(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

# ---- nhận diện thương hiệu: đoạn mở logo + màn hình kết (YouTube end screen) ----
BR = S.get("brand")
if BR and not any(sc.get("layout") == "brand" for sc in S["scenes"]):
    if BR.get("intro", True):
        S["scenes"].insert(0, {"id": "intro", "layout": "brand", "chapter": "", "title": "", "lines": [],
                               "hold": BR.get("intro_s", 4.2), "_brand": 1})
    if BR.get("outro", True):
        S["scenes"].append({"id": "outro", "layout": "endscreen", "chapter": "", "title": "", "lines": [],
                            "hold": BR.get("outro_s", 18), "next": BR.get("next", ""), "_brand": 1})

t = 0.0
for sc in S["scenes"]:
    sc["start"] = round(t, 3)
    local = HEAD
    audio_dir = os.path.join(D, "audio")
    sc_lines = []
    for i, line in enumerate(sc["lines"]):
        mp3 = next((os.path.join(audio_dir, f"{sc['id']}_{i+1}.{e}") for e in ("flac", "wav", "mp3")
                    if os.path.exists(os.path.join(audio_dir, f"{sc['id']}_{i+1}.{e}"))), None)
        dur = audio_len(mp3) if mp3 else len(line.split()) / SYL_PER_SEC
        sub = subtitle(line)
        pieces = chunks(sub)
        total = sum(len(p) for p in pieces)
        pt = local
        subs = []
        for p in pieces:
            pd = dur * len(p) / total
            subs.append({"t0": round(pt, 3), "t1": round(pt + pd, 3), "text": p})
            pt += pd
        sc_lines.append({"t0": round(local, 3), "t1": round(local + dur, 3), "subs": subs,
                         "say": line, "mp3": os.path.basename(mp3) if mp3 else f"{sc['id']}_{i+1}.mp3"})
        local += dur + LINE_GAP
        cd = sc.get("countdown")  # đếm ngược sau câu "tạm dừng video": {"after": chỉ số câu, "s": giây}
        if cd and cd.get("after") == i:
            sc["cd"] = {"t0": round(local - LINE_GAP + 0.2, 3), "s": cd.get("s", 8)}
            local += cd.get("s", 8) + 0.4
    sc["L"] = sc_lines
    sc["dur"] = round(max(local - LINE_GAP + TAIL, sc.get("hold", 0)), 3)
    t += sc["dur"]
S["total"] = round(t, 3)

json.dump(S, open(os.path.join(D, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
tp = os.path.join(D, "template.html")
if not os.path.exists(tp):  # bài giảng dạng slide dùng khung chung
    tp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lecture.html")
tpl = open(tp, encoding="utf-8").read()
th = S.get("theme")  # giao diện theo loại loạt bài: engine/themes/<theme>/{theme.css,layouts.js}
_cd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "themes", "common")  # layout dùng chung mọi giao diện
if os.path.isdir(_cd):
    _rc = lambda f: open(os.path.join(_cd, f), encoding="utf-8").read() if os.path.exists(os.path.join(_cd, f)) else ""
    _css = "".join(_rc(f) for f in ["theme.css"] + sorted(f for f in os.listdir(_cd) if f.endswith(".css") and f != "theme.css"))
    _js = "".join(_rc(f) for f in ["layouts.js"] + sorted(f for f in os.listdir(_cd) if f.endswith(".js") and f != "layouts.js"))
    tpl = tpl.replace("/*__THEME_CSS__*/", _css + "\n/*__THEME_CSS__*/").replace("/*__THEME_JS__*/", _js + "\n/*__THEME_JS__*/")
if th and th != "guideline":
    tdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "themes", th)
    rd = lambda f: open(os.path.join(tdir, f), encoding="utf-8").read() if os.path.exists(os.path.join(tdir, f)) else ""
    tpl = tpl.replace("/*__THEME_CSS__*/", rd("theme.css")).replace("/*__THEME_JS__*/", rd("layouts.js"))
# Theme có mô hình 3D: nạp three.js cục bộ (engine/vendor/three-0.188.0), không cần mạng.
if re.search(r"\bTHREE\.|\bT=THREE\b", tpl):
    _vd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor")
    _js3 = [os.path.join(_vd, "three-0.188.0", "three.iife.js")] + ([os.path.join(_vd, "bodyparts3d", "nguc.js")] if "BP3D" in tpl else [])
    S["webgl"] = True
    json.dump(S, open(os.path.join(D, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tpl = tpl.replace("<script>", "".join(f'<script src="{quote(os.path.relpath(x, D).replace(os.sep, "/"), safe="/")}"></script>\n' for x in _js3) + "<script>", 1)
# Chỉ biến đổi khung render khi dự án/theme thực sự đăng ký GSAP.
if S.get("gsap") is True or re.search(r"\bGSAP_SCENES\b", tpl):
    engine_dir = os.path.dirname(os.path.abspath(__file__))
    scripts = []
    for name in ("gsap", "SplitText", "DrawSVGPlugin", "MorphSVGPlugin",
                 "MotionPathPlugin", "CustomEase", "TextPlugin"):
        path = os.path.join(engine_dir, "vendor", "gsap-3.15.0", name + ".min.js")
        if not os.path.isfile(path):
            raise FileNotFoundError(path)
        try:
            src = quote(os.path.relpath(path, D).replace(os.sep, "/"), safe="/")
        except ValueError:  # Windows: dự án nằm trên ổ đĩa khác engine
            from pathlib import Path
            src = Path(path).as_uri()
        scripts.append(f'<script src="{src}"></script>')
    tpl = tpl.replace("<script>", "\n".join(scripts) + "\n<script>", 1)
    hook = "    el.style.display='block';"
    ready = "if(!location.search.includes('capture'))"
    if hook not in tpl or ready not in tpl or "window.FONTS_READY=" not in tpl:
        raise ValueError("Template GSAP cần dùng khung render/FONTS_READY của engine/lecture.html")
    tpl = tpl.replace(hook, hook + "\n    window.VIDEO_GSAP.seek(S,lt);", 1)
    bridge = open(os.path.join(engine_dir, "gsap-bridge.js"), encoding="utf-8").read()
    tpl = tpl.replace(ready, bridge + "\n" + ready, 1)
    # Preview cũng chờ tách chữ/tạo timeline xong rồi mới chạy vòng render cũ.
    tpl = tpl.replace("if(!location.search.includes('capture')){", "if(!location.search.includes('capture')) window.FONTS_READY.then(()=>{", 1)
    tpl = tpl.replace("requestAnimationFrame(loop)})();}", "requestAnimationFrame(loop)})();});", 1)
open(os.path.join(D, "video.html"), "w", encoding="utf-8").write(
    tpl.replace("/*__TIMELINE__*/null", json.dumps(S, ensure_ascii=False)))

# ---- SSML cho Microsoft TTS: 1 file / cảnh, mỗi câu là 1 khối riêng ----
os.makedirs(os.path.join(D, "ssml"), exist_ok=True)
LEX = {  # cách đọc thuật ngữ
    "SARS-CoV-2": "sa sờ cô vi hai", "RSV": "a ét vi", "RT-PCR": "a tê pê xê a",
    "H3N2": "hát ba en hai",
}
def to_ssml(line):
    x = escape(line)
    for k, v in LEX.items():
        x = x.replace(escape(k), f'<sub alias="{v}">{escape(k)}</sub>')
    return x

full = []
for sc in S["scenes"]:
    for i, ln in enumerate(sc["L"]):
        body = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="vi-VN">'
                f'<voice name="{S["voice"]}"><prosody rate="{S["rate"]}">{to_ssml(ln["say"])}</prosody></voice></speak>')
        open(os.path.join(D, "ssml", f"{sc['id']}_{i+1}.ssml"), "w", encoding="utf-8").write(body)
    full.append(f'<!-- {sc["id"]} · {sc.get("chapter", "")} -->\n' + "\n".join(
        f'<p>{to_ssml(l["say"])}</p><break time="350ms"/>' for l in sc["L"]))
open(os.path.join(D, "kich-ban-full.ssml"), "w", encoding="utf-8").write(
    f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="vi-VN">\n'
    f'<voice name="{S["voice"]}"><prosody rate="{S["rate"]}">\n' + "\n<break time=\"800ms\"/>\n".join(full) +
    "\n</prosody></voice></speak>\n")
print("total", S["total"], [(s["id"], s["dur"]) for s in S["scenes"]])
