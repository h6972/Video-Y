# Video Y Khoa

Quy trình tự động tạo video y khoa có giọng đọc (Microsoft Azure TTS) bằng GitHub Actions.

## Cấu trúc
- `projects/<tên>/script.json`: kịch bản lồng tiếng (chia cảnh, từng câu)
- `projects/<tên>/template.html`: hình ảnh động của từng cảnh
- `engine/`: build (timeline + SSML), tts_azure (giọng đọc), capture (dựng hình), mux (ghép tiếng)
- `fonts/`: font Inter (hỗ trợ tiếng Việt)

## Giọng đọc
`"tts"` trong `script.json`: `"edge"` (mặc định, miễn phí, không cần key) hoặc `"azure"` (chính thức, cần secret bên dưới).

## Cài đặt Azure (chỉ khi dùng "azure")
Vào **Settings → Secrets and variables → Actions → New repository secret**, tạo 2 secret:
- `AZURE_SPEECH_KEY`: Key 1 của tài nguyên Speech trên Azure
- `AZURE_SPEECH_REGION`: vùng của tài nguyên, ví dụ `southeastasia`

## Tạo video
- Tự động: mỗi lần `script.json` hoặc `template.html` trong `projects/` thay đổi trên nhánh `main`.
- Thủ công: tab **Actions → Render video → Run workflow**, nhập tên dự án.

Kết quả: file MP4 ở mục Artifacts của lần chạy, và trong nhánh `renders`, thư mục `videos/`.

Đổi giọng đọc: sửa `"voice"` trong `script.json` (`vi-VN-NamMinhNeural` nam, `vi-VN-HoaiMyNeural` nữ).


### Kokoro tiếng Anh (CPU, Windows)

Engine `engine/tts_kokoro.py` dùng `kokoro-onnx`, `soundfile`, espeak-ng và FFmpeg trong PATH. Trên máy này chưa cài được do kết nối PyPI bị chặn; các bước dưới đây cần được chạy khi có mạng:

```powershell
python -m pip install kokoro-onnx soundfile
New-Item -ItemType Directory -Force models/kokoro
Invoke-WebRequest https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx -OutFile models/kokoro/kokoro-v1.0.onnx
Invoke-WebRequest https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin -OutFile models/kokoro/voices-v1.0.bin
python engine/tts_kokoro.py projects/<du-an>
```

Cài espeak-ng theo hướng dẫn của [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) nếu thư viện yêu cầu. Trong `script.json`, đặt `"tts":"kokoro"`, `"kokoro":{"voice":"am_michael","speed":1.0,"lang":"en-us"}` và tùy chọn `"lexicon"`. `target_dur` là tổng thời lượng các WAV trong cảnh, không tính khoảng nghỉ; engine chỉ điều chỉnh khi tất cả file của cảnh vừa được tạo và hệ số atempo nằm trong 0.88–1.15. File có sẵn được giữ nguyên. Workflow render hiện chưa đăng ký Kokoro; chạy engine thủ công.
