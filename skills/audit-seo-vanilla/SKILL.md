---
name: audit-seo-vanilla
description: Audit technical and on-page SEO of static HTML demos, GitHub Pages subpaths, or owned production pages using URL-level evidence. Use before marking a library-ui template ready or when asked about crawlability, indexability, canonicals, metadata, structured data, or SEO regressions.
---

# Audit SEO cho website tĩnh và template

Mặc định chỉ đọc. Chạy các kiểm tra cục bộ; không thêm, bật hoặc chạy GitHub Actions. Xác định URL/phạm vi, deploy prefix, chế độ `preview` hay `production`, và URL nào cần index. Không sửa site, submit sitemap hay yêu cầu index nếu chưa được giao. Không gửi URL staging riêng tư lên dịch vụ audit bên thứ ba.

1. **Local (Python 3.10+):** chạy `python3 <skill-dir>/scripts/audit_static.py <dist> --mode preview` cho demo công khai; hoặc `--mode production --base-url https://example.com/path/` cho site dự kiến index. Script chỉ đọc HTML và link/file nội bộ, không crawl mạng; ghi JSON vào stdout, trả 1 nếu có lỗi. Đọc kết quả, xử lý vấn đề cần browser/HTTP riêng; xem [tài liệu kiểm tra](references/checks.md).
2. **HTTP và index:** trên URL đã triển khai, ghi ngày giờ, status/redirect, final URL, robots meta và X-Robots-Tag. Kiểm robots.txt ở root của origin và sitemap nếu có. Preview không index; production kiểm canonical đúng origin/prefix, nhất quán với link/sitemap; URL redirect, noindex, lỗi và URL demo không nên lọt vào sitemap production.
3. **Từng loại trang:** title, mô tả, H1, lang, link nội bộ, điều hướng và alt có ngữ cảnh; đối chiếu HTML server với DOM render khi nội dung phụ thuộc JS. Kiểm JSON-LD theo nội dung hiển thị; không đánh dấu giá, rating hay thông tin doanh nghiệp giả. Chỉ kiểm hreflang với site đa ngôn ngữ thực sự.
4. **Hiệu năng và UX:** dùng Lighthouse chạy cục bộ làm test lab, axe-core và bàn phím để kiểm accessibility. Nếu có dữ liệu CrUX/Search Console phù hợp, ghi thiết bị, URL/origin và kỳ đo riêng. Dữ liệu không đủ thì ghi chưa đo; không suy ra index hay xếp hạng từ điểm Lighthouse.
5. **Báo cáo:** mỗi finding ghi mức độ, URL, bằng chứng, cách sửa, bước xác minh lại. Ưu tiên noindex nhầm trên production, canonical sai, lỗi HTTP/asset và sitemap trước các chỉnh sửa nội dung. Phân biệt xác nhận, nghi ngờ và không áp dụng.

Công cụ ngoài repo là tùy chọn; rà nguồn và quyền trước khi cài. Xem [nguồn và công cụ](references/checks.md).
