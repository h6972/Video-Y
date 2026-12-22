# -*- coding: utf-8 -*-
"""Sinh posts/soc-phan-ve.md (Facebook, TikTok, YouTube, 2 video ngắn) cho loạt "Sốc phản vệ" (seri Sốc, chuyên đề 6).
Mốc thời gian + thời lượng: tools/chap-soc-phan-ve.json."""
import json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = json.load(open(os.path.join(ROOT, "tools", "chap-soc-phan-ve.json"), encoding="utf8"))
WEB = "https://thuvienykhoa.online/"
NGUON = ("GA²LEN anaphylaxis nomenclature 2024; WAO Anaphylaxis Guidance 2020 và Sách trắng WAO 2026; Resuscitation Council UK: Emergency treatment of anaphylaxis (2021) và Peri-operative anaphylaxis (2024); "
         "ERC Guidelines 2025 (hoàn cảnh đặc biệt); AAAAI/ACAAI Anaphylaxis Practice Parameter 2023; JTFPP biphasic anaphylaxis 2020; EAACI 2021; NAP6 (RCoA 2018); ISPAR 2019; Bộ Y tế, Thông tư 51/2017/TT-BYT; "
         "Pumphrey 2000; Brown 2004; Francuzik 2019; Lee 2015; Valent 2012; Cochrane (Choo, Sheikh); Dodd 2021; Golden 2023; Garvey 2019.")
MIEN = "⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ."
N = 4

P = [
    {"k": "phan-1", "nhan": "Phần 1/4", "ten": "Cơ chế và nhận diện khi không có ban da",
     "hook": "💉 Tụt huyết áp, khò khè sau kháng sinh nhưng không có mề đay: vẫn có thể là phản vệ, và adrenaline không chờ đủ tiêu chuẩn.",
     "gioi": "Phần 1 loạt Sốc phản vệ: dịch tễ, định nghĩa GA²LEN 2024, ba con đường giải phóng chất trung gian, vì sao đây là sốc hỗn hợp, tiêu chuẩn chẩn đoán và những bẫy khi không có da.",
     "y": ["Thuốc chiếm 17% nhập viện nhưng 39% tử vong vì phản vệ (Anh)",
           "GA²LEN 2024: thể đe doạ tính mạng có thể không có da – niêm",
           "Thoát tới 35% thể tích trong 10 phút · sốc hỗn hợp, không chỉ giãn mạch",
           "Trung vị tới ngừng tim: thuốc 5 phút · nọc côn trùng 15 · thức ăn 30",
           "10/38 ca tử vong ngoài viện đột tử sau khi đứng dậy · NAP6: da chỉ 56,4% ở chu phẫu"],
     "hoi": "Nam 68 tuổi dùng bisoprolol, 4 phút sau truyền ceftriaxone: khó thở, khò khè, HA 70/40, mạch 62, không mề đay. Nhận định nào đúng? Đáp án trong video 😉",
     "tik": "Không mề đay vẫn là phản vệ? 💉 Sốc phản vệ Phần 1: GA²LEN 2024, cơ chế, bẫy chẩn đoán",
     "yt_title": "Sốc phản vệ – Phần 1: Cơ chế, định nghĩa GA²LEN 2024, nhận diện khi không có ban da",
     "yt_desc": "Phần 1 loạt Sốc phản vệ (seri Sốc, chuyên đề 6): dịch tễ theo Sách trắng WAO 2026, lịch sử từ Ring–Messmer tới GA²LEN 2024, định nghĩa và thể đe doạ tính mạng, ba con đường giải phóng chất trung gian (IgE, miễn dịch không qua IgE, MRGPRX2), huyết động của sốc hỗn hợp giảm thể tích và phân bố, thời gian trung vị tới ngừng tim theo Pumphrey, tư thế và đột tử khi đứng dậy, so sánh tiêu chuẩn NIAID/FAAN 2006, WAO 2020 và GA²LEN 2024, chẩn đoán phân biệt, các bẫy khi không có da, phân độ Ring–Messmer và Brown, và một tình huống phản vệ do kháng sinh.",
     "tags": "sốc phản vệ, phản vệ, anaphylaxis, anaphylactic shock, GA²LEN 2024, WAO 2020, adrenaline, epinephrine, tiêu chuẩn chẩn đoán phản vệ, Pumphrey, NAP6, MRGPRX2, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-2", "nhan": "Phần 2/4", "ten": "Giờ đầu: adrenaline, tư thế, dịch, truyền adrenaline",
     "hook": "⏱️ Hai liều adrenaline tiêm bắp không đỡ: bolus tĩnh mạch 1 mg là cách gây quá liều. Hãy truyền liều thấp.",
     "gioi": "Phần 2: lưu đồ giờ đầu theo RCUK 2021 và ERC 2025, liều và vị trí tiêm bắp, tư thế, dịch tinh thể, và cách pha truyền adrenaline liều thấp kèm bảng tốc độ bơm theo cân nặng.",
     "y": ["Adrenaline 0,5 mg tiêm bắp mặt trước ngoài đùi · nhắc sau 5 phút",
           "Nằm, không đứng dậy · khó thở thì nửa nằm",
           "Tinh thể 500–1.000 mL nhanh, có thể cần 3–5 lít · không dùng keo",
           "Bolus TM: 13% quá liều, 8% biến cố tim mạch so với tiêm bắp",
           "RCUK: 1 mg/100 mL, khởi đầu 0,5–1 mL/kg/giờ · bảng mL/giờ cho 50–80 kg"],
     "hoi": "Nam 68 tuổi, 75 kg, đã 2 liều tiêm bắp và 2 lít dịch, phút 10 vẫn tụt HA, thiếu oxy, còn ran rít: bước tiếp theo? Đáp án trong video 😉",
     "tik": "0,5 mg tiêm đâu? ⏱️ Sốc phản vệ Phần 2: adrenaline tiêm bắp, dịch, truyền liều thấp",
     "yt_title": "Sốc phản vệ – Phần 2: Adrenaline tiêm bắp, dịch, truyền adrenaline liều thấp (RCUK 2021)",
     "yt_desc": "Phần 2 loạt Sốc phản vệ: lưu đồ ban đầu vẽ lại theo RCUK 2021 và ERC 2025, adrenaline tác động lên thụ thể nào, liều và vị trí tiêm bắp, bút tiêm và adrenaline xịt mũi, tư thế, dịch tinh thể, vì sao không bolus tĩnh mạch ngoài ngừng tim, truyền adrenaline liều thấp theo RCUK (pha, khởi đầu, theo dõi, cai), bảng tốc độ bơm theo cân nặng so sánh RCUK và Thông tư 51/2017, nghiên cứu Brown 2004 và một tình huống phút thứ 10.",
     "tags": "adrenaline tiêm bắp, epinephrine IM, truyền adrenaline, sốc phản vệ, phản vệ kháng trị, RCUK 2021, ERC 2025, Thông tư 51, dịch truyền, bơm tiêm điện, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-3", "nhan": "Phần 3/4", "ten": "Phản vệ kháng trị, chu phẫu và ngừng tim",
     "hook": "🫀 Phản vệ kháng trị hiếm, dưới 1%, nhưng tử vong 26,2%. Trong phòng mổ, HA tâm thu dưới 50 là lúc ép tim.",
     "gioi": "Phần 3: định nghĩa và lưu đồ phản vệ kháng trị, thuốc thêm khi adrenaline và dịch chưa đủ, phản vệ chu phẫu theo NAP6 và RCUK 2024, và ngừng tim do phản vệ.",
     "y": ["Kháng trị: tử vong 26,2% vs 0,35% · ngừng tim 42,9% vs 3,07%",
           "Vận mạch thứ hai, glucagon 1 mg TM khi dùng chẹn beta, xanh methylen, ECMO",
           "Chu phẫu: 66,2% khởi phát dưới 5 phút · tụt HA ở mọi ca · da thường vắng",
           "Adrenaline TM 50 µg + tinh thể 500–1.000 mL · HA tâm thu < 50 → ép tim",
           "NAP7: 94% ngừng tim do phản vệ có nhịp đầu là PEA"],
     "hoi": "Khởi mê mổ nội soi túi mật, áp lực đường thở tăng, không ban da; đã adrenaline 50 µg TM và 1.000 mL dịch mà HA tâm thu 45: làm gì tiếp? Đáp án trong video 😉",
     "tik": "HA 45 trong mổ: ép tim? 🫀 Sốc phản vệ Phần 3: kháng trị, chu phẫu, ngừng tim",
     "yt_title": "Sốc phản vệ – Phần 3: Phản vệ kháng trị, chu phẫu (NAP6, RCUK 2024) và ngừng tim",
     "yt_desc": "Phần 3 loạt Sốc phản vệ: các định nghĩa phản vệ kháng trị, dữ liệu sổ bộ châu Âu (Francuzik 2019), lưu đồ kháng trị vẽ lại theo RCUK 2021, thuốc thêm (noradrenaline, vasopressin, metaraminol, glucagon, xanh methylen, atropine), đặc điểm phản vệ chu phẫu theo NAP6, lưu đồ chu phẫu vẽ lại theo RCUK 2024, liều adrenaline theo độ Ring–Messmer, ngừng tim do phản vệ theo ERC 2025 và một tình huống trong phòng mổ.",
     "tags": "phản vệ kháng trị, refractory anaphylaxis, phản vệ chu phẫu, perioperative anaphylaxis, NAP6, NAP7, RCUK 2024, glucagon, xanh methylen, ngừng tim, ECMO, sốc phản vệ, gây mê hồi sức, Thư Viện Y Khoa Online"},
    {"k": "phan-4", "nhan": "Phần 4/4", "ten": "Thuốc hỗ trợ, hai pha, theo dõi và Thông tư 51",
     "hook": "💊 Corticoid và kháng histamin không cứu được sốc phản vệ, cũng không phòng được phản ứng hai pha.",
     "gioi": "Phần 4: những gì đã thay đổi, vai trò thật của corticoid và kháng histamin, phản ứng hai pha, theo dõi bao lâu, tryptase, đối chiếu Thông tư 51/2017 với hướng dẫn quốc tế và việc cần làm trước khi rời hồi sức.",
     "y": ["ERC 2025: không dùng corticoid thường quy · kháng H1 TM nhanh gây tụt HA",
           "Hai pha 4,6% · trung vị 11 giờ · nguy cơ khi > 1 liều adrenaline (OR 4,82)",
           "Theo dõi phân tầng: 2 giờ / ≥ 6 giờ / ≥ 12 giờ (RCUK) · Thông tư 51: ít nhất 24 giờ",
           "Tryptase 3 mẫu · tăng có ý nghĩa khi đỉnh > 1,2 × nền + 2 µg/L",
           "Thông tư 51 và quốc tế giống nhiều hơn khác · tuân thủ quy định của cơ sở"],
     "hoi": "Nữ 35 tuổi phản vệ do tôm, cần 2 liều tiêm bắp, hết triệu chứng sau 30 phút: theo dõi tối thiểu bao lâu? Đáp án trong video 😉",
     "tik": "Corticoid cứu được sốc? 💊 Sốc phản vệ Phần 4: hai pha, theo dõi, tryptase, Thông tư 51",
     "yt_title": "Sốc phản vệ – Phần 4: Corticoid, phản ứng hai pha, theo dõi, tryptase, Thông tư 51",
     "yt_desc": "Phần 4 loạt Sốc phản vệ: những gì đã thay đổi so với trước, corticoid và kháng histamin không phải thuốc cấp cứu (ERC 2025, Cochrane), phản ứng hai pha (Lee 2015, JTFPP 2020) và yếu tố nguy cơ, thời gian theo dõi phân tầng theo RCUK, EAACI và Thông tư 51, lấy và đọc tryptase, đối chiếu Thông tư 51/2017 với hướng dẫn quốc tế hiện hành, việc cần làm trước khi rời hồi sức, tình huống ra viện và tám thông điệp của cả loạt.",
     "tags": "phản ứng hai pha, biphasic anaphylaxis, corticoid, kháng histamin, tryptase, Thông tư 51/2017, theo dõi sau phản vệ, ERC 2025, EAACI, sốc phản vệ, phản vệ, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
]
NGAN = [
    {"t": "Video ngắn 1 – Không mề đay thì không phải phản vệ?", "k": 1, "cap": "Không mề đay vẫn là phản vệ! Da vắng ở 10–20% ca, adrenaline không chờ đủ tiêu chuẩn 💉"},
    {"t": "Video ngắn 2 – Đỡ người bệnh ngồi dậy có sao không?", "k": 2, "cap": "10/38 ca tử vong đột tử ngay sau khi đứng dậy. Phản vệ: nằm, không đỡ dậy ⚠️"},
    {"t": "Video ngắn 3 – Adrenaline tiêm bắp bao nhiêu, ở đâu?", "k": 3, "cap": "Adrenaline 0,5 mg tiêm bắp mặt trước ngoài đùi, nhắc sau 5 phút. Nhớ trong 1 phút 💉"},
    {"t": "Video ngắn 4 – Hai liều không đỡ: bolus 1 mg?", "k": 4, "cap": "Hai liều tiêm bắp không đỡ: đừng bolus 1 mg tĩnh mạch. Truyền liều thấp thế nào? ⏱️"},
    {"t": "Video ngắn 5 – Huyết áp tâm thu 45 trong mổ", "k": 5, "cap": "Phản vệ trong mổ, HA tâm thu dưới 50 dù đã adrenaline: ép tim 🫀"},
    {"t": "Video ngắn 6 – Đang dùng chẹn beta: thêm gì?", "k": 6, "cap": "Phản vệ ở người dùng chẹn beta không đáp ứng adrenaline: glucagon 1 mg TM 💊"},
    {"t": "Video ngắn 7 – Corticoid cứu được sốc phản vệ?", "k": 7, "cap": "Corticoid không cứu sốc phản vệ, kháng H1 TM nhanh còn gây tụt HA. ERC 2025 nói gì? 💊"},
    {"t": "Video ngắn 8 – Hết triệu chứng: về nhà được chưa?", "k": 8, "cap": "Phản vệ đã hết triệu chứng, giữ lại bao lâu? Hai pha 4,6%, trung vị 11 giờ 🕑"},
]
TAG_FB = "#SocPhanVe #PhanVe #Adrenaline #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
TAG_TT = "#socphanve #phanve #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"


def nav(i):
    out = []
    if i > 1:
        out.append(f"⬅️ {P[i - 2]['nhan']}: [LINK_{P[i - 2]['k'].upper().replace('-', '_')}]")
    if i < N:
        out.append(f"➡️ {P[i]['nhan']}: [LINK_{P[i]['k'].upper().replace('-', '_')}]")
    return out


L = ["# Bài đăng Facebook, TikTok & YouTube – Seri Sốc · Chuyên đề 6: Sốc phản vệ", "",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài của video ngắn).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/soc-phan-ve-phan-N.png` · phụ đề: `subs/soc-phan-ve-phan-N.srt`.", "", "---", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    L += [f"## {p['nhan']} – {p['ten']} ({c['phut']} phút)", "", "### Facebook", "", "```", p["hook"], "",
          f"🎓 SỐC PHẢN VỆ · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["gioi"], "", "📌 Trong video:"]
    L += ["✔️ " + y for y in p["y"]]
    L += ["", "❓ " + p["hoi"], "", "👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i),
          f"🌐 Trọn bộ chuyên đề: {WEB}", "", "⏱️ Mốc thời gian:", ch, "", f"{MIEN} Nguồn: {NGUON}", "", "🎙️ Thư Viện Y Khoa Online", "", TAG_FB, "```", "",
          "### TikTok", "", "```", f"{p['tik']} – {c['phut']} phút!", "", "📥 Tài liệu tóm tắt: link ở bio / bình luận ghim",
          f"🎓 {p['nhan']} · Lưu lại để ôn tập!", "", TAG_TT, "```", "", "---", ""]

L += ["## Video ngắn dọc (TikTok · Reels · Shorts)", ""]
for v in NGAN:
    cap = f"{v['cap']} ({CH['ngan'][str(v['k'])]} giây)"
    assert len(cap) <= 170, v["t"]
    L += [f"### {v['t']}", "", "```", cap, "", "▶️ Trọn bài giảng: [LINK_VIDEO_DAI] · link ở bio", "", TAG_TT, "```", ""]
L += ["---", ""]

L += ["## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)", "", "```", "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]",
      f"📚 Trọn bộ {N} video Sốc phản vệ: [LINK_PLAYLIST]", f"🌐 Tóm tắt và trọn bộ chuyên đề: {WEB}",
      "Seri Sốc: tiếp cận sốc, sốc nhiễm khuẩn, sốc tim, sốc giảm thể tích, sốc tắc nghẽn, sốc phản vệ.",
      "Quý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```", "", "---", "",
      "# Mô tả YouTube – Seri Sốc · Chuyên đề 6: Sốc phản vệ", "",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    assert len(p["yt_title"]) <= 100 and len(p["tags"]) <= 500, p["k"]
    assert len(f"{p['tik']} – {c['phut']} phút!") <= 170, p["k"]
    L += [f"## YouTube · {p['nhan']} – {p['ten']}", "", f"**Tiêu đề** ({len(p['yt_title'])} ký tự):", "```", p["yt_title"], "```", "", "**Mô tả:**", "```",
          f"🎓 SỐC PHẢN VỆ · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["yt_desc"], "",
          "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i), f"🌐 Website: {WEB}", "",
          "⏱️ Nội dung:", ch, "", f"📖 Nguồn: {NGUON}", MIEN, "🎵 Nhạc nền tự tổng hợp, không bản quyền.", "",
          "🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.", "", "#SocPhanVe #HoiSucCapCuu #ThuVienYKhoaOnline", "```", "",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```", ""]
open(os.path.join(ROOT, "posts", "soc-phan-ve.md"), "w", encoding="utf8").write("\n".join(L))
print("posts/soc-phan-ve.md", len(L), "dòng")
