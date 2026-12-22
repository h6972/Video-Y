# -*- coding: utf-8 -*-
"""Sinh posts/dka-hhs.md từ mốc chương thật (projects/dka-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "dka-hhs-2026")
def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("Đồng thuận ADA/EASD/JBDS/AACE/ENDO 2024 về tăng đường huyết cấp ở người lớn (Umpierrez 2024); JBDS-DKA 2022; JBDS-HHS 2022; ADA Standards of Care 2026; ISPAD 2022; ADA 2009; Bộ Y tế 2014; "
       "Pasquel 2020; Self 2020; SCOPE-DKA; Liu 2024; Szabó 2024; Sharma 2025 (DEKODE); Hsia 2012; El Feky 2025; Chua 2011; Glaser 2001; PECARN FLUID 2018; Fralick 2017; Goldenberg 2016; Demidowich 2026.")
HT_FB = "#DKA #HHS #ToanCeton #DaiThaoDuong #HoiSucCapCuu #ICU #YKhoa #ThuVienYKhoaOnline"
HT_TT = "#dka #hhs #daithaoduong #hoisuc #icu #ykhoa #bacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Một trục thiếu insulin: sinh lý bệnh và chẩn đoán", hook="🩸 Glucose chỉ 9,5 sau mổ, người bệnh đang dùng thuốc ức chế SGLT2: có thể là toan ceton không?",
      intro="Phần 1 loạt Toan ceton và tăng áp lực thẩm thấu do đái tháo đường (seri Rối loạn đường huyết cấp, chuyên đề 1): một trục thiếu insulin với ba thể bệnh, cơ chế sinh ceton, vì sao HHS mất nước nhiều mà ít ceton, DKA bình đường huyết, tiêu chuẩn chẩn đoán của bốn văn bản, đo β-hydroxybutyrat, sáu bẫy chẩn đoán và phân độ.",
      pts=["38% DKA · 35% HHS · 27% thể hỗn hợp, tử vong 3%, 5%, 8% (Pasquel 2020)", "Tiêu chuẩn mới: glucose ≥ 11,1 hoặc đã biết ĐTĐ, β-OHB ≥ 3,0, toan", "35% DKA ở loạt ca do SGLT2i có glucose < 11,1 mmol/L", "Thiếu kali 3–6 mmol/kg dù kali lúc nhập bình thường", "Đo β-OHB máu, không dựa vào ceton niệu"],
      q="❓ Ngày 2 sau mổ, dùng empagliflozin, glucose 9,5, β-OHB 5,2, pH 7,15: nhận định và xử trí thế nào? Đáp án trong video 😉",
      tt="Glucose 9,5 mà vẫn là DKA? 🩸 Phần 1: sinh lý bệnh, chẩn đoán", yt="DKA – HHS Phần 1: Sinh lý bệnh, tiêu chuẩn chẩn đoán và DKA bình đường huyết (2026)",
      tags="toan ceton đái tháo đường, DKA, HHS, tăng áp lực thẩm thấu, thể hỗn hợp, DKA bình đường huyết, SGLT2, beta-hydroxybutyrat, tiêu chuẩn chẩn đoán, đồng thuận 2024, JBDS, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Điều trị DKA: dịch, kali, insulin", hook="⚡ DKA nặng, kali 3,2: truyền insulin ngay hay chờ? Một quyết định có thể gây ngừng tim.",
      intro="Phần 2 loạt Toan ceton và tăng áp lực thẩm thấu: khung thời gian 24 giờ đầu, dịch truyền và tranh luận dịch cân bằng – NaCl 0,9%, quy tắc ba ngưỡng kali, insulin 0,1 đv/kg/giờ, giảm còn 0,05 kèm dextrose khi glucose dưới 14, kiểm toán DEKODE, insulin nền sớm và insulin analog dưới da.",
      pts=["Dịch đẳng trương 500–1 000 mL/giờ trong 2–4 giờ đầu", "Dịch cân bằng: hết DKA 13,0 so với 16,9 giờ (Self 2020)", "K < 3,5: hoãn insulin, bù kali; 55% vẫn hạ kali trong 48 giờ", "Glucose < 14: glucose 10% 125 mL/giờ + insulin 0,05 đv/kg/giờ", "DEKODE: chỉ 29% số đợt được giảm insulin"],
      q="❓ 60 kg, pH 6,98, kali 3,2: xử trí ban đầu thế nào? Đáp án trong video 😉",
      tt="Kali 3,2: insulin ngay? ⚡ Phần 2: dịch, kali, insulin trong DKA", yt="DKA – HHS Phần 2: Điều trị DKA – dịch truyền, kali và insulin 0,1 → 0,05",
      tags="điều trị DKA, dịch cân bằng, NaCl 0,9%, bù kali, insulin truyền tĩnh mạch, hạ kali máu, dextrose, DEKODE, insulin nền sớm, insulin analog dưới da, đồng thuận 2024, JBDS 2022, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Bicarbonat, hết DKA, HHS và nhóm đặc biệt", hook="🧠 HHS, áp lực thẩm thấu 363: hạ nhanh quá có thể gây phù não. Bao nhiêu là đủ?",
      intro="Phần 3 loạt Toan ceton và tăng áp lực thẩm thấu: bicarbonat và phosphat, tiêu chuẩn hết DKA và chuyển insulin dưới da, những việc không nên làm, mục tiêu tốc độ trong HHS, natri tăng khi glucose giảm, hai quan điểm về insulin trong HHS, heparin dự phòng, tiêu chuẩn hết HHS và các nhóm đặc biệt.",
      pts=["Chưa có RCT ở pH < 6,85; đồng thuận cân nhắc bicarbonat khi pH < 7,0", "Hết DKA: ceton < 0,6 + pH ≥ 7,3; chồng lấp insulin dưới da 1–2 giờ", "HHS: áp lực thẩm thấu giảm 3–8 mOsm/kg/giờ, natri ≤ 10 mmol/L/24 giờ", "Insulin HHS 0,05 đv/kg/giờ: JBDS chờ glucose ngừng giảm nhờ dịch", "Heparin TLPT thấp dự phòng cho mọi người bệnh HHS"],
      q="❓ Nữ 78 tuổi, glucose 45, Na 148, áp lực thẩm thấu 363: xử trí ban đầu thế nào? Đáp án trong video 😉",
      tt="HHS: hạ nhanh bao nhiêu? 🧠 Phần 3: hết DKA, HHS, nhóm đặc biệt", yt="DKA – HHS Phần 3: Bicarbonat, tiêu chuẩn hết DKA, điều trị HHS và nhóm đặc biệt",
      tags="HHS, tăng áp lực thẩm thấu, bicarbonat DKA, phosphat, hết DKA, chuyển insulin dưới da, natri hiệu chỉnh, heparin dự phòng, thể hỗn hợp, SGLT2, thai kỳ, lọc máu, JBDS-HHS 2022, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Biến chứng, phù não và áp dụng tại giường", hook="📋 Glucose xuống 12, ceton còn 2,8: y lệnh tiếp theo của bạn là gì?",
      intro="Phần 4 loạt Toan ceton và tăng áp lực thẩm thấu: biến chứng do điều trị, thử nghiệm PECARN FLUID, phù não ở người lớn và trẻ em, phòng tái phát, lưu đồ DKA tại giường, bảng tốc độ bơm tiêm điện insulin, đối chiếu phác đồ Bộ Y tế 2014, bảy sai lầm thường gặp và ôn tập toàn loạt.",
      pts=["Hạ đường huyết < 2,2 và kali ≤ 2,5 đều liên quan tử vong (OR 4,8 và 4,9)", "PECARN FLUID: tốc độ và natri của dịch không đổi kết cục thần kinh ở trẻ", "Phù não người lớn < 0,1% nhưng tử vong 30%: điều trị không chờ chụp", "Pha 1 đv/mL: 70–79 kg truyền 7 mL/giờ, giảm còn 3,5 mL/giờ", "BYT 2014 cần cập nhật: ngưỡng glucose, liều nạp, mức giảm insulin, hết DKA"],
      q="❓ 70 kg, bơm 7 mL/giờ, giờ thứ 6 glucose 12, β-OHB 2,8: y lệnh tiếp theo? Đáp án trong video 😉",
      tt="Glucose 12, ceton 2,8: làm gì? 📋 Phần 4: biến chứng, lưu đồ tại giường", yt="DKA – HHS Phần 4: Biến chứng, phù não, lưu đồ tại giường và phác đồ Bộ Y tế 2014",
      tags="biến chứng DKA, phù não, PECARN FLUID, hạ đường huyết, hạ kali, lưu đồ DKA, bơm tiêm điện insulin, phác đồ Bộ Y tế 2014, phòng tái phát DKA, sai lầm thường gặp, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Glucose 9,5: loại trừ DKA được chưa?", "Glucose 9,5 chưa loại trừ DKA: 35% DKA do SGLT2i có glucose < 11,1 🩸", 1),
     ("Kali 3,2: truyền insulin ngay không?", "DKA nặng, kali 3,2: bù dịch và kali trước, hoãn insulin tới khi K > 3,5 ⚡", 2),
     ("Glucose xuống 13: ngừng insulin?", "Glucose xuống 13 khi điều trị DKA: giữ insulin 0,05, thêm glucose 10% 💉", 2),
     ("HHS: hạ nhanh bao nhiêu là đủ?", "HHS: áp lực thẩm thấu giảm 3–8 mỗi giờ, natri ≤ 10 trong 24 giờ 🧠", 3)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Toan ceton và tăng áp lực thẩm thấu do đái tháo đường (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/dka-phan-N.png` · phụ đề: `subs/dka-phan-N.srt`, `subs/dka-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/dka-hhs-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"dka-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"dka-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 TOAN CETON VÀ TĂNG ÁP LỰC THẨM THẤU · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `dka-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'dka-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Toan ceton và tăng áp lực thẩm thấu do đái tháo đường\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 TOAN CETON VÀ TĂNG ÁP LỰC THẨM THẤU · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n"
          f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#DKA #HHS #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "dka-hhs.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/dka-hhs.md", sum(len(x) for x in L), "ký tự")
