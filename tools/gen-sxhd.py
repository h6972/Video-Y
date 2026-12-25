# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Sốc sốt xuất huyết Dengue người lớn" (4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/soc-sot-xuat-huyet-dengue-2026/ban-goc.md.
Chạy: python tools/gen-sxhd.py [p1 p2 p3 p4 n1 ...] → projects/sxhd-phan-N/script.json, projects/sxhd-ngan-K/script.json
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "sxhd")
TEN = "Sốc sốt xuất huyết Dengue người lớn"
N = 4
PHAN = ["Nhận ra sốc khi vừa hết sốt", "Truyền dịch theo hematocrit", "Khi dịch không đủ: chảy máu, quá tải, vận mạch", "Suy tạng và cơ địa đặc biệt"]
SRC = "Nguồn: Bộ Y tế QĐ 3848/2026 · PAHO 2026 · WHO 2025 · nghiên cứu người lớn TP.HCM 2022–2026"
RAIL = [{"k": "cc", "t": "Cơ chế"}, {"k": "nd", "t": "Nhận diện sốc"}, {"k": "dich", "t": "Truyền dịch"},
        {"k": "tb", "t": "Khi dịch không đủ"}, {"k": "tang", "t": "Suy tạng"}, {"k": "cd", "t": "Cơ địa, xuất viện"}]

LEX = {
    "Dengue": "đen gi", "Ringer lactat": "rinh gơ lắc tát", "Ringer acetat": "rinh gơ a xê tát", "Ringer": "rinh gơ", "hematocrit": "hê ma tô crít", "Hematocrit": "Hê ma tô crít",
    "PAHO": "pa hô", "ABCD": "a bê xê đê", "NS1": "nờ ét một", "glycocalyx": "gờ li cô ca lích", "albumin": "an bu min", "Albumin": "An bu min",
    "dextran": "đếch tran", "Dextran": "Đếch tran", "gelatin": "giê la tin", "HES": "hát e ét", "ferritin": "phe ri tin", "Ferritin": "Phe ri tin",
    "SpO₂": "ét pê ô hai", "INR": "i nờ rờ", "AST": "a ét tê", "ALT": "a eo tê", "BMI": "bê em i", "DDIS": "đê đê i ét", "RR": "nguy cơ tương đối",
    "B-line": "bi lai", "mmol/L": "mi li mon mỗi lít", "G/L": "gi ga mỗi lít", "U/L": "đơn vị mỗi lít", "g/dL": "gam mỗi đề xi lít", "g/L": "gam mỗi lít", "ng/ml": "na nô gam mỗi mi li lít",
    "N-acetylcystein": "nờ a xê tin xít tê in", "NT-proBNP": "nờ tê prô bê en pê", "ECMO": "éc mô", "IVIG": "i vê i giê", "LDH": "lờ đê hát", "CRP": "xê rờ pê", "SGLT2": "ét giê eo tê hai", "HELLP": "heo", "statin": "xta tin", "insulin": "in su lin", "metformin": "mét pho min", "heparin": "hê pa rin", "lactate": "lắc tát", "µg/ml": "mi crô gam mỗi mi li lít", "PT": "pê tê", "ketamin": "kê ta min", "aspirin": "át pi rin", "troponin": "trô pô nin", "fibrinogen": "phi bri nô gen", "µg/kg/phút": "mi crô gam mỗi ký mỗi phút", "ml/kg/giờ": "mi li lít mỗi ký mỗi giờ", "ml/giờ": "mi li lít mỗi giờ", "ml/kg": "mi li lít mỗi ký", "mg/kg": "mi li gam mỗi ký", "g/kg": "gam mỗi ký",
    "mg/m²": "mi li gam mỗi mét vuông", "mmHg": "mi li mét thuỷ ngân", "cmH₂O": "xăng ti mét nước", "ml": "mi li lít", "mg": "mi li gam", "catheter": "ca tê tơ", "X-quang": "ích quang",
    "Singapore": "xinh ga po", "Lancet": "lan xét", "Karachi": "ca ra chi", "Réunion": "rê uy ni ông",
}
PAUSE = "Quý vị có thể tạm dừng video để suy nghĩ."
COLS = ["teal", "amber", "violet", "coral", "blue"]


def head(n):
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < N else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": f"{TEN} – Phần {n}: {PHAN[n - 1]}", "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"},
            "voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Bệnh học Hồi sức cấp cứu",
            "part": f"Sốc Dengue người lớn · Phần {n}/{N}", "source_short": SRC, "sign": "Thư Viện Y Khoa Online",
            "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))), "brand": {"next": nxt}, "rail": RAIL}


def head_ngan(k):
    h = head(1); h.pop("rail")
    h.update({"title": f"{TEN} – video ngắn {k}", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}, "part": "Sốc Dengue người lớn · Video ngắn",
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
        if s.get("layout") == "flow" and s.get("rail") and s.get("note"):
            s["note"].setdefault("w", 1450)
        if s.get("notes") and isinstance(s["notes"][0], str):
            n = len(s["lines"]) - 1
            s["notes"] = [{"t": x, "c": COLS[j % 5], "at": min(j, n)} for j, x in enumerate(s["notes"])]
        for k in ("items", "cards", "steps", "rows", "tiles", "groups", "events", "badges", "nodes", "edges", "curves", "points", "notes", "parts"):  # mốc at phải nằm trong số câu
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"sxhd-ngan-{k}")
    for n in range(1, N + 1):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"sxhd-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
