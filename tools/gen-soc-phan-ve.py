# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Sốc phản vệ" (seri Sốc, chuyên đề 6: 4 phần + 8 video ngắn).
Nội dung lấy từ YKhoa-Workspace/08_ChuyenDe/soc-phan-ve-2026 (ban-goc.md, chuyen-de/md/).
Chạy: python tools/gen-soc-phan-ve.py [p1 p2 ... n1 n2] → projects/soc-phan-ve-phan-N, soc-phan-ve-ngan-K
Nội dung từng phần ở tools/spv/pN.py, video ngắn ở tools/spv/ngan.py.
"""
import importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "spv")
TEN = "Sốc phản vệ"
PHAN = ["Cơ chế và nhận diện khi không có ban da", "Giờ đầu: adrenaline, tư thế, dịch, truyền adrenaline",
        "Phản vệ kháng trị, chu phẫu và ngừng tim", "Thuốc hỗ trợ, hai pha, theo dõi và Thông tư 51"]
THEME = {1: "sinh-ly", 2: "", 3: "", 4: ""}
SRC = ("Nguồn: GA²LEN 2024 · WAO 2020 · RCUK 2021 và RCUK chu phẫu 2024 · ERC 2025 · AAAAI/ACAAI 2023 · JTFPP 2020 · EAACI 2021 · "
       "ISPAR 2019 · NAP6 · Thông tư 51/2017/TT-BYT · Pumphrey 2000 · Francuzik 2019 · Lee 2015 · Oh's 2026")

LEX = {
    "GA²LEN": "ga hai len", "AAAAI/ACAAI": "bốn a i và a xê a a i", "NIAID/FAAN": "ni ai đi và phan", "NIAID": "ni ai đi",
    "RCUK": "rờ xê u ka", "ERC": "e rờ xê", "EAACI": "e a a xê i", "JTFPP": "di tê ép pê pê", "ISPAR": "ít pa", "WAO": "vê kép a ô",
    "NAP6": "náp sáu", "NAP7": "náp bảy", "C-CARE": "xi ke", "MRGPRX2": "em rờ gờ pê rờ ích hai", "FcεRI": "ép xê ép xi lon rờ một",
    "IgE": "i gờ e", "IgG": "i gờ gờ", "PEA": "pê e a", "ECMO VA": "ếch mô vê a", "ECMO VV": "ếch mô vê vê", "ECMO": "ếch mô", "ECPR": "e xê pê rờ",
    "FDA": "ép đê a", "EMA": "e em a", "ALS": "a eo ét", "Ring–Messmer": "rinh mét mơ", "Ring": "rinh", "Messmer": "mét mơ",
    "Pumphrey": "pâm phri", "Francuzik": "phran xu dích", "Garvey": "ga vi", "Dribin": "đri bin", "Brown": "brao", "Valent": "va len",
    "Fisher": "phi sơ", "Golden": "gôn đần", "Shaker": "sây cơ", "Turner": "tơ nơ", "Sampson": "xam xơn", "Kounis": "cu nít",
    "Takotsubo": "ta cô xu bô", "Bezold–Jarisch": "bê dôn gia rít", "Evora": "e vô ra", "Dodd": "đót", "Lee": "li", "Oh's": "ô",
    "Hartmann": "hát man", "Plasma-Lyte": "plát ma lai", "Ringer": "rinh gơ", "Cochrane": "cốc ren",
    "µg/kg/phút": "mi crô gam mỗi ký mỗi phút", "mL/kg/giờ": "mi li lít mỗi ký mỗi giờ", "mL/giờ": "mi li lít mỗi giờ",
    "µg/mL": "mi crô gam mỗi mi li lít", "ng/mL": "na nô gam mỗi mi li lít", "µg/L": "mi crô gam mỗi lít", "mg/kg": "mi li gam mỗi ký",
    "mL/kg": "mi li lít mỗi ký", "µg": "mi crô gam", "mmHg": "mi li mét thuỷ ngân", "cmH₂O": "xăng ti mét nước",
    "SpO₂": "SpO hai", "EtCO₂": "e tê CO hai", "β2": "bê ta hai", "β1": "bê ta một", "α1": "an pha một", "H1": "hát một", "H2": "hát hai",
    "PGD2": "pê gờ đê hai", "PAF": "pê a ép", "LTC4": "eo tê xê bốn",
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
    h.update({"voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Sốc phản vệ · seri Sốc (6)",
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
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"soc-phan-ve-phan-{n}")
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        ng = load("ngan")
        for k, sc in enumerate(ng.videos(), 1):
            if not only or f"n{k}" in only:
                d = head(k, ngan=True); d["scenes"] = sc; write(d, f"soc-phan-ve-ngan-{k}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
