"""Gom tài liệu cho Gemini thành một file GOI_GEMINI.txt (chạy lại mỗi khi sửa thư viện).
    python tools/tao_goi_gemini.py
"""
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
PHAN = [
    ("HƯỚNG DẪN (GEMINI_PROMPT.md)", "GEMINI_PROMPT.md"),
    ("THƯ VIỆN tools/ken_video.py", "tools/ken_video.py"),
    ("VIDEO MẪU ĐÃ ĐẠT CHUẨN 1: videos/11_cua_hang/scene.py", "videos/11_cua_hang/scene.py"),
    ("VIDEO MẪU ĐÃ ĐẠT CHUẨN 2: videos/12_dien_tich/scene.py", "videos/12_dien_tich/scene.py"),
    ("QUY TẮC BỐ CỤC RÚT RA", "tools/quy_tac_bo_cuc.md"),
    ("LỖI KỸ THUẬT HAY GẶP (đọc kỹ trước khi viết scene.py)", "tools/loi_hay_gap.md"),
]
out = []
for tieu_de, f in PHAN:
    out.append(f"=== {tieu_de} ===\n" + (GOC / f).read_text(encoding="utf-8").rstrip() + "\n")
(GOC / "GOI_GEMINI.txt").write_text("\n".join(out), encoding="utf-8")
print("Đã tạo GOI_GEMINI.txt:", sum(len(x) for x in out), "ký tự")
