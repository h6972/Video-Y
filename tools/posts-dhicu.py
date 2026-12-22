# -*- coding: utf-8 -*-
"""Sinh posts/duong-huyet-icu.md từ mốc chương thật (projects/dhicu-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "duong-huyet-icu-2026")
def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("SCCM 2024 – kiểm soát đường huyết ở người bệnh nặng; ADA Standards of Care 2026 – chăm sóc nội viện; SCCM 2012; JBDS-IP (2022–2023); ESPEN 2023; SSC 2026; ACP 2011; "
       "Van den Berghe 2001, 2006; VISEP 2008; Glucontrol 2009; NICE-SUGAR 2009, 2012; Wiener 2008; Griesdale 2009; Yatabe 2017; EPaNIC 2011; CONTROLING 2021; LUCID 2022; TGC-fast (Gunst 2023); HALF-PINT 2017; "
       "Marik – Bellomo 2013; Krinsley 2013; Egi 2008, 2016; Roberts 2015; Inoue 2013; Goldberg 2004; Van den Berghe 2024.")
HT_FB = "#DuongHuyet #KiemSoatDuongHuyet #Insulin #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
HT_TT = "#duonghuyet #insulin #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Tăng đường huyết do stress và ba miền", hook="🩸 Glucose 13,2 ở người sốc nhiễm khuẩn không có tiền sử đái tháo đường: đáp ứng thích nghi hay đang gây hại?",
      intro="Phần 1 loạt Kiểm soát đường huyết ở người bệnh nặng (seri Rối loạn đường huyết cấp, chuyên đề 3): cơ chế tăng đường huyết do stress, hai quan điểm thích nghi và gây hại, vai trò HbA1c và chỉ số tăng đường huyết do stress, ba miền tăng – hạ – dao động, và vì sao người đái tháo đường dung nạp khác.",
      pts=["Cortisol tăng tới khoảng mười lần khi stress nặng (Marik và Bellomo 2013)", "ADA: làm HbA1c cho mọi người ĐTĐ và mọi người glucose > 7,8 lúc nhập viện", "Hạ đường huyết vừa: HR tử vong 1,41; hạ nặng: HR 2,10 (NICE-SUGAR 2012)", "HbA1c ≥ 8,0%: OR tử vong 23,4 khi hạ nặng < 2,2 (Egi 2016)", "Người không ĐTĐ chịu tác hại của tăng đường huyết rõ hơn"],
      q="❓ Sốc nhiễm khuẩn, glucose 13,2 rồi 12,8, HbA1c 5,6%: nhận định và xử trí thế nào? Đáp án trong video 😉",
      tt="Glucose 13 ở người sốc có hại? 🩸 Phần 1: stress, HbA1c, ba miền", yt="Kiểm soát đường huyết ICU Phần 1: Tăng đường huyết do stress, HbA1c và ba miền (2026)",
      tags="tăng đường huyết do stress, kiểm soát đường huyết, người bệnh nặng, HbA1c, stress hyperglycemia ratio, hạ đường huyết, dao động đường huyết, SCCM 2024, ADA 2026, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Hai mươi năm thử nghiệm: từ Leuven đến TGC-fast", hook="📉 Năm 2001, giữ glucose 4,4–6,1 giảm tử vong. Năm 2009, cùng mục tiêu đó lại tăng tử vong. Vì sao?",
      intro="Phần 2 loạt Kiểm soát đường huyết ở người bệnh nặng: Leuven I và II, VISEP, Glucontrol, NICE-SUGAR, các phân tích gộp, EPaNIC, TGC-fast, CONTROLING và LUCID, cùng bốn lý do khiến các thử nghiệm trái ngược nhau.",
      pts=["Leuven I 2001: tử vong ICU 4,6% so với 8,0%", "NICE-SUGAR 2009: tử vong 90 ngày 27,5% so với 24,9%, hạ ĐH nặng 6,8% so với 0,5%", "Gộp RCT: hạ ĐH nặng RR 3,75, tử vong RR 0,91 (KTC 0,80–1,02)", "TGC-fast 2023 (9 230 người bệnh): tử vong 10,5% so với 10,1%", "CONTROLING, LUCID: mục tiêu cá thể hoá chưa giảm tử vong"],
      q="❓ Đồng nghiệp đề xuất quay lại 4,4–6,1 vì Leuven I: phản biện thế nào? Đáp án trong video 😉",
      tt="4,4–6,1 là sai lầm? 📉 Phần 2: Leuven, NICE-SUGAR, TGC-fast", yt="Kiểm soát đường huyết ICU Phần 2: Leuven, NICE-SUGAR, TGC-fast – 20 năm thử nghiệm",
      tags="kiểm soát đường huyết chặt, Leuven, NICE-SUGAR, TGC-fast, VISEP, Glucontrol, EPaNIC, CONTROLING, LUCID, phân tích gộp, insulin tích cực, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Ngưỡng, mục tiêu và đo đường huyết", hook="🩸 Máy đầu ngón báo 3,6 ở người đang sốc và truyền insulin. Tin hay không tin?",
      intro="Phần 3 loạt Kiểm soát đường huyết ở người bệnh nặng: khuyến cáo SCCM 2024 và các hội, bản đồ dải glucose, các nhóm đặc biệt, thứ bậc mẫu máu, sai số máy cầm tay, tần suất đo, CGM và ba chỉ số chất lượng.",
      pts=["Bắt đầu insulin khi ≥ 10 mmol/L hai lần, mục tiêu thực hành 7,8–10,0", "SCCM 2024: không nhắm 4,4–7,7 mmol/L", "Máy cầm tay máu mao mạch: OR sai số ở vùng thấp 1,84 (Inoue 2013)", "Sốc, vận mạch, phù: ưu tiên máu động mạch hoặc tĩnh mạch", "Trễ đo trung vị 21,8 phút khi xảy ra hạ ĐH (SCCM 2012, hồi cứu)"],
      q="❓ Sốc, phù, insulin 3 đv/giờ, đầu ngón 3,6: xử trí gì trước? Đáp án trong video 😉",
      tt="Máy báo 3,6 tin được không? 🩸 Phần 3: ngưỡng, mục tiêu, mẫu máu", yt="Kiểm soát đường huyết ICU Phần 3: Ngưỡng 10, mục tiêu 7,8–10, mẫu máu và tần suất đo",
      tags="mục tiêu đường huyết, ngưỡng bắt đầu insulin, SCCM 2024, ADA 2026, glucose mao mạch, khí máu động mạch, sai số máy đo đường huyết, CGM, tần suất đo, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Insulin tại giường: pha, phác đồ, chuyển tiếp", hook="💉 Ngừng truyền insulin mà chưa tiêm nền: chỉ vài giờ sau đường huyết đã vọt lại. Làm sao tránh?",
      intro="Phần 4 loạt Kiểm soát đường huyết ở người bệnh nặng: lưu đồ sáu bước, năm tiêu chí phác đồ của SCCM 2024, pha insulin 1 đv/mL, phác đồ Yale và VRIII, xử trí hạ đường huyết, ngừng nuôi ăn, corticoid, chuyển sang tiêm dưới da, kèm bảy sai lầm và ôn tập toàn loạt.",
      pts=["Pha 50 đv insulin regular + NaCl 0,9% đủ 50 mL = 1 đv/mL", "Phác đồ đạt chuẩn: hai biến đầu vào, hai biến đầu ra (SCCM 2024)", "< 3,9 khi truyền: ngừng insulin, glucose TM, đo lại sau 15 phút", "Ngừng nuôi ăn: truyền glucose 5% cùng tốc độ dịch đã ngừng", "Chuyển tiếp: tiêm nền 2 giờ trước khi ngừng truyền (ADA)"],
      q="❓ 70 kg, insulin truyền ổn định 2 đv/giờ, đã ăn được: liều nền dưới da bao nhiêu? Đáp án trong video 😉",
      tt="Pha insulin tại giường 💉 Phần 4: 1 đv/mL, Yale, VRIII, chuyển tiếp", yt="Kiểm soát đường huyết ICU Phần 4: Pha insulin, phác đồ Yale, VRIII và chuyển tiếp",
      tags="truyền insulin, pha insulin bơm tiêm điện, phác đồ Yale, VRIII, chuyển tiếp insulin dưới da, insulin nền, hạ đường huyết, ngừng nuôi ăn, corticoid, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Đường huyết 12: bắt đầu insulin chưa?", "Đường huyết 12 ở hồi sức: bắt đầu khi ≥ 10 hai lần, đích 7,8–10, không nhắm 4,4–7,7 🎯", 3),
     ("Kéo đường huyết về bình thường có cứu người bệnh?", "NICE-SUGAR: kiểm soát chặt tử vong 27,5% so với 24,9% 📉", 2),
     ("Máy đầu ngón có nói dối khi người bệnh sốc?", "Sốc, đầu ngón báo 3,6: ngừng insulin, cho glucose, kiểm lại bằng máu động mạch 🩸", 3),
     ("Ngừng nuôi ăn mà quên insulin", "Ngừng nuôi ăn mà insulin vẫn chạy: truyền glucose 5% cùng tốc độ dịch đã ngừng 💉", 4)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Kiểm soát đường huyết ở người bệnh nặng (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/dhicu-phan-N.png` · phụ đề: `subs/dhicu-phan-N.srt`, `subs/dhicu-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/duong-huyet-icu-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"dhicu-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"dhicu-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 KIỂM SOÁT ĐƯỜNG HUYẾT Ở NGƯỜI BỆNH NẶNG · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `dhicu-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'dhicu-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Kiểm soát đường huyết ở người bệnh nặng\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 KIỂM SOÁT ĐƯỜNG HUYẾT Ở NGƯỜI BỆNH NẶNG · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n"
          f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#DuongHuyet #Insulin #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "duong-huyet-icu.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/duong-huyet-icu.md", sum(len(x) for x in L), "ký tự")
