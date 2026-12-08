# AGENTS.md — hướng dẫn cho AI agent (Antigravity, Jules, …) làm việc trong repo này

Repo dựng video toán dọc 1080×1920 cho page Facebook **"Học Toán Cùng Ken"** (học sinh lớp 12) bằng Manim, chạy trên GitHub Actions. Chủ repo là sinh viên Sư phạm Toán, **không chuyên code**: trả lời bằng tiếng Việt, ngắn gọn, làm thay chứ đừng bắt họ sửa code.

## 0. LỆNH TẮT — người dùng chỉ gõ mấy chữ, agent làm trọn

Nguyên tắc: tự làm hết, không hỏi lại những gì đọc được từ repo; chỉ báo kết quả ngắn (bảng/gạch đầu dòng)
và bước người dùng phải tự làm tiếp. Bước lặp lại đã gói sẵn trong `python tools/may.py …` — dùng nó, đừng
tự viết lệnh git/gh dài (tốn lượt, dễ sai). Thư mục làm việc trên laptop: `_lam/` trong repo (không đẩy lên GitHub).

| Người dùng gõ | Agent làm |
|---|---|
| **`tạo`** + dán các đoạn lời | Mỗi đoạn (cách nhau dòng trống) → `videos/<số tiếp theo>_<tên ngắn không dấu theo nội dung>/loi.txt`. Số tiếp theo = số lớn nhất hiện có + 1. Không sửa chữ trong lời. Commit + push. Báo danh sách thư mục. |
| **`cắt`** | `python tools/may.py cat` (lấy mọi file trong `_lam/1_thu_am/`, cắt đọc lại trên GitHub, tải về `_lam/2_da_cat/` tên theo video). Báo bảng kết quả và nhắc: Enhance rồi lưu vào `_lam/3_enhance/`. |
| **`dựng`** (hoặc `dựng <video>`) | Mục 0.1 bên dưới cho mọi video có giọng mới trong `_lam/3_enhance/` (hoặc video được nêu). |
| **`sửa <video>: <ý kiến>`** | Sửa `scene.py` theo ý kiến (giữ luật mục 3 + skill), kiểm tra trước, push, `python tools/may.py cho_dung <video>`, rồi `python tools/may.py tai <video>`. |
| **`tình hình`** | `python tools/may.py tinh_hinh` rồi tóm tắt: video nào thiếu gì, bước tiếp theo. |
| **`tải <video>`** | `python tools/may.py tai <video>` → `_lam/4_xong/<video>/`. |
| **`nhạc <video>: <ý>`** | Sửa `meta.json` của video: `"nhac": false` (bỏ nhạc), `"nhac": "<tên bài trong nhac/>"` (đổi bài), `"am_luong_nhac"` (to/nhỏ, mặc định 0.22). Push rồi `cho_dung` + `tai`. |
| **`bìa <video>: <ý>`** | Sửa mục `"bia"` trong `meta.json` (câu móc `dong` ngắn, giật tít, ≤ 12 chữ; `[[...]]` nền vàng cho ý chính; `hoi` là câu thách thức người xem). Push rồi `cho_dung` + `tai`. |

Thư mục `_lam/` chưa có thì tạo: `_lam/1_thu_am`, `_lam/2_da_cat`, `_lam/3_enhance`, `_lam/4_xong`.

### 0.1. Quy trình `dựng` (chất lượng là trên hết)

1. `git pull`, rồi `python tools/may.py dua_giong` (đưa file Enhance vào đúng `videos/<video>/`, tên file phải
   bắt đầu bằng tên thư mục video — file cắt từ lệnh `cắt` đã được đặt tên như vậy).
2. Với mỗi video thiếu `scene.py`/`meta.json`: ĐỌC KỸ `skill/ken-video/SKILL.md` (giọng văn, hình ảnh động,
   cấu trúc, checklist), `GEMINI_PROMPT.md`, `tools/quy_tac_bo_cuc.md`, `tools/loi_hay_gap.md`, và hai mẫu
   `videos/11_cua_hang/scene.py`, `videos/12_dien_tich/scene.py`. Viết `scene.py` + `meta.json` bám đúng
   `loi.txt` (mỗi câu một `self.den("sNN")`), hình chuyển động minh họa đúng nội dung từng câu, không làm
   kiểu slide chữ. Đây là bước quyết định chất lượng — làm cẩn thận, tự rà checklist mục F của skill.
3. `python tools/kiem_tra_truoc.py videos/<video>` → sửa hết `LỖI:`.
4. Commit + push MỘT lần cho cả lô (máy dựng song song tối đa 5). Rồi `python tools/may.py cho_dung <video>`
   cho từng video (lượt chạy chung nên lần sau trả về ngay).
5. Đọc báo cáo in ra + xem ảnh `previews/<video>_*_dense*.png`. Lỗi nặng (TRÀN / ĐÈ NHAU / HIỆU ỨNG LỖI /
   LỖI LATEX / TRỄ NHỊP ≥ 1 s / lượt đỏ) → sửa theo mục 3 → quay lại bước 3. Tối đa 3 vòng mỗi video.
6. Video đã final → `python tools/may.py tai <video>`. Báo bảng: video | trạng thái | thư mục tải về.
   Video còn lỗi sau 3 vòng → ghi rõ lỗi còn lại để người dùng quyết.

Tiết kiệm lượt: gom nhiều video vào một lần push; không đọc lại cả file lớn khi chỉ cần một đoạn; không in
nguyên log dài — chỉ lấy dòng lỗi.

## 1. Cấu trúc

```
videos/<tên>/            mỗi video một thư mục (tên tùy ý, có dấu cũng được)
  loi.txt                lời thu, một đoạn; câu tách theo . ? !  → câu thứ n là "sNN"
  scene.py               code Manim, lớp con của KenVideo (from ken_video import *)
  meta.json              {"scene": "TenLop", "title", "caption", "hashtags", "bia": {...}}
  <file giọng>.mp3/.m4a/.wav   tên tùy ý; video không lời: "khong_giong": true trong meta
  moc.json, cau.txt, giong.flac, ... do máy tự tạo — KHÔNG sửa tay
tools/
  ken_video.py           thư viện: KenVideo, chu(), tex(), khoi(), hang(), so(), the(), den(), am(), hien(), sang()
                         + tự soát bố cục (báo cáo), chống lỗi LaTeX và lỗi hiệu ứng
  ken_style.py           màu, font Be Vietnam Pro, khung dọc
  kiem_tra_truoc.py      kiểm tra nhanh trước khi dựng (cú pháp, khớp số câu, lỗi hay gặp)
  phien_am.py            faster-whisper large-v3, cắt đoạn ~20 s; gợi ý bằng danh sách từ
  cat_doc_lai.py         tự cắt đoạn đọc sai rồi đọc lại (giữ lần đọc cuối), ghi đè giong.flac; bản gốc giong_goc.flac
                         (--rut-lang: rút thêm khoảng lặng dài; chỉ công cụ cắt giọng thô dùng)
  do_doc_lai.py          dò đọc lại: dóng từng cụm lời vào loi.txt (Smith–Waterman), chỗ nào của lời thu
                         được đọc lại phía sau thì lần trước là thừa (cat_doc_lai.py gọi)
  cat_giong.py           công cụ cắt giọng thô: tự tìm loi.txt khớp rồi gọi cat_doc_lai --rut-lang
  cum_loi.py             tách giọng thành cụm lời (giữa chỗ ngừng) + chia phần cho nhiều máy nghe song song
  gop_phien_am.py        gộp phiên âm các phần
                         (workflow cat_giong: chuan_bi → nghe [matrix, phien_am.py DOAN_JSON=…] → cat)
  can_cau.py             căn từng câu loi.txt với phiên âm → moc.json
  build.py               manim → mp4 + ảnh kiểm tra + caption (dist/)
  lam_bia.py             ảnh bìa từ meta "bia" (Playwright)
  tao_goi_gemini.py      gom tài liệu → GOI_GEMINI.txt (chạy lại khi sửa thư viện)
  loi_hay_gap.md, quy_tac_bo_cuc.md
.github/workflows/lam_video.yml   workflow "Lam video (1 nut)"
.github/workflows/cat_giong.yml   workflow "Cat giong tho": file âm thanh bất kỳ trong cat_giong/ → tools/cat_giong.py
                                  (tự tìm loi.txt khớp, bỏ đoạn đọc lại + rút lặng, KHÔNG lọc ồn)
                                  → Releases tag giong-da-cat: <thư mục video>.wav (+ _bao_cao_cat.txt); file thô tự xóa
cat_giong/                        hộp thả file thu thô (trên laptop dùng `python tools/may.py cat`)
tools/may.py                      trợ lý laptop: cat / dua_giong / cho_dung / tai / tinh_hinh (xem mục 0)
_lam/                             thư mục làm việc trên laptop, không đẩy lên GitHub
nhac/                             nhạc nền chill CC0 (build.py tự ghép nhỏ dưới giọng, chọn bài theo số thứ tự video;
                                  meta.json: "nhac": false tắt, "nhac": "cat_caffe" chọn bài, "am_luong_nhac": 0.22)
skill/ken-video/SKILL.md          skill cho Gemini (người dùng dán vào Gemini)
previews/                         báo cáo + ảnh kiểm tra máy commit lại sau mỗi lần dựng
HUONG_DAN.md                      hướng dẫn cho người dùng
```

## 2. Workflow tự động

- Push file vào `videos/<tên>/` → job `chon` lấy mọi thư mục thay đổi có đủ `scene.py` + `meta.json` → dựng song song (tối đa 5).
- Chế độ (lời commit / ô `chat_luong` khi Run workflow):
  - mặc định `tu_dong`: dựng nháp 540×960 → soát báo cáo → nếu KHÔNG có TRÀN / ĐÈ NHAU / HIỆU ỨNG LỖI / LỖI LATEX / TRỄ NHỊP ≥ 1 s thì tự dựng final 1080×1920 + ảnh bìa; ngược lại dừng ở nháp.
  - lời commit có `final` → dựng thẳng final; có `nhap`/`draft` → chỉ nháp.
- Phiên âm chỉ chạy khi chưa có `moc.json` hoặc file giọng đổi (hoặc `phien_am_lai=1`).
- Kết quả: trang **Releases**, tag `video-<tên không dấu>` (mp4, ảnh bìa, caption, báo cáo, ảnh dense). Summary của lượt chạy có báo cáo và khối "❌ DỰNG LỖI" nếu hỏng.
- Báo cáo bố cục: `previews/<tên>_<draft|final>_bao_cao.txt`. Kiểm tra trước: Summary mục "Kiểm tra trước khi dựng".

## 3. Luật viết scene.py (bắt buộc)

- Khung dọc, vùng an toàn x ∈ [-4; 4], y ∈ [-6,5; 6,5]. Dùng hết chiều cao, hình lớn.
- Chữ tiếng Việt: `chu()` / `khoi()` (nhiều dòng). Công thức: `tex()` hoặc `MathTex` — CHỈ ký hiệu toán, không tiếng Việt trong `\text{}`, không ký tự Unicode lạ (①, ⇔, →, ≥ …) → dùng lệnh LaTeX.
- Số thập phân dấu phẩy: trong tex viết `4,5` (tự thành `4{,}5`), trong chữ dùng `so(4.5)`.
- Đồng bộ: `self.den("sNN")` ngay trước hình của câu NN, theo thứ tự tăng dần; run_time ngắn (0,3–1 s). Tổng thời gian hiệu ứng giữa hai `den` phải nhỏ hơn độ dài câu, nếu không báo TRỄ NHỊP.
- Xếp dọc bằng `next_to(..., DOWN, buff=0.4)` / `hang()`, không gõ cứng y từng dòng; công thức dài tách 2 dòng; tối đa 2–3 dòng chữ cùng lúc.
- Hình tự vẽ lại (`always_redraw`, ValueTracker): đặt giá trị tracker TRƯỚC khi tạo; `self.add()` hình tự vẽ, chỉ FadeIn phần tĩnh. Trong always_redraw chỉ dùng `chu()`.
- Biến dùng ở hàm khác lưu vào `self.`. Không dùng ảnh/file ngoài.
- Xem thêm `tools/loi_hay_gap.md`, `tools/quy_tac_bo_cuc.md`, mẫu chuẩn `videos/11_cua_hang/scene.py`, `videos/12_dien_tich/scene.py`.

## 4. Kiểm tra cục bộ (không cần Manim)

```
python tools/kiem_tra_truoc.py videos/<tên>      # phải không còn dòng "LỖI:"
python -c "import ast;ast.parse(open('videos/<tên>/scene.py',encoding='utf-8').read())"
```
Render thật chỉ chạy trên GitHub Actions (máy cá nhân thường không có Manim/LaTeX).

## 5. Vòng tự sửa (dành cho agent có terminal + `gh` đã đăng nhập, ví dụ Antigravity trên laptop)

Khi người dùng nói "làm video <tên>" hoặc "sửa video <tên>":
1. `git pull`. Đảm bảo thư mục `videos/<tên>/` đủ `loi.txt`, `scene.py`, `meta.json`, file giọng.
2. Chạy `python tools/kiem_tra_truoc.py videos/<tên>`; sửa hết dòng `LỖI:`.
3. `git add videos/<tên> && git commit -m "<tên>" && git push` (mặc định tu_dong).
4. Chờ lượt chạy: `gh run list --workflow lam_video.yml -L 3`, `gh run watch <id>`.
5. `git pull`, đọc `previews/<tên>_draft_bao_cao.txt` (hoặc `_final_`), xem ảnh `previews/<tên>_*_dense*.png`.
   Lượt chạy đỏ: `gh run view <id> --log-failed` → tìm dòng `scene.py:SỐ`.
6. Có lỗi nặng → sửa `scene.py` theo mục 3 → quay lại bước 2. Tối đa 3 vòng; quá 3 vòng thì dừng, báo người dùng.
7. Sạch → máy tự dựng final; báo người dùng link Releases của video.
Không sửa `loi.txt` (đó là lời người dùng đã thu) trừ khi lời đọc thật khác chữ — khi đó sửa cho khớp lời thật rồi chạy lại với `gh workflow run lam_video.yml -f video="videos/<tên>" -f phien_am_lai=1`.

## 6. Sửa hệ thống (workflow, thư viện)

- Sửa `tools/ken_video.py` phải giữ nguyên tên và tham số các hàm công khai (các scene cũ đang dùng).
- Sau khi sửa thư viện: `python tools/tao_goi_gemini.py` để cập nhật `GOI_GEMINI.txt`, nhắc người dùng tải bản mới lên skill ken-video trên Gemini.
- Workflow chạy `bash -e`: không để `[ -f x ] && ...` là lệnh cuối của vòng lặp/step (trả mã 1 làm hỏng step) → dùng `if ...; then ...; fi`.
- Tên thư mục video có thể có dấu cách/tiếng Việt: luôn đặt trong ngoặc kép, dùng `git -c core.quotepath=false`.
- Thử thay đổi workflow bằng một video không lời ngắn (`"khong_giong": true` + moc.json viết tay), xong thì xóa.
- Commit chỉ sửa tài liệu/thư viện mà không muốn dựng lại: thêm `[skip ci]` vào lời commit.
