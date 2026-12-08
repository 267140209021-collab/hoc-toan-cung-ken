"""Tự làm ảnh bìa Reels 1080x1920 cho video.

    python tools/lam_bia.py videos/NN_ten dist/NN_ten_final.mp4 dist/NN_ten_bia.png

Nội dung lấy từ meta.json, mục "bia" (không có thì dùng "title"):
    "bia": {
        "nho":  "Xác suất bàn tròn",                       # nhãn chủ đề nhỏ (tùy chọn)
        "dong": ["Ma Sói 12 người", "[[không 2 Sói kề nhau?]]"], # câu móc; [[...]] = nền vàng, {{...}} = chữ đỏ
        "hoi":  "Trên hay dưới 50%?",                      # câu hỏi trong nhãn vàng phía dưới (tùy chọn)
        "giay": 40                                         # (tùy chọn) lấy hình ở giây thứ mấy
    }
Bố cục theo vùng an toàn của Facebook: phần quan trọng nằm trong khoảng giữa (vẫn đọc được khi Facebook
cắt bìa thành 4:5 hoặc vuông ở bảng tin), chừa trên/dưới cho nút và chú thích của Facebook.
Hình minh họa: tự chọn khung hình nhiều nội dung nhất, tự cắt sát phần hình (bỏ viền nền trống),
hiển thị trọn vẹn — không cắt mất chữ. Chữ tự co cho vừa khung.
"""
import base64
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

W, H = 1080, 1920


def to_mau(s):
    s = html.escape(s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="nen">\1</span>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="do">\1</span>', s)
    return s


def do_dai(mp4):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 60.0


def chup(mp4, giay, ra):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{giay:.2f}", "-i", str(mp4),
                    "-frames:v", "1", "-vf", f"scale={W}:{H}", str(ra)], check=True)
    return Image.open(ra).convert("RGB")


def vung_noi_dung(im):
    """Hộp bao phần có hình (khác màu nền), bỏ dải trên/dưới cùng. Trả (hộp, tỉ lệ diện tích có nội dung)."""
    a = np.asarray(im).astype(np.int16)
    vien = np.concatenate([a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    nen = np.median(vien, axis=0)
    khac = np.abs(a - nen).sum(axis=2) > 40
    khac[:int(H * 0.05)] = False
    khac[int(H * 0.95):] = False
    hang = np.where(khac.sum(axis=1) > 3)[0]
    cot = np.where(khac.sum(axis=0) > 3)[0]
    if len(hang) < 10 or len(cot) < 10:
        return None, 0.0
    return (int(cot[0]), int(hang[0]), int(cot[-1]) + 1, int(hang[-1]) + 1), float(khac.mean())


def chon_hinh(mp4, bia, tmp):
    dai = do_dai(mp4)
    if "giay" in bia:
        moc = [float(bia["giay"])]
    else:   # thử nhiều khung, lấy khung nhiều hình nhất (tránh khung đang chuyển cảnh / chỉ có chữ)
        moc = [dai * t for t in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8)]
    tot = None
    for i, g in enumerate(moc):
        im = chup(mp4, min(g, max(0.0, dai - 0.5)), tmp / f"k{i}.png")
        hop, diem = vung_noi_dung(im)
        if hop and (tot is None or diem > tot[0]):
            tot = (diem, im, hop)
    if tot is None:
        im = chup(mp4, dai * 0.5, tmp / "k.png")
        return im
    _, im, (x0, y0, x1, y1) = tot
    dem = 40
    x0, y0, x1, y1 = max(0, x0 - dem), max(0, y0 - dem), min(W, x1 + dem), min(H, y1 + dem)
    # giữ khung không quá dẹt: nới chiều cao tối thiểu bằng 0,6 chiều rộng
    if (y1 - y0) < 0.6 * (x1 - x0):
        giua, nua = (y0 + y1) / 2, 0.3 * (x1 - x0)
        y0, y1 = int(max(0, giua - nua)), int(min(H, giua + nua))
    return im.crop((x0, y0, x1, y1))


def main():
    vdir, mp4, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    meta = json.loads((vdir / "meta.json").read_text(encoding="utf-8"))
    bia = meta.get("bia") or {}
    dong = bia.get("dong") or [meta.get("title", vdir.name)]
    nho = bia.get("nho", "")
    hoi = bia.get("hoi", "")

    tmp = Path(tempfile.mkdtemp())
    hinh = chon_hinh(mp4, bia, tmp)
    f_hinh = tmp / "hinh.png"
    hinh.save(f_hinh)
    anh = base64.b64encode(f_hinh.read_bytes()).decode()

    the_dong = " ".join(to_mau(d) for d in dong)   # để trình duyệt tự ngắt dòng cho cân
    the_nho = f'<div class="nho">{html.escape(nho)}</div>' if nho else ""
    the_hoi = f'<div class="hoi">{to_mau(hoi)}</div>' if hoi else ""

    trang = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@600;800;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;font-family:'Be Vietnam Pro','Inter',sans-serif;color:#fff;
  background:radial-gradient(900px 700px at 50% 38%,#1F3A80 0%,#0F1B3D 60%,#0A1230 100%)}}
.luoi{{position:absolute;inset:0;opacity:.07;
  background-image:linear-gradient(#fff 1px,transparent 1px),linear-gradient(90deg,#fff 1px,transparent 1px);
  background-size:60px 60px}}
.dau{{position:absolute;top:150px;left:0;right:0;display:flex;justify-content:center;gap:18px;align-items:center}}
.kenh{{border:3px solid #FFC83D;color:#FFC83D;border-radius:40px;padding:12px 30px;font-size:32px;font-weight:800;letter-spacing:2px}}
.nho{{background:rgba(255,255,255,.1);color:#C9D4F2;border-radius:40px;padding:15px 30px;font-size:30px;font-weight:600}}
#tieude{{position:absolute;left:60px;right:60px;top:270px;height:490px;display:flex;align-items:center;justify-content:center;
  text-align:center;text-wrap:balance;font-weight:900;line-height:1.12;letter-spacing:-1px;text-shadow:0 6px 24px rgba(0,0,0,.45)}}
.nen{{background:#FFC83D;color:#0F1B3D;padding:0 .18em;border-radius:.18em;-webkit-box-decoration-break:clone;
  box-decoration-break:clone;text-shadow:none}}
.do{{color:#FF7A7A}}
.the{{position:absolute;left:50px;right:50px;top:790px;height:760px;border-radius:36px;
  background:#0F1B3D url(data:image/png;base64,{anh}) center/contain no-repeat;
  border:4px solid rgba(255,200,61,.55);box-shadow:0 0 0 10px rgba(255,200,61,.08),0 30px 80px rgba(0,0,0,.55)}}
.hoi{{position:absolute;left:50%;top:1590px;transform:translateX(-50%) rotate(-2deg);white-space:nowrap;
  background:#FFC83D;color:#0F1B3D;font-weight:900;border-radius:24px;padding:18px 40px;font-size:64px;
  box-shadow:0 14px 40px rgba(0,0,0,.45)}}
.hoi .nen{{background:#0F1B3D;color:#FFC83D}}
</style></head><body>
<div class="luoi"></div>
<div class="dau"><div class="kenh">HỌC TOÁN CÙNG KEN</div>{the_nho}</div>
<div id="tieude"><div id="chu" style="text-wrap:balance">{the_dong}</div></div>
<div class="the"></div>
{the_hoi}
<script>
// co chữ tiêu đề cho vừa khung (to nhất có thể)
const k=document.getElementById('tieude'), c=document.getElementById('chu');
let co=128; c.style.fontSize=co+'px';
while((c.scrollHeight>k.clientHeight||c.scrollWidth>k.clientWidth)&&co>48){{co-=4;c.style.fontSize=co+'px';}}
const h=document.querySelector('.hoi');
if(h){{let s=64; while(h.getBoundingClientRect().width>{W - 100}&&s>34){{s-=2;h.style.fontSize=s+'px';}}}}
</script>
</body></html>"""
    trang_html = tmp / "bia.html"
    trang_html.write_text(trang, encoding="utf-8")

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            trinh_duyet = p.chromium.launch(channel="chrome")
        except Exception:
            trinh_duyet = p.chromium.launch()
        trang_web = trinh_duyet.new_page(viewport={"width": W, "height": H})
        trang_web.goto(trang_html.as_uri())
        try:
            trang_web.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        trang_web.evaluate("document.fonts.ready")
        # chạy lại phần co chữ sau khi phông đã tải xong
        trang_web.evaluate("""() => {const k=document.getElementById('tieude'),c=document.getElementById('chu');
            let co=128;c.style.fontSize=co+'px';
            while((c.scrollHeight>k.clientHeight||c.scrollWidth>k.clientWidth)&&co>48){co-=4;c.style.fontSize=co+'px';}}""")
        trang_web.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": W, "height": H})
        trinh_duyet.close()
    print("Ảnh bìa:", out)


if __name__ == "__main__":
    main()
