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

## Video không lời (không cần thu)

1. Dán `GEMINI_PROMPT.md` vào Gemini, cuối cùng ghi: "**Video không lời**: [chủ đề]". Nếu Gemini cần mẫu, dán thêm một file `scene.py` trong các thư mục `videos/kl01_...`, `kl02_...`, `kl03_...`.
2. Tạo thư mục `videos/klNN_ten` như Bước 3, chỉ tải lên **2 file**: `scene.py`, `meta.json` (có dòng `"khong_giong": true`).
3. Bấm **Lam video (1 nut)** như Bước 4. Máy tự bỏ qua phần giọng.
4. Khi đăng Reels: chọn nhạc nền trong thư viện nhạc của Facebook.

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

## Dùng lệnh trên laptop (Windows, không bắt buộc)

Cài một lần, mở **PowerShell**:

```powershell
winget install --id GitHub.cli
winget install --id Git.Git
gh auth login          # chọn GitHub.com → HTTPS → Login with a web browser
gh repo clone 267140209021-collab/hoc-toan-cung-ken
cd hoc-toan-cung-ken
```

Làm video mới (ví dụ thư mục `06_the_tich`):

```powershell
git pull
mkdir videos\06_the_tich
# chép giong.mp3, loi.txt, scene.py, meta.json vào videos\06_the_tich
git add videos\06_the_tich
git commit -m "Video 6"
git push
gh workflow run lam_video.yml -f video=videos/06_the_tich -f chat_luong=final -f phien_am_lai=0
gh run watch            # chọn lần chạy vừa bấm, đợi xong
gh run download -n video -D tai_ve    # video nằm trong thư mục tai_ve
git pull                # lấy ảnh kiểm tra trong previews\
```

Sửa scene.py rồi dựng lại (không phiên âm lại):

```powershell
git add videos\06_the_tich\scene.py
git commit -m "Sửa video 6"
git push
gh workflow run lam_video.yml -f video=videos/06_the_tich -f chat_luong=final
```

Xem lỗi của lần chạy gần nhất: `gh run view --log-failed`

## Báo cáo bố cục và ảnh bìa tự động (12/2026)

- Mỗi lần bấm **Lam video (1 nut)**, máy tự soát chữ đè nhau, tràn mép, chữ quá nhỏ, hình trễ nhịp và ghi vào `previews/<thư_mục>_draft_bao_cao.txt` (hoặc `_final_bao_cao.txt`).
  Khi nhờ Gemini sửa, gửi file báo cáo này **trước**, sau đó mới gửi ảnh `dense`. Báo cáo ghi "Không phát hiện lỗi bố cục." là đạt.
- Bản **final** tự làm ảnh bìa `previews/<thư_mục>_bia.png` (cũng có trong mục tải về). Nội dung bìa khai trong `meta.json`, mục `"bia"` (xem GEMINI_PROMPT.md).

## Quy trình bán tự động (miễn phí, chỉ cần điện thoại)

1. **Gem "Ken Video"** trên Gemini: phần hướng dẫn dán "Bạn viết scene.py cho kênh Học Toán Cùng Ken, theo đúng tài liệu đính kèm", đính kèm GOI_GEMINI.txt. Tạo một lần, dùng mãi.
2. Gửi Gem: đề bài + kịch bản/lời thu (loi.txt) + file ghi âm → Gem trả `scene.py` và `meta.json`.
3. Trên GitHub web (app hoặc trình duyệt): vào `videos/` → Add file → Upload files → kéo vào thư mục `videos/NN_ten/` gồm `scene.py`, `meta.json`, `loi.txt`, `giong.m4a` (file ghi âm mặc định của Android, nhẹ hơn wav nhiều; web GitHub giới hạn 25 MB/file). Commit.
   → Tự chạy bản **draft** (~5–8 phút).
4. Vào tab **Actions** → bấm lượt chạy mới nhất → trang **Summary** có báo cáo bố cục + ảnh xem trước.
   - Có lỗi (TRÀN / ĐÈ / CHỮ NHỎ / TRỄ NHỊP): gửi Gem cả báo cáo lẫn ảnh preview → nhận scene.py mới → mở scene.py trên GitHub, bấm bút chì, chọn hết, dán code mới, Commit → tự chạy lại (không phiên âm lại).
   - Hết lỗi: tải artifact "video", gửi mp4 cho Gem/Gemini xem soát đồng bộ nếu muốn.
5. Bản cuối: tab Actions → "Làm video" → **Run workflow** → điền `videos/NN_ten`, chất lượng `final` → render 1080×1920 + ảnh bìa tự động. (Cách cũ: commit có chữ final, vẫn dùng được.)
6. Tải artifact "video" (mp4 + bia.png) → đăng.

## Làm nhiều video một lúc (cập nhật 12/2026)
- Tên thư mục video và tên file giọng đặt tùy ý (có dấu, dấu cách đều được). Chỉ loi.txt, meta.json, scene.py phải đúng tên.
- Tải file vào nhiều thư mục trong cùng một lần commit → máy dựng song song tất cả, mỗi video một dòng trong lượt chạy.
- Bản final nhiều video: Actions → Run workflow → ô video ghi các thư mục cách nhau dấu cách, vd `videos/12_dien_tich videos/13_the_tich`.
- Mỗi video có artifact riêng: `video-<tên thư mục>`.

## Chế độ dựng (cập nhật 12/2026, mới nhất)
- Upload đủ file là máy tự **dựng nháp → tự soát báo cáo → nếu sạch thì tự dựng final** 1080×1920 + ảnh bìa + caption. Nếu còn lỗi nặng (tràn, đè, hiệu ứng lỗi, LaTeX lỗi, trễ ≥ 1 giây) thì dừng ở nháp, Summary ghi rõ lỗi.
- Lời commit có `final` = dựng thẳng final, bỏ qua soát.
- Video xong nằm ở trang **Releases** của repo, mỗi video một mục.
- Chỉ muốn bản nháp nhanh để soát: ghi chữ `nhap` trong lời commit.

## TỰ XỬ LÝ LỖI (khi không có Claude)

| Hiện tượng | Làm gì |
|---|---|
| Lượt chạy ✖ đỏ, video không có trong Releases | Mở lượt chạy → **Summary** → copy khối **❌ DỰNG LỖI** + nội dung `scene.py` gửi Gemini (skill ken-video) → dán scene.py mới → Commit. |
| Báo cáo có TRÀN / ĐÈ NHAU / CHỮ NHỎ / TRỄ NHỊP / HIỆU ỨNG LỖI / LỖI LATEX | Copy báo cáo trong Summary + ảnh preview gửi Gemini → dán scene.py mới → Commit. |
| Hình lệch tiếng nhiều giây, nhiều câu dồn vào một chỗ | Phiên âm hỏng: Actions → Run workflow → điền thư mục, `phien_am_lai` = `1`. Nếu vẫn lệch: kiểm tra loi.txt có khớp lời đọc thật không (đọc thêm/bớt câu), sửa loi.txt rồi chạy lại với `phien_am_lai` = `1`. |
| Upload báo "file quá 25 MB" | Đổi wav → mp3 bằng Audacity (File → Export Audio → MP3). |
| Upload 2 thư mục mà chỉ thấy 1 video | Thư mục kia thiếu `scene.py` hoặc `meta.json`. Bổ sung là tự chạy. |
| Báo "Không thấy file âm thanh" | Thư mục chưa có file .mp3/.m4a/.wav. |
| Muốn dựng lại một video bất kỳ | Actions → **Lam video (1 nut)** → Run workflow → điền `videos/<tên>` → `final`. |

Sửa thư viện `tools/ken_video.py` xong thì chạy `python tools/tao_goi_gemini.py` để cập nhật GOI_GEMINI.txt, rồi tải file mới lên skill ken-video.

## Làm trên laptop với Antigravity (nhanh nhất)
1. Cài một lần: Git, GitHub CLI (`winget install GitHub.cli`, rồi `gh auth login`), Antigravity. Clone repo: `gh repo clone 267140209021-collab/hoc-toan-cung-ken`, mở thư mục đó trong Antigravity.
2. Mỗi video: chép 4 file (loi.txt, scene.py, meta.json, file giọng) vào `videos/<tên>/`, rồi nhắn agent: **"làm video <tên> theo AGENTS.md"**. Agent tự kiểm tra, đẩy lên, chờ máy dựng, đọc báo cáo, tự sửa scene.py tối đa 3 vòng, xong báo link Releases.
3. Hệ thống hỏng (workflow đỏ không phải do scene.py): nhắn agent "sửa lỗi hệ thống, đây là log: ..." — agent đọc AGENTS.md mục 6.
Không có laptop: dùng Jules (jules.google.com) nối repo, giao việc tương tự; Jules mở Pull Request, bạn bấm Merge.

## Thu âm đọc sai thì cứ đọc lại (máy tự cắt)
- Đọc sai: dừng một nhịp rồi **đọc lại từ đầu câu** (hoặc đầu vế). Không cần cắt trong CapCut.
- Máy so lời đọc với loi.txt, giữ **lần đọc cuối** của mỗi câu, cắt các lần đọc dở và các câu kiểu "à nhầm", rồi mới khớp hình.
- Chỉ cắt khi chắc chắn: đoạn bị cắt phải trùng với lời đọc lại ngay sau và bỏ đi không làm mất chữ nào của loi.txt.
- Xem đã cắt gì: Summary mục "Đoạn đọc lại đã tự cắt" (hoặc file `<tên>_cat_doc_lai.txt` trong Releases).
- Không muốn máy cắt: thêm `"cat_doc_lai": false` vào meta.json.

## Cắt giọng thô trước khi Enhance (chỉ cắt, không lọc ồn, không dựng)
1. Vào repo trên GitHub → mở thư mục **`cat_giong`** → Add file → Upload files → kéo file thu vào (**tên gì cũng được**, kéo nhiều file một lúc cũng được) → Commit.
2. Chờ ~7–10 phút (tab Actions, mục **"Cat giong tho"**; nhiều file một lúc cũng chừng đó). Máy tự:
   - tìm `loi.txt` của video khớp với bản thu (không cần nói file thuộc video nào);
   - bỏ các lần đọc sai/đọc dở, giữ lần đọc cuối; chỗ cắt lấp bằng tiếng nền phòng cho tự nhiên;
   - rút khoảng lặng dài hơn 1 giây và lặng đầu/cuối file.
3. Vào **Releases → "Giọng đã cắt"** → tải file **mang tên thư mục video** (vd `19_ma_soi.wav`). File `<video>_bao_cao_cat.txt` (và Summary) ghi rõ đã cắt những giây nào.
4. Đem file .wav qua Adobe Enhance → tải bản đã lọc vào thư mục video như bình thường.
- File thô tự được xóa khỏi `cat_giong/` sau khi cắt (bạn vẫn còn bản gốc trên máy).
- Video chưa có `loi.txt` thì máy chỉ rút khoảng lặng, không dò đọc lại được.
- Đọc lại nên đọc **từ đầu câu hoặc đầu vế**; đọc lại 1–2 chữ máy có thể để nguyên.


## Dùng Antigravity trên laptop (ít thao tác nhất)

Mở repo trong Antigravity, gõ các lệnh tắt (Antigravity đọc `AGENTS.md` nên biết phải làm gì):

| Gõ | Việc |
|---|---|
| `tạo` + dán các đoạn lời | tạo thư mục video + `loi.txt` |
| `cắt` | cắt giọng mọi file trong `_lam/1_thu_am/` → file đã cắt ở `_lam/2_da_cat/` (tên theo video) |
| `dựng` | đưa giọng trong `_lam/3_enhance/` vào video, tự viết scene, dựng, tự sửa lỗi, tải về `_lam/4_xong/` |
| `sửa 19_ma_soi: <ý kiến>` | sửa video theo ý kiến rồi dựng lại |
| `tình hình` | xem video nào thiếu gì |

Việc của bạn: thu âm → thả file vào `_lam/1_thu_am/` → gõ `cắt` → Enhance các file trong `_lam/2_da_cat/`
(giữ đầu tên file) → lưu vào `_lam/3_enhance/` → gõ `dựng` → đăng video trong `_lam/4_xong/`.


## Nhạc nền
Video tự có nhạc lofi nhẹ dưới giọng (8 bài CC0 trong `nhac/`, đổi bài theo từng video), đăng thẳng từ laptop được.
- Không muốn nhạc: thêm `"nhac": false` vào meta.json.
- Chọn bài: `"nhac": "cat_caffe"` (tên file trong `nhac/`). To/nhỏ: `"am_luong_nhac": 0.25` (mặc định 0.16).
- Hoặc bảo Antigravity: `sửa 19_ma_soi: nhạc nhỏ hơn` / `đổi bài nhạc`.
