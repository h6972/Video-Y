# -*- coding: utf-8 -*-
"""Sinh content/chuyen-de/viem-tuy-cap.json cho repo thu-vien-y-khoa từ mốc chương và thời lượng video thật. Dùng: python tools/web-vtc.py <repo web>"""
import json, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(os.path.dirname(R), "YKhoa-Workspace", "03_Video", "viem-tuy-cap-2026")
def phut(n):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(V, f"VTC-phan-{n}.mp4")], capture_output=True, text=True).stdout
    return round(float(o) / 60)
P = [("Chẩn đoán, phân độ và tiên lượng", "Nam 58 tuổi, viêm tụy do sỏi, giờ 30: PaO₂ 75 mmHg với oxy 6 lít/phút, creatinin 2,1 mg/dL, huyết áp tâm thu 100 mmHg – phân độ lúc này thế nào?"),
     ("72 giờ đầu: dịch, giảm đau, nhập hồi sức", "Nữ 62 tuổi, giờ 10, đã 2 bolus Ringer lactate 10 mL/kg: HA 85/50, ran ẩm hai đáy phổi, áp lực bàng quang 16 mmHg – thêm dịch hay vận mạch?"),
     ("Kháng sinh, dinh dưỡng, đường mật, áp lực ổ bụng", "Ngày 5: sốt 38,5 °C, CRP 220 mg/L, PCT 0,8 ng/mL, hoại tử trên 50% thân đuôi tụy, chưa có khí – bắt đầu carbapenem ngay?"),
     ("Hoại tử nhiễm trùng, thể đặc biệt và sau xuất viện", "Ngày 24, đã dùng kháng sinh thấm tụy vẫn nhiễm khuẩn huyết, ổ hoại tử có vỏ một phần sát thành sau phúc mạc trái – bước tiếp theo là gì?")]
D = {
 "ten_ngan": "Viêm tụy cấp",
 "tieu_de": "Viêm tụy cấp trong hồi sức 2026: phân độ, dịch vừa phải theo WATERFALL, kháng sinh, áp lực ổ bụng và can thiệp từng bậc",
 "chuyen_khoa": "tieu", "nam": 2026, "thu_tu": 28, "an": False,
 "nguon": "IAP/APA 2025 · ACG 2024 · SFAR 2022 (viêm tụy nặng trong hồi sức) · WSES 2019 · Atlanta sửa đổi 2012 · DBC 2012 · UEG 2026 (giảm đau) · AGA 2020 (hoại tử tụy) · ESGE 2018 · ESPEN · WATERFALL 2022 · PANTER 2010 · TENSION 2018 · POINTER 2021 · APEC 2020 · PONCHO 2015 · PYTHON 2014 · Petrov 2010 · Garg 2019",
 "tom_tat": "Loạt 4 bài về viêm tụy cấp nhìn từ khoa hồi sức, tổng hợp nhiều hướng dẫn và thử nghiệm; chuyên đề IAP 2025 đi theo riêng một hướng dẫn. Bài đầu bàn về chẩn đoán, thang Marshall, phân độ Atlanta và giới hạn của các thang tiên lượng. Bài hai là 72 giờ đầu: dịch vừa phải theo đích, giảm đau và tiêu chuẩn vào hồi sức. Bài ba nói về kháng sinh, nuôi ruột, thời điểm ERCP và cắt túi mật, tăng áp lực ổ bụng. Bài cuối trình bày can thiệp từng bậc cho hoại tử nhiễm trùng, viêm tụy do tăng triglycerid, các thể đặc biệt và theo dõi sau xuất viện. Một ca bệnh giả định được theo suốt từ phần 1 đến phần 4.",
 "diem_chinh": [
  "Suy tạng kéo dài trên 48 giờ quyết định thể nặng; có cả suy tạng và hoại tử nhiễm trùng, tử vong tới 43% (Petrov 2010)",
  "Lipase không tăng gấp 3 không loại trừ viêm tụy: hơn 32% bệnh nhân không đạt ngưỡng này",
  "Ringer lactate 1,5 mL/kg/giờ, bolus 10 mL/kg chỉ khi giảm thể tích; truyền tích cực làm quá tải dịch 20,5% so với 6,3% mà không giảm thể nặng (WATERFALL)",
  "Không kháng sinh dự phòng, không probiotic; ERCP khẩn chỉ khi có viêm đường mật",
  "Áp lực ổ bụng trên 12 mmHg là tăng áp lực ổ bụng, trên 20 mmHg kèm suy tạng mới là hội chứng khoang; xử trí không mổ trước",
  "Hoại tử nhiễm trùng: nội khoa trước, chờ khoảng 4 tuần nếu được, can thiệp từng bậc (PANTER: biến chứng nặng hoặc tử vong 40% so với 69%)"],
 "playlist": "", "tai_lieu": [],
 "phan": [{"ten": t, "youtube": "", "phut": phut(i), "tinh_huong": q,
           "moc": open(os.path.join(R, "projects", f"vtc-phan-{i}", "chuong.txt"), encoding="utf-8").read().split("\n")[:-1]} for i, (t, q) in enumerate(P, 1)]}
json.dump(D, open(os.path.join(sys.argv[1], "content", "chuyen-de", "viem-tuy-cap.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print([(p["phut"], len(p["moc"])) for p in D["phan"]])
