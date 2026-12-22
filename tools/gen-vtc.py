# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Viêm tụy cấp" (4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/viem-tuy-cap-2026/ban-goc.md.
Chạy: python tools/gen-vtc.py [p1 p2 ... n1 n2 ...] → projects/vtc-phan-N/script.json, projects/vtc-ngan-K/script.json
Nội dung từng phần ở tools/vtc/pN.py, video ngắn ở tools/vtc/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "vtc")
TEN = "Viêm tụy cấp"
PHAN = ["Chẩn đoán, phân độ và tiên lượng", "72 giờ đầu: dịch, giảm đau, nhập hồi sức",
        "Kháng sinh, dinh dưỡng, đường mật, áp lực ổ bụng", "Hoại tử nhiễm trùng, thể đặc biệt và sau xuất viện"]
SRC = "Nguồn: IAP/APA 2025 · ACG 2024 · SFAR 2022 · WSES 2019 · Atlanta 2012 · UEG 2026 · AGA 2020 · ESPEN"
RAIL = [{"k": "dn", "t": "Định nghĩa, bệnh sinh"}, {"k": "cd", "t": "Chẩn đoán, phân độ"}, {"k": "hs", "t": "Hồi sức 72 giờ đầu"},
        {"k": "nt", "t": "Nhiễm trùng, dinh dưỡng"}, {"k": "can", "t": "Đường mật, can thiệp"}, {"k": "db", "t": "Thể đặc biệt, theo dõi"}]

LEX = {
    "IAP/APA": "i a pê, a pê a", "IAP": "i a pê", "ACG": "a xê gờ", "SFAR": "ét phe", "WSES": "vê kép ét e ét", "UEG": "u e gờ", "AGA": "a gờ a",
    "ESPEN": "ét pen", "ESGE": "e ét gờ e", "DBC": "đê bê xê", "iLATAM": "i la tam", "BISAP": "bi sáp", "APACHE": "a pa chi", "SIRS": "xơ",
    "CTSI": "xê tê ét i", "WATERFALL": "uô tơ phôn", "WATERLAND": "uô tơ len", "PYTHON": "pai thon", "APEC": "a péc", "PONCHO": "pôn chô",
    "PANTER": "pan tơ", "TENSION": "ten sần", "POINTER": "poi nơ", "PROPATRIA": "prô pa tri a", "REDOXS": "ri đốc",
    "ERCP": "e rờ xê pê", "MRCP": "em rờ xê pê", "EUS": "siêu âm nội soi", "LAMS": "lam", "VARD": "va", "APFC": "a pê ép xê", "ANC": "a en xê", "WON": "uôn",
    "CRP": "xê rờ pê", "PCT": "procalcitonin", "IL-6": "in tơ lơ kin sáu", "Hct": "hematocrit", "BUN": "bê u en", "NRS": "en rờ ét", "VAS": "va",
    "PTH": "pê tê hát", "HbA1c": "hát bê a một xê", "PaO₂/FiO₂": "pê a ô hai trên phi ô hai", "P/F": "pê trên ép", "FiO₂": "phi ô hai", "PaO₂": "pê a ô hai",
    "ARDS": "a rờ đê ét", "AKI": "tổn thương thận cấp", "NSAID": "thuốc kháng viêm không steroid", "CT": "xê tê", "MRI": "em rờ i", "CCI": "xê xê i",
    "aRR": "nguy cơ tương đối hiệu chỉnh", "RR": "nguy cơ tương đối", "OR": "tỷ số chênh", "AUC": "diện tích dưới đường cong", "PPV": "giá trị tiên đoán dương",
    "Petrov": "pê tơ rốp", "Atlanta": "át lan ta", "Marshall": "mác san", "Ranson": "ran xơn", "Imrie": "im ri", "Balthazar": "ban tha da", "Cochrane": "cốc ren",
    "Candida": "can đi đa", "Enterococcus": "en tê rô cốc cút", "Pseudomonas": "xi u đô mô nát",
    "mL/kg/giờ": "mi li lít mỗi ký mỗi giờ", "mL/kg": "mi li lít mỗi ký", "mg/dL": "mi li gam mỗi đề xi lít", "ng/mL": "na nô gam mỗi mi li lít",
    "mmHg": "mi li mét thuỷ ngân", "mg/L": "mi li gam mỗi lít", "g/kg/ngày": "gam mỗi ký mỗi ngày", "kcal/kg/ngày": "ki lô ca lo mỗi ký mỗi ngày",
    "đơn vị/kg/giờ": "đơn vị mỗi ký mỗi giờ", "mg/g": "mi li gam mỗi gam", "mL/giờ": "mi li lít mỗi giờ", "µmol/L": "mi crô mol mỗi lít", "mL": "mi li lít",
}


def head(n):
    title = f"{TEN} – Phần {n}: {PHAN[n - 1]}"
    part = f"{TEN} · Phần {n}/4"
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": title, "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
            "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Bệnh học Hồi sức cấp cứu", "part": part, "source_short": SRC,
            "sign": "Thư Viện Y Khoa Online", "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))),
            "brand": {"next": nxt}, "rail": RAIL}


PAUSE = "Quý vị có thể tạm dừng video để suy nghĩ."


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


COLS = ["teal", "amber", "violet", "coral", "blue"]


def write(d, slug):
    for i, s in enumerate(d["scenes"], 1):
        s.setdefault("id", f"s{i:02d}")
        if s.get("layout") == "flow" and s.get("rail"):  # vùng vẽ hẹp hơn khi có thanh mục lục
            r = max(n["x"] + n["w"] / 2 for n in s["nodes"])
            if r > 1470:
                f = 1470 / r
                for n in s["nodes"]:
                    n["x"] = round(n["x"] * f); n["w"] = round(n["w"] * f)
        if s.get("notes") and isinstance(s["notes"][0], str):  # ghi chú cột phải dạng chuỗi → thẻ
            n = len(s["lines"]) - 1
            s["notes"] = [{"t": x, "c": COLS[j % 5], "at": min(j, n)} for j, x in enumerate(s["notes"])]
    out = os.path.join(ROOT, "projects", slug)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "script.json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    words = sum(len(l.split()) for s in d["scenes"] for l in s["lines"])
    print(slug, len(d["scenes"]), "cảnh", words, "từ, ~", round(words / 140, 1), "phút")


def head_ngan(k):
    h = head(1)
    h.pop("rail")
    h.update({"title": f"{TEN} – video ngắn {k}", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}, "part": f"{TEN} · Video ngắn",
              "brand": {"intro": False, "outro_s": 3.5, "next": "Trọn bài giảng: link ở bio · bình luận ghim"}, "format": "vertical"})
    return h


def main(only=None):
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        for k, sc in enumerate(load("ngan").videos(PAUSE), 1):
            if not only or f"n{k}" in only:
                d = head_ngan(k); d["scenes"] = sc; write(d, f"vtc-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"vtc-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
