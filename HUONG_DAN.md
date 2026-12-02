# Hướng dẫn làm video mới (không cần Claude)

Toàn bộ việc dựng video chạy trên máy chủ GitHub. Bạn chỉ cần chuẩn bị 4 file rồi bấm một nút. Làm được hoàn toàn trên điện thoại (dùng trình duyệt, bật "Trang web cho máy tính" nếu nút bị ẩn).

## Bước 1. Viết lời thu và code với Gemini

1. Mở file `GEMINI_PROMPT.md` trong repo, chép **toàn bộ** nội dung vào Gemini.
2. Cuối prompt, viết chủ đề video bạn muốn (ví dụ: "Video về thể tích khối tròn xoay, khoảng 2 phút 30").
3. Gemini sẽ trả về 3 thứ: **loi.txt** (lời thu, một đoạn), **scene.py** (code hình), **meta.json** (caption).
4. Đọc lời thu, sửa chỗ nào bạn thấy chưa hay. Nếu sửa lời thu thì nhắc Gemini sửa scene.py theo, vì code dựa vào số thứ tự câu.

## Bước 2. Thu giọng

- Đọc tự nhiên đúng theo **loi.txt**, không cần canh giờ.
- Lưu file dạng **mp3 hoặc m4a** (file wav thường quá 25 MB, GitHub không cho tải lên qua web).
- Đổi tên file thành `giong.mp3` (hoặc `giong.m4a`).
- Nếu đọc bỏ câu nào, hãy xoá câu đó khỏi loi.txt trước khi tải lên. Còn đọc sai vài chữ thì không sao.

## Bước 3. Tải 4 file lên GitHub

1. Vào repo `hoc-toan-cung-ken` → thư mục `videos`.
2. Bấm **Add file → Upload files**.
3. Kéo 4 file vào, nhưng **trước khi thả**, đặt chúng vào thư mục mới: cách dễ nhất là bấm **Add file → Create new file**, gõ tên `06_ten_video/ghi_chu.txt` (dấu `/` tạo thư mục), lưu lại, rồi vào thư mục `06_ten_video` vừa tạo và **Upload files**: `giong.mp3`, `loi.txt`, `scene.py`, `meta.json`.
4. Bấm **Commit changes**.

Tên thư mục: số thứ tự + tên không dấu, ví dụ `06_xet_nghiem`, `07_sinh_nhat`.

## Bước 4. Bấm nút làm video

1. Vào tab **Actions** → chọn **Lam video (1 nut)** ở cột trái.
2. Bấm **Run workflow**:
   - `video`: `videos/06_xet_nghiem` (đúng tên thư mục bạn vừa tạo)
   - `chat_luong`: để `final` (hoặc `draft` nếu chỉ muốn xem thử nhanh)
   - `phien_am_lai`: để `0`. Chỉ đặt `1` khi bạn **thay file giọng mới** cho video đã làm.
3. Bấm nút xanh **Run workflow**. Đợi khoảng 20–40 phút (video có cảnh 3D lâu hơn).

Máy sẽ tự: đổi định dạng giọng → phiên âm → căn từng câu → dựng hình → trộn giọng + hiệu ứng âm thanh → xuất video 1080×1920.

## Bước 5. Kiểm tra và tải video

- Khi lần chạy có dấu ✅ xanh: bấm vào lần chạy → kéo xuống **Artifacts** → tải **video**. File zip có:
  - `TEN_final.mp4`: video để đăng
  - `TEN_final_caption.txt`: caption kèm hashtag
  - `TEN_final_cover.png`: ảnh bìa tạm (lấy từ một khung hình)
- Ảnh kiểm tra cũng được lưu trong thư mục `previews/` của repo: `TEN_final_dense_1.png`, `_2`, `_3`… mỗi ảnh là các khung hình cách nhau 2 giây. Mở ra xem nhanh chữ có đè nhau, có tràn ra ngoài không.

## Khi có lỗi (dấu ❌ đỏ)

1. Bấm vào lần chạy lỗi → bấm vào bước có dấu ❌ → kéo xuống cuối, chép khoảng 30 dòng cuối.
2. Gửi cho Gemini: "Code scene.py bị lỗi này, sửa giúp: [dán lỗi]" kèm scene.py hiện tại.
3. Tải scene.py đã sửa lên đè file cũ (Upload files cùng tên), rồi bấm Run workflow lại. Lần sau không phải phiên âm lại nên nhanh hơn.

Lỗi hay gặp:
- `KeyError: 's23'`: code dùng câu số 23 nhưng loi.txt ít câu hơn. Mở `cau.txt` (máy tự tạo trong thư mục video) để xem máy đã tách bao nhiêu câu.
- `[tre nhip]` trong nhật ký: không phải lỗi, chỉ báo hình chạy chậm hơn lời ở câu đó. Nhiều quá thì bảo Gemini rút ngắn `run_time` các hiệu ứng ở câu đó.
- Lỗi LaTeX: thường do viết chữ tiếng Việt trong `tex(...)`. Tiếng Việt phải dùng `chu(...)`.

## Các nút khác trong tab Actions

| Nút | Dùng khi |
| --- | --- |
| **Lam video (1 nut)** | Làm video mới từ giọng thu (dùng nút này là chính) |
| **Cat Reels ngan** | Cắt Reels ngắn từ video đã làm. Cần thêm mục `"clips"` trong meta.json (xem `videos/04_logarit/meta.json`) và mã lần chạy (số trong đường link của lần chạy) |
| **Phien am giong thu** | Chỉ phiên âm, không dựng hình |
| **Render video** | Dựng lại hình khi đã có moc.json (chọn giong = 1 để trộn giọng) |

## Cấu trúc repo

- `tools/ken_video.py`: lớp nền cho video khớp giọng (Gemini dùng cái này)
- `tools/ken_style.py`: màu, phông chữ, cỡ khung của kênh
- `tools/am/`: các hiệu ứng âm thanh tự tạo (không vi phạm bản quyền)
- `videos/_mau/`: thư mục mẫu để chép
- `videos/04_logarit`, `videos/05_so_e`: hai video đã làm, xem để học cách viết
