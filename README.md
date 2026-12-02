# HỌC TOÁN CÙNG KEN — kho dựng video Manim

Mỗi video là một thư mục trong `videos/`:

    videos/01_dao_ham/
        scene.py     code Manim
        meta.json    tên scene, tiêu đề, caption, hashtag
        ting.wav     (tuỳ chọn) âm "ting"

## Dựng video trên GitHub (không cài gì vào máy)
1. Mở tab **Actions** → **Render video** → **Run workflow**.
2. Chọn thư mục video và `draft` (xem thử) hoặc `final` (bản đăng).
3. Đợi xong, mở lần chạy đó, kéo xuống **Artifacts**, tải `video-draft` hoặc `video-final`.
   Trong gói có: video .mp4, ảnh bìa, bảng khung hình kiểm tra, file caption.

## Dựng trong Codespaces (như VS Code, nhưng trên mây)
Nút **Code → Codespaces → Create**. Lần đầu tự cài môi trường (~10 phút). Sau đó:

    python tools/build.py videos/01_dao_ham            # nháp
    python tools/build.py videos/01_dao_ham --final    # bản đăng

Kết quả trong `dist/`; chuột phải file → Download.

## Thêm video mới
Sao chép thư mục `videos/01_dao_ham` thành `videos/02_...`, sửa `scene.py` và `meta.json`.

## Làm video mới

Xem [HUONG_DAN.md](HUONG_DAN.md) (quy trình 1 nút) và [GEMINI_PROMPT.md](GEMINI_PROMPT.md) (prompt cho Gemini).
