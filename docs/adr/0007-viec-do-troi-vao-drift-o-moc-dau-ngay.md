# Việc dở tự trôi vào Drift ở một mốc đầu ngày, nhật ký ghi lúc lẽ ra việc trôi

Việc dở tự chuyển vào cuối Nháp khi đã hết ngày thứ 4 của số ngày bị hoãn. Chỉ có hai ngoại lệ: việc có hạn chót đã qua và instance. Bước trôi chạy khi mở app và ở mỗi mốc đầu ngày. Nhật ký ghi **thời điểm trôi**, là mốc đầu ngày muộn hơn trong hai mốc:

- mốc đầu ngày ngay sau ngày thứ 4 của số ngày bị hoãn;
- mốc đầu ngày đầu tiên sau lần chạy trước của bước trôi.

Chọn cách này vì hai lý do. Thứ nhất, cùng một dữ liệu thì cho cùng một kết quả, dù app mở liên tục hay tắt nhiều ngày (CLD-09). Thứ hai, nhật ký không bao giờ ghi một thời điểm mà lúc đó người dùng còn thấy việc ở Cần xử lý.

## Các phương án đã cân nhắc

- **Không cho trôi khi việc đã có hoạt động** (cách của app cũ): bị loại. Việc vừa có bản ghi thời gian, vừa xong subtask hay đang chạy timer vẫn trôi. Quy tắc chỉ dựa vào số ngày bị hoãn thì dễ đoán; muốn giữ việc thì người dùng đưa nó vào hôm nay.
- **Ghi lúc app thực sự chạy bước trôi:** bị loại, vì cùng một dữ liệu sẽ cho nhật ký khác nhau tuỳ lúc người dùng mở app.
- **Chỉ dùng mốc sau ngày thứ 4, tính theo dữ liệu hiện tại:** bị loại. Khi người dùng bỏ hạn chót đã qua hay đổi lịch làm việc, mốc này có thể đã nằm trong quá khứ, vào lúc người dùng còn thấy việc ở Cần xử lý. Việc cũng sẽ trôi ngay giữa ngày. Mốc thứ hai chặn cả hai trường hợp, nên việc chỉ trôi ở một mốc đầu ngày, kể cả khi thoát app rồi mở lại trong ngày.
- **Lưu lịch sử của lịch làm việc để đếm theo lịch cũ:** bị loại. Số ngày bị hoãn đếm theo lịch làm việc hiện tại, kể cả cho những ngày đã qua. Thêm một ngày vào lịch có thể làm việc trôi sớm hơn một ngày; chấp nhận điều đó.

## Hệ quả

- App lưu thời điểm chạy gần nhất của bước trôi ở Hồ sơ (SRS mục 2.2, 2.5). Đây là dữ liệu hệ thống, không suy ra được. Hồ sơ mới, hoặc vừa nhập dữ liệu thay thế toàn bộ, thì chưa có lần chạy trước, và bước trôi chỉ dùng mốc thứ nhất.
- Trôi vào Drift là thay đổi trạng thái thật: được lưu, ghi nhật ký với tác nhân hệ thống, không thông báo, không toast, không hoàn tác. `updated_at` vẫn theo đồng hồ máy (CLD-07).
- Đổi lịch làm việc không đưa việc đã trôi ra khỏi Drift.
- Đổi lại quy tắc này thì phải sửa SRS mục 2.5, FR-DRIFT-27, 28 và các test case trôi ở `tests/drift.md` và `tests/xuyen-nhom.md` (TC-XN-08).

Chốt 03/12/2026 (nguồn: issue #13; mốc thứ hai duyệt ở #35).

Ghi chú 04/12/2026: khu Cần xử lý đã được thay bằng danh sách hôm nay ([ADR-0015](0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)). Ở ADR này, "người dùng còn thấy việc ở Cần xử lý" nay có nghĩa là việc còn hiện ké trong danh sách hôm nay; quy tắc trôi không đổi.

Ghi chú 04/12/2026: mốc đầu ngày đã bỏ ([ADR-0017](0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)). Ở ADR này, "mốc đầu ngày" nay là 00:00; quy tắc trôi không đổi.
