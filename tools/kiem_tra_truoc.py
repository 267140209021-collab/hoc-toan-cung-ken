"""Kiểm tra nhanh một thư mục video TRƯỚC khi dựng (vài giây, không cần Manim).

    python tools/kiem_tra_truoc.py videos/14_chiakeo

LỖI  = chắc chắn hỏng, dừng luôn để khỏi mất 10 phút dựng.
CẢNH BÁO = vẫn dựng, nhưng nên sửa.
Kết quả in ra màn hình và ghi dist/<tên>_kiem_tra.txt.
"""
import ast
import json
import re
import sys
from pathlib import Path

vdir = Path(sys.argv[1])
ten = vdir.name
loi, canh_bao = [], []

# 1) meta.json
meta = {}
try:
    meta = json.loads((vdir / "meta.json").read_text(encoding="utf-8"))
except Exception as e:
    loi.append(f"meta.json không đọc được (sai cú pháp JSON?): {e}")
lop = meta.get("scene")
if meta and not lop:
    loi.append('meta.json thiếu trường "scene" (tên lớp trong scene.py).')

# 2) scene.py: cú pháp + có đúng lớp
nguon = (vdir / "scene.py").read_text(encoding="utf-8")
cay = None
try:
    cay = ast.parse(nguon)
except SyntaxError as e:
    loi.append(f"scene.py sai cú pháp Python ở dòng {e.lineno}: {e.msg} → {(e.text or '').strip()[:80]}")

if cay is not None:
    cac_lop = [n.name for n in ast.walk(cay) if isinstance(n, ast.ClassDef)]
    if lop and lop not in cac_lop:
        loi.append(f'meta.json ghi scene "{lop}" nhưng scene.py chỉ có lớp: {", ".join(cac_lop) or "(không có)"}.')
    if "ken_video" not in nguon:
        canh_bao.append("scene.py không import ken_video: sẽ không khớp giọng, không có báo cáo bố cục.")

# 3) khớp số câu loi.txt với self.den("sNN")
so_cau = None
if (vdir / "loi.txt").exists():
    van = " ".join((vdir / "loi.txt").read_text(encoding="utf-8").split())
    so_cau = len([c for c in re.split(r"(?<=[.?!])\s+", van) if c.strip()])
den = re.findall(r'\.(?:den|gio)\(\s*["\']s(\d+)["\']', nguon)
den_so = sorted({int(x) for x in den})
if so_cau is not None and den_so:
    vuot = [n for n in den_so if n > so_cau]
    if vuot:
        loi.append(f"scene.py gọi câu s{vuot[0]:02d}… nhưng loi.txt chỉ có {so_cau} câu (máy tách câu theo dấu . ? !). "
                   "Kiểm tra loi.txt có dùng dấu chấm ở chỗ khác (số thập phân, viết tắt) hoặc thiếu câu.")
    thieu = [n for n in range(2, so_cau + 1) if n not in den_so]
    if thieu:
        canh_bao.append("Các câu không có self.den(): " + ", ".join(f"s{n:02d}" for n in thieu[:15])
                        + (" …" if len(thieu) > 15 else "") + " (hình không đổi lúc đọc các câu này).")

# 4) Mẫu lỗi hay gặp
if cay is not None:
    for n in ast.walk(cay):
        if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "play":
            goc = []
            for arg in n.args:
                for c in ast.walk(arg):
                    if isinstance(c, ast.Attribute) and c.attr == "animate":
                        goc.append(ast.unparse(c.value))
            trung = {g for g in goc if goc.count(g) > 1}
            for g in trung:
                canh_bao.append(f"Dòng {n.lineno}: {g}.animate dùng 2 lần trong cùng self.play → chỉ lần sau có tác dụng; gộp thành một chuỗi .animate.a().b().")
        if isinstance(n, (ast.Call,)) and getattr(n.func, "id", getattr(n.func, "attr", "")) in ("MathTex", "Tex", "tex", "mtex"):
            for a in n.args:
                if isinstance(a, ast.Constant) and isinstance(a.value, str):
                    s = a.value
                    if re.search(r"\\text\{[^}]*[^\x00-\x7f]", s) or re.search(r"[①-⑳⇔⇒→≤≥≠≈×·−∞π°√]", s):
                        canh_bao.append(f"Dòng {n.lineno}: chữ tiếng Việt / ký tự lạ trong LaTeX: {s[:50]} → dùng chu() hoặc lệnh LaTeX (\\to, \\ge...).")
                        break

# Ghi kết quả
dong = [f"KIỂM TRA TRƯỚC KHI DỰNG: {ten}"]
dong += [f"LỖI: {x}" for x in loi] + [f"CẢNH BÁO: {x}" for x in canh_bao]
if not loi and not canh_bao:
    dong.append("Ổn: cú pháp đúng, khớp số câu, không thấy lỗi hay gặp.")
Path("dist").mkdir(exist_ok=True)
Path("dist", f"{ten}_kiem_tra.txt").write_text("\n".join(dong) + "\n", encoding="utf-8")
print("\n".join(dong))
sys.exit(1 if loi else 0)
