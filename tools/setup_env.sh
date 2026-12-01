#!/usr/bin/env bash
# Cài toàn bộ môi trường dựng video (Ubuntu/Debian). Dùng chung cho GitHub Actions và Codespaces.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

GOI="ffmpeg libcairo2-dev libpango1.0-dev pkg-config python3-dev build-essential \
texlive-latex-base texlive-latex-recommended texlive-latex-extra \
texlive-fonts-recommended texlive-fonts-extra texlive-science dvisvgm \
fonts-dejavu-core fontconfig curl ca-certificates"

# Kho gói của Ubuntu thỉnh thoảng lỗi 503 giữa chừng -> thử lại tối đa 4 lần
APT_OPT="-o Acquire::Retries=5 -o Acquire::http::Timeout=30"
for lan in 1 2 3 4; do
  echo "--- Cai goi he thong, lan thu $lan ---"
  sudo apt-get $APT_OPT update -y || true
  if sudo apt-get $APT_OPT install -y --no-install-recommends $GOI; then
    break
  fi
  if [ "$lan" = "4" ]; then
    echo "Khong tai duoc goi he thong sau 4 lan thu." >&2
    exit 1
  fi
  sleep 25
done

# Font Be Vietnam Pro (thiết kế riêng cho tiếng Việt, giấy phép OFL)
mkdir -p "$HOME/.fonts"
for w in Regular Medium SemiBold Bold; do
  curl -fsSL "https://github.com/google/fonts/raw/main/ofl/bevietnampro/BeVietnamPro-$w.ttf" \
    -o "$HOME/.fonts/BeVietnamPro-$w.ttf" || echo "Bo qua font $w"
done
fc-cache -f

python3 -m pip install --upgrade pip
python3 -m pip install manim || python3 -m pip install --break-system-packages manim
manim --version
fc-list | grep -i "Be Vietnam" | head -2 || echo "CANH BAO: chua co font Be Vietnam Pro, Manim se dung font thay the"
