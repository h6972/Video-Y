# GSAP trong Video-Y

Thêm `"gsap": true` vào `script.json`. Build nạp GSAP 3.15.0 và sáu plugin
offline từ `engine/vendor/gsap-3.15.0/`, bằng URL tương đối đã mã hóa.
Template/theme có `GSAP_SCENES` cũng tự bật tích hợp. Không bật thì luồng
build cũ giữ nguyên, không chèn thư viện hay mã nối.

Template dùng khung `engine/lecture.html`; đăng ký trong `/*__THEME_JS__*/`
(sau layout chung), trước khi engine dựng các section:

```js
window.GSAP_SCENES = window.GSAP_SCENES || {};
const factory = GSAP_SCENES.mo = (tl, el, sc, {at, prepared}) => {
  tl.from(prepared.words, {
    y: 60, opacity: 0, duration: .55, stagger: .08, ease: 'power3.out'
  }, at('L0+0.2'));
};
factory.prepare = (el, sc, {split}) => split('.title', 'words,chars');
```

`prepare` chạy sau font/ảnh sẵn sàng, trước khi tạo timeline. `split` chuẩn
hóa NFC và dùng SplitText hỗ trợ cụm ký tự Unicode; không bật tự tách lại.
`at('L2')`, `at('L2+0.5')`, `at('L2-0.2')` tái dùng `parseT`:
**L0 là câu đầu**, kết quả là giây cục bộ. Số trực tiếp cũng là giây.
`FONTS_READY` chỉ hoàn tất sau khi tất cả timeline đã được tạo một lần.

Engine giữ timeline paused, gọi `tl.time(lt, true)` từ `render(t)`. Preview
dùng vòng render có sẵn; capture tắt ticker, không dùng đồng hồ GSAP.

- Chỉ thêm tween vào `tl` được truyền vào; không `play`, tween tự chạy,
  `delayedCall`, timer, RAF riêng, random không seed hoặc giá trị theo đồng hồ.
- Không dùng callback (`onUpdate`, `call`, `onComplete`) để cập nhật hình:
  seek chặn sự kiện. Đếm số bằng tween `textContent` với `snap`, như demo.
- Mọi frame phải tua tới/lùi trực tiếp được. Tránh `clearProps`, thay DOM
  khi render, hoặc tính điểm đầu từ trạng thái của frame trước.
- `data-in`, `data-hl`, v.v. giữ nguyên. Dùng phần tử con riêng cho GSAP
  nếu hai hệ cùng điều khiển opacity/transform của một đối tượng.
- Ưu tiên transform/opacity, stagger ngắn, easing giảm tốc khi vào, tăng tốc
  khi ra. Giữ timeline hữu hạn, không phụ thuộc kích thước cửa sổ thay đổi.

Demo: `python engine/build.py projects/_demo-gsap`, rồi
`python engine/capture.py projects/_demo-gsap stills 0.5 1.5 3 6`.
Demo dọc 1080×1920, ba cảnh 15 giây; không cần TTS/audio để thử hình.

## Theme anh-ai

Dùng `"theme": "anh-ai"`, `"format": "vertical"`, `"gsap": true` và layout
`photo`. Mỗi cảnh có `image` (đường dẫn tương đối), `lines`, `nhan` (có thể rỗng),
`chuyen_dong`: `zoom-in`, `zoom-out`, `pan-left`, `pan-right`, `drift-up`.
Theme dùng Lora tiếng Việt, karaoke theo từng âm tiết cách nhau bằng khoảng trắng
trong t0–t1 của lời đọc, nhãn DrawSVG sau 0,6 giây và crossfade 0,45 giây.
Không cần thay khung `engine/lecture.html`; theme tự ẩn thanh và phụ đề mặc định.

Chép ảnh mới và sinh lại kịch bản:
`python tools/chep-anh-ai.py "G:/Du_An_Ai/Video 1M view/videos/01-vet-dut-tay" projects/1m-vet-dut-tay`.
Ảnh thiếu dùng SVG tối; chạy lại lệnh rồi build để nhận ảnh mới. Lệnh này ghi lại
`script.json` từ `canh.json`, giữ ảnh JPG đã chép nếu nguồn tạm thời không còn.
Build bằng `python engine/build.py projects/1m-vet-dut-tay`; khi chưa có audio,
thời gian karaoke dùng thời lượng ước tính của engine, sau TTS cần build lại.

## Edit từ clip Flow

Build và dựng video dọc bằng một lệnh (cần FFmpeg, Playwright và Chromium):

```powershell
python engine/edit_flow.py projects/1m-vet-dut-tay --clips "G:/Du_An_Ai/Video 1M view/videos/01-vet-dut-tay/clip" --images "G:/Du_An_Ai/Video 1M view/videos/01-vet-dut-tay/anh" --music duong-dan-nhac.mp3
```

Bỏ `--music` nếu không cần nhạc; thêm `--no-grade` để tắt chỉnh màu clip. Clip và ảnh đặt tên theo mã cảnh, ví dụ `c03.mp4`, `c03.jpg`. Thiếu cả hai sẽ dùng nền tối và in cảnh báo. Kết quả là `video-final.mp4`; `overlay.mov` giữ lớp chữ có alpha. Có thể dựng riêng lớp chữ bằng `python engine/capture.py <dự-án> overlay [số-luồng]`.

Clip có thể phủ các cảnh liên tiếp bằng tên `c01-c02.mp4` hoặc `c03-c05.mp4`, theo thứ tự trong timeline. Clip nhóm được ưu tiên hơn clip đơn (có cảnh báo); các nhóm chồng lấn gây lỗi. Clip chạy liên tục bên trong nhóm, chỉ crossfade ở ranh giới với các đoạn lân cận. Mỗi clip bỏ 0,3 giây đầu, được làm chậm tối đa 1,6 lần và giữ khung cuối nếu vẫn thiếu thời lượng. Lớp chữ vẫn theo từng cảnh.

Dùng `--out out/ten-video.mp4` để chọn đường dẫn đầu ra; mặc định vẫn là `video-final.mp4` trong dự án. Thêm `--reuse-overlay` để dùng lại `overlay.mov` khi timeline và lớp chữ không thay đổi.
