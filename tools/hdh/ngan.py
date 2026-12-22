# -*- coding: utf-8 -*-
"""Video ngắn dọc · Hạ đường huyết cấp cứu. Số liệu lấy từ các phần dài (chuyen-de/md ha-duong-huyet-2026, đã kiểm)."""


def videos(PAUSE):
    return [
        [{"layout": "hook", "kicker": "GLUCOSE TĨNH MẠCH", "hook": "G50 hay G10?", "sub": "Moore 2005 · JBDS 2023", "c": "amber",
          "lines": ["Người bệnh hôn mê vì hạ đường huyết. Bạn chọn glucose 50% hay glucose 10%?"]},
         {"layout": "bars", "chapter": "Moore 2005", "title": "Hồi phục như nhau, ít glucose hơn", "ref": "Moore và Woollard 2005, RCT 51 người",
          "max": 30, "h": 760,
          "groups": [{"t": "Hồi phục (phút)", "at": 0, "c": "teal", "bars": [{"k": "G10", "v": 8, "lab": "8"}, {"k": "G50", "v": 8, "lab": "8"}]},
                     {"t": "Tổng liều (g)", "at": 1, "c": "amber", "hl": True, "bars": [{"k": "G10", "v": 10, "lab": "10"}, {"k": "G50", "v": 25, "lab": "25"}]},
                     {"t": "Glucose sau (mmol/L)", "at": 2, "c": "blue", "bars": [{"k": "G10", "v": 6.2, "lab": "6,2"}, {"k": "G50", "v": 9.4, "lab": "9,4"}]}],
          "lines": ["Trong thử nghiệm của Moore, thời gian hồi phục như nhau, trung vị 8 phút.",
                    "Nhưng G10 chỉ cần trung vị 10 g, so với 25 g của G50.",
                    "Glucose sau điều trị thấp hơn, 6,2 so với 9,4, và G10 ít hại tĩnh mạch hơn. JBDS dùng 100 mi li lít G20 hoặc 200 mi li lít G10 trong 15 phút. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "SULFONYLUREA", "hook": "Hết hạ rồi:<br>cho về được chưa?", "sub": "JBDS 2023 · Watson 2023", "c": "coral",
          "lines": ["Hạ đường huyết do glibenclamid, tiêm glucose xong đã tỉnh. Cho về được chưa?"]},
         {"layout": "quiz", "chapter": "Tình huống", "title": "Glibenclamid, suy thận, đã tỉnh", "ref": "JBDS 2023 · Watson và Edlow 2023",
          "case": "Nữ 78 tuổi dùng glibenclamid, tổn thương thận cấp, glucose 1,8 → 6,5 mmol/L sau G20.", "case_at": 0,
          "q": "Theo dõi bao lâu?", "q_at": 0,
          "options": ["Cho về ngay", "Đo lại một lần rồi cho về", "6 giờ", "24–36 giờ, truyền G10"],
          "answer": 3, "answer_at": 2, "countdown": {"after": 1, "s": 5},
          "explain": "Sulfonylurea + suy thận = hạ kéo dài · tái hạ: octreotide",
          "lines": ["Bà 78 tuổi dùng glibenclamid, tổn thương thận cấp, glucose từ 1,8 lên 6,5 sau G20.", "Bạn chọn đi.",
                    "Đáp án là 24 đến 36 giờ, kèm truyền G10. Sulfonylurea cộng suy thận là công thức của hạ đường huyết kéo dài. Nếu tái hạ, octreotide 50 mi cờ rô gam dưới da mỗi 6 giờ. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "GLUCAGON", "hook": "Glucagon không ăn thua:<br>tiêm mũi hai?", "sub": "JBDS 2023 · Watson 2023", "c": "violet",
          "lines": ["Tiêm glucagon rồi mà glucose vẫn thấp. Có nên tiêm mũi thứ hai?"]},
         {"layout": "list", "chapter": "Glucagon", "title": "Đừng tiêm mũi hai", "ref": "JBDS 2023 · Watson và Edlow 2023 · Hall 2024",
          "items": [{"t": "Mũi hai: chỉ 1% đáp ứng", "d": "ở người không đáp ứng mũi đầu", "at": 0, "c": "violet", "n": "1"},
                    {"t": "Chuyển glucose tĩnh mạch", "d": "glucagon chỉ khi chưa có đường truyền", "at": 1, "c": "teal", "n": "2"},
                    {"t": "Cạn glycogen, ngộ độc sulfonylurea", "d": "glucagon kém hiệu quả hoặc nên tránh", "at": 2, "c": "coral", "n": "3"}],
          "lines": ["Không. Chỉ 1% người không đáp ứng mũi đầu sẽ đáp ứng mũi hai.",
                    "Hãy chuyển sang glucose tĩnh mạch. Trong bệnh viện, glucagon chỉ dùng khi chưa có đường truyền, và chỉ một lần.",
                    "Glucagon cần glycogen gan, nên kém hiệu quả ở người nghiện rượu, suy gan; và nó kích thích tiết insulin, nên nên tránh khi ngộ độc sulfonylurea. Xem trọn bài giảng ở link trong bio nhé!"]}],

        [{"layout": "hook", "kicker": "KHÔNG ĐÁI THÁO ĐƯỜNG", "hook": "Lấy máu gì<br>trước khi tiêm<br>glucose?", "sub": "Endocrine Society 2009", "c": "teal",
          "lines": ["Người không đái tháo đường mà hạ đường huyết. Trước khi tiêm glucose, bạn lấy máu xét nghiệm gì?"]},
         {"layout": "box", "chapter": "Mẫu máu tới hạn", "title": "Mẫu máu tới hạn: lấy trong cơn", "ref": "ES 2009, khuyến cáo 2.1 · Glatstein 2012",
          "box": {"tag": "KHI GLUCOSE ĐANG THẤP", "t": "<b>Insulin · C-peptid</b> · proinsulin · β-OHB · sàng lọc thuốc", "at": 0, "c": "violet", "size": 34},
          "notes": [{"tag": "CHÌA KHOÁ", "t": "Insulin cao + C-peptid thấp = insulin ngoại sinh", "at": 1, "c": "coral"},
                    {"tag": "LƯU Ý", "t": "Không để việc lấy máu làm chậm điều trị", "at": 2, "c": "teal"}],
          "lines": ["Mẫu máu tới hạn: insulin, C-peptid, proinsulin, beta hydroxybutyrat và sàng lọc thuốc, lấy khi glucose đang thấp. Sau khi glucose lên, cơ hội chẩn đoán mất đi.",
                    "Insulin cao mà C-peptid thấp nghĩa là insulin từ bên ngoài, chứ không phải u tiết insulin hay sulfonylurea.",
                    "Nhưng không bao giờ để việc lấy máu làm chậm điều trị. Xem trọn bài giảng ở link trong bio nhé!"]}],
    ]
