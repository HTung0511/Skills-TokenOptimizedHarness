# PROJECT RULE — Cấu hình riêng cho dự án
*(Đặt tại `<thư-mục-dự-án>/.agents/rules/project-rule.md`)*

## 1. Thông tin & Kiến trúc
- **Tên dự án:** `[Điền tên dự án / môn học]`
- **Tech Stack:** `[Ví dụ: React + Tailwind / Python FastAPI / WordPress]`
- **Thư mục trọng tâm:** `src/` (code chính), `data/` (nguồn - READ ONLY), `docs/` (báo cáo).

## 2. Kiểm chứng & Quy tắc hành động
- **File-Scoped Check (Worker được tự chạy):** `[Ví dụ: php -l <file> / eslint <file> / python -m py_compile <file>]`
- **Global Check (Coordinator chạy ở Gate 4):** Chạy `python .agents/skills/web-and-code-delivery/scripts/verify_project.py` (fallback: `"$env:USERPROFILE\.claude\skills\web-and-code-delivery\scripts\verify_project.py"`, thêm `--scope` nếu cần) + build/test — chỉ báo "Hoàn thành" khi exit code `0`. AI **CẤM tự chạy `git add`, `git commit`, `git push`**.
- **Link, Don't Duplicate & English Naming:** Kiểm tra `README.md`, `SPEC.md`, `GLOSSARY.md`, `TASKS.md`, `WORKLOG.md` trước khi tạo file mới; tên file/thư mục dùng `kebab-case` tiếng Anh (`UPPER_SNAKE_CASE` cho 4 ledger).
- **Bảo vệ & Phạm vi:** Không sửa `.env`/Production DB; dừng xin duyệt `"OK"` trước khi cài thư viện mới hoặc sửa cấu trúc gốc.
- **Cập nhật Skill giữa dự án (Cloud/Arena):** chỉ clone repo skill vào `/tmp/harness` để đọc quy tắc cho phiên hiện tại rồi xóa `/tmp/harness` — **CẤM** chép `.agents/`, `.claude/`, `AGENTS.md` vào cây thư mục dự án.

## 3. Audit Trail & Chuẩn bàn giao
- **Anti-Rubber-Stamping:** Thay đổi `> 3` file, xóa file hoặc sửa logic cốt lõi cần `APPROVE: [action]`.
- **Mandatory Commit Trailers:** `User-Request:`, `Approved-Plan:`, `User-Approval:`.
- **Spec & Glossary:** Dự án mới chưa rõ → phỏng vấn `/grill-me` và chốt `SPEC.md` & `GLOSSARY.md` (kèm 1–2 ví dụ input/output mẫu); sau sửa cốt lõi, giải thích 3–5 gạch đầu dòng.
