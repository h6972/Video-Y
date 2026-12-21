# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Rối loạn natri máu ở người bệnh nặng" (4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/roi-loan-natri-mau-2026/ban-goc.md.
Chạy: python tools/gen-natri.py [p1 p2 ... n1 n2 ...] → projects/natri-phan-N/script.json, projects/natri-ngan-K/script.json
Nội dung từng phần ở tools/natri/pN.py, video ngắn ở tools/natri/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "natri")
TEN = "Rối loạn natri máu"
PHAN = ["Sinh lý và tiếp cận chẩn đoán hạ natri", "Hạ natri có triệu chứng: NaCl 3% và tốc độ điều chỉnh",
        "Điều chỉnh quá đà và hạ natri mạn", "Tăng natri máu ở người bệnh nặng"]
SRC = "Nguồn: ECPG 2014 · Verbalis 2013 · SfE 2016 · RCT và phân tích gộp đến 2026"
RAIL = [{"k": "sl", "t": "Sinh lý, phân loại"}, {"k": "cd", "t": "Chẩn đoán"}, {"k": "cc", "t": "Cấp cứu"},
        {"k": "td", "t": "Tốc độ, quá đà"}, {"k": "md", "t": "Hạ natri mạn"}, {"k": "tn", "t": "Tăng natri"}]

LEX = {
    "ECPG": "e xê pê gờ", "ESICM": "e ét i xê em", "ERBP": "e rờ bê pê", "SfE": "ét ép e", "SALSA": "san sa", "HIT": "hít",
    "Seethapathy": "xi ta pa thi", "MacMillan": "mắc mi lan", "Verbalis": "véc ba lít", "Adrogué": "a đờ rô ghê", "Madias": "ma đi át",
    "Tomkins": "tôm kin", "Chauhan": "chau han", "Kitisin": "ki ti xin", "Hardenberg": "hác đần bớc", "Ayus": "a dút", "Garrahy": "ga ra hi",
    "Pakchotanon": "pắc chô ta nôn", "Refardt": "rê phát", "Sterns": "xtơn", "Kamel": "ca men", "Mohmand": "mô măn", "Sood": "xút",
    "AVP-D": "a vê pê đê", "AVP-R": "a vê pê e rờ", "AVP": "a vê pê", "SIADH": "ét i a đê hát", "SIAD": "ét i a đê", "NSIAD": "en ét i a đê",
    "ODS": "ô đê ét", "CPM": "xê pê em", "FEUA": "phân suất thải a xít uric", "TBW": "tổng lượng nước cơ thể",
    "SGLT2": "ét gờ en tê hai", "MRI": "em rờ i", "TSH": "tê ét hát", "ACTH": "a xê tê hát", "MDMA": "em đê em a", "SSRI": "ét ét rờ i",
    "NaCl": "na cờ lo", "KCl": "ca cờ lo", "NaHCO3": "na bi các bô nát",
    "mmol/L/giờ": "mi li mol mỗi lít mỗi giờ", "mmol/L": "mi li mol mỗi lít", "mOsm/kg": "mi li ô xmôn mỗi ký", "mL/kg/giờ": "mi li lít mỗi ký mỗi giờ",
    "mL/kg": "mi li lít mỗi ký", "mL/giờ": "mi li lít mỗi giờ", "g/kg/ngày": "gam mỗi ký mỗi ngày", "µg": "mi crô gam", "pmol/L": "pi cô mol mỗi lít",
    "mg/dL": "mi li gam mỗi đề xi lít", "OR": "tỷ số chênh", "RR": "nguy cơ tương đối", "KTC": "khoảng tin cậy",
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"natri-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"natri-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
