# Review tài liệu sản phẩm

Dùng khi review, hay tự soát trước khi mở PR, một thay đổi trong `docs/product/` (features, tests, PRD, SRS). Phần kiểm được bằng máy (truy vết, từ đã bỏ, link, "chờ #N") do `scripts/check-docs.py` lo; file này gồm những chỗ cần phán đoán.

**Xong khi:** mọi mục dưới đây đã áp cho mọi FR, NT, TC và điểm suy ra có trong diff, và mỗi phát hiện ghi kèm câu nguồn làm bằng chứng.

## Đối chiếu nguồn

- Nguồn, theo thẩm quyền giảm dần:
  1. comment "Kết quả" của issue grilling;
  2. ADR, kể cả các dòng "Ghi chú dd/mm/yyyy" nối ở cuối ADR cũ. Những dòng này thay một phần thân ADR, nên đọc tới hết file;
  3. glossary;
  4. FR đã có ở nhóm khác.
- Với mỗi FR và mỗi điểm suy ra, tìm câu nguồn tương ứng. Trái nguồn là lỗi, kể cả khi đã ghi là "điểm suy ra": điểm suy ra chỉ lấp chỗ nguồn không nói tới.
- Ví dụ (#51): features ghi "chỉ mở Chi tiết việc để xem thì không sinh lần dự kiến", trong khi ghi chú 04/12 ở [ADR-0010](../adr/0010-series-sinh-truoc-14-ngay-khong-bu-khong-ket-thuc.md) nói mở cũng sinh lần.

## Một hành vi, một kết quả

- Cùng một thao tác ở hai nhóm phải cho cùng kết quả. Grep mã FR được trích và tên thao tác trong mọi `features/*.md`. Ví dụ (#51): thả một việc đã xong vào tab Lịch của chính ngày nó xong, FR-HN-24 và FR-BL-24 cho hai kết quả khác nhau.
- Trong một file, hai quy tắc không được cho hai kết quả với cùng một đầu vào. Ví dụ (#51): cột trống thì ẩn tổng ở một chỗ, hiện tổng ở chỗ khác.

## Tính lại số

- Tự tính lại từng con số trong test: giờ timebox, làm tròn bậc 5 phút, hàng tạm, số ngày bị hoãn, thứ trong tuần, số hàng của tháng.
- Thử ở biên: qua 00:00, thả vào giờ đã qua, timer chạy quá giờ, hai timebox nối nhau (có chồng nhau không). Ví dụ (#51): ▶ việc khác lúc 11:23 làm timebox cũ làm tròn lên 11:25, còn timebox mới làm tròn xuống 11:20, nên hai timebox chồng nhau.
- Mỗi đầu mút phải nằm đúng chiều của thao tác thật: bắt đầu không được muộn hơn lúc bắt đầu làm thật.

## Lời hứa có thật

- NT và FR chỉ nhắc tới nút, phím, thao tác có trong flow.
- Phím mới không được trùng phím đã gán ở `features/viec.md` (bảng phím tắt).

## Nhận phát hiện review

Người sửa tài liệu xử lý từng phát hiện như sau:
1. Đối chiếu phát hiện với nguồn, rồi xếp vào một trong ba loại: **đúng**, **bác**, hoặc **cần người dùng quyết** (trái câu nguồn, hoặc đổi hành vi sản phẩm mà nguồn không nói tới).
2. Chỉ sửa phát hiện đúng. Phát hiện bị bác thì ghi lý do, ví dụ tiền lệ TC-XN-08 cho phép một test ghi hai cách chạy.
3. Báo người dùng cả ba nhóm, nặng nhất trước.
