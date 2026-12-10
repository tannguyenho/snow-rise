# Agent ghi thẳng không cần duyệt; xem lại và hoàn tác bằng khối Đã thay đổi lưu trong DB

Agent ghi thẳng mọi thứ người dùng làm được trên giao diện: tạo, sửa, dời, xếp giờ, xong và mở lại việc, xoá vào thùng rác, đổi ngăn, Keep / Let go, tạo và gắn mục tiêu, hoàn thành và mở lại mục tiêu. Không có thẻ duyệt. Mỗi lượt có ghi dữ liệu kết thúc bằng khối **Đã thay đổi** trong cuộc trò chuyện: mỗi việc một dòng, mỗi dòng có Hoàn tác, cả khối có **Hoàn tác cả lượt**. Khối lưu trong DB cùng cuộc trò chuyện, nên thoát app vẫn hoàn tác được; một dòng hoàn tác được cho tới khi việc đó bị đổi tiếp. Người dùng muốn agent không cái gì cũng phải duyệt, chỉ cần đủ khả năng xem lại và sửa.

Ba giới hạn cứng, tool từ chối dù người dùng có yêu cầu: không xoá vĩnh viễn (xoá chỉ vào thùng rác), không xoá channel, không đổi Cài đặt hay kết nối Google, trừ lịch chạy và ghi nhớ của chính agent.

## Các phương án đã cân nhắc

- **Thẻ duyệt cho mọi thay đổi lớn, agent chỉ đề xuất** (ADR-0002, #6): bị loại vì mỗi yêu cầu nhỏ cũng thành một cú bấm duyệt, và lượt theo lịch chạy lúc người dùng vắng mặt không có ai duyệt.
- **Dùng luật Hoàn tác chung** (trong bộ nhớ, tối đa 20 thao tác, mất khi thoát app): bị loại vì không đủ để xem lại những gì agent làm lúc người dùng vắng mặt.
- **Khoá việc agent vừa ghi tới hết lượt:** bị loại. Ghi sau thì thắng: giao diện cập nhật ngay theo agent; trường người dùng đang gõ dở thì giữ chữ của họ, họ lưu thì đè lại.

## Hệ quả

- Thay đổi của agent không nằm trong Ctrl+Z. Hoàn tác cả lượt bỏ qua dòng nào việc đã bị đổi sau đó và báo số dòng bỏ qua. Xoá cuộc trò chuyện thì mất khối, những thay đổi đó không còn hoàn tác được.
- Nhật ký hoạt động ghi tác nhân agent. Thay đổi lịch chạy và ghi nhớ của agent cũng vào khối Đã thay đổi.
- Agent hỏi lại người dùng bằng một tool hỏi: câu hỏi kèm 2–4 lựa chọn hiện thành nút, lượt dừng ở đó. Đây là chỗ "duyệt" duy nhất, chỉ có khi agent tự thấy cần.
- Agent hoàn thành và mở lại mục tiêu khi người dùng yêu cầu hoặc đã dặn (lời nhắn của lịch chạy, ghi nhớ); app không chặn thêm. Thay quyết định "agent chỉ làm khi người dùng yêu cầu" của #14.
- Giới hạn cứng nằm ở tool, không ở harness, để lệnh chèn trong nội dung việc hay trang web không vượt qua được.

Chốt 05/12/2026 (nguồn: issue #18, Q5, Q12, Q13, Q22, Q36, Q37, Q42, Q43). Thay phần "agent chỉ đề xuất, người dùng duyệt" của [ADR-0002](0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md) và một dòng hệ quả của [ADR-0004](0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md).

Ghi chú 10/12/2026: ba giới hạn cứng nay là không có tool, không phải tool có mà từ chối; tiến trình chính chỉ nhận lệnh có trong hợp đồng ([ADR-0034](0034-gioi-han-cung-cua-agent-la-khong-co-tool.md), #24). Lịch chạy không còn do agent ghi thẳng: agent đề xuất, người dùng bấm thì app mới tạo hay sửa; tắt, bật, xoá vẫn ghi thẳng ([ADR-0035](0035-lich-chay-chi-tao-khi-nguoi-dung-bam.md)).
