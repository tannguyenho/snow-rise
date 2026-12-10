# Tiến trình MCP nối tiến trình chính qua named pipe, xác thực bằng ACL và token theo lượt

Tiến trình `--mcp` ([ADR app 0002](0002-mcp-local-la-chinh-binary-co-co-mcp.md)) chuyển lời gọi tool sang tiến trình chính qua một named pipe của Windows. Tên pipe gắn với SID của user, ví dụ `\\.\pipe\snow-rise-mcp-<SID>`, và ACL của pipe chỉ cho user Windows hiện tại mở. App không mở cổng TCP nào, kể cả cổng loopback (SAFE-05).

Mỗi lượt, app sinh một token ngẫu nhiên gắn với cuộc trò chuyện và số thứ tự của lượt. Cấu hình MCP được truyền bằng chuỗi JSON trong tham số `--mcp-config`, không ghi ra file, và token nằm trong `args` của lệnh MCP. Mỗi lệnh đi qua pipe mang token. Tiến trình chính từ chối lệnh khi:

- token sai;
- token thuộc lượt đã kết thúc;
- lượt đang chờ người dùng trả lời câu hỏi lại.

Token cũng cho tiến trình chính biết lệnh thuộc cuộc và lượt nào, để ghi vào bảng `agent_change`.

## Các phương án đã cân nhắc

- **Cổng TCP trên loopback:** bị loại. Mọi tiến trình trên máy đều thử kết nối được, nên cần thêm một lớp chặn, và TC-SRS-22 phải chấp nhận có một cổng lắng nghe.
- **Ghi cấu hình MCP ra file:** bị loại. Token sẽ nằm trên đĩa, và người khác chạy lại `claude` với file cũ được.

## Hệ quả

- Trong lúc lượt đang chạy, một tiến trình khác của cùng user đọc được dòng lệnh, nên lấy được token. App không phòng được việc này, vì tiến trình cùng user vốn đã đọc được file DB (SAFE-03). Token chặn được việc dùng lại ngoài lượt (TC-SRS-22 bước 3) và việc gọi khi không có lượt nào đang chạy.
- Tiến trình chính không chạy (đã thoát hẳn) thì mọi tool trả lỗi và không có gì được ghi.

Chốt 10/12/2026 (nguồn: issue #24, vòng 2 Q1, Q2, Q11).
