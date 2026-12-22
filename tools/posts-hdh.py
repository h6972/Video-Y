# -*- coding: utf-8 -*-
"""Sinh posts/ha-duong-huyet.md từ mốc chương thật (projects/hdh-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "ha-duong-huyet-2026")
def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("ADA Standards of Care 2026; JBDS 2023 (hạ đường huyết nội viện); IHSG 2017; Endocrine Society 2009 và 2023; Bộ Y tế 2014; NICE-SUGAR 2009 và 2012; "
       "Zoungas 2010 (ADVANCE); Krinsley 2007; Moore 2005; Rickels 2016; Fasano 2008; Glatstein 2012; Johansen 2018; Watson 2023; Hall 2024.")
HT_FB = "#HaDuongHuyet #Hypoglycemia #DaiThaoDuong #Insulin #HoiSucCapCuu #ICU #YKhoa #ThuVienYKhoaOnline"
HT_TT = "#haduonghuyet #daithaoduong #insulin #hoisuc #icu #ykhoa #bacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Định nghĩa, sinh lý phòng vệ và hậu quả", hook="🩸 Glucose 4,3 mỗi sáng, không triệu chứng: bình thường hay đã đến lúc đổi y lệnh?",
      intro="Phần 1 loạt Hạ đường huyết cấp cứu (seri Rối loạn đường huyết cấp, chuyên đề 2): ngưỡng và phân mức theo ADA, JBDS, Bộ Y tế và NICE-SUGAR, vùng sắp hạ đường huyết, chuỗi phòng vệ theo ngưỡng glucose, triệu chứng thần kinh tự chủ và thiếu glucose não, suy giảm nhận biết hạ đường huyết và hậu quả tim mạch.",
      pts=["ADA 2026: mức 1 từ 3,0–3,9 · mức 2 dưới 3,0 · mức 3 cần người khác hỗ trợ", "JBDS 2023: glucose dưới 4,0 là cấp cứu, có hay không có triệu chứng", "Vùng 4,0–6,0 lặp lại ở người dùng insulin, sulfonylurea: can thiệp sớm", "84% cơn nặng có cơn dưới 3,9 báo trước", "ADVANCE: hạ đường huyết nặng đi kèm biến cố mạch máu và tử vong"],
      q="❓ Viêm phổi, insulin nền buổi tối, ăn kém, glucose sáng 4,6 rồi 4,3: giữ nguyên y lệnh được không? Đáp án trong video 😉",
      tt="Glucose 4,3 mỗi sáng có sao không? 🩸 Phần 1: định nghĩa, sinh lý, hậu quả", yt="Hạ đường huyết Phần 1: Định nghĩa, sinh lý phòng vệ và hậu quả (ADA 2026, JBDS 2023)",
      tags="hạ đường huyết, hypoglycemia, ngưỡng hạ đường huyết, ADA 2026, JBDS 2023, vùng sắp hạ đường huyết, suy giảm nhận biết hạ đường huyết, HAAF, ADVANCE, insulin, sulfonylurea, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Nguyên nhân, mẫu máu tới hạn và chẩn đoán", hook="🧪 Lú lẫn, glucose 2,2, lần thứ tư vào cấp cứu, không đái tháo đường: lấy máu gì trước khi tiêm glucose?",
      intro="Phần 2 loạt Hạ đường huyết cấp cứu: ba nhóm thuốc và người có nguy cơ cao, lỗi hệ thống trong bệnh viện, hỏi bối cảnh trước rồi hỏi ceton, mẫu máu tới hạn lấy ngay trong cơn, cách đọc insulin, C-peptid, proinsulin, β-hydroxybutyrat, sáu bẫy chẩn đoán, năm nhánh xử trí và thời gian theo dõi.",
      pts=["Mẫu máu tới hạn: lấy trong cơn, trước khi tiêm glucose, nếu không làm chậm điều trị", "Chỉ C-peptid phân biệt insulin ngoại sinh với sulfonylurea", "Sáu bẫy chẩn đoán thường gặp tại giường", "Năm nhánh A–E theo tri giác và đường ăn (JBDS 2023)", "Sulfonylurea, insulin kéo dài: theo dõi ít nhất 24 giờ"],
      q="❓ Insulin rất cao, C-peptid dưới 0,2, proinsulin thấp, sàng lọc sulfonylurea âm tính: nghĩ đến gì? Đáp án trong video 😉",
      tt="Lấy máu gì trước khi tiêm glucose? 🧪 Phần 2: nguyên nhân, chẩn đoán", yt="Hạ đường huyết Phần 2: Nguyên nhân, mẫu máu tới hạn và chẩn đoán",
      tags="hạ đường huyết, nguyên nhân hạ đường huyết, mẫu máu tới hạn, C-peptid, proinsulin, beta-hydroxybutyrat, insulin ngoại sinh, u tiết insulin, sulfonylurea, tam chứng Whipple, Endocrine Society, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Xử trí cơn hạ, hạ kéo dài và ngộ độc", hook="💉 Đã truyền G10 mà glucose vẫn tụt về 3,2 sau 3 giờ: thêm thuốc gì?",
      intro="Phần 3 loạt Hạ đường huyết cấp cứu: glucose uống bao nhiêu gram và đo lại khi nào, G10 so với G50, glucose tĩnh mạch theo JBDS, glucagon hữu ích và vô ích khi nào, việc phải làm sau cơn, vòng xoắn sulfonylurea và octreotide, quá liều insulin.",
      pts=["Moore 2005: G10 và G50 hồi phục như nhau (8 phút), G10 dùng ít glucose hơn", "JBDS: 100 mL G20 hoặc 200 mL G10 trong 15 phút, đo lại sau 10 phút", "Glucagon: chỉ khi chưa có đường truyền, mũi thứ hai chỉ 1% đáp ứng", "Octreotide 50 μg dưới da mỗi 6 giờ cho hạ đường huyết do sulfonylurea", "Quá liều insulin: trung vị 72 giờ hạ đường huyết"],
      q="❓ 78 tuổi, glibenclamid, tổn thương thận cấp, đang truyền G10 mà glucose về 3,2: bước tiếp theo? Đáp án trong video 😉",
      tt="G50 hay G10? 💉 Phần 3: xử trí cơn hạ, sulfonylurea, quá liều insulin", yt="Hạ đường huyết Phần 3: Xử trí cơn hạ, G10 hay G50, glucagon, octreotide và quá liều insulin",
      tags="xử trí hạ đường huyết, glucose 10%, glucose 20%, glucose 50%, glucagon, glucagon xịt mũi, octreotide, ngộ độc sulfonylurea, quá liều insulin, JBDS 2023, Moore 2005, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Hạ đường huyết trong hồi sức và tại giường", hook="📋 Nuôi ăn ngừng 6 giờ để mở khí quản, insulin vẫn chạy: glucose 2,6. Lỗi nằm ở đâu?",
      intro="Phần 4 loạt Hạ đường huyết cấp cứu: bài học NICE-SUGAR, ai dễ hạ đường huyết trong hồi sức, hạ đường huyết là dấu chỉ điểm hay nguyên nhân, phòng ngừa theo hệ thống, lưu đồ tại giường khi glucose dưới 4,0, bảng quy đổi glucose tĩnh mạch ra mililit, đối chiếu phác đồ Bộ Y tế 2014, tám sai lầm thường gặp và ôn tập toàn loạt.",
      pts=["NICE-SUGAR 2009: hạ nặng 6,8% so với 0,5%, tử vong 27,5% so với 24,9%", "NICE-SUGAR 2012: hạ nặng HR 2,10, khi không dùng insulin HR 3,84", "Lưu đồ tại giường 5 nhánh khi glucose dưới 4,0 mmol/L", "BYT 2014: G50 10–25 g · JBDS: G10 hoặc G20, 20 g trong 15 phút", "Tám sai lầm thường gặp trong hồi sức"],
      q="❓ Sốc nhiễm khuẩn, insulin truyền, nuôi ăn ngừng để mở khí quản, glucose 2,6: xử trí ngay và nguyên nhân gốc? Đáp án trong video 😉",
      tt="Ngừng ăn, vẫn insulin? 📋 Phần 4: hạ đường huyết trong hồi sức", yt="Hạ đường huyết Phần 4: Trong hồi sức, NICE-SUGAR, lưu đồ tại giường và phác đồ Bộ Y tế 2014",
      tags="hạ đường huyết hồi sức, NICE-SUGAR, insulin truyền tĩnh mạch, nuôi ăn qua ống, lưu đồ hạ đường huyết, quy đổi glucose, phác đồ Bộ Y tế 2014, sai lầm thường gặp, ICU, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("G50 hay G10?", "G50 hay G10 khi hạ đường huyết? Hồi phục như nhau, G10 dùng ít glucose hơn 💉", 3),
     ("Hết hạ rồi: cho về được chưa?", "Glibenclamid, suy thận, đã tỉnh: chưa cho về, truyền G10 và theo dõi 24–36 giờ ⏳", 3),
     ("Glucagon không ăn thua: tiêm mũi hai?", "Glucagon mũi đầu không ăn thua: đừng tiêm mũi hai, chuyển glucose tĩnh mạch 💉", 3),
     ("Lấy máu gì trước khi tiêm glucose?", "Hạ đường huyết không rõ nguyên nhân: lấy mẫu máu tới hạn ngay trong cơn 🧪", 2)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Hạ đường huyết cấp cứu (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/hdh-phan-N.png` · phụ đề: `subs/hdh-phan-N.srt`, `subs/hdh-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/ha-duong-huyet-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"hdh-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"hdh-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 HẠ ĐƯỜNG HUYẾT CẤP CỨU · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `hdh-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'hdh-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Hạ đường huyết cấp cứu\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 HẠ ĐƯỜNG HUYẾT CẤP CỨU · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n"
          f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#HaDuongHuyet #Hypoglycemia #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "ha-duong-huyet.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/ha-duong-huyet.md", sum(len(x) for x in L), "ký tự")
