# Agent chỉ có MCP của Snow Rise và tool web, không chạy lệnh hay ghi file trên máy

Mỗi lượt, app chạy `claude -p` trong thư mục riêng của app, chỉ nạp MCP local của Snow Rise (`--mcp-config` kèm `--strict-mcp-config`), tắt Bash và các tool đọc, ghi, sửa file của Claude Code, giữ WebSearch và WebFetch. Skills của người dùng vẫn được nạp, và gõ `/` trong ô chat hiện danh sách skills đang nạp. App không ghi gì vào cấu hình Claude Code của người dùng. Lý do: đây là app lập kế hoạch, không có lý do để mô hình chạy lệnh hay sửa file trên máy người dùng, nhất là khi agent ghi thẳng dữ liệu không cần duyệt ([ADR-0025](0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)) và tự chạy theo lịch.

## Các phương án đã cân nhắc

- **Để nguyên môi trường Claude Code của người dùng** (Bash, file, mọi MCP của họ như Notion, Gmail): bị loại. Nội dung việc, sự kiện Google hay trang web có thể chứa lệnh chèn (prompt injection); với Bash, lệnh đó chạy được trên máy.
- **Tắt cả skills của người dùng:** bị loại. Skills chỉ là hướng dẫn, không thêm quyền, và người dùng muốn thấy chúng.

## Hệ quả

- MCP khác người dùng đã cài trong Claude Code không dùng được trong tab Agent.
- Danh sách tool bị tắt phải cập nhật khi Claude Code thêm tool hệ thống mới; test kiểm tham số app truyền vào `claude -p` (TEST-03).
- App dò Claude Code khi mở app, khi mở mục Agent trong Cài đặt và khi bấm "Kiểm tra lại": đã cài, đã đăng nhập, đủ phiên bản tối thiểu (bản cũ hơn coi như chưa cài, Cài đặt báo cần cập nhật).

Chốt 05/12/2026 (nguồn: issue #18, Q2, Q3, Q39).

Ghi chú 10/12/2026: WebFetch cũng bị tắt, agent chỉ giữ WebSearch, để lệnh chèn không mang được dữ liệu ra khỏi máy ([ADR-0036](0036-agent-khong-co-webfetch.md), #24).
