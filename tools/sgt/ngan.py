# -*- coding: utf-8 -*-
"""2 video ngắn dọc (Mỹ Duyên ×1.15). Nguồn: chuyên đề soc-giam-the-tich-2026 (đã kiểm trích dẫn)."""


def videos():
    v1 = [
        {"layout": "hook", "kicker": "SỐC MẤT MÁU", "hook": "ATLS 11 đã bỏ<br>Class I–IV?", "sub": "Phân độ sốc mất máu kiểu mới", "c": "coral",
         "lines": ["Bảng phân độ sốc mất máu bốn mức, độ một dưới 15%, độ bốn trên 40% máu mất, bạn còn dùng không?",
                   "ATLS bản 11 năm 2025 đã bỏ nó."]},
        {"layout": "list", "chapter": "ATLS 11", "title": "Vì sao bỏ, dùng gì thay?", "ref": "ATLS 11, Bảng 6-2, tr. 81 · Guly 2011 · Mutschler 2013",
         "items": [{"t": "Sinh hiệu không theo bảng", "d": "Guly: độ 1 → 4, mạch chỉ 82 → 95, HA 135 → 120", "c": "coral", "at": 0},
                   {"t": "Bảng mới: dải nhẹ → nặng", "d": "Không còn % máu mất · thêm kiềm thiếu 0/−2/−6/−10", "c": "amber", "at": 1},
                   {"t": "Chỉ số sốc", "d": "Bình thường ≤ 0,7 · ≥ 1: tử vong cao hơn", "c": "teal", "at": 2}],
         "lines": ["Lý do: trong sổ bộ chấn thương Anh, đi từ độ một tới độ bốn, mạch chỉ tăng từ 82 lên 95, huyết áp chỉ giảm từ 135 xuống 120.",
                   "Bảng mới là một dải mức độ, không còn phần trăm máu mất, thêm kiềm thiếu, và quan trọng nhất là đáp ứng với hồi sức.",
                   "Dùng chỉ số sốc, mạch chia huyết áp tâm thu: từ 1 trở lên là đáng lo. Xem trọn bài giảng ở link trong bio nhé!"]},
    ]
    v2 = [
        {"layout": "hook", "kicker": "ACID TRANEXAMIC", "hook": "Sau 3 giờ: thuốc cầm máu lại hại?", "sub": "CRASH-2 · HALT-IT", "c": "coral",
         "lines": ["Acid tranexamic cứu sống người chấn thương chảy máu. Nhưng dùng muộn thì sao?"]},
        {"layout": "bars", "chapter": "CRASH-2", "title": "Tử vong do chảy máu theo thời điểm", "ref": "Roberts, Lancet 2011 · HALT-IT, Lancet 2020",
         "groups": [{"t": "Trong giờ đầu", "d": "RR 0,68", "at": 0, "c": "teal", "bars": [{"k": "RR", "v": 0.68, "lab": "0,68"}, {"k": "Mốc", "v": 1.0, "lab": "1,0"}]},
                    {"t": "1–3 giờ", "d": "RR 0,79", "at": 0, "c": "amber", "bars": [{"k": "RR", "v": 0.79, "lab": "0,79"}, {"k": "Mốc", "v": 1.0, "lab": "1,0"}]},
                    {"t": "Sau 3 giờ", "d": "RR 1,44 · tăng tử vong", "at": 1, "c": "coral", "hl": True, "bars": [{"k": "RR", "v": 1.44, "lab": "1,44"}, {"k": "Mốc", "v": 1.0, "lab": "1,0"}]}],
         "max": 1.6,
         "lines": ["Trong CRASH-2 với hơn 20 nghìn người, dùng trong giờ đầu giảm tử vong do chảy máu, nguy cơ tương đối 0,68; trong 1 đến 3 giờ là 0,79.",
                   "Nhưng sau 3 giờ, nguy cơ tương đối là 1,44: tăng tử vong do chảy máu.",
                   "Và với xuất huyết tiêu hoá, thử nghiệm HALT-IT không thấy lợi ích. Liều chuẩn: 1 gam trong 10 phút, rồi 1 gam trong 8 giờ. Trọn bài giảng ở link trong bio!"]},
    ]
    return [v1, v2]
