# -*- coding: utf-8 -*-
"""Video ngắn dọc · Biến chứng của nhiễm khuẩn huyết. Số liệu lấy từ các phần dài (ban-goc.md bien-chung-sepsis-2026)."""
KET = " Xem trọn bài giảng ở link trong bio nhé!"
K = "BIẾN CHỨNG NHIỄM KHUẨN HUYẾT"


def videos():
    return [
        [{"layout": "hook", "kicker": K, "hook": "Lúc vào<br>LVEF 55%,<br>nay còn 32%?", "sub": "Tim không đột ngột hỏng", "c": "coral",
          "lines": ["Sốc nhiễm khuẩn, siêu âm lúc vào tim bóp tốt. Vài giờ sau, bóp kém hẳn. Chuyện gì vậy?"]},
         {"layout": "list", "chapter": "Siêu âm lại", "title": "Vận mạch làm lộ tim yếu", "ref": "Sato, CHEST 2025 · Zakynthinos · ca giả định",
          "items": [{"t": "Trước vận mạch", "d": "mạch giãn, tim bóp dễ, trông rất tốt", "at": 0, "c": "blue"}, {"t": "Sau vận mạch", "d": "hậu tải trở lại, suy co bóp lộ ra", "at": 1, "c": "coral"},
                    {"t": "Siêu âm lại", "d": "khi huyết áp đạt đích · đo cả VTI", "at": 2, "c": "teal"}],
          "lines": ["Lúc mới sốc, mạch giãn, tim bóp vào khoảng trống nên trông rất khoẻ.",
                    "Khi noradrenalin nâng huyết áp lên, tim phải làm việc thật, và chỗ yếu lộ ra.",
                    "Vì vậy, huyết áp đạt đích rồi thì siêu âm lại, đo cả VTI. Dưới 14 xăng ti mét là gợi ý cung lượng thấp. Một lần siêu âm bình thường lúc vào không loại trừ được bệnh cơ tim nhiễm khuẩn." + KET]}],

        [{"layout": "hook", "kicker": K, "hook": "Sốc nhiễm khuẩn,<br>nhịp 130:<br>chẹn beta?", "sub": "Thử nghiệm STRESS-L", "c": "amber",
          "lines": ["Sốc nhiễm khuẩn, nhịp tim 130. Bạn có muốn hạ nhịp bằng chẹn beta không?"]},
         {"layout": "bars", "chapter": "STRESS-L 2023", "title": "Landiolol trong sốc nhiễm khuẩn", "ref": "STRESS-L, JAMA 2023, n = 126, dừng sớm · SSC 2026",
          "groups": [{"t": "Tử vong 28 ngày", "d": "P = 0,16", "at": 0, "c": "amber", "bars": [{"k": "Landiolol", "v": 37.1, "lab": "37,1%"}, {"k": "Thường quy", "v": 25.4, "lab": "25,4%"}]},
                     {"t": "Biến cố nặng", "d": "P = 0,006", "at": 1, "c": "coral", "bars": [{"k": "Landiolol", "v": 25.4, "lab": "25,4%"}, {"k": "Thường quy", "v": 6.4, "lab": "6,4%"}]}],
          "max": 56,
          "lines": ["Một thử nghiệm ở Anh đã làm vậy. Tử vong 28 ngày 37% so với 25%, khác biệt chưa có ý nghĩa.",
                    "Nhưng biến cố nặng thì tăng rõ, 25% so với 6%. Thử nghiệm phải dừng sớm.",
                    "Nhịp nhanh thường là cách cơ thể giữ cung lượng. Hướng dẫn 2026 gợi ý không dùng chẹn beta để điều trị sốc nhiễm khuẩn. Hãy tìm nguyên nhân trước: đau, sốt, thiếu dịch, thiếu máu, rung nhĩ." + KET]}],

        [{"layout": "hook", "kicker": K, "hook": "Fibrinogen<br>bình thường,<br>loại được DIC?", "sub": "Câu trả lời làm nhiều người bất ngờ", "c": "teal",
          "lines": ["Nhiễm khuẩn huyết, tiểu cầu giảm, nhưng fibrinogen bình thường. Có loại được DIC không?"]},
         {"layout": "quiz", "chapter": "Chấm điểm", "title": "DIC hay không?", "ref": "ISTH 2025, tr. 3 · BCSH 2009 · ca giả định",
          "case": "Nhiễm khuẩn huyết. Tiểu cầu 84. D-dimer gấp 8 lần. PT dài thêm 5 giây. Fibrinogen 3,2 g/L.", "case_at": 0, "q": "Kết luận?", "q_at": 0,
          "options": ["Loại DIC vì fibrinogen bình thường", "Overt DIC", "Chưa kết luận được", "Truyền fibrinogen ngay"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "1 + 3 + 1 + 0 = 5 điểm · ngưỡng ≥ 5",
          "lines": ["Tiểu cầu 84, D-dimer gấp 8 lần giới hạn trên, thời gian prothrombin dài thêm 5 giây, fibrinogen 3,2 gam mỗi lít.", "Bạn chọn đi.",
                    "Đáp án: đây là overt DIC. Tiểu cầu 1 điểm, D-dimer 3 điểm, PT 1 điểm, đủ 5 điểm. Fibrinogen tăng theo phản ứng viêm, nên độ nhạy của fibrinogen thấp chỉ 28%. Và điều trị chính là tìm ổ nhiễm, không phải truyền cho đẹp con số." + KET]}],

        [{"layout": "hook", "kicker": K, "hook": "Đầu mũi tím,<br>da vân lưới:<br>còn vài giờ", "sub": "Huyết áp có thể vẫn đẹp", "c": "coral",
          "lines": ["Sốt, đầu mũi tím, gối nổi vân lưới, mà huyết áp vẫn đẹp. Đừng yên tâm, bạn chỉ có vài giờ."]},
         {"layout": "list", "chapter": "Ban xuất huyết tối cấp", "title": "Ba việc làm ngay", "ref": "Bendapudi, Blood 2025 · ý kiến chuyên gia",
          "items": [{"t": "Kháng sinh ngay", "d": "nghĩ não mô cầu, phế cầu · cách ly giọt bắn", "at": 0, "c": "coral"}, {"t": "Lấy máu trước huyết tương", "d": "protein C, antithrombin", "at": 1, "c": "violet"},
                    {"t": "Gọi huyết học, tuyến trên", "d": "không chờ da hoại tử", "at": 2, "c": "amber"}],
          "lines": ["Đây có thể là ban xuất huyết tối cấp, tử vong khoảng 60%. Một: kháng sinh ngay, nghĩ tới não mô cầu và phế cầu, cách ly giọt bắn.",
                    "Hai: lấy máu đo protein C và antithrombin trước khi truyền huyết tương.",
                    "Ba: gọi huyết học và tuyến trên ngay lúc nghi. Lactate rất cao mà huyết áp chưa tụt là dấu hiệu báo động. Da có thể hoại tử chỉ trong 24 đến 48 giờ." + KET]}],

        [{"layout": "hook", "kicker": K, "hook": "Lơ mơ,<br>giật cơ:<br>do thuốc nào?", "sub": "Một kháng sinh rất quen", "c": "violet",
          "lines": ["Nằm hồi sức ngày thứ năm, người bệnh bỗng lơ mơ, giật cơ. Thủ phạm có thể là kháng sinh bạn đang dùng."]},
         {"layout": "quiz", "chapter": "Tình huống", "title": "Thuốc nào?", "ref": "Sonneville, tổng quan bệnh não do nhiễm khuẩn huyết · ca giả định",
          "case": "Viêm phổi, creatinin 1,0 → 3,1 mg/dL. Kháng sinh ngày thứ 5, chưa chỉnh liều. CT não, đường huyết, natri bình thường.", "case_at": 0, "q": "Nghi thuốc nào nhất?", "q_at": 0,
          "options": ["Vancomycin", "Cefepime", "Azithromycin", "Fluconazole"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Khoảng ngày 4 + suy thận + giật cơ",
          "lines": ["Viêm phổi, creatinin từ 1 lên 3,1, kháng sinh chưa chỉnh liều theo thận. Phim não, đường huyết, natri đều bình thường.", "Bạn chọn đi.",
                    "Đáp án là cefepime. Suy thận, dùng thuốc khoảng bốn ngày, lơ mơ kèm giật cơ. Hãy làm điện não đồ, vì 28% có co giật mà không giật tay chân. Giảm liều hoặc đổi thuốc, thường cải thiện sau khoảng ba ngày." + KET]}],
    ]
