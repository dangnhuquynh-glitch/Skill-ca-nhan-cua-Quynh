---
name: dung-clip-livestream-nerci
description: "Cắt livestream BS Hùng/BS Hải (NERCI) thành clip TikTok/Facebook Reels theo phong cách đã duyệt — kịch bản, đồng bộ tiếng–hình, phụ đề, thẻ minh họa, màn kết, kiểm tra, caption. Dùng khi nói: edit clip, cắt livestream, dựng lô mới, làm clip quảng cáo khóa học."
---

# Dựng clip livestream NERCI (BS Hùng · BS Hải)

Bộ công cụ và cách làm đã chạy thật cho các lô 04/12, 09/12, 12/12/2026. Dùng được cho mọi buổi live mới, mọi người nói (BS Hùng, BS Hải, BS Trà My, MC Tiên…) và cả clip quảng cáo khóa học/seminar.

Trước khi làm, đọc file dự án `claude/ban-giao-dang-clip-BS-Hung.md` (quy tắc đăng, trạng thái, mã số tiếp theo).

## 0. Luật cứng — sai là phải dựng lại
1. **Tiếng và hình tuyệt đối không lệch.** Luôn dựng bảng đồng bộ bằng `prep_source.py`. Không dùng một độ lệch cố định.
2. **Không zoom vào người nói.** Luôn để toàn khung, ai nói cũng thấy đủ người (`crop 720×1280` từ nguồn 720×1440, giữ hết bề ngang).
3. **Đủ chữ, đủ lời.** Mỗi đoạn cắt phải trọn câu, người xem nghe là hiểu. Không ghép mẩu câu rời. Clip dài hơn cũng được.
4. **Chữ trên màn hình chỉ ghi điều bác sĩ đã nói.** Số liệu đáng ngờ: để trong phụ đề đúng lời, không lên thẻ, báo chị. Không thêm số liệu, không "chữa khỏi/đảm bảo".
5. **Gửi kịch bản duyệt trước khi dựng, dựng 1 clip mẫu duyệt trước khi dựng hàng loạt, chỉ đăng khi được yêu cầu.**
6. Thông tin chưa chắc (ngày, học phí, tên chương trình, chữ nghe không rõ): **hỏi chị, không đoán**.

## 1. Cài đặt (mỗi cuộc trò chuyện mới)
```bash
bash <thư mục skill>/scripts/setup.sh <thư mục skill>
```
Chép code vào `/home/claude`, cài font Be Vietnam Pro + icon lucide (npm), faster-whisper, playwright, và thử tạo PhoWhisper-medium (`/home/claude/pho_med_ct2`). Cần Chrome ở `/usr/bin/google-chrome` (nếu không có, sửa `executable_path` trong `render_ov.py`, `outro.py`).

Máy chỉ 2 CPU: mỗi clip render ~12–18 phút, chạy tối đa 2 clip song song. Đĩa hay đầy: xóa `pip cache purge` trước, xóa thư mục tạm `h<id>` của chính mình sau khi render xong; muốn xóa file khác phải hỏi.

**Tiến trình nền bị dừng vài phút sau khi kết thúc lượt trả lời.** Khi render hàng loạt, giữ lượt bằng các lệnh chờ ≤10 phút liên tiếp, gửi clip xong tới đâu gửi tới đó.

## 2. Chuẩn bị nguồn
```bash
python3 prep_source.py L13 /mnt/user-data/uploads/<file>.mp4
```
Tạo `v/audio/L13.wav` (16k), `v/audio/L13raw.wav` (48k), `v/L13_map.npy` (đồng bộ), `v/L13_f0.npy` (cao độ), `v/tr/L13_small.jsonl` (chép lời). Script in ra các chỗ **mất tiếng** — từ chỗ đó trở đi tiếng trôi so với hình; bảng map đã bù.

**Vì sao cần map:** ffmpeg giải mã tiếng liên tục, các chỗ hụt tiếng bị dồn lại, nên lời có mốc giây theo "giờ tiếng liên tục". Hình thì theo pts thật. Map đổi giờ tiếng liên tục → giờ hình (gói thứ i ↔ i×1024/sr, pts làm đơn điệu). Mọi mốc giây trong spec đều là **giờ tiếng liên tục**.

Kiểm tra map (bắt buộc khi có chỗ mất tiếng):
```bash
ffmpeg -ss 1140 -t 30 -i SRC -vn -af aresample=async=1:first_pts=0 -ac 1 -ar 8000 /tmp/pt.wav
```
rồi so khớp tương quan với `L13raw.wav` tại một mốc sau chỗ hụt: giờ tìm được phải bằng `np.interp(t, map[0], map[1])`, sai < 10 ms.

**Chép lời từng chữ chính xác** cho đoạn sẽ dựng: sửa danh sách `J` trong `/tmp/pho12.py` thành `[('L13',a,b),…]` (đoạn 30–130 giây, chồng nhau vài giây) rồi chạy nền (`nohup`). Ra `v/tr/L13_<a>_words.json`. PhoWhisper tốn ~2,7 GB RAM, chậm hơn nhiều khi đang render.
- Xem lời: `python3 /tmp/ww.py L13_<a> <từ giây> <đến giây>` → `giây:chữ`.
- Pho hay bỏ sót câu lặp lại hoặc dính một chữ kéo dài nhiều giây: lấy chữ từ `L13_small.jsonl` (trường `w`) ghi thành `v/tr/L13s_<a>_words.json`, và tạo bản pho đã lọc bỏ khoảng đó (`L13_<a>b`) để hai nguồn không chồng nhau.

## 3. Ai đang nói
- Cao độ: `f=np.load('v/L13_f0.npy')[0]` (20 điểm/giây), trung vị khác 0 của đoạn. Lô 12/12: **BS Hùng ~135–160 Hz** (nói hăng lên ~185), **BS Hải ~195–230 Hz**.
- Lời: BS Hùng hay gọi "các chị", BS Hải hay gọi "mọi người" (không tuyệt đối).
- **Luôn xác nhận bằng hình** trên tờ tổng khung hình. Mã clip theo người nói chính; khác kịch bản thì đổi mã và báo chị.

## 4. Kịch bản (gửi duyệt)
Theo khung trong file bàn giao: mã, file·mốc (mm:ss), dài, câu hỏi, khối xanh/đỏ, câu sốc nguyên văn kèm mốc. Lưu `claude/kich-ban-cat-livestream-<dd-mm>.md`. Ghi đoạn bỏ (chờ live, bán hàng, sách…), đoạn quảng cáo khóa học thì ghi mốc riêng (có thể làm clip NERCI_xx). Ghi "Số liệu bác sĩ nói, chưa đối chiếu nguồn".

## 5. Viết spec 1 clip
File `specs/c<lô>.py` đăng ký nguồn (xem `specs/c12.py`):
```python
mk.SRC['L13']='/mnt/user-data/uploads/<file>'; mk.RAW['L13']='v/audio/L13raw.wav'; mk.MAP['L13']='v/L13_map.npy'
```
`run12(C)` ép khung toàn cảnh (`zooms` chỉ `wide`) và màn kết chung. Spec clip `specs/H<mã>.py` (mẫu: `H154.py` hỏi–đáp 2 người, `H161.py` có 3 thẻ, `H165.py` clip quảng cáo seminar):
- `id`, `src`, `wfiles` (các file lời), `out` (tên file: `HUNG_166_Chu_de_khong_dau.mp4`), `pill` (`PU`=BS Hùng, `PH`=BS Hải, hoặc chuỗi riêng).
- `cold=(a,b)`: câu sốc đưa lên đầu (lặp lại đúng đoạn có trong main là bình thường).
- `main=[(a,b),…]`: các đoạn, **đặt đúng khoảng lặng, trọn câu**. Thứ tự trong list = thứ tự trong clip (có thể đảo, vd câu giới thiệu đưa lên đầu).
- `drop=[(a,b)]`: bỏ chữ ảo giác của máy.
- `fixes=fx([(sai,đúng),…])`: sửa phụ đề theo cụm từ; thay bằng `''` để xóa chữ đệm (ờ, à, á, nha). So khớp theo nguyên từ (không khớp giữa chữ), không phân biệt hoa thường; chữ đệm thường gặp đã tự bỏ (`FILL` trong `mk.py`).
- `kw=K(...)`: từ khóa tô vàng.
- `big=('KHỐI XANH','KHỐI ĐỎ?!')`.
- `question=(nhãn, nội dung, a, b)` hoặc list nhiều cái: thẻ câu hỏi khán giả.
- `tags=[('L'|'R', tên, chức danh, a, b)]`: thẻ tên; `HUNG`, `HAI2` có sẵn. L = người bên trái khung.
- `scenes=[('steps',a,b,dict(title=…,steps=[[chữ, giây hiện, màu],…]))]`: thẻ minh họa. **Chip xếp đúng thứ tự giây**, tối đa ~3 chip, ≤6 chữ, màu `G` xanh đúng/được, `R` đỏ cảnh báo, `Y` vàng nhấn. Một thẻ phải nằm trọn trong 1 đoạn main.
- `endq`: câu hỏi kêu gọi bình luận ở màn kết.

Chạy:
```bash
python3 specs/H166.py build    # in phụ đề kèm giây: ĐỌC KỸ, sửa fixes/main tới khi đủ chữ, đúng chữ
bash /tmp/q12b.sh 166 167 ...  # build + render tuần tự, ghi logs12/queue.log, xóa h<id> khi xong
```
(tạo `logs12/` trước; chạy 2 hàng song song cho 2 CPU.)

## 6. Kiểm tra trước khi gửi (mỗi clip)
```bash
bash /tmp/qc.sh out/<file>.mp4   # thời lượng hình/tiếng, LUFS (≈ -14 đến -15,5), tờ tổng /tmp/cs_<tên>.jpg
```
Mở tờ tổng (Read) và soát: khung toàn cảnh, người nói không bị khuất; thẻ tên đúng người; pill đúng tên; thứ tự chip; **camera không bị tay/người che** (có thì cắt đoạn đó, báo chị); chữ không che mặt; màn kết đúng. Tiếng–hình: đã đảm bảo bằng map; nếu nghi ngờ thì làm phép kiểm map ở mục 2.

Gửi bằng SendUserFile theo từng đợt 2–4 clip, kèm 1 câu ghi những gì đã đổi so với kịch bản và số liệu cần bác sĩ xác nhận.

## 7. Caption
- TikTok: 1 câu + đúng 5 hashtag, luôn có `#bshungdinhduong #nerci`.
- Facebook: bản đầy đủ có emoji, chỉ điều bác sĩ đã nói, dòng cuối "📩 Nhắn tin cho Trang để được hỗ trợ tư vấn dinh dưỡng.", không hotline, link Shopee gắn qua "Thêm sản phẩm".
- BS Hải nói chính: "BS Hải (Bác sĩ Chuyên khoa I, NERCI) chia sẻ:". BS Hùng: "TS.BS Đặng Ngọc Hùng (Viện trưởng NERCI) chia sẻ:".
- Lưu `claude/caption-<n>-clip-<dd-mm>.md` (mẫu: `caption-15-clip-12-12.md`).

## 8. Lỗi đã gặp và cách tránh
| Lỗi | Cách tránh |
|---|---|
| Tiếng lệch ~2 s sau phút 17 (file mất tiếng giữa chừng) | Map từ pts gói tiếng (`prep_source.py`) |
| Zoom làm khuất người | Chỉ khung `wide` (`run12` đã ép) |
| Clip quảng cáo bị mất chữ, khó hiểu | Lấy đoạn trọn câu, chấp nhận clip dài |
| Chip thẻ sai thứ tự | Xếp `steps` theo giây tăng dần |
| Pill ghi BS Hùng cho clip BS Hải | `pill=PH`; sửa spec **trước** khi hàng đợi chạy tới clip đó |
| Dấu cách thừa khi thay chữ bằng `''` | `wfix` đã lọc chữ rỗng — giữ nguyên dòng đó trong `mk.py` |
| "1,2–1,5" mất dấu phẩy | `mk.py` chỉ bỏ `.,` ở hai đầu chữ |
| Thẻ trùng thẻ tên/thẻ câu hỏi | `declash()` tự lùi thẻ hoặc cắt ngắn thẻ tên |
| Pho bỏ sót câu / chữ kéo dài nhiều giây | Ghép chữ từ bản small cho đoạn đó |
| Script chờ bằng `pgrep -f "q12.sh 161"` tự khớp chính nó → treo | Chờ theo PID, hoặc đặt mẫu tìm trong file script |
| Render lại báo lỗi vì thư mục `h<id>` đã xóa | Dùng `q12b.sh` (build trước rồi render) |
| Câu sốc là nhận định chuyên môn gây tranh cãi | Chọn câu khác, báo chị |
