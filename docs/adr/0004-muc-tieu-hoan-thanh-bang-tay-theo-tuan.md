# Mục tiêu chỉ hoàn thành bằng tay, không có ngày đích, xem theo tuần

Mục tiêu kéo dài nhiều tuần, và người dùng thêm việc vào nó dần dần. Vì vậy **chỉ người dùng mới đánh dấu được mục tiêu Hoàn thành**: mục tiêu không tự hoàn thành khi mọi việc đã xong, và người dùng hoàn thành được ngay cả khi còn việc chưa xong. Cảm giác thành công đến từ chính cú bấm đó. Mục tiêu không có hạn chót hay ngày đích. Nó chỉ có một **tuần bắt đầu**, quyết định mục tiêu hiện ra từ tuần nào. Thời gian kế hoạch và thực tế của mục tiêu luôn suy ra từ các việc gắn với nó, không nhập riêng và không lưu (CLD-10).

## Các phương án đã cân nhắc

- **Tự hoàn thành khi mọi việc đã xong** (chốt ở #6): bị loại vì hai lý do.
  - Xong đợt việc đầu tiên là mục tiêu tự đóng rồi biến khỏi Hôm nay, trong khi người dùng chưa kịp thêm việc tiếp theo.
  - Việc lặp được sinh trước 14 ngày, nên mục tiêu có việc lặp sẽ không bao giờ tự đóng được.
- **Ngày đích hoặc hạn chót cho mục tiêu:** bị loại. Có ngày đích thì sẽ có cảm giác "chưa đạt", trái với tinh thần không mang cảm giác nợ nần; #6 cũng đã bỏ trạng thái Chưa đạt.
- **Số đếm hoặc thanh tiến độ "3/5 việc":** bị loại. Việc lặp làm con số phình ra ("2/16") và tạo áp lực. Thay vào đó, mục tiêu hiện tổng thời gian và thời gian thực tế theo từng ngày trong tuần.
- **Chỉ có tab Mục tiêu ở thanh bên của Hôm nay, bỏ cột mục tiêu:** bị loại. Cột chỉ hiện tên và trạng thái, còn tab hiện card có việc và thời gian. Hai mức chi tiết khác nhau, nên đây là **ngoại lệ có chủ đích của nguyên tắc thanh bên** (#13).

## Hệ quả

- Mục tiêu đã hoàn thành vẫn chọn được trong dropdown Mục tiêu của việc (xếp dưới cùng). Gắn một việc vào nó thì mục tiêu tự mở lại. Lần lặp do series tự sinh không mở lại mục tiêu.
- Agent chỉ đánh dấu xong hoặc mở lại mục tiêu khi người dùng yêu cầu.
- Định nghĩa **Thời gian thực tế** được làm rõ cho mọi số tổng kết, không chỉ của mục tiêu: việc đã xong mà chưa có bản ghi thì lấy Kế hoạch, việc chưa xong mà chưa có bản ghi thì tính 0. Nếu không làm vậy, tổng thực tế của mục tiêu sẽ tính cả những việc chưa ai làm.
- Tab Mục tiêu xem theo tuần. Tuần W hiện các mục tiêu có tuần bắt đầu không muộn hơn W, và chưa hoàn thành hoặc hoàn thành từ tuần W trở về sau. Vì vậy xem lại một tuần đã qua vẫn thấy những mục tiêu đang theo đuổi lúc đó.
- Đảo lại quyết định này, ví dụ thêm tự hoàn thành hoặc ngày đích, thì phải viết lại flow, test và design của cả nhóm Mục tiêu, cùng phần điểm lại mục tiêu ở Weekly Settle.

Chốt 03/12/2026 (nguồn: issue #14).

Ghi chú 05/12/2026: agent hoàn thành và mở lại mục tiêu khi người dùng yêu cầu hoặc đã dặn (lời nhắn của lịch chạy, ghi nhớ), app không chặn thêm ([ADR-0025](0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)). Weekly Settle bị bỏ ở 1.0 ([ADR-0023](0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)). Mục tiêu vẫn không tự hoàn thành.
