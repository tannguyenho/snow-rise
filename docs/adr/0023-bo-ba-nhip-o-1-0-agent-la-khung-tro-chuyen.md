# Bỏ ba nhịp ở bản 1.0: agent là một khung trò chuyện, harness chỉ là hướng dẫn

Bản 1.0 không có Morning Rise, Snow Path hay Weekly Settle: không có nút bắt đầu nhịp, không có bước cố định, không có thẻ kế hoạch ngày, thẻ việc cần dời, thẻ tóm tắt hay nút Let it snow. Tab Agent là một khung trò chuyện tự do với lịch sử nhiều cuộc trò chuyện. **Harness** chỉ còn là hướng dẫn cho agent: cách dùng tool, cách giúp người dùng lập kế hoạch ngày, dời việc chưa xong, dọn Drift (theo quy tắc chọn việc Keep / Let go và xếp Nháp vào ngăn của `drift.md`) và tổng kết tuần, khi người dùng nhờ hoặc khi tới một lịch chạy ([ADR-0026](0026-lich-chay-va-ghi-nho-cua-agent.md)). Người dùng muốn trò chuyện được với agent trước; nhịp dẫn dắt là phần làm thêm ở bản sau.

## Các phương án đã cân nhắc

- **Giữ ba nhịp như ADR-0002, mỗi nhịp có bước cố định và thẻ duyệt:** bị loại. Người dùng muốn agent tự tư vấn theo thói quen và tự đặt lịch chạy, không đi theo một kịch bản cứng; nhịp cũng kéo theo thẻ, bước, bản ghi theo ngày và tuần, mốc đời sống, tức là nhiều phần phải làm trước khi chat được.
- **Giữ tên ba nhịp làm lịch chạy mặc định:** bị loại. Mới kết nối thì chưa có lịch chạy nào; agent đề xuất lịch theo thói quen của từng người.

## Hệ quả

- Bỏ khỏi 1.0: thẻ của agent, bản ghi theo ngày và theo tuần (điểm cân bằng 1–5, "Điều gì cho bạn năng lượng?"), mốc đời sống, toast nhắc nhịp. Ba cái tên còn trong `CONTEXT.md` như ý tưởng sau 1.0.
- Không có agent, app vẫn dùng đủ như ADR-0002; Keep / Let go chỉ còn do agent hỏi trong chat, người dùng không có agent thì tự xoá việc ở Drift.
- Tool đánh dấu Keep và trường "thời điểm Keep" vẫn giữ, để agent không hỏi lại việc vừa Keep trong 4 tuần.

Chốt 05/12/2026 (nguồn: issue #18, Q10, Q11). Thay phần "ba nhịp" của [ADR-0002](0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md).

Ghi chú 05/12/2026: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần quay lại ở 1.0 dưới dạng thông báo, không phải nhịp; bấm Nhắc cuối ngày hay cuối tuần thì agent tổng kết trong một cuộc mới ([ADR-0028](0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md), #21). Câu "toast nhắc nhịp" trong phần Hệ quả chỉ còn đúng theo nghĩa không có nhịp.
