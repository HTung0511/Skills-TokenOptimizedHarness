# PROJECT RULE — AI_WorkSpace

## 1. Thông tin & Kiến trúc
- **Tên dự án:** `AI_WorkSpace` (Token-Optimized Multi-Agent Harness)
- **Tech Stack:** Markdown Rules/Skills, PowerShell (`sync.ps1`), Python 3 (`verify_project.py` — stdlib only)
- **Thư mục trọng tâm:** `AGENTS.md`, `.agents/skills/`, `.agents/rules/`, `templates/` (`.claude/skills/` là bản mirror tự động, không sửa tay)

## 2. Quy tắc bắt buộc
- **Giới hạn độ dài:** Giữ `AGENTS.md` `<= 45` dòng và mọi `SKILL.md` `< 35` dòng (cô đọng, dạng bullet).
- **Đặt tên tiếng Anh:** Mọi file/thư mục mới dùng `kebab-case` ASCII (ledger gốc dùng `UPPER_SNAKE_CASE`).
- **Kiểm chứng sau khi sửa:** Chạy `.\sync.ps1` và `python .agents/skills/web-and-code-delivery/scripts/verify_project.py` (exit code `0`) trước khi báo hoàn thành.
- **Cấm tự động Git & Tiện ích thủ công:** Tuyệt đối KHÔNG tự chạy `git add`, `git commit`, hoặc `git push` nếu chưa có lệnh rõ ràng từ người dùng. `push.ps1` và `push.bat` là tiện ích chạy tay do người dùng tự kích hoạt.
- **Mandatory Commit Trailers:** Mọi commit do AI hỗ trợ bắt buộc có `User-Request:`, `Approved-Plan:`, và `User-Approval:` trong commit body.
