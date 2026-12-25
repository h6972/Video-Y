# -*- coding: utf-8 -*-
"""Video ngắn dọc · Sốc Dengue người lớn. Số liệu lấy từ các phần dài (ban-goc.md soc-sot-xuat-huyet-dengue-2026)."""
KET = " Xem trọn bài giảng ở link trong bio nhé!"


def videos():
    return [
        [{"layout": "hook", "kicker": "SỐT XUẤT HUYẾT DENGUE", "hook": "Huyết áp<br>110/92:<br>bình thường?", "sub": "Ngày 5, vừa hết sốt", "c": "coral",
          "lines": ["Sốt xuất huyết ngày thứ 5, vừa hết sốt. Huyết áp 110 trên 92. Bạn có yên tâm không?"]},
         {"layout": "box", "chapter": "Hiệu áp", "title": "Lấy 110 trừ 92", "ref": "QĐ 3848/2026, tiêu chuẩn sốc Dengue",
          "box": {"tag": "HIỆU ÁP", "t": "110 − 92 = <b>18 mmHg</b><br>≤ 20 là huyết áp kẹt", "at": 0, "c": "coral", "size": 56},
          "notes": [{"tag": "NẮM BÀN TAY", "t": "Lạnh, ẩm?", "at": 1, "c": "amber"}, {"tag": "ÉP ĐẦU NGÓN TAY", "t": "Hồng lại sau &gt; 2 giây?", "at": 1, "c": "violet"}, {"tag": "BẮT MẠCH", "t": "Nhanh, nhẹ?", "at": 1, "c": "blue"}],
          "lines": ["Lấy 110 trừ 92, còn 18. Hiệu áp từ 20 mmHg trở xuống là huyết áp kẹt.",
                    "Giờ nắm bàn tay người bệnh. Lạnh, ẩm, ép đầu ngón tay hơn 2 giây mới hồng lại, mạch nhanh nhẹ: đó là sốc Dengue, dù huyết áp tâm thu còn 110. Đừng chờ tụt huyết áp mới xử trí. Nhưng nếu bàn tay ấm, mạch chậm rõ, tiểu nhiều, thì có thể người bệnh đang hồi phục." + KET]}],

        [{"layout": "hook", "kicker": "SỐC DENGUE", "hook": "Hematocrit<br>giảm rồi:<br>mừng chưa?", "sub": "46% xuống 33%", "c": "amber",
          "lines": ["Đang chống sốc Dengue, hematocrit giảm từ 46 xuống 33%. Tin mừng hay tin xấu?"]},
         {"layout": "list", "chapter": "Ba nghĩa", "title": "Hct giảm có 3 nghĩa", "ref": "Tổng hợp từ QĐ 3848/2026, tr. 22, 25–29, 33–34",
          "items": [{"t": "Chi ấm, tiểu tốt", "d": "đủ dịch: giảm tốc độ, tính ngưng", "at": 0, "c": "teal"}, {"t": "Vẫn còn sốc", "d": "chảy máu: tìm ổ, truyền máu", "at": 1, "c": "coral"},
                    {"t": "Khó thở, tĩnh mạch cổ nổi", "d": "quá tải: ngưng dịch, hỗ trợ hô hấp", "at": 2, "c": "blue"}],
          "lines": ["Tuỳ người bệnh. Nếu chi ấm, tiểu tốt, thì đúng là tin mừng: dịch đã đủ, hãy giảm tốc độ.",
                    "Nếu vẫn còn sốc thì ngược lại, phải nghĩ tới chảy máu. Hỏi phân đen, hỏi ra máu âm đạo, siêu âm bụng, và chuẩn bị máu.",
                    "Còn nếu khó thở, tĩnh mạch cổ nổi, thì máu đang bị pha loãng vì thừa dịch. Ngưng dịch. Cùng một con số, ba cách xử trí khác nhau, nên đừng bao giờ đọc hematocrit một mình." + KET]}],

        [{"layout": "hook", "kicker": "TIỂU CẦU 15 G/L", "hook": "Không chảy máu:<br>có cần truyền<br>tiểu cầu?", "sub": "372 người lớn đã trả lời", "c": "violet",
          "lines": ["Sốt xuất huyết, tiểu cầu còn 15 G/L, không chảy máu. Có cần truyền tiểu cầu không?"]},
         {"layout": "bars", "chapter": "Lancet 2017", "title": "Truyền dự phòng có lợi không?", "ref": "Lye, Lancet 2017 · tiểu cầu ≤ 20 G/L",
          "groups": [{"t": "Chảy máu", "d": "tới ngày 7", "at": 0, "c": "teal", "bars": [{"k": "Truyền", "v": 21, "lab": "21%"}, {"k": "Không", "v": 26, "lab": "26%"}]},
                     {"t": "Biến cố", "d": "số ca", "at": 1, "c": "coral", "bars": [{"k": "Truyền", "v": 13, "lab": "13"}, {"k": "Không", "v": 2, "lab": "2"}]}],
          "max": 40,
          "lines": ["Một thử nghiệm trên 372 người lớn đã trả lời. Chảy máu gặp ở 21% nhóm truyền và 26% nhóm không truyền, khác biệt không có ý nghĩa thống kê.",
                    "Còn biến cố bất lợi thì 13 ca so với 2 ca. Vì vậy hướng dẫn quốc tế không gợi ý truyền chỉ vì con số thấp. Truyền khi chảy máu nặng, hoặc cần mổ, làm thủ thuật. Dưới 5 G/L thì Bộ Y tế cho xem xét từng trường hợp." + KET]}],

        [{"layout": "hook", "kicker": "SỐC DENGUE", "hook": "Khi nào<br>phải DỪNG<br>truyền dịch?", "sub": "Thêm một chai có thể gây phù phổi", "c": "teal",
          "lines": ["Trong sốc Dengue, biết lúc dừng dịch quan trọng không kém biết lúc truyền. Vậy khi nào phải dừng?"]},
         {"layout": "quiz", "chapter": "Giờ thứ 30", "title": "Truyền tiếp hay dừng?", "ref": "Ca giả định · QĐ 3848/2026, tr. 25",
          "case": "Nữ 26 tuổi, ngày 6–7, đã ra sốc. Huyết áp 110/92. Bàn tay ấm, mạch 64 rõ, tiểu 2 ml/kg/giờ, Hct 36%.", "case_at": 0, "q": "Bạn chọn gì?", "q_at": 0,
          "options": ["Cao phân tử vì hiệu áp 18", "Ngưng dịch, theo dõi", "Truyền máu", "Noradrenalin"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Chi ấm + mạch chậm rõ + tiểu nhiều = hồi phục",
          "lines": ["Ngày 6 đến 7, đã ra sốc. Huyết áp 110 trên 92. Nhưng bàn tay ấm, mạch 64, rõ, tiểu nhiều, hematocrit 36%.", "Bạn chọn đi.",
                    "Đáp án: ngưng dịch, lưu kim và theo dõi. Hiệu áp hẹp, nhưng chi ấm, mạch chậm rõ, tiểu nhiều cho thấy huyết tương đang trở về lòng mạch. Truyền thêm lúc này là đẩy người bệnh vào phù phổi." + KET]}],
    ]
