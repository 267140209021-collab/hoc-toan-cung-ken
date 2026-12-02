#!/usr/bin/env python3
"""Cắt Reels ngắn từ video đầy đủ đã dựng (chạy trên GitHub Actions).

Dùng:
    python tools/cat_clip.py videos/04_logarit dist/04_logarit_final.mp4 dist/clips

meta.json của video có:
    "clips": [
      {"ten": "42_lan_gap_giay",
       "doan": [[0, 16.9], [160.3, 181.5]],   # giây trong video đầy đủ, nối liền
       "ket": ["Xem bản đầy đủ trên trang", "Bản chất của logarit"],
       "caption": "..."}
    ]
Mỗi clip: các đoạn được nối (mép âm thanh làm mềm 40 ms), cuối thêm 2,5 giây
thẻ kết nền xanh đêm kèm tiếng "ding". Kết quả: <ten>.mp4, <ten>.png (ảnh bìa
lấy ở giây thứ 1), <ten>_caption.txt.
"""
import json
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
FONT = Path.home() / ".fonts" / "BeVietnamPro-Bold.ttf"
NEN = "0x0F1B3D"


def chay(cmd):
    print("+", " ".join(str(c) for c in cmd)[:300], flush=True)
    subprocess.run([str(c) for c in cmd], check=True)


def thong_so(src):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate", "-of", "json", str(src)],
                         capture_output=True, text=True, check=True).stdout
    s = json.loads(out)["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return s["width"], s["height"], round(int(a) / int(b))


def the_ket(dong, w, h, fps, out, tmp):
    """Thẻ kết 2,5 giây: dòng 1 trắng, dòng 2 vàng, giữa màn hình."""
    loc = []
    for i, (chu, mau, co, y) in enumerate([(dong[0], "white", 64, h * 0.44),
                                            (dong[1], "0xFFC83D", 84, h * 0.52)]):
        f = tmp / f"dong{i}.txt"
        f.write_text(chu, encoding="utf-8")
        loc.append(f"drawtext=fontfile={FONT}:textfile={f}:fontcolor={mau}:fontsize={co}"
                   f":x=(w-text_w)/2:y={int(y)}:alpha='min(1,t/0.4)'")
    chay(["ffmpeg", "-v", "error", "-y",
          "-f", "lavfi", "-i", f"color=c={NEN}:s={w}x{h}:r={fps}:d=2.5",
          "-i", GOC / "tools" / "am" / "ding.wav",
          "-filter_complex", f"[0:v]{','.join(loc)}[v];"
          "[1:a]aresample=48000,volume=1.8,apad=whole_dur=2.5,aformat=channel_layouts=stereo[a]",
          "-map", "[v]", "-map", "[a]", "-t", "2.5",
          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-b:a", "192k", out])


def main():
    vdir, src, out_dir = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / "_tmp"
    tmp.mkdir(exist_ok=True)
    meta = json.loads((vdir / "meta.json").read_text(encoding="utf-8"))
    w, h, fps = thong_so(src)

    for clip in meta.get("clips", []):
        ten = clip["ten"]
        ket = tmp / f"{ten}_ket.mp4"
        the_ket(clip["ket"], w, h, fps, ket, tmp)

        # Cắt từng đoạn ra file riêng (tua nhanh tới đoạn), rồi nối: tránh dồn khung hình
        phan = []
        for i, (a, b) in enumerate(clip["doan"]):
            d = b - a
            f = tmp / f"{ten}_{i}.mp4"
            chay(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-i", src, "-t", f"{d}",
                  "-vf", f"fps={fps}", "-af",
                  f"aresample=48000,aformat=channel_layouts=stereo,"
                  f"afade=t=in:d=0.04,afade=t=out:st={d - 0.04:.3f}:d=0.04",
                  "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                  "-c:a", "aac", "-b:a", "192k", f])
            phan.append(f)
        phan.append(ket)
        vao = []
        for f in phan:
            vao += ["-i", f]
        noi = "".join(f"[{i}:v][{i}:a]" for i in range(len(phan))) + f"concat=n={len(phan)}:v=1:a=1[v][a]"
        mp4 = out_dir / f"{ten}.mp4"
        chay(["ffmpeg", "-v", "error", "-y"] + vao + ["-filter_complex", noi, "-map", "[v]", "-map", "[a]",
              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
              "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", mp4])
        chay(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", mp4, "-frames:v", "1",
              out_dir / f"{ten}.png"])
        tags = " ".join(meta.get("hashtags", []))
        (out_dir / f"{ten}_caption.txt").write_text(clip.get("caption", "") + "\n\n" + tags + "\n",
                                                    encoding="utf-8")
        d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                            "csv=p=0", str(mp4)], capture_output=True, text=True).stdout.strip()
        print(f"XONG CLIP: {mp4.name} ({float(d):.1f} giay)", flush=True)

    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()


if __name__ == "__main__":
    main()
