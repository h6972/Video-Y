# -*- coding: utf-8 -*-
"""Sinh posts/vcmht.md từ mốc chương thật (projects/vcmht-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "viem-can-mac-hoai-tu-2026")
def dur(p):
    p = p.replace("vcmht-", "VCMHT-")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("WSES 2022 – nhiễm trùng da mô mềm; WSES/SIS-E 2018 – nhiễm trùng mô mềm hoại tử; IDSA 2014 – nhiễm trùng da mô mềm; SURFAST 2025 (Charlier); Zhou 2025 – đồng thuận Trung Quốc; "
       "Hua 2023 (Clin Microbiol Rev); Stevens 2017 (N Engl J Med); EAU 2026 – nhiễm khuẩn tiết niệu (hoại thư Fournier); UKHSA 2023 – liên cầu nhóm A xâm lấn; ECHM 2017; "
       "Nawijn 2020; Fernando 2019; Babiker 2021; Lyons 2023; Mitaka 2026; INSTINCT 2017; Parks 2018; Darenberg 2003; ACCUTE 2020; Hall – Principles of Critical Care 5e (2024).")
HT_FB = "#ViemCanMacHoaiTu #NSTI #NhiemTrungMoMem #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
HT_TT = "#viemcanmachoaitu #nhiemtrung #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Bệnh sinh và nhận diện sớm", hook="🦵 Đau cẳng chân dữ dội mà da chỉ hơi đỏ: một nửa số ca viêm cân mạc hoại tử bị chẩn đoán nhầm ở lần khám đầu.",
      intro="Phần 1 loạt Viêm cân mạc hoại tử (WSES 2022, WSES/SIS-E 2018, IDSA 2014, Hua 2023): ba trục phân loại, bệnh sinh độc tố và huyết khối vi mạch, cơ địa và tác nhân, ba tín hiệu buộc gọi phẫu thuật, giá trị và giới hạn của thang LRINEC, hình ảnh học, lưu đồ tiếp cận và finger test.",
      pts=["Khoảng 50% bị chẩn đoán nhầm ban đầu, chỉ 40% có sốt", "Tử vong gộp 23,5%; 26% khi có sốc (INFECT)", "LRINEC ≥ 6: độ nhạy chỉ 68,2% – điểm thấp không loại trừ", "Ba tín hiệu: đau không tương xứng, nhiễm độc toàn thân, lan dù đã dùng kháng sinh", "Thám sát phẫu thuật là tiêu chuẩn vàng; hình ảnh không được làm chậm mổ (1A)"],
      q="❓ Nam 42 tuổi đau cẳng chân sau va chạm, viêm họng, uống ibuprofen, HA 92/58, LRINEC 8: việc cần làm ngay là gì? Đáp án trong video 😉",
      tt="Đau quá mức mà da gần bình thường? 🦵 Phần 1: bệnh sinh, ba tín hiệu, LRINEC", yt="Viêm cân mạc hoại tử Phần 1: Bệnh sinh, nhận diện sớm, LRINEC và giới hạn (2026)",
      tags="viêm cân mạc hoại tử, necrotizing fasciitis, NSTI, nhiễm trùng mô mềm hoại tử, LRINEC, liên cầu nhóm A, finger test, WSES 2022, IDSA 2014, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Kiểm soát ổ nhiễm: mổ sớm, mổ lại", hook="⏱️ Mổ trong 6 giờ: tử vong 19%. Trì hoãn: 32%. Mỗi giờ chờ đều có giá.",
      intro="Phần 2 loạt Viêm cân mạc hoại tử: thời điểm cắt lọc theo phân tích gộp Nawijn 2020, khuyến cáo WSES/SIS-E, kỹ thuật cắt lọc tới mô chảy máu, mổ lại có kế hoạch, cắt cụt, áp lực âm và tái tạo, cùng những bẫy làm chậm phòng mổ.",
      pts=["Mổ ≤ 6 giờ: OR tử vong 0,43; ≤ 12 giờ: 0,41; ≤ 24 giờ: không còn khác biệt", "WSES/SIS-E 2018: càng sớm càng tốt, chậm nhất 12 giờ (1B)", "Cắt lọc tới mô chảy máu, giữ da còn tưới máu (1C)", "Mổ lại sau 12–24 giờ, trung vị 2–3 lần cắt lọc", "Cắt cụt ~15%, di chứng tới 30%, tái phát tới 35%"],
      q="❓ Đã cắt lọc 2 giờ sáng, 10 giờ sau vùng đỏ lan vượt ranh giới và tăng vận mạch: chờ lịch 24 giờ hay đưa lại phòng mổ? Đáp án trong video 😉",
      tt="Mổ trong 6 giờ hay để mai? ⏱️ Phần 2: thời điểm cắt lọc, mổ lại, cắt cụt", yt="Viêm cân mạc hoại tử Phần 2: Kiểm soát ổ nhiễm – mổ sớm, cắt lọc, mổ lại, cắt cụt",
      tags="viêm cân mạc hoại tử, cắt lọc, debridement, thời điểm phẫu thuật, mổ lại, Nawijn 2020, WSES/SIS-E 2018, áp lực âm NPWT, cắt cụt, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Kháng sinh: phổ, kháng độc tố, liều, thời gian", hook="💊 Đã có kháng sinh phổ rộng, vì sao vẫn phải thêm clindamycin? Và ngừng khi nào?",
      intro="Phần 3 loạt Viêm cân mạc hoại tử: tám nguyên tắc của mạng lưới SURFAST 2025, phác đồ kinh nghiệm theo các hội, khi nào mở rộng phổ, ba lưu đồ theo vị trí, clindamycin và linezolid kháng độc tố, liều 24 giờ đầu theo từng nguồn, xuống thang và thời gian điều trị.",
      pts=["Kháng sinh tĩnh mạch ngay khi nghi ngờ, không chờ mổ", "Clindamycin bổ trợ: tử vong 6,5% so với 11,0% (aOR 0,44, Babiker 2021)", "Không bao giờ dùng clindamycin đơn độc; linezolid là thay thế", "Liều đầy đủ 24 giờ đầu, truyền kéo dài, aminoglycoside khi sốc", "Ngừng 48–72 giờ sau lần cắt lọc cuối khi cải thiện, hết sốt"],
      q="❓ Mô sâu mọc S. pyogenes nhạy penicillin, đã mổ 3 lần, lần cuối sạch: phác đồ tiếp theo là gì? Đáp án trong video 😉",
      tt="Vì sao thêm clindamycin? 💊 Phần 3: phác đồ, kháng độc tố, liều, ngừng sớm", yt="Viêm cân mạc hoại tử Phần 3: Kháng sinh – phác đồ, clindamycin, liều 24 giờ đầu, ngừng sớm",
      tags="viêm cân mạc hoại tử, kháng sinh, clindamycin, linezolid, kháng độc tố, SURFAST 2025, piperacillin tazobactam, meropenem, xuống thang, thời gian kháng sinh, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Hồi sức, điều trị hỗ trợ, Fournier và dự phòng", hook="🛡️ Sốc độc tố liên cầu: IVIG có cứu được không? Oxy cao áp có đáng chờ? Và người nhà cần dự phòng gì?",
      intro="Phần 4 loạt Viêm cân mạc hoại tử: hồi sức sốc trong NSTI, chăm sóc nền, bằng chứng IVIG, oxy cao áp và reltecimod, hoại thư Fournier theo EAU 2026, người giảm bạch cầu, thai kỳ, trẻ em, dự phòng người tiếp xúc theo UKHSA 2023, checklist sáu giờ đầu và ôn tập toàn loạt.",
      pts=["Thoát mạch có thể cần 10–12 lít dịch mỗi ngày", "IVIG: chỗ dùng là liên cầu nhóm A kèm sốc độc tố (WSES/SIS-E 2B)", "Oxy cao áp không bao giờ được làm chậm phẫu thuật", "Fournier: cắt lọc < 24 giờ, tinh hoàn thường được bảo tồn", "Người tiếp xúc gần: nguy cơ tăng tới 2.000 lần, dự phòng trong 24 giờ"],
      q="❓ Đái tháo đường dùng ức chế SGLT-2, sưng đau bìu, sốt, tụt huyết áp: hướng xử trí đúng nhất? Đáp án trong video 😉",
      tt="IVIG, oxy cao áp, Fournier 🛡️ Phần 4: hồi sức, điều trị hỗ trợ, dự phòng người nhà", yt="Viêm cân mạc hoại tử Phần 4: Hồi sức, IVIG, oxy cao áp, hoại thư Fournier và dự phòng",
      tags="viêm cân mạc hoại tử, sốc độc tố liên cầu, STSS, IVIG, oxy cao áp, reltecimod, hoại thư Fournier, EAU 2026, UKHSA 2023, dự phòng người tiếp xúc, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("LRINEC thấp có loại trừ được không?", "LRINEC ≥ 6 chỉ nhạy 68,2%: điểm thấp KHÔNG loại trừ viêm cân mạc hoại tử 🦵", 1),
     ("Mổ trong 6 giờ hay 24 giờ?", "Mổ trong 6 giờ: tử vong 19%. Trì hoãn: 32% ⏱️", 2),
     ("Vì sao thêm clindamycin?", "Clindamycin tắt nhà máy độc tố: tử vong 6,5% so với 11% 💊", 3),
     ("Kháng sinh 14 ngày có cần không?", "Ngừng kháng sinh 48–72 giờ sau lần cắt lọc cuối, không cần đủ 14 ngày 🗓️", 3)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Viêm cân mạc hoại tử (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/vcmht-phan-N.png` · phụ đề: `subs/vcmht-phan-N.srt`, `subs/vcmht-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/viem-can-mac-hoai-tu-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"vcmht-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"vcmht-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 VIÊM CÂN MẠC HOẠI TỬ · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `vcmht-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'vcmht-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Viêm cân mạc hoại tử\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 VIÊM CÂN MẠC HOẠI TỬ · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n"
          f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#ViemCanMacHoaiTu #NSTI #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "vcmht.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/vcmht.md", sum(len(x) for x in L), "ký tự")
