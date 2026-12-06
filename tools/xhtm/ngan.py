# -*- coding: utf-8 -*-
"""3 video ngắn dọc (Mỹ Duyên ×1.15). Nguồn: chuyên đề xuat-huyet-gian-tmtq-2026, mục 13.4 (đã kiểm trích dẫn)."""


def videos():
    v1 = [
        {"layout": "hook", "kicker": "VỠ GIÃN TĨNH MẠCH", "hook": "Hb 7–8,<br>không hơn", "sub": "Truyền máu ở người xơ gan chảy máu", "c": "coral",
         "lines": ["Người xơ gan nôn máu, Hb 7,5. Bạn có truyền thêm cho lên 10 không?",
                   "Câu trả lời là không."]},
        {"layout": "bars", "chapter": "Villanueva 2013", "title": "Truyền hạn chế so với tự do", "ref": "Villanueva, NEJM 2013 · Baveno VIII 5.4",
         "groups": [{"t": "Tử vong 45 ngày", "d": "HR 0,55", "at": 0, "c": "teal", "bars": [{"k": "HR", "v": 0.55, "lab": "0,55"}, {"k": "Mốc", "v": 1.0, "lab": "1,0"}]},
                    {"t": "Chảy máu thêm", "d": "HR 0,62", "at": 1, "c": "amber", "bars": [{"k": "HR", "v": 0.62, "lab": "0,62"}, {"k": "Mốc", "v": 1.0, "lab": "1,0"}]}],
         "max": 1.3,
         "lines": ["Thử nghiệm của Villanueva trên 921 người: truyền hạn chế, ngưỡng Hb 7, giảm tử vong 45 ngày gần một nửa.",
                   "Chảy máu thêm cũng ít hơn, vì truyền nhiều làm tăng áp lực tĩnh mạch cửa.",
                   "Baveno VIII khuyến cáo Hb đích 7 đến 8, cá thể hoá nếu có bệnh tim mạch. Xem trọn bài giảng ở link trong bio nhé!"]},
    ]
    v2 = [
        {"layout": "hook", "kicker": "VỠ GIÃN TĨNH MẠCH", "hook": "3 tiêu chí<br>TIPS sớm", "sub": "Đặt trong 72 giờ, giảm tử vong", "c": "violet",
         "lines": ["Thắt vòng cầm máu xong rồi, vẫn đặt TIPS? Đúng vậy, với ba nhóm người bệnh này."]},
        {"layout": "list", "chapter": "Baveno VIII 5.31", "title": "TIPS sớm khi có một trong ba", "ref": "Baveno VIII 5.31 · Nicoară-Farcău, Hepatology 2024",
         "items": [{"t": "Child-Pugh C 10–13", "d": "", "c": "coral", "at": 0, "n": "1"},
                   {"t": "Child B > 7 + chảy máu hoạt động khi soi", "d": "Child B 7: không có lợi", "c": "amber", "at": 1, "n": "2"},
                   {"t": "HVPG ≥ 20 mmHg", "d": "Trong 72 giờ, lý tưởng < 24 giờ", "c": "violet", "at": 2, "n": "3"}],
         "lines": ["Một: Child-Pugh C từ 10 đến 13 điểm.",
                   "Hai: Child B trên 7 điểm kèm chảy máu hoạt động khi nội soi. Lưu ý, Child B 7 điểm thì không thấy lợi ích.",
                   "Ba: chênh áp tĩnh mạch gan từ 20 trở lên. Đặt trong 72 giờ, lý tưởng dưới 24 giờ, giảm tử vong một năm với tỉ số nguy cơ 0,43. Trọn bài giảng ở link trong bio!"]},
    ]
    v3 = [
        {"layout": "hook", "kicker": "VỠ GIÃN TĨNH MẠCH", "hook": "Tranexamic acid?<br>Không!", "sub": "Bài học từ HALT-IT", "c": "coral",
         "lines": ["Xuất huyết tiêu hoá do vỡ giãn tĩnh mạch, có nên cho tranexamic acid không?"]},
        {"layout": "stats", "chapter": "HALT-IT 2020", "title": "12.009 người, mù đôi", "ref": "HALT-IT, Lancet 2020 · Baveno VIII 5.25", "cols": 1, "h": 330,
         "tiles": [{"tag": "HUYẾT KHỐI TĨNH MẠCH", "v": 1.85, "dec": 2, "pre": "RR ", "l": "Tăng 85% với tranexamic acid", "d": "Tử vong do chảy máu: 3,7% so với 3,8%", "c": "coral", "at": 0}],
         "lines": ["Thử nghiệm HALT-IT trên 12.009 người: tử vong do chảy máu 3,7% so với 3,8%, không khác.",
                   "Nhưng huyết khối tĩnh mạch tăng 85%, co giật cũng tăng.",
                   "Baveno VIII không khuyến cáo tranexamic acid trong chảy máu do giãn tĩnh mạch. Trọn bài giảng ở link trong bio nhé!"]},
    ]
    return [v1, v2, v3]
