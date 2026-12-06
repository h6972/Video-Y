# -*- coding: utf-8 -*-
"""Sinh posts/xh-tmtq.md (Facebook, TikTok, YouTube, video ngắn) cho loạt "Xuất huyết do vỡ giãn tĩnh mạch thực quản".
Mốc thời gian và thời lượng thật: tools/chap-xh-tmtq.json ({"1": [...mốc], ..., "phut": {"1": 11, ...}, "giay": {"n1": 52, ...}})."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = json.load(open(os.path.join(ROOT, "tools", "chap-xh-tmtq.json"), encoding="utf8"))
WEB = "https://thuvienykhoa.online/"
NGUON = "Baveno VIII Faculty, J Hepatol 2026; AASLD Guidance 2024 (Hepatology); APASL 2025 (Hepatol Int); ESGE 2022 (Endoscopy); EASL-TIPS 2025 (J Hepatol); BSG 2026; AGA 2019; các thử nghiệm gốc (Villanueva 2013, HALT-IT 2020, Seo 2014, García-Pagán 2010, IPD-MA 2024, Escorsell 2016)."
MIEN = "⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng."
TEN = "XUẤT HUYẾT DO VỠ GIÃN TĨNH MẠCH THỰC QUẢN"

P = [
    {"ten": "Tăng áp cửa và vì sao búi giãn vỡ",
     "hook": "🩸 Truyền máu nhiều ở người xơ gan lại làm chảy máu lại nhiều hơn – vì sao?",
     "gioi": "Phần 1: sinh lý bệnh tăng áp cửa, các mốc chênh áp tĩnh mạch gan, vì sao búi giãn vỡ, và vòng xoắn nhiễm khuẩn – bệnh não gan – chảy máu lại ở người xơ gan.",
     "y": ["Tử vong 6 tuần mỗi đợt 15–20%: gần 0% ở Child A, ~30% ở Child C",
           "Áp lực cửa = sức cản × dòng: thuốc tác động dòng, TIPS tác động sức cản",
           "Mốc HVPG > 5 · > 10 · > 12 · ≥ 20 khi đang chảy máu",
           "Villanueva: truyền tự do làm HVPG tăng 20,5 → 21,4 mmHg",
           "INR không phản ánh nguy cơ chảy máu ở người xơ gan"],
     "hoi": "Xơ gan nôn máu, INR 2,1, sắp nội soi: có truyền huyết tương không? Đáp án trong video 😉",
     "tik": "Truyền máu nhiều lại hại? 🩸 Vỡ giãn tĩnh mạch thực quản Phần 1: tăng áp cửa, HVPG, INR",
     "yt_title": "Vỡ giãn tĩnh mạch thực quản Phần 1: Tăng áp cửa, HVPG và vì sao búi giãn vỡ",
     "yt_desc": "Phần 1 loạt bài xuất huyết do vỡ giãn tĩnh mạch thực quản (góc nhìn hồi sức, Baveno VIII 2026): diễn tiến tự nhiên của giãn tĩnh mạch, sinh lý bệnh tăng áp cửa (sức cản trong gan và dòng tạng), các mốc chênh áp tĩnh mạch gan, vì sao búi giãn vỡ, hệ quả toàn thân khi chảy máu ở người xơ gan, bằng chứng truyền máu làm tăng áp cửa (Villanueva 2013), đông máu tái cân bằng và vì sao không sửa INR.",
     "tags": "giãn tĩnh mạch thực quản, xuất huyết tiêu hoá, xơ gan, tăng áp cửa, HVPG, Baveno VIII, sinh lý bệnh, INR xơ gan, truyền máu hạn chế, hồi sức, tiêu hoá gan mật, bài giảng y khoa, Thư Viện Y Khoa Online"},
    {"ten": "Giờ đầu: phân tầng, hồi sức, truyền máu và thuốc",
     "hook": "⏱️ Người xơ gan nôn máu: thuốc vận mạch và kháng sinh phải cho TRƯỚC nội soi!",
     "gioi": "Phần 2: định nghĩa theo Baveno VIII, phân tầng Child-Pugh – MELD – ACLF, đường thở, truyền máu hạn chế, những biện pháp đã bỏ, thuốc vận mạch tạng và kháng sinh dự phòng.",
     "y": ["Nội khí quản khi rối loạn ý thức hoặc nôn máu đang diễn ra",
           "Villanueva: truyền hạn chế giảm tử vong (HR 0,55) · Hb đích 7–8",
           "Không huyết tương theo INR · không tranexamic acid (HALT-IT, 12.009 người)",
           "Terlipressin 2 mg mỗi 4–6 giờ · somatostatin · octreotide: 2–5 ngày",
           "Ceftriaxone 1 g/24 giờ: tử vong giảm (RR 0,79)"],
     "hoi": "Hb 7,4 sau 2 đơn vị hồng cầu, huyết động ổn: có truyền tiếp không? Đáp án trong video 😉",
     "tik": "Hb 7–8 là đủ ⏱️ Vỡ giãn tĩnh mạch thực quản Phần 2: giờ đầu, truyền máu, thuốc vận mạch, kháng sinh",
     "yt_title": "Vỡ giãn tĩnh mạch thực quản Phần 2: Giờ đầu – truyền máu, vận mạch tạng, kháng sinh",
     "yt_desc": "Phần 2 loạt bài xuất huyết do vỡ giãn tĩnh mạch thực quản: định nghĩa và thất bại điều trị theo Baveno VIII, phân tầng Child-Pugh, MELD, ACLF, đặt nội khí quản chọn lọc, truyền máu hạn chế (Villanueva 2013), không huyết tương, tiểu cầu thường quy, không tranexamic acid (HALT-IT), liều terlipressin, somatostatin, octreotide (Seo 2014), kháng sinh dự phòng (Cochrane 2010, Fernández 2006).",
     "tags": "giãn tĩnh mạch thực quản, xuất huyết tiêu hoá trên, terlipressin, somatostatin, octreotide, ceftriaxone, truyền máu hạn chế, HALT-IT, tranexamic acid, Baveno VIII, xơ gan, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"ten": "Nội soi và giãn tĩnh mạch dạ dày",
     "hook": "🔦 Giãn tĩnh mạch phình vị chảy máu: thắt vòng như thực quản là SAI!",
     "gioi": "Phần 3: thời điểm nội soi, erythromycin trước soi, thắt vòng so với tiêm xơ, phân loại Sarin, điều trị hai pha giãn tĩnh mạch phình vị, các nguồn chảy máu khác ở người xơ gan.",
     "y": ["Nội soi ≤ 12 giờ sau hồi sức · erythromycin 250 mg 30–90 phút trước",
           "Thắt vòng đầu tay · GOV1 chỉ thắt vòng (Baveno VIII)",
           "GOV2/IGV1: keo hoặc siêu âm nội soi → TIPS ± nút mạch",
           "GAVAPROSEC: sống không chảy máu lại 77% so với 37%",
           "Ngừng ức chế bơm proton khi đã rõ nguồn tăng áp cửa"],
     "hoi": "Búi giãn lớn ở phình vị đang rỉ máu (GOV2): thắt vòng được không? Đáp án trong video 😉",
     "tik": "Thắt hay dán keo? 🔦 Vỡ giãn tĩnh mạch thực quản Phần 3: nội soi, phân loại Sarin, giãn TM phình vị",
     "yt_title": "Vỡ giãn tĩnh mạch thực quản Phần 3: Nội soi, thắt vòng và giãn tĩnh mạch dạ dày",
     "yt_desc": "Phần 3 loạt bài xuất huyết do vỡ giãn tĩnh mạch thực quản: nội soi trong 12 giờ, erythromycin trước soi (Bai 2011), thắt vòng so với tiêm xơ, phân loại Sarin, điều trị hai pha giãn tĩnh mạch phình vị (keo cyanoacrylate, siêu âm nội soi, TIPS), thử nghiệm GAVAPROSEC, loét sau thắt, bệnh dạ dày tăng áp cửa, GAVE, và khi nào ngừng thuốc ức chế bơm proton.",
     "tags": "nội soi xuất huyết tiêu hoá, thắt tĩnh mạch thực quản, giãn tĩnh mạch dạ dày, phân loại Sarin, cyanoacrylate, siêu âm nội soi, erythromycin, Baveno VIII, xơ gan, tiêu hoá gan mật, Thư Viện Y Khoa Online"},
    {"ten": "TIPS sớm và chảy máu kháng trị",
     "hook": "🚑 Đã cầm máu bằng thắt vòng mà vẫn đặt TIPS – vì giảm tử vong (HR 0,43)!",
     "gioi": "Phần 4: TIPS là gì, ba tiêu chí TIPS sớm, bằng chứng từ García-Pagán và phân tích gộp 2024, chống chỉ định theo Baveno VIII, bất đồng của Hội tiêu hoá Anh, và xử trí chảy máu kháng trị.",
     "y": ["3 tiêu chí: Child C 10–13 · Child B > 7 + chảy máu hoạt động · HVPG ≥ 20",
           "Trong 72 giờ, lý tưởng < 24 giờ · Child B 7 không có lợi",
           "ACLF, MELD cao, viêm gan rượu không còn là chống chỉ định tuyệt đối",
           "Kháng trị: stent thực quản ưu tiên hơn bóng chèn (Escorsell 2016)",
           "Bóng chèn tối đa 24 giờ, bắt buộc nội khí quản → TIPS cứu vãn"],
     "hoi": "Child B 9, búi đang phụt máu, đã thắt vòng thành công: bước tiếp theo là gì? Đáp án trong video 😉",
     "tik": "Cầm máu rồi vẫn đặt TIPS? 🚑 Vỡ giãn tĩnh mạch thực quản Phần 4: TIPS sớm, stent, bóng chèn",
     "yt_title": "Vỡ giãn tĩnh mạch thực quản Phần 4: TIPS sớm, stent thực quản và chảy máu kháng trị",
     "yt_desc": "Phần 4 loạt bài xuất huyết do vỡ giãn tĩnh mạch thực quản: nguyên lý TIPS, ba tiêu chí TIPS sớm theo Baveno VIII, thử nghiệm García-Pagán 2010, phân tích gộp dữ liệu từng người bệnh 2024 (HR 0,43; Child B 7 không có lợi), chống chỉ định Baveno VII so với VIII, quan điểm của Hội tiêu hoá Anh 2026, chảy máu kháng trị: stent thực quản kim loại có phủ, bóng chèn, TIPS cứu vãn (Escorsell 2016).",
     "tags": "TIPS sớm, preemptive TIPS, giãn tĩnh mạch thực quản, chảy máu kháng trị, stent thực quản, bóng Sengstaken, TIPS cứu vãn, Baveno VIII, Child-Pugh, HVPG, xơ gan, hồi sức, Thư Viện Y Khoa Online"},
    {"ten": "Sau đợt cấp, sáu tuần đầu và áp dụng tại giường",
     "hook": "📋 Mười sai lầm hay gặp khi xử trí vỡ giãn tĩnh mạch thực quản – bạn mắc mấy cái?",
     "gioi": "Phần 5: lưu đồ một trang theo Baveno VIII, phòng biến chứng trong đợt cấp, dự phòng thứ phát bằng carvedilol kèm thắt vòng, checklist giờ đầu, y lệnh mẫu ngày đầu và mười sai lầm thường gặp.",
     "y": ["Lưu đồ một trang: từ cửa cấp cứu tới TIPS cứu vãn",
           "Lactulose: bệnh não gan 14% so với 40% (Sharma 2011)",
           "Carvedilol ưu tiên hơn chẹn bê-ta cổ điển + thắt vòng mỗi 2–4 tuần",
           "Checklist giờ đầu và y lệnh mẫu (đã kiểm liều)",
           "Mười sai lầm thường gặp"],
     "hoi": "Chảy máu lại ngày 2 sau thắt, bệnh viện không có TIPS, không có stent: làm gì? Đáp án trong video 😉",
     "tik": "10 sai lầm hay gặp 📋 Vỡ giãn tĩnh mạch thực quản Phần 5: lưu đồ, carvedilol, checklist giờ đầu",
     "yt_title": "Vỡ giãn tĩnh mạch thực quản Phần 5: Lưu đồ, dự phòng thứ phát, checklist, 10 sai lầm",
     "yt_desc": "Phần 5 loạt bài xuất huyết do vỡ giãn tĩnh mạch thực quản: lưu đồ xử trí một trang (vẽ lại theo Baveno VIII), phòng bệnh não gan bằng lactulose (Sharma 2011), dinh dưỡng, thận, sắt, dự phòng thứ phát bằng carvedilol hoặc chẹn bê-ta kèm thắt vòng, checklist giờ đầu, y lệnh mẫu ngày đầu, mười sai lầm thường gặp, tình huống chảy máu kháng trị ở tuyến không có TIPS và tổng kết toàn loạt.",
     "tags": "giãn tĩnh mạch thực quản, dự phòng thứ phát, carvedilol, thắt tĩnh mạch thực quản, lactulose, bệnh não gan, lưu đồ xử trí, checklist, Baveno VIII, xơ gan, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
]
NG = [{"ten": "Hb 7–8, không hơn", "cap": "Xơ gan nôn máu, Hb 7,5: truyền lên 10? Không! 🩸 Villanueva: truyền hạn chế giảm tử vong", "p": 2},
      {"ten": "3 tiêu chí TIPS sớm", "cap": "Cầm máu rồi vẫn đặt TIPS? 3 tiêu chí của Baveno VIII 🚑", "p": 4},
      {"ten": "Không tranexamic acid", "cap": "Tranexamic acid trong vỡ giãn tĩnh mạch? Không! HALT-IT: huyết khối tăng 85% ⚠️", "p": 2}]

N = len(P)
L = [f"# Bài đăng Facebook, TikTok & YouTube – Loạt bài Xuất huyết do vỡ giãn tĩnh mạch thực quản", "",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt/slide), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_X]` (link video phần trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng của video ngắn).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/xh-tmtq-phan-N.png` · phụ đề: `subs/xh-tmtq-phan-N.srt`.", "", "---", ""]
TAG_FB = "#GianTinhMachThucQuan #XuatHuyetTieuHoa #XoGan #HoiSucCapCuu #YKhoa #BacSi #ThuVienYKhoaOnline"
TAG_TT = "#giantinhmach #xuathuyettieuhoa #xogan #hoisuc #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"
for i, p in enumerate(P, 1):
    ch, ph = "\n".join(CH[str(i)]), CH["phut"][str(i)]
    nav = ([f"⬅️ Phần {i - 1}: [LINK_PHAN_{i - 1}]"] if i > 1 else []) + ([f"➡️ Phần {i + 1}: [LINK_PHAN_{i + 1}]"] if i < N else [])
    L += [f"## Phần {i}/{N} – {p['ten']} ({ph} phút)", "", "### Facebook", "", "```", p["hook"], "",
          f"🎓 {TEN} · PHẦN {i}/{N}: {p['ten'].upper()}", "", p["gioi"], "", "📌 Trong video:"]
    L += ["✔️ " + y for y in p["y"]]
    L += ["", "❓ " + p["hoi"], "", "👉 Tài liệu tóm tắt và slide: [LINK_TAI_LIEU]", f"📚 Trọn bộ loạt bài ({N} phần): [LINK_PLAYLIST]", *nav,
          f"🌐 Trọn bộ chuyên đề: {WEB}", "", "⏱️ Mốc thời gian:", ch, "", f"{MIEN} Nguồn: {NGUON}", "", "🎙️ Thư Viện Y Khoa Online", "", TAG_FB, "```", "",
          "### TikTok", "", "```", f"{p['tik']} – {ph} phút!", "", "📥 Tài liệu tóm tắt: link ở bio / bình luận ghim",
          f"🎓 Phần {i}/{N} · Lưu lại để ôn tập!", "", TAG_TT, "```", "", "---", ""]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)", "", "Tệp: `Vo-gian-TMTQ-Ngan-K-....mp4` · giọng Mỹ Duyên ×1,15.", ""]
for k, n in enumerate(NG, 1):
    cap = f"{n['cap']} ({CH['giay']['n' + str(k)]} giây)"
    assert len(cap) <= 170, cap
    L += [f"### Video ngắn {k} – {n['ten']}", "", "```", cap, f"🎬 Trọn bài giảng (Phần {n['p']}): [LINK_VIDEO_DAI]", "", TAG_TT, "```", ""]
L += ["---", "", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)", "", "```", "📥 Tài liệu tóm tắt và slide: [LINK_TAI_LIEU]",
      f"📚 Trọn bộ {N} phần: [LINK_PLAYLIST]", f"🌐 Tóm tắt và trọn bộ chuyên đề: {WEB}",
      "Quý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```", "", "---", "",
      "# Mô tả YouTube – Loạt bài Xuất huyết do vỡ giãn tĩnh mạch thực quản", "",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.", ""]
for i, p in enumerate(P, 1):
    ch = "\n".join(CH[str(i)])
    nav = ([f"⬅️ Phần {i - 1}: [LINK_PHAN_{i - 1}]"] if i > 1 else []) + ([f"➡️ Phần {i + 1}: [LINK_PHAN_{i + 1}]"] if i < N else [])
    assert len(p["yt_title"]) <= 100 and len(p["tags"]) <= 500, p["yt_title"]
    L += [f"## YouTube · Phần {i}/{N} – {p['ten']}", "", f"**Tiêu đề** ({len(p['yt_title'])} ký tự):", "```", p["yt_title"], "```", "", "**Mô tả:**", "```",
          f"🎓 {TEN} · PHẦN {i}/{N}: {p['ten'].upper()}", "", p["yt_desc"], "",
          "📥 Tài liệu tóm tắt và slide: [LINK_TAI_LIEU]", f"📚 Trọn bộ loạt bài ({N} phần): [LINK_PLAYLIST]", *nav, f"🌐 Website: {WEB}", "",
          "⏱️ Nội dung:", ch, "", f"📖 Nguồn: {NGUON}", MIEN, "🎵 Nhạc nền tự tổng hợp, không bản quyền.", "",
          "🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.", "", "#GianTinhMachThucQuan #XoGan #ThuVienYKhoaOnline", "```", "",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```", ""]
open(os.path.join(ROOT, "posts", "xh-tmtq.md"), "w", encoding="utf8").write("\n".join(L))
print("posts/xh-tmtq.md", len(L), "dòng")
