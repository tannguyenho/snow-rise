# Ngày đã qua nhận việc thả vào để log; việc thả vào thành Hoàn thành

Ở mọi chỗ hiện một ngày (cột Bảng; danh sách của Hôm nay khi xem ngày đã qua; tab Hôm nay; tab Lịch; màn Lịch, kể cả kiểu xem Tháng), ngày đã qua:
- **mờ một bậc**: chữ, card, thứ và ngày, thanh tiến độ;
- **giữ nguyên layout**: `+ Thêm việc` vẫn hiện nhưng bị disable;
- **nhận việc thả vào**.

Việc thả vào một ngày đã qua **thành Hoàn thành ở ngày đó**:
- thả vào một giờ thì timebox đã đặt nằm đúng chỗ thả, và thời điểm hoàn thành là cuối timebox;
- thả vào danh sách thì thời điểm hoàn thành là 23:59 của ngày đó.

Thực tế tính theo quy tắc cũ. Có toast Hoàn tác. Lần lặp cũng vậy.

Kéo một việc **đã xong**:
- sang một ngày đã qua khác thì vẫn là xong ở ngày mới;
- sang hôm nay hay một ngày tương lai thì thành **chưa xong**, hiểu là làm lại việc đó.

Thay hai quy tắc cũ: "ngày đã qua không nhận việc thả vào" (#13, #15) và "việc Hoàn thành không kéo sang ngày khác được" (#15). Cũng thay quyết định ẩn `+ Thêm việc` ở ngày đã qua (#15).

Chọn vậy vì người dùng muốn dữ liệu chính xác: việc đã làm mà quên ghi thì thả vào đúng ngày, đúng giờ là xong. Vì mục đích là log, việc thả vào thành xong luôn, để không dính vào danh sách hôm nay. Nếu nó thành việc dở với ngày dự định đã qua, nó sẽ hiện ké ở hôm nay, và nếu ngày đó xa hơn 4 ngày làm việc thì còn trôi vào Drift ngay đêm đó.

## Các phương án đã cân nhắc

- **Ngày đã qua không nhận thả** (#13, #15): bị loại, vì không có cách log việc đã làm.
- **Thả vào ngày đã qua thì việc thành việc dở ở ngày đó:** bị loại, vì việc hiện ké lại ở hôm nay và có thể trôi vào Drift ngay.
- **Ẩn `+ Thêm việc` ở ngày đã qua** (#15): bị loại, vì làm vỡ layout khi cuộn Bảng. Disable thì giữ được layout.

## Hệ quả

- Ở ngày đã qua, timebox vẫn kéo đổi giờ, co mép dưới, và kéo sang ngày khác được, theo quy tắc kéo việc ở trên.
- Phải sửa FR-HN-24 (tab Lịch ở ngày đã qua), FR-DRIFT-11 (tab Hôm nay và tab Lịch ở màn Lưu trữ), FR-HN-23 (việc Hoàn thành không kéo sang ngày khác), quy tắc ẩn `+ Thêm việc` ở `features/hom-nay.md`, và các test liên quan.

Chốt 04/12/2026 (nguồn: issue #16, Q3, Q18, Q52, Q57–Q59).
