# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Viêm cân mạc hoại tử" (4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/viem-can-mac-hoai-tu-2026/ban-goc.md.
Chạy: python tools/gen-vcmht.py [p1 p2 ... n1 n2 ...] → projects/vcmht-phan-N/script.json, projects/vcmht-ngan-K/script.json
Nội dung từng phần ở tools/vcmht/pN.py, video ngắn ở tools/vcmht/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "vcmht")
TEN = "Viêm cân mạc hoại tử"
PHAN = ["Bệnh sinh và nhận diện sớm", "Kiểm soát ổ nhiễm: mổ sớm, mổ lại",
        "Kháng sinh: phổ, kháng độc tố, liều, thời gian", "Hồi sức, điều trị hỗ trợ, Fournier và dự phòng"]
SRC = "Nguồn: WSES 2022 · WSES/SIS-E 2018 · IDSA 2014 · SURFAST 2025 · Zhou 2025 · EAU 2026 · UKHSA 2023 · Hua 2023"
RAIL = [{"k": "dn", "t": "Định nghĩa, bệnh sinh"}, {"k": "cd", "t": "Chẩn đoán"}, {"k": "pt", "t": "Phẫu thuật"},
        {"k": "ks", "t": "Kháng sinh"}, {"k": "hs", "t": "Hồi sức, hỗ trợ"}, {"k": "db", "t": "Thể đặc biệt, dự phòng"}]

LEX = {
    "NSTI": "en ét tê i", "LRINEC": "lờ ri nếch", "SIARI": "xi a ri", "LARINF": "la rinh", "FGSI": "ép gờ ét i",
    "MRSA": "em rờ ét a", "MSSA": "em ét ét a", "ESBL": "e ét bê eo", "IVIG": "i vê i gờ", "STSS": "ét tê ét ét", "iGAS": "i gát", "GAS": "liên cầu nhóm A",
    "WSES": "vê kép ét e ét", "SIS-E": "ét i ét e", "IDSA": "i đê ét a", "SURFAST": "xơ phát", "EAU": "e a u", "UKHSA": "u ca hát ét a", "ECHM": "e xê hát em",
    "INSTINCT": "in xtinh", "INFECT": "in phéc", "ACCUTE": "a kiu", "NICCE": "ních xi", "Babiker": "ba bi cơ", "Darenberg": "đa ren bớc", "Nawijn": "na vai",
    "Fernando": "phéc năn đô", "Charlier": "sác li ê", "Peetermans": "pi tơ man", "Hedetoft": "hê đờ tốp", "Lauerman": "lau ơ man", "Kenneally": "ken nê li",
    "Lyons": "lai ơn", "Mitaka": "mi ta ka", "Carapetis": "ca ra pê tít", "Stevens": "xti vần", "Fournier": "phua ni ê", "Laor": "la o", "Goh": "gô",
    "NPWT": "liệu pháp áp lực âm", "TDM": "theo dõi nồng độ thuốc", "HBO": "oxy cao áp", "SGLT-2": "ét gờ eo tê hai", "SOFA": "sô pha", "PCS": "pê xê ét",
    "NSAID": "thuốc kháng viêm không steroid", "CRP": "xê rờ pê", "MRI": "em rờ i", "CT": "xê tê", "NNT": "số cần điều trị", "aOR": "tỷ số chênh hiệu chỉnh",
    "OR": "tỷ số chênh", "RR": "nguy cơ tương đối", "aHR": "tỷ số nguy cơ hiệu chỉnh", "PVL": "pê vê eo", "H2O2": "ô xy già",
    "pip/tazo": "pi pe ra xi lin ta zô bác tam", "amox/clav": "a mốc xi xi lin cla vu la nát",
    "mg/kg/24 giờ": "mi li gam mỗi ký mỗi 24 giờ", "mg/kg": "mi li gam mỗi ký", "mL/kg": "mi li lít mỗi ký", "µmol/L": "mi crô mol mỗi lít",
    "mmol/L": "mi li mol mỗi lít", "mg/L": "mi li gam mỗi lít", "g/dL": "gam mỗi đề xi lít",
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"vcmht-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"vcmht-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
