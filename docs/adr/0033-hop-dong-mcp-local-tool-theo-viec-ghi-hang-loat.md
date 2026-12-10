# Hợp đồng MCP local: tool chia theo việc người dùng giao, một lời gọi ghi nhiều đối tượng và được hết hoặc không gì

MCP local có khoảng 20 tool, chia theo việc người dùng giao cho agent: lập kế hoạch ngày hay tuần, dọn Drift, tổng kết, thêm và sửa việc theo lời nói, trả lời câu hỏi về dữ liệu, ghi nhớ, lịch chạy, mục tiêu. Tool không chia theo từng nút trên giao diện. Việc chính là lập kế hoạch ngày, nên một tool đọc trả đủ một khoảng ngày trong một lần gọi: việc, việc hiện ké, timebox, giờ bận, giờ làm, tổng Kế hoạch và Thực tế. Tool ghi nhận nhiều đối tượng một lần, vì việc hàng loạt là việc của agent (#15). Một lời gọi là một transaction: có một đối tượng vi phạm luật thì không ghi gì, và lỗi chỉ rõ đối tượng nào sai, sai luật gì.

Khi phải đánh đổi, thứ tự ưu tiên là agent ít sai, rồi ít tốn quota, rồi lượt nhanh. Tool đọc chỉ trả những trường cần cho câu hỏi. Tool nói giờ địa phương theo timezone hiện tại (ngày `2026-12-10`, thời điểm `2026-12-10T09:00`), không nói UTC; tiến trình chính tự đổi khi lưu. ID là UUID đầy đủ.

Hợp đồng là MCP thuần, không dùng gì riêng của Claude Code, để sau 1.0 agent khác dùng lại được. Phần riêng của Claude Code, như dừng lượt sau câu hỏi, nằm ở app. Hợp đồng không hứa tương thích giữa các phiên bản, vì app và MCP luôn cập nhật cùng nhau ([ADR app 0002](../../apps/docs/adr/0002-mcp-local-la-chinh-binary-co-co-mcp.md)).

`docs/product/mcp-local.md` là nguồn duy nhất của hợp đồng. Mô tả tool trong file chính là chữ đưa vào code và chữ mô hình đọc, viết bằng tiếng Anh. Phần giải thích cho người đọc (luật, lỗi, ví dụ) viết bằng tiếng Việt.

## Phạm vi

Agent làm được mọi thứ người dùng làm được ([ADR-0025](0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)), kể cả subtask, thứ tự trong ngày hay ngăn, lặp lại và bản ghi thời gian. Có ba ngoại lệ:

- Chạy hay dừng timer: timer đo việc người dùng đang làm, agent bấm thay thì số đo sai. Agent ghi bản ghi thời gian khi người dùng kể lại.
- Nhân bản: tạo việc mới thay được.
- Xoá mục tiêu: mục tiêu bị xoá không vào thùng rác mà bị purge sau 30 ngày (FR-MT-35), nên xoá gần như là xoá vĩnh viễn. Agent hoàn thành mục tiêu là đủ.

## Các phương án đã cân nhắc

- **Một tool cho mỗi nút trên giao diện:** bị loại. Thành vài chục tool, mỗi việc tốn nhiều vòng gọi, và mô hình dễ chọn nhầm tool.
- **Ghi phần đúng, bỏ phần sai:** bị loại. Mô hình phải đọc kỹ xem phần nào đã vào, và kế hoạch một ngày dễ bị xếp dở dang.
- **ID ngắn:** bị loại. Phần đầu của UUIDv7 là thời điểm tạo nên cắt ngắn dễ trùng, còn dịch qua lại giữa ID ngắn và ID thật thêm một chỗ sai.

## Hệ quả

- Bật, đổi hay dừng lặp tính là đổi việc gốc trong khối Đã thay đổi. Hoàn tác dòng đó thì quy tắc lặp về như cũ, các lần lặp agent làm sinh ra bị gỡ, các lần bị bỏ được khôi phục. Bảng `agent_change` không thêm loại đối tượng.
- Việc agent tạo mà không chọn channel thì theo luật tự chọn theo tiêu đề, như khi người dùng tạo.
- Lỗi của tool ghi có mã ổn định, để test bằng agent giả kiểm được.

Chốt 10/12/2026 (nguồn: issue #24, vòng 1 Q1–Q5, vòng 2 Q6–Q9, Q13, Q14).
