---
name: grill-me
description: Phỏng vấn người dùng từng câu một về một quyết định, kế hoạch, hay ý tưởng, và ghi ngay từng câu trả lời vào một file để không bị mất gì. Dùng khi người dùng nói "grill me", "phỏng vấn mình", "hỏi mình từng câu", hoặc nhờ làm rõ một quyết định lớn trước khi bắt tay vào làm. Không dùng cho trò chuyện hay động não thông thường.
---

# Grill me (phỏng vấn từng câu một)

Phỏng vấn người dùng về chủ đề họ đưa ra, mỗi lần một câu, cho tới khi hai bên hiểu rõ vấn đề. Mục tiêu thật sự là đưa
những gì đang nằm trong đầu họ ra một file markdown gọn gàng, để không có gì bị mất khi cuộc trò chuyện kéo dài.

Trả lời bằng tiếng Việt, xưng "mình" và gọi người dùng là "bạn", trừ khi họ muốn cách khác.

## Trước câu hỏi đầu tiên

1. Đọc CLAUDE.md (nếu có) và những file liên quan tới chủ đề trong thư mục, để không hỏi lại những gì đã biết.
2. Tạo file ghi chép tại `phong-van/YYYY-MM-DD-chu-de.md` (lấy ngày hôm nay từ máy; tạo thư mục `phong-van/` nếu chưa
   có). Không bao giờ ghi đè file cũ: nếu trùng tên thì thêm giờ vào tên file.
3. Ghi phần đầu file: chủ đề, ngày, mục tiêu của buổi phỏng vấn, và mục "Việc còn bỏ ngỏ" để trống.
4. Báo cho người dùng biết file nằm ở đâu (chỉ một dòng), rồi hỏi câu 1.

## Sau mỗi câu trả lời (bắt buộc)

Trước khi hỏi câu tiếp theo:
- Ghi câu trả lời vào file: câu hỏi, những gì người dùng đã chốt (giữ nguyên lời họ khi cách nói quan trọng), và những
  việc họ chưa trả lời được kèm người có thể trả lời.
- Nếu câu trả lời mới làm thay đổi một câu trả lời cũ, cập nhật phần tóm tắt, giữ lại câu cũ và ghi chú là đã được thay
  bằng câu mới.
- Nếu không ghi được file, nói rõ cho người dùng biết và đừng hỏi tiếp như thể đã lưu.

Mỗi lần chỉ ghi một câu trả lời. Mọi thứ được giữ trong file, không dựa vào trí nhớ của cuộc trò chuyện.

## Cách hỏi

- Mỗi lần **một câu hỏi**. Với câu hỏi cần quyết định, đưa kèm **một câu trả lời đề xuất** (ghi rõ đó là đề xuất) để
  người dùng chỉ cần đồng ý hoặc sửa. Với thông tin về bản thân hay công việc của họ, hỏi trung lập, không tự bịa.
- Hỏi theo thứ tự hợp lý: chốt những quyết định nền trước, rồi mới tới những quyết định phụ thuộc vào chúng.
- Câu nào đọc file trong thư mục là tìm được câu trả lời thì tự đọc, đừng hỏi.
- Người dùng chưa trả lời được thì ghi vào "Việc còn bỏ ngỏ" kèm người có thể trả lời, rồi hỏi tiếp, đừng dừng lại.
- Hỏi cho tới khi người dùng nói đủ, muốn dừng, hoặc mọi nhánh quan trọng đã rõ. Gần cuối, hỏi thêm: "Còn điều gì mình
  chưa hỏi tới không?"

## Cấu trúc file

```
# {Chủ đề}: ghi chép phỏng vấn
Ngày: {ngày} · Mục tiêu: {một dòng}
Trạng thái: đang làm / tạm dừng / xong

## Tóm tắt các quyết định
(cập nhật dần sau mỗi câu)

## Các câu hỏi
### Câu 1 · {chủ đề}
- Hỏi: {câu hỏi}
- Đã chốt: {những gì người dùng xác nhận}
- Đề xuất, chưa chốt: {gợi ý đã đưa ra, ghi rõ là đề xuất}
- Còn bỏ ngỏ: {việc chưa rõ -> ai trả lời}

## Việc còn bỏ ngỏ
- {việc} -> {ai trả lời}
```

## Khi kết thúc hoặc tạm dừng

- Đọc lại file, đánh dấu chỗ nào mâu thuẫn hay còn thiếu; đừng tự quyết thay người dùng.
- Cập nhật trạng thái và chỗ sẽ tiếp tục lần sau.
- Tóm tắt ngắn: đường dẫn tới file, các quyết định chính, việc còn bỏ ngỏ, và bước tiếp theo nên làm. Đừng tự bắt tay
  vào bước tiếp theo nếu người dùng chưa đồng ý.

## Giới hạn

- Chỉ ghi vào file phỏng vấn. Không gửi tin nhắn, không đăng gì, không thay đổi hệ thống bên ngoài.
- Không hỏi và không lưu mật khẩu hay key.

---
Phiên bản tiếng Việt của skill grill-me (mã nguồn mở, giấy phép MIT, xem file LICENSE), do Nhật Anh AI chuyển ngữ và rút
gọn cho người không biết code.
