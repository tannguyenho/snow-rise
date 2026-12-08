# Lịch sử Hoàn tác nằm ở Rust, dùng chung cho mọi cửa sổ

Lịch sử Hoàn tác (SRS mục 2.2: trong bộ nhớ, tối đa 20 thao tác, mất khi thoát hẳn app) là một ngăn xếp duy nhất trong `core`. Nhờ vậy Ctrl+Z ở cửa sổ chính hoàn tác được việc vừa thêm từ cửa sổ Thêm việc nhanh.

Mỗi mục nhớ các dòng bị thao tác đụng tới, gồm trạng thái trước, trạng thái sau và `updated_at` sau thao tác. Khi hoàn tác, mục nào có dòng mà `updated_at` hiện tại khác `updated_at` đã nhớ thì nghĩa là hệ thống, Google hay agent đã đổi dòng đó. Mục ấy không được hoàn tác: app báo và bỏ mục (#12).

Lý do: đặt ở frontend thì mỗi cửa sổ một lịch sử riêng, và mỗi lần hoàn tác phải hỏi lại Rust xem dòng đã bị đổi chưa. Đặt ở Rust thì việc kiểm nằm ngay cạnh dữ liệu, trong cùng transaction với lần ghi hoàn tác.

## Hệ quả

- Thay đổi của agent không vào ngăn xếp này. Chúng nằm trong bảng `agent_change` và hoàn tác ở khối Đã thay đổi ([ADR-0025](../../../docs/adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)).
- Thứ tự kéo thả dùng khoá phân số ([ADR app 0010](0010-thu-tu-bang-khoa-phan-so.md)) để một lần kéo chỉ đổi một dòng. Đánh số lại cả danh sách sẽ đổi `updated_at` của các dòng lân cận, làm Hoàn tác báo nhầm "đã bị đổi".

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q16).
