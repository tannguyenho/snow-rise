# Vòng đời lịch Snow Rise: app xoá khi ngắt, tạo lại khi mất, dữ liệu app là chuẩn khi đối chiếu

Lịch Snow Rise là lịch phụ app tạo để ghi timebox ([ADR-0003](0003-ket-noi-google-calendar-tren-may-lich-rieng.md)). Nó chỉ là một bản chiếu của timebox trong app, không phải dữ liệu của hồ sơ. Vì vậy app tự quản vòng đời của nó, và không bao giờ để một thay đổi ở cấp cả lịch làm mất timebox:

- **Ngắt kết nối:** app xoá lịch Snow Rise trên Google, không hỏi. Timebox trong app giữ nguyên; kết nối lại thì app tạo lịch mới và ghi lại các timebox chưa diễn ra (GC-11). Đang offline thì nút "Ngắt kết nối" bị disable; đang lỗi kết nối thì chỉ dọn trên máy, lịch nằm lại trên Google vì app không còn quyền.
- **Lịch bị xoá bên Google** (Google không có cách khôi phục lịch đã xoá): app không gỡ timebox nào, mà tạo lại lịch ngay trong lượt kéo đó, ghi lại mọi timebox chưa diễn ra và không báo. Luật "sự kiện bị xoá thì gỡ timebox" (GC-12) chỉ áp dụng cho từng sự kiện.
- **Kết nối lại:** cùng tài khoản thì dùng tiếp lịch cũ nếu app còn truy cập được, không thì tạo mới. Tài khoản khác thì coi như kết nối lần đầu; lịch trên tài khoản cũ nằm lại. Tài khoản được nhận ra bằng ID lịch chính, không xin thêm scope.
- **Nhập dữ liệu:** lịch Snow Rise trong file có trên tài khoản đang kết nối thì dùng nó, không thì tạo mới; lịch đang dùng trước khi nhập, nếu khác, thì app xoá. Rồi app đối chiếu một lần lấy dữ liệu vừa nhập làm chuẩn: sự kiện không khớp timebox nào thì xoá, timebox chưa diễn ra mà sự kiện không còn thì ghi lại.

## Các phương án đã cân nhắc

- **Ngắt kết nối mà giữ lịch trên Google:** bị loại. Sự kiện nằm lại mà không ai cập nhật, nên điện thoại hiện một kế hoạch cũ. Mất sự kiện của timebox đã qua trên Google là chấp nhận được, vì timebox vẫn còn trong app.
- **Hỏi người dùng giữ hay xoá lúc ngắt:** bị loại. Không gì trong app bị mất, nên không cần dialog.
- **Lịch bị xoá thì ngừng ghi và hiện nút "Tạo lại":** bị loại. Làm vậy biến việc xoá lịch thành một công tắc tắt việc ghi timebox, trong khi bản 1.0 không có công tắc này (GC-11): muốn không thấy thì ẩn lịch trong Google.
- **Lịch bị xoá thì áp GC-12 cho từng sự kiện:** bị loại, vì mọi timebox chưa diễn ra sẽ bị gỡ chỉ bởi một thao tác bên Google.
- **Sau khi nhập, áp GC-12 khi đối chiếu:** bị loại. File nhập có thể cũ hơn lịch trên Google, nên sự kiện thiếu không có nghĩa là người dùng đã xoá nó.

## Hệ quả

- Tài liệu Google không nói app có còn quyền vào lịch cũ sau khi token bị thu hồi rồi cấp lại hay không. Flow kết nối lại phải có cả hai nhánh (dùng tiếp, tạo mới), và một tài khoản có thể có hai lịch "Snow Rise". Lịch cũ hiện như một lịch thường, mặc định không được chọn; người dùng tự xoá nó bên Google.
- Google khuyên không tạo quá 60 lịch trong thời gian ngắn. App chỉ tạo lại lịch tối đa một lần mỗi lượt kéo.

Chốt 05/12/2026 (nguồn: issue #19, Q4, R2-Q4 đến R2-Q7, R4-Q1).

Ghi chú 05/12/2026: "Đang lỗi kết nối thì chỉ dọn trên máy" áp cho `invalid_grant` và 403. Lỗi kết nối do thiếu scope thì token vẫn còn hiệu lực, nên ngắt kết nối vẫn thu hồi token và xoá lịch Snow Rise nếu còn quyền. Ở lần kết nối đầu, lịch tên "Snow Rise" không được chọn dù cờ `selected` là có, vì app chưa có ID nào để nhận ra lịch cũ (#65).
