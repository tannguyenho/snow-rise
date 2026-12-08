# Bỏ mốc đầu ngày: ngày làm việc là ngày lịch, giờ làm là khoảng lập kế hoạch

Ngày làm việc là một ngày lịch từ 00:00 tới 24:00 theo timezone của người dùng. App không còn **mốc đầu ngày** (trước đây mặc định 04:00, chỉnh trong khoảng 00:00–06:00). Thay vào đó, lịch làm việc có **giờ làm**, gồm giờ bắt đầu và giờ kết thúc của từng ngày:
- onboarding có một màn riêng để nhập một khoảng giờ làm, áp cho mọi ngày;
- Cài đặt chỉnh riêng từng ngày;
- khoảng nhập ở onboarding được lưu thành **giờ làm mặc định**, dùng cho ngày chưa có giờ làm riêng, kể cả ngày ngoài lịch làm việc.

Giờ làm là khoảng mà người dùng và agent lập kế hoạch. Lịch tô nhạt phần ngoài giờ làm, và hàng timebox tạm chỉ xếp trong giờ làm ([ADR-0018](0018-timebox-tam-la-hang-suy-ra-khong-luu.md)).

Chọn vậy vì lịch theo giờ (#16) vẽ trục 00:00–24:00. Nếu giữ mốc đầu ngày, một timebox lúc 01:00 sẽ vẽ ở cột ngày hôm sau nhưng việc của nó vẫn thuộc ngày làm việc hôm trước. Lúc đó Bảng và Lịch nói hai điều khác nhau về cùng một việc. Người dùng muốn một khái niệm "ngày" duy nhất, và nói rằng khoảng làm việc thật của họ đã được giờ làm diễn tả.

## Các phương án đã cân nhắc

- **Giữ mốc đầu ngày, trục lịch vẫn 00:00–24:00, dải 00:00–mốc tô khác để báo "thuộc ngày hôm trước":** bị loại. Việc hiện ở cột này trên lịch nhưng ở cột khác trên Bảng.
- **Giữ mốc đầu ngày nhưng ẩn khỏi onboarding, chỉ chỉnh trong Cài đặt:** bị loại, vì mâu thuẫn trên vẫn còn với ai đổi mốc.
- **Timebox rơi vào cột nào thì việc thuộc ngày đó, còn ngày làm việc ở mọi chỗ khác vẫn theo mốc:** bị loại, vì có hai định nghĩa "ngày" cùng lúc.

## Hệ quả

- Làm việc quá nửa đêm thì màn Hôm nay sang ngày mới lúc 00:00. Việc chưa xong thành việc dở và vẫn hiện ké ([ADR-0015](0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)), nên không mất. Bản ghi thời gian bắt đầu lúc 23:50 thuộc ngày cũ.
- Quy tắc trôi vào Drift ([ADR-0007](0007-viec-do-troi-vao-drift-o-moc-dau-ngay.md)) giữ nguyên, chỉ thay "mốc đầu ngày" bằng 00:00.
- Hạn chót chỉ có ngày thành quá hạn lúc 00:00 của ngày lịch hôm sau ([ADR-0011](0011-doi-timezone-timebox-giu-thoi-diem-han-chot-giu-ngay.md)).
- Phải sửa theo:
  - glossary (bỏ **Mốc đầu ngày**, sửa **Ngày làm việc**, **Lịch làm việc**);
  - SRS (mục 2.3, 2.4, 2.5);
  - môi trường test mặc định ở `tests/khuon.md`;
  - các TC-XN "qua mốc đầu ngày";
  - mọi FR đang nhắc tới mốc đầu ngày trong `features/` và `tests/`.

  Ticket viết `features/bang-va-lich.md` quét các chỗ này.
- Đổi lại quyết định này thì phải thêm lại cài đặt mốc đầu ngày và quy tắc vẽ dải 00:00–mốc trên lịch.

Chốt 04/12/2026 (nguồn: issue #16, Q9, Q23, Q29, Q30, Q47).

Ghi chú 08/12/2026: bản 1.0 bỏ giờ làm riêng từng ngày và việc chọn ngày làm việc. Ngày làm việc cố định Thứ Hai–Thứ Sáu; một giờ làm áp cho mọi ngày, nhập ở onboarding và chỉnh trong Cài đặt. Giờ riêng từng ngày là việc sau 1.0 (#74).
