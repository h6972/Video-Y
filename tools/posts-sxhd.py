# -*- coding: utf-8 -*-
"""Sinh posts/sxhd.md từ mốc chương thật (projects/sxhd-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "soc-sot-xuat-huyet-dengue-2026")
def dur(p):
    p = p.replace("sxhd-", "SXHD-")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("Bộ Y tế, Quyết định 3848/QĐ-BYT ngày 08/12/2026; PAHO 2026 (hướng dẫn Dengue tại hồi sức, GRADE); WHO 2025; nghiên cứu người lớn TP.HCM: Pham 2025, Vu 2026, McBride 2022, 2024; "
       "Ngo 2001 (Clin Infect Dis), Wills 2005 (N Engl J Med), Lye 2017 (Lancet), See 2013, Salahuddin 2025, Whitehorn 2016.")
CREDIT = {1: "🖼️ Ảnh: ban đỏ kèm chấm xuất huyết – Emy Abi Thomas, Mary John, Bimal Kanish · CC BY 3.0; ban hồi phục – Ranjan Premaratna · CC BY-SA 4.0; đổ đầy mao mạch – Thailand2021 · CC BY-SA 4.0; máy đo oxy – Stefan Bellini · CC0 (Wikimedia Commons).\n",
          2: "",
          3: "🎞️ Video siêu âm phổi: Gargani L · CC BY 2.0; ảnh siêu âm dịch ổ bụng: Samir · CC BY 3.0 (Wikimedia Commons).\n",
          4: ""}
HT_FB = "#SotXuatHuyet #Dengue #SocDengue #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
HT_TT = "#sotxuathuyet #dengue #hoisuc #icu #ykhoa #bacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Nhận ra sốc khi vừa hết sốt", hook="🌡️ Sốt xuất huyết ngày 5, vừa hết sốt, huyết áp 110/92. Người bệnh xin về. Có nên cho về?",
      intro="Phần 1 loạt Sốc sốt xuất huyết Dengue người lớn (Bộ Y tế QĐ 3848/2026, PAHO 2026, WHO 2025): ba giai đoạn bệnh, vì sao hiệu áp hẹp trước khi tụt huyết áp, sáu dấu hiệu tại giường, cách đo đổ đầy mao mạch và chỉ số tưới máu ngoại biên, đọc hematocrit và phân biệt với sốc nhiễm khuẩn.",
      pts=["Người lớn vào sốc ngày 5 nhiều nhất: 55,4% (112 ca tại TP.HCM)", "Hiệu áp ≤ 20 mmHg kèm chi lạnh là sốc, dù huyết áp tâm thu còn 110", "Đổ đầy mao mạch > 3 giây hoặc PI < 0,7: còn sốc", "Hematocrit giảm có ba nghĩa, xử trí khác hẳn nhau", "Người cao tuổi, dùng chẹn beta, bệnh thận mạn: sốc bị che"],
      q="❓ Nữ 26 tuổi, ngày 5, hết sốt từ sáng, huyết áp 100/85, tay lạnh, đổ đầy mao mạch 4 giây, hematocrit 50%: đã sốc chưa? Đáp án trong video 😉",
      tt="Hết sốt chưa hết nguy hiểm 🌡️ Phần 1: nhận ra sốc Dengue khi huyết áp còn đẹp", yt="Sốc Dengue người lớn Phần 1: Nhận ra sốc khi vừa hết sốt (QĐ 3848/2026)",
      tags="sốt xuất huyết, sốc Dengue, sốc sốt xuất huyết, dengue shock syndrome, hiệu áp, huyết áp kẹt, hematocrit, đổ đầy mao mạch, QĐ 3848, Bộ Y tế 2026, hồi sức, cấp cứu, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Truyền dịch theo hematocrit", hook="💧 Sốc Dengue: truyền ít thì sốc kéo dài, truyền nhiều thì phù phổi. Ai chỉ đường? Hematocrit.",
      intro="Phần 2 loạt Sốc sốt xuất huyết Dengue người lớn: điểm mới của QĐ 3848/2026 so với 2023, tính cân nặng để truyền dịch, 60 phút đầu, bậc thang tinh thể, khi nào chuyển cao phân tử, sốc nặng mạch và huyết áp bằng 0, albumin, và chỗ còn khác giữa Bộ Y tế, PAHO, WHO.",
      pts=["Giờ đầu: tinh thể 15 ml/kg/giờ, đánh giá lại đúng một giờ", "BMI ≥ 25: tính dịch theo cân nặng hiệu chỉnh", "Hematocrit giảm > 20% mà còn sốc: nghĩ chảy máu; tăng, đứng hoặc giảm ít: cao phân tử", "Mạch, huyết áp bằng 0: 15 ml/kg trong 15 phút rồi đánh giá lại ngay", "Các thử nghiệm so dịch đều ở trẻ em, chưa có thử nghiệm ngẫu nhiên ở người lớn sốc"],
      q="❓ Đã ra sốc 9 giờ, giờ thứ 11 tay lại lạnh, hiệu áp 16, hematocrit 42% lên 48%, đã nhận 72 ml/kg: lợi tiểu, truyền máu hay cao phân tử? Đáp án trong video 😉",
      tt="Truyền bao nhiêu trong sốc Dengue? 💧 Phần 2: hematocrit chỉ đường", yt="Sốc Dengue người lớn Phần 2: Truyền dịch theo hematocrit, tinh thể hay cao phân tử?",
      tags="sốc Dengue, truyền dịch, Ringer lactat, cao phân tử, dextran, albumin, hematocrit, sốt xuất huyết người lớn, QĐ 3848, PAHO 2026, WHO 2025, tái sốc, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Khi dịch không đủ: chảy máu, quá tải, vận mạch", hook="🛑 Đã hai lần cao phân tử mà vẫn sốc. Treo thêm một chai nữa, hay dừng lại?",
      intro="Phần 3 loạt Sốc sốt xuất huyết Dengue người lớn: điểm dừng 35–40 ml/kg và bốn câu hỏi, siêu âm tại giường, đáp ứng bù dịch, noradrenalin và cách cài bơm tiêm, chảy máu ẩn, chế phẩm máu, tiểu cầu dự phòng, quá tải theo ngày bệnh, và năm nguyên nhân khiến huyết áp kẹt lại.",
      pts=["Sau hai lần cao phân tử: hỏi chảy máu, ABCD, tim, đáp ứng dịch", "Noradrenalin đầu tay 0,05–2 µg/kg/phút, kèm bảng ml/giờ", "Tiểu cầu dự phòng (Lye 2017): chảy máu 21% so với 26%, không khác; biến cố 13 so với 2 ca", "Cùng phù, ngày 5 và ngày 7 xử trí ngược nhau", "Chi ấm, mạch chậm rõ, tiểu nhiều: ngưng dịch dù hiệu áp còn hẹp"],
      q="❓ Nam 64 tuổi suy tim, đã truyền 3.500 ml, huyết áp 92/70, mạch 84, SpO₂ 88%, hematocrit 46% xuống 33%, phân đen: làm gì trước? Đáp án trong video 😉",
      tt="Hai lần cao phân tử vẫn sốc: dừng lại 🛑 Phần 3: chảy máu, quá tải, vận mạch", yt="Sốc Dengue người lớn Phần 3: Khi dịch không đủ – chảy máu, quá tải, vận mạch",
      tags="sốc Dengue, noradrenalin, vận mạch, quá tải dịch, phù phổi, truyền tiểu cầu, truyền máu, xuất huyết tiêu hoá, siêu âm phổi, đáp ứng bù dịch, sốt xuất huyết người lớn, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Suy tạng và cơ địa đặc biệt", hook="⚠️ Qua được cơn sốc chưa phải đã xong: 9 trong 11 ca tử vong ở người lớn Dengue nặng tại một bệnh viện TP.HCM xảy ra vào ngày nằm viện 18–25.",
      intro="Phần 4 loạt Sốc sốt xuất huyết Dengue người lớn: tổn thương gan và N-acetylcystein, thận, tim, chuyển hoá, tăng viêm nặng và thực bào máu, corticoid cho ai, nhiễm khuẩn kèm theo và điểm DDIS, người cao tuổi, suy tim, bệnh thận mạn, béo phì, thai phụ, đái tháo đường, tiêu chuẩn xuất viện.",
      pts=["Gan là tạng bị nhiều nhất: 22% người lớn Dengue nặng", "Men gan ≥ 400 U/L: tránh Ringer lactat và paracetamol", "Ferritin cao đơn độc chưa phải thực bào máu, cần đủ tiêu chuẩn", "DDIS ≥ 4 điểm: đặc hiệu 94,4% với nhiễm khuẩn kèm theo", "Xuất viện khi đủ cả sáu điều"],
      q="❓ Nam 45 tuổi, đã ra sốc ngày 5; ngày 8 sốt lại 39°C, huyết áp 88/40, chi ấm, bạch cầu 12 G/L, hematocrit 36%: tái sốc Dengue hay bệnh khác? Đáp án trong video 😉",
      tt="Qua sốc Dengue chưa phải đã xong ⚠️ Phần 4: suy tạng, thực bào máu, nhiễm khuẩn", yt="Sốc Dengue người lớn Phần 4: Suy tạng, thực bào máu, nhiễm khuẩn và cơ địa đặc biệt",
      tags="sốc Dengue, tổn thương gan Dengue, N-acetylcystein, thực bào máu, HLH, corticoid, nhiễm khuẩn kèm theo, DDIS, thai phụ sốt xuất huyết, suy tim, bệnh thận mạn, xuất viện, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Huyết áp 110/92: bình thường?", "110 trừ 92 còn 18. Sốt xuất huyết ngày 5, tay lạnh: đó là sốc 🌡️", 1),
     ("Hematocrit giảm rồi, mừng chưa?", "Hematocrit giảm có 3 nghĩa: đủ dịch, chảy máu, hoặc quá tải 🩸", 1),
     ("Tiểu cầu 15 G/L có cần truyền?", "372 người lớn đã trả lời: truyền tiểu cầu dự phòng không giảm chảy máu 📊", 3),
     ("Khi nào phải dừng truyền dịch?", "Hiệu áp hẹp nhưng chi ấm, mạch chậm, tiểu nhiều: dừng dịch 💧", 3)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Sốc sốt xuất huyết Dengue người lớn (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/sxhd-phan-N.png` · phụ đề: `subs/sxhd-phan-N.srt`, `subs/sxhd-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/soc-sot-xuat-huyet-dengue-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"sxhd-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"sxhd-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 SỐC DENGUE NGƯỜI LỚN · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `sxhd-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'sxhd-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Sốc sốt xuất huyết Dengue người lớn\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 SỐC DENGUE NGƯỜI LỚN · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n" +
          CREDIT[i] + f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#SotXuatHuyet #Dengue #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "sxhd.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/sxhd.md", sum(len(x) for x in L), "ký tự")
