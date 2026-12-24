"""Hai video ngắn dọc của bài 1 (catheter cảnh trong): projects/thu-thuat-cvc-ngan-1, -2. Nội dung lấy từ gen-cvc-canh-trong.py (đã duyệt).
Chạy: python tools/gen-cvc-ngan.py"""
import json, os
END = "Xem trọn bài giảng ở link trong bio nhé!"
W = {"d": 1.52, "ang": 30, "nd": 0, "syr": 1, "back": 6}
V = [
 ("Máu không đập: đã chắc là tĩnh mạch chưa?", [
  {"layout": "reel", "chapter": "", "title": "", "kicker": "CATHETER CẢNH TRONG", "bg": "../../media/thu-thuat/nen-ngan-1.jpg", "card": 1, "card_h": 610, "align": "center",
   "beats": [{"t": "Máu sẫm, không đập", "at": 0}, {"t": "Nong được chưa?", "at": "L0+4.5", "c": "amber", "big": 1}, {"t": "<span style='font-size:33px;font-weight:600;color:var(--mut);letter-spacing:0'>Roberts & Hedges 2026 · ASA 2020</span>", "at": 1}],
   "lines": ["Huyết áp bảy lăm trên bốn mươi. Máu trong bơm tiêm sẫm, không đập, dây vào rất êm. Nong được chưa?"]},
  {"layout": "proc", "chapter": "Chưa được", "title": "Dây đang nằm trong động mạch", "art": True, "full": True,
   "start0": {**W, "cam": "gan", "wire": 15, "cath": -30, "hr": 1, "lift": 0, "cp": .45}, "keys": [{"at": "L1", "cp": 3.4, "d": 4}], "names": .4,
   "labels": [{"t": "Qua tĩnh mạch", "p": [-.02, -1.55, .55], "at": .8, "dx": 110, "dy": -120, "c": "amber"}, {"t": "rồi vào động mạch", "p": [-.12, -2.33, 2.0], "at": "L1+1", "dx": -60, "dy": 80, "c": "coral"}],
   "notes": [{"tag": "KHÔNG ĐỦ", "t": "Khi sốc, máu động mạch cũng có thể sẫm và không đập", "c": "coral", "at": 0}, {"tag": "TRƯỢT ĐẦU DÒ", "t": "Dây rời tĩnh mạch, chui vào động mạch cảnh", "c": "coral", "at": "L1"}],
   "lines": ["Chưa. Khi tụt huyết áp nặng, máu động mạch cũng có thể sẫm và không phụt thành nhịp.",
             "Trượt đầu dò dọc theo dây. Ở ca mô phỏng này, dây chỉ đi ngang qua tĩnh mạch, rồi chui vào động mạch cảnh."]},
  {"layout": "proc", "chapter": "Hình cần thấy", "title": "Dây trong tĩnh mạch mới nong", "full": True,
   "start0": {**W, "cam": "gan", "wire": 17, "cath": -30, "lift": 0, "cp": 1.2}, "keys": [{"at": 0, "plus": .3, "cp": 2.6, "d": 2.4}, {"at": "L0+4.2", "spin": 1, "cp": 1.7, "d": 1.2}],
   "pane": [{"k": "ngang", "at": 0}, {"k": "doc", "at": "L0+5"}], "names": .4, "labels": [{"t": "Dây dẫn", "p": [0, -1.55, 2.4], "at": .8, "dx": 60, "dy": 110}],
   "notes": [{"tag": "CẢ NGANG LẪN DỌC", "t": "Dây nằm trong lòng tĩnh mạch", "c": "green", "at": 0}, {"tag": "CHƯA RÕ", "t": "Đo áp lực hoặc xem dạng sóng", "c": "amber", "at": "L1"}],
   "lines": ["Đây mới là hình cần thấy: dây nằm trong lòng tĩnh mạch, cả ở mặt cắt ngang lẫn mặt cắt dọc.",
             "Nếu chưa rõ, hãy đo áp lực hoặc xem dạng sóng. Chắc chắn là tĩnh mạch rồi mới nong. " + END]}]),
 ("Dây đã ra! Vì sao phải hô to", [
  {"layout": "reel", "chapter": "", "title": "", "kicker": "CATHETER CẢNH TRONG", "bg": "../../media/thu-thuat/nen-ngan-2.jpg", "card": 1, "card_h": 610, "align": "center",
   "beats": [{"t": "Đặt catheter xong", "at": 0}, {"t": "Dây dẫn đâu rồi?", "at": 1.2, "c": "coral", "big": 1}, {"t": "<span style='font-size:33px;font-weight:600;color:var(--mut);letter-spacing:0'>Association of Anaesthetists 2025</span>", "at": 1.5}],
   "lines": ["Đặt catheter xong, không ai thấy dây dẫn đâu. Dây có thể đang nằm lại trong lòng mạch người bệnh."]},
  {"layout": "proc", "chapter": "Trước khi đẩy", "title": "Cầm được đuôi dây rồi mới đẩy", "full": True,
   "start0": {**W, "cam": [51, 16, 2.5, 0, 7.6, 2.5], "wire": 17, "lift": 1, "cp": 1.7, "spin": 1, "skin": 1, "cath": -18}, "keys": [{"at": 0, "plus": .2, "cath": -1.2, "d": 2.0}, {"at": "L0+2.2", "wire": 13, "d": 2.2}],
   "names": .6, "pane": [{"k": "doc", "at": 0}], "labels": [{"t": "Đuôi dây", "p": "tail", "at": "L0+3.4", "dx": 90, "dy": 70, "c": "amber", "ring": 1}],
   "notes": [{"tag": "LÙI DÂY", "t": "Đến khi đuôi dây ló khỏi đốc nòng xa", "c": "amber", "at": 0}, {"tag": "CHƯA THẤY DÂY", "t": "Thì chưa đẩy catheter", "c": "coral", "at": "L1"}],
   "lines": ["Muốn không mất dây, trước khi đẩy catheter qua da, lùi dây ra đến khi đuôi dây ló khỏi đốc nòng xa.", "Chưa thấy và chưa cầm được đuôi dây thì chưa đẩy catheter."]},
  {"layout": "proc", "chapter": "Rút dây", "title": "Giơ dây lên, hô to: “Dây đã ra!”", "full": True,
   "start0": {**W, "cam": [51, 16, 4.5, 0, 8.0, 4.5], "wire": 13, "lift": 1, "cp": 1.7, "spin": 1, "skin": 1, "cath": -1.2}, "keys": [{"at": 0, "plus": .2, "cath": 15, "d": 2.6}, {"at": "L0+2.6", "wire": -29, "d": 2.8}],
   "names": .6, "pane": [{"k": "doc", "at": 0}], "labels": [{"t": "Dây đã ra!", "p": "wire", "at": "L1", "out": "L2-0.2", "dx": 70, "dy": 90, "c": "green", "ring": 1}],
   "notes": [{"tag": "TAY GIỮ DÂY", "t": "Đẩy catheter vào, rồi rút dây ra", "c": "teal", "at": 0}, {"tag": "NHẮC LẠI", "t": "Người phụ nhắc lại và ghi vào hồ sơ", "c": "green", "at": "L1"}, {"tag": "DÂY KẸT", "t": "Rút cả dây lẫn catheter, không giật", "c": "coral", "at": "L2"}],
   "lines": ["Đẩy catheter vào, tay vẫn giữ đuôi dây, rồi rút dây ra.", "Giơ dây lên cho cả ê kíp cùng thấy và hô to: dây đã ra! Người phụ nhắc lại và ghi vào hồ sơ.",
             "Nếu dây kẹt, đừng giật, hãy rút cả dây lẫn catheter. " + END]}]),
]
LEX = {"catheter": "ca tê tơ", "Catheter": "Ca tê tơ", "bio": "bai ô", "video": "vi đê ô"}
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for k, (t, sc) in enumerate(V, 1):
    for i, s in enumerate(sc, 1): s["id"] = f"s{i:02d}"
    d = {"title": f"Catheter cảnh trong – video ngắn {k}: {t}", "format": "vertical", "theme": "thu-thuat", "tts": "vieneu", "vieneu": {"voice": "Mỹ Duyên", "tempo": 1.15}, "voice": "vi-VN-NamMinhNeural", "rate": "-8%",
         "series": "THƯ VIỆN Y KHOA ONLINE", "subtitle": "Thủ thuật hồi sức", "part": "Catheter cảnh trong · Video ngắn", "source_short": "Mô phỏng 3D và siêu âm: Thư Viện Y Khoa Online" if k == 1 else "Giải phẫu ngực: BodyParts3D © DBCLS, CC BY 4.0 (đã chỉnh sửa)",
         "sign": "Thư Viện Y Khoa Online", "lexicon": LEX, "display": [["bảy lăm trên bốn mươi", "75/40"]], "brand": {"intro": False, "outro_s": 3.5, "next": "Trọn bài giảng: link ở bio · bình luận ghim"}, "scenes": sc}
    D = os.path.join(R, "projects", f"thu-thuat-cvc-ngan-{k}"); os.makedirs(D, exist_ok=True)
    json.dump(d, open(os.path.join(D, "script.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(k, sum(len(l.split()) for s in sc for l in s["lines"]), "tiếng")
