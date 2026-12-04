# Bảng cuộn ngang liên tục, hôm nay ở cột đầu

Bảng không xem theo tuần ISO. Bảng là một dải cột ngày **cuộn ngang liên tục**, tải dần cả về trước lẫn về sau; mở màn thì **hôm nay là cột đầu tiên**.

**Header** theo kiểu Hôm nay: `‹ Hôm nay ›`.
- `‹ ›` cuộn một ngày.
- Nhãn là ngày của cột đầu tiên đang hiện.
- Bấm nhãn thì chọn một ngày và đưa ngày đó lên cột đầu.
- Có "Quay lại hôm nay".
- Rời màn rồi quay lại thì hôm nay lại là cột đầu.

**Kéo thả:** kéo một việc tới mép trái hay mép phải thì Bảng tự cuộn, nên kéo được sang tuần khác.

**Mỗi cột** giống phần ngày của Hôm nay: thứ và ngày, thanh tiến độ, `+ Thêm việc` kèm `Kế hoạch / Thực tế`, nhóm chưa xong, nhóm đã xong (mờ). Cột hôm nay là đúng danh sách hôm nay, kể cả việc hiện ké, và mỗi việc chỉ có một dòng trên Bảng.

Chọn vậy vì người dùng lập kế hoạch nhìn từ hôm nay về phía trước, và cần kéo việc qua ranh giới tuần mà không phải đổi trang.

## Các phương án đã cân nhắc

- **7 cột cố định cho một tuần ISO, có `‹ tuần ›`:** bị loại, dù khớp với tab Mục tiêu và Weekly Settle. Hôm nay có thể nằm ở cột cuối, và kéo sang tuần sau phải qua icon lịch.
- **Cột hôm nay chỉ có việc có ngày dự định hôm nay, không hiện ké:** bị loại, vì tổng và thanh tiến độ của cột sẽ khác màn Hôm nay.

## Hệ quả

- Kiểu xem theo tuần ISO nằm ở màn Lịch (5 ngày, Tuần), không nằm ở Bảng.
- Một việc dở hiện ké ở cột hôm nay thì không hiện ở cột ngày dự định cũ của nó. Đây là khác biệt so với màn Hôm nay khi xem ngày đã qua, nơi việc dở vẫn hiện ở ngày của nó.
- Bảng cần tải dần theo cột. Hiệu năng cuộn đo theo PERF như các danh sách dài khác.

Chốt 04/12/2026 (nguồn: issue #16, Q1, Q2, Q5, Q17).
