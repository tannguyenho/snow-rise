# Một popup Thêm việc tối giản cho mọi điểm vào; lặp lại chỉ bật trong Chi tiết việc

Popup Thêm việc chỉ có ô tiêu đề và đúng năm chip: Ngày, Kế hoạch, Channel, Mục tiêu, Ưu tiên. Không có hạn chót, ghi chú, subtask, lặp lại hay menu ⋯. Mọi điểm vào đều mở cùng popup này: nút thêm ở các màn và tab, phím N, và **cửa sổ Thêm việc nhanh**. Chỉ giá trị mặc định đổi theo chỗ bấm. Popup Chi tiết việc cũng có một bố cục cố định ở mọi chỗ mở. Lặp lại chỉ bật được từ Chi tiết việc › ⋯ › Lặp lại….

Cửa sổ Thêm việc nhanh mở bằng phím tắt toàn cục (mặc định Ctrl+Alt+N, đổi được ở Cài đặt) hoặc từ menu khay, kể cả khi app thu nhỏ hay ẩn. Ngày mặc định là Drift, ngăn Nháp.

Chọn vậy vì thêm việc phải nhanh nhất có thể, và người dùng chỉ phải học một giao diện. Lặp lại ít khi dùng, nên đặt nó trong ⋯ của Chi tiết việc cũng không làm chậm ai.

## Các phương án đã cân nhắc

- **Ô ghi nhanh một dòng riêng** (PRD mục 6.5 cũ): bị loại. Có hai giao diện thêm việc thì phải học hai cách, và ô một dòng không chọn được ngày, channel hay mục tiêu.
- **Chip Lặp lại ngay trong popup Thêm việc** (Q15 lúc đầu): bị loại. Nó làm popup chậm hơn cho một tính năng ít dùng.
- **Ctrl+T làm phím toàn cục:** bị loại. Phím toàn cục chiếm phím đó ở mọi app, mà Ctrl+T là "mở tab mới" của Chrome, Edge và Explorer.
- **Tích hợp riêng cho chuột có nút gán được, ví dụ MX Master 4:** không cần. Người dùng gán một nút chuột cho Ctrl+Alt+N trong phần mềm của chuột (Logi Options+).

## Hệ quả

- Thêm trường vào popup Thêm việc hay tạo popup riêng cho một màn là đi ngược quyết định này. Trường mới thuộc về Chi tiết việc.
- Bật lặp luôn đi qua một việc đã tạo, nên lần đầu của series luôn là một việc có sẵn (ADR-0010).
- Cửa sổ, focus, đa màn hình và báo khi phím bị app khác chiếm thuộc #20.

Chốt 02–03/12/2026 (nguồn: issue #12, Q24, Q42, Q46, Q49).
