# -*- coding: utf-8 -*-
"""Sinh posts/hrs.md từ mốc chương thật (projects/hrs-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "hoi-chung-gan-than-2026")
def dur(p):
    p = p.replace("hrs-", "HCGT-")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("Đồng thuận ADQI–ICA 2024 (J Hepatol); KASL 2026 (cổ trướng và biến chứng); AGA 2022, 2024; AASLD 2021; EASL 2018, 2023; ICA 2015; NEJM 2023 (tổng quan suy thận cấp ở xơ gan); "
       "CONFIRM 2021, ATTIRE 2021, Sort 1999 (N Engl J Med); Cavallin 2015, 2016, Arora 2020, Huelin 2019 (Hepatology); Allegretti 2018 (CJASN).")
CREDIT = {1: "🖼️ Ảnh: CT xơ gan có cổ trướng – James Heilman, MD · CC BY-SA 4.0 · Wikimedia Commons; trụ niệu – Mohsenin V. · CC BY 4.0 · Wikimedia Commons.\n",
          2: "🎞️ Video siêu âm phổi: Gargani L · CC BY 2.0 · Wikimedia Commons.\n",
          3: "🖼️ Ảnh: dịch cổ trướng – BozmanDima · CC BY-SA 4.0 · Wikimedia Commons.\n"}
HT_FB = "#HoiChungGanThan #HepatorenalSyndrome #XoGan #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
HT_TT = "#hoichungganthan #xogan #hoisuc #icu #ykhoa #bacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Có phải hội chứng gan thận?", hook="🩺 Xơ gan cổ trướng, creatinin tăng dần: hội chứng gan thận chỉ chiếm 15–20%. Vậy làm sao để không gán nhầm mà cũng không bỏ sót?",
      intro="Phần 1 loạt Hội chứng gan thận (đồng thuận ADQI–ICA 2024, KASL 2026, NEJM 2023): định nghĩa mới, lịch sử tiêu chuẩn 1996–2024, cơ chế, yếu tố thúc đẩy, bẫy creatinin, quy trình từ giờ 0 đến giờ 24 và phân biệt với giảm thể tích, hoại tử ống thận.",
      pts=["Khoảng một nửa suy thận cấp ở người xơ gan là do giảm thể tích", "Mốc đánh giá sau bù dịch: 24 giờ, không còn bắt buộc 48 giờ albumin", "Phải có cổ trướng; bệnh thận sẵn có không còn tự động loại trừ", "Mức lọc ước tính có thể cao hơn thật 10–20 mL/phút", "NGAL niệu ngày 3 (trung vị): 63 – 114 – 674 μg/g"],
      q="❓ Xơ gan cổ trướng, viêm phúc mạc tự phát, không sốc, đã kháng sinh và albumin; giờ 24 creatinin 2,1 → 2,2, cặn sạch, siêu âm thận bình thường: truyền thêm một ngày albumin hay chẩn đoán ngay? Đáp án trong video 😉",
      tt="Creatinin tăng ở người xơ gan: đa số không phải hội chứng gan thận 🩺 Phần 1: chẩn đoán ở giờ 24", yt="Hội chứng gan thận Phần 1: Chẩn đoán HRS-AKI theo ADQI–ICA 2024, mốc 24 giờ",
      tags="hội chứng gan thận, hepatorenal syndrome, HRS-AKI, xơ gan, cổ trướng, suy thận cấp, ADQI ICA 2024, KASL 2026, NGAL, hoại tử ống thận, creatinin, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Albumin, terlipressin, noradrenalin", hook="💊 Thuốc cứu được quả thận cũng có thể làm ngập lá phổi: tử vong do hô hấp 11% so với 2% trong CONFIRM.",
      intro="Phần 2 loạt Hội chứng gan thận: chọn dịch theo nguyên nhân, thử nghiệm ATTIRE và CONFIRM, vì sao terlipressin gây phù phổi, bảng kiểm trước khi dùng, truyền liên tục so với tiêm, chỉnh liều từng ngày, khi nào ngừng, noradrenalin và midodrin + octreotid.",
      pts=["ATTIRE: truyền albumin để nâng albumin máu không có lợi, quá tải nhiều hơn (23 so với 8 biến cố)", "CONFIRM: đảo ngược 32% so với 17%, tử vong ngày 90 không giảm", "SpO₂ < 90%, đang thiếu máu cục bộ, quá tải: không khởi terlipressin", "Truyền liên tục ít biến cố hơn tiêm: 35% so với 62%", "Biết trước khi nào ngừng: đạt đích, biến cố, 48 giờ không đáp ứng ở liều tối đa, ngày 14"],
      q="❓ ACLF độ 3, đã 3 ngày albumin, SpO₂ 88%, huyết áp trung bình 58 mmHg: làm gì trước? Đáp án trong video 😉",
      tt="Terlipressin cứu thận nhưng có thể hại phổi 💊 Phần 2: đúng người, đúng liều, biết khi nào dừng", yt="Hội chứng gan thận Phần 2: Albumin, terlipressin, noradrenalin – đúng người, đúng liều",
      tags="hội chứng gan thận, terlipressin, noradrenalin, albumin, CONFIRM, ATTIRE, midodrin, octreotid, phù phổi, ACLF, HRS-AKI, xơ gan, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Lọc máu, ghép gan và phòng ngừa", hook="❓ Lọc máu để đi tới đâu? Khi không có đường ghép gan, chỉ 15% còn sống sau 6 tháng.",
      intro="Phần 3 loạt Hội chứng gan thận: chỉ định lọc máu theo lâm sàng, quan điểm khác nhau của các hội khi không ghép gan, thử lọc máu có thời hạn, ghép gan và ghép gan – thận, TIPS, albumin trong viêm phúc mạc tự phát, chọc tháo lượng lớn, theo dõi sau xuất viện và những điều còn tranh cãi.",
      pts=["Không lọc máu chỉ vì con số creatinin", "Gọi trung tâm ghép gan ngay ngày chẩn đoán", "Viêm phúc mạc tự phát có albumin: suy thận 10% so với 33%, tử vong 3 tháng 22% so với 41%", "Chọc tháo > 5 L: bù albumin 6–8 g cho mỗi lít đã rút", "Năm sai lầm thường gặp và bốn điều còn tranh cãi"],
      q="❓ Viêm phúc mạc tự phát, 60 kg, bilirubin 5 mg/dL, creatinin 1,0: albumin bao nhiêu, vào ngày nào? Đáp án trong video 😉",
      tt="Lọc máu ở người xơ gan: để đi tới đâu? 🩸 Phần 3: lọc máu, ghép gan, phòng ngừa", yt="Hội chứng gan thận Phần 3: Lọc máu, ghép gan, phòng ngừa và những điều còn tranh cãi",
      tags="hội chứng gan thận, lọc máu, CRRT, ghép gan, ghép gan thận, TIPS, viêm phúc mạc nhiễm khuẩn tự phát, albumin, chọc tháo cổ trướng, chăm sóc giảm nhẹ, xơ gan, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Albumin 2 ngày cho mọi creatinin tăng?", "Xơ gan, creatinin tăng: không cần chờ đủ 2 ngày albumin mới chẩn đoán. Mốc mới là 24 giờ ⏱️", 1),
     ("Terlipressin: 3 thứ phải xem trước khi dùng", "SpO₂, thể tích, thiếu máu cục bộ: ba thứ phải xem trước khi dùng terlipressin 🫁", 2),
     ("Cứu được thận, có cứu được mạng?", "CONFIRM: đảo ngược 32% so với 17%, nhưng tử vong ngày 90 không giảm 📊", 2),
     ("Albumin cứu thận trong bệnh này", "Thêm albumin vào kháng sinh: suy thận 10% so với 33%, tử vong 22% so với 41% 💧", 3)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Hội chứng gan thận (3 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/hrs-phan-N.png` · phụ đề: `subs/hrs-phan-N.srt`, `subs/hrs-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/hoi-chung-gan-than-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"hrs-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"hrs-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/3: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/3: [LINK_PHAN_{i+1}]\n" if i < 3 else "")
    L += [f"## Phần {i}/3 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 HỘI CHỨNG GAN THẬN · PHẦN {i}/3: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (3 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/3 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `hrs-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'hrs-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 3 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Hội chứng gan thận\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 3 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/3 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 HỘI CHỨNG GAN THẬN · PHẦN {i}/3: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (3 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n" +
          CREDIT[i] + f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#HoiChungGanThan #HepatorenalSyndrome #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "hrs.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/hrs.md", sum(len(x) for x in L), "ký tự")
