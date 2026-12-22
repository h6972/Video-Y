# -*- coding: utf-8 -*-
"""Sinh posts/soc-chan-thuong.md (Facebook, TikTok, YouTube, 8 video ngắn) cho loạt "Sốc chấn thương" (seri Sốc, chuyên đề 8).
Mốc thời gian + thời lượng: tools/chap-soc-chan-thuong.json."""
import json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = json.load(open(os.path.join(ROOT, "tools", "chap-soc-chan-thuong.json"), encoding="utf8"))
WEB = "https://thuvienykhoa.online/"
NGUON = ("ACS TQIP Best Practices Guidelines: Transfusion in Trauma (2026); ATLS bản 11 (2025); European guideline on management of major bleeding and coagulopathy following trauma (2023); ESTES 2025; "
         "WSES khung chậu 2017, WSES-TBI 2019, WSES/EANS 2024; AO Spine 2024; Brain Trauma Foundation bản 4; ERC Guidelines 2025; EAST REBOA 2025 và EAST mở ngực cấp cứu 2015; "
         "PROMMTT (Holcomb 2013); Brohi 2003; Ditzel 2020; Vasudeva 2021; Ferrada 2025; Spaite 2017; Nalliah 2025; Izzy 2024; Ibrahim 2026; Lamb 2014; Hauser 2010; Seamon 2015.")
MIEN = "⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ."
N = 4

P = [
    {"k": "phan-1", "nhan": "Phần 1/4", "ten": "Vì sao người chấn thương chết sớm",
     "hook": "🩸 60% tử vong do xuất huyết xảy ra trong 3 giờ đầu, và khoảng một nửa người chấn thương đã hạ calci trước khi được truyền giọt máu nào.",
     "gioi": "Phần 1 loạt Sốc chấn thương: sốc chấn thương là một cụm lâm sàng, đồng hồ tính bằng phút, rối loạn đông máu có ngay lúc nhập viện, kim cương chết người, tuần hoàn trước đường thở, não và tuỷ.",
     "y": ["PROMMTT: 60% tử vong do xuất huyết trong 3 giờ · trung vị tới tử vong 2,6 giờ",
           "Brohi 2003: 24,4% đã rối loạn đông máu lúc vào cấp cứu · tử vong 46,0% so với 10,9%",
           "Kim cương chết người: 55–56% đã hạ calci trước truyền máu",
           "Đặt ống sớm khi chưa hồi sức tuần hoàn có thể gây trụy mạch, ngừng tim",
           "Spaite 2017: mỗi +10 mmHg huyết áp tâm thu, odds tử vong giảm 18,8% · sốc thần kinh khác sốc tuỷ"],
     "hoi": "Nữ 30 tuổi ngã cao 4 m, liệt tứ chi mức C5, HA 72/40, mạch 58, chi ấm, FAST có dịch quanh lách. Nhận định nào đúng nhất? Đáp án trong video 😉",
     "tik": "Vì sao chấn thương chết sớm? 🩸 Sốc chấn thương Phần 1: đông máu, calci, đường thở, tuỷ",
     "yt_title": "Sốc chấn thương – Phần 1: Vì sao chết sớm · đông máu, kim cương chết người, tuần hoàn trước",
     "yt_desc": "Phần 1 loạt Sốc chấn thương (seri Sốc, chuyên đề 8): bốn loại sốc trong chấn thương (mất máu, tắc nghẽn, tim, thần kinh), thời gian tử vong theo PROMMTT, rối loạn đông máu cấp do chấn thương theo Brohi 2003, kim cương chết người và hạ calci trước truyền máu, vì sao đặt ống sớm có thể gây ngừng tim và nguyên tắc tuần hoàn trước đường thở (Ferrada 2025, ERC 2025), chấn thương sọ não và huyết áp theo Spaite 2017, sốc thần kinh và sốc tuỷ, bảng phân biệt các loại sốc, năm cái bẫy khi nhận diện và một tình huống ngã cao.",
     "tags": "sốc chấn thương, traumatic shock, sốc mất máu, rối loạn đông máu do chấn thương, trauma-induced coagulopathy, kim cương chết người, hạ calci, PROMMTT, sốc thần kinh, chấn thương sọ não, ATLS, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-2", "nhan": "Phần 2/4", "ten": "60 phút đầu và hồi sức kiểm soát tổn thương",
     "hook": "⏱️ Đích huyết áp không phải một con số cho mọi người chấn thương: 90 khi chảy máu đơn thuần, 110 khi có chấn thương sọ não nặng.",
     "gioi": "Phần 2: hồi sức 60 phút đầu theo hướng dẫn truyền máu chấn thương ACS TQIP 2026 – cầm máu ngoài, kích hoạt truyền máu khối lượng lớn, đích huyết áp theo kiểu tổn thương, máu toàn phần, RhD, acid tranexamic và calci.",
     "y": ["xABCDE: cầm máu ngoài trước, đai chậu, 2 đường truyền trên cơ hoành",
           "Kích hoạt: chỉ số sốc > 1,0 kèm HA tâm thu < 110 · người > 65 tuổi: chỉ số sốc 0,9",
           "Đích HA: 90 · sọ não nặng 110 · tuỷ MAP > 85 · trẻ em không hạ HA cho phép",
           "Ngừng dịch tinh thể khi bắt đầu truyền máu · máu toàn phần: OR tử vong 24 giờ 0,73",
           "Acid tranexamic 2 g tiêm TM một lần · calci sau mỗi 2 đơn vị · tạm dừng đánh giá sau 20–40 đơn vị"],
     "hoi": "Nam 72 tuổi ngã xe đạp, đang dùng chẹn beta, mạch 100, HA 108/70 (chỉ số sốc 0,93), da lạnh, đau bụng trái. Nhận định nào phù hợp ACS 2026? Đáp án trong video 😉",
     "tik": "90 hay 110? ⏱️ Sốc chấn thương Phần 2: 60 phút đầu, máu toàn phần, acid tranexamic, calci",
     "yt_title": "Sốc chấn thương – Phần 2: 60 phút đầu, đích huyết áp, máu toàn phần (ACS TQIP 2026)",
     "yt_desc": "Phần 2 loạt Sốc chấn thương: lịch sử từ Brohi 2003 tới hướng dẫn truyền máu chấn thương ACS TQIP 2026, trình tự xABCDE và cầm máu ngoài, tiêu chuẩn kích hoạt truyền máu khối lượng lớn, đích huyết áp theo kiểu tổn thương (chảy máu đơn thuần, chấn thương sọ não, tuỷ, trẻ em, người già), ngừng dịch tinh thể, máu toàn phần nhóm O hiệu giá thấp và tỉ lệ 1:1:1, phân tích gộp Ibrahim 2026, truyền RhD dương cho nữ tuổi sinh đẻ, acid tranexamic, calci và tạm dừng đánh giá, những thứ đã bỏ (yếu tố VII hoạt hoá, muối ưu trương, fibrinogen và PCC theo kinh nghiệm) và một tình huống người cao tuổi dùng chẹn beta.",
     "tags": "sốc chấn thương, hồi sức kiểm soát tổn thương, damage control resuscitation, ACS TQIP 2026, truyền máu khối lượng lớn, máu toàn phần, whole blood, acid tranexamic, calci, hạ huyết áp cho phép, chỉ số sốc, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
    {"k": "phan-3", "nhan": "Phần 3/4", "ten": "Kiểm soát nguồn chảy máu và ngừng tim do chấn thương",
     "hook": "🫀 Mở ngực cấp cứu cứu được 21,3% vết thương thấu ngực còn dấu hiệu sống, nhưng chỉ 0,7% chấn thương kín không còn dấu hiệu sống.",
     "gioi": "Phần 3: phẫu thuật kiểm soát tổn thương và vai trò của ICU, gãy khung chậu mất ổn định theo WSES độ IV, REBOA và bất đồng giữa các hội, mở ngực cấp cứu, ngừng tim do chấn thương theo ERC 2025.",
     "y": ["Kiểm soát tổn thương khi sinh lý cạn kiệt · ICU phục hồi sinh lý trước mổ dứt điểm",
           "Khung chậu độ IV: đai chậu → chèn gạc trước phúc mạc + cố định ngoài → nút mạch",
           "REBOA: EAST 2025 có điều kiện chống trong chảy máu dưới cơ hoành và khung chậu",
           "Mở ngực: thấu ngực 21,3% · thấu ngoài ngực 15,6% · kín không dấu hiệu sống 0,7% · quy tắc 4E",
           "Ngừng tim chấn thương: chảy máu 48%, tràn khí 13%, thiếu oxy 13%, chèn ép tim 10% · xử trí song song"],
     "hoi": "Nam 22 tuổi, vết đâm ngực trái, mất mạch khi tới cấp cứu, còn hoạt động điện tim và đáp ứng đồng tử, dưới 10 phút, có phẫu thuật viên. Xử trí ưu tiên? Đáp án trong video 😉",
     "tik": "Mở ngực cứu ai? 🫀 Sốc chấn thương Phần 3: khung chậu, REBOA, ngừng tim do chấn thương",
     "yt_title": "Sốc chấn thương – Phần 3: Khung chậu, REBOA, mở ngực cấp cứu, ngừng tim do chấn thương",
     "yt_desc": "Phần 3 loạt Sốc chấn thương: chỉ định và bốn pha của phẫu thuật kiểm soát tổn thương, việc của ICU, gãy khung chậu mất ổn định huyết động theo WSES độ IV (lưu đồ vẽ lại), REBOA theo EAST 2025, ESTES 2025, ERC 2025 và WSES 2017, mở ngực cấp cứu theo Seamon 2015 (EAST), dấu hiệu sống và quy tắc 4E của ERC 2025, nguyên nhân hồi phục được của ngừng tim do chấn thương, xử trí song song theo ERC 2025 (lưu đồ tổng hợp), khác biệt với ngừng tim nội khoa và một tình huống vết đâm ngực.",
     "tags": "sốc chấn thương, phẫu thuật kiểm soát tổn thương, damage control surgery, gãy khung chậu, WSES, REBOA, EAST 2025, mở ngực cấp cứu, resuscitative thoracotomy, ngừng tim do chấn thương, traumatic cardiac arrest, ERC 2025, Thư Viện Y Khoa Online"},
    {"k": "phan-4", "nhan": "Phần 4/4", "ten": "Não, tuỷ, nhóm đặc biệt và tại giường",
     "hook": "🧠 Đa chấn thương kèm chấn thương sọ não: cầm máu đe doạ tính mạng trước, mổ thần kinh khẩn ngay sau. Và methylprednisolone liều cao đã bị chống chỉ định.",
     "gioi": "Phần 4: trình tự mổ khi có chấn thương sọ não, các đích hồi sức thần kinh, tổn thương tuỷ theo WSES/EANS và AO Spine 2024, chọn vận mạch trong sốc thần kinh, người cao tuổi, trẻ em, thai phụ, hoá giải chống đông, checklist 60 phút đầu và sáu sai lầm thường gặp.",
     "y": ["Chảy máu đe doạ tính mạng → đánh giá thần kinh → mổ thần kinh khẩn",
           "Đích: CPP ≥ 60 · PaO₂ 60–100 · PaCO₂ 35–40 · tiểu cầu > 50.000 · không corticoid",
           "Tuỷ: MAP > 85 (WSES/EANS) hoặc 75–80 tới 90–95 trong 3–7 ngày (AO Spine)",
           "Hoá giải: kháng vitamin K và ức chế Xa bằng 4F-PCC · dabigatran: idarucizumab 5 g",
           "Checklist 10 bước 60 phút đầu · sáu sai lầm thường gặp"],
     "hoi": "Nam 45 tuổi tai nạn xe máy, GCS 8, HA 78/50, mạch 128, khung chậu mất vững, eFAST ít dịch Morison. Kế hoạch nào đúng nhất? Đáp án trong video 😉",
     "tik": "Máu hay não trước? 🧠 Sốc chấn thương Phần 4: sọ não, tuỷ, chống đông, checklist 60 phút",
     "yt_title": "Sốc chấn thương – Phần 4: Sọ não, tuỷ, nhóm đặc biệt, chống đông và checklist 60 phút",
     "yt_desc": "Phần 4 loạt Sốc chấn thương: trình tự mổ ở đa chấn thương có chấn thương sọ não (WSES-TBI 2019, WSES/EANS 2024), các đích hồi sức thần kinh (CPP, ICP, oxy, CO₂, hemoglobin, tiểu cầu, thẩm thấu), tổn thương tuỷ theo WSES/EANS 2024 và AO Spine 2024, chọn vận mạch trong sốc thần kinh, người cao tuổi, trẻ em và thai phụ, hoá giải thuốc chống đông theo ACS 2026, checklist 60 phút đầu, sáu sai lầm thường gặp, giải ca bệnh mở đầu của phần một và tổng kết cả loạt.",
     "tags": "sốc chấn thương, chấn thương sọ não, tổn thương tuỷ sống, sốc thần kinh, WSES/EANS 2024, AO Spine 2024, Brain Trauma Foundation, hoá giải chống đông, PCC, idarucizumab, đa chấn thương, hồi sức cấp cứu, Thư Viện Y Khoa Online"},
]
NGAN = [
    {"t": "Video ngắn 1 – Chưa truyền máu đã hạ calci?", "k": 1, "cap": "Khoảng 55% người chấn thương đã hạ calci trước khi truyền giọt máu nào. Kim cương chết người 🩸"},
    {"t": "Video ngắn 2 – Đặt ống ngay có thể làm ngừng tim", "k": 2, "cap": "Sốc chấn thương: đặt ống khi chưa hồi sức tuần hoàn có thể gây ngừng tim. Tuần hoàn trước ⚠️"},
    {"t": "Video ngắn 3 – Đích huyết áp: 90 hay 110?", "k": 3, "cap": "Chấn thương chảy máu: HA tâm thu 90, có sọ não nặng 110, tuỷ MAP > 85 🎯"},
    {"t": "Video ngắn 4 – Acid tranexamic 2 g một lần", "k": 4, "cap": "ACS TQIP 2026: acid tranexamic 2 g tiêm TM một lần, calci sau mỗi 2 đơn vị máu 💉"},
    {"t": "Video ngắn 5 – Mở ngực cấp cứu: 21% hay 0,7%?", "k": 5, "cap": "Mở ngực cấp cứu: 21,3% sống ở thấu ngực còn dấu hiệu sống, 0,7% ở chấn thương kín 🫀"},
    {"t": "Video ngắn 6 – REBOA: EAST 2025 nói gì?", "k": 6, "cap": "Bóng chẹn động mạch chủ REBOA: EAST 2025 khuyến cáo gì cho chảy máu bụng, khung chậu? 🎈"},
    {"t": "Video ngắn 7 – Mạch chậm là sốc thần kinh?", "k": 7, "cap": "Liệt tứ chi, mạch chậm, tụt HA: đừng quy hết cho sốc thần kinh, luôn tìm nguồn chảy máu 🔎"},
    {"t": "Video ngắn 8 – Methylprednisolone liều cao còn dùng?", "k": 8, "cap": "Tổn thương tuỷ, chấn thương sọ não: methylprednisolone liều cao còn dùng không? 💊"},
]
TAG_FB = "#SocChanThuong #ChanThuong #TruyenMau #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
TAG_TT = "#socchanthuong #chanthuong #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"


def nav(i):
    out = []
    if i > 1:
        out.append(f"⬅️ {P[i - 2]['nhan']}: [LINK_{P[i - 2]['k'].upper().replace('-', '_')}]")
    if i < N:
        out.append(f"➡️ {P[i]['nhan']}: [LINK_{P[i]['k'].upper().replace('-', '_')}]")
    return out


L = ["# Bài đăng Facebook, TikTok & YouTube – Seri Sốc · Chuyên đề 8: Sốc chấn thương", "",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài của video ngắn).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/soc-chan-thuong-phan-N.png` · phụ đề: `subs/soc-chan-thuong-phan-N.srt`.", "", "---", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    L += [f"## {p['nhan']} – {p['ten']} ({c['phut']} phút)", "", "### Facebook", "", "```", p["hook"], "",
          f"🎓 SỐC CHẤN THƯƠNG · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["gioi"], "", "📌 Trong video:"]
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
      f"📚 Trọn bộ {N} video Sốc chấn thương: [LINK_PLAYLIST]", f"🌐 Tóm tắt và trọn bộ chuyên đề: {WEB}",
      "Seri Sốc: tiếp cận sốc, sốc nhiễm khuẩn, sốc tim, sốc giảm thể tích, sốc tắc nghẽn, sốc phản vệ, sốc chấn thương.",
      "Quý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```", "", "---", "",
      "# Mô tả YouTube – Seri Sốc · Chuyên đề 8: Sốc chấn thương", "",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.", ""]
for i, p in enumerate(P, 1):
    c = CH[p["k"]]
    ch = "\n".join(c["ch"])
    assert len(p["yt_title"]) <= 100 and len(p["tags"]) <= 500, p["k"]
    assert len(f"{p['tik']} – {c['phut']} phút!") <= 170, p["k"]
    L += [f"## YouTube · {p['nhan']} – {p['ten']}", "", f"**Tiêu đề** ({len(p['yt_title'])} ký tự):", "```", p["yt_title"], "```", "", "**Mô tả:**", "```",
          f"🎓 SỐC CHẤN THƯƠNG · {p['nhan'].upper()}: {p['ten'].upper()}", "", p["yt_desc"], "",
          "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]", f"📚 Trọn bộ chuyên đề ({N} video): [LINK_PLAYLIST]", *nav(i), f"🌐 Website: {WEB}", "",
          "⏱️ Nội dung:", ch, "", f"📖 Nguồn: {NGUON}", MIEN, "🎵 Nhạc nền tự tổng hợp, không bản quyền.", "",
          "🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.", "", "#SocChanThuong #HoiSucCapCuu #ThuVienYKhoaOnline", "```", "",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```", ""]
open(os.path.join(ROOT, "posts", "soc-chan-thuong.md"), "w", encoding="utf8").write("\n".join(L))
print("posts/soc-chan-thuong.md", len(L), "dòng")
