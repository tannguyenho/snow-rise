# Kiểm DB: `quick_check` khi mở app, `integrity_check` trước mỗi lần sao lưu

SAFE-02 đòi kiểm DB mỗi lần mở app.
- **Khi mở app:** chạy `PRAGMA quick_check` trước khi hiện giao diện.
- **Trước mỗi bản sao lưu tự động hằng ngày** ([ADR-0032](../../../docs/adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md) của dự án): chạy `PRAGMA integrity_check` ở nền, không chặn giao diện. Lỗi thì không tạo bản sao lưu và đưa người dùng vào màn Khôi phục dữ liệu như khi mở app gặp DB hỏng.

Lý do:
- `integrity_check` kiểm cả nội dung chỉ mục nên chậm hơn hẳn `quick_check`. Với bộ dữ liệu MAU-5NAM, chạy nó lúc mở app có thể làm trượt PERF-02 (khởi động lạnh dưới 2 giây).
- Rủi ro thật là DB hỏng ngầm, rồi bản sao lưu JSON chép luôn dữ liệu hỏng và đẩy dần 7 bản tốt ra khỏi danh sách. Kiểm kỹ ngay trước lúc sao lưu chặn đúng rủi ro đó.

## Các phương án đã cân nhắc

- **`integrity_check` mỗi lần mở app:** để ngỏ. Ở milestone code đầu tiên, đo cả hai lệnh với MAU-5NAM trên bản đã cài. Nếu `integrity_check` dưới khoảng 300 ms thì dùng nó luôn khi mở app.
- **Chỉ `quick_check`, không kiểm trước sao lưu:** bị loại vì rủi ro sao lưu dữ liệu hỏng ở trên.

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q9).
