# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Toan ceton và tăng áp lực thẩm thấu do đái tháo đường" (seri Rối loạn đường huyết cấp, chuyên đề 1; 4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/dka-hhs-2026/ban-goc.md.
Chạy: python tools/gen-dka.py [p1 p2 ... n1 n2 ...] → projects/dka-phan-N/script.json, projects/dka-ngan-K/script.json
Nội dung từng phần ở tools/dka/pN.py, video ngắn ở tools/dka/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "dka")
TEN = "Toan ceton và tăng áp lực thẩm thấu do đái tháo đường"
PHAN = ["Một trục thiếu insulin: sinh lý bệnh và chẩn đoán", "Điều trị DKA: dịch, kali, insulin",
        "Bicarbonat, hết DKA, HHS và nhóm đặc biệt", "Biến chứng, phù não và áp dụng tại giường"]
SRC = "Nguồn: Đồng thuận ADA/EASD/JBDS/AACE/ENDO 2024 · JBDS 2022 · ADA 2026 · ISPAD 2022 · BYT 2014 · RCT đến 2026"
RAIL = [{"k": "sl", "t": "Sinh lý bệnh"}, {"k": "cd", "t": "Chẩn đoán"}, {"k": "dk", "t": "Dịch, kali"},
        {"k": "in", "t": "Insulin"}, {"k": "hh", "t": "HHS, nhóm đặc biệt"}, {"k": "tg", "t": "Tại giường"}]

LEX = {
    "ADA": "a đê a", "EASD": "e a ét đê", "JBDS": "giây bê đê ét", "AACE": "a a xê e", "ENDO": "en đô", "ISPAD": "ít pát",
    "DKA": "đê ca a", "HHS": "hát hát ét", "β-OHB": "bê ta hy đrô xi bu ty rát", "SGLT2": "ét gờ lờ tê hai", "DPP-4": "đê pê pê bốn",
    "HbA1c": "hê mô glô bin a một xê", "NaCl": "na cờ lo", "KCl": "ca cờ lo", "GCS": "gờ xê ét", "ODS": "ô đê ét", "HDU": "hát đê u",
    "Plasma-Lyte": "plát ma lai", "SCOPE-DKA": "xờ cốp đê ca a", "BEST-DKA": "bét đê ca a", "RINSE-DKA": "rin đê ca a",
    "SMART": "xờ mát", "SALT-ED": "xon e đê", "PECARN FLUID": "pê ca rơn phờ lu ít", "PECARN": "pê ca rơn",
    "Umpierrez": "um pi e rết", "Pasquel": "pát ken", "Fralick": "phra lích", "Kitabchi": "ki táp chi", "Glaser": "gờ lây dơ",
    "Chua": "chua", "Ramanan": "ra ma nan", "Sharma": "sạc ma", "Demidowich": "đê mi đô vích", "Goldenberg": "gôn đen bớc",
    "Ennis": "e nít", "Kreisberg": "krai bớc", "Kussmaul": "kút xơ mau", "Babinski": "ba bin xờ ki", "glargine": "gờ la gin",
    "empagliflozin": "em pa gli phlô din", "TLPT": "trọng lượng phân tử",
    "mmol/L": "mi li mol mỗi lít", "mmol/kg": "mi li mol mỗi ký", "mg/dL": "mi li gam mỗi đề xi lít", "mOsm/kg": "mi li ốt mol mỗi ký",
    "đv/kg/giờ": "đơn vị mỗi ký mỗi giờ", "đv/giờ": "đơn vị mỗi giờ", "đv/kg": "đơn vị mỗi ký", "đv/mL": "đơn vị mỗi mi li lít",
    "mL/giờ": "mi li lít mỗi giờ", "mL/kg": "mi li lít mỗi ký", "µmol/L": "mi cờ rô mol mỗi lít",
    "OR": "tỷ số chênh", "RR": "nguy cơ tương đối", "HR": "tỷ số nguy cơ", "KTC": "khoảng tin cậy",
}


def head(n):
    title = f"{TEN} – Phần {n}: {PHAN[n - 1]}"
    part = f"{TEN} · Phần {n}/4"
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": title, "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
            "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Seri Rối loạn đường huyết cấp · Chuyên đề 1", "part": part, "source_short": SRC,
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"dka-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"dka-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
