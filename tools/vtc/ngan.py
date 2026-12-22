# -*- coding: utf-8 -*-
"""Video ngắn dọc · Viêm tụy cấp. Số liệu lấy từ các phần dài (ban-goc.md viem-tuy-cap-2026, đã kiểm trích dẫn và liều)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "VIÊM TỤY CẤP", "hook": "Truyền dịch<br>thật nhiều<br>có tốt hơn?", "sub": "Thử nghiệm WATERFALL", "c": "coral",
          "lines": ["Viêm tụy cấp: truyền dịch thật nhiều ngay từ đầu có giúp người bệnh không?"]},
         {"layout": "bars", "chapter": "WATERFALL 2022", "title": "Tích cực so với vừa phải", "ref": "WATERFALL 2022, n = 249",
          "groups": [{"t": "Quá tải dịch", "d": "", "at": 0, "c": "coral", "bars": [{"k": "Tích cực", "v": 20.5, "lab": "20,5%"}, {"k": "Vừa phải", "v": 6.3, "lab": "6,3%"}]},
                     {"t": "Thể vừa nặng/nặng", "d": "", "at": 1, "c": "amber", "bars": [{"k": "Tích cực", "v": 22.1, "lab": "22,1%"}, {"k": "Vừa phải", "v": 17.3, "lab": "17,3%"}]}],
          "max": 30,
          "lines": ["Không. Thử nghiệm WATERFALL: truyền tích cực làm quá tải dịch 20,5%, so với 6,3% khi truyền vừa phải.",
                    "Mà thể nặng không giảm, 22,1% so với 17,3%. Nay khuyến cáo Ringer lactate 1,5 mi li lít mỗi ký mỗi giờ, chỉ bolus khi giảm thể tích. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "VIÊM TỤY CẤP", "hook": "Lipase<br>không tăng gấp 3:<br>loại trừ được?", "sub": "Bẫy chẩn đoán", "c": "amber",
          "lines": ["Đau thượng vị lan lưng, nhưng lipase chỉ tăng gấp đôi. Bạn có loại trừ viêm tụy cấp không?"]},
         {"layout": "box", "chapter": "Chẩn đoán 2/3", "title": "Không loại trừ được", "ref": "SFAR 2022, R1.2.1 · Atlanta 2012 · Lee 2019",
          "box": {"tag": "HƠN 32%", "t": "bệnh nhân viêm tụy <b>không tăng lipase tới 3 lần</b>", "at": 0, "c": "amber", "size": 34},
          "notes": [{"tag": "VÌ SAO", "t": "Đến muộn · tăng triglycerid · rượu", "at": 1, "c": "coral"},
                    {"tag": "LÀM GÌ", "t": "Cần hình ảnh: đủ 2 trong 3 tiêu chuẩn", "at": 2, "c": "teal"}],
          "lines": ["Không. Hơn 32% bệnh nhân viêm tụy không tăng lipase tới 3 lần.",
                    "Hay gặp khi đến muộn, khi tăng triglycerid hoặc do rượu, amylase còn có thể giả bình thường.",
                    "Chẩn đoán cần 2 trong 3 tiêu chuẩn, nên đau điển hình mà men chưa đủ thì làm hình ảnh. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "VIÊM TỤY CẤP", "hook": "Hoại tử tụy:<br>có cần<br>kháng sinh dự phòng?", "sub": "Câu hỏi cũ, đáp án mới", "c": "violet",
          "lines": ["Viêm tụy hoại tử hơn một nửa tuyến tụy. Có nên cho kháng sinh dự phòng không?"]},
         {"layout": "quiz", "chapter": "Kháng sinh", "title": "Dự phòng hay không?", "ref": "IAP/APA 2025 Q18–Q19 · ACG 2024 · SFAR 2022",
          "case": "Ngày 4, hoại tử > 50% tụy, chưa có khí trong ổ, cấy âm tính.", "case_at": 0, "q": "Kháng sinh thế nào?", "q_at": 0,
          "options": ["Carbapenem dự phòng 14 ngày", "Không dự phòng, chỉ dùng khi có nhiễm trùng", "Kháng sinh nếu CRP > 150", "Kháng nấm dự phòng"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Không dự phòng (IAP mạnh, cao) · CRP, PCT đơn độc không đủ để bắt đầu",
          "lines": ["Hoại tử hơn một nửa tụy, chưa có khí trong ổ, cấy âm tính.", "Bạn chọn đi.",
                    "Đáp án: không dự phòng. Thử nghiệm và phân tích gộp không thấy giảm nhiễm trùng hay tử vong, còn tạo vi khuẩn kháng thuốc và nhiễm nấm. Chỉ dùng khi có nhiễm trùng xác định hoặc nghi hoại tử nhiễm trùng, như khí trong ổ hoại tử. CRP cao đơn độc không đủ. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "VIÊM TỤY CẤP", "hook": "Hoại tử nhiễm trùng:<br>mổ mở<br>hay từng bậc?", "sub": "Thử nghiệm PANTER", "c": "teal",
          "lines": ["Hoại tử tụy nhiễm trùng: mổ mở cắt bỏ ngay, hay đi từng bậc?"]},
         {"layout": "stats", "chapter": "PANTER 2010", "title": "Từng bậc thắng mổ mở", "ref": "PANTER 2010, n = 88 · IAP/APA 2025 Q37, Q40",
          "tiles": [{"tag": "STEP-UP", "v": 40, "suf": "%", "l": "Biến chứng nặng hoặc tử vong", "d": "", "c": "teal", "at": 0},
                    {"tag": "MỔ MỞ", "v": 69, "suf": "%", "l": "Biến chứng nặng hoặc tử vong", "d": "", "c": "coral", "at": 0}],
          "cols": 2, "note": {"t": "35% chỉ cần dẫn lưu qua da · hoãn khoảng 4 tuần", "at": 1, "c": "amber"}, "h": 330,
          "lines": ["Từng bậc. Thử nghiệm PANTER: chiến lược step-up giảm biến chứng nặng hoặc tử vong từ 69% xuống 40%.",
                    "35% người bệnh chỉ cần dẫn lưu qua da, không phải mổ lớn. Và hãy kiên nhẫn: hoãn can thiệp khoảng 4 tuần để ổ hoại tử có vỏ. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
