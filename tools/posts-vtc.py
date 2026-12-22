# -*- coding: utf-8 -*-
"""Sinh posts/vtc.md từ mốc chương thật (projects/vtc-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "viem-tuy-cap-2026")
def dur(p):
    p = p.replace("vtc-", "VTC-")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("IAP/APA 2025 – hướng dẫn viêm tụy cấp; ACG 2024; SFAR 2022 (hồi sức); WSES 2019; Atlanta sửa đổi 2012; DBC 2012; UEG 2026 (giảm đau); AGA 2020 (hoại tử); ESPEN ICU 2023; "
       "WATERFALL 2022 (N Engl J Med); PANTER 2010; TENSION 2018; POINTER 2021; APEC 2020; PONCHO 2015; PYTHON 2014; Petrov 2010; Garg 2019; Boxhoorn 2020 (Lancet).")
CREDIT1 = "🖼️ Ảnh: CT viêm tụy xuất tiết – Hellerhoff · CC BY-SA 3.0 · Wikimedia Commons (dùng cả trên ảnh bìa); dấu Cullen – H. L. Fred, H. A. van Dijk · CC BY 2.0 · Wikimedia Commons.\n"
HT_FB = "#ViemTuyCap #AcutePancreatitis #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
HT_TT = "#viemtuycap #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Chẩn đoán, phân độ và tiên lượng", hook="🩺 Đau thượng vị, lipase chỉ tăng gấp đôi: đã loại trừ viêm tụy cấp chưa? Và ca này sẽ nhẹ hay nặng?",
      intro="Phần 1 loạt Viêm tụy cấp (IAP/APA 2025, ACG 2024, SFAR 2022, Atlanta 2012): dịch tễ và bệnh sinh, chẩn đoán 2 trong 3 tiêu chuẩn, tìm nguyên nhân ngay trong đợt nằm viện, thang Marshall cải tiến, phân độ Atlanta và DBC, BISAP, hình ảnh CT và bốn loại ổ tụ dịch.",
      pts=["Hai đỉnh tử vong: suy tạng sớm và hoại tử nhiễm trùng muộn – có cả hai: 43%", "Hơn 32% bệnh nhân không tăng lipase tới 3 lần", "Marshall ≥ 2 điểm là suy tạng; kéo dài > 48 giờ là thể nặng", "Không thang tiên lượng nào đủ tốt; CT đánh giá mức nặng sớm nhất 72–96 giờ", "Ổ tụ dịch: mốc 4 tuần tách APFC/ANC với nang giả tụy/WON"],
      q="❓ Giờ 30: PaO₂ 75 mmHg với oxy 6 L/phút, creatinin 2,1 mg/dL: phân độ lúc này thế nào? Đáp án trong video 😉",
      tt="Lipase không tăng gấp 3 vẫn có thể là viêm tụy 🩺 Phần 1: chẩn đoán, Marshall, Atlanta", yt="Viêm tụy cấp Phần 1: Chẩn đoán, phân độ Atlanta, Marshall, BISAP và tiên lượng (2026)",
      tags="viêm tụy cấp, acute pancreatitis, chẩn đoán viêm tụy, Atlanta 2012, Marshall, BISAP, lipase, ổ tụ dịch, hoại tử tụy, IAP 2025, ACG 2024, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="72 giờ đầu: dịch, giảm đau, nhập hồi sức", hook="💧 Truyền dịch thật nhiều có cứu được tụy? WATERFALL trả lời: quá tải 20,5% so với 6,3%.",
      intro="Phần 2 loạt Viêm tụy cấp: từ \"truyền thật nhiều\" đến \"vừa phải theo đích\", thử nghiệm WATERFALL và giới hạn của nó, Ringer lactate 1,5 mL/kg/giờ, đích và nhịp đánh giá lại, giảm đau theo UEG 2026, chỉ định nhập hồi sức và hỗ trợ cơ quan, lưu đồ 24 giờ đầu.",
      pts=["WATERFALL: tích cực tăng quá tải dịch 20,5% so với 6,3%, không giảm thể nặng", "Ringer lactate 1,5 mL/kg/giờ; bolus 10 mL/kg chỉ khi giảm thể tích", "Đánh giá lại giờ 3, 12, 24, 48, 72; sốc: vận mạch sớm", "Opioid khi đau nặng; không ngại cơ vòng Oddi", "Marshall ≥ 2 → hồi sức; dự phòng huyết khối"],
      q="❓ Đã 2 bolus 10 mL/kg, HA 85/50, ran ẩm hai đáy phổi, áp lực bàng quang 16 mmHg: thêm dịch hay vận mạch? Đáp án trong video 😉",
      tt="Truyền dịch nhiều có tốt hơn? 💧 Phần 2: WATERFALL, Ringer lactate, giảm đau, hồi sức", yt="Viêm tụy cấp Phần 2: 72 giờ đầu – dịch theo WATERFALL, giảm đau, nhập hồi sức",
      tags="viêm tụy cấp, truyền dịch, WATERFALL, Ringer lactate, hồi sức dịch, giảm đau opioid, UEG 2026, vận mạch, nhập ICU, Marshall, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Kháng sinh, dinh dưỡng, đường mật, áp lực ổ bụng", hook="💊 Hoại tử hơn một nửa tuyến tụy: có cần kháng sinh dự phòng không? Câu hỏi cũ, đáp án đã khác.",
      intro="Phần 3 loạt Viêm tụy cấp: kháng sinh dự phòng từ phổ biến đến bỏ hẳn, khi nào bắt đầu kháng sinh và vai trò PCT, chọn thuốc thấm tụy, nuôi ruột sớm (Cochrane, PYTHON), cách cho ăn, APEC và PONCHO cho viêm tụy do sỏi, vòng xoắn tăng áp lực ổ bụng và xử trí không mổ trước.",
      pts=["Không kháng sinh dự phòng, không probiotic", "Nuôi ruột so với tĩnh mạch: tử vong RR 0,5, suy đa tạng RR 0,55", "APEC: ERCP khẩn không lợi khi không viêm đường mật", "PONCHO: cắt túi mật cùng đợt giảm biến cố 5% so với 17%", "Áp lực ổ bụng > 12 là IAH; > 20 kèm suy tạng mới là hội chứng khoang"],
      q="❓ Ngày 5, sốt 38,5 °C, CRP 220 mg/L, PCT 0,8 ng/mL, hoại tử > 50% chưa có khí: bắt đầu carbapenem ngay? Đáp án trong video 😉",
      tt="Hoại tử tụy có cần kháng sinh dự phòng? 💊 Phần 3: kháng sinh, ăn sớm, ERCP, áp lực ổ bụng", yt="Viêm tụy cấp Phần 3: Kháng sinh, dinh dưỡng, ERCP, cắt túi mật và áp lực ổ bụng",
      tags="viêm tụy cấp, kháng sinh dự phòng, procalcitonin, carbapenem, nuôi ăn đường ruột, PYTHON, APEC, PONCHO, ERCP, cắt túi mật, tăng áp lực ổ bụng, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Hoại tử nhiễm trùng, thể đặc biệt và sau xuất viện", hook="🔪 Hoại tử tụy nhiễm trùng: mổ mở cắt bỏ ngay hay đi từng bậc? PANTER: biến chứng nặng 40% so với 69%.",
      intro="Phần 4 loạt Viêm tụy cấp: từ mổ mở sớm đến từng bậc, hoãn và nội soi; PANTER, TENSION, POINTER; chiến lược step-up; vai trò người làm hồi sức trong lúc chờ; viêm tụy do tăng triglycerid, cường cận giáp, sau ERCP, thai kỳ; những điều đã bỏ; xuất viện, theo dõi lâu dài và ôn tập toàn loạt.",
      pts=["PANTER: step-up giảm biến chứng nặng hoặc tử vong 40% so với 69%; 35% chỉ cần dẫn lưu", "TENSION: nội soi tương đương ngoại khoa, rò tụy 5% so với 32%", "Hoãn can thiệp khoảng 4 tuần, tránh cắt lọc trong 2 tuần đầu", "Tăng triglycerid: insulin tĩnh mạch, thay huyết tương có chọn lọc, giữ TG < 500 mg/dL", "Sau xuất viện: theo dõi đái tháo đường, suy tụy ngoại tiết"],
      q="❓ Ngày 24 vẫn nhiễm khuẩn huyết, ổ hoại tử có vỏ một phần sát thành sau phúc mạc trái: bước tiếp theo là gì? Đáp án trong video 😉",
      tt="Mổ mở hay từng bậc? 🔪 Phần 4: PANTER, step-up, tăng triglycerid, sau xuất viện", yt="Viêm tụy cấp Phần 4: Hoại tử nhiễm trùng, step-up, tăng triglycerid và theo dõi sau xuất viện",
      tags="viêm tụy cấp, hoại tử tụy nhiễm trùng, step-up, PANTER, TENSION, POINTER, dẫn lưu qua da, cắt lọc nội soi, tăng triglycerid, viêm tụy sau ERCP, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Truyền dịch nhiều có tốt hơn?", "WATERFALL: truyền dịch tích cực tăng quá tải 20,5% so với 6,3%, không giảm thể nặng 💧", 2),
     ("Lipase không tăng gấp 3 thì loại trừ được?", "Hơn 32% bệnh nhân viêm tụy không tăng lipase tới 3 lần 🩺", 1),
     ("Hoại tử tụy có cần kháng sinh dự phòng?", "Hoại tử > 50% vẫn không kháng sinh dự phòng – chỉ dùng khi có nhiễm trùng 💊", 3),
     ("Mổ mở hay từng bậc?", "PANTER: từng bậc giảm biến chứng nặng 40% so với 69%; 35% chỉ cần dẫn lưu 🔪", 4)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Viêm tụy cấp (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/vtc-phan-N.png` · phụ đề: `subs/vtc-phan-N.srt`, `subs/vtc-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/viem-tuy-cap-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"vtc-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"vtc-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 VIÊM TỤY CẤP · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `vtc-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'vtc-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Viêm tụy cấp\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 VIÊM TỤY CẤP · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n" +
          (CREDIT1 if i == 1 else "") + f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#ViemTuyCap #AcutePancreatitis #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "vtc.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/vtc.md", sum(len(x) for x in L), "ký tự")
