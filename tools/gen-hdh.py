# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Hạ đường huyết cấp cứu" (seri Rối loạn đường huyết cấp, chuyên đề 2; 4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/ha-duong-huyet-2026/chuyen-de/md.
Chạy: python tools/gen-hdh.py [p1 p2 ... n1 n2 ...] → projects/hdh-phan-N/script.json, projects/hdh-ngan-K/script.json
Nội dung từng phần ở tools/hdh/pN.py, video ngắn ở tools/hdh/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "hdh")
TEN = "Hạ đường huyết cấp cứu"
PHAN = ["Định nghĩa, sinh lý phòng vệ và hậu quả", "Nguyên nhân, mẫu máu tới hạn và chẩn đoán",
        "Xử trí cơn hạ, hạ kéo dài và ngộ độc", "Hạ đường huyết trong hồi sức và tại giường"]
SRC = "Nguồn: ADA 2026 · JBDS 2023 · IHSG · Endocrine Society 2009, 2023 · BYT 2014 · NICE-SUGAR · RCT đến 2024"
RAIL = [{"k": "dn", "t": "Định nghĩa"}, {"k": "sl", "t": "Sinh lý, hậu quả"}, {"k": "nn", "t": "Nguyên nhân"},
        {"k": "cd", "t": "Chẩn đoán"}, {"k": "xt", "t": "Xử trí cơn"}, {"k": "kd", "t": "Kéo dài, ngộ độc"}, {"k": "hs", "t": "Hồi sức, tại giường"}]

LEX = {
    "ADA": "a đê a", "JBDS": "giây bê đê ét", "IHSG": "i hát ét gờ", "ISPAD": "ít pát", "HAAF": "hát a a ép", "ĐTĐ": "đái tháo đường",
    "ADVANCE": "át văn", "ACCORD": "a cót", "NICE-SUGAR": "nai su ga", "APACHE II": "a pa chi hai", "CGM": "xê gờ em", "TPN": "tê pê en",
    "IGF-2": "i gờ ép hai", "IGF": "i gờ ép", "NICTH": "u ngoài tế bào tiểu đảo", "β-OHB": "bê ta hy đrô xi bu ty rát", "GCS": "gờ xê ét",
    "C-peptid": "xê pép tít", "Humalog Mix25": "hiu ma lóc mích hai lăm", "Whipple": "uýp pồ", "Somogyi": "sô mô gi", "Wernicke": "vơ ni kê",
    "Moore": "mua", "Woollard": "un lát", "Hurtubise": "hơ tu bít", "Verma": "vơ ma", "Rickels": "rích cồ", "Fasano": "pha xa nô",
    "Glatstein": "gờ lát xờ tai", "Johansen": "giô han xen", "Krinsley": "krin xờ li", "Watson": "oát xơn", "Edlow": "ét lâu",
    "Egi": "e gi", "Kittah": "ki ta", "Amiel": "a mi en", "Hall": "hon", "Cryer": "crai ơ", "Zoungas": "dun gát",
    "glibenclamid": "gli ben cla mít", "glipizid": "gli pi dít", "glargine": "gờ la gin", "dasiglucagon": "đa xi glu ca gông",
    "octreotide": "óc trê ô tít", "diazoxid": "đi a dô xít", "acarbose": "a các bô",
    "mmol/L": "mi li mol mỗi lít", "mg/dL": "mi li gam mỗi đề xi lít", "mOsm/L": "mi li ốt mol mỗi lít", "μU/mL": "mi cờ rô đơn vị mỗi mi li lít",
    "nmol/L": "na nô mol mỗi lít", "pmol/L": "pi cô mol mỗi lít", "mL/giờ": "mi li lít mỗi giờ", "g/giờ": "gam mỗi giờ", "μg/kg": "mi cờ rô gam mỗi ký", "μg": "mi cờ rô gam",
    "G10": "glucose mười phần trăm", "G20": "glucose hai mươi phần trăm", "G30": "glucose ba mươi phần trăm", "G50": "glucose năm mươi phần trăm",
    "D10": "đê mười", "D50": "đê năm mươi",
    "OR": "tỷ số chênh", "RR": "nguy cơ tương đối", "HR": "tỷ số nguy cơ", "KTC": "khoảng tin cậy",
}


def head(n):
    title = f"{TEN} – Phần {n}: {PHAN[n - 1]}"
    part = f"{TEN} · Phần {n}/4"
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": title, "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
            "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Seri Rối loạn đường huyết cấp · Chuyên đề 2", "part": part, "source_short": SRC,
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"hdh-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"hdh-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
