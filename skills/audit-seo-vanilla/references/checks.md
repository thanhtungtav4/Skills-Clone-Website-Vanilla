# Evidence và công cụ SEO

| Nguồn gốc | Dùng khi nào |
|---|---|
| [Google Search Central SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) | Đối chiếu cách Google đọc trang, link và nội dung. Không dùng ngưỡng title/description như điều kiện xếp hạng cứng. |
| [Google: Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) | Công bố demo noindex nhưng vẫn cho bot thấy chỉ thị. Dùng xác thực để bảo vệ preview riêng tư. |
| [Google: Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) | Kiểm canonical, redirect và sitemap không phát tín hiệu trái nhau. Canonical không thay noindex. |
| [coreyhaines31/marketingskills: seo-audit](https://github.com/coreyhaines31/marketingskills/tree/main/skills/seo-audit) | Skill tham khảo bổ sung khi audit site đang chạy và cần phân tích nguyên nhân/ưu tiên. Không phải dependency của quy trình này. |
| [GoogleChrome/Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) | Đo lab lặp lại trên các URL thật; ghi phiên bản, preset, thiết bị và median khi chạy nhiều lần. |
| [Deque axe-core](https://github.com/dequelabs/axe-core) | Bắt lỗi accessibility tự động; bổ sung kiểm tay bàn phím và focus. |
| [Google Rich Results Test](https://search.google.com/test/rich-results) | Kiểm tính hợp lệ của structured data đủ điều kiện. Không dùng cho tài liệu/môi trường riêng tư nếu chưa được phép. |

Script local không kiểm HTTP headers, redirect ngoài site, robots.txt, sitemap, hreflang, render JS, CSS/url(), srcset, Rich Results hay index thực. Preview dùng X-Robots-Tag: chạy script với `--preview-header-noindex` chỉ sau khi đã xác minh header trên URL công khai tương ứng; nếu chưa triển khai được, dùng meta noindex. Ghi redirect chain và test sitemap/hreflang thủ công khi nằm trong phạm vi.

Mẫu finding: **P1 | /dich-vu/ | Canonical trỏ domain cũ | bằng chứng | sửa | xác minh lại**.
