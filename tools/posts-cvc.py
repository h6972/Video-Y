"""Sinh posts/thu-thuat-cvc.md: bài đăng Facebook, TikTok, YouTube cho bài 1 thủ thuật hồi sức (catheter cảnh trong) và 2 video ngắn.
Mốc chương lấy từ timeline.json đã có giọng thật; chương dưới 10 giây được gộp (YouTube yêu cầu ≥ 10 giây)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = lambda p: json.load(open(os.path.join(R, "projects", p, "timeline.json"), encoding="utf-8"))
L = T("thu-thuat-cvc-canh-trong"); ch = []
SC = [s for s in L["scenes"] if not s.get("_brand") and s["layout"] not in ("brand", "endscreen")]
for i, s in enumerate(SC):
    if i and s["dur"] < 10: continue
    t = 0 if not i else int(s["start"]); n = "Mở đầu" if not i else s["title"].replace("<br>", " ")
    ch.append(f"{t//60:02d}:{t%60:02d} {n}")
CH = "\n".join(ch); NG = [round(T(f"thu-thuat-cvc-ngan-{k}")["total"]) for k in (1, 2)]
m, g = divmod(round(L["total"]), 60)
NGUON = ("Irwin & Rippe's Intensive Care Medicine 9e (2024); Roberts & Hedges (2026); Marino's The ICU Book 5e (2025); Association of Anaesthetists, Safe vascular access 2025; "
         "SHEA/IDSA/APIC 2022; ASA Practice Guidelines for Central Venous Access 2020; 3SITES (NEJM 2015); Kaplan's Cardiac Anesthesia (2024); Faust's Anesthesiology Review 5e (2020); Critical Care Ultrasound (2015).")
HINH = "Mô phỏng 3D và siêu âm: Thư Viện Y Khoa Online. Giải phẫu ngực: BodyParts3D, © The Database Center for Life Science, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), đã chỉnh sửa."
CB = "Video phục vụ mục đích giáo dục cho nhân viên y tế, không thay thế hướng dẫn chính thức, quy trình của đơn vị và việc học có người hướng dẫn. Tình huống trong video là ca minh hoạ; hình siêu âm là hình mô phỏng."
TAG = "#CatheterTinhMach #ThuThuatHoiSuc #SieuAm #HoiSucCapCuu #ICU #YKhoa #BacSi #ThuVienYKhoaOnline"
TT = "#catheter #thuthuat #sieuam #hoisuc #icu #ykhoa #bacsi #hoccungbacsi #ThuVienYKhoaOnline"
YT = "Catheter tĩnh mạch cảnh trong dưới siêu âm: từng bước, mô phỏng 3D | Thủ thuật hồi sức 1"
THE = "catheter tĩnh mạch trung tâm, catheter tĩnh mạch cảnh trong, central venous catheter, internal jugular, CVC, siêu âm mạch máu, Seldinger, dây dẫn, que nong, 3SITES, SHEA 2022, thủ thuật hồi sức, hồi sức cấp cứu, Thư Viện Y Khoa Online"
assert len(YT) <= 100 and len(THE) <= 500
O = f"""# Bài đăng – Thủ thuật hồi sức · Bài 1: Catheter tĩnh mạch cảnh trong dưới siêu âm

**Chưa đăng.** Thay các chỗ giữ chỗ trước khi đăng: `[LINK_VIDEO_DAI]` (video dài trên YouTube), `[LINK_PLAYLIST]` (danh sách phát loạt thủ thuật).
Mốc thời gian lấy từ video thật (giọng Adam). TikTok không cho bấm link trong mô tả, nên để link ở **bio** hoặc **bình luận ghim**.
Ảnh bìa: `thumbs/cvc-canh-trong.png` · phụ đề: `subs/thu-thuat-cvc-canh-trong.srt`, `subs/thu-thuat-cvc-ngan-1.srt`, `subs/thu-thuat-cvc-ngan-2.srt`.

---

## Video dài ({m} phút {g} giây)

### Facebook

```
🩸 Huyết áp 75/40. Máu trong bơm tiêm sẫm, không đập, dây dẫn vào rất êm. Nong được chưa?

🎓 THỦ THUẬT HỒI SỨC · BÀI 1: CATHETER TĨNH MẠCH CẢNH TRONG DƯỚI SIÊU ÂM

Từng bước có mô phỏng 3D chạy cùng hình siêu âm: thấy đầu kim đi đâu, dây dẫn nằm trong mạch nào, và que nong vào sâu bao nhiêu là đủ.

📌 Trong video:
✔️ Xoay đầu quá nhiều, tĩnh mạch nằm đè lên động mạch: chỉ xoay nhẹ, không quá 40°
✔️ Chấm sáng trên màn hình có thể chỉ là thân kim, còn đầu kim đã xuyên thành sau
✔️ Dây dẫn không quá 18 cm tính từ da · que nong chỉ vào lòng mạch vài cm
✔️ Chưa cầm được đuôi dây thì chưa đẩy catheter · rút xong hô to “Dây đã ra!”
✔️ Lỡ đưa que nong hoặc catheter từ 6 Fr vào động mạch: để nguyên, gọi mạch máu ngay

❓ Câu trả lời cho tình huống ở đầu bài có trong video. Quý đồng nghiệp chọn gì?

▶️ Xem trên YouTube: [LINK_VIDEO_DAI]
📚 Loạt thủ thuật hồi sức: [LINK_PLAYLIST]
🌐 https://thuvienykhoa.online/

⏱️ Mốc thời gian:
{CH}

⚠️ {CB}
📖 Nguồn: {NGUON}
🖼️ {HINH}

🎙️ Thư Viện Y Khoa Online

{TAG}
```

### TikTok

```
Máu sẫm, không đập: nong luôn được không? 🩸 Catheter cảnh trong dưới siêu âm, từng bước, có mô phỏng 3D

📥 Trọn bài: link ở bio / bình luận ghim
🎓 Thủ thuật hồi sức · Bài 1 · Lưu lại để ôn tập!
🖼️ Giải phẫu ngực: BodyParts3D © DBCLS, CC BY 4.0 (đã chỉnh sửa)

{TT}
```

### YouTube

**Tiêu đề** ({len(YT)} ký tự):
```
{YT}
```

**Mô tả:**
```
🎓 THỦ THUẬT HỒI SỨC · BÀI 1: CATHETER TĨNH MẠCH CẢNH TRONG DƯỚI SIÊU ÂM

Đặt catheter tĩnh mạch cảnh trong bên phải ở người lớn, kỹ thuật Seldinger, siêu âm thời gian thực, với mô hình 3D chạy đồng bộ cùng hình siêu âm mô phỏng. Nội dung gồm chỉ định và chọn đường, việc cần hỏi trước khi rửa tay, tư thế và khảo sát, bảng kiểm vô khuẩn, chọc kim theo đầu kim, luồn dây dẫn, xác nhận dây trong tĩnh mạch trước khi nong, rạch da và nong, đặt catheter và rút dây, kiểm tra bằng siêu âm phổi và X-quang, xử trí khi vào động mạch hoặc khí vào tĩnh mạch, và chăm sóc hằng ngày.

📚 Loạt thủ thuật hồi sức: [LINK_PLAYLIST]
🌐 Website: https://thuvienykhoa.online/

⏱️ Nội dung:
{CH}

📖 Nguồn: {NGUON}
🖼️ {HINH}
⚠️ {CB}
🎵 Nhạc nền tự tổng hợp, không bản quyền.

🔔 Đăng ký kênh Thư Viện Y Khoa Online để nhận các bài thủ thuật tiếp theo.

#CatheterTinhMach #ThuThuatHoiSuc #ThuVienYKhoaOnline
```

**Thẻ (Tags)** ({len(THE)} ký tự):
```
{THE}
```

---

## Video ngắn dọc (TikTok · Reels · Shorts)

### Video ngắn 1 – Máu sẫm, không đập: nong được chưa? ({NG[0]} giây)

**Tiêu đề Shorts:** `Máu sẫm, không đập: nong được chưa? #Shorts`

```
Đang sốc, máu động mạch cũng có thể sẫm và không đập 🩸 Phải thấy dây nằm trong tĩnh mạch rồi mới nong ({NG[0]} giây)

▶️ Trọn bài giảng: [LINK_VIDEO_DAI] · link ở bio
⚠️ Hình siêu âm mô phỏng, dành cho nhân viên y tế

{TT}
```

### Video ngắn 2 – Đặt catheter xong, dây dẫn đâu rồi? ({NG[1]} giây)

**Tiêu đề Shorts:** `Đặt catheter xong, dây dẫn đâu rồi? #Shorts`

```
“Dây đã ra!” 📣 Vì sao phải giơ dây lên và hô to sau khi đặt catheter ({NG[1]} giây)

▶️ Trọn bài giảng: [LINK_VIDEO_DAI] · link ở bio
🖼️ Giải phẫu ngực: BodyParts3D © DBCLS, CC BY 4.0 (đã chỉnh sửa)
⚠️ Hình mô phỏng, dành cho nhân viên y tế

{TT}
```

---

## Bình luận ghim (dùng chung)

```
▶️ Trọn bài giảng: [LINK_VIDEO_DAI]
📚 Loạt thủ thuật hồi sức: [LINK_PLAYLIST]
🌐 https://thuvienykhoa.online/
Quý đồng nghiệp muốn xem thủ thuật nào tiếp theo, hãy để lại bình luận nhé! 🎙️ Thư Viện Y Khoa Online
```
"""
open(os.path.join(R, "posts", "thu-thuat-cvc.md"), "w", encoding="utf-8", newline="\n").write(O)
D = os.path.join(R, "..", "YKhoa-Workspace", "09_BaiDang", "thu-thuat-hoi-suc-2026"); os.makedirs(D, exist_ok=True)
open(os.path.join(D, "bai-dang.md"), "w", encoding="utf-8", newline="\n").write(O)
print(CH); print(NG, len(YT), len(THE))
