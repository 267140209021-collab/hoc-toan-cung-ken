#!/usr/bin/env python3
"""Dựng một video: manim -> ffmpeg chuẩn Facebook Reels -> ảnh bìa + bảng khung hình + caption.

Dùng:
    python tools/build.py videos/01_dao_ham            # bản nháp 540x960
    python tools/build.py videos/01_dao_ham --final    # bản đăng 1080x1920
Kết quả nằm trong thư mục dist/.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], check=True, **kw)


def has_audio(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=index", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    return bool(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video_dir")
    ap.add_argument("--final", action="store_true")
    a = ap.parse_args()

    vdir = Path(a.video_dir).resolve()
    root = Path(__file__).resolve().parent.parent
    meta = json.loads((vdir / "meta.json").read_text(encoding="utf-8"))
    quality = "final" if a.final else "draft"
    name = vdir.name
    scene = meta["scene"]

    out_root = root / "out" / name / quality
    dist = root / "dist"
    shutil.rmtree(out_root, ignore_errors=True)
    dist.mkdir(exist_ok=True)

    # 1) Manim
    env = dict(os.environ, KEN_QUALITY=quality)
    run(["manim", "--media_dir", out_root, "--disable_caching", "scene.py", scene],
        cwd=vdir, env=env)

    found = [p for p in glob.glob(str(out_root / "videos" / "**" / f"{scene}.mp4"), recursive=True)
             if "partial_movie_files" not in p]
    if not found:
        sys.exit("Khong tim thay file mp4 do Manim tao ra")
    src = found[0]

    # 2) ffmpeg: H.264, yuv420p, 30 fps, faststart (chuẩn Facebook Reels)
    dst = dist / f"{name}_{quality}.mp4"
    cmd = ["ffmpeg", "-y", "-i", src,
           "-c:v", "libx264", "-preset", "slow" if a.final else "veryfast",
           "-crf", "17" if a.final else "23",
           "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart"]
    giong = meta.get("giong") or ("giong.flac" if (vdir / "giong.flac").exists() else None)
    if giong and os.environ.get("KEN_GIONG") == "1":
        # Trộn giọng thu: cắt khoảng lặng đầu, lọc ồn nhẹ, nén, chuẩn hóa -16 LUFS (mức Reels);
        # hiệu ứng âm thanh tự hạ xuống khi có giọng (sidechain).
        f_khop = vdir / "khop_giong.json"
        khop = json.loads((f_khop if f_khop.exists() else vdir / "moc.json").read_text(encoding="utf-8"))
        cmd = ["ffmpeg", "-y", "-i", src, "-i", vdir / giong] + cmd[4:]
        loc_giong = (f"[1:a]atrim=start={khop['cat_dau']},asetpts=PTS-STARTPTS,"
                     "highpass=f=80,afftdn=nf=-30,"
                     "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,"
                     "loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,"
                     "apad=pad_dur=3")
        if has_audio(src):
            loc = (loc_giong + ",asplit=2[g][sc];[0:a]aresample=48000,volume=1.6[fx];"
                   "[fx][sc]sidechaincompress=threshold=0.03:ratio=4:attack=10:release=300[fxd];"
                   "[g][fxd]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
        else:
            loc = loc_giong + ",alimiter=limit=0.95[a]"
        cmd += ["-filter_complex", loc, "-map", "0:v", "-map", "[a]", "-shortest",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    elif has_audio(src):
        # Chỉ chặn đỉnh, giữ nguyên mức âm đã chỉnh (loudnorm sẽ kéo hiệu ứng thưa lên quá to).
        # Khi ghép giọng đọc sẽ chuẩn hóa độ lớn cho cả bản trộn.
        cmd += ["-af", "alimiter=limit=0.9", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    else:
        cmd += ["-an"]
    run(cmd + [dst])

    # 3) Ảnh bìa + bảng khung hình (1 khung mỗi 4 giây) để kiểm tra nhanh bằng mắt
    run(["ffmpeg", "-y", "-ss", "1", "-i", dst, "-frames:v", "1", dist / f"{name}_{quality}_cover.png"])
    run(["ffmpeg", "-y", "-i", dst, "-vf", "fps=1/4,scale=270:-1,tile=5x3",
         "-frames:v", "1", dist / f"{name}_{quality}_sheet.png"])
    # Bảng dày: mỗi phút một ảnh, 1 khung mỗi 2 giây, có đóng dấu thời gian
    tong = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(dst)], capture_output=True, text=True).stdout.strip() or 0)
    phong = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    for i in range(max(1, int(-(-tong // 60)))):
        hau_to = "" if tong <= 60 else f"_{i + 1}"
        loc = (f"drawtext=fontfile={phong}:text='%{{pts\\:hms}}':x=12:y=12:fontsize=44:"
               f"fontcolor=yellow:box=1:boxcolor=black@0.6,"
               f"trim=start={i * 60}:end={(i + 1) * 60},fps=1/2,scale=180:-1,tile=6x5")
        run(["ffmpeg", "-y", "-i", dst, "-vf", loc, "-frames:v", "1",
             dist / f"{name}_{quality}_dense{hau_to}.png"])

    # Hình dạng sóng âm (để kiểm tra vị trí hiệu ứng âm thanh mà không cần nghe)
    if has_audio(dst):
        run(["ffmpeg", "-y", "-i", dst, "-filter_complex",
             "aformat=channel_layouts=mono,showwavespic=s=2400x300:colors=yellow:scale=sqrt",
             "-frames:v", "1", dist / f"{name}_{quality}_audio.png"])

    # 4) Caption sẵn để dán khi đăng
    caption = meta["caption"] + "\n\n" + " ".join(meta.get("hashtags", []))
    (dist / f"{name}_caption.txt").write_text(caption, encoding="utf-8")

    thoi_luong = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(dst)], capture_output=True, text=True).stdout.strip()
    size = dst.stat().st_size / 1e6
    print(f"\nXONG: {dst}  ({size:.1f} MB, {thoi_luong} giay)")


if __name__ == "__main__":
    main()
