# Kết nối Google Calendar chạy hoàn toàn trên máy, ghi timebox vào một lịch riêng

Bản 1.0 kết nối một tài khoản Google mà không qua server nào của Snow Rise (ADR-0001). App đăng nhập bằng OAuth cho app desktop: mở trình duyệt mặc định, nhận mã qua redirect loopback `127.0.0.1` và đổi mã bằng PKCE. Refresh token nằm trong Windows Credential Manager. App tự kéo thay đổi về theo chu kỳ.

App đọc sự kiện từ các lịch người dùng chọn. Timebox chỉ được ghi vào **một lịch phụ "Snow Rise" do app tạo**, nhờ scope `calendar.app.created`. App không bao giờ ghi vào lịch nào khác. Người dùng đổi giờ hay xoá sự kiện trên lịch Snow Rise ngay bên Google thì timebox đổi theo.

Chọn lịch riêng vì ba lý do:
- Scope hẹp nhất.
- Người dùng bật hoặc tắt timebox trên điện thoại như một lớp riêng.
- App không thể làm hỏng lịch chính.

## Các phương án đã cân nhắc

- **Ghi vào lịch chính:** lợi thế là đồng nghiệp thấy giờ bận khi đặt họp. Bị loại vì cần scope ghi trên mọi lịch, và timebox sẽ lẫn với cuộc họp.
- **Chỉ đọc:** bị loại. Bản 1.0 chưa có mobile, nên lịch Google là chỗ duy nhất để xem và chỉnh kế hoạch khi rời máy.
- **App là nguồn đúng duy nhất, ghi đè mọi chỉnh sửa bên Google:** bị loại vì người dùng kéo sự kiện trên điện thoại rồi bị hoàn tác sẽ thấy bất ngờ.
- **Nhận thay đổi bằng push notification:** không dùng được. Kênh `watch` của Google cần một địa chỉ HTTPS công khai có chứng chỉ hợp lệ.
- **Để OAuth app ở chế độ Testing:** bị loại vì refresh token hết hạn sau 7 ngày.

## Hệ quả

- **Phát hành:** OAuth app để ở External, In production, chưa xác minh. Người dùng thấy màn cảnh báo "chưa xác minh" khi kết nối. Project có tối đa 100 người dùng trong cả vòng đời và không đặt lại được. Muốn phát hành rộng hơn thì phải xác minh scope nhạy cảm với Google: trang chủ và chính sách quyền riêng tư trên một domain đã xác minh, giải trình từng scope, video demo, khoảng 10 ngày làm việc.
- **Đổi ý sau này:** chuyển timebox sang lịch chính, hoặc cho chọn lịch đích, cần thêm scope `calendar.events`. Mọi người dùng phải cấp quyền lại, và phải dời các sự kiện đã nằm trên lịch Snow Rise.
- **Ghi khi offline:** dùng một cờ "cần đẩy" trên timebox và đẩy theo trạng thái hiện tại. Đây không phải hàng đợi lệnh, nên không trái ADR-0001.

Chốt 02/12/2026 (nguồn: issue #11).

Ghi chú 05/12/2026: vòng đời lịch Snow Rise (xoá khi ngắt kết nối, tự tạo lại khi bị xoá bên Google, đối chiếu sau khi nhập dữ liệu) chốt ở [ADR-0027](0027-vong-doi-lich-snow-rise.md); thêm thời điểm kéo "khi có mạng lại", và khi có mạng thì app đẩy ngay sau mỗi thay đổi (#19).
