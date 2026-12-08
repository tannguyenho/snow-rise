# Bản sao lưu là file xuất do app tự làm; nhập không hỏi xác nhận, app tự sao lưu trước

App tự sao lưu mỗi ngày lịch một bản, dùng đúng định dạng của file xuất: JSON có ghi phiên bản schema, nội dung theo CLD-13. Khôi phục một bản sao lưu chính là nhập nó, thay thế toàn bộ dữ liệu. App chỉ có một đường lấy dữ liệu lại, và cả ba lối vào đều dùng đường này: Cài đặt › Dữ liệu, màn Khôi phục dữ liệu khi DB hỏng, và link khôi phục ở màn Giới thiệu của onboarding.

Sao lưu bật sẵn từ lần mở app đầu tiên. Thư mục mặc định là `Documents\Snow Rise\Sao lưu`. App giữ 7 bản mới nhất, không tính theo ngày lịch. Sao lưu không có công tắc tắt. Nhập và khôi phục không có dialog xác nhận: ngay trước khi thay dữ liệu, app tự sao lưu dữ liệu đang có, nên chọn nhầm file vẫn lấy lại được.

Sao lưu phục vụ ba tình huống: đổi máy hay cài lại Windows; DB hỏng (SAFE-02); dữ liệu bị sửa sai hàng loạt và vài ngày sau mới phát hiện, khi Hoàn tác và khối Đã thay đổi không còn giúp được. Người dùng không phải nghĩ tới sao lưu, chỉ thấy nó khi có lỗi.

## Các phương án đã cân nhắc

- **Chép nguyên file SQLite:** bị loại. Cách này nhanh và giống hệt bản gốc, nhưng sinh ra đường lấy lại thứ hai (thay file DB rồi chạy migration) bên cạnh đường nhập JSON. Hai đường thì hai chỗ có thể lệch nhau, và cả hai đều phải xử lý dữ liệu của bản app cũ hơn. File SQLite còn kéo theo những thứ không được rời máy: bảng tip, sự kiện ngoài.
- **Sao lưu tắt mặc định, người dùng tự bật và chọn thư mục** (có thể thêm một màn vào onboarding): bị loại. Phần lớn người dùng sẽ không bao giờ bật, tới lúc cần thì không có bản nào, và tiêu chí xong số 3 của PRD coi như hỏng. Thêm màn thì trái hướng onboarding gọn của [ADR-0029](0029-onboarding-nam-man-ho-so-tao-khi-xong.md).
- **Thư mục mặc định trong `AppData`:** bị loại. Thư mục này bị ẩn, nằm chung ổ với DB, nên chỉ cứu được trường hợp DB hỏng. Documents thường được Windows 11 đồng bộ lên OneDrive, nên phần lớn người dùng có bản ngoài máy mà không phải làm gì.
- **Giữ bản theo ngày lịch (7 ngày gần nhất):** bị loại. Người dùng bỏ app hai tuần rồi quay lại sẽ thấy app xoá sạch các bản tốt.
- **Dialog "Bạn chắc chứ?" trước khi nhập:** bị loại. Người dùng bấm qua dialog theo thói quen, và bấm nhầm thì vẫn mất dữ liệu. Một bản sao lưu tự động trước khi nhập an toàn hơn.

## Hệ quả

- Mỗi ngày lịch có tối đa một bản tự động, làm lúc mở app hay lúc qua 00:00 nếu hôm nay chưa có bản. Ngày không mở app thì không có bản, không làm bù. Bản làm trước khi nhập là bản thêm, tính chung vào 7 bản.
- Khi DB hỏng, người dùng mất tối đa khoảng một ngày dữ liệu và quay về được khoảng một tuần.
- Đường nhập phải đọc được file của mọi bản app cũ hơn (tự nâng schema) và từ chối file của bản mới hơn (CLD-12). Kiểm file xong mới đụng tới dữ liệu: file hỏng thì không tạo bản sao lưu và không đổi gì.
- Hồ sơ có thêm đường tạo thứ hai: khôi phục từ file ở màn Giới thiệu của onboarding thì hồ sơ lấy theo file, bỏ qua các màn còn lại (ghi chú ở ADR-0029).
- Sao lưu lỗi thì có một thông báo Windows mỗi ngày tối đa một lần, không có công tắc trong Cài đặt › Thông báo; nếu không, sao lưu có thể hỏng hàng tuần mà không ai biết.
- Bản sao file DB trước mỗi lần migration (CLD-12) là việc nội bộ của app, không phải bản sao lưu, và không hiện trong danh sách.
- Agent không có tool xuất, nhập hay khôi phục.

Chốt 08/12/2026 (nguồn: issue #23, vòng 1–3).

Ghi chú 08/12/2026: duyệt điểm suy ra ở #83. Thông báo sao lưu lỗi theo luật thông báo chung: cửa sổ app có focus thì là toast 6 giây, không phải thông báo Windows. Ngay khi app có hồ sơ (xong onboarding hay khôi phục) mà hôm nay chưa có bản tự động thì app sao lưu ngay, nên ngày đầu đã có một bản. Chi tiết: [`features/du-lieu.md`](../product/features/du-lieu.md).
