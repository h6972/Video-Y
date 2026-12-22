# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Kiểm soát đường huyết ở người bệnh nặng" (seri Rối loạn đường huyết cấp, chuyên đề 3; 4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/duong-huyet-icu-2026/ban-goc.md.
Chạy: python tools/gen-dhicu.py [p1 p2 ... n1 n2 ...] → projects/dhicu-phan-N/script.json, projects/dhicu-ngan-K/script.json
Nội dung từng phần ở tools/dhicu/pN.py, video ngắn ở tools/dhicu/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "dhicu")
TEN = "Kiểm soát đường huyết ở người bệnh nặng"
PHAN = ["Tăng đường huyết do stress và ba miền", "Hai mươi năm thử nghiệm: từ Leuven đến TGC-fast",
        "Ngưỡng, mục tiêu và đo đường huyết", "Insulin tại giường: pha, phác đồ, chuyển tiếp"]
SRC = "Nguồn: SCCM 2024 · ADA 2026 · SCCM 2012 · JBDS · ESPEN 2023 · RCT và phân tích gộp đến 2026"
RAIL = [{"k": "sl", "t": "Sinh lý bệnh"}, {"k": "bc", "t": "Bằng chứng"}, {"k": "mt", "t": "Ngưỡng, mục tiêu"},
        {"k": "do", "t": "Đo đường huyết"}, {"k": "in", "t": "Insulin"}, {"k": "tg", "t": "Tại giường"}]

LEX = {
    "SCCM": "ét xê xê em", "ADA": "a đê a", "ESPEN": "e xpen", "SSC": "ét ét xê", "JBDS": "giây bê đê ét", "ACP": "a xê pê",
    "VRIII": "vê rờ ba i", "NICE-SUGAR": "nai xơ su ga", "TGC-fast": "tê gê xê phát", "VISEP": "vi xép", "Glucontrol": "glu côn trôn",
    "COIITSS": "cô i ít", "CONTROLING": "côn trô linh", "LUCID": "lu xít", "HALF-PINT": "háp pin", "EPaNIC": "ê pa ních",
    "LOGIC-Insulin": "lô gích in xu lin", "Leuven": "lơ ven", "Krinsley": "krin xli", "Marik": "ma rích", "Bellomo": "be lô mô",
    "Van den Berghe": "van đen béc", "Griesdale": "gờ rít đeo", "Wiener": "uy nơ", "Yatabe": "da ta bê", "Inoue": "i nô u ê",
    "Goldberg": "gôn bớc", "Yale": "dêu", "Roberts": "rô bớt", "Dungan": "đăn gân", "Egi": "ê gi",
    "HbA1c": "hê mô glô bin a một xê", "SHR": "ét hát rờ", "CGM": "xê gờ em", "MARD": "mác", "NPH": "en pê hát",
    "DKA": "đê ca a", "HHS": "hát hát ét", "GLP-1": "gờ lờ pê một", "SGLT2": "ét gờ en tê hai", "NaCl": "na cờ lo", "KCl": "ca cờ lo",
    "mmol/L": "mi li mol mỗi lít", "mg/dL": "mi li gam mỗi đề xi lít", "mg/kg/phút": "mi li gam mỗi ký mỗi phút",
    "đv/giờ": "đơn vị mỗi giờ", "đv/kg": "đơn vị mỗi ký", "đv/mL": "đơn vị mỗi mi li lít", "mL/giờ": "mi li lít mỗi giờ",
    "OR": "tỷ số chênh", "RR": "nguy cơ tương đối", "HR": "tỷ số nguy cơ", "KTC": "khoảng tin cậy",
}


def head(n):
    title = f"{TEN} – Phần {n}: {PHAN[n - 1]}"
    part = f"{TEN} · Phần {n}/4"
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": title, "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
            "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Seri Rối loạn đường huyết cấp · Chuyên đề 3", "part": part, "source_short": SRC,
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"dhicu-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"dhicu-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
