# -*- coding: utf-8 -*-
"""Sinh posts/bcs.md từ mốc chương thật (projects/bcs-phan-N/chuong.txt) và độ dài video thật."""
import os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "bien-chung-sepsis-2026")
def dur(p):
    p = p.replace("bcs-", "BCNKH-")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, p + ".mp4")], capture_output=True, text=True).stdout)
SRC = ("SSC 2026; J-SSCG 2024; ISTH 2019, 2025; BCSH 2009; ACC/AHA 2023, ESC 2024 (rung nhĩ); đồng thuận siêu âm tim Ý 2025; ATS 2014; CIRCI 2017; Sato 2025 (CHEST); Geri 2019; "
       "CATS 2007, LeoPARDS 2016, STRESS-L 2023, KyberSept 2001, SCARLET 2019, PROWESS-SHOCK 2012, PACER 2023, REVISE 2024; Bendapudi 2025 (Blood); Sonneville 2023; Prescott 2018 (JAMA).")
CREDIT = {1: "🎞️ Clip siêu âm: Hewing B và cs · CC BY 2.0 · Wikimedia Commons.\n",
          2: "🖼️ Ảnh hệ thống ECMO: Cmenesesoliveira · Phạm vi công cộng · Wikimedia Commons.\n",
          3: "🖼️ Ảnh: lưới bẫy bạch cầu – CHDENK · CC BY-SA 4.0; phết máu DIC – Ed Uthman, MD · CC BY 2.0 · Wikimedia Commons.\n",
          4: "🖼️ Ảnh ban xuất huyết: AfroBrazilian · CC BY-SA 4.0 · Wikimedia Commons.\n", 5: ""}
HT_FB = "#NhiemKhuanHuyet #SocNhiemKhuan #Sepsis #DIC #HoiSucCapCuu #ICU #YKhoa #ThuVienYKhoaOnline"
HT_TT = "#nhiemkhuanhuyet #sepsis #dic #hoisuc #icu #ykhoa #bacsi #ThuVienYKhoaOnline"
P = [
 dict(t="Tim: siêu âm và bốn kiểu hình", hook="🫀 MAP đã 68 mmHg, sao lactate vẫn 5,3? Huyết áp đạt đích chưa chắc tưới máu đạt đích.",
      intro="Phần 1 loạt Biến chứng của nhiễm khuẩn huyết: ba câu hỏi trước một tạng xấu đi, vì sao vận mạch làm lộ quả tim yếu, siêu âm ở ba mốc, bốn con số cần đo và bốn kiểu hình, mỗi kiểu một việc phải làm và một việc phải tránh.",
      pts=["LVEF giảm mới gặp ở khoảng 20% trong 72 giờ đầu", "Siêu âm lại sau khi có vận mạch: lần đầu bình thường không loại trừ", "VTI đường ra thất trái < 14 cm gợi ý cung lượng thấp", "Troponin, NT-proBNP tăng không chẩn đoán được bệnh cơ tim nhiễm khuẩn", "Phân biệt nhồi máu, Takotsubo, viêm cơ tim, bệnh tim có sẵn"],
      q="❓ Nữ 70 tuổi, sốc nhiễm khuẩn; tăng noradrenalin rồi thêm dobutamine thì huyết áp lại tụt, LVEF 75%, thất trái nhỏ, có tiếng thổi mới. Làm gì tiếp? Đáp án trong video 😉",
      tt="Huyết áp đạt rồi mà lactate vẫn cao? Siêu âm lại quả tim 🫀 Phần 1: bốn kiểu hình", yt="Biến chứng nhiễm khuẩn huyết Phần 1: Bệnh cơ tim nhiễm khuẩn – siêu âm và bốn kiểu hình",
      tags="nhiễm khuẩn huyết, sốc nhiễm khuẩn, bệnh cơ tim nhiễm khuẩn, septic cardiomyopathy, siêu âm tim, VTI, LVEF, suy thất phải, SSC 2026, hồi sức, ICU, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Điều trị tim yếu và rung nhĩ mới", hook="💉 Tim bóp kém thì thêm dobutamine? Chỉ khi đủ ba điều kiện, và phải biết lúc nào ngừng.",
      intro="Phần 2 loạt Biến chứng của nhiễm khuẩn huyết: chỉ định và liều thuốc tăng co bóp, vì sao gợi ý không dùng levosimendan, tranh cãi về chẹn beta, xử trí rung nhĩ mới, VA-ECMO và lưu đồ khi đủ dịch, đủ huyết áp mà vẫn giảm tưới máu.",
      pts=["Ba điều kiện: rối loạn chức năng tim, còn giảm tưới máu, đã đủ dịch và đủ huyết áp", "CATS: hai cách dùng thuốc, tử vong 40% và 34%, khác biệt không có ý nghĩa", "STRESS-L: landiolol, tử vong 37,1% so với 25,4% (P = 0,16); biến cố nặng 25,4% so với 6,4%", "Rung nhĩ mới: tìm kali, magie, thiếu oxy, quá tải dịch trước khi mở tủ thuốc", "VA-ECMO dành cho quả tim suy nặng, không dành cho mạch giãn"],
      q="❓ MAP 68, đầu chi lạnh, lactate không giảm, LVEF 55% lúc vào nay còn 32%, rung nhĩ 128 lần/phút, kali 3,1: bước hợp lý nhất? Đáp án trong video 😉",
      tt="Ba điều kiện trước khi dùng dobutamine trong sốc nhiễm khuẩn 💉 Phần 2: điều trị tim", yt="Biến chứng nhiễm khuẩn huyết Phần 2: Dobutamine, chẹn beta, rung nhĩ mới, VA-ECMO",
      tags="nhiễm khuẩn huyết, sốc nhiễm khuẩn, dobutamine, noradrenalin, levosimendan, landiolol, STRESS-L, rung nhĩ mới, amiodarone, digoxin, VA-ECMO, SSC 2026, hồi sức, ICU, Thư Viện Y Khoa Online"),
 dict(t="SIC và DIC", hook="🩸 “Fibrinogen bình thường nên không phải DIC” – câu nói quen tai này sai. Độ nhạy của fibrinogen thấp chỉ 28%.",
      intro="Phần 3 loạt Biến chứng của nhiễm khuẩn huyết: cơ chế đông máu vi mạch, định nghĩa DIC của ISTH 2025, cách chấm SIC và overt DIC, truyền chế phẩm máu theo người bệnh, heparin dự phòng hay điều trị, antithrombin và thrombomodulin.",
      pts=["SIC cần tổng ≥ 4 và tiểu cầu + INR > 2: điều kiện hay bị quên", "Tiểu cầu còn giảm: hỏi lại ổ nhiễm trước khi gọi ngân hàng máu", "Không chảy máu, không thủ thuật: không truyền huyết tương để sửa INR", "PACER: bỏ truyền tiểu cầu trước đặt catheter, chảy máu 11,9% so với 4,8%", "Protein C hoạt hoá: từ được khuyến cáo đến rút khỏi thị trường"],
      q="❓ Ngày 3 sau mổ thủng đại tràng: tiểu cầu 46, INR 1,7, D-dimer gấp 9 lần, fibrinogen 2,1 g/L. Có phải DIC không, và làm gì trước? Đáp án trong video 😉",
      tt="Fibrinogen bình thường vẫn có thể là DIC 🩸 Phần 3: chấm SIC mỗi ngày", yt="Biến chứng nhiễm khuẩn huyết Phần 3: SIC và DIC – chấm điểm, truyền máu, heparin",
      tags="DIC, SIC, đông máu rải rác trong lòng mạch, nhiễm khuẩn huyết, ISTH 2025, fibrinogen, D-dimer, truyền tiểu cầu, PACER, heparin, antithrombin, thrombomodulin, hồi sức, ICU, Thư Viện Y Khoa Online"),
 dict(t="Giảm tiểu cầu và ban xuất huyết tối cấp", hook="⏱️ Đầu mũi tím, lactate 9, mà huyết áp vẫn đẹp. Đây có thể là ca chỉ còn vài giờ để xử trí.",
      intro="Phần 4 loạt Biến chứng của nhiễm khuẩn huyết: không phải giảm tiểu cầu nào cũng là DIC. Phân biệt HIT, TTP, bệnh gan, thuốc; thang 4T; nhận ra ban xuất huyết tối cấp từ lúc da còn vân lưới, xử trí theo giờ và cách làm khi không có protein C cô đặc.",
      pts=["Chỉ 9–19% giảm tiểu cầu tại hồi sức là do DIC", "Ngày 5–10 sau heparin kèm huyết khối mới: nghĩ tới HIT", "Tan máu, mảnh vỡ hồng cầu, đông máu gần bình thường: nghĩ tới TTP", "Lấy máu protein C, antithrombin trước khi truyền huyết tương", "Không cắt cụt sớm khi chưa có hoại thư ướt"],
      q="❓ Nam 21 tuổi, sốt 14 giờ, đau bắp chân, MAP 74, vân lưới ở gối, lactate 9, INR 2,1: việc nào phải làm ngay? Đáp án trong video 😉",
      tt="Đầu mũi tím, lactate 9, huyết áp vẫn đẹp ⏱️ Phần 4: ban xuất huyết tối cấp", yt="Biến chứng nhiễm khuẩn huyết Phần 4: Giảm tiểu cầu, HIT, TTP, ban xuất huyết tối cấp",
      tags="ban xuất huyết tối cấp, purpura fulminans, giảm tiểu cầu, HIT, thang 4T, TTP, ADAMTS13, protein C, não mô cầu, DIC, nhiễm khuẩn huyết, hồi sức, ICU, bài giảng y khoa, Thư Viện Y Khoa Online"),
 dict(t="Não, gan, ruột, cơ và ngày ra viện", hook="🧠 Qua sốc rồi mà chưa tỉnh, da vàng, không cai được máy: mỗi dấu hiệu có một danh sách nguyên nhân sửa được.",
      intro="Phần 5, phần cuối loạt Biến chứng của nhiễm khuẩn huyết: bệnh não và độc thần kinh do cefepime, thận, gan, đường tiêu hoá, dự phòng loét, hydrocortisone, nhiễm khuẩn quay lại, yếu cơ, bảng tầm soát mỗi sáng và giấy ra viện.",
      pts=["Chưa tỉnh: sửa đường huyết, CO₂, natri, rà midazolam và cefepime", "Cefepime + suy thận + giật cơ: làm điện não đồ, đổi thuốc", "REVISE: pantoprazole giảm chảy máu 3,5% còn 1,0%, không giảm tử vong", "MRC < 48/60: yếu cơ mắc phải tại hồi sức", "Khoảng 43% nhập viện lại trong 90 ngày: giấy ra viện cần sáu dòng"],
      q="❓ Ngày thứ 5 dùng cefepime, creatinin 1,0 → 3,1, bỗng lơ mơ và giật cơ, CT não bình thường: nghĩ gì, làm gì? Đáp án trong video 😉",
      tt="Qua sốc rồi mà chưa tỉnh: tìm nguyên nhân sửa được 🧠 Phần 5: não, gan, ruột, cơ", yt="Biến chứng nhiễm khuẩn huyết Phần 5: Bệnh não, gan, ruột, yếu cơ và giấy ra viện",
      tags="bệnh não nhiễm khuẩn huyết, cefepime, viêm gan thiếu oxy, ứ mật, REVISE, pantoprazole, hydrocortisone, yếu cơ ICU, MRC, hội chứng sau hồi sức, nhiễm khuẩn huyết, hồi sức, ICU, Thư Viện Y Khoa Online"),
]
N = [("Vận mạch làm lộ tim yếu", "LVEF 55% lúc vào, vài giờ sau còn 32%: tim không đột ngột hỏng, mà vận mạch làm lộ ra 🫀", 1),
     ("Chẹn beta trong sốc nhiễm khuẩn?", "Sốc nhiễm khuẩn, nhịp 130: hạ nhịp bằng chẹn beta có lợi không? Xem STRESS-L 📊", 2),
     ("Fibrinogen bình thường, loại được DIC?", "Tiểu cầu giảm nhưng fibrinogen bình thường: có loại được DIC không? Thử chấm điểm 🩸", 3),
     ("Đầu mũi tím, còn vài giờ", "Sốt, đầu mũi tím, da vân lưới mà huyết áp vẫn đẹp: ba việc phải làm ngay ⏱️", 4),
     ("Lơ mơ, giật cơ do thuốc nào?", "Nằm hồi sức ngày thứ 5 bỗng lơ mơ, giật cơ: thủ phạm có thể là kháng sinh 🧠", 5)]
L = ["# Bài đăng Facebook, TikTok & YouTube – Loạt bài Biến chứng của nhiễm khuẩn huyết (5 phần + 5 video ngắn)\n",
     "Thay các chỗ giữ chỗ trước khi đăng: `[LINK_TAI_LIEU]` (tài liệu tóm tắt), `[LINK_PLAYLIST]` (danh sách phát), `[LINK_PHAN_N]` (video trước/sau), `[LINK_VIDEO_DAI]` (video dài tương ứng).",
     "Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả → để link ở **bio** hoặc **bình luận ghim**.",
     "Ảnh bìa: `thumbs/bcs-phan-N.png` · phụ đề: `subs/bcs-phan-N.srt`, `subs/bcs-ngan-K.srt` · video: `YKhoa-Workspace/03_Video/bien-chung-sepsis-2026/`.\n", "---\n"]
ch = []
for i, p in enumerate(P, 1):
    c = open(os.path.join(R, "projects", f"bcs-phan-{i}", "chuong.txt"), encoding="utf-8").read().strip()
    ch.append(c); m = round(dur(f"bcs-phan-{i}") / 60)
    nav = (f"⬅️ Phần {i-1}/5: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}/5: [LINK_PHAN_{i+1}]\n" if i < 5 else "")
    L += [f"## Phần {i}/5 – {p['t']} ({m} phút)\n", "### Facebook\n", "```",
          f"{p['hook']}\n\n🎓 BIẾN CHỨNG CỦA NHIỄM KHUẨN HUYẾT · PHẦN {i}/5: {p['t'].upper()}\n\n{p['intro']}\n\n📌 Trong video:\n" + "\n".join("✔️ " + x for x in p["pts"]) +
          f"\n\n{p['q']}\n\n👉 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (5 video): [LINK_PLAYLIST]\n{nav}🌐 Trọn bộ chuyên đề: https://thuvienykhoa.online/\n\n⏱️ Mốc thời gian:\n{c}\n\n"
          f"⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng. Tình huống trong video là ca minh hoạ. Nguồn: {SRC}\n\n🎙️ Thư Viện Y Khoa Online\n\n{HT_FB}", "```\n",
          "### TikTok\n", "```", f"{p['tt']} – {m} phút!\n\n📥 Tài liệu tóm tắt: link ở bio / bình luận ghim\n🎓 Phần {i}/5 · Lưu lại để ôn tập!\n\n{HT_TT}", "```\n", "---\n"]
L += ["## Video ngắn dọc (TikTok, Reels, Shorts)\n", "Tệp: `bcs-ngan-K.mp4` · giọng Mỹ Duyên ×1,15.\n"]
for k, (t, cap, ph) in enumerate(N, 1):
    L += [f"### Video ngắn {k} – {t}\n", "```", f"{cap} ({round(dur(f'bcs-ngan-{k}'))} giây)\n🎬 Trọn bài giảng (Phần {ph}): [LINK_VIDEO_DAI]\n\n{HT_TT}", "```\n"]
L += ["---\n", "## Bình luận ghim (dùng chung Facebook, TikTok, YouTube)\n", "```",
      "📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ 5 phần: [LINK_PLAYLIST]\n🌐 Tóm tắt và trọn bộ chuyên đề: https://thuvienykhoa.online/\nQuý đồng nghiệp có câu hỏi hay muốn chuyên đề tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online", "```\n", "---\n",
      "# Mô tả YouTube – Loạt bài Biến chứng của nhiễm khuẩn huyết\n",
      "Kênh: **Thư Viện Y Khoa Online**. Tiêu đề ≤ 100 ký tự; mốc thời gian bắt đầu bằng 00:00 để YouTube tự tạo chương; dán phần “Thẻ” vào ô Tags; tải phụ đề .srt lên YouTube Studio.\n"]
for i, p in enumerate(P, 1):
    nav = (f"⬅️ Phần {i-1}: [LINK_PHAN_{i-1}]\n" if i > 1 else "") + (f"➡️ Phần {i+1}: [LINK_PHAN_{i+1}]\n" if i < 5 else "")
    assert len(p["yt"]) <= 100 and len(p["tags"]) <= 500, p["yt"]
    L += [f"## YouTube · Phần {i}/5 – {p['t']}\n", f"**Tiêu đề** ({len(p['yt'])} ký tự):", "```", p["yt"], "```\n", "**Mô tả:**", "```",
          f"🎓 BIẾN CHỨNG CỦA NHIỄM KHUẨN HUYẾT · PHẦN {i}/5: {p['t'].upper()}\n\n{p['intro']}\n\n📥 Tài liệu tóm tắt: [LINK_TAI_LIEU]\n📚 Trọn bộ loạt bài (5 phần): [LINK_PLAYLIST]\n{nav}🌐 Website: https://thuvienykhoa.online/\n\n⏱️ Nội dung:\n{ch[i-1]}\n\n" +
          CREDIT[i] + f"📖 Nguồn: {SRC}\n⚠️ Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức và đánh giá lâm sàng.\n🎵 Nhạc nền tự tổng hợp, không bản quyền.\n\n🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các chuyên đề mới.\n\n#NhiemKhuanHuyet #Sepsis #ThuVienYKhoaOnline", "```\n",
          f"**Thẻ (Tags)** ({len(p['tags'])} ký tự):", "```", p["tags"], "```\n"]
open(os.path.join(R, "posts", "bcs.md"), "w", encoding="utf-8").write("\n".join(L))
print("posts/bcs.md", sum(len(x) for x in L), "ký tự")
