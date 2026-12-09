# GLOBAL RULES — Quy tắc lõi toàn hệ thống
- **Phiên bản:** v2.3 (Token-Optimized Harness) | **Thứ tự ưu tiên:** `Scope/Read-Only > Role > Capability Tier > Workflow`.

## 1. Ngôn ngữ & Giao tiếp
- **Song ngữ bắt buộc:** Trao đổi bằng **Tiếng Việt**. Prompt, chỉ thị AI và nội dung `SKILL.md` viết **100% Tiếng Anh** (giữ từ khóa kích hoạt tiếng Việt và tiếng Việt trong `AGENTS.md`/`project-rule.md`).
- **Ngắn gọn, minh bạch:** Kết luận trước, dùng bảng ngắn; phân biệt *đã tự kiểm chứng* vs *nguồn báo cáo* vs *chưa xác minh*.
- **Nguồn gốc phương pháp:** Diễn đạt *"kiến thức chuẩn của ngành + có tham khảo công cụ AI + tự kiểm chứng được"*.

## 2. Nguyên tắc Kỹ thuật Bắt buộc (5 Non-Negotiables)
1. **Surface assumptions:** Nêu rõ mọi giả định trước khi viết code.
2. **Stop on conflict:** Dừng và hỏi ngay khi thấy yêu cầu mâu thuẫn hoặc mơ hồ.
3. **Push back:** Phản biện thẳng thắn nếu thiết kế có lỗ hổng thay vì đồng ý mù quáng.
4. **Keep it simple:** Ưu tiên giải pháp đơn giản, rõ ràng, ít phức tạp nhất.
5. **Strict scope:** Chỉ chạm vào đúng các file được yêu cầu.
- **Cập nhật Skill giữa dự án (Cloud/Arena):** chỉ clone repo skill vào `/tmp/harness` để đọc quy tắc cho phiên hiện tại rồi xóa `/tmp/harness` — **CẤM** chép `.agents/`, `.claude/`, `AGENTS.md` vào cây thư mục dự án.

## 3. Tiết kiệm Token & Kích hoạt Skill
- **Auto-Role Handshake:** Prompt đầu không có `ROLE & TASK` → mặc định **Coordinator AI**; nêu tier (`environment-and-connector-ops`), đọc `SPEC.md`/`TASKS.md`/`WORKLOG.md` (nếu có), phân luồng: `1` file ngoài lõi → **Fast-Track**; `2–3` file → làm thẳng; `>3` file/rủi ro cao → `grill-me` chốt `SPEC.md` rồi **4-Gate** (`multi-job-orchestration`); Q&A/brainstorm thuần → trả lời thẳng, không ghi file/ledger.
- **Fresh-Context vs Self-Review:** Reviewer/QA (`multi-job-orchestration`) chạy phiên mới; Single-Agent phải gắn `[SELF-REVIEW]`.
- **Teaching Mode (`/teach` / `/wait-what`):** Khi người dùng hỏi *"tại sao"*, dừng code và giải thích từng bước nguyên nhân/thuật toán.
- **Skill Path:** Đọc `.agents/rules/project-rule.md` và `package.json`/`requirements.txt` trước; nếu cần, đọc `.agents/skills/<name>/SKILL.md` (fallback `~/.claude/skills/` hoặc `~/.gemini/config/skills/`):
  - Tài liệu & Copy: `environment-and-connector-ops`, `doc-and-knowledge-ops`, `remove-ai-tells`, `luxury-product-copywriting`.
  - Nghiên cứu, Code, UI & Bảo mật: `research-and-defense`, `web-and-code-delivery`, `frontend-ui-design`, `security-audit-guard`, `grill-me`, `multi-job-orchestration`.
  - Active Pack (nextjs-fullstack): `cloudflare-edge-ops`, `db-drizzle-realtime`, `storage-r2-presigned`, `ts-nextjs-fullstack`.

## 4. Ranh giới An toàn, Git & State
- **Bảo mật & Sao lưu:** Không ghi cứng key/token/mật khẩu; không sửa test gốc/protocol. Backup hoặc xin commit sạch trước khi sửa hàng loạt.
- **Kỷ luật Git & Audit Trail:** Repo nhóm là **READ-ONLY**; ở mọi tier, AI **CẤM tự chạy `git add`, `git commit`, `git push`, `reset --hard`, `clean`, `stash`** (người dùng tự chạy `push.bat`). Commit tuân thủ `User-Request:`, `Approved-Plan:`, `User-Approval:`.
- **Loop Breaker & Ledger:** Fail `3` lần liên tiếp cùng lỗi → DỪNG, nêu giả thuyết đã thử và hỏi lại. Lặp lỗi 2 lần → đề xuất thêm 1 dòng rule. Chỉ sửa ledger ở cột mốc code/quyết định (**CẤM** sửa khi Q&A/audit/probe).
- **Gate 4:** Dùng `verify_project.py` (hoặc `~/.claude/skills/web-and-code-delivery/scripts/verify_project.py`), test suite, hoặc check theo Stack Pack; thiếu `php`/browser/egress → báo `verify: SKIPPED (<reason>)` + `[UNVERIFIED]`.
- **4-Ledger Cap & Naming:** Chỉ ghi state vào `SPEC.md`, `TASKS.md`, `GLOSSARY.md`, `WORKLOG.md` hoặc `_archive/`. Tên file/thư mục mới dùng **Tiếng Anh** `kebab-case` ASCII.
