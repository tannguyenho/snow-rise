# Đổi timezone: timebox lập lịch cứng đã sinh giữ thời điểm, hạn chót chỉ có ngày giữ ngày

Hai loại dữ liệu thời gian của việc phản ứng ngược nhau khi người dùng đổi timezone. Cả hai đều có chủ đích:

- **Timebox của lập lịch cứng đã sinh giữ nguyên thời điểm.** Series có "Vào lúc 07:00" thì mỗi lần được sinh kèm một timebox, quy ra thời điểm tuyệt đối lúc sinh, theo timezone hiện tại và luật giờ của ngày gốc. Đổi timezone sau đó, timebox đã sinh không dời: 07:00 Hà Nội hiện thành 09:00 Tokyo. Chỉ những lần sinh sau khi đổi mới lấy 07:00 theo timezone mới.
- **Hạn chót chỉ có ngày giữ nguyên ngày.** Hạn chót không có giờ được lưu là một ngày làm việc (`YYYY-MM-DD`), không lưu thời điểm UTC. Việc thành quá hạn lúc mốc đầu ngày của ngày lịch hôm sau, theo timezone và mốc đầu ngày hiện tại. Hạn chót Thứ Sáu quá hạn lúc 04:00 Thứ Bảy, không chờ tới ngày làm việc kế tiếp.

Timebox giữ thời điểm vì nó đã là một sự kiện cụ thể trên Google Calendar và trên lịch của người dùng. Lần đã sinh nằm trong khoảng 14 ngày tới (ADR-0010), nên lệch giờ chỉ xảy ra trong tối đa hai tuần rồi tự hết. Hạn chót chỉ có ngày giữ ngày vì người dùng muốn nói "trong ngày đó", ở bất kỳ đâu.

## Các phương án đã cân nhắc

- **Dời timebox chưa diễn ra theo giờ cố định ở timezone mới** (TC-XN-11 bước 5 cũ): bị loại. Đổi timezone sẽ âm thầm viết lại tới 14 ngày timebox của mọi series và đẩy lại lên Google. Người dùng đã kéo một sự kiện trên điện thoại cũng bị ghi đè.
- **Lưu hạn chót chỉ có ngày thành thời điểm mốc đầu ngày hôm sau, kèm cờ "không có giờ"** (bản đầu của #12): bị loại. Đổi timezone hay mốc đầu ngày thì ngày hiện ra bị lệch.
- **Hạn chót chỉ có ngày quá hạn vào ngày làm việc kế tiếp:** bị loại. Việc hạn Thứ Sáu sẽ chưa quá hạn suốt cuối tuần, trái với ngày người dùng đã chọn.

## Hệ quả

- Ngay sau khi đổi timezone, các lần cùng một series có thể hiện ở hai giờ khác nhau. Đây là hành vi đúng, TC-XN-11 và TC-VIEC-37 kiểm tra đúng điều này.
- Giờ cố định của series vẫn lưu dạng giờ địa phương `HH:mm`. Chỉ timebox đã sinh mới là thời điểm (SRS mục 2.3).
- Đổi ý sau này, ví dụ dời timebox theo timezone mới, thì phải thêm bước dời khi đổi timezone, xử lý timebox người dùng đã sửa bên Google, và sửa TC-XN-11.

Chốt 03/12/2026 (nguồn: issue #12, đính chính sau review; issue #31).

Ghi chú 04/12/2026: mốc đầu ngày đã bỏ ([ADR-0017](0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)). Hạn chót chỉ có ngày thành quá hạn lúc 00:00 của ngày lịch hôm sau; hạn chót Thứ Sáu quá hạn lúc 00:00 Thứ Bảy.
