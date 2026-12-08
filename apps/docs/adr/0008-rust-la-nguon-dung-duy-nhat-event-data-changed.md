# Rust là nguồn đúng duy nhất; mỗi lần ghi phát event `data-changed`, các cửa sổ đọc lại

Nhiều nơi cùng ghi dữ liệu: cửa sổ chính, widget, Thêm việc nhanh, agent qua MCP, đồng bộ Google, job nền. Dữ liệu chỉ có một bản đúng, nằm trong DB và do tiến trình chính giữ (CLD-07). Frontend không giữ bản dữ liệu nào tự sửa được.

- Mỗi transaction ghi xong phát một event `data-changed` tới mọi cửa sổ, mang **danh sách loại thực thể** bị đổi (vd. `["task", "goal"]`), không mang ID.
- Mọi cửa sổ lấy dữ liệu qua TanStack Query. Nhận event thì làm mới các truy vấn của những loại đó.
- Giao diện không cập nhật trước khi Rust trả kết quả (không có optimistic update): thao tác chờ Rust ghi xong rồi đọc lại. Riêng kéo thả thì giao diện giữ vị trí vừa thả cho tới khi Rust trả lời, để không bị giật.

Lý do:
- Đọc lại từ SQLite trên máy chỉ mất vài ms, nên làm mới theo loại là đủ.
- Một lần ghi kèm fsync và đọc lại khoảng 10–20 ms, dưới ngưỡng 100 ms của PERF-03.
- "Ghi sau thì thắng" ([ADR-0025](../../../docs/adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)) tự đúng, vì mọi cửa sổ luôn đọc lại từ DB.

## Các phương án đã cân nhắc

- **Event mang ID từng dòng bị đổi:** bị loại. Code phức tạp hơn mà không có lợi gì đo được.
- **Store dữ liệu tự viết (Zustand) ở mỗi cửa sổ:** bị loại. Phải tự viết phần cache và làm mới, mỗi màn một kiểu.
- **Optimistic update:** bị loại. Phải viết thêm đường quay lại khi Rust báo lỗi, một loại bug khó thấy. Nếu đo PERF-03 không đạt ở một thao tác cụ thể thì xét riêng thao tác đó.

## Hệ quả

- Trường người dùng đang gõ dở thì giữ chữ của họ khi dữ liệu bên dưới bị đổi, như ADR-0025 đã mô tả.
- State chỉ thuộc giao diện (popup đang mở, ô đang gõ) dùng state cục bộ của React. Chỉ thêm thư viện store khi có hai chỗ thật sự cần.

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q15, Q17).
