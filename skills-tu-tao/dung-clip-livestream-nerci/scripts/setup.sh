#!/bin/bash
# Cài môi trường dựng clip vào /home/claude (chạy 1 lần mỗi cuộc trò chuyện mới).
# Dùng: bash setup.sh /duong/dan/thu-muc-skill
set -e
S=${1:-$(dirname $(dirname $(readlink -f $0)))}
H=/home/claude; mkdir -p $H/specs $H/v/audio $H/v/tr $H/c1 $H/out $H/logs $H/fonts
cp $S/scripts/*.py $S/scripts/*.js $S/scripts/*.css $H/
cp $S/scripts/specs/*.py $H/specs/
cp $S/scripts/qc.sh $S/scripts/ww.py $S/scripts/pho12.py $S/scripts/q12b.sh /tmp/
cp $S/assets/logo_nerci_card.png $H/v/; cp $S/assets/sfx_*.wav $H/c1/
# font Be Vietnam Pro + bộ icon lucide (npm)
cd $H/fonts
[ -d package ] || { npm pack @fontsource/be-vietnam-pro@5 >/dev/null && tar xzf fontsource-be-vietnam-pro-*.tgz; }
[ -d lucide ] || { npm pack lucide-static >/dev/null && mkdir -p lucide && tar xzf lucide-static-*.tgz -C lucide; }
# thư viện Python
pip install --break-system-packages -q faster-whisper playwright opencv-python-headless numpy soundfile 2>/dev/null || true
which google-chrome >/dev/null || echo "CẢNH BÁO: không có /usr/bin/google-chrome — sửa executable_path trong render_ov.py, outro.py (hoặc playwright install chromium)"
# PhoWhisper-medium (đoạn khó nghe) — cần mạng tới huggingface
if [ ! -d $H/pho_med_ct2 ]; then
  pip install --break-system-packages -q ctranslate2 transformers 2>/dev/null || true
  ct2-transformers-converter --model vinai/PhoWhisper-medium --output_dir $H/pho_med_ct2 --quantization int8 \
    || echo "Không tải được PhoWhisper: dùng whisper small/large-v3-turbo thay, báo chị."
fi
echo SETUP_OK
