# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Hội chứng gan thận" (3 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/hoi-chung-gan-than-2026/ban-goc.md.
Chạy: python tools/gen-hrs.py [p1 p2 p3 n1 n2 ...] → projects/hrs-phan-N/script.json, projects/hrs-ngan-K/script.json
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "hrs")
TEN = "Hội chứng gan thận"
N = 3
PHAN = ["Có phải hội chứng gan thận?", "Albumin, terlipressin, noradrenalin", "Lọc máu, ghép gan và phòng ngừa"]
SRC = "Nguồn: ADQI–ICA 2024 · KASL 2026 · AGA 2022, 2024 · AASLD 2021 · EASL 2018, 2023 · NEJM 2023"
RAIL = [{"k": "dn", "t": "Định nghĩa, cơ chế"}, {"k": "cd", "t": "Chẩn đoán giờ 24"}, {"k": "alb", "t": "Dịch và albumin"},
        {"k": "cm", "t": "Thuốc co mạch"}, {"k": "loc", "t": "Lọc máu, ghép gan"}, {"k": "pn", "t": "Phòng ngừa, theo dõi"}]

LEX = {
    "ADQI–ICA": "a đê quy ai, i xê a", "ADQI": "a đê quy ai", "ICA": "i xê a", "KASL": "ca xồ", "AASLD": "a a ét eo đê", "EASL": "i a xồ", "AGA": "a gờ a",
    "HRS-AKI": "hát rờ ét, a ca i", "HRS-AKD": "hát rờ ét, a ca đê", "HRS-CKD": "hát rờ ét, xê ca đê", "ACLF": "a xê eo ép", "MELD": "meo",
    "CONFIRM": "con phơm", "REVERSE": "ri vớt", "ATTIRE": "ờ tai ơ", "Liver-HERO": "li vơ hi rô", "Cavallin": "ca va lin", "Arora": "a rô ra",
    "Allegretti": "a lê grét ti", "Sort": "xo", "TIPS": "típ", "NGAL": "en gan", "FENa": "phân suất thải natri", "SpO₂": "ét pê ô hai",
    "NSAID": "thuốc chống viêm không steroid", "Child-Pugh": "chai pút", "B-line": "bi lai", "Hb": "hê mô glô bin", "SIRS": "xơ",
    "μg/kg/phút": "mi crô gam mỗi ký mỗi phút", "mL/kg/giờ": "mi li lít mỗi ký mỗi giờ", "mL/phút": "mi li lít mỗi phút", "mg/giờ": "mi li gam mỗi giờ",
    "mg/dL": "mi li gam mỗi đề xi lít", "g/dL": "gam mỗi đề xi lít", "g/kg": "gam mỗi ký", "g/L": "gam mỗi lít", "μg/g": "mi crô gam mỗi gam", "mmHg": "mi li mét thuỷ ngân", "mL": "mi li lít",
}
PAUSE = "Quý vị có thể tạm dừng video để suy nghĩ."
COLS = ["teal", "amber", "violet", "coral", "blue"]


def head(n):
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < N else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": f"{TEN} – Phần {n}: {PHAN[n - 1]}", "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"},
            "voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Bệnh học Hồi sức cấp cứu",
            "part": f"{TEN} · Phần {n}/{N}", "source_short": SRC, "sign": "Thư Viện Y Khoa Online",
            "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))), "brand": {"next": nxt}, "rail": RAIL}


def head_ngan(k):
    h = head(1); h.pop("rail")
    h.update({"title": f"{TEN} – video ngắn {k}", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}, "part": f"{TEN} · Video ngắn",
              "brand": {"intro": False, "outro_s": 3.5, "next": "Trọn bài giảng: link ở bio · bình luận ghim"}, "format": "vertical"})
    return h


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def write(d, slug):
    for i, s in enumerate(d["scenes"], 1):
        s.setdefault("id", f"s{i:02d}")
        if s.get("layout") == "flow" and s.get("rail"):  # vùng vẽ hẹp hơn khi có thanh mục lục
            r = max(n["x"] + n["w"] / 2 for n in s["nodes"])
            if r > 1470:
                f = 1470 / r
                for n in s["nodes"]:
                    n["x"] = round(n["x"] * f); n["w"] = round(n["w"] * f)
        if s.get("notes") and isinstance(s["notes"][0], str):
            n = len(s["lines"]) - 1
            s["notes"] = [{"t": x, "c": COLS[j % 5], "at": min(j, n)} for j, x in enumerate(s["notes"])]
        for k in ("items", "cards", "steps", "rows", "tiles", "groups", "events", "badges", "nodes", "notes", "parts"):  # mốc at phải nằm trong số câu
            for x in s.get(k, []) or []:
                assert not isinstance(x.get("at"), int) or x["at"] < len(s["lines"]), (slug, s["id"], k, x)
    out = os.path.join(ROOT, "projects", slug); os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "script.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    words = sum(len(l.split()) for s in d["scenes"] for l in s["lines"])
    print(slug, len(d["scenes"]), "cảnh", words, "từ, ~", round(words / 140, 1), "phút")


def main(only=None):
    sys.stdout.reconfigure(encoding="utf-8")
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        for k, sc in enumerate(load("ngan").videos(), 1):
            if not only or f"n{k}" in only:
                d = head_ngan(k); d["scenes"] = sc; write(d, f"hrs-ngan-{k}")
    for n in range(1, N + 1):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"hrs-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
