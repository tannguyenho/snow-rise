# "Đã xoá" không phải một trạng thái; bất biến của việc nằm trong `CHECK` của SQL

SRS mục 2.2 mô tả việc có bốn trạng thái (Đã xếp, Drift, Hoàn thành, Đã xoá) kèm "trạng thái trước khi xoá" để khôi phục. Trong DB, `task.status` chỉ có ba giá trị: `scheduled`, `drift`, `done`.
- Xoá chỉ gắn `deleted_at`, giữ nguyên `status`, ngăn và ngày dự định.
- Khôi phục từ thùng rác là xoá `deleted_at`.
- Vì vậy không có cột "trạng thái trước khi xoá".

Các bất biến của việc là ràng buộc `CHECK` trong bảng:
- `drift` thì không có ngày dự định và phải có ngăn;
- `scheduled` thì phải có ngày dự định và không có ngăn;
- instance (`series_id` có giá trị) không bao giờ ở `drift` (#12, #15);
- hạn chót chỉ có một trong hai dạng: `due_at` (có giờ) hoặc `due_date` (chỉ có ngày).

Lý do:
- Bớt một cột và một đường chép trạng thái khi xoá và khôi phục.
- `CHECK` làm DB tự từ chối dữ liệu sai, kể cả khi code có lỗi. Không mất, không hỏng dữ liệu là ưu tiên đầu của nền kỹ thuật.

## Các phương án đã cân nhắc

- **Làm đúng như SRS: `deleted` là một giá trị của `status`, thêm cột trạng thái trước khi xoá:** bị loại. Hai cột phải luôn khớp nhau, và mọi truy vấn "việc chưa xoá" phải kiểm hai chỗ.
- **Chỉ kiểm bất biến trong Rust:** bị loại. Một đường ghi quên kiểm (nhập dữ liệu, migration, job nền) là có dữ liệu sai nằm im trong DB.

## Hệ quả

- SRS ở mức khái niệm nên không mâu thuẫn. SRS mục 2.2 có ghi chú trỏ tới ADR này.
- Mọi truy vấn hiện việc phải lọc `deleted_at IS NULL`. Repository làm việc này ở một chỗ, không để từng màn tự lọc.
- Cùng quy ước cho mọi bảng có `deleted_at` (CLD-04): xoá chỉ gắn dấu, không đổi trạng thái.

Chốt 08/12/2026 (nguồn: issue #84, vòng 3 Q27).
