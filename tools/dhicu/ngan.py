# -*- coding: utf-8 -*-
"""Video ngắn dọc · Kiểm soát đường huyết ở người bệnh nặng. Số liệu lấy từ các phần dài (chuyen-de/md duong-huyet-icu-2026, đã kiểm)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "ĐƯỜNG HUYẾT HỒI SỨC", "hook": "Đường huyết 12:<br>bắt đầu insulin chưa?<br>Đích bao nhiêu?", "sub": "SCCM 2024 · ADA 2026", "c": "coral",
          "lines": ["Người bệnh hồi sức, đường huyết 12. Bạn bắt đầu insulin chưa, và kéo xuống bao nhiêu?"]},
         {"layout": "list", "chapter": "Ngưỡng và mục tiêu", "title": "10 chứ không phải 6", "ref": "SCCM 2024, tr. 4–7 · ADA 2026, tr. S340",
          "items": [{"t": "Bắt đầu: ≥ 10 mmol/L hai lần liên tiếp", "d": "rà dextrose, dinh dưỡng, corticoid trước", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Mục tiêu 7,8–10,0 mmol/L", "d": "ADA mức A · SCCM chấp nhận tới 11,1", "at": 1, "c": "teal", "n": "2"},
                    {"t": "Không nhắm 4,4–7,7 mmol/L", "d": "tăng hạ đường huyết nặng, không giảm tử vong", "at": 2, "c": "violet", "n": "3"}],
          "lines": ["Theo SCCM 2024: bắt đầu insulin khi đường huyết từ 10 trở lên hai lần liên tiếp. Nhưng trước đó, hãy xem người bệnh đang nhận bao nhiêu glucose.",
                    "Mục tiêu thực hành là 7,8 đến 10, mức A của ADA.",
                    "Và đừng kéo xuống 4,4 đến 7,7: hạ đường huyết nặng tăng mà tử vong không giảm. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "THỬ NGHIỆM KINH ĐIỂN", "hook": "Kéo đường huyết<br>về bình thường<br>có cứu người bệnh?", "sub": "NICE-SUGAR 2009 · 6 104 người bệnh", "c": "amber",
          "lines": ["Kéo đường huyết người bệnh nặng về mức bình thường, có cứu được họ không?"]},
         {"layout": "bars", "chapter": "NICE-SUGAR", "title": "Chặt 4,5–6,0 so với ≤ 10", "ref": "NICE-SUGAR 2009 (n = 6 104, 42 bệnh viện)",
          "groups": [{"t": "Tử vong 90 ngày", "d": "OR 1,14", "at": 0, "c": "coral", "hl": True,
                      "bars": [{"k": "Chặt", "v": 27.5, "lab": "27,5%"}, {"k": "Thường quy", "v": 24.9, "lab": "24,9%"}]},
                     {"t": "Hạ đường huyết nặng", "d": "≤ 2,2 mmol/L", "at": 1, "c": "amber",
                      "bars": [{"k": "Chặt", "v": 6.8, "lab": "6,8%"}, {"k": "Thường quy", "v": 0.5, "lab": "0,5%"}]}],
          "max": 34,
          "lines": ["Không. Thử nghiệm NICE-SUGAR trên hơn 6 nghìn người bệnh: nhóm kiểm soát chặt có tử vong 90 ngày 27,5%, cao hơn nhóm thường quy 24,9%.",
                    "Hạ đường huyết nặng 6,8% so với 0,5%. Các phân tích gộp về sau cũng cho cùng kết quả: hạ đường huyết nặng tăng, tử vong không giảm. Từ đó, mục tiêu chuẩn là 7,8 đến 10. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "ĐO ĐƯỜNG HUYẾT", "hook": "Máy đầu ngón<br>có nói dối<br>khi người bệnh sốc?", "sub": "SCCM 2012 · Inoue 2013", "c": "blue",
          "lines": ["Người bệnh sốc, máy đo đầu ngón tay báo 3,6. Bạn tin hay không?"]},
         {"layout": "quiz", "chapter": "Tình huống", "title": "Đầu ngón 3,6 khi đang sốc", "ref": "SCCM 2012 · Inoue 2013 · JBDS 09",
          "case": "Sốc nhiễm khuẩn, norepinephrine, phù chi, đang truyền insulin. Đầu ngón tay: 3,6 mmol/L.", "case_at": 0,
          "q": "Làm gì?", "q_at": 0,
          "options": ["Bỏ qua, máy sai", "Ngừng insulin, cho glucose, kiểm lại máu động mạch", "Giảm insulin, đo lại sau 2 giờ", "Tăng glucose 10%, giữ insulin"],
          "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "&lt; 3,9 khi truyền insulin: ngừng, cho glucose, đo lại 15 phút · sốc, phù, vận mạch: mao mạch sai số → máu động mạch",
          "lines": ["Người bệnh sốc, dùng vận mạch, phù chi, đang truyền insulin, đầu ngón tay báo 3,6.", "Bạn chọn đi.",
                    "Đáp án là ngừng insulin, cho glucose và kiểm lại ngay bằng máu động mạch. Đừng bỏ qua, vì sai số có thể theo cả hai chiều. Khi sốc, phù hay dùng vận mạch, máu đầu ngón tay không đáng tin, và máy cầm tay sai số nhiều nhất ở vùng thấp. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "INSULIN TRUYỀN", "hook": "Ngừng nuôi ăn<br>mà quên insulin:<br>chuyện gì xảy ra?", "sub": "Pha 1 đv/mL · bẫy ngừng nuôi ăn", "c": "violet",
          "lines": ["Người bệnh ngừng nuôi ăn để làm thủ thuật, nhưng insulin vẫn chạy. Chuyện gì xảy ra?"]},
         {"layout": "box", "chapter": "Tại giường", "title": "Hai điều phải ghi sẵn", "ref": "JBDS 09, tr. 19 · SCCM 2012 (Leuven II: 62%)",
          "box": {"tag": "NGỪNG NUÔI ĂN", "t": "Truyền <b>glucose 5% cùng tốc độ</b> dịch nuôi đã ngừng<br>(hoặc glucose 10% tốc độ thấp hơn)", "at": 0, "c": "violet", "size": 34},
          "notes": [{"tag": "VÌ SAO", "t": "62% cơn hạ đường huyết ở Leuven II liên quan ngừng nuôi ăn", "at": 0, "c": "coral"},
                    {"tag": "CÁCH PHA", "t": "50 đv insulin + NaCl 0,9% đủ 50 mL = 1 đv/mL · mL/giờ = đv/giờ", "at": 1, "c": "teal"}],
          "lines": ["Hạ đường huyết. Ở thử nghiệm Leuven hai, ngừng nuôi ăn liên quan tới 62% các cơn hạ đường huyết. Vì vậy phác đồ phải ghi sẵn: ngừng nuôi ăn thì truyền glucose 5% cùng tốc độ dịch nuôi đã ngừng.",
                    "Và cách pha chuẩn: 50 đơn vị insulin trong 50 mi li lít muối sinh lý, được 1 đơn vị mỗi mi li lít, nên số mi li lít mỗi giờ chính là số đơn vị mỗi giờ. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
