# Bản 1.0 lưu dữ liệu local, kiến trúc sẵn sàng chuyển sang cloud

Bản 1.0 của Snow Rise chạy hoàn toàn trên máy người dùng: không tài khoản, không server, không đồng bộ. Kiến trúc và mô hình dữ liệu vẫn phải được thiết kế để sau này thêm tài khoản và đồng bộ cloud mà không phải viết lại lõi, vì sản phẩm hướng tới thị trường quốc tế và nhiều thiết bị.

Quyết định này loại hai hướng: làm cloud ngay từ 1.0 (tốn hạ tầng, vận hành và tài khoản trước khi kiểm chứng được nghi thức), và làm local thuần không tính tới cloud (rẻ hơn bây giờ nhưng phải viết lại khi thêm đồng bộ). "Sẵn sàng cloud" nghĩa là bản 1.0 chỉ giữ những bất biến dữ liệu mà mọi mô hình đồng bộ sau này đều cần (định danh toàn cục, dấu thời gian, xoá để lại dấu vết, một cửa ngõ lưu trữ duy nhất). Bản 1.0 không dựng khung đồng bộ: loại phương án hàng đợi lệnh kèm `baseVersion` của ADR-0010 cũ, vì như vậy là trả trước cho một mô hình đồng bộ chưa kiểm chứng. Danh sách ràng buộc cụ thể được chốt trong SRS (nguồn: issue #5).

Chốt 02/12/2026.
