# -*- coding: utf-8 -*-
"""Sinh posts/soc-giam-the-tich.md (Facebook, TikTok, YouTube, 2 video ngắn) cho loạt "Sốc giảm thể tích" (seri Sốc, chuyên đề 4).
Mốc thời gian + thời lượng: tools/chap-soc-giam-the-tich.json."""
import json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = json.load(open(os.path.join(ROOT, "tools", "chap-soc-giam-the-tich.json"), encoding="utf8"))
WEB = "https://thuvienykhoa.online/"
NGUON = ("The European guideline on management of major bleeding and coagulopathy following trauma, 6th ed. (Crit Care 2023); ATLS 11th Course Manual (ACS 2025); "
         "ESICM fluid therapy guidelines Part 1 (2024), Part 2 (2025); ESICM transfusion in bleeding critically ill adults (2021); BSH major haemorrhage (2022); "
         "EAST damage control resuscitation (2017); ESAIC peri-operative bleeding (2022); WHO/FIGO/ICM postpartum haemorrhage (2025); ESGE 2021, ACG 2021; ABA burn shock resuscitation (2024); "
         "thử nghiệm Bickell, CRASH-2, CRASH-3, PROPPR, PAMPer, COMBAT, RePHILL, SWiFT, TOWAR, PATCH-Trauma, STAAMP, HALT-IT, WOMAN, CRYOSTAT-2, PROCOAG, ITACTIC, UK-REBOA, CRISTAL, SAFE; "
         "tổng quan Cannon (NEJM 2018), Maier (ICM 2024), Moore (2021), Standl (2018), Guly 2011, Mutschler 2013; sách Marino, Guyton.")
MIEN = "⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ."
N = 4

P = [
    {"k": "phan-1", "nhan": "Phần 1/4", "ten": "Sinh lý bệnh, nhận diện và phân độ",
     "hook": "🩸 Huyết áp 104/86 mà vẫn đang sốc mất máu? Huyết áp là dấu hiệu muộn, và ATLS bản 11 đã bỏ bảng Class I–IV.",
     "gioi": "Phần 1 loạt Sốc giảm thể tích: bốn phân nhóm, vì sao cung lượng tim giảm trước huyết áp, tam giác chết, rối loạn đông máu do chấn thương, và cách phân độ mới.",
     "y": ["Chảy máu: 1,9 triệu tử vong/năm · trung vị 2 giờ tới tử vong",
           "Cung lượng tim giảm trước · huyết áp có thể giữ tới khi mất ~30%",
           "Tam giác chết + hạ canxi · rối loạn đông máu sớm (< 6 giờ) và muộn (> 24 giờ)",
           "ATLS 11 bỏ Class I–IV · Guly: mạch chỉ 82 → 95 · Mutschler: chỉ 9,3% xếp đúng",
           "Chỉ số sốc, kiềm thiếu, điểm ABC ≥ 2 để kích hoạt truyền máu khối lượng lớn"],
     "hoi": "Nam 28 tuổi ngã xe, HA 104/86, mạch 124, Hb 13,8, kiềm thiếu −7: đã sốc chưa? Đáp án trong video 😉",
     "tik": "HA còn 104 vẫn sốc? 🩸 Sốc giảm thể tích Phần 1: ATLS 11, chỉ số sốc, tam giác chết",
     "yt_title": "Sốc giảm thể tích – Phần 1: Sinh lý bệnh, ATLS 11 bỏ Class I–IV, chỉ số sốc",
     "yt_desc": "Phần 1 loạt Sốc giảm thể tích (seri Sốc, chuyên đề 4): gánh nặng của chảy máu, bốn phân nhóm sốc giảm thể tích, cung lượng tim giảm trước huyết áp, hai pha thần kinh của sốc mất máu, vòng xoắn tam giác chết và hạ canxi, rối loạn đông máu do chấn thương giai đoạn sớm và muộn, ATLS bản 11 thay bảng Class I–IV bằng dải mức độ, dữ liệu của Guly và Mutschler, phân độ theo kiềm thiếu và chỉ số sốc, điểm ABC và một tình huống chấn thương kín.",
     "tags": "sốc giảm thể tích, sốc mất máu, hypovolemic shock, hemorrhagic shock, ATLS 11, chỉ số sốc, shock index, kiềm thiếu, base deficit, tam giác chết, rối loạn đông máu do chấn thương, điểm ABC, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-2", "nhan": "Phần 2/4", "ten": "Hồi sức ban đầu: cầm máu, đích huyết áp, dịch và vận mạch",
     "hook": "💧 Truyền dịch cho huyết áp về bình thường trước khi cầm máu: đó chính là cách làm chảy máu nhiều hơn.",
     "gioi": "Phần 2: thứ tự xABCDE, bằng chứng và khuyến cáo về hạ huyết áp cho phép, chọn loại dịch, bao nhiêu dịch là đủ, và vai trò của thuốc vận mạch.",
     "y": ["xABCDE: cầm máu ngoài trước đường thở · vận chuyển thẳng (1B)",
           "Bickell 1994: sống ra viện 70% vs 62% khi hoãn dịch",
           "Đích HA tâm thu 80–90 (châu Âu) · 90 (ATLS) · TBI: MAP ≥ 80",
           "Tinh thể đẳng trương · tránh Ringer lactate khi TBI · CRISTAL · bỏ HES",
           "Norepinephrine khi dịch hạn chế không đạt đích · vasopressin (Sims 2019)"],
     "hoi": "Nam 45 tuổi Glasgow 7, HA 78/50, FAST dương, đang truyền Ringer lactate: đích huyết áp và dịch nào? Đáp án trong video 😉",
     "tik": "Bù dịch cho đủ HA? 💧 Sốc giảm thể tích Phần 2: hạ huyết áp cho phép, chọn dịch, vận mạch",
     "yt_title": "Sốc giảm thể tích – Phần 2: Hạ huyết áp cho phép, chọn dịch, thuốc vận mạch",
     "yt_desc": "Phần 2 loạt Sốc giảm thể tích: từ bù dịch nhanh tới hồi sức kiểm soát tổn thương, thứ tự xABCDE theo ATLS 11 và hướng dẫn châu Âu 2023, bằng chứng hạ huyết áp cho phép (Bickell, Schreiber, Carrick, Indorewala), đích huyết áp theo châu Âu, ESICM 2025 và ATLS 11, khi nào không dùng hạ huyết áp cho phép, chọn loại dịch (nước muối, tinh thể cân bằng, Ringer lactate, albumin, HES), thử nghiệm CRISTAL, bao nhiêu dịch là đủ, thuốc vận mạch và một tình huống chấn thương sọ não kèm sốc mất máu.",
     "tags": "hạ huyết áp cho phép, permissive hypotension, damage control resuscitation, xABCDE, ATLS 11, dịch truyền, Ringer lactate, CRISTAL, albumin, norepinephrine, vasopressin, sốc mất máu, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-3", "nhan": "Phần 3/4", "ten": "Máu, chế phẩm và điều trị rối loạn đông máu",
     "hook": "⏱️ Acid tranexamic cứu sống người chấn thương chảy máu, nhưng dùng sau 3 giờ lại làm tăng tử vong do chảy máu.",
     "gioi": "Phần 3: hồng cầu và quy trình truyền máu khối lượng lớn, tỉ lệ chế phẩm, máu trước viện và máu toàn phần, acid tranexamic, xét nghiệm đàn hồi nhớt, fibrinogen, canxi và đảo ngược thuốc chống đông.",
     "y": ["PROPPR: chết do mất máu 24 giờ 9,2% vs 14,6% · tỉ lệ ≥ 1:2",
           "Máu trước viện: PAMPer dương · COMBAT, RePHILL, SWiFT, TOWAR 2026 âm",
           "CRASH-2: ≤ 1 giờ RR 0,68 · sau 3 giờ RR 1,44 · HALT-IT: không dùng cho XHTH",
           "Fibrinogen ≤ 1,5 g/L → 3–4 g · tiểu cầu > 50 (TBI > 100) · CRYOSTAT-2, PROCOAG",
           "Calci clorid 10 mL = 270 mg Ca (gluconat 90 mg) · PCC theo INR · andexanet ngừng bán Mỹ 12/2025"],
     "hoi": "Đang mổ kiểm soát tổn thương: fibrinogen 1,2, tiểu cầu 45, canxi ion 0,92, chấn thương đã 4 giờ: bù gì, bao nhiêu? Đáp án trong video 😉",
     "tik": "Sau 3 giờ lại hại? ⏱️ Sốc giảm thể tích Phần 3: acid tranexamic, máu toàn phần, fibrinogen, canxi",
     "yt_title": "Sốc giảm thể tích – Phần 3: Máu, acid tranexamic, fibrinogen, canxi, SWiFT, TOWAR",
     "yt_desc": "Phần 3 loạt Sốc giảm thể tích: đích hemoglobin và hồng cầu nhóm O, tổ chức quy trình truyền máu khối lượng lớn, thử nghiệm PROPPR, khuyến cáo tỉ lệ chế phẩm của châu Âu, ESICM, BSH và EAST, máu và huyết tương trước viện (PAMPer, COMBAT, RePHILL, SWiFT 2026, TOWAR 2026), acid tranexamic theo thời điểm và theo bệnh cảnh (CRASH-2, PATCH, CRASH-3, WOMAN, HALT-IT), xét nghiệm đàn hồi nhớt và ITACTIC, fibrinogen, phức hợp prothrombin, tiểu cầu, canxi, đảo ngược thuốc chống đông và một tình huống đang mổ kiểm soát tổn thương.",
     "tags": "truyền máu khối lượng lớn, massive transfusion, PROPPR, máu toàn phần, SWiFT, TOWAR, acid tranexamic, CRASH-2, HALT-IT, fibrinogen, tủa lạnh, canxi, calci clorid, PCC, andexanet, sốc mất máu, Thư Viện Y Khoa Online"},
    {"k": "phan-4", "nhan": "Phần 4/4", "ten": "Ngoài chấn thương, sốc bỏng và áp dụng tại giường",
     "hook": "🤰 WHO 2025: mất 300 mL kèm mạch > 100 sau sinh đã phải hành động như băng huyết.",
     "gioi": "Phần 4: kiểm soát nguồn chảy máu, xuất huyết tiêu hoá trên, băng huyết sau sinh theo WHO 2025, chảy máu chu phẫu, sốc giảm thể tích không mất máu, sốc bỏng theo ABA 2024 và trình tự giờ đầu.",
     "y": ["Kiểm soát nguồn: phẫu thuật kiểm soát tổn thương · UK-REBOA tử vong 54% vs 42%",
           "XHTH trên: Hb 7 (bệnh tim 8) · nội soi ≤ 24 giờ sau hồi sức · không acid tranexamic",
           "Băng huyết sau sinh: ≥ 300 mL + dấu huyết động hoặc ≥ 500 mL · gói xử trí · TXA 1 g",
           "Sốc bỏng ABA 2024: khởi đầu 2 mL/kg/% diện tích · nước tiểu 0,5 mL/kg/giờ",
           "Giờ đầu 10 bước · những thực hành đã bị thay thế"],
     "hoi": "Bà 78 tuổi tiêu chảy 3 ngày, HA 82/50, Hb 15,6, tĩnh mạch chủ dưới xẹp: truyền máu, albumin hay gì? Đáp án trong video 😉",
     "tik": "300 mL đã là băng huyết? 🤰 Sốc giảm thể tích Phần 4: WHO 2025, XHTH, sốc bỏng, giờ đầu",
     "yt_title": "Sốc giảm thể tích – Phần 4: XHTH, băng huyết sau sinh WHO 2025, sốc bỏng, giờ đầu",
     "yt_desc": "Phần 4 loạt Sốc giảm thể tích: kiểm soát nguồn chảy máu (phẫu thuật kiểm soát tổn thương, chảy máu chậu, REBOA và UK-REBOA), xuất huyết tiêu hoá trên không do giãn tĩnh mạch theo ESGE và ACG 2021, băng huyết sau sinh theo hướng dẫn hợp nhất WHO/FIGO/ICM 2025, fibrinogen trong sản khoa và chảy máu chu phẫu, sốc bỏng theo ABA 2024, sốc giảm thể tích không mất máu, trình tự giờ đầu 10 bước, những thực hành đã bị thay thế và một tình huống mất dịch ở người cao tuổi.",
     "tags": "băng huyết sau sinh, postpartum haemorrhage, WHO 2025, xuất huyết tiêu hoá, ESGE, sốc bỏng, ABA 2024, REBOA, damage control surgery, sốc giảm thể tích, mất nước, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
]
NGAN = [
    {"t": "Video ngắn 1 – ATLS 11 đã bỏ Class I–IV?", "s": 44, "cap": "ATLS 11 đã bỏ Class I–IV? Sinh hiệu không theo bảng, dùng chỉ số sốc thay thế 🩸"},
    {"t": "Video ngắn 2 – Acid tranexamic sau 3 giờ", "s": 38, "cap": "Thuốc cầm máu dùng sau 3 giờ lại hại? CRASH-2 và HALT-IT trong 40 giây ⏱️"},
]

TAG_FB = "#SocGiamTheTich #SocMatMau #TruyenMau #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
TAG_TT = "#soc #socmatmau #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"


def nav(i):
    out = []
    if i > 1:
        out.append(f"⬅️ {P[i - 2]['nhan']}: [LINK_{P[i - 2]['k'].upper().replace('-', '_')}]")
    if i < N:
        out.append(f"➡️ {P[i]['nhan']}: [LINK_{P[i]['k'].upper().replace('-', '_')}]")
    return out


L = ["# Bài đăng Facebook, TikTok & YouTube – Seri Sốc · Chuyên đề 4: Sốc giảm thể tích", "",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài của video ngắn).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/soc-giam-the-tich-phan-N.png` · phụ đề: `subs/soc-giam-the-tich-phan-N.srt`.", "", "---", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    L += [f"## {p['nhan']} – {p['ten']} ({c['phut']} phút)", "", "### Facebook", "", "```", p["hook"], "",
          f"🎓 SỐC GIẢM THỂ TÍCH · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["gioi"], "", "📌 Trong video:"]
    L += ["✔️ " + y for y in p["y"]]
    L += ["", "❓ " + p["hoi"], "", "👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i),
          f"🌐 Trọn bộ chuyên đề: {WEB}", "", "⏱️ Mốc thời gian:", ch, "", f"{MIEN} Nguồn: {NGUON}", "", "🎙️ Thư Viện Y Khoa Online", "", TAG_FB, "```", "",
          "### TikTok", "", "```", f"{p['tik']} – {c['phut']} phút!", "", "📥 Tài liệu tóm tắt: link ở bio / bình luận ghim",
          f"🎓 {p['nhan']} · Lưu lại để ôn tập!", "", TAG_TT, "```", "", "---", ""]

L += ["## Video ngắn dọc (TikTok · Reels · Shorts)", ""]
for v in NGAN:
    cap = f"{v['cap']} ({v['s']} giây)"
    assert len(cap) <= 170, v["t"]
    L += [f"### {v['t']}", "", "```", cap, "", "▶️ Trọn bài giảng: [LINK_VIDEO_DAI] · link ở bio", "", TAG_TT, "```", ""]
L += ["---", ""]

L += ["## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)", "", "```", "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]",
      f"📚 Trọn bộ {N} video Sốc giảm thể tích: [LINK_PLAYLIST]", f"🌐 Tóm tắt và trọn bộ chuyên đề: {WEB}",
      "Seri Sốc: tiếp cận sốc, sốc nhiễm khuẩn, sốc tim, sốc giảm thể tích, sốc tắc nghẽn, phản vệ…",
      "Quý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```", "", "---", "",
      "# Mô tả YouTube – Seri Sốc · Chuyên đề 4: Sốc giảm thể tích", "",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    assert len(p["yt_title"]) <= 100 and len(p["tags"]) <= 500, p["k"]
    assert len(f"{p['tik']} – {c['phut']} phút!") <= 170, p["k"]
    L += [f"## YouTube · {p['nhan']} – {p['ten']}", "", f"**Tiêu đề** ({len(p['yt_title'])} ký tự):", "```", p["yt_title"], "```", "", "**Mô tả:**", "```",
          f"🎓 SỐC GIẢM THỂ TÍCH · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["yt_desc"], "",
          "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i), f"🌐 Website: {WEB}", "",
          "⏱️ Nội dung:", ch, "", f"📖 Nguồn: {NGUON}", MIEN, "🎵 Nhạc nền tự tổng hợp, không bản quyền.", "",
          "🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.", "", "#SocGiamTheTich #HoiSucCapCuu #ThuVienYKhoaOnline", "```", "",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```", ""]
open(os.path.join(ROOT, "posts", "soc-giam-the-tich.md"), "w", encoding="utf8").write("\n".join(L))
print("posts/soc-giam-the-tich.md", len(L), "dòng")
