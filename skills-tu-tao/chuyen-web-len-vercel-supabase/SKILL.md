---
name: "chuyen-web-len-vercel-supabase"
description: "Chuyển web Google Apps Script/Google Sheet của bất kỳ dự án nào sang Vercel + Supabase, tự thao tác GitHub/Vercel/Supabase bằng trình duyệt và nạp dữ liệu cũ. Dùng khi nói: đưa web lên Vercel, chuyển web, nạp dữ liệu."
---

# Chuyển web Apps Script / Sheet sang Vercel + Supabase

Dùng cho mọi web nội bộ (lịch, chấm công, kho, đặt hàng…) của mọi thương hiệu/dự án. Trả lời Bee ngắn, tiếng Việt, không đoán số liệu.

## 0. Kiểm tra trước khi làm
- Mở trang commits của repo (github.com/<user>/<repo>/commits/main) và xem web thật: việc có thể đã được làm ở phiên khác. Nếu đã xong thì báo lại, không làm lại.
- Đọc code cũ: Mã.gs/Code.gs (tên sheet, cột, hàm lưu, luật kiểm tra). Lưu ý doGet có thể phục vụ biến HTML trong Mã.gs (vd TRANG_HTML) chứ không phải Index.html.
- Có bản thiết kế (artifact Design) thì làm theo bản đó; chưa có thì thiết kế trước, Bee duyệt rồi mới code.

## 1. Kiến trúc chuẩn
- `index.html` một file (giao diện, điện thoại + máy tính), `api/*.js` (hàm Node trên Vercel), `lib/sb.js` (gọi Supabase REST bằng khoá service_role từ biến môi trường), `supabase/schema.sql`, `vercel.json`, `README.md`.
- Supabase: bật RLS, thu quyền anon/authenticated; chỉ service_role dùng được. Ghi dữ liệu qua hàm RPC `security definer` có khoá advisory, bắt buộc tên người sửa, kiểm tra luật (vd trùng giờ), ghi bảng nhật ký `change_log` (giờ, thao tác, ngày, tiêu đề, người) và bảng `meta` (cập nhật lần cuối).
- Giao diện: khi đang tải/lỗi hiện màn trạng thái + nút Thử lại, không bao giờ hiện "trống" giả. `?demo=1` mới dùng dữ liệu mẫu.
- Thử schema và RPC trên Postgres cục bộ trước khi dán lên Supabase.

## 2. Supabase (trình duyệt dựng sẵn)
- Tạo project vùng Singapore. Ô chọn vùng là select ẩn: dùng form_input. Nút không ăn click khi khung bị ẩn: dùng JS `button.click()`.
- SQL Editor: `monaco.editor.getModels()[0].setValue(sql)` rồi click nút Run; đọc kết quả bằng `textContent` của `[role=gridcell]` (innerText rỗng).

## 3. Lấy và nạp dữ liệu cũ
- Đọc Sheet bằng gviz từ chính tab docs.google.com: `fetch('/spreadsheets/d/<ID>/gviz/tq?tqx=out:csv&headers=1&sheet=<Tên>')`. Điều hướng thẳng tới CSV sẽ thành tải file; dùng `tqx=out:html` nếu cần xem.
- Chuyển dữ liệu sang tab khác origin bằng `window.name` qua điều hướng cùng tab (popup bị chặn).
- Nạp vào Supabase bằng SQL insert trong SQL Editor. Đối chiếu số dòng, mốc cập nhật cuối, nhật ký.

## 4. Đẩy code lên GitHub khi chưa nối connector
- Thử `add_repo` trước; báo lỗi "link your GitHub account" thì làm qua trình duyệt. Repo tạo **Private**.
- Trong container: gói các file thành JSON {đường_dẫn: nội dung} → gzip → base64 → cắt khúc ≤20.000 ký tự (in từng khúc, đếm đủ số khúc).
- Trên tab github.com: lưu từng khúc vào sessionStorage, ghép, giải nén bằng `DecompressionStream('gzip')` qua writer/reader (cách `new Response(stream)` có thể lỗi "Failed to fetch"), lưu JSON vào sessionStorage.
- Mỗi file: mở `/<user>/<repo>/new/main?filename=<đường_dẫn>` → đợi 1,5 giây → focus `.cm-content` → phát `ClipboardEvent('paste')` có DataTransfer chứa nội dung → click "Commit changes..." → click "Commit changes" trong hộp thoại.
- Kiểm tra: `fetch('/<user>/<repo>/raw/main/<đường_dẫn>')` phải trùng từng ký tự với bản gốc.
- File rất lớn có sẵn trên repo cần đọc: tách data URI, gzip+base64 trong trình duyệt rồi mới chuyển ra.

## 5. Vercel
- vercel.com/new: nếu không thấy repo, ứng dụng Vercel trên GitHub đang giới hạn repo → github.com/settings/installations/<id> thêm repo (cần Bee đồng ý trước).
- Import → kiểm tra Team và Project Name → Deploy. Vercel có thể hỏi mã xác minh 6 số qua Gmail: nhờ Bee tự nhập, chờ hộp thoại biến mất rồi chạy tiếp.
- Nối database: Supabase › Project Settings › Integrations › Vercel › Add new project connection → chọn project → Connect (cần Bee đồng ý). Kiểm tra trang Environment Variables có SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY.
- Redeploy: Deployments › nút "Deployment Actions" › Redeploy.

## 6. Kiểm tra trước khi báo xong
- `/api/data`: ok=true, đủ số dòng, mốc cập nhật khớp web cũ.
- Thử ghi không để lại dấu vết: thiếu tên phải bị chặn; dữ liệu trùng luật phải bị từ chối; số dòng không đổi.
- Mở web, chụp màn hình; kiểm tra máy tính bằng resize_window 1280×800, xong trả về preset desktop.
- Trước khi chuyển hẳn: so mốc nhật ký cuối của Sheet cũ với lúc nạp; có sửa mới thì nạp lại. Dặn Bee gửi link mới, ngưng link cũ.

## An toàn (bắt buộc)
- Không tự gõ mật khẩu, khoá API, token, mã xác minh; khoá database chỉ đi qua tích hợp Supabase↔Vercel.
- Cấp quyền ứng dụng (GitHub App, OAuth, tích hợp) phải hỏi Bee một lần rõ ràng trước; repo để Private.
- Bee đang bấm cùng trên trình duyệt: kiểm tra lại trạng thái trang trước mỗi bước.

## Báo cáo cuối cho Bee
Ngắn: link web mới; dữ liệu đã nạp (số dòng, mốc cập nhật); đã thử gì; dữ liệu lưu ở đâu (bảng nào, xem ở đâu); việc Bee cần làm tiếp (gửi link, ngưng link cũ).
