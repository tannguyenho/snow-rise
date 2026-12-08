# Identifier `io.github.tannguyenho.snowrise`; dữ liệu nằm trong `%LOCALAPPDATA%`

Identifier của app (`identifier` trong `tauri.conf.json`) là `io.github.tannguyenho.snowrise`. Identifier không bao giờ đổi: Tauri và WebView2 dựng đường dẫn dữ liệu từ nó, nên đổi đi thì bản mới mất đường tới dữ liệu cũ (UPD-04). Tên GitHub đã public và gắn với repo, nên là tên miền chắc chắn giữ được.

Vị trí file trên Windows:

| File | Đường dẫn |
|---|---|
| DB | `%LOCALAPPDATA%\io.github.tannguyenho.snowrise\snow-rise.db` |
| Cài đặt của máy (CLD-08) | `%LOCALAPPDATA%\io.github.tannguyenho.snowrise\machine-settings.json` |
| Bản chép trước migration | Cùng thư mục, `pre-migration-v<N>.db` |
| Bản sao lưu | Thư mục sao lưu, mặc định `Documents\Snow Rise\Sao lưu` ([ADR-0032](../../../docs/adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md) của dự án) |

Lý do chọn Local mà không chọn Roaming (`%APPDATA%`): trên máy có đồng bộ hồ sơ Windows, Roaming bị chép giữa các máy, mà chép một file SQLite đang mở thì hỏng.

Cài đặt của máy nằm ở file JSON riêng, không nằm trong DB. DB hỏng hay nhập dữ liệu thay thế toàn bộ đều không đụng tới chúng. Rust ghi file này theo kiểu ghi ra file tạm rồi đổi tên, nên mất điện giữa chừng không để lại file hỏng.

## Các phương án đã cân nhắc

- **Tên miền riêng của sản phẩm:** bị loại vì hiện chưa có. Đổi sau là mất dữ liệu cũ.
- **Cài đặt của máy là một bảng trong DB:** bị loại. Chúng sẽ mất cùng DB hỏng, và mọi đường xuất, nhập phải nhớ bỏ bảng đó ra.

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q13).
