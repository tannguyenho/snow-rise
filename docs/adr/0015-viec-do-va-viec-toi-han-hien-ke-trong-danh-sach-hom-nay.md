# Việc dở và việc tới hạn hiện ké trong danh sách hôm nay, dữ liệu giữ nguyên

Màn Hôm nay không có khu Cần xử lý. Danh sách hôm nay gồm việc có ngày dự định hôm nay, cộng thêm việc dở và việc chưa xong có hạn chót hôm nay hoặc đã qua mà chưa xếp vào hôm nay, kể cả việc đang ở Drift hay ở một ngày sau. Các việc thêm vào chỉ **hiện ké**: ngày dự định hoặc ngăn Drift giữ nguyên, và chúng đứng đầu nhóm chưa xong, việc cũ nhất ở trên. Việc dở không có dấu gì riêng; việc quá hạn có tag "Quá hạn"; việc ở Drift giữ nhãn "Lưu trữ · <ngăn>". Người dùng kéo đổi chỗ (kể cả Alt+↑ ↓), bấm bắt đầu tập trung hay sửa Kế hoạch / Thực tế của một việc hiện ké thì việc được xếp vào hôm nay, nằm theo chỗ thả nếu kéo và giữ vị trí nếu không, không toast, Ctrl+Z hoàn tác được; phím T cũng xếp vào hôm nay và có toast. Giao diện không có thao tác hàng loạt cho các việc này; chỉ agent làm hàng loạt. Quyết định này thay khu Cần xử lý của #7.

Chọn vậy vì người dùng muốn một danh sách duy nhất, không phải quyết thêm một khu riêng mỗi sáng. Đồng thời mọi quy tắc của #7 vẫn đúng, vì dữ liệu không đổi: số ngày bị hoãn, trôi vào Drift sau ngày thứ 4 (ADR-0007), lần bỏ lỡ của instance, và việc ứng viên của Morning Rise.

## Các phương án đã cân nhắc

- **Khu Cần xử lý riêng ở đầu màn** (#7): bị loại. Khu này có nút đưa từng việc hoặc tất cả vào hôm nay, dời hay cho vào Drift. Như vậy người dùng phải quyết thêm một khu nữa, và thêm các thao tác hàng loạt mà người dùng không cần.
- **Tự dời (Rollover):** tới mốc đầu ngày, app đổi ngày dự định của việc dở sang hôm nay. Bị loại vì đi ngược #7. Số ngày bị hoãn sẽ phải đếm từ lần cuối người dùng tự xếp việc, không còn suy ra từ ngày dự định. Instance cần quy tắc riêng, nếu không thì lần cũ và lần mới cùng nằm ở hôm nay. Nhật ký cũng sẽ đầy những dòng dời do hệ thống ghi.

## Hệ quả

- Một việc dở xuất hiện ở hai chỗ: cột ngày dự định của nó trên Bảng, và danh sách hôm nay. Xem một ngày khác hôm nay thì không có việc hiện ké.
- Việc dở đang hiện trong danh sách hôm nay vẫn tự trôi vào Drift sau ngày thứ 4, nên sẽ im lặng biến khỏi danh sách. Đó là cách "trôi nhẹ nhàng" có chủ đích của ADR-0007.
- Việc quá hạn bị dời sang ngày sau hay cho vào Drift thì vẫn hiện ké ở hôm nay, cho tới khi được xếp vào hôm nay, xong, bị xoá hoặc đổi hạn chót.
- Thanh tiến độ và tổng Kế hoạch của ngày tính cả việc hiện ké. Thực tế chỉ tính bản ghi thuộc ngày đó.
- Đổi lại quyết định này thì phải sửa glossary (**Danh sách hôm nay**, **Việc dở**, **Hạn chót**), `features/hom-nay.md`, FR-VIEC-43, FR-VIEC-44, FR-DRIFT-25 và các test có nhắc Cần xử lý.

Chốt 04/12/2026 (nguồn: issue #15, Q4–Q7, Q17, Q18).

Ghi chú 04/12/2026 (#16, [ADR-0020](0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md)): trên Bảng, cột hôm nay là danh sách hôm nay và mỗi việc chỉ có một dòng. Vì vậy việc dở hiện ké ở cột hôm nay **không** hiện ở cột ngày dự định cũ, thay ý "xuất hiện ở hai chỗ" ở mục Hệ quả. Màn Hôm nay khi xem ngày đã qua vẫn hiện việc dở ở ngày của nó. "Mốc đầu ngày" nay là 00:00 ([ADR-0017](0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)).

Ghi chú 04/12/2026 (#51, điểm 54 của `docs/product/features/bang-va-lich.md`): việc tới hạn có ngày dự định sau hôm nay **không** hiện ké; nó chỉ nằm ở ngày đó. Lý do: trên Bảng, kéo một việc tới hạn từ cột hôm nay sang cột sau mà dòng việc vẫn đứng yên ở cột hôm nay thì người dùng thấy như không có gì xảy ra. Ghi chú này thay ý "hay ở một ngày sau" ở đoạn đầu và ý "bị dời sang ngày sau … vẫn hiện ké" ở mục Hệ quả. Việc tới hạn ở Drift vẫn hiện ké.
