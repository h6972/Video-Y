# -*- coding: utf-8 -*-
"""Video ngắn dọc · Sốc phản vệ (8 video, 2 mỗi phần). Số liệu lấy từ các phần dài (ban-goc.md soc-phan-ve-2026, đã kiểm liều)."""

END = "Xem trọn bài giảng ở link trong bio nhé!"


def videos():
    return [
        # P1 – không có ban da
        [{"layout": "hook", "kicker": "SỐC PHẢN VỆ", "hook": "Không mề đay<br>thì không phải<br>phản vệ?", "sub": "GA²LEN 2024 · NAP6", "c": "coral",
          "lines": ["Tụt huyết áp, khò khè ngay sau truyền kháng sinh, nhưng không có mề đay. Bạn có nghĩ tới phản vệ không?"]},
         {"layout": "list", "chapter": "Không có da", "title": "Không có ban da vẫn là phản vệ", "ref": "GA²LEN 2024, tr. 409–410 · WAO 2020, tr. 7 · NAP6, tr. 6",
          "items": [{"t": "Da vắng ở 10–20% ca", "d": "Chu phẫu: ban da chỉ 56,4%", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Dị nguyên đã biết + hô hấp hoặc tim mạch", "d": "Đủ tiêu chuẩn, không cần da", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Adrenaline không chờ đủ tiêu chuẩn", "d": "Tiêm bắp 0,5 mg ngay khi nghi ngờ", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Có. Biểu hiện da vắng ở 10 đến 20% ca, và trong phòng mổ ban da chỉ gặp ở khoảng một nửa.",
                    "Theo GA²LEN 2024, sau tiếp xúc dị nguyên đã biết, chỉ cần tổn thương hô hấp hoặc tim mạch là đủ.",
                    "Và adrenaline không cần chờ đủ tiêu chuẩn: tiêm bắp 0,5 mi li gam ngay khi nghi ngờ. " + END]}],

        # P1 – tư thế
        [{"layout": "hook", "kicker": "TƯ THẾ", "hook": "Đỡ người bệnh<br>ngồi dậy<br>có sao không?", "sub": "Pumphrey · RCUK 2021", "c": "amber",
          "lines": ["Người bệnh phản vệ vừa đỡ hơn, bạn đỡ họ ngồi dậy cho dễ thở. Có nguy hiểm không?"]},
         {"layout": "stats", "chapter": "Tư thế", "title": "Đứng dậy có thể gây đột tử", "ref": "Pumphrey 2003, theo Oh's, pdf 3907 · RCUK 2021, tr. 19, 26",
          "tiles": [{"tag": "PUMPHREY 2003", "v": 10, "suf": "/38", "l": "Ca tử vong đột tử sau khi đứng dậy", "d": "Thất đã rỗng do thoát dịch, giãn mạch", "c": "coral", "at": 0}],
          "cols": 1, "h": 330,
          "lines": ["Có. Trong loạt của Pumphrey, 10 trên 38 ca tử vong ngoài viện đột tử ngay sau khi chuyển sang tư thế đứng.",
                    "Sốc phản vệ có thể làm mất tới 35% thể tích máu trong 10 phút. Thất đã rỗng, đứng dậy làm hồi lưu sụp hẳn.",
                    "Hãy để nằm phẳng, kê chân; khó thở thì nửa nằm; thai phụ nằm nghiêng trái. " + END]}],

        # P2 – tiêm bắp
        [{"layout": "hook", "kicker": "ADRENALINE", "hook": "Tiêm bắp<br>bao nhiêu,<br>tiêm ở đâu?", "sub": "RCUK 2021", "c": "teal",
          "lines": ["Phản vệ ở người lớn: adrenaline tiêm bắp bao nhiêu, tiêm ở đâu?"]},
         {"layout": "list", "chapter": "Tiêm bắp", "title": "Adrenaline tiêm bắp người lớn", "ref": "RCUK 2021, tr. 28–29 · TT51/2017, tr. 81",
          "items": [{"t": "0,5 mg = 0,5 mL ống 1 mg/mL", "d": "Nhắc lại sau 5 phút nếu không cải thiện", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Mặt trước ngoài 1/3 giữa đùi", "d": "Kể cả khi đã có đường tĩnh mạch", "at": 1, "c": "teal", "n": "2"},
                    {"t": "Thông tư 51: 0,5–1 mg", "d": "Nhắc mỗi 3–5 phút", "at": 2, "c": "blue", "n": "3"}],
          "lines": ["Theo RCUK 2021: 0,5 mi li gam, tức 0,5 mi li lít ống 1 mi li gam mỗi mi li lít, nhắc lại sau 5 phút nếu không cải thiện.",
                    "Tiêm vào mặt trước ngoài một phần ba giữa đùi, kể cả khi người bệnh đã có đường tĩnh mạch.",
                    "Thông tư 51 của Việt Nam dùng 0,5 đến 1 mi li gam, nhắc mỗi 3 đến 5 phút. " + END]}],

        # P2 – truyền, đừng bolus
        [{"layout": "hook", "kicker": "ADRENALINE TĨNH MẠCH", "hook": "Hai liều<br>không đỡ:<br>bolus 1 mg?", "sub": "RCUK 2021 · Pumphrey 2000", "c": "coral",
          "lines": ["Hai liều tiêm bắp không đỡ. Bạn có tiêm bolus adrenaline tĩnh mạch không?"]},
         {"layout": "box", "chapter": "Truyền", "title": "Truyền, đừng bolus", "ref": "RCUK 2021, tr. 37 · Dodd 2021, tr. 89",
          "box": {"tag": "RCUK 2021", "t": "<b>1 mg trong 100 mL</b> (10 µg/mL)<br>khởi đầu <b>0,5–1 mL/kg/giờ</b>", "at": 0, "c": "teal", "size": 34},
          "notes": [{"tag": "BOLUS TM", "t": "Tăng 13% quá liều, 8% biến cố tim mạch so với tiêm bắp", "at": 1, "c": "coral"},
                    {"tag": "NGOẠI LỆ", "t": "Ngừng tim · người có kinh nghiệm chờ truyền: 50 µg", "at": 2, "c": "amber"}],
          "lines": ["Không. Hãy gọi hồi sức và truyền adrenaline liều thấp: 1 mi li gam trong 100 mi li lít, khởi đầu 0,5 đến 1 mi li lít mỗi ký mỗi giờ. Người 60 ký nặng: 60 mi li lít mỗi giờ.",
                    "Bolus tĩnh mạch làm tăng 13% quá liều và 8% biến cố tim mạch.",
                    "Bolus chỉ dành cho ngừng tim, hoặc người có kinh nghiệm tiêm 50 mi crô gam khi chờ truyền. " + END]}],

        # P3 – chu phẫu
        [{"layout": "hook", "kicker": "PHẢN VỆ TRONG MỔ", "hook": "Huyết áp<br>tâm thu 45:<br>làm gì?", "sub": "RCUK chu phẫu 2024", "c": "coral",
          "lines": ["Sau khởi mê, áp lực đường thở tăng vọt, huyết áp tâm thu còn 45 dù đã adrenaline và dịch. Bạn làm gì?"]},
         {"layout": "list", "chapter": "Chu phẫu", "title": "Phản vệ chu phẫu", "ref": "RCUK chu phẫu 2024, tr. 535–536 · NAP6, tr. 5–6",
          "items": [{"t": "Nhận diện", "d": "Tụt HA ± áp lực đường thở tăng · da thường vắng", "at": 0, "c": "amber", "n": "1"},
                    {"t": "Adrenaline TM 50 µg + dịch 500–1.000 mL", "d": "Hàng đầu khi đang gây mê", "at": 1, "c": "teal", "n": "2"},
                    {"t": "HA tâm thu < 50 mmHg → ép tim", "d": "Dù đã adrenaline và dịch", "at": 2, "c": "coral", "n": "3"}],
          "lines": ["Trong gây mê, phản vệ là tụt huyết áp, có thể kèm áp lực đường thở tăng đột ngột, và thường chưa có ban da.",
                    "Thuốc hàng đầu là adrenaline tĩnh mạch 50 mi crô gam, kèm 500 đến 1.000 mi li lít tinh thể.",
                    "Và huyết áp tâm thu dưới 50 dù đã adrenaline và dịch thì bắt đầu ép tim ngay. " + END]}],

        # P3 – chẹn beta, glucagon
        [{"layout": "hook", "kicker": "PHẢN VỆ KHÁNG TRỊ", "hook": "Đang dùng<br>chẹn beta:<br>thêm gì?", "sub": "RCUK 2021 · Francuzik 2019", "c": "violet",
          "lines": ["Người dùng chẹn beta bị phản vệ, đã truyền adrenaline và ba lít dịch mà vẫn tụt áp. Thêm thuốc gì?"]},
         {"layout": "box", "chapter": "Glucagon", "title": "Glucagon", "ref": "RCUK 2021, tr. 39, 57 · Francuzik 2019, tr. 7 · TT51/2017, tr. 83",
          "box": {"tag": "RCUK 2021", "t": "<b>Glucagon 1 mg TM</b><br>nhắc lại hoặc truyền 1–2 mg/giờ", "at": 0, "c": "violet", "size": 34},
          "notes": [{"tag": "CƠ CHẾ", "t": "Hoạt hoá adenylyl cyclase, không qua thụ thể beta", "at": 1, "c": "teal"},
                    {"tag": "LƯU Ý", "t": "Hay gây nôn: bảo vệ đường thở", "at": 2, "c": "amber"}],
          "lines": ["Glucagon: 1 mi li gam tĩnh mạch, nhắc lại hoặc truyền 1 đến 2 mi li gam mỗi giờ.",
                    "Glucagon hoạt hoá adenylyl cyclase mà không cần thụ thể beta, nên vẫn tác dụng khi bị chẹn beta. Vậy mà trong sổ bộ châu Âu, 6 ca kháng trị dùng chẹn beta không ai được glucagon.",
                    "Thuốc hay gây nôn, nhớ bảo vệ đường thở. " + END]}],

        # P4 – corticoid
        [{"layout": "hook", "kicker": "CORTICOID", "hook": "Corticoid<br>cứu được<br>sốc phản vệ?", "sub": "ERC 2025 · Cochrane", "c": "coral",
          "lines": ["Sốc phản vệ: methylprednisolon và kháng histamin tiêm tĩnh mạch đầu tiên. Đúng không?"]},
         {"layout": "list", "chapter": "Corticoid", "title": "Không phải thuốc cấp cứu", "ref": "ERC 2025, tr. 16 · RCUK 2021, tr. 32–33 · JTFPP 2020",
          "items": [{"t": "ERC 2025: không dùng corticoid thường quy", "d": "Không đảo ngược sốc hay tắc đường thở", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Kháng H1 TM nhanh gây tụt HA", "d": "Cetirizine uống sau khi ổn định", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Không phòng được phản ứng hai pha", "d": "Dùng trước có thể làm chậm adrenaline", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Sai. Hội đồng Hồi sức châu Âu 2025 khuyến cáo không dùng corticoid thường quy: thuốc không đảo ngược sốc hay tắc nghẽn đường thở.",
                    "Kháng histamin tiêm tĩnh mạch nhanh còn gây tụt áp; nếu còn ngứa sau khi ổn định, dùng cetirizine uống.",
                    "Cả hai không phòng được phản ứng hai pha. Thuốc cấp cứu duy nhất là adrenaline. " + END]}],

        # P4 – hai pha
        [{"layout": "hook", "kicker": "PHẢN ỨNG HAI PHA", "hook": "Đã hết<br>triệu chứng:<br>về nhà được chưa?", "sub": "Lee 2015 · RCUK 2021", "c": "amber",
          "lines": ["Phản vệ đã hết triệu chứng. Người bệnh muốn về. Bạn giữ lại bao lâu?"]},
         {"layout": "stats", "chapter": "Hai pha", "title": "Phản ứng hai pha", "ref": "Lee 2015, tr. 4 · RCUK 2021, tr. 42–43 · TT51/2017, tr. 80",
          "tiles": [{"tag": "TẦN SUẤT", "v": 4.6, "dec": 1, "suf": "%", "l": "Phản vệ có pha hai", "d": "", "c": "amber", "at": 0},
                    {"tag": "TRUNG VỊ", "v": 11, "suf": " giờ", "l": "Thời điểm xuất hiện", "d": "0,2–72 giờ", "c": "coral", "at": 0}],
          "cols": 1, "h": 520,
          "lines": ["Khoảng 4,6% phản vệ có pha hai, xuất hiện trung vị 11 giờ sau, có khi tới 72 giờ.",
                    "RCUK phân tầng: 2 giờ nếu đáp ứng tốt với một liều; ít nhất 6 giờ nếu cần hai liều; ít nhất 12 giờ nếu cần hơn hai liều hoặc có hen nặng.",
                    "Thông tư 51 yêu cầu theo dõi ít nhất 24 giờ cho mọi ca. " + END]}],
    ]
