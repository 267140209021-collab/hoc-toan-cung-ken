"""Tự làm ảnh bìa 1080x1920 cho video (cùng phong cách các bìa trước của kênh).

    python tools/lam_bia.py videos/NN_ten dist/NN_ten_final.mp4 dist/NN_ten_bia.png

Nội dung lấy từ meta.json, mục "bia" (không có thì dùng "title"):
    "bia": {
        "nho":  "Đề thi thử Sở Cao Bằng",              # dòng nhỏ phía trên (tùy chọn)
        "dong": ["Tam giác vuông", "và [[cấp số cộng]]"], # tiêu đề; [[...]] = tô vàng, {{...}} = tô đỏ
        "hoi":  "Xác suất bằng bao nhiêu?",           # dòng hỏi phía dưới (tùy chọn)
        "giay": 40                                       # lấy khung hình ở giây thứ mấy làm hình minh họa
    }
Chụp bằng Chrome không giao diện (Playwright) ngay trên máy GitHub Actions.
"""
import base64
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def to_mau(s):
    s = html.escape(s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span style="color:#FFC83D">\1</span>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span style="color:#F07070">\1</span>', s)
    return s


def do_dai(mp4):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 60.0


def main():
    vdir, mp4, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    meta = json.loads((vdir / "meta.json").read_text(encoding="utf-8"))
    bia = meta.get("bia") or {}
    dong = bia.get("dong") or [meta.get("title", vdir.name)]
    nho = bia.get("nho", "")
    hoi = bia.get("hoi", "")
    giay = float(bia.get("giay", do_dai(mp4) * 0.4))

    tmp = Path(tempfile.mkdtemp())
    khung = tmp / "khung.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{giay:.2f}", "-i", str(mp4),
                    "-frames:v", "1", "-vf", "scale=1080:1920", str(khung)], check=True)
    anh = base64.b64encode(khung.read_bytes()).decode()

    co = 72 if len(dong) <= 2 else (64 if len(dong) == 3 else 56)
    cao_anh = 1120 if len(dong) <= 2 else (1000 if len(dong) == 3 else 900)
    the_dong = "\n".join(
        f'<p style="margin:0;font-size:{co}px;font-weight:800;line-height:1.18">{to_mau(d)}</p>' for d in dong)
    the_nho = (f'<p style="margin:70px 0 0;font-size:38px;font-weight:700;color:#8FA0C4">{html.escape(nho)}</p>'
               if nho else '<div style="height:60px"></div>')
    the_hoi = (f'<p style="margin:44px 0 0;font-size:58px;font-weight:800;line-height:1.2">{to_mau(hoi)}</p>'
               if hoi else "")

    trang = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@500;700;800&display=swap" rel="stylesheet">
<style>body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1920px;box-sizing:border-box;background:#0F1B3D;font-family:'Be Vietnam Pro',sans-serif;
color:#fff;display:flex;flex-direction:column;align-items:flex-start;padding:110px 80px 100px">
<div style="border:3px solid #FFC83D;color:#FFC83D;border-radius:40px;padding:14px 34px;font-size:34px;font-weight:700;letter-spacing:2px">HỌC TOÁN CÙNG KEN</div>
{the_nho}
<div style="margin-top:20px">{the_dong}</div>
<div style="margin-top:46px;width:920px;height:{cao_anh}px;border-radius:28px;overflow:hidden;border:3px solid #2A3A66;
background:url(data:image/png;base64,{anh}) center 42% / cover no-repeat"></div>
{the_hoi}
</div></body></html>"""
    trang_html = tmp / "bia.html"
    trang_html.write_text(trang, encoding="utf-8")

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            trinh_duyet = p.chromium.launch(channel="chrome")
        except Exception:
            trinh_duyet = p.chromium.launch()
        trang_web = trinh_duyet.new_page(viewport={"width": 1080, "height": 1920})
        trang_web.goto(trang_html.as_uri())
        trang_web.wait_for_load_state("networkidle")
        trang_web.evaluate("document.fonts.ready")
        trang_web.screenshot(path=str(out))
        trinh_duyet.close()
    print("Ảnh bìa:", out)


if __name__ == "__main__":
    main()
