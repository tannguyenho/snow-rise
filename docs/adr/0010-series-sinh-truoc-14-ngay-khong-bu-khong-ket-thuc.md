# Việc lặp: series sinh trước lần thật trong 14 ngày, không sinh bù, không có điều kiện kết thúc

Mỗi việc lặp là một **series** gồm quy tắc, mẫu và các **lần** là việc thật lưu trong dữ liệu. App sinh lần cho mọi ngày gốc từ hôm nay tới hết 14 ngày sau hôm nay. Ngày gốc xa hơn chỉ hiện là **lần dự kiến**: suy ra lúc vẽ, không lưu, không bấm được. App sinh lần khi mở app, khi qua mốc đầu ngày và ngay sau mỗi thao tác trên series. Bước sinh **không sinh bù** cho ngày đã qua, và chạy lại bao nhiêu lần cũng cho cùng kết quả.

Series không có điều kiện kết thúc (sau N lần, tới ngày X). Muốn ngừng thì dùng Dừng lặp. **Series đã dừng không bật lại được**: "Lặp lại…" trên một lần của nó tạo series mới, lấy lần đó làm lần đầu.

Chọn lần thật để mỗi lần là một việc như mọi việc khác: Bảng tuần này và tuần sau hiện đủ lần lặp, người dùng sửa, dời, hẹn giờ và xong từng lần mà không cần nhánh xử lý riêng. Mốc 14 ngày đủ cho hai tuần trên Bảng, và ít hơn 60 ngày của bản cũ. Nhờ vậy khi đổi series có ít lần thật phải sửa, và ít timebox lập lịch cứng phải đẩy lên Google.

## Các phương án đã cân nhắc

- **Lần ảo, tính từ quy tắc lúc hiện:** bị loại. Sửa riêng, dời hay xong một lần đều phải biến lần ảo thành lần thật, nên vẫn cần mọi quy tắc của lần thật mà lại có thêm một kiểu dữ liệu.
- **Sinh trước 60 ngày** (bản cũ): bị loại. Đổi quy tắc thì phải bỏ hoặc tách nhiều lần hơn, và lịch Google đầy timebox của hai tháng tới.
- **Sinh bù khi mở app sau nhiều ngày tắt:** bị loại. App tắt cả tuần mà mở lên thấy một chồng lần lặp chưa làm thì sinh cảm giác nợ nần. Lần đã sinh trước đó mà không làm thì thành lần bỏ lỡ (#7).
- **Điều kiện kết thúc:** để sau 1.0. Dừng lặp đã đủ cho bản 1.0.
- **Bật lại series đã dừng:** bị loại. Lúc dừng, các lần từ ngày mai đã bị bỏ hoặc tách khỏi series. Bật lại thì phải gộp ngược chúng vào, và phải đoán quy tắc nào áp cho khoảng thời gian đã dừng.

## Hệ quả

- **Dữ liệu:** mỗi cặp (series, ngày gốc) có nhiều nhất một lần còn sống (CLD-09). Ràng buộc chỉ tính lần chưa có `deleted_at`. Ngày gốc của lần bị xoá hoặc bị tách thành **ngày ngoại lệ**, để lần sinh sau không tạo trùng.
- **Phạm vi sửa series:** mọi thao tác series chỉ đụng các lần chưa xong có ngày gốc từ ngày mai trở đi. Đổi quy tắc thì bỏ lần chưa ai đụng tới mà không khớp, và tách lần đã sửa riêng hoặc đã dời mà ngày gốc không còn khớp thành việc thường.
- **Lần không vào Drift** (#7). Logic nghiệp vụ chặn ở mọi đường: kéo, phím D, MCP, "Đưa tất cả vào Drift". Thay vào đó có "Bỏ lần này".
- **Mục tiêu:** vì luôn có lần lặp sinh trước, mục tiêu không tự hoàn thành được (ADR-0004).
- **Đổi ý sau này:** chuyển sang lần ảo hoặc đổi mốc 14 ngày thì phải viết lại bước sinh, bước dọn và các thao tác series, cùng test của nhóm Việc và các test xuyên nhóm liên quan (TC-XN-08, TC-XN-11).

Chốt 02–03/12/2026 (nguồn: issue #12, Q14–Q20, Q51–Q53, Q55).

Ghi chú 04/12/2026: thao tác "Đưa tất cả vào Drift" ở khu Cần xử lý đã bị bỏ cùng khu đó ([ADR-0015](0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)). Lần lặp vẫn không vào Drift qua mọi đường còn lại, kể cả thao tác hàng loạt của agent.

Ghi chú 04/12/2026 (#16, Q56): lần dự kiến vẫn suy ra lúc vẽ và không lưu, nhưng **hiện giống hệt lần đã sinh**. Series có "Vào lúc" thì lần dự kiến là block đặc như timebox đã đặt. Lần dự kiến tính vào tổng và thanh tiến độ của ngày, và nằm trong hàng timebox tạm nếu chưa có giờ. Khi người dùng thao tác lên một lần dự kiến (mở, kéo, xong), app sinh ngay lần đó thành việc rồi xử lý như việc thường. Thay câu "không bấm được" ở trên. "Khi qua mốc đầu ngày" nay là lúc sang ngày mới (00:00, [ADR-0017](0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)).
