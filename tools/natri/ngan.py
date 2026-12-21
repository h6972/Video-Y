# -*- coding: utf-8 -*-
"""Video ngắn dọc · Rối loạn natri máu. Số liệu lấy từ các phần dài đã kiểm (ban-goc.md roi-loan-natri-mau-2026)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "HẠ NATRI MÁU", "hook": "Natri 112,<br>đang co giật:<br>truyền gì, bao nhiêu?", "sub": "Bolus NaCl 3% theo ECPG", "c": "coral",
          "lines": ["Người bệnh natri 112, đang co giật. Bạn truyền gì, bao nhiêu, trong bao lâu?"]},
         {"layout": "list", "chapter": "ECPG 2014", "title": "Giờ đầu: NaCl 3%", "ref": "ECPG 2014, mục 7.1 (1D) · SfE 2016 · SALSA 2021",
          "items": [{"t": "150 mL NaCl 3% trong 20 phút", "d": "thể trạng lệch chuẩn: 2 mL/kg", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Đo natri, lặp tối đa 3 liều", "d": "tới khi natri tăng 5 mmol/L", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Không chờ chẩn đoán", "d": "triệu chứng nặng: cấp hay mạn đều truyền", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Theo hướng dẫn châu Âu: 150 mi li lít muối 3% trong 20 phút. Người nhỏ con thì tính 2 mi li lít mỗi ký.",
                    "Đo lại natri, lặp tối đa 3 liều, tới khi natri tăng 5.",
                    "Triệu chứng nặng thì truyền ngay, không chờ chẩn đoán. Thử nghiệm SALSA cho thấy bolus không làm quá đà nhiều hơn truyền chậm. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "HẠ NATRI MÁU", "hook": "Nâng natri<br>bao nhiêu<br>là quá nhanh?", "sub": "Giới hạn 10/8 và nhóm nguy cơ cao", "c": "amber",
          "lines": ["Hạ natri mạn, bạn được phép nâng natri bao nhiêu mỗi ngày?"]},
         {"layout": "quiz", "chapter": "Giới hạn tốc độ", "title": "Ai cần giới hạn 8?", "ref": "ECPG 2014 · Verbalis 2013, Bảng 3",
          "case": "Nam nghiện rượu, suy dinh dưỡng, K 2,8, natri 110 mạn.", "case_at": 0, "q": "Giới hạn tăng natri trong 24 giờ?", "q_at": 0,
          "options": ["6 mmol/L", "8 mmol/L", "12 mmol/L", "18 mmol/L"], "answer": 1, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Nguy cơ mất myelin cao (rượu, suy dinh dưỡng, hạ kali, bệnh gan, Na ≤ 105) → tối đa 8 mmol/L trong bất kỳ 24 giờ nào",
          "lines": ["Hướng dẫn châu Âu: tối đa 10 trong 24 giờ đầu, rồi 8 mỗi ngày. Nhưng người này nghiện rượu, suy dinh dưỡng, hạ kali.", "Bạn chọn đi.",
                    "Đáp án là 8. Nghiện rượu, suy dinh dưỡng, hạ kali, bệnh gan và natri từ 105 trở xuống là năm yếu tố nguy cơ mất myelin cao. Nhưng cũng đừng để natri đứng yên: đích là tăng 4 đến 8 mỗi ngày. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "HẠ NATRI MÁU", "hook": "Natri tăng vọt<br>lúc nửa đêm:<br>kéo lại thế nào?", "sub": "Glucose 5% và desmopressin", "c": "violet",
          "lines": ["Đang nâng natri, nước tiểu bỗng tăng vọt, natri vượt giới hạn. Bạn kéo lại thế nào?"]},
         {"layout": "box", "chapter": "ECPG 7.5", "title": "Kéo natri lại", "ref": "ECPG 2014, mục 7.5.1 (1D) · Verbalis 2013",
          "box": {"tag": "VƯỢT GIỚI HẠN", "t": "Ngừng điều trị tích cực · <b>glucose 5% 10 mL/kg</b> trong 1 giờ · <b>desmopressin 2 µg</b> tĩnh mạch", "at": 0, "c": "violet", "size": 34},
          "notes": [{"tag": "BÁO ĐỘNG", "t": "Nước tiểu > 100 mL/giờ → đo natri mỗi 2 giờ", "at": 1, "c": "coral"},
                    {"tag": "LƯU Ý", "t": "Không lặp desmopressin sớm hơn 8 giờ · hội chẩn chuyên gia", "at": 2, "c": "teal"}],
          "lines": ["Theo hướng dẫn châu Âu: ngừng ngay điều trị tích cực, truyền glucose 5% 10 mi li lít mỗi ký trong 1 giờ, và tiêm desmopressin 2 mi crô gam tĩnh mạch.",
                    "Dấu báo động là nước tiểu trên 100 mi li lít mỗi giờ, khi đó đo natri mỗi 2 giờ.",
                    "Desmopressin không lặp sớm hơn 8 giờ, và nên hội chẩn chuyên gia. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "TĂNG NATRI MÁU", "hook": "Natri 158:<br>truyền NaCl 0,9%<br>có hạ được?", "sub": "Chọn dịch trong tăng natri", "c": "teal",
          "lines": ["Người bệnh thở máy, natri 158. Truyền muối 0,9% để hạ natri được không?"]},
         {"layout": "bars", "chapter": "Phòng ngừa", "title": "Dung môi pha thuốc", "ref": "Adrogué–Madias 2000 · Hardenberg 2024",
          "groups": [{"t": "Na > 150 trong 8 ngày đầu", "d": "P = 0,019", "at": 1, "c": "teal",
                      "bars": [{"k": "Pha glucose 5%", "v": 6.6, "lab": "6,6%"}, {"k": "Pha NaCl 0,9%", "v": 20, "lab": "20%"}]}],
          "max": 26,
          "lines": ["Không. Muối 0,9% chứa 154 mi li mol natri mỗi lít, chỉ dùng để hồi sức khi sốc. Hãy bù nước qua ống thông hoặc glucose 5%, và nhớ cộng lượng nước đang mất tiếp.",
                    "Còn phòng ngừa: pha thuốc trong glucose 5% thay vì muối 0,9% giảm tỷ lệ natri trên 150 từ 20% xuống 6,6%. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
