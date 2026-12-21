# -*- coding: utf-8 -*-
"""Sinh posts/natri.md từ mốc chương thật (projects/natri-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "roi-loan-natri-mau-2026")
def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("ESICM–ESE–ERBP 2014 (ECPG) – chẩn đoán và điều trị hạ natri; Verbalis 2013 – khuyến cáo chuyên gia Mỹ; Society for Endocrinology 2016 – cấp cứu hạ natri; "
       "SALSA 2021; Garrahy 2019, 2020; Seethapathy 2023; MacMillan 2015, 2023; Ayus 2025; See 2024; Mark 2026; Kamel 2026; Pakchotanon 2024; Refardt 2020; SALT 2006; Soupart 2012; HIT 2026; "
       "AHA/ASA 2023 – xuất huyết dưới nhện; AGA 2025 – xơ gan; EAH 2015; Adrogué–Madias 2000; Tomkins 2026; Sterns 2019; Chauhan 2019; Kitisin 2025; Lindner 2007; Funk 2010; Darmon 2014; Bataille 2014; Hardenberg 2024; Van Regenmortel 2018.")
HT_FB = "#HaNatriMau #RoiLoanDienGiai #Hyponatremia #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
HT_TT = "#hanatri #dienghai #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Sinh lý và tiếp cận chẩn đoán hạ natri", hook="🧂 Natri 121 ở người viêm phổi: SIAD chưa? Trước khi kết luận, còn một bước rất hay bị bỏ qua.",
      intro="Phần 1 loạt Rối loạn natri máu (ECPG 2014, Verbalis 2013): trương lực, vasopressin, sự thích nghi của não và mốc 48 giờ, loại trừ hạ natri không nhược trương, lưu đồ áp lực thẩm thấu niệu – natri niệu, tiêu chuẩn SIAD, mất muối do não và các nguyên nhân không được bỏ sót.",
      pts=["Hồi sức ở Áo: 17,7% có hạ natri ngay lúc nhập khoa; 9,8% mắc mới vào ngày 3", "Glucose tăng: cộng 2,4 mmol/L natri cho mỗi 5,5 mmol/L glucose", "Lưu đồ ECPG: ALTT niệu ≤ 100 rồi Na niệu ≤ 30 hay > 30", "Khám thể tích: độ nhạy 0,5–0,8, độ đặc hiệu 0,3–0,5", "Mất muối do não chỉ 3,7% · xuất huyết dưới nhện: không hạn chế dịch"],
      q="❓ Natri 121, ALTT niệu 480, Na niệu 62, đẳng thể tích: cần làm gì trước khi kết luận SIAD? Đáp án trong video 😉",
      tt="Natri thấp vì đâu? 🧂 Phần 1: sinh lý, lưu đồ ALTT niệu – Na niệu, SIAD", yt="Rối loạn natri máu Phần 1: Sinh lý và lưu đồ chẩn đoán hạ natri, SIAD (2026)",
      tags="hạ natri máu, hyponatremia, SIAD, mất muối do não, áp lực thẩm thấu niệu, natri niệu, ECPG 2014, Verbalis, rối loạn điện giải, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Hạ natri có triệu chứng: NaCl 3% và tốc độ điều chỉnh", hook="⚡ Natri 112, đang co giật: truyền gì, bao nhiêu, và được nâng natri nhanh tới đâu?",
      intro="Phần 2 loạt Rối loạn natri máu: triệu chứng quyết định xử trí, bolus NaCl 3% theo ECPG và SfE, thử nghiệm SALSA, giới hạn 10/8 và đích tăng 4–8 mmol/L/ngày, năm yếu tố nguy cơ mất myelin, và dữ liệu 2023–2026 về điều chỉnh quá chậm.",
      pts=["150 mL NaCl 3% trong 20 phút, lặp tới khi natri tăng 5 mmol/L", "SALSA: bolus ít phải hạ lại hơn (41,4% so với 57,1%)", "Giới hạn 10/8 mmol/L, 8 nếu nguy cơ ODS cao", "ODS hiếm: 0,05% (Toronto, 22.858 lượt nhập viện)", "Mark 2026: tử vong/biến cố 90 ngày 24,7% ở nhóm điều chỉnh < 8"],
      q="❓ Cụ bà 45 kg dùng thiazide, Na 112, K 2,9, co giật: liều nào và giới hạn bao nhiêu? Đáp án trong video 😉",
      tt="Natri 112 co giật: truyền gì? ⚡ Phần 2: NaCl 3%, SALSA, giới hạn 10/8, ODS", yt="Rối loạn natri máu Phần 2: Hạ natri có triệu chứng – NaCl 3%, SALSA, tốc độ điều chỉnh",
      tags="hạ natri có triệu chứng, NaCl 3%, muối ưu trương, SALSA, tốc độ điều chỉnh natri, ODS, hủy myelin cầu não, ECPG 2014, Mark 2026, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Điều chỉnh quá đà và hạ natri mạn", hook="🌙 Nửa đêm, nước tiểu 250 mL/giờ, natri tăng vọt: bạn kéo lại thế nào?",
      intro="Phần 3 loạt Rối loạn natri máu: lợi niệu nước và quá đà, hạ lại bằng glucose 5% và desmopressin, ba chiến lược desmopressin, điều trị hạ natri mạn theo thể tích, hạn chế dịch, urea, vaptan, SGLT2, thử nghiệm HIT 2026 và các bối cảnh đặc biệt.",
      pts=["Nước tiểu > 100 mL/giờ: đo natri mỗi 2 giờ", "Vượt giới hạn: glucose 5% 10 mL/kg/1 giờ + desmopressin 2 µg", "Hạn chế dịch thất bại khi (Na + K niệu) > Na máu", "Vaptan: tăng natri nhưng không giảm tử vong, quá đà RR 1,61", "HIT 2026 (n = 2.173): tử vong/tái nhập viện 20,5% so với 21,8%"],
      q="❓ Giờ thứ 10, natri đã tăng 10 mmol/L, nước tiểu 250 mL/giờ: xử trí gì? Đáp án trong video 😉",
      tt="Natri tăng vọt lúc nửa đêm 🌙 Phần 3: desmopressin, urea, vaptan, HIT 2026", yt="Rối loạn natri máu Phần 3: Điều chỉnh quá đà, desmopressin, urea, vaptan, HIT 2026",
      tags="điều chỉnh quá đà natri, desmopressin, lợi niệu nước, SIAD mạn, hạn chế dịch, urea, tolvaptan, vaptan, empagliflozin, HIT 2026, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Tăng natri máu ở người bệnh nặng", hook="🔥 77% ca tăng natri ở hồi sức là do chính khoa hồi sức gây ra. Phòng thế nào?",
      intro="Phần 4 loạt Rối loạn natri máu: dịch tễ và cơ chế tăng natri, đọc nước tiểu, tính thiếu nước tự do, chọn dịch, tốc độ hạ natri và bằng chứng mới, phòng tăng natri mắc phải trong hồi sức, kèm ôn tập toàn loạt.",
      pts=["Funk 2010: tử vong bệnh viện 57,8% khi tăng natri nặng", "Thiếu nước = TBW × cân nặng × (Na − 140)/140, cộng nước mất tiếp", "NaCl 0,9% (154 mmol/L) không dùng để hạ natri", "Hạ nhanh trong 24 giờ đầu: OR tử vong 0,48 (Kitisin 2025)", "Pha thuốc trong glucose 5%: Na > 150 giảm từ 20% xuống 6,6%"],
      q="❓ Chấn thương sọ não 70 kg, Na 158, nước tiểu 2 L/ngày: thiếu bao nhiêu nước? Đáp án trong video 😉",
      tt="77% tăng natri sinh ra trong ICU 🔥 Phần 4: thiếu nước, chọn dịch, tốc độ, phòng ngừa", yt="Rối loạn natri máu Phần 4: Tăng natri ở người bệnh nặng – thiếu nước, chọn dịch, tốc độ",
      tags="tăng natri máu, hypernatremia, thiếu nước tự do, đái tháo nhạt, AVP-D, glucose 5%, tốc độ hạ natri, tăng natri mắc phải ICU, Hardenberg, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Natri 112, đang co giật: truyền gì?", "Natri 112, co giật: 150 mL NaCl 3% trong 20 phút, lặp tới +5 ⚡", 2),
     ("Nâng natri bao nhiêu là quá nhanh?", "Nghiện rượu, hạ kali, natri 110: chỉ được tăng 8 mmol/L/24 giờ ⚠️", 2),
     ("Natri tăng vọt lúc nửa đêm", "Natri vượt giới hạn: glucose 5% 10 mL/kg + desmopressin 2 µg 🌙", 3),
     ("Natri 158: truyền NaCl 0,9% có hạ được?", "Natri 158: đừng truyền NaCl 0,9%! Pha thuốc bằng glucose 5% giảm tăng natri 3 lần 🔥", 4)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Rối loạn natri máu (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/natri-phan-N.png` · phụ đề: `subs/natri-phan-N.srt`, `subs/natri-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/roi-loan-natri-mau-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"natri-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"natri-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 RỐI LOẠN NATRI MÁU · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `natri-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'natri-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Rối loạn natri máu\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 RỐI LOẠN NATRI MÁU · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n"
          f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#HaNatriMau #RoiLoanDienGiai #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "natri.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/natri.md", sum(len(x) for x in L), "ký tự")
