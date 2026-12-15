# Bản 1.0 lưu dữ liệu local, kiến trúc sẵn sàng chuyển sang cloud

Bản 1.0 của Snow Rise chạy hoàn toàn trên máy người dùng: không tài khoản, không server, không đồng bộ. Kiến trúc và mô hình dữ liệu vẫn phải được thiết kế để sau này thêm tài khoản và đồng bộ cloud mà không phải viết lại lõi, vì sản phẩm hướng tới thị trường quốc tế và nhiều thiết bị.

Quyết định này loại hai hướng: làm cloud ngay từ 1.0 (tốn hạ tầng, vận hành và tài khoản trước khi kiểm chứng được nghi thức), và làm local thuần không tính tới cloud (rẻ hơn bây giờ nhưng phải viết lại khi thêm đồng bộ). "Sẵn sàng cloud" nghĩa là bản 1.0 chỉ giữ những bất biến dữ liệu mà mọi mô hình đồng bộ sau này đều cần (định danh toàn cục, dấu thời gian, xoá để lại dấu vết, một cửa ngõ lưu trữ duy nhất). Bản 1.0 không dựng khung đồng bộ: loại phương án hàng đợi lệnh kèm `baseVersion` của ADR-0010 cũ, vì như vậy là trả trước cho một mô hình đồng bộ chưa kiểm chứng. Danh sách ràng buộc cụ thể được chốt trong SRS (nguồn: issue #5).

Chốt 02/12/2026.

Ghi chú 15/12/2026: hai ràng buộc khi thêm đồng bộ sau 1.0, ghi lại lúc rà schema ([ADR-0038](0038-build-that-theo-lat-doc-prototype-chi-tra-loi-mot-cau-hoi.md)). (1) Bước dọn 30 ngày xoá hẳn dòng, tức xoá luôn dấu xoá; khi có nhiều máy, dấu xoá phải giữ tới khi mọi máy đã đồng bộ, không thì một máy offline lâu sẽ làm việc đã xoá sống lại. (2) Instance của series nên có ID tất định sinh từ `series_id` và ngày gốc, để hai máy cùng sinh một instance thì nhận ra là một; việc này làm ngay ở tầng repository của 1.0.
