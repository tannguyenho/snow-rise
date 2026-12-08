# Thứ tự kéo thả lưu bằng khoá phân số, không đánh số lại

Mọi cột thứ tự (`sort_key`: việc trong ngày, việc trong mục tiêu, channel, mục tiêu, subtask) là một chuỗi khoá phân số (fractional index), vd. `a0`, `a0V`, `a1`. Danh sách sắp theo khoá. Thả một dòng vào giữa hai dòng thì sinh một khoá nằm giữa hai khoá đó và chỉ ghi đúng dòng được kéo.

Lý do: dùng số nguyên 1, 2, 3 thì mỗi lần kéo phải đánh số lại phần còn lại của danh sách, kéo theo ba hệ quả:
- nhiều `updated_at` đổi cùng lúc;
- Hoàn tác báo nhầm là dòng đã bị đổi ([ADR app 0009](0009-hoan-tac-o-rust.md));
- nhật ký hoạt động và khối Đã thay đổi bị nhiễu.

Sau 1.0, khi đồng bộ, hai máy cùng kéo cũng không đè nhau cả danh sách ([ADR-0001](../../../docs/adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md)).

## Các phương án đã cân nhắc

- **Số nguyên, đánh số lại khi kéo:** bị loại vì ba lý do trên.
- **Số thực, lấy trung bình hai dòng kề:** bị loại. Sau khoảng 50 lần chèn vào cùng một khe thì hết độ chính xác, phải đánh số lại.

## Hệ quả

- Hàm sinh khoá khoảng 60 dòng trong `core`, viết theo thuật toán chuẩn, có test cho các trường hợp: đầu danh sách, cuối danh sách, chèn liên tiếp vào một khe.
- Khoá dài dần khi chèn nhiều lần vào cùng một chỗ. Không cần dọn ở 1.0.

Chốt 08/12/2026 (nguồn: issue #84, vòng 3 Q28).
