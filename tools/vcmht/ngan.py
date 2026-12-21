# -*- coding: utf-8 -*-
"""Video ngắn dọc · Viêm cân mạc hoại tử. Số liệu lấy từ các phần dài (ban-goc.md viem-can-mac-hoai-tu-2026, đã kiểm chéo)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "VIÊM CÂN MẠC HOẠI TỬ", "hook": "LRINEC thấp:<br>yên tâm<br>được không?", "sub": "Độ nhạy của thang điểm", "c": "coral",
          "lines": ["Nghi viêm cân mạc hoại tử, điểm LRINEC chỉ 4. Bạn có yên tâm cho về không?"]},
         {"layout": "bars", "chapter": "Fernando 2019", "title": "LRINEC bỏ sót bao nhiêu?", "ref": "Fernando 2019, phân tích gộp 23 nghiên cứu, 5.982 bệnh nhân",
          "groups": [{"t": "LRINEC ≥ 6", "d": "", "at": 0, "c": "coral", "bars": [{"k": "Độ nhạy", "v": 68.2, "lab": "68,2%"}, {"k": "Đặc hiệu", "v": 84.8, "lab": "84,8%"}]},
                     {"t": "LRINEC ≥ 8", "d": "", "at": 1, "c": "amber", "bars": [{"k": "Độ nhạy", "v": 40.8, "lab": "40,8%"}, {"k": "Đặc hiệu", "v": 94.9, "lab": "94,9%"}]}],
          "max": 100,
          "lines": ["Không. Ở ngưỡng 6 điểm, độ nhạy chỉ 68,2%: cứ ba người bệnh thật thì một người có điểm thấp.",
                    "Ngưỡng 8 điểm độ nhạy còn 40,8%. Điểm cao giúp củng cố nghi ngờ, nhưng điểm thấp không loại trừ được gì. Đau không tương xứng, tụt huyết áp, lan dù đã dùng kháng sinh thì gọi phẫu thuật, đừng nhìn con số. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "VIÊM CÂN MẠC HOẠI TỬ", "hook": "Mổ trong 6 giờ<br>hay 24 giờ:<br>khác gì?", "sub": "Thời điểm cắt lọc", "c": "amber",
          "lines": ["Nhiễm trùng mô mềm hoại tử: mổ trong 6 giờ hay để sáng mai, có khác gì không?"]},
         {"layout": "stats", "chapter": "Nawijn 2020 · WSES 2022", "title": "Mổ sớm cứu mạng", "ref": "Nawijn 2020, 6.051 bệnh nhân · WSES 2022",
          "tiles": [{"tag": "MỔ ≤ 6 GIỜ", "v": 19, "suf": "%", "l": "Tử vong", "d": "", "c": "teal", "at": 0},
                    {"tag": "TRÌ HOÃN", "v": 32, "suf": "%", "l": "Tử vong", "d": "", "c": "coral", "at": 0}],
          "cols": 2, "note": {"t": "WSES/SIS-E 2018: chậm nhất 12 giờ (1B)", "at": 1, "c": "amber"}, "h": 330,
          "lines": ["Khác rất nhiều. Phân tích gộp hơn 6 nghìn bệnh nhân: mổ trong 6 giờ, tử vong 19%; trì hoãn, tử vong 32%. Mổ trong 12 giờ vẫn có lợi, nhưng ở ngưỡng 24 giờ, lợi ích không còn.",
                    "Khuyến cáo: mổ càng sớm càng tốt, chậm nhất 12 giờ, và đừng để chụp phim hay chuyển viện chắn trước phòng mổ. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "VIÊM CÂN MẠC HOẠI TỬ", "hook": "Đã có<br>β-lactam,<br>sao thêm clindamycin?", "sub": "Thuốc kháng độc tố", "c": "violet",
          "lines": ["Đã có kháng sinh phổ rộng, vì sao vẫn thêm clindamycin khi nghi liên cầu nhóm A?"]},
         {"layout": "box", "chapter": "Kháng độc tố", "title": "Tắt nhà máy độc tố", "ref": "Charlier 2025 · Babiker 2021 · IDSA 2014",
          "box": {"tag": "CLINDAMYCIN · LINEZOLID", "t": "Ức chế tổng hợp độc tố · <b>48–72 giờ đầu</b> · tử vong 6,5% so với 11,0% (aOR 0,44)", "at": 0, "c": "violet", "size": 34},
          "notes": [{"tag": "KHÔNG", "t": "Không bao giờ dùng clindamycin đơn độc", "at": 1, "c": "coral"},
                    {"tag": "THAY THẾ", "t": "Linezolid không thua, phủ thêm MRSA", "at": 2, "c": "teal"}],
          "lines": ["Vì clindamycin ức chế vi khuẩn sản xuất độc tố, độc lập với tính nhạy. Dùng trong 48 đến 72 giờ đầu; nghiên cứu lớn nhất ghi nhận tử vong 6,5% so với 11%.",
                    "Nhưng không bao giờ dùng đơn độc, vì liên cầu có thể kháng.",
                    "Linezolid là lựa chọn thay thế không thua kém, còn phủ thêm tụ cầu kháng methicillin. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "VIÊM CÂN MẠC HOẠI TỬ", "hook": "Kháng sinh<br>14 ngày<br>có cần không?", "sub": "Thời gian điều trị", "c": "teal",
          "lines": ["Viêm cân mạc hoại tử đã cắt lọc sạch. Kháng sinh có cần đủ 14 ngày không?"]},
         {"layout": "quiz", "chapter": "Thời gian", "title": "Ngừng khi nào?", "ref": "Charlier 2025 · Hua 2023 · Mitaka 2026",
          "case": "Đã mổ 3 lần, lần cuối không còn mô hoại tử. Hết sốt, cai vận mạch.", "case_at": 0, "q": "Ngừng kháng sinh khi nào?", "q_at": 0,
          "options": ["Đủ 14 ngày", "48–72 giờ sau lần cắt lọc cuối", "Khi CRP về bình thường", "Khi vết mổ liền hẳn"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "48–72 giờ sau lần cắt lọc cuối khi cải thiện, hết sốt · Lyons 2023: ≤ 7 ngày không kém",
          "lines": ["Người bệnh đã mổ ba lần, lần cuối sạch, hết sốt, cai vận mạch.", "Bạn chọn đi.",
                    "Đáp án là 48 đến 72 giờ sau lần cắt lọc cuối, khi người bệnh cải thiện và hết sốt. Không cần chờ CRP về bình thường hay vết mổ liền hẳn. Phân tích gộp 532 bệnh nhân không thấy liệu trình từ 7 ngày trở xuống kém hơn. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
