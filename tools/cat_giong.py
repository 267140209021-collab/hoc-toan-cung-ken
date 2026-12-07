"""Cắt giọng thu thô (chưa lọc ồn): bỏ đoạn đọc sai rồi đọc lại + rút khoảng lặng dài. KHÔNG lọc ồn.

    python tools/cat_giong.py <file thu> <phiên âm .json> <thư mục làm việc>

Tự tìm loi.txt khớp nhất trong videos/*/loi.txt (không cần biết file thu thuộc video nào).
Không khớp video nào → chỉ rút khoảng lặng (không dò đọc lại vì không có lời mẫu để so).
Kết quả: <thư mục làm việc>/giong.flac + dist/<tên>_cat_doc_lai.txt (tên = tên file thu).
"""
import difflib
import json
import shutil
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent
sys.path.insert(0, str(GOC))
from can_cau import tach_am_tiet  # noqa: E402


def am_tiet_phien_am(f):
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    if isinstance(d, dict):
        d = d[next(iter(d))] if d else []
    return [a for seg in d for w in seg["words"] for a in tach_am_tiet(w["w"])]


def tim_loi(B):
    """Trả (đường dẫn loi.txt, tỉ lệ khớp) của video có lời giống bản thu nhất."""
    tot, diem = None, 0.0
    for f in sorted((GOC.parent / "videos").glob("*/loi.txt")):
        A = tach_am_tiet(f.read_text(encoding="utf-8"))
        if not A:
            continue
        sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
        k = sum(b.size for b in sm.get_matching_blocks()) / len(A)
        if k > diem:
            tot, diem = f, k
    return tot, diem


def main():
    f_thu, f_pa, W = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    W.mkdir(parents=True, exist_ok=True)
    B = am_tiet_phien_am(f_pa)
    loi, diem = tim_loi(B)
    if loi and diem >= 0.6:
        shutil.copy(loi, W / "loi.txt")
        ghi = f"Lời mẫu: {loi.parent.name}/loi.txt (khớp {diem:.0%})"
        (W / "video.txt").write_text(loi.parent.name, encoding="utf-8")   # để đặt tên file ra theo video
    else:
        ghi = "Không thấy loi.txt khớp với bản thu → chỉ rút khoảng lặng, không dò đọc lại."
    print(ghi)
    (W / "meta.json").write_text("{}", encoding="utf-8")
    shutil.copy(f_pa, W / "giong_16k_phien_am.json")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f_thu), "-ac", "1", "-ar", "48000",
                    "-c:a", "flac", str(W / "giong.flac")], check=True)
    subprocess.run([sys.executable, str(GOC / "cat_doc_lai.py"), str(W), "--rut-lang"], check=True)
    bc = Path("dist", f"{W.name}_cat_doc_lai.txt")
    cu = bc.read_text(encoding="utf-8") if bc.exists() else "Không có gì cần cắt.\n"
    bc.parent.mkdir(exist_ok=True)
    bc.write_text(ghi + "\n" + cu, encoding="utf-8")


if __name__ == "__main__":
    main()
