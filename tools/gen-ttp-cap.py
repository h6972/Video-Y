# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Thuyên tắc phổi cấp" (4 phần).
Nội dung lấy từ chuyên đề đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/thuyen-tac-phoi-cap-2026 (ban-goc.md, chuyen-de/md/).
Phần hồi sức nguy cơ cao, tiêu sợi huyết, can thiệp chỉ tóm lược (đã có ở loạt Sốc tắc nghẽn).
Chạy: python tools/gen-ttp-cap.py [p1 p2 ... n1 n2 ...] → projects/ttp-cap-phan-N/script.json
Nội dung từng phần ở tools/ttp/pN.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "ttp")
TEN = "Thuyên tắc phổi cấp"
PHAN = ["Chẩn đoán: từ nghi ngờ đến xác định", "Phân tầng nguy cơ và nơi điều trị",
        "Chống đông giai đoạn cấp và các nhóm đặc biệt", "Thời gian chống đông và giai đoạn sau thuyên tắc phổi"]
SRC = "Nguồn: AHA/ACC 2026 · ESC 2019 · ASH 2021 · ITAC 2022 · ESC/ERS 2022 · Wells, Geneva, PERC, PROPER, YEARS, PEGeD, ADJUST-PE, MODS, PIOPED II, Artemis · OTPE, HOME-PE · EINSTEIN, AMPLIFY, Hokusai, Caravaggio, TRAPS, PREPIC2 · PADIS-PE, RENOVE, API-CAT, FOCUS"

LEX = {
    "AHA/ACC": "a hát a, a xê xê", "ESC/ERS": "e ét xê", "ESC": "e ét xê", "ASH": "a ét hát", "ITAC": "i tắc", "ISTH": "i ét tê hát",
    "sPESI": "ét pê si", "PESI": "pê si", "Hestia": "hét ti a", "Bova": "bô va", "Wells": "uen", "Geneva": "giơ ne va",
    "PERC": "pớc", "PROPER": "prô pơ", "ADJUST-PE": "a giát pê e", "YEARS": "di ơ", "PEGeD": "pê ghét", "MODS": "mốt",
    "PIOPED II": "pi ô pét hai", "Artemis": "ác tê mít", "D-dimer": "đê đi me", "McConnell": "mắc cô nồ",
    "HOME-PE": "hôm pê e", "OTPE": "ô tê pê e", "Maan": "man", "Zuin": "duyn", "Le Gal": "lơ gan",
    "EINSTEIN-CHOICE": "ai xtai choi", "EINSTEIN-PE": "ai xtai pê e", "AMPLIFY-EXT": "am pli phai mở rộng", "AMPLIFY": "am pli phai",
    "Hokusai": "hô cư sai", "RE-COVER": "ri cò vơ", "Caravaggio": "ca ra va giô", "SELECT-D": "xi léc đê", "API-CAT": "a pi cát",
    "TRAPS": "tráp", "PREPIC2": "prê pích hai", "PREPIC": "prê pích", "PADIS-PE": "pa đít pê e", "RENOVE": "rơ nô vê", "FOCUS": "phô cớt",
    "HI-PEITHO": "hai pây thô", "PEITHO": "pây thô", "MOPETT": "mô pét", "PE-TRACT": "pê e trác", "VTE-PREDICT": "vê tê e prê đích",
    "CTEPH": "xê tép", "CTEPD": "xê tép đê", "NEWS2": "niu hai", "SCAI": "ét cai", "Child-Pugh": "chai pớc",
    "anti-Xa": "anti mười a", "INR": "i en rờ", "P-gp": "pê gờ lai cô prô tê in",
    "SpO₂": "SpO hai", "SaO₂": "SaO hai", "µg/kg/phút": "mi crô gam mỗi ký mỗi phút", "µg/L": "mi crô gam mỗi lít", "ng/mL": "na nô gam mỗi mi li lít",
    "mg/kg": "mi li gam mỗi ký", "IU/kg": "đơn vị mỗi ký", "mL/phút": "mi li lít mỗi phút", "mmHg": "mi li mét thuỷ ngân", "mmol/L": "mi li mol mỗi lít",
    "mSv": "mi li xi vớt", "mGy": "mi li grây",
}


def head(n):
    title = f"{TEN} – Phần {n}: {PHAN[n - 1]}"
    part = f"{TEN} · Phần {n}/4"
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": title, "tts": "vieneu", "vieneu": {"voice": "Adam"}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
            "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Thuyên tắc phổi cấp · cập nhật 2026", "part": part, "source_short": SRC,
            "sign": "Thư Viện Y Khoa Online", "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))),
            "brand": {"next": nxt}}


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


def head_ngan(k):
    h = head(1)
    h.update({"title": f"{TEN} – video ngắn {k}", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}, "part": f"{TEN} · Video ngắn",
              "brand": {"intro": False, "outro_s": 3.5, "next": "Trọn bài giảng: link ở bio · bình luận ghim"}, "format": "vertical"})
    return h


def main(only=None):
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        for k, sc in enumerate(load("ngan").videos(PAUSE), 1):
            if not only or f"n{k}" in only:
                d = head_ngan(k); d["scenes"] = sc; write(d, f"ttp-cap-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"ttp-cap-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
