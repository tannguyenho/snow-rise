# Kiểu lưu: UUID là chuỗi, thời điểm là số mili giây UTC, file xuất dùng đúng các giá trị đó

| Dữ liệu (SRS mục 2.3) | Kiểu cột | Dạng |
|---|---|---|
| Định danh UUIDv7 (CLD-01) | `TEXT` | Chữ thường, có gạch nối, 36 ký tự |
| Thời điểm tuyệt đối | `INTEGER` | Số mili giây từ Unix epoch, UTC |
| Ngày thuần | `TEXT` | `YYYY-MM-DD` |
| Giờ lặp trong ngày | `TEXT` | `HH:mm` |
| Đúng/sai | `INTEGER` | `0` hoặc `1` |
| Giá trị liệt kê | `TEXT` | Mã tiếng Anh, vd. `drift`, `done` |
| Timezone (CLD-02) | `TEXT` | Tên IANA |

File xuất JSON (CLD-13, [ADR-0032](../../../docs/adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md) của dự án) ghi đúng các giá trị này, không đổi định dạng.

Lý do:
- UUID dạng chuỗi đọc được khi gỡ lỗi và đưa thẳng vào JSON. Nó tốn 36 byte thay vì 16, không đáng kể với khoảng 20.000 việc.
- Thời điểm dạng số so sánh và sắp xếp rẻ, và không có hai cách viết chuỗi cho cùng một thời điểm.
- Ngày và giờ dạng chuỗi tự sắp đúng thứ tự, và không đổi khi đổi timezone.
- Xuất dùng chung giá trị với DB thì chỉ có một chỗ chuyển đổi.

## Các phương án đã cân nhắc

- **UUID dạng `BLOB` 16 byte:** bị loại. Tiết kiệm chỗ không đáng kể, nhưng phải đổi qua lại ở mọi chỗ đọc, ghi, xuất và gỡ lỗi.
- **Thời điểm dạng chuỗi ISO 8601:** bị loại. Dễ đọc hơn khi mở DB bằng tay, nhưng mỗi phép so sánh phải parse, và `…Z` hay `…+00:00` là hai chuỗi khác nhau cho cùng một thời điểm.
- **File xuất dùng chuỗi ISO cho dễ đọc:** bị loại. File xuất là để app nhập lại, không phải để người đọc; thêm một lớp chuyển đổi là thêm chỗ sai.

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q10).
