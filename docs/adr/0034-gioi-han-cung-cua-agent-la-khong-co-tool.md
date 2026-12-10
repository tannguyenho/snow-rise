# Giới hạn cứng của agent là không có tool; tiến trình chính chỉ nhận lệnh có trong hợp đồng

[ADR-0025](0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md) đặt ba giới hạn cứng mà "tool từ chối dù người dùng có yêu cầu": không xoá vĩnh viễn, không xoá channel, không đổi Cài đặt hay kết nối Google. Nay MCP local không có tool nào cho những việc đó: không có tool xoá vĩnh viễn, xoá channel, đổi Cài đặt (kể cả công tắc tắt mọi lịch chạy) hay kết nối và ngắt kết nối Google, và không tool nào có tham số kiểu `permanent`. Cũng như đã chốt ở FR-DL-28, không có tool xuất, nhập hay khôi phục.

Tiến trình chính chỉ nhận lệnh từ MCP khi tên lệnh nằm trong danh sách tool của hợp đồng ([ADR-0033](0033-hop-dong-mcp-local-tool-theo-viec-ghi-hang-loat.md)). Luật nghiệp vụ được kiểm lại ở tiến trình chính, cửa ghi duy nhất (CLD-07). Tiến trình MCP chỉ chuyển lệnh.

Lý do: tool không tồn tại thì lệnh chèn trong nội dung việc, sự kiện Google hay trang web không có gì để gọi. Kiểm ở tiến trình chính thì một client giả nói thẳng với tiến trình chính cũng không vượt qua được.

## Các phương án đã cân nhắc

- **Có tool mà tool từ chối** (ADR-0025): bị loại. Tool hay tham số đã có thì vẫn có ngày bị gọi nhầm, hay bị một bug mở khoá.
- **Kiểm giới hạn ở tiến trình MCP:** bị loại. Một client giả nói thẳng với tiến trình chính sẽ bỏ qua được bước kiểm đó.

## Hệ quả

- Người dùng nhờ agent làm một trong các việc trên thì agent bảo họ tự làm ở Cài đặt.
- FR-AG-27 và TC-AG-27 đổi từ "tool từ chối" thành "không có tool; client giả gửi lệnh ngoài danh sách thì tiến trình chính từ chối, dữ liệu không đổi".
- "Tool từ chối, dữ liệu không đổi" chỉ còn dùng cho luật nghiệp vụ, ví dụ instance không vào Drift, timebox chồng giờ bận.

Chốt 10/12/2026 (nguồn: issue #24, vòng 2 Q3). Thay phần "tool từ chối" của ADR-0025.
