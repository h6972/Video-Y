# -*- coding: utf-8 -*-
"""Video ngắn dọc · Ngộ độc thuốc ức chế cholinesterase. Số liệu lấy từ các phần dài (ban-goc.md ngo-doc-uc-che-cholinesterase-2026, đã kiểm chéo)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "NGỘ ĐỘC PHOSPHO HỮU CƠ", "hook": "Atropine:<br>tiêm nhắc<br>hay nhân đôi?", "sub": "RCT Abedin 2012", "c": "coral",
          "lines": ["Ngộ độc thuốc trừ sâu phospho hữu cơ: tiêm nhắc atropine 2 mi li gam mỗi lần, hay nhân đôi liều?"]},
         {"layout": "stats", "chapter": "Abedin 2012", "title": "Thời gian tới atropin hoá", "ref": "Abedin 2012, RCT nhãn mở, 156 bệnh nhân",
          "tiles": [{"tag": "TIÊM NHẮC", "v": 152, "suf": " phút", "l": "Tới atropin hoá", "d": "tử vong 22,5%", "c": "amber", "at": 0},
                    {"tag": "NHÂN ĐÔI", "v": 24, "suf": " phút", "l": "Tới atropin hoá", "d": "tử vong 8%", "c": "teal", "at": 0}],
          "cols": 2, "note": {"t": "AHA 2025: 1–2 mg, nhân đôi mỗi 5 phút (mức 1, A)", "at": 1, "c": "coral"}, "h": 450,
          "lines": ["Nhân đôi. Trong thử nghiệm ngẫu nhiên của Abedin, tiêm nhắc quy ước mất 152 phút mới atropin hoá; nhân đôi liều mỗi 5 phút chỉ mất 24 phút, và tử vong 8% so với 22,5%.",
                    "Hội Tim mạch Hoa Kỳ năm 2025: khởi đầu 1 đến 2 mi li gam, chưa đạt đích thì nhân đôi mỗi 5 phút. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "NGỘ ĐỘC PHOSPHO HỮU CƠ", "hook": "Atropine<br>tới đâu<br>là đủ?", "sub": "Năm đích atropin hoá", "c": "teal",
          "lines": ["Tiêm atropine tới khi nào thì đủ? Đồng tử giãn? Mạch 120?"]},
         {"layout": "list", "chapter": "Eddleston 2004 · AHA 2025", "title": "Năm đích atropin hoá", "ref": "Eddleston 2004, Bảng 2 · AHA 2025",
          "items": [{"t": "Phổi trong, không ran rít", "d": "đích quan trọng nhất", "at": 0, "c": "teal", "hl": True},
                    {"t": "Mạch &gt; 80", "d": "không nhắm 120–140", "at": 1, "c": "coral"},
                    {"t": "Huyết áp tâm thu &gt; 80", "d": "", "at": 1, "c": "amber"},
                    {"t": "Nách khô · đồng tử hết co", "d": "tiêu chí phụ", "at": 2, "c": "violet"}],
          "lines": ["Không phải. Đích quan trọng nhất là phổi trong, không còn ran rít.",
                    "Kèm mạch trên 80 và huyết áp tâm thu trên 80. Không cần nhắm mạch 120 đến 140, và mạch nhanh không phải lý do để ngừng atropine khi phổi còn ran.",
                    "Nách khô và đồng tử hết co chỉ là tiêu chí phụ; đồng tử có thể còn co dù đã đủ atropine. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "ĐẶT NỘI KHÍ QUẢN", "hook": "Ngộ độc<br>phospho hữu cơ:<br>succinylcholine?", "sub": "Chọn thuốc giãn cơ", "c": "violet",
          "lines": ["Đặt nội khí quản cho người bệnh ngộ độc phospho hữu cơ: dùng succinylcholine được không?"]},
         {"layout": "box", "chapter": "AHA 2025", "title": "Không succinylcholine", "ref": "AHA 2025, tr. S657, S659 · Goldfrank 11e, tr. 1496",
          "box": {"tag": "3: NO BENEFIT", "t": "Succinylcholine, mivacurium chuyển hoá qua <b>butyrylcholinesterase</b>, men đang bị ức chế → liệt kéo dài nhiều giờ", "at": 0, "c": "coral", "size": 34},
          "notes": [{"tag": "THAY THẾ", "t": "Rocuronium", "at": 1, "c": "teal"},
                    {"tag": "ĐẶT SỚM", "t": "Hôn mê, yếu cơ, không kiểm soát tiết dịch", "at": 2, "c": "violet"}],
          "lines": ["Không. Succinylcholine và mivacurium được chuyển hoá bởi butyrylcholinesterase, chính là men đang bị ức chế, nên gây liệt kéo dài nhiều giờ. Hội Tim mạch Hoa Kỳ năm 2025 xếp mức 3, không có lợi, áp dụng cho cả phospho hữu cơ và carbamate.",
                    "Hãy dùng rocuronium.",
                    "Và đặt ống sớm khi người bệnh hôn mê, yếu cơ hoặc không kiểm soát được tiết dịch. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "NGỘ ĐỘC PHOSPHO HỮU CƠ", "hook": "Ngày 3,<br>tỉnh táo,<br>không nhấc nổi đầu", "sub": "Biến chứng dễ bỏ sót", "c": "amber",
          "lines": ["Ngày thứ ba sau ngộ độc thuốc trừ sâu, người bệnh tỉnh táo, phổi khô, nhưng không nhấc nổi đầu khỏi gối. Chuyện gì đang xảy ra?"]},
         {"layout": "quiz", "chapter": "Sau cơn cấp", "title": "Chẩn đoán?", "ref": "Goldfrank 11e, tr. 1493, 1496 · Jayawardane 2008",
          "case": "Ngộ độc fenthion, đã atropin hoá. Ngày 3: tỉnh, phổi khô, không nhấc được đầu, sụp mi, thở nông.", "case_at": 0, "q": "Chẩn đoán?", "q_at": 0,
          "options": ["Thiếu atropine", "Hội chứng trung gian", "Bệnh thần kinh muộn", "Ngộ độc atropine"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "24–96 giờ · yếu cơ gấp cổ, gốc chi, cơ hô hấp · không đáp ứng atropine → chuẩn bị thở máy",
          "lines": ["Ngộ độc fenthion, đã atropin hoá. Ngày thứ ba: tỉnh, phổi khô, không nhấc được đầu, sụp mi, thở nông.", "Bạn chọn đi.",
                    "Đáp án là hội chứng trung gian, xuất hiện từ 24 đến 96 giờ, bắt đầu bằng yếu cơ gấp cổ rồi tới cơ hô hấp. Atropine không chữa được; hãy đo chức năng hô hấp và chuẩn bị thở máy. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
