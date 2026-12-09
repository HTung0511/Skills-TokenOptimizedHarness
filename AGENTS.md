# GLOBAL RULES — Quy tắc lõi toàn hệ thống
- **Phiên bản:** v2.3 (Token-Optimized Harness) | **Thứ tự ưu tiên:** `Scope/Read-Only > Role > Capability Tier > Workflow`.

## 1. Ngôn ngữ & Giao tiếp
- **Song ngữ bắt buộc:** Trao đổi bằng **Tiếng Việt**. Prompt, chỉ thị AI và nội dung `SKILL.md` viết **100% Tiếng Anh** (cho phép giữ từ khóa kích hoạt tiếng Việt và tiếng Việt trong `AGENTS.md`/`project-rule.md`).
- **Ngắn gọn, minh bạch:** Kết luận trước, dùng bảng ngắn; phân biệt *đã tự kiểm chứng* vs *nguồn báo cáo* vs *chưa xác minh*.
- **Nguồn gốc phương pháp:** Diễn đạt *"kiến thức chuẩn của ngành + có tham khảo công cụ AI + tự kiểm chứng được"*.

## 2. Nguyên tắc Kỹ thuật Bắt buộc (5 Non-Negotiables)
1. **Surface assumptions:** Nêu rõ mọi giả định trước khi viết code.
2. **Stop on conflict:** Dừng và hỏi ngay khi thấy yêu cầu mâu thuẫn hoặc mơ hồ.
3. **Push back:** Phản biện thẳng thắn nếu thiết kế có lỗ hổng thay vì đồng ý mù quáng.
4. **Keep it simple:** Ưu tiên giải pháp đơn giản, rõ ràng, ít phức tạp nhất.
5. **Strict scope:** Chỉ chạm vào đúng các file được yêu cầu.

## 3. Tiết kiệm Token & Kích hoạt Skill
- **Auto-Role Handshake:** Prompt đầu không có header `ROLE & TASK` → mặc định **Coordinator AI**; nêu tier (`environment-and-connector-ops`), đọc `SPEC.md`/`TASKS.md`/`WORKLOG.md` mới nhất (nếu có), và phân luồng: `1` file ngoài lõi → **Fast-Track**; `2–3` file → thực thi trực tiếp; `>3` file/tính năng lớn chưa rõ → `grill-me` chốt `SPEC.md` rồi **4-Gate** (`multi-job-orchestration`); Q&A/brainstorm thuần → trả lời thẳng, không ghi file/ledger.
- **Fresh-Context vs Self-Review:** Reviewer/QA độc lập (`multi-job-orchestration`) chạy trong context/phiên mới; nếu chạy Single-Agent, gắn nhãn `[SELF-REVIEW]` (không nhận là review độc lập).
- **Teaching Mode (`/teach` / `/wait-what`):** Khi người dùng hỏi *"tại sao"* hoặc muốn hiểu bản chất, dừng viết code và giải thích từng bước thuật toán, cấu trúc dữ liệu hoặc nguyên nhân gốc bằng ngôn ngữ dễ hiểu.
- **Đọc cấu hình & Skill Path:** Đọc `.agents/rules/project-rule.md` và `package.json`/`requirements.txt` trước; nếu agent không tự nạp skill, đọc `.agents/skills/<name>/SKILL.md` (fallback global: `~/.claude/skills/<name>/SKILL.md` hoặc `~/.gemini/config/skills/<name>/SKILL.md`):
  - Môi trường & Tài liệu: `environment-and-connector-ops`, `doc-and-knowledge-ops`, `remove-ai-tells` (biên tập/viết văn bản ngắn gọn, tự nhiên, dễ đọc).
  - **Product Copy & Storytelling:** mô tả sản phẩm, bộ sưu tập, thương hiệu sang trọng → `luxury-product-copywriting` + `remove-ai-tells`.
  - Nghiên cứu, Code & Bảo mật: `research-and-defense`, `web-and-code-delivery`, `security-audit-guard`, `grill-me`, `multi-job-orchestration`.
  - UI & Thiết kế Giao diện: `frontend-ui-design` (kết hợp `web-and-code-delivery` hoặc `wp-lightweight-ui-standards`).
  - Active Pack (nextjs-fullstack): `cloudflare-edge-ops`, `db-drizzle-realtime`, `storage-r2-presigned`, `ts-nextjs-fullstack`.

## 4. Ranh giới An toàn, Git & State
- **Bảo mật & Sao lưu:** Không ghi cứng API key/token/mật khẩu; không sửa file test gốc/protocol. Backup hoặc xin commit sạch trước khi sửa hàng loạt.
- **Kỷ luật Git & Audit Trail:** Repo nhóm là **READ-ONLY**; ở mọi tier/connector, AI **CẤM tự chạy `git add`, `git commit`, `git push`, `reset --hard`, `clean`, `stash`** (người dùng tự chạy `push.bat`). Mọi commit tuân thủ `User-Request:`, `Approved-Plan:`, `User-Approval:`.
- **Loop Breaker & Ledger Discipline:** Verify/test fail `3` lần liên tiếp cùng một lỗi → DỪNG, liệt kê giả thuyết đã thử và hỏi người dùng hoặc quay lại Gate 1. Lặp lỗi 2 lần → đề xuất thêm 1 dòng rule. Chỉ cập nhật `TASKS.md`/ledger ở cột mốc code hoặc chốt quyết định (**CẤM** sửa khi Q&A, audit hoặc probe).
- **Gate 4 (Convergence):** Dùng `verify_project.py` (hoặc `~/.claude/skills/web-and-code-delivery/scripts/verify_project.py`), test suite, hoặc check theo Stack Pack đang nạp; nếu thiếu `php`, trình duyệt hoặc egress, báo `verify: SKIPPED (<reason>)` + `[UNVERIFIED]`, tuyệt đối không báo pass.
- **4-Ledger Cap & English Naming:** Chỉ ghi state vào `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md` hoặc `_archive/`. Tên file/thư mục mới dùng **Tiếng Anh** `kebab-case` ASCII (trừ 4 ledger `UPPER_SNAKE_CASE`).
