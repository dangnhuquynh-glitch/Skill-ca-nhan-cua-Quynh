---
name: "anatomy"
description: "Vẽ hình minh họa isometric SVG tương tác, chi tiết cao, giải thích một ý tưởng kỹ thuật bằng một cỗ máy thật (kèm WebGL, 3D, in PDF A4). Dùng khi cần hình minh họa, sơ đồ giải thích, explainer cho web/bài viết."
---

# Anatomy (skill gốc: github.com/wheresryan22/anatomy, giấy phép MIT)

Skill này dựng các hình minh họa isometric (phối cảnh đẳng cự) bằng SVG, tương tác được, trong đó **chính vật thể là lời giải thích**: thay vì vẽ hộp, mũi tên, nhãn chữ, ta bịa ra một cỗ máy/dụng cụ thật (giàn thử, đồng hồ so, tủ ngăn kéo, ổ khóa, máy vẽ...) mà cách nó vận hành chính là khái niệm cần giải thích. Hình gồm nhiều chi tiết nhỏ chính xác, đổ bóng 4 tông, thứ tự vẽ đúng chiều sâu, đặt trong một thẻ (card) có tiêu đề, gợi ý tương tác, số đọc trực tiếp và chuyển động êm. Có thể thêm shader WebGL (lửa, nước, ánh đèn), chế độ 3D xoay được, và in ra PDF A4.

Dùng skill này cho mọi dự án khi người dùng cần: hình minh họa isometric, sơ đồ/hình giải thích cho tài liệu, bài blog, landing page, bài viết, explainer tương tác, hoặc SVG cho thấy một hệ thống/quy trình/thành phần hoạt động thế nào — kể cả khi họ không nói chữ "isometric".

## Bước 0 — Lấy bộ công cụ (bắt buộc)

Skill phụ thuộc vào bộ kit, tài liệu tham khảo, script kiểm tra và 9 ví dụ mẫu nằm trong repo. Luôn tải về trước khi làm (vào một thư mục mới, riêng, vì đây là mã tải về):

```sh
mkdir -p ~/skills-src && cd ~/skills-src
git clone https://github.com/wheresryan22/anatomy.git anatomy 2>/dev/null || (cd anatomy && git fetch -q)
cd anatomy && git checkout -q 1482e8469b0a9e0d8cc18ea2740a01423d29ae80
```

(Phiên bản đã được kiểm tra ngày 17/11/2026. Chỉ cập nhật lên bản mới hơn khi người dùng yêu cầu, và đọc lại SKILL.md của bản mới trước khi dùng.)

Sau đó **đọc toàn bộ `SKILL.md` trong repo** và làm theo đúng hướng dẫn ở đó. Mọi đường dẫn như `kit/`, `references/`, `scripts/`, `examples/` đều tính từ thư mục repo này. Cần Node.js 20.10+ và Chrome/Chromium cho bước kiểm tra (cài nếu thiếu).

## Tóm tắt quy trình (chi tiết nằm trong SKILL.md gốc)

1. **Xác định quy mô trước:** Figure (40–80 chi tiết, làm luôn), Hero (80–150 chi tiết, khoảng 2–4 giờ — báo trước), Epic (6 giờ trở lên — không tự làm, đề xuất bản Hero thay thế). Có trang mở được trên trình duyệt trong giờ đầu.
2. **Sự thật trước:** thu thập số liệu, hành vi thật; viết model thuần (pure module) điều khiển mọi chuyển động và số đọc.
3. **Bịa ra vật thể:** một cỗ máy mà cơ chế khớp 1-1 với khái niệm; nói trong một câu cái gì chuyển động và chuyển động đó nghĩa là gì.
4. **Danh sách chi tiết** (ít nhất 40): đế, kết cấu, cơ cấu, núm điều khiển, đối tượng chính (phần duy nhất được làm sáng).
5. **Lên kế hoạch không gian & camera**, rồi **dựng hình học một lần** bằng kit.
6. **Vẽ từ sau ra trước, dưới lên trên**; có ống/cáp/chi tiết tròn thì dùng `audit.mjs` để chứng minh thứ tự chiều sâu.
7. **Đóng khung thẻ:** `Fig n`, tiêu đề, gợi ý, số đọc trực tiếp; chữ không nằm trong hình vẽ.
8. **Làm cho sống động:** chuyển động theo thời gian, lò xo thật, tour tự chạy khi rảnh, tôn trọng reduced motion (giảm chuyển động).
9. **Kiểm tra như một nhà phê bình:** chụp màn hình desktop/điện thoại, phóng to 4× mọi mối nối ở cả giao diện sáng và tối, chạy `--audit` và `scripts/lines.mjs` về 0 lỗi, xem từng ảnh PNG.

Mở ví dụ gần nhất trước khi bắt đầu (`examples/dial-indicator/` là nhỏ nhất; `examples/test-rig/` là chuẩn chất lượng; `examples/raptor-engine/` là chuẩn cho shader).

## Lưu ý khi áp dụng

- Trả lời người dùng bằng tiếng Việt; thuật ngữ tiếng Anh thì mở ngoặc giải nghĩa.
- Kết quả là trang HTML tự chứa: đăng thành artifact (trang web có link chia sẻ) theo quy tắc chung, hoặc gửi file `.html`/`.svg` nếu người dùng yêu cầu file.
- Chỉ đăng hình lên community gallery của tác giả (`references/publish.md`) khi người dùng yêu cầu rõ ràng và đồng ý — không bao giờ tự đẩy.
- Với nội dung kinh doanh (ví dụ quy trình bán hàng, chuỗi cung ứng, sản phẩm sức khỏe), vẫn áp dụng nguyên tắc "vật thể là lời giải thích": chọn một cỗ máy/dụng cụ quen thuộc ẩn dụ cho quy trình, số liệu hiển thị phải đúng sự thật, không bịa.