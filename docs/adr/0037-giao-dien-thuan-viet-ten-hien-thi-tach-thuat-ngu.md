# Giao diện thuần Việt, tên hiển thị tách khỏi thuật ngữ chuẩn, agent không có tên riêng

Tài liệu và code gọi các khái niệm bằng thuật ngữ chuẩn trong `context/GLOSSARY.md`: Drift, timebox, series, Keep / Let go. Người dùng 1.0 là người Việt bận rộn. Snow Rise muốn họ chậm lại và nhẹ đầu, nên chữ trên giao diện phải là chữ họ dùng hằng ngày. Vì vậy giao diện thuần Việt, và mỗi khái niệm có một **tên hiển thị** riêng, ghi ở `design/.rules/UX-WRITING.md`:

| Thuật ngữ chuẩn | Trên giao diện |
|---|---|
| task | việc |
| Drift | Lưu trữ |
| timebox | khung giờ |
| series | không gọi tên, nói bằng chữ "lặp" ("Lặp lại", "Dừng lặp") |
| instance | lần |
| Keep / Let go | Giữ lại / Cho qua |

Chỉ hai chữ tiếng Anh được giữ: "channel" (hiện khắp nơi dưới dạng `#Gia đình` nên tự giải thích) và "agent" (người dùng tự cài Claude Code nên quen chữ này).

Agent không có tên riêng ở 1.0. Giao diện gọi là "agent". Agent xưng "mình" và gọi người dùng là "bạn", khác với giọng không xưng của phần còn lại của giao diện. Agent thật ra là Claude Code của chính người dùng ([ADR-0002](0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)). Một tên như "Sunny" sẽ làm agent trông như nhân vật do Snow Rise sở hữu, rồi người dùng khó hiểu vì sao phải tự cài Claude Code.

## Các phương án đã cân nhắc

- **Giữ tiếng Anh theo `DESIGN-GUIDELINE.md` cũ** (task, backlog, rollover, timebox, series): bị loại. Nó ngược với glossary, và chữ công sở đọc nặng hơn chữ thường ngày.
- **Đặt tên khái niệm theo ẩn dụ tuyết** (Drift thành "Tuyết trôi"): bị loại. Người mới phải học nghĩa từng tên. Ẩn dụ chỉ dùng ở năm khoảnh khắc không cần thao tác, liệt kê trong `UX-WRITING.md`.
- **Đổi Drift thành "Để sau" hay "Hàng chờ"** vì "lưu trữ" gợi nghĩa cất đi: người dùng chọn giữ "Lưu trữ".
- **Gọi agent bằng một tên riêng (Sunny):** bị loại, lý do ở trên. Có thể thêm tên khi app có agent của riêng mình.

## Hệ quả

- Hai bộ từ cùng tồn tại: viết tài liệu và code thì dùng thuật ngữ chuẩn, viết chữ giao diện thì dùng tên hiển thị. Glossary ghi tên hiển thị ở từng mục.
- Agent đọc dữ liệu MCP, vốn dùng thuật ngữ chuẩn. Harness phải đưa bảng tên hiển thị cho agent ở mỗi lượt, nếu không agent sẽ nói "Drift", "timebox" với người dùng. Harness lấy bảng này từ file ngôn ngữ (ADR app 0013), không chép tay.
- Mục Giọng văn của `DESIGN-GUIDELINE.md` chuyển sang `UX-WRITING.md`. Các câu chữ trong `features/` đang trái luật (chấm than, emoji, "task", "timebox", "series", "Keep / Let go") được sửa ở ticket viết tài liệu của #25.

Chốt 11/12/2026 (nguồn: issue #25, vòng 1 Q2, Q4, Q5; vòng 2 Q7 đến Q13). Thay quyết định O-17 "series giữ nguyên trên giao diện".

Ghi chú 14/12/2026: đặt tên cho các chữ tiếng Anh còn sót trên giao diện (#100). Danh sách chữ tiếng Anh được giữ không đổi. Subtask là "bước", timer là "bấm giờ" (chỉ dùng như động từ). Chữ kỹ thuật (widget, file, quota, context, skills, app) không có tên mới: giao diện gọi tên vật người dùng nghĩ tới hoặc viết lại câu, vd. "Chọn bản sao lưu…", "Hết giới hạn dùng tới 14:30", "Cuộc này đầy 42%", "Lượt bị ngắt vì Snow Rise đã thoát". Tên riêng của sản phẩm khác (tên model, tên skill) giữ nguyên. Chi tiết: [`UX-WRITING.md`](../../design/.rules/UX-WRITING.md).
