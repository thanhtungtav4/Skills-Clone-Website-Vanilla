# Hợp đồng nhập một mẫu vào library-ui

Repo: https://github.com/thanhtungtav4/library-ui. Gallery công khai: https://thanhtungtav4.github.io/library-ui/. Kiểm tra repo hiện tại trước khi thay đổi; không phụ thuộc vào tên branch hoặc trường mới chưa merge.

QA chạy cục bộ. Không tạo workflow GitHub Actions hoặc dùng runner của GitHub.

1. Branch mới từ HEAD đã xác nhận. Dùng thư mục slug ở gốc theo `_mau/`. Giữ build tái lập được; chạy build hai lần hoặc so output với tree đã commit nếu chỉnh `dist/`. Nếu đổi thư mục/slug, cập nhật tất cả đường dẫn liên quan.
2. `<slug>/TEMPLATE.md`: tên hiển thị, ngành, luồng, trang, nguồn và quyền dùng ảnh/font, link preview, giới hạn demo và ánh xạ CMS nếu biết. Chụp preview desktop/mobile. Dùng thumbnail WebP 384/768 cùng tỉ lệ nếu gallery đang hỗ trợ; giữ đường dẫn PNG fallback nếu schema hiện tại yêu cầu.
3. Thêm đúng một mục vào registry hiện có (thường `assets/js/templates.js`): slug, tên, category hợp lệ, pages, sections, đường dẫn ảnh, URL preview dưới <slug>/dist/, số liệu đã đo và status. Không xoá mục khác. Preview và ảnh phải tồn tại sau checkout sạch; không chỉ commit file văn bản khi thiếu ảnh/font.
4. Chạy `python3 qa/qa_check.py <slug>` nếu có. Đọc điểm và lỗi thật, không chỉ nhìn exit code: các bản script cũ có thể trả 0 khi không đạt. Mặc định từ 90/100; tuân thủ tiêu chuẩn chặt hơn nếu repo có. Nếu có smoke test, chạy cục bộ qua HTTP; nếu chưa có, kiểm qua browser trên desktop/mobile: gallery → thẻ/chi tiết → preview → trang con → luồng chính. Form: bỏ trống phải bị chặn; nhập giả hợp lệ chỉ thấy thông báo demo. Giỏ: thêm, sửa, xoá, đi qua nhiều trang. Thêm kiểm bàn phím/focus và reduced motion.
5. SEO bắt buộc: title riêng, meta description, một H1 rõ ràng, lang, hình có alt phù hợp, link/asset nội bộ dùng được dưới prefix của Pages. Preview công khai dùng meta robots `noindex` hoặc header triển khai được xác minh; không chặn crawl bằng robots.txt nếu trông cậy vào `noindex`. Preview không xuất hiện trong sitemap production, không canonical về domain mẫu, không đưa dữ liệu kinh doanh giả thành schema production. Nếu port CMS, kiểm lại canonical và index sau khi có URL thật.
6. Ghi QA từng URL, build SHA, viewport, kết quả HTTP/console, luồng thử, SEO/perf và mục chưa đo. Số nội bộ 100/100 không phải Lighthouse. Tách lab/field và không ghi pass cho mục không chạy. Đưa code + ảnh + báo cáo đã lọc dữ liệu vào PR, ghi rõ chưa merge/publish.

Mẫu handoff:
```text
Slug / phạm vi / chế độ quyền:
Git base SHA → branch hoặc PR:
Build + đường dẫn preview đã kiểm:
Luồng chính đã test / chưa test:
SEO / perf / quyền ảnh-font:
Việc còn lại / tác nhân tiếp nhận:
```
