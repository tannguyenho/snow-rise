# Priority luôn có một mức, mặc định Trung bình

Mọi việc luôn có đúng một trong bốn mức Gấp, Cao, Trung bình, Thấp. Việc mới có mức Trung bình với mọi nguồn tạo: popup Thêm việc, cửa sổ Thêm việc nhanh, agent và lần do series sinh (lần lấy mức của mẫu). Dropdown ưu tiên không có "Bỏ chọn". Trung bình không có màu nhấn và không hiện trên dòng việc, nên thực tế người dùng chỉ thấy priority khi đã chọn mức khác. Quyết định này thay quyết định ngày 21/11/2026 rằng việc có thể chưa có mức.

Chọn vậy vì người dùng muốn dropdown bốn cấp, mặc định Trung bình. Khi Trung bình không hiện ra, "chưa có mức" không còn khác gì trên giao diện, mà lại tốn thêm một trạng thái trong dữ liệu, bộ lọc và phím tắt.

## Các phương án đã cân nhắc

- **Cho phép "chưa có mức", việc mới để trống** (quyết định 21/11/2026): bị loại. Nó thêm giá trị `none` vào dữ liệu, thêm mục "chưa có mức" vào bộ lọc và chip, và thêm phím 0.

## Hệ quả

- **Không đảo ngược được với dữ liệu cũ:** sau này nếu muốn có lại "chưa có mức", app không phân biệt được việc người dùng chủ động chọn Trung bình với việc để mặc định.
- Bộ lọc ưu tiên ở Tìm kiếm và Lưu trữ chỉ có bốn mức. Phím 1–4 đặt mức, không có phím bỏ mức.
- Design bỏ màu Amber của Trung bình và chip "chưa có mức" (#33).

Chốt 03/12/2026 (nguồn: issue #12, Q45).
