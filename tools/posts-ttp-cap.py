# -*- coding: utf-8 -*-
"""Sinh posts/ttp-cap.md từ mốc thời gian thật (chạy engine/chapters.py sau khi có audio)."""
import subprocess, sys, os
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ch(n):
    return subprocess.run([sys.executable, "engine/chapters.py", f"projects/ttp-cap-phan-{n}"], capture_output=True, text=True, encoding="utf-8", cwd=ROOT).stdout.strip()

SRC = ("2026 AHA/ACC/ACCP/ACEP/CHEST/SCAI/SHM/SIR/SVM/SVN Guideline for Acute Pulmonary Embolism (Circulation 2026); ESC 2019 – thuyên tắc phổi cấp; "
       "ASH 2021 – VTE ở người ung thư; ITAC 2022; ESC/ERS 2022 – tăng áp phổi; Wells 2001; Le Gal 2006; Kline 2004 (PERC); PROPER 2018; ADJUST-PE 2014; YEARS 2017; PEGeD 2019; MODS 2025; "
       "PIOPED II 2006; Artemis 2019; Le Gal 2022; Aujesky 2005, 2011 (OTPE); Jiménez 2010; Bova 2014; HOME-PE 2021; PEITHO 2014; MOPETT 2013; Maan 2026; Zuin 2026; "
       "EINSTEIN-PE 2012; AMPLIFY 2013; Hokusai-VTE 2013; RE-COVER 2009; van Es 2014; Hokusai VTE Cancer 2018; SELECT-D 2018; Caravaggio 2020; TRAPS 2018; PREPIC2 2015; "
       "PADIS-PE 2015; AMPLIFY-EXT 2013; EINSTEIN-CHOICE 2017; RENOVE 2025; API-CAT 2025; FOCUS 2022; Klok 2022.")
TAGS_FB = "#ThuyenTacPhoi #PulmonaryEmbolism #ChongDong #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
TAGS_TT = "#thuyentacphoi #chongdong #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"

P = [
 dict(t="Chẩn đoán: từ nghi ngờ đến xác định", ph=12, open="🫁 Chỉ khoảng 1 trong 20 người được làm xét nghiệm tìm thuyên tắc phổi ở cấp cứu thật sự mắc bệnh. Loại trừ an toàn mà không chụp thừa thế nào?",
      intro="Phần 1 loạt Thuyên tắc phổi cấp (AHA/ACC 2026, ESC 2019): biểu hiện lâm sàng, nguyên tắc Bayes và ngưỡng an toàn, thang Wells và Geneva, PERC, bốn chiến lược D-dimer, CTPA, thuật toán theo huyết động, thai kỳ và thuyên tắc dưới phân thuỳ.",
      pts=["Ngưỡng an toàn: bỏ sót ≤ 2% trong 3 tháng (AHA/ACC)", "PROPER: PERC giảm chụp CT từ 23% xuống 13%", "D-dimer theo tuổi (ADJUST-PE), YEARS, PEGeD, MODS: thất bại 0–0,61%", "PIOPED II: tiên đoán dương 97% ở thân–thuỳ, chỉ 25% dưới phân thuỳ", "Artemis: thai phụ tránh CT 39% · dưới phân thuỳ không điều trị tái phát 3,1%"],
      q="Cụ 78 tuổi, Wells 0, D-dimer 650 µg/L: có cần chụp CT không?", tt="Có cần chụp CT? 🫁 Thuyên tắc phổi Phần 1: Wells, PERC, D-dimer theo tuổi, CTPA, thai kỳ",
      yt="Thuyên tắc phổi cấp Phần 1: Chẩn đoán – Wells, PERC, D-dimer theo tuổi, CTPA (2026)",
      tags="thuyên tắc phổi, pulmonary embolism, chẩn đoán thuyên tắc phổi, Wells, Geneva, PERC, D-dimer theo tuổi, YEARS, PEGeD, CTPA, thai kỳ, AHA/ACC 2026, ESC 2019, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Phân tầng nguy cơ và nơi điều trị", ph=11, open="📉 Huyết áp tâm thu 100 nhưng lactate 3,8: AHA/ACC 2026 gọi đó là sốc huyết áp bình thường, nhóm D2.",
      intro="Phần 2: PESI, sPESI, Hestia, Bova, dấu ấn tim và thất phải, sốc huyết áp bình thường, năm nhóm A–E của AHA/ACC 2026 so với ESC 2019, bằng chứng điều trị ngoại trú (OTPE, HOME-PE), khung tái tưới máu theo nhóm, và cách tiếp cận ở hồi sức không có phòng can thiệp.",
      pts=["sPESI 0: tử vong 30 ngày 1,0% · ≥ 1 điểm: 10,9%", "Troponin, BNP, lactate, thất phải: OR tử vong 4,2–6,6", "FLASH: 34% người \"huyết áp bình thường\" đã giảm tưới máu · MAP < 80 ở C3", "HOME-PE: Hestia ≈ sPESI · bác sĩ huỷ sPESI 0 ở 28,5%", "Bảng của Maan: tiêu sợi huyết theo nhóm và nguy cơ chảy máu ở ICU tuyến tỉnh"],
      q="Nam 68 tuổi, ngày 10 sau thay khớp gối, giờ thứ 18 lactate 3,8, không có phòng can thiệp: làm gì?", tt="HA còn vẫn sốc? 📉 Thuyên tắc phổi Phần 2: sPESI, Hestia, nhóm A–E, ngoại trú, ICU tuyến tỉnh",
      yt="Thuyên tắc phổi cấp Phần 2: Phân tầng nguy cơ A–E, Hestia, sPESI và nơi điều trị",
      tags="thuyên tắc phổi, phân tầng nguy cơ, sPESI, PESI, Hestia, Bova, AHA/ACC 2026, nhóm A-E, sốc huyết áp bình thường, HOME-PE, điều trị ngoại trú, tiêu sợi huyết, ICU tuyến tỉnh, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Chống đông giai đoạn cấp và các nhóm đặc biệt", ph=10, open="💊 Thuốc chống đông uống trực tiếp là đầu tay, nhưng có những người tuyệt đối không nên dùng.",
      intro="Phần 3: ba lựa chọn nền tảng của AHA/ACC 2026, bằng chứng DOAC (EINSTEIN-PE, AMPLIFY, Hokusai, RE-COVER), liều cụ thể kèm chỉnh liều thận, LMWH và warfarin, béo phì – thận – gan, hội chứng kháng phospholipid (TRAPS), ung thư (Hokusai Cancer, Caravaggio, SELECT-D) và lưới lọc tĩnh mạch chủ dưới (PREPIC2).",
      pts=["DOAC: chảy máu lớn giảm (RR 0,61), nội sọ RR 0,37 so với VKA", "Liều apixaban, rivaroxaban, edoxaban, dabigatran và ngưỡng độ thanh thải creatinin", "TRAPS: rivaroxaban 19% so với warfarin 3% biến cố → APS dùng VKA", "Caravaggio: apixaban giảm tái phát, không tăng chảy máu lớn ở ung thư", "PREPIC2: lưới lọc khi đang chống đông không có lợi (3 – có hại)"],
      q="Nữ 38 tuổi, kháng phospholipid ba dương tính: apixaban, rivaroxaban hay warfarin?", tt="DOAC cho tất cả? 💊 Thuyên tắc phổi Phần 3: liều DOAC, ung thư, APS, thai kỳ, lưới lọc",
      yt="Thuyên tắc phổi cấp Phần 3: Chống đông – liều DOAC, ung thư, APS, lưới lọc",
      tags="thuyên tắc phổi, chống đông, DOAC, apixaban, rivaroxaban, edoxaban, dabigatran, LMWH, enoxaparin, ung thư, Caravaggio, hội chứng kháng phospholipid, TRAPS, lưới lọc tĩnh mạch chủ, PREPIC2, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Thời gian chống đông và giai đoạn sau thuyên tắc phổi", ph=10, open="⏳ Đủ 3 tháng chống đông rồi: ngừng, kéo dài hay giảm liều?",
      intro="Phần 4: ba nhóm yếu tố nguy cơ quyết định thời gian, PADIS-PE, liều giảm kéo dài (AMPLIFY-EXT, EINSTEIN-CHOICE, RENOVE, API-CAT), khuyến cáo ở tháng thứ ba, xử trí tái phát, theo dõi sau xuất viện, triệu chứng kéo dài và CTEPH (FOCUS, PEITHO dài hạn), kèm ôn tập toàn loạt.",
      pts=["Yếu tố lớn thuận nghịch: tái phát < 1%/năm → ngừng sau 3–6 tháng", "PADIS-PE: lợi ích mất khi ngừng thuốc", "RENOVE: liều giảm chảy máu 9,9% so với 15,2%, tái phát 2,2% so với 1,8%", "Tái phát dù đang dùng thuốc: xác định, tìm nguyên nhân, đổi nhóm", "CTEPH ~3% · FOCUS 2,3% sau 2 năm · tiêu sợi huyết không phòng được"],
      q="Nam 52 tuổi, thuyên tắc phổi không rõ yếu tố khởi phát, đã apixaban 3 tháng: ngừng, aspirin hay kéo dài?", tt="3 tháng rồi ngừng? ⏳ Thuyên tắc phổi Phần 4: thời gian chống đông, liều giảm, tái phát, CTEPH",
      yt="Thuyên tắc phổi cấp Phần 4: Chống đông bao lâu, liều giảm (RENOVE), tái phát và CTEPH",
      tags="thuyên tắc phổi, thời gian chống đông, chống đông kéo dài, liều giảm, RENOVE, AMPLIFY-EXT, EINSTEIN-CHOICE, PADIS-PE, tái phát thuyên tắc phổi, CTEPH, hội chứng sau thuyên tắc phổi, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
NG = [("D-dimer 650 ở cụ 78 tuổi: có cần chụp?", "78 tuổi, D-dimer 650: chụp CT? Không! Ngưỡng theo tuổi = tuổi × 10 🫁 (44 giây)", 1),
      ("Huyết áp 110 vẫn là sốc", "Huyết áp 110 vẫn là sốc? FLASH: 34% đã giảm tưới máu 📉 (41 giây)", 2),
      ("Kháng phospholipid: đừng dùng rivaroxaban", "APS ba dương tính: rivaroxaban 19% so với warfarin 3% biến cố ⚠️ TRAPS (33 giây)", 3),
      ("Liều giảm khi chống đông kéo dài", "Chống đông kéo dài có giảm liều được? RENOVE: ít chảy máu hơn rõ 💊 (40 giây)", 4)]

o = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Thuyên tắc phổi cấp (4 phần + 4 video ngắn)", "",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/ttp-cap-phan-N.png` · phụ đề: `subs/ttp-cap-phan-N.srt`, `subs/ttp-cap-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/thuyen-tac-phoi-cap-2026/`.", "", "---", ""]
for i, p in enumerate(P, 1):
    nav = []
    if i > 1: nav.append(f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]")
    if i < 4: nav.append(f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]")
    o += [f"## Phần {i}/4 – {p['t']} ({p['ph']} phút)", "", "### Facebook", "", "```", p["open"], "",
          f"🎓 THUYÊN TẮC PHỔI CẤP · PHẦN {i}/4: {p['t'].upper()}", "", p["intro"], "", "📌 Trong video:"] + [f"✔️ {x}" for x in p["pts"]] + ["",
          f"❓ {p['q']} Đáp án trong video 😉", "", "👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]", "📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]"] + nav + [
          "🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/", "", "⏱️ Mốc thời gian:", ch(i), "",
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}", "",
          "🎙️ Thư Viện Y Khoa Online", "", TAGS_FB, "```", "", "### TikTok", "", "```", f"{p['tt']} – {p['ph']} phút!", "",
          "📥 Tài liệu tóm tắt: link ở bio / bình luận ghim", f"🎓 Phần {i}/4 · Lưu lại để ôn tập!", "", TAGS_TT, "```", "", "---", ""]
o += ["## Video ngắn dọc (TikTok, Reels, Shorts)", "", "Tệp: `TTP-cap-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.", ""]
for k, (t, cap, ph) in enumerate(NG, 1):
    o += [f"### Video ngắn {k} – {t}", "", "```", cap, f"🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]", "", TAGS_TT, "```", ""]
o += ["---", "", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)", "", "```", "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]", "📚 Trọn bộ 4 phần: [LINK_PLAYLIST]",
      "🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/", "Quý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```", "", "---", "",
      "# Mô tả YouTube – Loạt bài Thuyên tắc phổi cấp", "", "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.", ""]
for i, p in enumerate(P, 1):
    nav = []
    if i > 1: nav.append(f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]")
    if i < 4: nav.append(f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500
    o += [f"## YouTube · Phần {i}/4 – {p['t']}", "", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```", "", "**Mô tả:**", "```",
          f"🎓 THUYÊN TẮC PHỔI CẤP · PHẦN {i}/4: {p['t'].upper()}", "", p["intro"], "", "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]", "📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]"] + nav + [
          "🌐 Website: https://thuvienykhoa.online/", "", "⏱️ Nội dung:", ch(i), "", f"📖 Nguồn: {SRC}",
          "⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.", "🎵 Nhạc nền tự tổng hợp, không bản quyền.", "",
          "🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.", "", "#ThuyenTacPhoi #ChongDong #ThuVienYKhoaOnline", "```", "",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```", ""]
open(os.path.join(ROOT, "posts", "ttp-cap.md"), "w", encoding="utf-8").write("\n".join(o))
print("posts/ttp-cap.md", len(o), "dòng")
