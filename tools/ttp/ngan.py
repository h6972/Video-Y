# -*- coding: utf-8 -*-
"""Video ngắn dọc · Thuyên tắc phổi cấp. Số liệu lấy từ các phần dài đã kiểm."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "THUYÊN TẮC PHỔI", "hook": "78 tuổi,<br>D-dimer 650:<br>có cần chụp?", "sub": "Ngưỡng D-dimer theo tuổi", "c": "teal",
          "lines": ["Cụ 78 tuổi, nghi thuyên tắc phổi, D-dimer 650. Bạn có chụp cắt lớp không?"]},
         {"layout": "quiz", "chapter": "ADJUST-PE", "title": "Ngưỡng theo tuổi", "ref": "Righini 2014 · AHA/ACC 2026 (2a, B-R)",
          "case": "Xác suất lâm sàng không cao. D-dimer 650 µg/L.", "case_at": 0, "q": "Ngưỡng D-dimer của người 78 tuổi?", "q_at": 0,
          "options": ["500 µg/L", "780 µg/L", "1000 µg/L", "Không dùng D-dimer"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Tuổi × 10 từ 50 tuổi · 650 < 780 → loại trừ, không cần chụp",
          "lines": ["Nếu xác suất lâm sàng không cao, ngưỡng D-dimer là tuổi nhân 10.", "Bạn tính thử.",
                    "78 nhân 10 là 780. 650 dưới ngưỡng, nên loại trừ mà không cần chụp. Thử nghiệm ADJUST-PE cho thấy ở người từ 75 tuổi, cách này tăng tỷ lệ được loại trừ từ 6,4% lên 29,7%. Xem trọn bài giảng ở link trong bio nhé!"]}],
        [{"layout": "hook", "kicker": "THUYÊN TẮC PHỔI", "hook": "Huyết áp 110<br>vẫn là sốc?", "sub": "Sốc huyết áp bình thường · nhóm D2", "c": "coral",
          "lines": ["Thuyên tắc phổi, huyết áp tâm thu 110. Bạn yên tâm chưa?"]},
         {"layout": "stats", "chapter": "AHA/ACC 2026", "title": "Sốc huyết áp bình thường", "ref": "AHA/ACC 2026 · sổ bộ FLASH",
          "tiles": [{"tag": "FLASH", "v": 34, "suf": "%", "l": "Huyết áp bình thường nhưng giảm tưới máu", "d": "Lactate > 2 · nước tiểu < 720 mL/24 giờ · creatinin tăng", "c": "coral", "at": 0},
                    {"tag": "NHÓM C3", "v": 80, "pre": "MAP < ", "l": "Tín hiệu cần leo thang (2a)", "d": "", "c": "amber", "at": 1}],
          "cols": 1, "h": 330,
          "lines": ["Trong sổ bộ FLASH, 34% người thuyên tắc phổi huyết áp bình thường đã có giảm tưới máu: lactate trên 2, nước tiểu ít, creatinin tăng. AHA/ACC 2026 gọi đây là sốc huyết áp bình thường, nhóm D2.",
                    "Ở nhóm C3, huyết áp trung bình dưới 80 là tín hiệu cần leo thang điều trị. Đừng chỉ nhìn huyết áp tâm thu. Xem trọn bài giảng ở link trong bio nhé!"]}],
        [{"layout": "hook", "kicker": "THUYÊN TẮC PHỔI", "hook": "Kháng phospholipid:<br>đừng dùng<br>rivaroxaban", "sub": "Thử nghiệm TRAPS", "c": "violet",
          "lines": ["Thuyên tắc phổi ở người hội chứng kháng phospholipid ba dương tính. Có dùng thuốc chống đông uống trực tiếp được không?"]},
         {"layout": "bars", "chapter": "TRAPS", "title": "Rivaroxaban so với warfarin", "ref": "Pengo 2018 (TRAPS) · AHA/ACC 2026 (1, A)",
          "groups": [{"t": "Huyết khối, chảy máu lớn, tử vong mạch máu", "d": "HR 6,7 · dừng sớm", "at": 0, "c": "coral", "bars": [{"k": "Rivaroxaban", "v": 19, "lab": "19%"}, {"k": "Warfarin", "v": 3, "lab": "3%"}]}],
          "max": 24,
          "lines": ["Thử nghiệm TRAPS trên 120 người ba dương tính phải dừng sớm: biến cố 19% với rivaroxaban, so với 3% với warfarin, và 7 ca huyết khối động mạch so với 0.",
                    "AHA/ACC khuyến cáo kháng vitamin K, mức một. Xem trọn bài giảng ở link trong bio nhé!"]}],
        [{"layout": "hook", "kicker": "THUYÊN TẮC PHỔI", "hook": "Chống đông<br>kéo dài:<br>giảm liều được không?", "sub": "Thử nghiệm RENOVE 2025", "c": "amber",
          "lines": ["Thuyên tắc phổi không rõ yếu tố khởi phát, phải chống đông lâu dài. Có giảm liều được không?"]},
         {"layout": "bars", "chapter": "RENOVE", "title": "Liều giảm so với liều đủ", "ref": "Couturaud 2025 (RENOVE), Lancet",
          "groups": [{"t": "Tái phát", "d": "Chưa chứng minh không kém hơn", "at": 0, "c": "teal", "bars": [{"k": "Liều giảm", "v": 2.2, "lab": "2,2%"}, {"k": "Liều đủ", "v": 1.8, "lab": "1,8%"}]},
                     {"t": "Chảy máu lớn hoặc có ý nghĩa", "d": "HR 0,61", "at": 1, "c": "amber", "bars": [{"k": "Liều giảm", "v": 9.9, "lab": "9,9%"}, {"k": "Liều đủ", "v": 15.2, "lab": "15,2%"}]}],
          "max": 18,
          "lines": ["Thử nghiệm RENOVE trên 2768 người: liều giảm, tức apixaban 2,5 mi li gam hai lần mỗi ngày hoặc rivaroxaban 10 mi li gam mỗi ngày, cho tái phát 2,2% so với 1,8%, chưa chứng minh chính thức không kém hơn.",
                    "Nhưng chảy máu giảm rõ, 9,9% so với 15,2%. Liều giảm ít chảy máu hơn chắc chắn. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
