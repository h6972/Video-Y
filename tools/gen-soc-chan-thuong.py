# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Sốc chấn thương" (seri Sốc, chuyên đề 8: 4 phần + 8 video ngắn).
Nội dung lấy từ YKhoa-Workspace/08_ChuyenDe/soc-chan-thuong-2026 (ban-goc.md, chuyen-de/md/).
Chạy: python tools/gen-soc-chan-thuong.py [p1 p2 ... n1 n2] → projects/soc-chan-thuong-phan-N, soc-chan-thuong-ngan-K
Nội dung từng phần ở tools/sct/pN.py, video ngắn ở tools/sct/ngan.py.
"""
import importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "sct")
TEN = "Sốc chấn thương"
PHAN = ["Sinh lý bệnh: vì sao người chấn thương chết sớm", "60 phút đầu và hồi sức kiểm soát tổn thương",
        "Kiểm soát nguồn chảy máu và ngừng tim do chấn thương", "Chấn thương sọ não, tuỷ, nhóm đặc biệt và tại giường"]
THEME = {1: "sinh-ly", 2: "", 3: "", 4: ""}
SRC = ("Nguồn: ACS TQIP Transfusion in Trauma 2026 · ATLS 11 (2025) · European guideline 2023 · ESTES 2025 · WSES 2017/2019/2024 · "
       "AO Spine 2024 · BTF 4 · ERC 2025 · EAST 2015/2025 · PROMMTT · Brohi 2003 · Ditzel 2020 · Ferrada 2025 · Spaite 2017")

LEX = {
    "ACS TQIP": "a xê ét tê kíp", "ACS": "a xê ét", "ATLS": "a tê eo ét", "WSES/EANS": "vê kép ét e ét và e a en ét", "WSES-TBI": "vê kép ét e ét",
    "WSES": "vê kép ét e ét", "EANS": "e a en ét", "BTF 4": "bê tê ép bốn", "BTF": "bê tê ép", "ESTES": "e ét tét", "ERC": "e rờ xê",
    "EAST": "i xờ", "AO Spine": "a ô xờ pai", "REBOA": "rê bô a", "LTOWB": "máu toàn phần nhóm O hiệu giá thấp", "MHP": "em hát pê",
    "PROMMTT": "prôm", "PROPPR": "prốp pơ", "CRASH-2": "cờ rát hai", "CRASH-3": "cờ rát ba", "CONTROL": "con trôn", "ROC": "rốc",
    "CRYOSTAT-2": "cờ rai ô xtát hai", "FiiRST-2": "phớt hai", "UK-REBOA": "iu kê rê bô a", "TRAIN": "trên", "STASCIS": "xtát xít",
    "PATCH": "pát", "SWiFT": "xuýt", "TOWAR": "tô oa", "MATTERs": "ma tơ", "NASCIS": "nát xít", "TROOP": "trúp",
    "4F-PCC": "pê xê xê bốn yếu tố", "PCC": "pê xê xê", "DOAC": "đô ác", "rFVIIa": "yếu tố bảy hoạt hoá tái tổ hợp",
    "Ditzel": "đít dơn", "Vasudeva": "va xu đê va", "Ferrada": "phe ra đa", "Spaite": "xpết", "Brohi": "brô hi", "Holcomb": "hôn cơm",
    "Nalliah": "na li a", "Izzy": "i di", "Ibrahim": "ip ra him", "Richards": "ri chát", "Lamb": "lam", "Seamon": "xi mân",
    "Gayet-Ageron": "ga dê a giơ rông", "Hauser": "hao dơ", "Bulger": "bun giơ", "Burt": "bớt", "Kwon": "quan",
    "eFAST": "e phát", "FAST": "phát", "GCS": "gờ xê ét", "ICP": "i xê pê", "CPP": "xê pê pê", "MAP": "máp", "ISS": "i ét ét",
    "VHA": "vê hát a", "ROTEM": "rô tem", "ARDS": "a rờ đê ét", "PEA": "pê e a", "ROSC": "rót", "ALS": "a eo ét", "RhD": "rờ hát đê",
    "iCa": "can xi ion hoá", "INR": "i en rờ", "aPTT": "a pê tê tê", "IO": "đường tuỷ xương", "DDAVP": "đê đê a vê pê",
    "PaO₂": "pa ô hai", "PaCO₂": "pa CO hai", "SpO₂": "SpO hai", "EtCO₂": "e tê CO hai",
    "mmol/L": "mi li mol mỗi lít", "mmHg": "mi li mét thuỷ ngân", "mL/kg": "mi li lít mỗi ký", "mg/kg": "mi li gam mỗi ký",
    "IU/kg": "đơn vị mỗi ký", "mg/dL": "mi li gam mỗi đề xi lít", "g/dL": "gam mỗi đề xi lít", "g/L": "gam mỗi lít", "mL/phút": "mi li lít mỗi phút",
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
    h.update({"voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Sốc chấn thương · seri Sốc (8)",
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
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"soc-chan-thuong-phan-{n}")
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        ng = load("ngan")
        for k, sc in enumerate(ng.videos(), 1):
            if not only or f"n{k}" in only:
                d = head(k, ngan=True); d["scenes"] = sc; write(d, f"soc-chan-thuong-ngan-{k}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
