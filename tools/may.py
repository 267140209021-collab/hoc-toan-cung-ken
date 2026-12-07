"""Trợ lý chạy trên laptop (Antigravity gọi) — gom các bước lặp lại thành một lệnh, ít tốn lượt AI.

Thư mục làm việc trong repo (không đẩy lên GitHub):
  _lam/1_thu_am/   thả file thu thô vào đây
  _lam/2_da_cat/   máy trả file đã cắt, tên theo video (19_ma_soi.wav) → đem đi Adobe Enhance
  _lam/3_enhance/  để file đã Enhance vào đây (giữ đầu tên là tên video, vd 19_ma_soi-enhanced.wav)
  _lam/4_xong/     video xong: <video>/<mp4, ảnh bìa, caption>

Lệnh:
  python tools/may.py cat              cắt giọng mọi file trong _lam/1_thu_am (chờ xong, tải về _lam/2_da_cat)
  python tools/may.py dua_giong        đưa file trong _lam/3_enhance vào đúng thư mục video (chưa push)
  python tools/may.py cho_dung <video> chờ lượt dựng mới nhất của video, in kết quả + báo cáo
  python tools/may.py tai <video>      tải mp4 + bìa + caption của video về _lam/4_xong/<video>
  python tools/may.py tinh_hinh        video nào thiếu gì (lời, giọng, scene, đã dựng chưa)
"""
import json
import shutil
import subprocess
import sys
import time
import unicodedata
import re
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
LAM = GOC / "_lam"
THU, CAT, ENH, XONG = LAM / "1_thu_am", LAM / "2_da_cat", LAM / "3_enhance", LAM / "4_xong"
AM = {".mp3", ".m4a", ".wav", ".flac", ".aac", ".ogg", ".opus", ".webm", ".mp4"}
VID = GOC / "videos"


def chay(*lenh, bat=True, kiem=True):
    r = subprocess.run(list(lenh), cwd=GOC, capture_output=bat, text=True, encoding="utf-8")
    if kiem and r.returncode != 0:
        print(r.stdout or "", r.stderr or "")
        raise SystemExit(f"Lỗi khi chạy: {' '.join(lenh)}")
    return (r.stdout or "").strip()


def khong_dau(s):
    s = unicodedata.normalize("NFD", s).replace("đ", "d").replace("Đ", "D")
    return re.sub(r"[^A-Za-z0-9_-]+", "_", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip("_")


def ten_repo():
    return re.sub(r"\.git$", "", re.sub(r".*github\.com[:/]", "", chay("git", "remote", "get-url", "origin")))


def tai_san(tag):
    """Danh sách file trong mục Releases (dùng REST API, chạy được mọi nơi)."""
    r = subprocess.run(["gh", "api", f"repos/{ten_repo()}/releases/tags/{tag}"], cwd=GOC,
                       capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout)["assets"] if r.returncode == 0 else []


def tai_ve(tai, thu_muc):
    thu_muc.mkdir(parents=True, exist_ok=True)
    with open(thu_muc / tai["name"], "wb") as f:
        r = subprocess.run(["gh", "api", "-H", "Accept: application/octet-stream",
                            f"repos/{ten_repo()}/releases/assets/{tai['id']}"], cwd=GOC, stdout=f)
    if r.returncode != 0:
        raise SystemExit(f"Không tải được {tai['name']}")


def day_len(thong_diep):
    chay("git", "add", "-A")
    if not chay("git", "status", "--porcelain"):
        return chay("git", "rev-parse", "HEAD")
    chay("git", "commit", "-qm", thong_diep)
    for _ in range(5):
        if subprocess.run(["git", "push", "-q"], cwd=GOC).returncode == 0:
            break
        chay("git", "pull", "--rebase", "-q", kiem=False)
        time.sleep(3)
    return chay("git", "rev-parse", "HEAD")


def cho_luot(workflow, sha, toi_da=3600):
    """Chờ lượt chạy của workflow ứng với commit sha. Trả (id, kết luận)."""
    bd = time.time()
    rid = None
    while time.time() - bd < toi_da:
        ds = json.loads(chay("gh", "run", "list", "--workflow", workflow, "-L", "10",
                             "--json", "databaseId,headSha,status,conclusion"))
        for r in ds:
            if r["headSha"] == sha:
                rid = r["databaseId"]
                if r["status"] == "completed":
                    return rid, r["conclusion"]
        time.sleep(20)
    return rid, "het_gio"


def lenh_cat():
    THU.mkdir(parents=True, exist_ok=True)
    tep = [f for f in THU.iterdir() if f.is_file() and f.suffix.lower() in AM]
    if not tep:
        raise SystemExit(f"Chưa có file thu nào trong {THU}")
    chay("git", "pull", "-q", kiem=False)
    (GOC / "cat_giong").mkdir(exist_ok=True)
    for f in tep:
        shutil.copy2(f, GOC / "cat_giong" / f.name)
    sha = day_len(f"Cắt giọng {len(tep)} file")
    print(f"Đã gửi {len(tep)} file, đang chờ máy GitHub cắt (khoảng 7–15 phút)...", flush=True)
    rid, kq = cho_luot("cat_giong.yml", sha)
    if kq != "success":
        raise SystemExit(f"Lượt cắt giọng {rid} kết thúc: {kq}. Xem: gh run view {rid} --log-failed")
    # tải các file vừa làm (tên theo video)
    CAT.mkdir(parents=True, exist_ok=True)
    bat_dau = json.loads(chay("gh", "run", "view", str(rid), "--json", "createdAt"))["createdAt"]
    ds = [a for a in tai_san("giong-da-cat") if a["updated_at"] >= bat_dau]
    ten_ra = sorted(a["name"][:-4] for a in ds if a["name"].endswith(".wav"))
    for a in ds:
        if a["name"].endswith((".wav", "_bao_cao_cat.txt")):
            tai_ve(a, CAT)
    da = THU / "da_gui"
    da.mkdir(exist_ok=True)
    for f in tep:
        shutil.move(str(f), da / f.name)
    chay("git", "pull", "-q", kiem=False)
    print("\nXONG. File đã cắt trong _lam/2_da_cat/:")
    for t in ten_ra:
        bc = (CAT / f"{t}_bao_cao_cat.txt").read_text(encoding="utf-8")
        so = re.search(r"Đoạn đọc lại đã cắt: (\d+)", bc)
        dai = re.search(r"Độ dài: ([\d.]+) s → ([\d.]+) s", bc)
        print(f"  {t}.wav  — cắt {so.group(1) if so else 0} chỗ đọc lại"
              + (f", {dai.group(1)} s → {dai.group(2)} s" if dai else ""))
    print("Tiếp: đem các file .wav qua Adobe Enhance, lưu bản lọc vào _lam/3_enhance/ (giữ đầu tên).")


def tim_video(ten_tep):
    """Khớp tên file với thư mục video: đầu tên file trùng tên thư mục (không dấu)."""
    goc = khong_dau(Path(ten_tep).stem).lower()
    ung = []
    for d in VID.iterdir():
        if d.is_dir() and (d / "loi.txt").exists():
            k = khong_dau(d.name).lower()
            if goc == k or goc.startswith(k + "_") or goc.startswith(k + "-") or goc.startswith(k):
                ung.append(d)
    ung.sort(key=lambda d: -len(d.name))
    return ung[0] if ung else None


def lenh_dua_giong():
    ENH.mkdir(parents=True, exist_ok=True)
    tep = [f for f in ENH.iterdir() if f.is_file() and f.suffix.lower() in AM]
    if not tep:
        raise SystemExit(f"Chưa có file nào trong {ENH}")
    chay("git", "pull", "-q", kiem=False)
    da = ENH / "da_dua"
    da.mkdir(exist_ok=True)
    for f in tep:
        d = tim_video(f.name)
        if not d:
            print(f"  ?? {f.name}: không đoán được video (đổi tên file bắt đầu bằng tên thư mục video)")
            continue
        # bỏ giọng cũ (máy tự tạo lại giong.flac, moc.json)
        for cu in d.iterdir():
            if cu.is_file() and (cu.suffix.lower() in AM or cu.name in (
                    "giong.flac", "giong_16k.wav", "moc.json", "giong_16k_phien_am.json", "giong_goc.flac")):
                cu.unlink()
        shutil.copy2(f, d / ("giong" + f.suffix.lower()))
        shutil.move(str(f), da / f.name)
        print(f"  {f.name} → videos/{d.name}/giong{f.suffix.lower()}")


def lenh_cho_dung(video):
    sha = chay("git", "rev-parse", "HEAD")
    rid, kq = cho_luot("lam_video.yml", sha, toi_da=5400)
    print(f"Lượt dựng {rid}: {kq}")
    chay("git", "pull", "-q", kiem=False)
    for loai in ("final", "draft"):
        bc = GOC / "previews" / f"{video}_{loai}_bao_cao.txt"
        if bc.exists():
            print(f"--- {bc.name} ---")
            print(bc.read_text(encoding="utf-8")[:3000])
            break
    if kq != "success":
        print(chay("gh", "run", "view", str(rid), "--log-failed", kiem=False)[-4000:])


def lenh_tai(video):
    tag = "video-" + khong_dau(video)
    ra = XONG / video
    ra.mkdir(parents=True, exist_ok=True)
    import fnmatch
    ds = tai_san(tag)
    co_final = any(fnmatch.fnmatch(a["name"], "*final*.mp4") for a in ds)
    for a in ds:
        mp4 = a["name"].endswith(".mp4") and ("final" in a["name"] or not co_final)
        if mp4 or fnmatch.fnmatch(a["name"], "*bia*") or fnmatch.fnmatch(a["name"], "*caption*"):
            tai_ve(a, ra)
    print(f"Đã tải về {ra}:")
    for f in sorted(ra.iterdir()):
        print("  ", f.name)


def lenh_tinh_hinh():
    chay("git", "pull", "-q", kiem=False)
    print(f"{'video':28} lời  giọng scene  đã dựng")
    for d in sorted(VID.iterdir()):
        if not d.is_dir() or d.name.startswith("_") or not (d / "loi.txt").exists():
            continue
        giong = any(f.suffix.lower() in AM for f in d.iterdir()) or (d / "giong.flac").exists()
        scene = (d / "scene.py").exists() and (d / "meta.json").exists()
        dung = "final" if (GOC / "previews" / f"{d.name}_final_bao_cao.txt").exists() else \
            ("nháp" if (GOC / "previews" / f"{d.name}_draft_bao_cao.txt").exists() else "-")
        print(f"{d.name:28} {'✓':4} {'✓' if giong else '-':6} {'✓' if scene else '-':6} {dung}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit
    l = sys.argv[1]
    if l == "cat":
        lenh_cat()
    elif l == "dua_giong":
        lenh_dua_giong()
    elif l == "cho_dung":
        lenh_cho_dung(sys.argv[2])
    elif l == "tai":
        lenh_tai(sys.argv[2])
    elif l == "tinh_hinh":
        lenh_tinh_hinh()
    else:
        print(__doc__)
