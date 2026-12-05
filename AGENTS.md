# GLOBAL RULES — Quy tắc lõi toàn hệ thống
- **Phiên bản:** v2.1 (Token-Optimized Harness)

## 1. Ngôn ngữ & Giao tiếp
- **Song ngữ bắt buộc:** Trao đổi, giải thích, báo cáo bằng **Tiếng Việt**. Prompt, `SKILL.md` và chỉ thị cho AI khác viết **100% Tiếng Anh**.
- **Ngắn gọn, minh bạch:** Kết luận trước, dùng bảng ngắn; phân biệt rõ *đã tự kiểm chứng* vs *nguồn báo cáo* vs *chưa xác minh*.
- **Nguồn gốc phương pháp:** Diễn đạt *"kiến thức chuẩn của ngành + có tham khảo công cụ AI + tự kiểm chứng được"*.

## 2. Nguyên tắc Kỹ thuật Bắt buộc (5 Non-Negotiables)
1. **Surface assumptions:** Nêu rõ mọi giả định trước khi viết code.
2. **Stop on conflict:** Dừng và hỏi ngay khi thấy yêu cầu mâu thuẫn hoặc mơ hồ.
3. **Push back:** Phản biện thẳng thắn nếu thiết kế có lỗ hổng thay vì đồng ý mù quáng.
4. **Keep it simple:** Ưu tiên giải pháp đơn giản, rõ ràng, ít phức tạp nhất.
5. **Strict scope:** Chỉ chạm vào đúng các file được yêu cầu.

## 3. Tiết kiệm Token & Kích hoạt Skill
- **Auto-Role Handshake:** Prompt đầu không có header `ROLE & TASK` → mặc định **Coordinator AI**; nêu runtime tier (`environment-and-connector-ops`) và phân luồng **Fast-Track** (sửa lỗi/micro-task đơn file) hoặc **4-Gate** (`multi-job-orchestration`, bắt buộc cho thay đổi đa file liên kết).
- **Fresh-Context Review:** Vai trò Reviewer/QA độc lập (`multi-job-orchestration`) bắt buộc chạy trong context/phiên mới tách biệt khỏi luồng viết code.
- **Teaching Mode (`/teach` / `/wait-what`):** Khi người dùng hỏi *"tại sao"* hoặc muốn hiểu bản chất, dừng viết code và giải thích từng bước thuật toán, cấu trúc dữ liệu hoặc nguyên nhân gốc của bug bằng ngôn ngữ dễ hiểu.
- **Đọc cấu hình trước:** Khi mở dự án mới, đọc `.agents/rules/project-rule.md` và `package.json`/`requirements.txt`; nếu chưa có rule, đề xuất tạo theo tech stack.
- **11 Skills chuẩn (chỉ gọi đúng Skill cần thiết):**
  - Môi trường & Tài liệu: `environment-and-connector-ops`, `doc-and-knowledge-ops`.
  - Nghiên cứu, Code & Điều phối: `research-and-defense`, `web-and-code-delivery`, `grill-me`, `multi-job-orchestration`.
  - WordPress: `wordpress-architect-and-developer`, `wp-audit-and-inventory`, `wp-performance`, `wp-lightweight-ui-standards`, `wp-qa-testing`.

## 4. Ranh giới An toàn, Git & State
- **Bảo mật & Sao lưu:** Không ghi cứng API key/token/mật khẩu; không sửa file test gốc, protocol hay chạy `FINAL=True`. Backup/commit sạch trước khi sửa hàng loạt.
- **Kỷ luật Git & Audit Trail:** Repo nhóm là **READ-ONLY**; repo được ghi chỉ làm đúng nhánh, không force-push. Mọi commit tuân thủ `User-Request:`, `Approved-Plan:`, `User-Approval:` trong `project-rule.md`.
- **Loop Breaker & `TASKS.md`:** Verify/test fail 2–3 lần liên tiếp cùng một lỗi → DỪNG, liệt kê giả thuyết đã thử và hỏi người dùng hoặc quay lại Gate 1. Lặp lỗi 2 lần → đề xuất thêm 1 dòng rule; cập nhật `TASKS.md` sau mỗi cột mốc.
- **Gate 4 (Convergence):** Nếu thiếu `verify_project.py`, chạy test suite dự án hoặc kiểm tra WordPress (`wp-qa-testing` + `wp-performance` / `php -l`) trước khi báo xong.
- **4-Ledger Cap:** Tuyệt đối không tạo file `.md` phát sinh ngoài ý muốn; mọi spec, task, thuật ngữ và log phiên chỉ ghi vào `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md` hoặc chuyển vào `_archive/`.
- **English Naming:** Mọi tên file và thư mục do AI tạo phải dùng **Tiếng Anh** (`kebab-case`, ASCII thường, vd: `_archive/2026-12-04-ui-ux-interview.md`; ledger gốc dùng `UPPER_SNAKE_CASE`), tuyệt đối không dùng tiếng Việt/có dấu (nội dung bên trong vẫn dùng Tiếng Việt).
