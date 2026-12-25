# -*- coding: utf-8 -*-
"""Sinh kịch bản loạt video "Biến chứng của nhiễm khuẩn huyết" (5 phần + 5 video ngắn).
Nội dung lấy từ bản gốc đã kiểm liều và trích dẫn: YKhoa-Workspace/08_ChuyenDe/bien-chung-sepsis-2026/ban-goc.md.
Chạy: python tools/gen-bcs.py [p1 p2 ... n1 n2 ...] → projects/bcs-phan-N/script.json, projects/bcs-ngan-K/script.json
"""
import importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools", "bcs")
TEN = "Biến chứng của nhiễm khuẩn huyết"
N = 5
PHAN = ["Tim: siêu âm và bốn kiểu hình", "Tim: thuốc, rung nhĩ mới, ECMO", "SIC và DIC", "Giảm tiểu cầu, ban xuất huyết tối cấp", "Não, gan, ruột, cơ và ngày ra viện"]
SRC = "Nguồn: SSC 2026 · J-SSCG 2024 · ISTH 2025 · ISTH 2019 · BCSH 2009 · ACC/AHA 2023 · ESC 2024"
RAIL = [{"k": "tim", "t": "Tim: siêu âm"}, {"k": "dt", "t": "Tim: điều trị"}, {"k": "dic", "t": "SIC và DIC"},
        {"k": "tc", "t": "Tiểu cầu, ban tối cấp"}, {"k": "tang", "t": "Não, gan, ruột, cơ"}, {"k": "sau", "t": "Sau ra viện"}]

LEX = {
    "J-SSCG": "hướng dẫn Nhật Bản", "SSC": "ét ét xê", "ISTH": "i ét tê hát", "BCSH": "bê xê ét hát", "ACC/AHA": "a xê xê, a hát a", "ESC": "e ét xê",
    "VA-ECMO": "ếch mô tĩnh mạch động mạch", "ECMO": "ếch mô", "LVEF": "phân suất tống máu", "VTI": "vê tê i", "TAPSE": "táp xi", "Takotsubo": "ta cô xu bô", "NT-proBNP": "en tê prô bê en pê",
    "SIC": "ét i xê", "DIC": "đê i xê", "INR": "i en rờ", "aPTT": "a pê tê tê", "D-dimer": "đê đai mơ", "SOFA": "sô pha", "JAAM-2": "giam hai", "HIT": "hít", "TTP": "tê tê pê", "ADAMTS13": "a đam tê ét mười ba",
    "4T": "bốn tê", "anti-Xa": "an ti mười a", "PACER": "pây xơ", "CATS": "cát", "LeoPARDS": "lê ô pát", "STRESS-L": "xtrét eo", "KyberSept": "kai bơ xép", "SCARLET": "xca lét", "PROWESS-SHOCK": "prao ét sốc", "PROWESS": "prao ét", "REVISE": "ri vai",
    "Geri": "giê ri", "Bréchot": "brê sô", "CAM-ICU": "cam ai xi u", "PADIS": "pa đít", "cefepime": "xê phê pim", "dobutamine": "đô bu ta min", "milrinone": "min ri nôn", "levosimendan": "lê vô xi men đan", "vasopressin": "va dô prét xin",
    "amiodarone": "a mi ô đa rôn", "digoxin": "đi gô xin", "esmolol": "ét mô lôn", "landiolol": "lan đi ô lôn", "diltiazem": "đin ti a dem", "verapamil": "vê ra pa min", "dexmedetomidine": "đếch me đê tô mi đin", "midazolam": "mi đa dô lam", "propofol": "prô pô phôn",
    "heparin": "hê pa rin", "enoxaparin": "ê nốc xa pa rin", "fibrinogen": "phi bri nô gen", "antithrombin": "an ti thrôm bin", "thrombomodulin": "thrôm bô mô đu lin", "thrombin": "thrôm bin", "tranexamic acid": "tra nê xa mích", "fibrin": "phi brin",
    "hydrocortisone": "hy đrô cooc ti dôn", "cortisol": "cooc ti dôn", "corticoid": "cooc ti cô ít", "pantoprazole": "pan tô pra dôn", "lactate": "lắc tát", "creatinin": "crê a ti nin", "bilirubin": "bi li ru bin", "troponin": "trô pô nin", "catecholamine": "ca tê cô la min", "glycocalyx": "gờ li cô ca lích",
    "µg/kg/phút": "mi crô gam mỗi ký mỗi phút", "đơn vị/kg/giờ": "đơn vị mỗi ký mỗi giờ", "đơn vị/kg": "đơn vị mỗi ký", "IU/kg": "đơn vị quốc tế mỗi ký", "IU": "đơn vị quốc tế", "mL/kg": "mi li lít mỗi ký", "mL/giờ": "mi li lít mỗi giờ", "mg/giờ": "mi li gam mỗi giờ", "mg/ngày": "mi li gam mỗi ngày",
    "mmol/L": "mi li mol mỗi lít", "g/L": "gam mỗi lít", "mg/dL": "mi li gam mỗi đề xi lít", "mmHg": "mi li mét thuỷ ngân", "cmH₂O": "xăng ti mét nước", "mL": "mi li lít", " mg": " mi li gam", " cm": " xăng ti mét",
}
PAUSE = "Quý vị có thể tạm dừng video để suy nghĩ."
COLS = ["teal", "amber", "violet", "coral", "blue"]


def head(n):
    nxt = f"Phần {n + 1}: {PHAN[n]}" if n < N else "Trọn bộ chuyên đề: thuvienykhoa.online"
    return {"title": f"{TEN} – Phần {n}: {PHAN[n - 1]}", "theme": "benh-hoc", "tts": "vieneu", "vieneu": {"voice": "Adam"},
            "voice": "vi-VN-NamMinhNeural", "rate": "-8%", "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Bệnh học Hồi sức cấp cứu",
            "part": f"{TEN} · Phần {n}/{N}", "source_short": SRC, "sign": "Thư Viện Y Khoa Online",
            "lexicon": dict(sorted(LEX.items(), key=lambda kv: -len(kv[0]))), "brand": {"next": nxt}, "rail": RAIL}


def head_ngan(k):
    h = head(1); h.pop("rail")
    h.update({"title": f"{TEN} – video ngắn {k}", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}, "part": f"{TEN} · Video ngắn",
              "brand": {"intro": False, "outro_s": 3.5, "next": "Trọn bài giảng: link ở bio · bình luận ghim"}, "format": "vertical"})
    return h


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def write(d, slug):
    for i, s in enumerate(d["scenes"], 1):
        s.setdefault("id", f"s{i:02d}")
        if s.get("layout") == "flow" and s.get("rail"):  # vùng vẽ hẹp hơn khi có thanh mục lục
            r = max(n["x"] + n["w"] / 2 for n in s["nodes"])
            if r > 1445:
                f = 1445 / r
                for n in s["nodes"]:
                    n["x"] = round(n["x"] * f); n["w"] = round(n["w"] * f)
        if s.get("notes") and isinstance(s["notes"][0], str):
            n = len(s["lines"]) - 1
            s["notes"] = [{"t": x, "c": COLS[j % 5], "at": min(j, n)} for j, x in enumerate(s["notes"])]
        for k in ("items", "cards", "steps", "rows", "tiles", "groups", "events", "badges", "nodes", "notes", "parts"):  # mốc at phải nằm trong số câu
            for x in s.get(k, []) or []:
                assert not isinstance(x.get("at"), int) or x["at"] < len(s["lines"]), (slug, s["id"], k, x)
    out = os.path.join(ROOT, "projects", slug); os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "script.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    words = sum(len(l.split()) for s in d["scenes"] for l in s["lines"])
    print(slug, len(d["scenes"]), "cảnh", words, "từ, ~", round(words / 140, 1), "phút")


def main(only=None):
    sys.stdout.reconfigure(encoding="utf-8")
    if os.path.exists(os.path.join(HERE, "ngan.py")):
        for k, sc in enumerate(load("ngan").videos(), 1):
            if not only or f"n{k}" in only:
                d = head_ngan(k); d["scenes"] = sc; write(d, f"bcs-ngan-{k}")
    for n in range(1, N + 1):
        if (not only or f"p{n}" in only) and os.path.exists(os.path.join(HERE, f"p{n}.py")):
            d = head(n); d["scenes"] = load(f"p{n}").scenes(PAUSE); write(d, f"bcs-phan-{n}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
