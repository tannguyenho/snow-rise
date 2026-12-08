# SQLite qua `rusqlite` đóng gói sẵn, một kết nối, ghi bền với `synchronous=FULL`

App dùng `rusqlite` bật feature `bundled`, nên SQLite được biên dịch kèm app với một phiên bản cố định. Tiến trình chính giữ đúng một `Connection` sau `Mutex`. Mọi command khai `async` và chạy phần DB trong `spawn_blocking`. Không dùng `tauri-plugin-sql`, vì plugin này cho frontend chạy SQL, trái CLD-06.

Mỗi lần mở, kết nối đặt:

| PRAGMA | Giá trị | Lý do |
|---|---|---|
| `journal_mode` | `WAL` | Đọc không chặn ghi; ghi không làm hỏng DB khi mất điện |
| `synchronous` | `FULL` | SAFE-01: tắt máy đột ngột chỉ mất thao tác đang làm dở. Ở WAL, `NORMAL` có thể mất cả thao tác đã lưu xong gần nhất |
| `foreign_keys` | `ON` | SQLite mặc định tắt |
| `busy_timeout` | `5000` | Chờ thay vì lỗi ngay nếu file đang bị khoá |

Mọi bảng khai `STRICT`, nên SQLite từ chối giá trị sai kiểu thay vì lặng lẽ lưu.

## Các phương án đã cân nhắc

- **`sqlx`:** bị loại. App chỉ có một tiến trình ghi (CLD-07) và dữ liệu nhỏ, nên không cần pool hay async của `sqlx`. Kiểm SQL lúc biên dịch là điểm mạnh của nó, nhưng buộc phải có DB lúc build hoặc file `.sqlx` offline; test Tích hợp chạy SQLite thật đã bắt được lỗi SQL.
- **`synchronous=NORMAL`:** bị loại. Mỗi lần ghi nhanh hơn vài ms, nhưng trái SAFE-01. Với `FULL` thì ghi vẫn xa ngưỡng 100 ms của PERF-03.
- **Thêm kết nối đọc riêng:** để sau. Chỉ thêm nếu đo PERF-07 (agent đang chạy mà giao diện vẫn mượt) thấy không đạt.

## Hệ quả

- `bundled` bảo đảm `VACUUM INTO`, `STRICT`, hàm tự định nghĩa (tìm kiếm không dấu) chạy giống nhau trên mọi máy, kể cả macOS sau này.
- Command không `async` chạy trên luồng chính của Tauri, nên một truy vấn chậm làm đứng mọi cửa sổ. Vì vậy mọi command chạm DB đều phải `async`.

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q7, Q8; vòng 4 Q37).
