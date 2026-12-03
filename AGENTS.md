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
- **Single-Session Default:** Tác vụ chạm `<= 3` file mặc định chạy **1 phiên duy nhất** để tiết kiệm token; chỉ kích hoạt `multi-job-orchestration` khi người dùng yêu cầu rõ.
- **Đọc cấu hình trước:** Khi mở dự án mới, đọc `.agents/rules/project-rule.md` và `package.json`/`requirements.txt`; nếu chưa có rule, đề xuất tạo theo tech stack.
- **Chỉ gọi đúng Skill cần thiết:**
  - Nghiên cứu, đối chiếu số liệu, báo cáo, slide → `research-and-defense`.
  - Lập trình, sửa web, test, deploy → `web-and-code-delivery`.
  - Phỏng vấn làm rõ quyết định/kế hoạch từng câu → `grill-me`.
  - Điều phối dự án lớn (khi được yêu cầu) → `multi-job-orchestration`.

## 4. Ranh giới An toàn, Git & State
- **Bảo mật & Sao lưu:** Không ghi cứng API key/token/mật khẩu; không sửa file test gốc, protocol hay chạy `FINAL=True`. Backup/commit sạch trước khi sửa hàng loạt.
- **Kỷ luật Git & Audit Trail:** Repo nhóm là **READ-ONLY**; repo được ghi chỉ làm đúng nhánh, không force-push. Mọi commit tuân thủ `User-Request:`, `Approved-Plan:`, `User-Approval:` trong `project-rule.md`.
- **2nd-Reminder & `TASKS.md`:** Lặp lỗi 2 lần → đề xuất thêm 1 dòng rule (chờ duyệt). Cập nhật `TASKS.md` (theo `templates/TASKS.md`) sau mỗi cột mốc lớn hoặc trước khi chuyển phiên/công cụ AI.
