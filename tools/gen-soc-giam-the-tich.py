# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Sốc giảm thể tích" (4 phần + 2 video ngắn).
Nội dung lấy từ chuyên đề đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/soc-giam-the-tich-2026 (ban-goc.md, chuyen-de/md/).
Chạy: python tools/gen-soc-giam-the-tich.py [p1 p2 ... n1 n2] → projects/soc-giam-the-tich-phan-N, soc-giam-the-tich-ngan-K
Nội dung từng phần ở tools/sgt/pN.py, video ngắn ở tools/sgt/ngan.py.
"""
import importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "sgt")
TEN = "Sốc giảm thể tích"
PHAN = ["Sinh lý bệnh, nhận diện và phân độ", "Hồi sức ban đầu: cầm máu, đích huyết áp, dịch và vận mạch",
        "Máu, chế phẩm và điều trị rối loạn đông máu", "Ngoài chấn thương, sốc bỏng và áp dụng tại giường"]
THEME = {1: "sinh-ly", 2: "", 3: "", 4: ""}
SRC = "Nguồn: Hướng dẫn châu Âu chảy máu chấn thương 2023 · ATLS 11 (2025) · ESICM dịch 2024–2025 · ESICM truyền máu 2021 · BSH 2022 · EAST 2017 · WHO 2025 · ESGE, ACG 2021 · ABA 2024 · thử nghiệm gốc · Cannon NEJM 2018 · Marino, Guyton"

LEX = {
    "PATCH-Trauma": "pát chờ trô ma", "CRYOSTAT-2": "crai ô xtát hai", "UK-REBOA": "u ka rê bô a", "CRASH-2": "crát hai", "CRASH-3": "crát ba",
    "PROPPR": "prốp pơ", "PAMPer": "pam pơ", "COMBAT": "com bát", "RePHILL": "rê phin", "SWiFT": "xuýp", "TOWAR": "tô oa",
    "STAAMP": "xtam", "HALT-IT": "hôn ít", "WOMAN": "u mần", "PROCOAG": "prô cô ác", "ITACTIC": "i tác tích", "REBOA": "rê bô a",
    "CRISTAL": "cri xtan", "SAFE": "xêi", "ROC": "rốc", "ATLS": "a tê eo ét", "ESICM": "e ét i xê em", "BSH": "bê ét hát",
    "EAST": "ít", "ESGE": "e ét gờ e", "ESAIC": "e ét ai xê", "ACG": "a xê gờ", "ABA": "a bê a", "FDA": "ép đê a",
    "eFAST": "e phát", "FAST": "phát", "ROTEM": "rô tem", "TEG": "tê e gờ", "LY30": "e li ba mươi", "4F-PCC": "pê xê xê bốn yếu tố", "PCC": "pê xê xê",
    "Bickell": "bích cồn", "Schreiber": "srai bơ", "Carrick": "ca rích", "Mutschler": "mút xlơ", "Guly": "gu li", "Nunez": "nu nhét",
    "Standl": "xtan đồ", "Guyton": "gai tơn", "Richards": "ri chát", "Cannon": "ca nần", "Indorewala": "in đô rê oa la", "Bouglé": "bu gơ lê",
    "Kreimeier": "crai mai ơ", "Myburgh": "mai bơc", "Maier": "mai ơ", "Annane": "a nan", "Sims": "xim", "Marino": "ma ri nô", "Moore": "mua",
    "Glasgow-Blatchford": "gờ lát gâu blát phớt", "Glasgow": "gờ lát gâu", "Ringer lactate": "rinh gơ lắc tát",
    "SpO₂": "SpO hai", "CO₂": "CO hai", "mL/kg/giờ": "mi li lít mỗi ký mỗi giờ", "mL/kg": "mi li lít mỗi ký", "U/kg": "đơn vị mỗi ký",
    "mmHg": "mi li mét thuỷ ngân", "mmol/L": "mi li mol mỗi lít", "mEq/L": "mi li đương lượng mỗi lít", "g/dL": "gam mỗi đề xi lít", "g/L": "gam mỗi lít",
    "× 10⁹/L": "giga mỗi lít", "10⁹/L": "giga mỗi lít", "% diện tích bỏng": "phần trăm diện tích bỏng",
}


def head(n=None, ngan=False):
    if ngan:
        title, part = f"{TEN} – video ngắn {n}", f"{TEN} · Video ngắn"
        h = {"title": title, "tts": "vieneu", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}}
    else:
        title, part = f"{TEN} – Phần {n}: {PHAN[n - 1]}", f"{TEN} · Phần {n}/4"
        h = {"title": title}
        if THEME[n]:
            h["theme"] = THEME[n]
        h.update({"tts": "vieneu", "vieneu": {"voice": "Adam"}})
    nxt = (f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Trọn bộ chuyên đề: thuvienykhoa.online") if not ngan else "Trọn bài giảng: link ở bio · bình luận ghim"
    h.update({"voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Sốc giảm thể tích · seri Sốc (4)",
              "part": part, "source_short": SRC, "sign": "Thư Viện Y Khoa Online",
              "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))),
              "brand": {"intro": False, "outro_s": 3.5, "next": nxt} if ngan else {"next": nxt}})
    if ngan:
        h["format"] = "vertical"
    return h


PAUSE = "Quý vị có thể tạm dừng video để suy nghĩ."


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def write(d, slug):
    for i, s in enumerate(d["scenes"], 1):
        s.setdefault("id", f"s{i:02d}")
    out = os.path.join(ROOT, "projects", slug)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "script.json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    words = sum(len(l.split()) for s in d["scenes"] for l in s["lines"])
    print(slug, len(d["scenes"]), "cảnh", words, "từ, ~", round(words / 140, 1), "phút")


def main(only=None):
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"soc-giam-the-tich-phan-{n}")
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        ng = load("ngan")
        for k, sc in enumerate(ng.videos(), 1):
            if not only or f"n{k}" in only:
                d = head(k, ngan=True); d["scenes"] = sc; write(d, f"soc-giam-the-tich-ngan-{k}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
