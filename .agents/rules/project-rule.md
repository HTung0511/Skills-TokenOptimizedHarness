# PROJECT RULE — Cấu hình riêng cho dự án
*(Đặt file này tại `<thư-mục-dự-án>/.agents/rules/project-rule.md`)*

## 1. Thông tin & Kiến trúc dự án
- **Tên dự án:** [Điền tên dự án / môn học]
- **Tech Stack:** [Ví dụ: React + Tailwind / Python FastAPI / Static HTML-JS]
- **Thư mục trọng tâm:** `src/` (code chính), `data/` (dữ liệu nguồn - READ ONLY), `docs/` (báo cáo & slide).

## 2. Quy tắc hành động cụ thể cho dự án này
- **Bảo vệ dữ liệu & Cấu hình:** Không sửa hoặc commit file `.env`, không thao tác trực tiếp trên database thật (Production).
- **Lệnh kiểm chứng bắt buộc:**
  - Chạy kiểm tra lỗi cú pháp/build: `[Ví dụ: npm run build / pytest]`
  - Chỉ báo "Hoàn thành" sau khi lệnh trên trả về exit code `0`.
- **Phạm vi được phép tự chạy:** Được phép tự đọc file, chạy `git status`, `git diff` và chạy test nội bộ. Phải dừng xin duyệt `"OK"` trước khi cài thêm thư viện mới hoặc sửa cấu trúc thư mục gốc.

## 3. Accountability & Commit Audit Trail
- **Anti-Rubber-Stamping:** Với thay đổi ảnh hưởng >2 file, thao tác xóa file/code, hoặc chỉnh sửa logic cốt lõi, yêu cầu người dùng xác nhận rõ hành động (vd: `APPROVE: [action]`) thay vì chỉ trả lời `"OK"`.
- **Mandatory Commit Trailers:** Mọi commit có AI hỗ trợ bắt buộc phải có các trailer sau trong phần body của commit message:
  - `User-Request: <tóm tắt yêu cầu gốc>`
  - `Approved-Plan: <kế hoạch/phạm vi đã duyệt>`
  - `User-Approval: <xác nhận của người dùng>`