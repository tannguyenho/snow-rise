# MCP local là chính binary của app chạy với cờ `--mcp`

Claude Code khởi động MCP local của Snow Rise như một tiến trình con, theo file `--mcp-config` mà app sinh ra cho mỗi lượt ([ADR-0024](../../../docs/adr/0024-moi-truong-agent-chi-mcp-snow-rise.md)). Lệnh trong file đó là chính file chạy của app kèm cờ `--mcp`, đường dẫn lấy từ `current_exe()`. Không có binary MCP riêng.

`main.rs` kiểm cờ `--mcp` trước mọi thứ khác: trước khi dựng `tauri::Builder` và trước plugin `single-instance`. Có cờ thì tiến trình chỉ chạy phần MCP: nhận lời gọi tool qua stdio và chuyển sang tiến trình chính, không mở DB, không tạo cửa sổ. Kênh nối với tiến trình chính, cách xác thực và hợp đồng tool do #24 chốt.

Lý do: bản cài chỉ có một file chạy, không cần cấu hình sidecar. Updater thay app và MCP cùng một lúc, nên hai bên không bao giờ lệch phiên bản.

## Các phương án đã cân nhắc

- **Binary riêng `snow-rise-mcp.exe` đóng gói làm sidecar:** bị loại. File chạy nhỏ hơn, nhưng phải thêm cấu hình `externalBin` đặt tên theo target, và có thể lệch phiên bản với app nếu cập nhật hỏng giữa chừng.

## Hệ quả

- Kiểm cờ `--mcp` sau `single-instance` là bug: mỗi lần `claude` khởi động MCP, cửa sổ app sẽ bật lên và tiến trình MCP thoát ngay. Có test cho thứ tự này.
- Tiến trình MCP không bao giờ ghi DB, đúng CLD-07.

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q18).

Ghi chú 10/12/2026: kênh nối và xác thực chốt ở [ADR app 0012](0012-mcp-noi-tien-trinh-chinh-qua-named-pipe-token-theo-luot.md) (named pipe, token theo lượt); hợp đồng tool ở [ADR-0033](../../../docs/adr/0033-hop-dong-mcp-local-tool-theo-viec-ghi-hang-loat.md) và `docs/product/mcp-local.md` (#24).
