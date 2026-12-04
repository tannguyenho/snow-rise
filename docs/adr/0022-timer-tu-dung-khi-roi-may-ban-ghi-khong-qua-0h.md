# Timer tự dừng khi người dùng rời máy, bản ghi không vượt qua 00:00

Trước đây timer chỉ là "thời điểm bắt đầu" lưu trong DB nên chạy tiếp qua máy ngủ, khoá màn hình hay app tắt (TC-XN-17), và một bản ghi qua nửa đêm thuộc trọn ngày bắt đầu. Hai quy tắc đó làm số Thực tế phình ra khi người dùng quên dừng timer rồi đi ngủ, và dồn giờ của ngày mới vào ngày cũ. Nay chốt:

**Tự dừng.** Timer dừng mà không cần bấm khi:
- khoá màn hình, kể cả Windows tự khoá;
- máy ngủ hoặc ngủ đông;
- thoát app (Thoát ở menu khay), tắt máy, khởi động lại, đăng xuất;
- app bị tắt đột ngột hay crash. App ghi một nhịp "còn chạy" mỗi phút; lần mở sau, bản ghi kết thúc ở nhịp cuối.

Khi tự dừng:
- bản ghi kết thúc đúng lúc dừng;
- timebox đang diễn ra **bị cắt** ở đó, cuối làm tròn lên bậc 5 phút;
- timebox đã đặt chưa bắt đầu giữ nguyên.

Mở khoá hay máy thức dậy thì timer không tự chạy lại và không có toast. Đóng cửa sổ xuống khay không phải thoát app: timer vẫn chạy.

**⏸ khác tự dừng.** ⏸ là nghỉ ngắn rồi quay lại, nên không cắt timebox (FR-BL-32). Tự dừng nghĩa là người dùng đã rời máy, nên timebox cắt để lịch khớp với lúc làm thật.

**Ngưỡng 5 phút.** Một lần chạy dưới 5 phút không thành bản ghi, trừ khi nó kết thúc bằng xong việc. Không có ngoại lệ đó thì việc làm 3 phút rồi xong sẽ không có bản ghi, và số tổng kết lấy Kế hoạch thay vào, còn sai hơn.

**Bản ghi nằm trọn trong một ngày.** Lần chạy qua 00:00 được lưu thành hai bản ghi của cùng việc, mỗi ngày làm việc một bản (ví dụ 23:30–00:00 và 00:00–00:30). Không tạo việc mới. Timebox qua 00:00 vẫn là một khối (FR-BL-23).

## Các phương án đã cân nhắc

- **Timer chạy tiếp qua mọi thứ, người dùng tự sửa bản ghi** (quy tắc cũ): bị loại vì quên dừng một lần là sai số liệu cả ngày.
- **Dò lúc rời máy (idle) bằng chuột và phím:** bị loại ở 1.0. Khoá màn hình và máy ngủ đã là tín hiệu rời máy rõ ràng, không đoán sai khi người dùng đang đọc hay họp.
- **Bản ghi qua đêm thuộc trọn ngày bắt đầu:** bị loại vì Thực tế của ngày mới thiếu phần sau 00:00.

## Hệ quả

- TC-XN-17 đổi kết quả mong đợi: mở lại app thì timer đã dừng ở nhịp cuối, có bản ghi tương ứng. TC-XN-10 bước 4 thành hai bản ghi 23:55–00:00 (ngày 08/12) và 00:00–00:20 (ngày 09/12).
- SRS lưu thêm nhịp "còn chạy" của timer; bảng Bản ghi thời gian bỏ chữ "thuộc ngày của thời điểm bắt đầu".
- `features/muc-tieu.md` mục 3.8 (bản ghi 23:30–00:30 thuộc ngày bắt đầu) sửa theo.

Chốt 05/12/2026 (nguồn: issue #17, Q7, Q18–Q20, Q29, Q36).
