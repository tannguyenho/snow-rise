# Tự cập nhật từ GitHub Releases ngay ở bản 1.0

Bản 1.0 có cập nhật trong app, thay cho cách tải bản mới về rồi tự cài đè. App kiểm GitHub Releases của repo `tannguyenho/snow-rise`, chỉ lấy bản ổn định, bỏ qua pre-release và draft. Mỗi ngày app kiểm một lần, lúc mở app lần đầu trong ngày. Mục Cập nhật trong Cài đặt có thêm nút để kiểm lúc nào cũng được.

- Có bản mới: mục Cập nhật hiện nút "Cập nhật".
- Đang là bản mới nhất: mục hiện "Đã là bản mới nhất".
- Bấm "Cập nhật": app tải bản mới trong lúc vẫn chạy bình thường. Tải xong, app thoát hẳn, installer chạy mà người dùng không phải bấm gì, cài xong app tự mở lại.
- Dữ liệu giữ nguyên: UPD-04, migration và bản sao DB trước migration theo CLD-12.

Người dùng muốn bấm một nút là có bản mới, không phải tự tìm file và cài đè.

## Các phương án đã cân nhắc

- **Cập nhật bằng tay** (UPD-03 trước đây, tự cập nhật để sau 1.0): bị loại. Người dùng phải tự biết có bản mới và tự tải về.
- **Đóng app trước rồi mới tải:** bị loại. Mất mạng giữa chừng thì app đã đóng mà chưa có bản mới. Tải trước thì lúc app không chạy chỉ bằng lúc cài.
- **Giữ bản cài trước kèm nút "Quay lại bản trước":** bị loại. Bản mới có thể đã migration DB, và bản cũ từ chối DB có schema mới hơn (CLD-12). Muốn quay lại thì phải khôi phục bản sao DB trước migration, tức là mất mọi thứ làm sau lúc cập nhật.

## Hệ quả

- Mỗi release trên GitHub cần một file mô tả bản mới và chữ ký của updater, ký bằng một khoá riêng của người phát hành. Mất khoá này thì các bản đã cài không còn cập nhật được nữa. Chữ ký updater khác chữ ký số Windows: UPD-02 vẫn không ký, cảnh báo SmartScreen vẫn có thể hiện.
- App giữ installer của bản ngay trước, xoá các bản cũ hơn. Không có nút quay lại; installer cũ chỉ dùng khi hỗ trợ một lỗi được báo, kèm bản sao DB trước migration.
- Tải hay cài hỏng thì app chạy tiếp ở bản cũ, mục Cập nhật vẫn có nút "Cập nhật".
- Kiểm cập nhật gửi một request tới GitHub. Đây là một đường ra mạng mới ngoài Google Calendar và agent.
- Repo phải public để app đọc được Releases mà không cần token.
- Một prototype kỹ thuật ở milestone code kiểm: installer chạy không cần bấm, SmartScreen, app tự mở lại sau khi cài.

Chốt 08/12/2026 (nguồn: issue #74, Q8, Q15, Q16, Q22–Q24).
