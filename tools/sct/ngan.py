# -*- coding: utf-8 -*-
"""Video ngắn dọc · Sốc chấn thương (8 video, 2 mỗi phần). Số liệu lấy từ các phần dài (ban-goc.md soc-chan-thuong-2026, đã kiểm liều)."""

END = "Xem trọn bài giảng ở link trong bio nhé!"


def videos():
    return [
        # P1 – hạ calci
        [{"layout": "hook", "kicker": "SỐC CHẤN THƯƠNG", "hook": "Chưa truyền máu<br>đã hạ calci?", "sub": "Ditzel 2020 · Vasudeva 2021", "c": "violet",
          "lines": ["Người chấn thương vừa tới cấp cứu, chưa nhận giọt máu nào. Bạn nghĩ họ đã hạ calci chưa?"]},
         {"layout": "stats", "chapter": "Kim cương chết người", "title": "Kim cương chết người", "ref": "Ditzel 2020, tr. 4–10 · Vasudeva 2021, tr. 399",
          "tiles": [{"tag": "TRƯỚC TRUYỀN MÁU", "v": 55, "suf": "%", "l": "Đã hạ calci khi vào cấp cứu", "d": "Truyền máu khối lượng lớn: 85–97%", "c": "violet", "at": 0}],
          "cols": 1, "h": 330,
          "lines": ["Rồi. Khoảng 55% người chấn thương đã hạ calci ngay khi vào cấp cứu, trước khi truyền máu.",
                    "Vì vậy hạ calci được thêm vào tam chứng hạ thân nhiệt, toan và rối loạn đông máu, thành kim cương chết người. Calci ion hoá dưới 0,88 mi li mol mỗi lít làm tử vong tăng gấp 3.",
                    "Đo calci ion hoá trên máy khí máu, vì ROTEM và TEG có thể che mất. " + END]}],

        # P1 – đặt ống
        [{"layout": "hook", "kicker": "ĐƯỜNG THỞ", "hook": "Đặt ống ngay<br>có thể làm<br>ngừng tim", "sub": "Ferrada, Lancet 2025 · ERC 2025", "c": "coral",
          "lines": ["Người chấn thương huyết áp 70, lơ mơ. Bạn định đặt ống ngay. Khoan đã!"]},
         {"layout": "list", "chapter": "Tuần hoàn trước", "title": "Tuần hoàn trước đường thở", "ref": "Ferrada 2025, tr. 679–682 · ERC 2025, tr. 110777",
          "items": [{"t": "Khởi mê cắt co mạch bù trừ", "d": "Thở áp lực dương giảm hồi lưu → trụy mạch", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Lơ mơ thường do giảm tưới máu não", "d": "Không nhất thiết chấn thương sọ não", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Buộc phải đặt", "d": "Truyền máu trước · ketamin hoặc etomidat, giảm liều", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Người mất máu ồ ạt sống nhờ co mạch. Thuốc khởi mê cắt co mạch, thở áp lực dương làm giảm hồi lưu, và huyết áp sụp ngay sau đặt ống.",
                    "Lơ mơ ở người sốc nặng thường do giảm tưới máu não; hồi sức tuần hoàn có thể làm họ tỉnh lại.",
                    "Nếu buộc phải đặt: truyền máu trước, dùng ketamin hoặc etomidat, giảm liều. " + END]}],

        # P2 – đích HA
        [{"layout": "hook", "kicker": "ĐÍCH HUYẾT ÁP", "hook": "Chấn thương<br>chảy máu:<br>90 hay 110?", "sub": "ACS TQIP 2026", "c": "amber",
          "lines": ["Đa chấn thương đang chảy máu: huyết áp tâm thu bao nhiêu là đủ, 90 hay 110?"]},
         {"layout": "list", "chapter": "Đích huyết áp", "title": "Đích HA theo kiểu tổn thương", "ref": "ACS 2026, tr. 20 · WSES-TBI 2019 · WSES/EANS 2024",
          "items": [{"t": "Không chấn thương sọ não: 90", "d": "Hạ huyết áp cho phép tới khi cầm máu", "at": 0, "c": "teal", "n": "1"},
                    {"t": "Chấn thương sọ não nặng: 110", "d": "WSES: > 100 hoặc MAP > 80", "at": 1, "c": "coral", "n": "2"},
                    {"t": "Tuỷ: MAP > 85 · trẻ em: không hạ", "d": "WSES/EANS 2024 · ACS 2026", "at": 2, "c": "amber", "n": "3"}],
          "lines": ["Tuỳ tổn thương. Không có chấn thương sọ não: ACS 2026 nhắm 90, tức hạ huyết áp cho phép tới khi cầm máu.",
                    "Có chấn thương sọ não nặng: nhắm 110, vì não không chịu được tụt huyết áp.",
                    "Tổn thương tuỷ: huyết áp trung bình trên 85 theo WSES. Trẻ em: không hạ huyết áp cho phép. Và đạt đích bằng máu, không phải dịch. " + END]}],

        # P2 – TXA và calci
        [{"layout": "hook", "kicker": "ACS TQIP 2026", "hook": "Acid tranexamic<br>2 gam<br>một lần", "sub": "Hướng dẫn truyền máu chấn thương 11/2026", "c": "teal",
          "lines": ["Hướng dẫn mới nhất của Mỹ đã đổi cách dùng acid tranexamic và calci trong chấn thương. Bạn biết chưa?"]},
         {"layout": "list", "chapter": "ACS 2026", "title": "Hai thay đổi của ACS 2026", "ref": "ACS 2026, tr. 11, 24–25 · liều đã kiểm",
          "items": [{"t": "Acid tranexamic 2 g TM một lần", "d": "Trong 3 giờ · tổng ≤ 2 g · trẻ em 25 mg/kg", "at": 0, "c": "teal", "n": "1"},
                    {"t": "Calci sau mỗi ≥ 2 đơn vị", "d": "Clorid 10% 20 mg/kg (≤ 1 g) · gluconat 10% 40 mg/kg (≤ 2 g)", "at": 1, "c": "violet", "n": "2"},
                    {"t": "Đường truyền riêng", "d": "Calci ion hoá 1,0–1,3 mmol/L", "at": 2, "c": "amber", "n": "3"}],
          "lines": ["Một: acid tranexamic 2 gam tiêm tĩnh mạch một lần, chỉ trong 3 giờ đầu, tổng không quá 2 gam; trẻ em 25 mi li gam mỗi ký.",
                    "Hai: cân nhắc calci sau mỗi từ 2 đơn vị máu: calci clorid 10% 20 mi li gam mỗi ký, tối đa 1 gam, hoặc gluconat 40 mi li gam mỗi ký, tối đa 2 gam.",
                    "Truyền calci đường riêng, giữ calci ion hoá 1,0 đến 1,3. " + END]}],

        # P3 – mở ngực
        [{"layout": "hook", "kicker": "MỞ NGỰC CẤP CỨU", "hook": "21%<br>hay 0,7%?", "sub": "EAST 2015 · ERC 2025", "c": "coral",
          "lines": ["Mở ngực cấp cứu cứu được bao nhiêu người? Câu trả lời là 21%, hoặc gần như không ai."]},
         {"layout": "bars", "chapter": "Mở ngực", "title": "Tỉ lệ sống sau mở ngực cấp cứu", "ref": "Seamon 2015, tr. 162–169",
          "groups": [{"t": "Thấu ngực", "d": "Còn dấu hiệu sống", "at": 0, "c": "teal", "bars": [{"k": "Sống", "v": 21.3, "lab": "21,3%"}]},
                     {"t": "Chấn thương kín", "d": "Không dấu hiệu sống", "at": 1, "c": "coral", "bars": [{"k": "Sống", "v": 0.7, "lab": "0,7%"}]}],
          "max": 26, "h": 520,
          "lines": ["Vết thương thấu ngực, mất mạch nhưng còn dấu hiệu sống: 21,3% sống, khuyến cáo mạnh.",
                    "Chấn thương kín không còn dấu hiệu sống: chỉ 0,7%, khuyến cáo chống.",
                    "ERC 2025 thêm quy tắc 4E: người có năng lực, dụng cụ, môi trường, và không quá 15 phút từ khi mất dấu hiệu sinh tồn. " + END]}],

        # P3 – REBOA
        [{"layout": "hook", "kicker": "REBOA", "hook": "Bóng chẹn<br>động mạch chủ:<br>EAST 2025 nói gì?", "sub": "EAST 2025 · ERC 2025", "c": "blue",
          "lines": ["Bóng chẹn động mạch chủ, REBOA, từng được kỳ vọng cứu người chảy máu ồ ạt. Năm 2025, EAST nói gì?"]},
         {"layout": "list", "chapter": "REBOA", "title": "REBOA theo EAST 2025", "ref": "EAST-REBOA 2025, tr. 3–10 · ERC 2025, tr. 110777",
          "items": [{"t": "Chảy máu dưới cơ hoành: chống", "d": "UK-REBOA: chậm cầm máu thêm 19 phút", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Gãy khung chậu: chống", "d": "OR tử vong 2,15", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Ngừng tim dưới cơ hoành: ủng hộ", "d": "Thay mở ngực · tất cả có điều kiện", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["EAST 2025 khuyến cáo có điều kiện chống REBOA trong chảy máu dưới cơ hoành; thử nghiệm UK-REBOA cho thấy chậm cầm máu thêm 19 phút.",
                    "Gãy khung chậu: cũng chống, OR tử vong 2,15.",
                    "Riêng ngừng tim do chảy máu dưới cơ hoành: ủng hộ có điều kiện REBOA thay mở ngực. ERC không khuyến cáo ngoài thử nghiệm. " + END]}],

        # P4 – tuỷ
        [{"layout": "hook", "kicker": "TỔN THƯƠNG TUỶ", "hook": "Mạch chậm<br>là sốc thần kinh,<br>đúng không?", "sub": "Nalliah 2025 · AO Spine 2024", "c": "amber",
          "lines": ["Liệt tứ chi, huyết áp 72, mạch 58. Sốc thần kinh, xong. Đúng không?"]},
         {"layout": "list", "chapter": "Sốc hỗn hợp", "title": "Đừng quy hết cho sốc thần kinh", "ref": "Nalliah 2025, pdf 2–4 · AO Spine 2024, tr. 188, 190",
          "items": [{"t": "Tổn thương trên T6: mất bù trừ", "d": "Không tăng nhịp, không co mạch được", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Đang chảy máu vẫn mạch chậm", "d": "Sốc thần kinh che sốc mất máu", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Luôn tìm nguồn chảy máu", "d": "eFAST · cầm máu trước · vận mạch là cầu nối", "at": 2, "c": "teal", "n": "3"}],
          "lines": ["Chưa chắc. Tổn thương trên T6 làm mất bù trừ giao cảm: người bệnh không tăng nhịp, không co mạch được.",
                    "Nên dù đang chảy máu, mạch vẫn chậm. Sốc thần kinh có thể che sốc mất máu.",
                    "Luôn tìm nguồn chảy máu trước khi quy tụt huyết áp cho tuỷ. " + END]}],

        # P4 – corticoid
        [{"layout": "hook", "kicker": "TỔN THƯƠNG TUỶ", "hook": "Methylprednisolone<br>liều cao:<br>còn dùng không?", "sub": "WSES/EANS 2024 · BTF 4", "c": "violet",
          "lines": ["Tổn thương tuỷ cấp, có nên truyền methylprednisolone liều cao như ngày xưa?"]},
         {"layout": "list", "chapter": "Corticoid", "title": "Không corticoid liều cao", "ref": "WSES/EANS 2024, KC 15 · Izzy 2024, tr. 64 · BTF 4, tr. 9",
          "items": [{"t": "Tuỷ: khuyến cáo mạnh chống", "d": "WSES/EANS 2024 · đồng thuận 89,8%", "at": 0, "c": "coral", "n": "1"},
                    {"t": "Tác hại", "d": "Nhiễm khuẩn · xuất huyết tiêu hoá · ARDS · tử vong", "at": 1, "c": "amber", "n": "2"},
                    {"t": "Sọ não: chống chỉ định", "d": "BTF 4 · Level I · tăng tử vong", "at": 2, "c": "violet", "n": "3"}],
          "lines": ["Không. WSES và EANS 2024 khuyến cáo mạnh chống methylprednisolone liều cao trong tổn thương tuỷ.",
                    "Thuốc làm tăng nhiễm khuẩn, xuất huyết tiêu hoá, ARDS và tử vong.",
                    "Với chấn thương sọ não, BTF 4 xếp là chống chỉ định, chứng cứ Level I. " + END]}],
    ]
