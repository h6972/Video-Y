# -*- coding: utf-8 -*-
"""Sinh posts/cholin.md từ mốc chương thật (projects/cholin-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "ngo-doc-uc-che-cholinesterase-2026")
def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("AHA 2025 – Part 10: Adult and Pediatric Special Circumstances of Resuscitation; AHA 2023 Focused Update (ngộ độc); Bộ Y tế 2015 – Hướng dẫn chẩn đoán và xử trí ngộ độc; "
       "Eddleston 2004 (Crit Care); Eddleston, Lancet 2008; Goldfrank's Toxicologic Emergencies 11e (2019); Irwin and Rippe's Intensive Care Medicine 9e (2024); "
       "Abedin 2012; Eddleston 2009; Pawar 2006; Eddleston 2005; Eddleston 2008 (than hoạt đa liều); Jayawardane 2008; Cochrane 2011; umbrella review WestJEM 2026; Hulse 2019.")
HT_FB = "#NgoDocPhosphoHuuCo #Carbamate #Atropine #ChongDoc #HoiSucCapCuu #ICU #YKhoa #ThuVienYKhoaOnline"
HT_TT = "#ngodoc #thuoctrusau #atropine #hoisuc #icu #ykhoa #bacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Cơ chế và nhận diện", hook="☠️ Cùng một nhóm độc tính, nhưng dimethoate gây tử vong gần gấp ba chlorpyrifos. Vì sao?",
      intro="Phần 1 loạt Ngộ độc thuốc ức chế cholinesterase (AHA 2025, Goldfrank 11e, Eddleston, Bộ Y tế 2015): ức chế, tái hoạt hoá và lão hoá men, khác biệt phospho hữu cơ và carbamate, thụ thể và đích điều trị, ba cơ chế suy hô hấp, ba thời điểm nguy hiểm, vai trò và giới hạn của xét nghiệm men.",
      pts=["Tử vong theo hoạt chất: chlorpyrifos 8%, fenthion 16,2%, dimethoate 23,1%", "Lão hoá men: dimethyl ~3,7 giờ, diethyl ~31 giờ; carbamate không lão hoá", "Muscarinic → atropine; khớp nối thần kinh cơ → oxime, thở máy; não → benzodiazepine", "Dimethoate: 58% ca tử vong do sốc 12–48 giờ", "Men cholinesterase là dấu ấn phơi nhiễm: không chờ kết quả, không dùng để cho xuất viện"],
      q="❓ Đồng tử 1 mm, giật bó cơ, nhưng mạch 122 và huyết áp 160/95: có loại trừ ngộ độc phospho hữu cơ không? Đáp án trong video 😉",
      tt="Mạch nhanh có loại trừ ngộ độc thuốc trừ sâu? ☠️ Phần 1: cơ chế, lão hoá men, ba thời điểm", yt="Ngộ độc phospho hữu cơ, carbamate Phần 1: Cơ chế, lão hoá men và nhận diện (2026)",
      tags="ngộ độc phospho hữu cơ, ngộ độc carbamate, organophosphate poisoning, cholinesterase, lão hoá men, aging, dimethoate, chlorpyrifos, hội chứng cholinergic, chống độc, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Atropine: nhân đôi liều tới đích tim phổi", hook="💉 Tiêm nhắc atropine: 152 phút mới atropin hoá. Nhân đôi liều: 24 phút.",
      intro="Phần 2 loạt Ngộ độc thuốc ức chế cholinesterase: khuyến cáo AHA 2025, RCT Abedin 2012, so sánh phác đồ Bộ Y tế 2015 với phác đồ nhân đôi, năm đích atropin hoá, bảng nhân đôi liều, truyền duy trì, nhận biết và xử trí ngộ độc atropine, các bẫy thực hành.",
      pts=["AHA 2025: atropine ngay, mức 1, chứng cứ A", "1–2 mg (hôn mê 1,8–3 mg; trẻ em 0,02 mg/kg), nhân đôi mỗi 5 phút", "Đích: phổi trong, mạch > 80, huyết áp tâm thu > 80 – không nhắm mạch 120–140", "Duy trì 10–20% tổng liều nạp mỗi giờ (AHA tối đa 2 mg/giờ)", "Ngộ độc atropine: lú lẫn, sốt, mất nhu động ruột → ngừng 30 phút, khởi lại 70–80%"],
      q="❓ Đã tiêm 2 → 4 → 8 mg, phổi còn ran rít lan toả, mạch 88: liều tiếp theo là bao nhiêu? Đáp án trong video 😉",
      tt="Atropine tiêm nhắc hay nhân đôi? 💉 Phần 2: năm đích, bảng liều, ngộ độc atropine", yt="Ngộ độc phospho hữu cơ Phần 2: Atropine nhân đôi liều – đích tim phổi, liều truyền, bẫy",
      tags="atropine, ngộ độc phospho hữu cơ, nhân đôi liều, atropin hoá, Eddleston, Abedin 2012, AHA 2025, Bộ Y tế 2015, ngộ độc atropine, chống độc, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Oxime, đường thở và những gì không nên làm", hook="⚖️ Pralidoxime: thử nghiệm Sri Lanka nghiêng về có hại, thử nghiệm Ấn Độ giảm tử vong. Tin ai?",
      intro="Phần 3 loạt Ngộ độc thuốc ức chế cholinesterase: hai RCT pralidoxime trái chiều và lý do, khuyến cáo AHA 2025, Cochrane, umbrella review 2026, liều pralidoxime theo từng nguồn, khi nào oxime có lý nhất, đặt nội khí quản và chọn thuốc giãn cơ, khử độc tiêu hoá, điều trị bổ trợ.",
      pts=["Eddleston 2009: aHR tử vong 1,69 (0,88–3,26); Pawar 2006: 1% so với 8%", "AHA 2025: pralidoxime hợp lý (2a, A); không trì hoãn khi chưa rõ chất", "Goldfrank: 30 mg/kg (tối đa 2 g) trong 15–30 phút, 8–10 mg/kg/giờ; không tiêm nhanh", "Không succinylcholine, mivacurium (3: No Benefit) – dùng rocuronium", "Than hoạt đa liều không giảm tử vong; magnesi, huyết tương, lipid: không thường quy"],
      q="❓ Ngộ độc dimethoate tới viện sau 10 giờ: có nên dùng pralidoxime, và nói gì với gia đình? Đáp án trong video 😉",
      tt="Pralidoxime có cứu được không? ⚖️ Phần 3: oxime, đường thở, điều trị bổ trợ", yt="Ngộ độc phospho hữu cơ Phần 3: Pralidoxime, đường thở, khử độc và điều trị bổ trợ",
      tags="pralidoxime, oxime, ngộ độc phospho hữu cơ, Eddleston 2009, Pawar 2006, succinylcholine, rocuronium, than hoạt đa liều, magnesi sulfat, umbrella review 2026, chống độc, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Sau cơn cấp: hội chứng trung gian, carbamate, chất độc thần kinh", hook="🫁 Ngày thứ ba, người bệnh tỉnh táo, phổi khô – rồi không nhấc nổi đầu khỏi gối.",
      intro="Phần 4 loạt Ngộ độc thuốc ức chế cholinesterase: hội chứng trung gian (Jayawardane 2008), checklist từ giờ 24 đến ngày 4, ngộ độc carbamate theo Goldfrank, AHA và Bộ Y tế, chất độc thần kinh, bệnh thần kinh muộn, tiêu chuẩn ra viện, lưu đồ giờ đầu và tám sai lầm thường gặp.",
      pts=["Hội chứng trung gian điển hình 12,8%, thể không hoàn toàn 38,5%", "Dấu đầu tiên: yếu cơ gấp cổ; atropine không chữa, cần thở máy", "Carbamate: không cắt atropine đột ngột (Bộ Y tế: thiếu atropin ngày 3–5)", "Chất độc thần kinh: lão hoá nhanh, tổng atropine thường chỉ 2–4 mg", "Ra viện khi hết triệu chứng, không cần atropine 1–2 ngày – không dựa vào men"],
      q="❓ Ngộ độc fenthion ngày 3: tỉnh, phổi trong, không nhấc được đầu, thở nông – xử trí thế nào? Đáp án trong video 😉",
      tt="Ngày 3 không nhấc nổi đầu 🫁 Phần 4: hội chứng trung gian, carbamate, chất độc thần kinh", yt="Ngộ độc phospho hữu cơ Phần 4: Hội chứng trung gian, carbamate, chất độc thần kinh",
      tags="hội chứng trung gian, intermediate syndrome, ngộ độc carbamate, chất độc thần kinh, sarin, VX, Novichok, bệnh thần kinh muộn, ngộ độc phospho hữu cơ, chống độc, hồi sức, bài giảng y khoa, Thư Viện Y Khoa Online"),
]
N = [("Atropine: tiêm nhắc hay nhân đôi?", "Nhân đôi atropine mỗi 5 phút: atropin hoá sau 24 phút thay vì 152 phút 💉", 2),
     ("Atropine tới đâu là đủ?", "Đích atropin hoá là phổi trong – không phải đồng tử giãn hay mạch 120 🫁", 2),
     ("Succinylcholine trong ngộ độc phospho hữu cơ?", "Không succinylcholine khi ngộ độc phospho hữu cơ: liệt kéo dài nhiều giờ ⚠️", 3),
     ("Ngày 3, không nhấc nổi đầu", "Ngày 3 tỉnh táo mà không nhấc nổi đầu: hội chứng trung gian 🧠", 4)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Ngộ độc thuốc ức chế cholinesterase (4 phần + 4 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/cholin-phan-N.png` · phụ đề: `subs/cholin-phan-N.srt`, `subs/cholin-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/ngo-doc-uc-che-cholinesterase-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"cholin-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"cholin-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/4: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/4: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    L += [f"## Phần {i}/4 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 NGỘ ĐỘC THUỐC ỨC CHẾ CHOLINESTERASE · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/4 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `cholin-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'cholin-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 4 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Ngộ độc thuốc ức chế cholinesterase\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 4 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/4 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 NGỘ ĐỘC THUỐC ỨC CHẾ CHOLINESTERASE · PHẦN {i}/4: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (4 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n"
          f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#NgoDocPhosphoHuuCo #Atropine #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "cholin.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/cholin.md", sum(len(x) for x in L), "ký tự")
