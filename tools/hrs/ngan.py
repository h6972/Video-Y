# -*- coding: utf-8 -*-
"""Video ngắn dọc · Hội chứng gan thận. Số liệu lấy từ các phần dài (ban-goc.md hoi-chung-gan-than-2026)."""
KET = " Xem trọn bài giảng ở link trong bio nhé!"


def videos():
    return [
        [{"layout": "hook", "kicker": "HỘI CHỨNG GAN THẬN", "hook": "Xơ gan,<br>creatinin tăng:<br>albumin 2 ngày?", "sub": "Thói quen cũ, tiêu chuẩn mới", "c": "amber",
          "lines": ["Xơ gan cổ trướng, creatinin tăng. Bạn có truyền albumin đủ hai ngày cho mọi người không?"]},
         {"layout": "quiz", "chapter": "Giờ thứ 24", "title": "Bước tiếp theo?", "ref": "ADQI–ICA 2024, Table 1 · ca giả định",
          "case": "Xơ gan cổ trướng, viêm phúc mạc tự phát, không sốc, không thuốc độc thận. Creatinin nền 0,9 → 2,1. Đã kháng sinh, albumin. Giờ 24: 2,2, cặn sạch, siêu âm thận bình thường.", "case_at": 0, "q": "Làm gì tiếp?", "q_at": 0,
          "options": ["Thêm một ngày albumin", "Chẩn đoán hội chứng gan thận ngay", "Lọc máu ngay", "Chờ creatinin > 2,5"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Bù đủ 24 giờ không cải thiện · không có nguyên nhân chính khác",
          "lines": ["Xơ gan cổ trướng, viêm phúc mạc tự phát, không sốc, không thuốc độc thận. Đã kháng sinh và albumin. Sau 24 giờ, creatinin vẫn 2,2, nền là 0,9; cặn nước tiểu sạch, siêu âm thận bình thường.", "Bạn chọn đi.",
                    "Đáp án: chẩn đoán hội chứng gan thận ngay, vì đã bù đủ mà không cải thiện, và không có nguyên nhân chính nào khác. Đồng thuận năm 2024 đánh giá lại sau 24 giờ, và chỉ bù dịch khi có chỉ định. Chờ đủ hai ngày albumin làm trễ điều trị và dễ quá tải." + KET]}],

        [{"layout": "hook", "kicker": "HỘI CHỨNG GAN THẬN", "hook": "Terlipressin:<br>3 thứ phải xem<br>trước khi dùng", "sub": "Thuốc cứu thận, có thể hại phổi", "c": "coral",
          "lines": ["Terlipressin cứu được thận, nhưng cũng có thể làm ngập phổi. Trước khi dùng, bạn phải xem ba thứ."]},
         {"layout": "list", "chapter": "Bảng kiểm", "title": "Trước khi mở lọ", "ref": "AGA 2024, 2022 · Nadim 2024",
          "items": [{"t": "SpO₂ < 90%", "d": "không dùng", "at": 0, "c": "coral"}, {"t": "Quá tải dịch", "d": "xử lý trước, ngừng albumin", "at": 1, "c": "amber"},
                    {"t": "Thiếu máu cục bộ", "d": "tim, ruột, chi, bệnh mạch máu nặng: không dùng", "at": 2, "c": "violet"}],
          "lines": ["Một: ét pê ô hai. Dưới 90%, hoặc khó thở đang nặng lên, thì không dùng.",
                    "Hai: thể tích. Đang quá tải thì ngừng albumin và xử lý quá tải trước.",
                    "Ba: thiếu máu cục bộ. Đau ngực, đau bụng nghi mạc treo, đầu chi tím lạnh, hoặc có bệnh mạch máu nặng thì không dùng. Nhớ ghi điện tâm đồ trước. Riêng suy gan cấp trên mạn độ 3, có hướng dẫn ghi thận trọng, có tổng quan ghi chống chỉ định." + KET]}],

        [{"layout": "hook", "kicker": "THỬ NGHIỆM CONFIRM", "hook": "Cứu được thận,<br>có cứu được<br>mạng?", "sub": "Terlipressin so với giả dược", "c": "violet",
          "lines": ["Một thuốc cứu được quả thận. Vậy nó có cứu được người bệnh không?"]},
         {"layout": "bars", "chapter": "CONFIRM 2021", "title": "Terlipressin trong hội chứng gan thận", "ref": "CONFIRM, NEJM 2021, n = 300",
          "groups": [{"t": "Đảo ngược", "d": "", "at": 0, "c": "teal", "bars": [{"k": "Terlipressin", "v": 32, "lab": "32%"}, {"k": "Giả dược", "v": 17, "lab": "17%"}]},
                     {"t": "Tử vong ngày 90", "d": "", "at": 1, "c": "amber", "bars": [{"k": "Terlipressin", "v": 51, "lab": "51%"}, {"k": "Giả dược", "v": 45, "lab": "45%"}]},
                     {"t": "Tử vong hô hấp", "d": "", "at": 2, "c": "coral", "bars": [{"k": "Terlipressin", "v": 11, "lab": "11%"}, {"k": "Giả dược", "v": 2, "lab": "2%"}]}],
          "max": 72,
          "lines": ["Thử nghiệm CONFIRM, 300 người bị hội chứng gan thận. Terlipressin đảo ngược được 32%, giả dược 17%.",
                    "Nhưng tử vong sau 90 ngày là 51% so với 45%, không giảm.",
                    "Còn tử vong do hô hấp là 11% so với 2%. Vậy dùng để làm gì? Theo người soạn, để đưa người bệnh tới ghép gan, hoặc qua được đợt nhiễm khuẩn, xuất huyết. Chọn đúng người, theo dõi sát phổi." + KET]}],

        [{"layout": "hook", "kicker": "XƠ GAN", "hook": "Albumin<br>cứu thận<br>trong bệnh này", "sub": "Bệnh nào? Bạn đoán thử", "c": "teal",
          "lines": ["Có một bệnh mà truyền albumin vừa cứu thận, vừa giảm tử vong. Bạn đoán ra chưa?"]},
         {"layout": "bars", "chapter": "Sort 1999", "title": "Kháng sinh có thêm albumin", "ref": "Sort, NEJM 1999 · ADQI–ICA 2024",
          "groups": [{"t": "Suy thận", "d": "", "at": 0, "c": "teal", "bars": [{"k": "Có albumin", "v": 10, "lab": "10%"}, {"k": "Không", "v": 33, "lab": "33%"}]},
                     {"t": "Tử vong 3 tháng", "d": "", "at": 1, "c": "blue", "bars": [{"k": "Có albumin", "v": 22, "lab": "22%"}, {"k": "Không", "v": 41, "lab": "41%"}]}],
          "max": 58,
          "lines": ["Đó là viêm phúc mạc nhiễm khuẩn tự phát ở người xơ gan. Thêm albumin vào kháng sinh, suy thận giảm từ 33% xuống 10%.",
                    "Tử vong sau 3 tháng giảm từ 41% xuống 22%. Liều là 1,5 gam mỗi ký ngày đầu, và 1 gam mỗi ký ngày thứ ba. Nhớ xem lại thể tích trước mỗi liều, vì quá tải cũng nguy hiểm." + KET]}],
    ]
