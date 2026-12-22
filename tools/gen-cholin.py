# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Ngộ độc thuốc ức chế cholinesterase" (4 phần + 4 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/ngo-doc-uc-che-cholinesterase-2026/ban-goc.md.
Chạy: python tools/gen-cholin.py [p1 p2 ... n1 n2 ...] → projects/cholin-phan-N/script.json, projects/cholin-ngan-K/script.json
Nội dung từng phần ở tools/cholin/pN.py, video ngắn ở tools/cholin/ngan.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "cholin")
TEN = "Ngộ độc thuốc ức chế cholinesterase"
PHAN = ["Cơ chế và nhận diện", "Atropine: nhân đôi liều tới đích tim phổi",
        "Oxime, đường thở và những gì không nên làm", "Sau cơn cấp: hội chứng trung gian, carbamate, chất độc thần kinh"]
SRC = "Nguồn: AHA 2025 · Eddleston 2004, 2008 · Goldfrank 11e · Bộ Y tế 2015 · RCT Abedin, Eddleston, Pawar · umbrella 2026"
RAIL = [{"k": "cc", "t": "Cơ chế"}, {"k": "ls", "t": "Lâm sàng, chẩn đoán"}, {"k": "at", "t": "Atropine"},
        {"k": "ox", "t": "Oxime, đường thở"}, {"k": "bt", "t": "Khử độc, bổ trợ"}, {"k": "sc", "t": "Sau cơn cấp"}]

LEX = {
    "acetylcholine": "a xê tin cô lin", "cholinesterase": "cô lin e xtê rát", "butyrylcholinesterase": "bu ti rin cô lin e xtê rát",
    "cholinergic": "cô li néc gích", "muscarinic": "mút ca ri ních", "nicotinic": "ni cô ti ních", "phospho": "phốt pho",
    "carbamate": "các ba mát", "carbamat": "các ba mát", "atropine": "a trô pin", "atropin": "a trô pin",
    "pralidoxime": "pra li đốc xim", "obidoxime": "ô bi đốc xim", "oxime": "ốc xim", "rocuronium": "rô cu rô ni um",
    "succinylcholine": "xúc xi nin cô lin", "mivacurium": "mi va cu ri um", "diazepam": "đi a dê pam", "midazolam": "mi đa dô lam",
    "glycopyrrolate": "gly cô pi rô lát", "dimethoate": "đi mê thô át", "chlorpyrifos": "clo pi ri phốt", "fenthion": "phen thi ông",
    "fenobucarb": "phê nô bu cáp", "carbofuran": "cáp bô phu ran", "carbaryl": "cáp ba rin", "profenofos": "prô phê nô phốt",
    "dimethoxy": "đi mê tô xi", "diethoxy": "đi ê tô xi", "dimethyl": "đi mê thin", "diethyl": "đi ê thin",
    "sarin": "xa rin", "soman": "xô man", "tabun": "ta bun", "Novichok": "nô vi chốc", "ORCHIDS": "oóc kít", "Salisbury": "xôn x bơ ri",
    "Eddleston": "ét đồ xtơn", "Abedin": "a bê đin", "Pawar": "pa oa", "Jayawardane": "gia ia oa đa nê", "Goldfrank": "gôn phreng",
    "Cochrane": "cốc rên", "Irwin": "ơ uyn", "Namba": "nam ba", "Senanayake": "xê na na gia kê", "Dhanarisi": "đa na ri xi",
    "Pichamuthu": "pi cha mu thu", "de Santi": "đơ xan ti", "Basher": "ba sơ", "Sri Lanka": "xri lan ca", "Bangladesh": "băng la đét",
    "Tokyo": "tô ki ô", "neostigmine": "nê ô xtích min", "pyridostigmine": "pi ri đô xtích min", "rivastigmine": "ri va xtích min",
    "donepezil": "đô nê pê din", "norepinephrine": "no a đrê na lin", "dobutamine": "đô bu ta min", "dopamine": "đô pa min",
    "AHA": "a hát a", "WHO": "tổ chức y tế thế giới", "GRADE": "grết", "QTc": "khoảng QT hiệu chỉnh", "aHR": "tỷ số nguy cơ hiệu chỉnh",
    "aOR": "tỷ số chênh hiệu chỉnh", "OR": "tỷ số chênh", "RR": "nguy cơ tương đối", "AUC": "diện tích dưới đường cong",
    "SpO₂": "ét pê ô hai", "VX": "vê ích", "mmHg": "mi li mét thủy ngân", "mg/kg/giờ": "mi li gam mỗi ký mỗi giờ",
    "mg/kg": "mi li gam mỗi ký", "mg/giờ": "mi li gam mỗi giờ", "mL": "mi li lít",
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
                d = head_ngan(k); d["scenes"] = sc; write(d, f"cholin-ngan-{k}")
    for n in range(1, 5):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"cholin-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
