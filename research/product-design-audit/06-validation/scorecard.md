# Bảng điểm

**Phase:** 8 · Validation
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (điểm dựa trên nghiên cứu; chưa có bằng chứng khách hàng)

---

Chấm cho câu hỏi founder đặt ra: **Snow Rise có đáng làm thành một side project bán được không**, với hướng V0 + V1 + V7 (Windows local-first, Việt Nam trước, có gói trọn đời).

| Chiều đánh giá | Điểm (1-10) | Lý do |
|---|---|---|
| Mức nghiêm trọng của vấn đề | **5** | Nỗi đau có thật: người Việt nói "quá tải, kiệt sức", productivity là nhóm có giữ chân kém nhất. Nhưng "không tội lỗi" là lý do mua yếu, và chưa có phỏng vấn nào ghi lại (`01-discovery/target-audience.md`) |
| Quy mô thị trường | **4** | TAM to-do/planner ~1,38 tỷ USD, nhưng phần Snow Rise chạm được nhỏ: Việt Nam kịch bản cơ sở ~31 triệu đồng năm 1. Với side project, trần thấp không chí mạng, nhưng chỉ trả lại thời gian founder từ năm 3 và khi có tiếng Anh (`05-financial/`) |
| Lợi thế cạnh tranh | **3** | Mọi khác biệt công nghệ đã có người làm: MCP (Sunsama, Todoist), MCP local + hoàn tác (dayGLANCE), offline mua một lần (Musli), goals-first local-first (Hyperfocus), mọi agent (Open Sunsama). TickTick có tiếng Việt, Windows, giá vùng. Còn lại định vị và thực thi (`competitor-landscape.md`) |
| Tính khả thi | **6** | Kỹ thuật vừa sức (Tauri, SQLite, không server); chi phí tiền mặt ~1–3 triệu đồng/năm; tài liệu sản phẩm rất kỹ. Nhưng chưa có code, 10–20 giờ/tuần, vòng lõi ước 4–6 tháng (`04-product/feature-prioritization.md`) |
| Độ rõ ràng của mô hình kinh doanh | **5** | Giá và gói rõ (Miễn phí + Pro, năm/trọn đời, VietQR + Store). Nhưng ARPU dưới ngưỡng cờ đỏ 5 USD/tháng, thu tiền VN không tự gia hạn, chưa ai đặt trước (`05-financial/revenue-model.md`) |
| Độ phù hợp founder-thị trường | **6** | Founder là người dùng mục tiêu (làm 7 ngày, nhiều mảng), viết tài liệu và làm design chất lượng cao, hiểu người dùng Việt. Nền tảng và lợi thế không công bằng chưa được founder xác nhận (`00-intake/brief.md`) |
| Thời điểm | **6** | Microsoft To Do khai tử 30/06/2027 và cửa sổ MCP local trên Windows là thật. Nhưng Snow Rise gần như không kịp cửa sổ To Do, và founder đã chọn bỏ nó (`industry-trends.md`) |
| **Tổng thể** | **5** | Trung bình 5,0. Không có lỗi chí mạng, nhưng chưa có tín hiệu mạnh nào được kiểm |

## Kết luận

**5/10: có lo ngại đáng kể. Chưa nên xây Snow Rise để bán cho tới khi qua thí nghiệm của tháng đầu.**

Theo thang của skill, 4–5 điểm nghĩa là chạy thí nghiệm trước khi cam kết. Ở đây việc đó cụ thể và rẻ: **phỏng vấn 10–15 người và mở đặt trước trọn đời trong 4 tuần tới**, trước dòng code đầu tiên (`../action-plan-30-days.md`). Cả hai tốn ~25 giờ và ~0,5 triệu đồng.

- **Nếu qua K1, K2, K3** (`kill-criteria.md`): điểm về vấn đề và mô hình kinh doanh lên ~7, tổng ~6 → **đi tiếp có điều kiện**: build vòng lõi 10 tính năng, beta 30 người, ra mắt tiếng Việt trên Microsoft Store.
- **Nếu trượt K1 hoặc K2**: dừng ý định bán. Snow Rise vẫn đáng làm như app cá nhân, ở phạm vi nhỏ nhất founder cần, không phải 12 nhóm Bắt buộc.

Điều sẽ làm điểm này sai: nếu 5+ cuộc trò chuyện founder đã có cho thấy người ta đang trả tiền cho cách xoay xở. Ghi chúng lại là việc đầu tiên.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Lợi thế cạnh tranh 3/10: không có khác biệt công nghệ bền.
- Chưa có bằng chứng khách hàng; mọi điểm đều dựa trên nghiên cứu bàn giấy.

**Cờ vàng (Yellow Flags):**
- Thang của Final Assessment Dashboard xếp 1–5 là NO-GO, còn thang trung thực của skill xếp 4–5 là "thử trước khi cam kết". Bảng điểm này theo thang thứ hai, vì chi phí thí nghiệm gần 0 và founder vẫn có app mình cần.

## Nguồn
- `01-discovery/` (mọi file tổng hợp), `02-strategy/`, `04-product/`, `05-financial/`, `06-validation/risk-analysis.md`, `kill-criteria.md`.
