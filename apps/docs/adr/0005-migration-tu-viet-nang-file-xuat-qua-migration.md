# Migration tự viết; file xuất của bản cũ được nâng cấp bằng chính các migration

**Migration (CLD-12).**
- Phiên bản schema là `PRAGMA user_version`. Mỗi migration là một file `NNNN_ten.sql` nhúng vào binary, chạy tuần tự từ `user_version + 1`, mỗi file trong một transaction.
- Trước khi chạy migration đầu tiên của một lần nâng cấp, app chép DB bằng `VACUUM INTO` ra `pre-migration-v<N>.db` cạnh file DB, giữ 3 bản gần nhất. Không chép file khi DB đang mở ở chế độ WAL, vì bản chép có thể thiếu phần còn trong file `-wal`.
- DB có `user_version` lớn hơn số migration app biết thì app từ chối mở và báo cần cập nhật app.

**Nâng file xuất cũ.** [ADR-0032](../../../docs/adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md) của dự án bắt đường nhập phải đọc được file của mọi bản app cũ hơn. File xuất ghi số schema `v` lúc xuất. Khi nhập:
1. dựng một DB tạm và chạy migration 1 tới `v`;
2. đổ dữ liệu của file vào theo tên cột;
3. chạy tiếp migration `v + 1` tới bản hiện tại;
4. thay dữ liệu thật bằng dữ liệu của DB tạm trong một transaction có `PRAGMA defer_foreign_keys = ON`.

FK chỉ được kiểm lúc commit, nên code nhập không cần biết thứ tự bảng. File hỏng ở bất kỳ bước nào thì dữ liệu thật không đổi.

Lý do: chỉ có một đường nâng schema cho cả DB lẫn file xuất. Đây cũng là lý do ADR-0032 loại phương án chép file SQLite: hai đường nâng cấp thì có hai chỗ lệch nhau.

## Các phương án đã cân nhắc

- **Thư viện migration (`refinery`, `rusqlite_migration`):** bị loại. Không thư viện nào làm sẵn bước chép trước migration và luật từ chối DB mới hơn như CLD-12. Phần tự viết khoảng 60 dòng.
- **Bộ nâng cấp JSON riêng cho từng phiên bản:** bị loại. Mỗi thay đổi schema phải viết hai lần, một cho DB và một cho JSON.
- **Chép file DB bằng thao tác file:** bị loại, vì lý do WAL ở trên.

## Hệ quả

- Không bao giờ sửa một migration đã phát hành; muốn đổi thì viết migration mới. Không có migration ngược (SRS mục 3, "Cố ý không làm").
- Mỗi bản phát hành phải giữ đủ mọi migration từ `0001`, kể cả khi schema đã đổi nhiều.
- Test Tích hợp có một file xuất mẫu cho mỗi phiên bản schema đã phát hành, nhập vào bản hiện tại phải thành công.
- Bản chép trước migration là việc nội bộ, không phải bản sao lưu, và không hiện ở Cài đặt › Dữ liệu (ADR-0032).

Chốt 08/12/2026 (nguồn: issue #84, vòng 2 Q11; vòng 4 Q36).
