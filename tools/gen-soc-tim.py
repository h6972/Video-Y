# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Sốc tim" (4 phần + 2 ca lâm sàng).
Nội dung lấy từ chuyên đề đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/soc-tim-2026 (ban-goc.md, chuyen-de/md/).
Chạy: python tools/gen-soc-tim.py [p1 p2 p3 p4 ca1 ca2] → projects/soc-tim-phan-N/, projects/soc-tim-ca-K/
Nội dung từng phần ở tools/stim/<tên>.py.
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "stim")
TEN = "Sốc tim"
PHAN = ["Định nghĩa 2026, sinh lý bệnh và chẩn đoán ba trụ cột", "Đánh giá tại giường và điều trị nội khoa",
        "Tái thông, biến chứng cơ học và sốc thất phải", "Hỗ trợ tuần hoàn cơ học: IABP, Impella, VA-ECMO và cai"]
CA = ["Nhồi máu thành trước, sốc tim xấu đi", "Suy tim mạn mất bù, sốc tim huyết áp bình thường"]
THEME = {1: "sinh-ly", 2: "", 3: "", 4: ""}
SRC = ("Nguồn: ESC suy tim 2026 · ESC ACVC/HFA/EAPCI 2026 · SRLF/SFC 2026 · SCAI 2026 · ACC 2025 · ACC/AHA 2025 · AHA 2018, 2021, 2024 · "
       "HFA 2016, 2020 · ELSO 2021 · SHOCK, IABP-SHOCK II, CULPRIT-SHOCK, ECLS-SHOCK, ECMO-CS, DanGer Shock, DOREMI, OptimaCC, Altshock-2 · Thiele 2026")

LEX = {
    "IABP-SHOCK II": "i a bê pê sốc hai", "CULPRIT-SHOCK": "cun prít sốc", "ECLS-SHOCK": "e xê eo ét sốc", "ECMO-CS": "ếch mô xê ét",
    "EURO SHOCK": "ơ rô sốc", "DanGer Shock": "đan giơ sốc", "Altshock-2": "an sốc hai", "SHOCK-COOL": "sốc cun", "EARLY-UNLOAD": "ơ li ăn lốt",
    "WEANILEVO": "uy ni lê vô", "OptimaCC": "óp ti ma xê xê", "DOREMI": "đô rê mi", "SHOCK": "sốc", "RECOVER RIGHT": "ri ca vơ rai",
    "VA-ECMO": "ếch mô tĩnh mạch động mạch", "ECMO": "ếch mô", "Impella CP": "im pe la xê pê", "Impella RP": "im pe la rờ pê",
    "Impella 5.5": "im pe la năm chấm năm", "Impella 5.0": "im pe la năm chấm không", "Impella": "im pe la", "TandemHeart": "tan đem hát",
    "Protek Duo": "prô téc đu ô", "IABP": "bóng đối xung", "ACC/AHA": "a xê xê, a hát a", "ACC": "a xê xê", "AHA": "a hát a",
    "ESC": "e ét xê", "SRLF/SFC": "hội hồi sức Pháp", "SRLF": "hội hồi sức Pháp", "SCAI": "ét cai", "SHARC": "sác", "ELSO": "eo sô", "HFA": "hát ép a",
    "PAPi": "pa pi", "CPO": "công suất tim", "PCWP": "áp lực mao mạch phổi bít", "CVP": "áp lực tĩnh mạch trung tâm", "MAP": "mắp",
    "LVEF": "phân suất tống máu", "STEMI": "nhồi máu cơ tim ST chênh lên", "NMCT": "nhồi máu cơ tim", "PCI": "can thiệp mạch vành qua da",
    "CABG": "bắc cầu chủ vành", "TAVR": "thay van động mạch chủ qua ống thông", "M-TEER": "kẹp mép van hai lá qua ống thông",
    "HFNC": "oxy dòng cao qua mũi", "NIV": "thông khí không xâm lấn", "PEEP": "píp", "TAPSE": "táp xi", "VTI": "vê tê i",
    "NIRS": "quang phổ cận hồng ngoại", "ROSC": "có lại tuần hoàn tự nhiên", "GCS": "điểm Glasgow", 
    "SGLT2": "ét gờ lờ tê hai", "INTERMACS": "in tơ mắc", "Hochman": "hốc man", "Thiele": "ti lơ", "Møller": "mơ lơ",
    "Jentzer": "giên dơ", "Fried": "phrít", "Damluji": "đam lu gi", "Harjola": "hác giô la", "Konstam": "côn xtam", "Léopold": "lê ô pôn",
    "Tehrani": "tê ha ri", "Shekhar": "sê ca", "Bloom": "blum", "Chioncel": "chi ôn xen", "Takotsubo": "ta cô xu bô", "Harlequin": "ha lơ quin",
    "µg/kg/phút": "mi crô gam mỗi ký mỗi phút", "µg/phút": "mi crô gam mỗi phút", "U/phút": "đơn vị mỗi phút", "mg/kg": "mi li gam mỗi ký",
    "µg/kg": "mi crô gam mỗi ký", "mL/kg/giờ": "mi li lít mỗi ký mỗi giờ", "mL/kg": "mi li lít mỗi ký", "L/phút/m²": "lít mỗi phút mỗi mét vuông",
    "L/phút": "lít mỗi phút", "mmHg": "mi li mét thuỷ ngân", "mmol/L": "mi li mol mỗi lít", "g/dL": "gam mỗi đề xi lít",
    "S(c)vO₂": "ét xê vê ô hai", "ScvO₂": "ét xê vê ô hai", "SvO₂": "ét vê ô hai", "SpO₂": "SpO hai", "CO₂": "CO hai", "Pv-aCO₂": "chênh áp CO hai tĩnh mạch động mạch",
    "µmol/L": "mi crô mol mỗi lít", "angiotensin II": "angiotensin hai", "ST chênh": "ét tê chênh", "V1": "vê một", "V5": "vê năm", "B1": "bê một",
}


def head(title, part, nxt, theme="", subtitle="Sốc tim · seri Sốc (3)"):
    h = {"title": title}
    if theme:
        h["theme"] = theme
    h.update({"tts": "vieneu", "vieneu": {"voice": "Adam"}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
              "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": subtitle, "part": part, "source_short": SRC,
              "sign": "Thư Viện Y Khoa Online", "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))),
              "brand": {"next": nxt}})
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
            nxt = f"Phần {n + 1}: {PHAN[n]}" if n < 4 else "Ca lâm sàng 1: " + CA[0]
            d = head(f"{TEN} – Phần {n}: {PHAN[n - 1]}", f"{TEN} · Phần {n}/4", nxt, THEME[n])
            d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"soc-tim-phan-{n}")
    for k in (1, 2):
        if (not only or f"ca{k}" in only) and os.path.exists(os.path.join(HERE, f"ca{k}.py")):
            nxt = "Ca lâm sàng 2: " + CA[1] if k == 1 else "Trọn bộ chuyên đề: thuvienykhoa.online"
            d = head(f"{TEN} – Ca lâm sàng {k}: {CA[k - 1]}", f"{TEN} · Ca {k}/2", nxt, "case", "Ca lâm sàng Hồi sức · sốc tim")
            d["scenes"] = load(f"ca{k}").scenes(PAUSE); write(d, f"soc-tim-ca-{k}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
