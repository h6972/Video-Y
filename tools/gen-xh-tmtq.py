# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Xuất huyết do vỡ giãn tĩnh mạch thực quản" (5 phần + 3 video ngắn).
Nội dung lấy từ chuyên đề đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/xuat-huyet-gian-tmtq-2026 (ban-goc.md, chuyen-de/md/).
Chạy: python tools/gen-xh-tmtq.py [p1 ... p5 n1 n2 n3] → projects/xh-tmtq-phan-N, xh-tmtq-ngan-K
Nội dung từng phần ở tools/xhtm/pN.py, video ngắn ở tools/xhtm/ngan.py.
"""
import importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "xhtm")
TEN = "Xuất huyết do vỡ giãn tĩnh mạch thực quản"
NGAN = "Vỡ giãn tĩnh mạch thực quản"
PHAN = ["Tăng áp cửa và vì sao búi giãn vỡ", "Giờ đầu: phân tầng, hồi sức, truyền máu và thuốc",
        "Nội soi và giãn tĩnh mạch dạ dày", "TIPS sớm và chảy máu kháng trị", "Sau đợt cấp, sáu tuần đầu và áp dụng tại giường"]
N = len(PHAN)
THEME = {1: "sinh-ly", 2: "", 3: "", 4: "", 5: ""}
SRC = "Nguồn: Baveno VIII 2026 · AASLD 2024 · APASL 2025 · ESGE 2022 · EASL-TIPS 2025 · BSG 2026 · AGA 2019 · thử nghiệm gốc · Garcia-Tsao NEJM 2010 · Oh's, Hall, TCC"

LEX = {
    "Baveno VIII": "ba vê nô tám", "Baveno VII": "ba vê nô bảy", "Baveno": "ba vê nô",
    "AASLD": "a a ét eo đê", "APASL": "a pát xồ", "ESGE": "e ét gờ e", "EASL": "i dồ", "BSG": "bê ét gờ", "AGA": "a gờ a", "SCCM": "ét xê xê em",
    "HALT-IT": "hôn ít", "GAVAPROSEC": "ga va prô sét", "REACT-AVB": "ri ắc a vê bê", "TIPS": "típ", "PTFE": "pê tê ép e",
    "HVPG": "hát vê pê gờ", "Child-Pugh": "chai pút", "MELD": "meo", "ACLF": "a xê eo ép", "GAVE": "ga vơ",
    "GOV1": "gờ ô vê một", "GOV2": "gờ ô vê hai", "IGV1": "i gờ vê một", "IGV2": "i gờ vê hai", "Sarin": "sa rin",
    "Villanueva": "vi da nu ê va", "García-Pagán": "gác xi a pa gan", "Garcia-Tsao": "gác xi a sao", "Escorsell": "ét co xen",
    "Chavez-Tapia": "cha vét ta pi a", "Fernández": "phéc nan đét", "Sharma": "sạc ma", "Seo": "xê ô", "Ioannou": "i ô a nu",
    "Nicoară-Farcău": "ni cô a ra phác cau", "Lv": "lờ vê", "Cochrane": "cốc ren", "Oh's": "ô", "Bai": "bai",
    "INR": "i en a", "CT": "xê tê", "MRI": "em a ai", "QT": "kiu ti", "Hb": "hê mô glô bin",
    "mmHg": "mi li mét thuỷ ngân", "g/dL": "gam mỗi đề xi lít", "µg/giờ": "mi crô gam mỗi giờ", "µg": "mi crô gam", "mL/giờ": "mi li lít mỗi giờ",
}


def head(n=None, ngan=False):
    if ngan:
        title, part = f"{NGAN} – video ngắn {n}", f"{NGAN} · Video ngắn"
        h = {"title": title, "tts": "vieneu", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}}
    else:
        title, part = f"{NGAN} – Phần {n}: {PHAN[n - 1]}", f"{NGAN} · Phần {n}/{N}"
        h = {"title": title}
        if THEME[n]:
            h["theme"] = THEME[n]
        h.update({"tts": "vieneu", "vieneu": {"voice": "Adam"}})
    nxt = (f"Phần {n + 1}: {PHAN[n]}" if n < N else "Trọn bộ chuyên đề: thuvienykhoa.online") if not ngan else "Trọn bài giảng: link ở bio · bình luận ghim"
    h.update({"voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": TEN,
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
        if s["layout"] == "list" and len(s.get("items", [])) >= 5 and d.get("format") != "vertical":
            s["dense"] = True
    out = os.path.join(ROOT, "projects", slug)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "script.json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    words = sum(len(l.split()) for s in d["scenes"] for l in s["lines"])
    print(slug, len(d["scenes"]), "cảnh", words, "từ, ~", round(words / 140, 1), "phút")


def main(only=None):
    for n in range(1, N + 1):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"xh-tmtq-phan-{n}")
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        ng = load("ngan")
        for k, sc in enumerate(ng.videos(), 1):
            if not only or f"n{k}" in only:
                d = head(k, ngan=True); d["scenes"] = sc; write(d, f"xh-tmtq-ngan-{k}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
