# Lưu trữ có màn riêng; thanh bên chỉ hiện bản gọn của các màn khác

Trước #13, PRD mục 5.1 ghi Drift không có màn riêng: nó chỉ là tab Lưu trữ ở thanh bên. Khi Drift có sáu ngăn và bộ lọc, một tab hẹp không còn đủ chỗ để xếp việc cho cả tuần. Vì vậy Lưu trữ thành một màn trên thanh điều hướng trái, đứng sau Tập trung, mở bằng Ctrl+5.

Đi cùng là một nguyên tắc chung cho mọi màn: **thanh bên của một màn hiện bản gọn của các màn khác để nối các màn với nhau, không bao giờ lặp lại màn đang mở**. Người dùng kéo việc từ vùng chính vào tab, hoặc từ tab vào vùng chính.

- Màn Lưu trữ có tab Hôm nay và tab Lịch, mỗi tab hiện một ngày, có nút ‹ › và ô chọn ngày. Thả việc vào đó thì việc được xếp ngày hoặc có timebox, không phải rời màn.
- Hôm nay, Bảng và Lịch giữ tab Lưu trữ dạng gọn. Tab này là cùng một bộ phận với màn Lưu trữ: thu gọn ngăn và bộ lọc dùng chung.

## Các phương án đã cân nhắc

- **Chỉ có tab Lưu trữ ở thanh bên** (PRD cũ): bị loại. Sáu ngăn và bộ lọc không vừa một tab hẹp, và lúc xếp việc thì không thấy được ngày sẽ nhận việc.
- **Có màn riêng nhưng bỏ tab Lưu trữ ở các màn khác:** bị loại. Người dùng lập kế hoạch cả tuần, nên cần kéo việc từ Drift thẳng vào cột của Bảng.
- **Ô tìm riêng trong màn Lưu trữ:** bị loại. Ctrl+F mở tab Tìm kiếm ở thanh bên, như ở mọi màn khác.

## Hệ quả

- Thanh điều hướng trái xếp Hôm nay, Bảng, Lịch, Tập trung, Lưu trữ. Ctrl+1 tới Ctrl+4 giữ nguyên, chỉ thêm Ctrl+5.
- Bảng tab thanh bên của từng màn nằm ở PRD mục 5.1. Màn mới phải khai báo bộ tab theo nguyên tắc này. Ngoại lệ có chủ đích phải ghi rõ lý do.
- Hôm nay có thành tab ở thanh bên của Bảng và Lịch hay không: #15, #16 quyết.

Chốt 03/12/2026 (nguồn: issue #13).

Ghi chú 04/12/2026: #15 chốt Bảng và Lịch không có tab Hôm nay; màn Lưu trữ giữ tab Hôm nay, và khi xem hôm nay thì tab hiện đúng danh sách hôm nay, kể cả việc hiện ké ([ADR-0015](0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)).
