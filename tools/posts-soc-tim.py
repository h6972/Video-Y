# -*- coding: utf-8 -*-
"""Sinh posts/soc-tim.md (Facebook, TikTok, YouTube) cho loạt "Sốc tim" (seri Sốc, chuyên đề 3): 4 phần + 2 ca lâm sàng. Không có video ngắn.
Mốc thời gian + thời lượng: tools/chap-soc-tim.json {"phan-1": {"phut": 10, "ch": [...]}, ..., "ca-1": {...}} (từ audio thật)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = json.load(open(os.path.join(ROOT, "tools", "chap-soc-tim.json"), encoding="utf8"))
WEB = "https://thuvienykhoa.online/"
NGUON = ("2026 ESC Guidelines for the management of heart failure (Eur Heart J 2026); Lim và cs., Criteria for the diagnosis of cardiogenic shock – ESC ACVC/HFA/EAPCI 2026; "
         "SRLF/SFC Experts' recommendations 2026 (Ann Intensive Care); 2026 SCAI SHOCK Classification Update; ACC 2025 Concise Clinical Guidance; "
         "2025 ACC/AHA ACS guideline; AHA 2018 (suy tim phải), 2021 (biến chứng cơ học), 2024 (người cao tuổi); HFA/ESC 2016, 2020; ELSO 2021; "
         "các thử nghiệm SHOCK, IABP-SHOCK II, CULPRIT-SHOCK, ECLS-SHOCK, ECMO-CS, EURO SHOCK, DanGer Shock, DOREMI, OptimaCC, Altshock-2, SHOCK-COOL, EARLY-UNLOAD, WEANILEVO; "
         "phân tích gộp Zeymer 2023, Léopold 2018; tổng quan Thiele & Hassager (NEJM 2026), Jentzer 2023, Bloom 2023, Shekhar 2026, Fried 2020.")
MIEN = "⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ."
N = 6

P = [
    {"k": "phan-1", "nhan": "Phần 1/4", "ten": "Định nghĩa 2026, sinh lý bệnh và chẩn đoán ba trụ cột",
     "hook": "🫀 Huyết áp 98/70 mà vẫn là sốc tim? Năm 2026, ESC bỏ hẳn ngưỡng huyết áp khỏi định nghĩa sốc tim.",
     "gioi": "Phần 1 loạt Sốc tim: định nghĩa mới của ESC 2026, gánh nặng, vòng xoắn đi xuống, tiêu chuẩn chẩn đoán ba trụ cột và phân giai đoạn SCAI 2026.",
     "y": ["Tử vong 30 ngày 40–50% · chỉ khoảng một phần ba liên quan hội chứng vành cấp",
           "ESC 2026: giảm tưới máu do rối loạn chức năng tim · không ngưỡng huyết áp · lactate > 2",
           "Ba trụ cột Lim 2026: tim · huyết động ≥ 2/3 · giảm tưới máu lâm sàng + chuyển hoá",
           "Quy tắc dấu thận: thiểu niệu, kiềm dư, creatinine chỉ tính một lần",
           "SCAI 2026: giảm tưới máu dù HA bình thường = giai đoạn C · ký hiệu \"arrest\""],
     "hoi": "Nữ 55 tuổi bệnh cơ tim giãn, HA 98/70, nổi bông, lactate 2,6, chỉ số tim 1,6: tiền sốc hay sốc tim? Đáp án trong video 😉",
     "tik": "HA 98 vẫn sốc tim? 🫀 Sốc tim Phần 1: định nghĩa ESC 2026, ba trụ cột, SCAI 2026",
     "yt_title": "Sốc tim – Phần 1: Định nghĩa ESC 2026, sinh lý bệnh, chẩn đoán ba trụ cột, SCAI",
     "yt_desc": "Phần 1 loạt Sốc tim (seri Sốc, chuyên đề 3): gánh nặng và tử vong theo nguyên nhân, định nghĩa sốc tim của ESC suy tim 2026, đồng thuận Lim 2026 và định nghĩa SHARC, phân biệt tiền sốc với sốc tim huyết áp bình thường, vòng xoắn đi xuống, viêm – giãn mạch và vi tuần hoàn, huyết động của suy bơm, tiêu chuẩn chẩn đoán ba trụ cột, quy tắc dấu thận, phân giai đoạn SCAI 2026 và bốn điểm mới, kiểu hình sốc tim, và một tình huống sốc tim huyết áp bình thường.",
     "tags": "sốc tim, cardiogenic shock, ESC 2026, tiêu chuẩn chẩn đoán sốc tim, SCAI SHOCK 2026, sốc tim huyết áp bình thường, tiền sốc, lactate, suy tim, hồi sức tim mạch, hồi sức cấp cứu, bài giảng y khoa, Thư Viện Y Khoa Online"},
    {"k": "phan-2", "nhan": "Phần 2/4", "ten": "Đánh giá tại giường và điều trị nội khoa",
     "hook": "💉 Epinephrine trong sốc tim: OptimaCC phải dừng sớm vì sốc kháng trị 37% so với 7% ở nhóm norepinephrine.",
     "gioi": "Phần 2: catheter động mạch phổi và các chỉ số CPO, PAPi, nhóm sốc, dịch, thuốc vận mạch, thuốc tăng co bóp, liều thuốc và các điều trị nội khoa khác.",
     "y": ["CPO ≤ 0,6 W · PAPi đọc theo quần thể: < 0,9 nhồi máu, < 1,85 trước LVAD",
           "Nhóm sốc: sống 30 ngày 47% → 76,6% (một trung tâm, quan sát)",
           "Norepinephrine đầu tay · tránh dopamine · epinephrine chỉ cứu vãn",
           "DOREMI: milrinone ≈ dobutamine (49% so với 54%) · suy thận → dobutamine",
           "Dịch chỉ khi không sung huyết: 250 mL trong 15–30 phút · bảng liều đã kiểm"],
     "hoi": "Nam 70 tuổi nhồi máu, HA 78/52, lactate 3,8, creatinine tăng nhanh: thuốc nào trước? Đáp án trong video 😉",
     "tik": "Epinephrine hay norepinephrine? 💉 Sốc tim Phần 2: OptimaCC, DOREMI, CPO, PAPi, liều thuốc",
     "yt_title": "Sốc tim – Phần 2: Catheter động mạch phổi, vận mạch, tăng co bóp, DOREMI",
     "yt_desc": "Phần 2 loạt Sốc tim: theo dõi ban đầu, catheter động mạch phổi và các chỉ số PCWP, tỉ số nhĩ phải/PCWP, PAPi, công suất tim (CPO), nhóm sốc và mạng lưới chuyển tuyến, dịch trong sốc tim, epinephrine so với norepinephrine (OptimaCC, Léopold), khuyến cáo thuốc vận mạch của ESC 2026, SRLF 2026, ACC 2025, thử nghiệm DOREMI, chọn thuốc theo huyết áp và cung lượng, bảng liều thuốc, các điều trị nội khoa khác và thông khí, và một tình huống chọn thuốc vận mạch.",
     "tags": "sốc tim, norepinephrine, epinephrine, dobutamine, milrinone, levosimendan, DOREMI, OptimaCC, catheter động mạch phổi, CPO, PAPi, nhóm sốc, hồi sức tim mạch, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-3", "nhan": "Phần 3/4", "ten": "Tái thông, biến chứng cơ học và sốc thất phải",
     "hook": "🫀 Sốc tim do nhồi máu, bệnh ba nhánh: can thiệp hết ngay hay chỉ nhánh thủ phạm? CULPRIT-SHOCK đã trả lời.",
     "gioi": "Phần 3: SHOCK 1999, CULPRIT-SHOCK, khuyến cáo tái thông ACC/AHA 2025 và SRLF 2026, bốn biến chứng cơ học sau nhồi máu, bệnh van gây sốc và sốc thất phải.",
     "y": ["SHOCK: tử vong 6 tháng 50,3% so với 63,1% với tái thông cấp cứu",
           "CULPRIT-SHOCK: chỉ thủ phạm 45,9% so với nhiều nhánh ngay 55,4%",
           "Tái thông thủ phạm bất kể thời gian khởi phát (ACC/AHA COR 1)",
           "Thủng vách liên thất không sửa: tử vong gần 80% sau 30 ngày · bóng đối xung làm cầu nối",
           "Sốc thất phải: phụ thuộc liên thất, không truyền dịch theo phản xạ"],
     "hoi": "Nam 66 tuổi nhồi máu trước đến muộn, ngày 4 tụt áp, âm thổi toàn tâm thu mới: xử trí gì? Đáp án trong video 😉",
     "tik": "Can thiệp mấy nhánh? 🫀 Sốc tim Phần 3: CULPRIT-SHOCK, biến chứng cơ học, sốc thất phải",
     "yt_title": "Sốc tim – Phần 3: CULPRIT-SHOCK, biến chứng cơ học, bệnh van, sốc thất phải",
     "yt_desc": "Phần 3 loạt Sốc tim: thử nghiệm SHOCK 1999 và CULPRIT-SHOCK, khuyến cáo tái thông của ACC/AHA 2025 và SRLF 2026, tiêu sợi huyết và bắc cầu chủ vành, bốn biến chứng cơ học sau nhồi máu (đứt cơ nhú, thủng vách liên thất, vỡ thành tự do, giả phình), cầu nối tới sửa chữa, bệnh van gây sốc, phụ thuộc liên thất và xử trí sốc thất phải theo từng bước, và một tình huống thủng vách liên thất.",
     "tags": "sốc tim, CULPRIT-SHOCK, SHOCK trial, tái thông mạch vành, can thiệp mạch vành qua da, biến chứng cơ học nhồi máu, thủng vách liên thất, đứt cơ nhú, sốc thất phải, suy thất phải, hồi sức tim mạch, Thư Viện Y Khoa Online"},
    {"k": "phan-4", "nhan": "Phần 4/4", "ten": "Hỗ trợ tuần hoàn cơ học: IABP, Impella, VA-ECMO và cai",
     "hook": "⚙️ DanGer Shock: lần đầu tiên một thiết bị giảm tử vong trong sốc tim, nhưng chỉ ở nhóm người bệnh rất chọn lọc.",
     "gioi": "Phần 4: bóng đối xung, Impella, VA-ECMO, các thử nghiệm IABP-SHOCK II, Altshock-2, DanGer Shock, ECLS-SHOCK, cách vận hành ECMO, chọn thiết bị, cai hỗ trợ và ôn tập toàn loạt.",
     "y": ["IABP-SHOCK II: tử vong 39,7% so với 41,3% · không dùng thường quy",
           "DanGer Shock: tử vong 180 ngày 45,8% so với 58,5% · biến cố an toàn 24,0% so với 6,2%",
           "ECLS-SHOCK: ECMO sớm không giảm tử vong (47,8% so với 49,0%) · chảy máu gấp 2,4",
           "Vận hành ECMO: lưu lượng thấp nhất, tưới máu chi, giảm tải khi cần, hội chứng Bắc – Nam",
           "Cai từng bước · WEANILEVO: levosimendan không giúp cai"],
     "hoi": "Nam 58 tuổi STEMI trước, không ngừng tim, 3 giờ sau can thiệp lactate 5,8: bóng đối xung, Impella hay ECMO? Đáp án trong video 😉",
     "tik": "Impella hay ECMO? ⚙️ Sốc tim Phần 4: DanGer Shock, ECLS-SHOCK, IABP, cai VA-ECMO",
     "yt_title": "Sốc tim – Phần 4: IABP, Impella, VA-ECMO: DanGer Shock, ECLS-SHOCK và cai",
     "yt_desc": "Phần 4 loạt Sốc tim: nguyên tắc hỗ trợ tuần hoàn cơ học và chiến lược thoát, cơ chế bóng đối xung, Impella, TandemHeart, VA-ECMO, thiết bị hỗ trợ thất phải, thử nghiệm IABP-SHOCK II và Altshock-2, DanGer Shock và khuyến cáo bơm vi trục của ESC 2026, ECLS-SHOCK, ECMO-CS, EURO SHOCK và phân tích gộp, vận hành VA-ECMO an toàn, giảm tải thất trái, hội chứng Bắc – Nam, chọn thiết bị theo kiểu hình, cai VA-ECMO và WEANILEVO, một tình huống chọn thiết bị và ôn tập toàn loạt.",
     "tags": "sốc tim, hỗ trợ tuần hoàn cơ học, Impella, DanGer Shock, VA-ECMO, ECLS-SHOCK, bóng đối xung động mạch chủ, IABP-SHOCK II, cai ECMO, hội chứng Harlequin, giảm tải thất trái, hồi sức tim mạch, Thư Viện Y Khoa Online"},
    {"k": "ca-1", "nhan": "Ca lâm sàng 1/2", "ten": "Nhồi máu thành trước, sốc tim xấu đi",
     "hook": "⏱️ Đau ngực 4 giờ, HA 82/60, lactate 4,1. Ba giờ sau can thiệp, lactate lên 5,8. Bạn sẽ làm gì?",
     "gioi": "Ca lâm sàng 1 loạt Sốc tim: một người bệnh nhồi máu thành trước đi qua bốn điểm quyết định, từ chẩn đoán, tái thông, chọn thiết bị đến cai hỗ trợ.",
     "y": ["Điểm quyết định 1: đủ ba trụ cột · norepinephrine · nhóm sốc · thông tim ngay",
           "Điểm quyết định 2: bệnh hai nhánh → chỉ can thiệp thủ phạm",
           "Điểm quyết định 3: SCAI D sau 3 giờ → Impella CP đúng nhóm DanGer Shock",
           "Điểm quyết định 4: giảm hỗ trợ 0,5–1 L/phút mỗi 2–4 giờ",
           "Ca bệnh minh hoạ, có đếm ngược để tự trả lời"],
     "hoi": "Sau can thiệp 3 giờ, norepinephrine 0,3 + dobutamine 5, lactate 5,8, không ngừng tim: bóng đối xung, Impella hay ECMO? Đáp án trong video 😉",
     "tik": "3 giờ sau can thiệp vẫn xấu đi? ⏱️ Sốc tim · Ca lâm sàng 1: 4 điểm quyết định",
     "yt_title": "Sốc tim – Ca lâm sàng 1: Nhồi máu thành trước, sốc tim xấu đi (4 điểm quyết định)",
     "yt_desc": "Ca lâm sàng 1 loạt Sốc tim: nam 62 tuổi nhồi máu ST chênh lên thành trước có sốc tim. Bốn điểm quyết định: nhận diện sốc tim theo ba trụ cột và xử trí giờ đầu, chiến lược can thiệp ở bệnh nhiều nhánh (CULPRIT-SHOCK), chọn thiết bị khi chuyển SCAI D (DanGer Shock), và cách giảm hỗ trợ. Ca bệnh minh hoạ do người soạn dựng để học.",
     "tags": "sốc tim, ca lâm sàng, nhồi máu cơ tim ST chênh lên, CULPRIT-SHOCK, Impella, DanGer Shock, SCAI, hồi sức tim mạch, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "ca-2", "nhan": "Ca lâm sàng 2/2", "ten": "Suy tim mạn mất bù, sốc tim huyết áp bình thường",
     "hook": "🫀 Huyết áp 98/70 nhưng chi lạnh, nổi bông, lactate 2,6: cái bẫy lớn nhất của sốc tim là chờ tụt huyết áp.",
     "gioi": "Ca lâm sàng 2 loạt Sốc tim: một người bệnh bệnh cơ tim giãn mất bù với huyết áp gần như bình thường, qua bốn điểm quyết định.",
     "y": ["Điểm quyết định 1: sốc tim huyết áp bình thường = SCAI C",
           "Điểm quyết định 2: ngừng thuốc suy tim mạn · dobutamine khi suy thận",
           "Điểm quyết định 3: không đặt bóng đối xung thường quy (Altshock-2)",
           "Điểm quyết định 4: sau 48 giờ không cải thiện → hội chẩn cầu nối, giảm nhẹ sớm",
           "Ca bệnh minh hoạ, có đếm ngược để tự trả lời"],
     "hoi": "Đang chẹn beta, sacubitril/valsartan, creatinine 90 → 160: thuốc nào, ngừng thuốc nào? Đáp án trong video 😉",
     "tik": "HA 98/70 có phải sốc? 🫀 Sốc tim · Ca lâm sàng 2: sốc tim huyết áp bình thường",
     "yt_title": "Sốc tim – Ca lâm sàng 2: Suy tim mạn mất bù, sốc tim huyết áp bình thường",
     "yt_desc": "Ca lâm sàng 2 loạt Sốc tim: nữ 55 tuổi bệnh cơ tim giãn, khó thở tăng dần, huyết áp 98/70. Bốn điểm quyết định: chẩn đoán sốc tim huyết áp bình thường theo ba trụ cột và SCAI 2026, chọn thuốc tăng co bóp và ngừng thuốc suy tim mạn (DOREMI), có nên đặt bóng đối xung (Altshock-2), và hướng xử trí khi không cải thiện sau 48 giờ. Ca bệnh minh hoạ do người soạn dựng để học.",
     "tags": "sốc tim, ca lâm sàng, sốc tim huyết áp bình thường, suy tim mất bù, dobutamine, milrinone, DOREMI, Altshock-2, SCAI 2026, hồi sức tim mạch, Thư Viện Y Khoa Online"},
]

TAG_FB = "#SocTim #CardiogenicShock #HoiSucCapCuu #TimMach #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
TAG_TT = "#soctim #hoisuc #timmach #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"


def nav(i):
    out = []
    if i > 1:
        out.append(f"⬅️ {P[i - 2]['nhan']}: [LINK_{P[i - 2]['k'].upper().replace('-', '_')}]")
    if i < N:
        out.append(f"➡️ {P[i]['nhan']}: [LINK_{P[i]['k'].upper().replace('-', '_')}]")
    return out


L = ["# Bài đăng Facebook, TikTok & YouTube – Seri Sốc · Chuyên đề 3: Sốc tim", "",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]`, `[LINK_CA_N]` (video trước/sau).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/soc-tim-phan-N.png`, `thumbs/soc-tim-ca-N.png` · phụ đề: `subs/soc-tim-*.srt` · loạt này không có video ngắn.", "", "---", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    L += [f"## {p['nhan']} – {p['ten']} ({c['phut']} phút)", "", "### Facebook", "", "```", p["hook"], "",
          f"🎓 SỐC TIM · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["gioi"], "", "📌 Trong video:"]
    L += ["✔️ " + y for y in p["y"]]
    L += ["", "❓ " + p["hoi"], "", "👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i),
          f"🌐 Trọn bộ chuyên đề: {WEB}", "", "⏱️ Mốc thời gian:", ch, "", f"{MIEN} Nguồn: {NGUON}", "", "🎙️ Thư Viện Y Khoa Online", "", TAG_FB, "```", "",
          "### TikTok", "", "```", f"{p['tik']} – {c['phut']} phút!", "", "📥 Tài liệu tóm tắt: link ở bio / bình luận ghim",
          f"🎓 {p['nhan']} · Lưu lại để ôn tập!", "", TAG_TT, "```", "", "---", ""]

L += ["## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)", "", "```", "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]",
      f"📚 Trọn bộ {N} video Sốc tim (4 phần + 2 ca lâm sàng): [LINK_PLAYLIST]", f"🌐 Tóm tắt và trọn bộ chuyên đề: {WEB}",
      "Seri Sốc: tiếp cận sốc, sốc nhiễm khuẩn, sốc tim, sốc giảm thể tích, sốc tắc nghẽn, phản vệ…",
      "Quý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```", "", "---", "",
      "# Mô tả YouTube – Seri Sốc · Chuyên đề 3: Sốc tim", "",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    assert len(p["yt_title"]) <= 100 and len(p["tags"]) <= 500, p["k"]
    assert len(f"{p['tik']} – {c['phut']} phút!") <= 170, p["k"]
    L += [f"## YouTube · {p['nhan']} – {p['ten']}", "", f"**Tiêu đề** ({len(p['yt_title'])} ký tự):", "```", p["yt_title"], "```", "", "**Mô tả:**", "```",
          f"🎓 SỐC TIM · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["yt_desc"], "",
          "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i), f"🌐 Website: {WEB}", "",
          "⏱️ Nội dung:", ch, "", f"📖 Nguồn: {NGUON}", MIEN, "🎵 Nhạc nền tự tổng hợp, không bản quyền.", "",
          "🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.", "", "#SocTim #HoiSucCapCuu #ThuVienYKhoaOnline", "```", "",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```", ""]
open(os.path.join(ROOT, "posts", "soc-tim.md"), "w", encoding="utf8").write("\n".join(L))
print("posts/soc-tim.md", len(L), "dòng")
