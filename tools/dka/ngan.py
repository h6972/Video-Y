# -*- coding: utf-8 -*-
"""Video ngắn dọc · Toan ceton và tăng áp lực thẩm thấu. Số liệu lấy từ các phần dài (chuyen-de/md dka-hhs-2026, đã kiểm)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "TOAN CETON", "hook": "Glucose 9,5:<br>loại trừ DKA<br>được chưa?", "sub": "Đồng thuận 2024 · ADA 2026", "c": "coral",
          "lines": ["Người bệnh đái tháo đường, toan, glucose chỉ 9,5. Bạn có dám loại trừ toan ceton không?"]},
         {"layout": "list", "chapter": "DKA bình đường huyết", "title": "Glucose bình thường không loại trừ DKA", "ref": "Umpierrez 2024 · ADA 2026 · Fralick 2017",
          "items": [{"t": "Tiêu chuẩn: glucose ≥ 11,1 <b>hoặc đã biết ĐTĐ</b>", "d": "kèm β-OHB ≥ 3,0 và toan", "at": 0, "c": "coral", "n": "1"},
                    {"t": "~10% DKA có glucose &lt; 11,1", "d": "35% ở loạt ca do thuốc ức chế SGLT2", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Xử trí: dextrose ngay từ đầu", "d": "glucose 10% 125 mL/giờ + insulin 0,1 đv/kg/giờ", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Không. Tiêu chuẩn mới là glucose từ 11,1 hoặc đã biết đái tháo đường, kèm beta hydroxybutyrat từ 3,0 và toan.",
                    "Khoảng 10% DKA có glucose dưới 11,1, và ở người dùng thuốc ức chế SGLT2, con số này là 35%.",
                    "Xử trí: ngừng thuốc, bù dịch, và truyền glucose 10% ngay từ đầu cùng insulin. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "KALI TRONG DKA", "hook": "Kali 3,2:<br>truyền insulin<br>ngay không?", "sub": "Đồng thuận 2024 · JBDS 2022", "c": "amber",
          "lines": ["DKA nặng, kali 3,2. Bạn có truyền insulin ngay không?"]},
         {"layout": "quiz", "chapter": "Tình huống", "title": "DKA nặng, kali 3,2", "ref": "Umpierrez 2024 · JBDS-DKA 2022",
          "case": "60 kg, pH 6,98, HCO₃⁻ 5, β-OHB 6,8, kali 3,2 mmol/L.", "case_at": 0,
          "q": "Làm gì trước?", "q_at": 0,
          "options": ["Insulin 6 đv/giờ ngay", "Liều nạp insulin TM rồi truyền", "Dịch + KCl 10–20 mmol/giờ, hoãn insulin tới K &gt; 3,5", "Bicarbonat trước"],
          "answer": 2, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Insulin đẩy kali vào tế bào · K &lt; 3,5: hoãn insulin, bù kali có monitor",
          "lines": ["Người bệnh 60 ký, pH 6,98, bicarbonat 5, kali 3,2.", "Bạn chọn đi.",
                    "Đáp án là bù dịch và kali clorid 10 đến 20 mi li mol mỗi giờ, hoãn insulin tới khi kali trên 3,5. Insulin đẩy kali vào tế bào, và kali từ 2,5 trở xuống liên quan tử vong. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "INSULIN TRONG DKA", "hook": "Glucose xuống 13:<br>ngừng insulin?", "sub": "JBDS 2022 · Đồng thuận 2024", "c": "teal",
          "lines": ["Đang truyền insulin cho DKA, glucose xuống 13. Ngừng insulin được chưa?"]},
         {"layout": "box", "chapter": "Glucose dưới 14", "title": "Giữ insulin, thêm đường", "ref": "JBDS-DKA 2022 · Umpierrez 2024 · Sharma 2025 (DEKODE)",
          "box": {"tag": "KHI GLUCOSE &lt; 14 mmol/L", "t": "<b>Glucose 10% 125 mL/giờ</b> song song<br>insulin giảm còn <b>0,05 đv/kg/giờ</b>", "at": 0, "c": "teal", "size": 34},
          "notes": [{"tag": "VÌ SAO", "t": "Ceton còn cao: ngừng insulin thì DKA dội ngược", "at": 0, "c": "coral"},
                    {"tag": "DEKODE", "t": "Chỉ 29% số đợt được giảm insulin", "at": 1, "c": "amber"}],
          "lines": ["Chưa. Glucose hạ trước, ceton hết sau. Ngừng insulin lúc này, DKA sẽ dội ngược. Cách đúng là truyền glucose 10% 125 mi li lít mỗi giờ song song, và giảm insulin còn 0,05 đơn vị mỗi ký mỗi giờ.",
                    "Kiểm toán DEKODE cho thấy chỉ 29% số đợt được giảm insulin. Insulin chỉ ngừng khi ceton dưới 0,6 và đã tiêm dưới da chồng lấp. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "TĂNG ÁP LỰC THẨM THẤU", "hook": "HHS:<br>hạ nhanh<br>bao nhiêu là đủ?", "sub": "JBDS-HHS 2022", "c": "violet",
          "lines": ["Người bệnh HHS, áp lực thẩm thấu 363. Bạn được phép hạ nhanh tới mức nào?"]},
         {"layout": "list", "chapter": "Mục tiêu tốc độ", "title": "Hạ chậm, có kiểm soát", "ref": "JBDS-HHS 2022, tr. 5–7",
          "items": [{"t": "Áp lực thẩm thấu: giảm 3–8 mOsm/kg mỗi giờ", "d": "não đã thích nghi với ưu trương", "at": 0, "c": "violet", "n": "1"},
                    {"t": "Natri: giảm ≤ 10 mmol/L trong 24 giờ", "d": "natri tăng nhẹ lúc đầu là bình thường", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Dịch trước, insulin 0,05 đv/kg/giờ", "d": "heparin dự phòng · đệm gót chân", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Theo JBDS: áp lực thẩm thấu giảm 3 đến 8 mỗi giờ, không hơn.",
                    "Natri giảm không quá 10 trong 24 giờ. Và khi glucose giảm, natri tăng nhẹ là điều được chờ đợi, không phải lý do đổi sang dịch nhược trương.",
                    "Dịch trước, insulin liều thấp 0,05, kèm heparin dự phòng. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
