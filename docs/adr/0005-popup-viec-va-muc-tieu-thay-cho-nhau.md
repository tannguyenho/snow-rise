# Popup việc và mục tiêu thay chỗ nhau, quay lại bằng nút lùi

Bấm một việc trong popup chi tiết mục tiêu thì popup Chi tiết việc **thay chỗ** popup mục tiêu, không chồng lên trên. Chiều ngược lại cũng vậy: bấm dòng mục tiêu trong Chi tiết việc thì popup mục tiêu thay chỗ. Muốn quay lại thì dùng **nút lùi của chuột** hoặc **Alt+←**. Trên giao diện không có nút quay lại, nên Chi tiết việc giữ nguyên bố cục. Quyết định này thay quy tắc "popup chồng lên nhau" của PRD 5.2 cho cặp việc ↔ mục tiêu.

## Các phương án đã cân nhắc

- **Chồng popup** (PRD 5.2 cũ): bị loại. Đi qua lại giữa việc và mục tiêu sẽ chồng nhiều lớp, và người dùng phải đóng từng lớp.
- **Nút "‹ quay lại" trong header:** bị loại. Nó làm Chi tiết việc khác đi tuỳ chỗ mở, trong khi người dùng đã quen dùng nút lùi trên chuột.

## Hệ quả

- App giữ một chuỗi các popup đã đi qua, chỉ trong bộ nhớ: không lưu xuống DB, không ghi vào nhật ký hoạt động. Nhật ký chỉ ghi thay đổi dữ liệu.
- Nút lùi ở popup đầu tiên thì đóng popup. Esc đóng hẳn cả chuỗi.
- Popup Thêm việc và Quản lý channel vẫn chồng lên trên. Esc lúc đó chỉ đóng popup trên cùng.
- Nhóm sau mà có popup dẫn sang popup khác thì theo cùng quy tắc này.

Chốt 03/12/2026 (nguồn: issue #14).

Ghi chú 04/12/2026: popup Quản lý channel đã bỏ; quản lý channel nằm ở Cài đặt › Channel (#15, ADR-0016). Chỉ còn popup Thêm việc chồng lên trên.
