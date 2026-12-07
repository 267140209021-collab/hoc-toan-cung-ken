"""Gộp phiên âm các phần (nhiều máy nghe song song) của một file thành một, theo thời gian.

    python tools/gop_phien_am.py <tên>
Đọc pa/pa__<tên>__*.json → ghi cb/<tên>/pa.json và ra/<tên>_phien_am_goc.txt (để soát).
"""
import glob
import json
import sys
from pathlib import Path

ten = sys.argv[1]
tat_ca = []
for f in glob.glob(f"pa/pa__{ten}__*.json"):
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    tat_ca += d[next(iter(d))] if isinstance(d, dict) and d else (d or [])
tat_ca.sort(key=lambda s: s["start"])
Path(f"cb/{ten}/pa.json").write_text(json.dumps({"large-v3": tat_ca}, ensure_ascii=False), encoding="utf-8")
Path("ra").mkdir(exist_ok=True)
Path(f"ra/{ten}_phien_am_goc.txt").write_text(
    "\n".join("%7.2f %7.2f  %s" % (s["start"], s["end"], s["text"]) for s in tat_ca) + "\n", encoding="utf-8")
print(f"{ten}: gộp {len(tat_ca)} đoạn phiên âm")
