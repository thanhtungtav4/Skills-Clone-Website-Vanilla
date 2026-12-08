# Skills Clone Website Vanilla

Bộ Agent Skills dùng chung cho **Dot và Muse**: dựng lại website bằng HTML/CSS/JS thuần, nhập mẫu vào [Kho Giao Diện](https://github.com/thanhtungtav4/library-ui), rồi kiểm QA/SEO trước khi đánh dấu sẵn sàng.

| Skill | Dùng khi |
|---|---|
| [clone-website-vanilla](skills/clone-website-vanilla/SKILL.md) | Có URL tham khảo và muốn dựng, test, nhập kho hoặc bàn giao cho tác nhân khác. |
| [audit-seo-vanilla](skills/audit-seo-vanilla/SKILL.md) | Audit preview hay production, kiểm index/canonical, metadata và link. Chạy được độc lập. |

## Dùng chung

**QA chạy cục bộ.** Dot/Muse không thêm, bật hoặc chạy GitHub Actions cho quy trình này.

Nguồn chuẩn là hai thư mục dưới `skills/`. Gắn/copy nguyên từng thư mục vào thư mục skill của môi trường hỗ trợ Agent Skills. Giữ tên thư mục cùng cấp để companion link dùng được. Nếu Dot hay Muse chưa có trình nạp custom skill, chỉ định rõ URL của `SKILL.md` và yêu cầu đọc file cùng references tương ứng khi bắt đầu việc. Repo không tự cài skill vào tài khoản hay cấp quyền browser/GitHub.

Ví dụ giao việc:

> Dùng clone-website-vanilla để dựng mẫu từ URL tham khảo. Chỉ lấy ý tưởng bố cục, dùng nội dung và ảnh có quyền. Dựng trang chủ, dịch vụ và liên hệ demo. QA/SEO xong thì tạo PR vào library-ui, không merge.

Dot và Muse dùng **cùng slug, branch/PR và QA_REPORT**. Tác nhân sau tiếp tục từ SHA được bàn giao, không tạo thêm bản song song. Chỉ dùng nội dung/tài sản được phép và không dựng form thật cho demo.

## Tham khảo để mở rộng

- [seo-audit của marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/seo-audit): audit site live sâu hơn, có thể dùng riêng.
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/): đo hiệu năng lab trên máy làm việc.
- [axe-core](https://github.com/dequelabs/axe-core): kiểm accessibility tự động, bổ sung test bàn phím thủ công.

Không cần cài các công cụ này để chạy checker Python cục bộ. Xem [các giới hạn và bước kiểm thêm](skills/audit-seo-vanilla/references/checks.md).
