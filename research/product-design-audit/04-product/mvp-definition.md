# Định nghĩa MVP

**Phase:** 6 · Product
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–Thấp (phạm vi dựa trên PRD và nghiên cứu; giả thuyết chưa kiểm)

---

## Hiện trạng

PRD bản 1.0 (`docs/product/PRD.md` mục 4) có **12 nhóm Bắt buộc**. 10 nhóm đã có flow, FR và test case: khoảng **404 FR** (Việc 76, Agent 54, Windows 41, Mục tiêu 38, Bảng và Lịch 38, Thông báo 38, Drift 33, Tập trung 33, Google Calendar 28, Hôm nay 25). Còn Cài đặt và onboarding (#22), Dữ liệu (#23) chưa viết. Chưa có code. Tiêu chí xong của PRD là founder dùng liên tục 2 tuần.

Research Gate (`01-discovery/research-gate.md`) đặt điều kiện 2: **cắt bản 1.0 thành một vòng lõi ra được trong vài tháng**. File này đề xuất vòng lõi đó. Nó **không tự sửa PRD**; muốn áp dụng thì founder chốt và ghi ADR.

## Giả thuyết cốt lõi

> **Người Việt làm nhiều mảng việc trên laptop Windows sẽ dùng một app lập kế hoạch ngày gọn, bằng tiếng Việt, có mục tiêu ở đầu ngày và việc dở tự trôi, ít nhất 3 ngày mỗi tuần trong 4 tuần, và ít nhất 3% trong số đó trả tiền gói năm hoặc trọn đời.**

Ba phần con, kiểm riêng được:
1. **Dùng hằng ngày** (giữ chân): vòng Hôm nay + mục tiêu + việc dở trôi đủ giá trị để quay lại.
2. **Chỉ desktop là đủ** khi kế hoạch hiện trên Google Calendar ở điện thoại.
3. **Trả tiền**: tiện ích Windows và kết nối ở Pro đủ lý do để trả 399.000đ/năm.

Agent **không** nằm trong giả thuyết của MVP: theo Phase 3–4, agent không phải lý do mua chính, nhóm dùng được rất nhỏ ở VN, và có rủi ro nền tảng cao.

## Tính năng bắt buộc (vòng lõi)

| # | Tính năng | Lấy từ nhóm PRD | Cắt gì so với PRD | Nỗi đau giải |
|---|---|---|---|---|
| 1 | **Việc**: tạo, sửa, xoá, hoàn tác; ngày dự định, kế hoạch (thời lượng), channel, mục tiêu, priority | Việc | Tạm bỏ: việc lặp lại, subtask, hạn chót, thùng rác có màn riêng | P3 |
| 2 | **Hôm nay**: mục tiêu ở đầu, danh sách chưa xong / đã xong, việc dở hiện ké | Hôm nay | Giữ gần như nguyên | P2, P8 |
| 3 | **Mục tiêu**: tạo, kéo dài nhiều tuần, hoàn thành bằng tay, card có việc | Mục tiêu | Tạm bỏ tab xem theo tuần chi tiết | P8 |
| 4 | **Drift**: việc dở trôi vào sau 4 ngày làm việc; danh sách chờ | Drift | Giảm 6 ngăn xuống 2 (Nháp, Một ngày nào đó) hoặc một danh sách có sắp xếp [Opinion] | P1, P2 |
| 5 | **Channel**: bảng 12 màu, thêm, sửa, xoá | Việc, Cài đặt | — | P8 |
| 6 | **Bảng tuần**: kéo việc vào các ngày trong tuần | Bảng và Lịch | Tạm bỏ màn Lịch theo giờ (timeline) | Founder lập kế hoạch theo tuần và làm 7 ngày |
| 7 | **Windows**: cửa sổ không thanh tiêu đề, khay, chạy nền, Thêm việc nhanh bằng phím toàn cục | Windows | Tạm bỏ widget, phím timer | P3, nhu cầu nhắc trên desktop (Voz) |
| 8 | **Google Calendar**: xem sự kiện; đẩy timebox sang lịch "Snow Rise" | Google Calendar | Giữ vòng đời lịch; có thể bỏ ↻ từng khối | Lối thoát mobile |
| 9 | **Dữ liệu**: tự sao lưu, xuất, nhập, khôi phục | Dữ liệu | Viết FR tối thiểu (#23 chưa có) | P6; tiêu chí xong #3 của PRD |
| 10 | **Onboarding tối thiểu + Cài đặt**: giờ làm, channel, kết nối lịch | Cài đặt và onboarding | Viết FR tối thiểu (#22 chưa có) | — |

## Tính năng nên có (bản 1.1, không phải 1.0)

- **Agent** trên Claude Code (54 FR): giữ nguyên thiết kế, ra như gói Pro cho người dùng sớm. Trước khi ra: thêm lớp "nguồn AI" và đường lui API key của người dùng (`01-discovery/market-analysis.md`).
- **Chế độ tập trung và timer**, widget desktop.
- **Thông báo**: Nhắc đầu ngày, cuối ngày, Việc tới giờ.
- **Việc lặp lại, subtask, hạn chót.**
- **Màn Lịch theo giờ**, Drift đủ 6 ngăn.
- **Trình nhập từ Microsoft To Do, Todoist, Google Tasks**, khi Microsoft công bố định dạng xuất.
- **Thanh toán và gói Pro** (cần cho việc bán, không cần cho việc founder tự dùng; có thể ra cùng 1.0 nếu kịp).

## Rõ ràng nằm ngoài phạm vi

Giữ nguyên danh sách Sau 1.0 của PRD mục 7 (Sun Arc, sức chứa, thanh cân bằng, các khoảnh khắc có dẫn dắt, Mica, mobile, cloud, tài khoản, tiếng Anh, Outlook…), thêm:
- **Nhập việc bằng giọng nói** (đòn bẩy chuyển đổi của Todoist Ramble, nhưng tốn công; cân nhắc sau khi có giữ chân).
- **App mobile** (thay bằng Google Calendar; xem lại nếu bỏ app ở tuần 2 cao).
- **List chung với gia đình** (người dùng To Do cần, nhưng ngược với kiến trúc một người một máy).

## Tiêu chí thành công

| Câu hỏi | Chỉ số | Ngưỡng đạt | Ngưỡng dừng, nghĩ lại |
|---|---|---|---|
| Founder dùng được không | Founder dùng làm app chính | 2 tuần liền (tiêu chí PRD) | Quay lại app cũ trong 2 tuần |
| Người dùng có quay lại không | Beta dùng ≥3 ngày tuần đầu | ≥60% | <30% |
| | Còn dùng ở tuần 4 | ≥25% | <10% |
| Chỉ desktop có đủ không | Lý do bỏ app trong khảo sát thoát | "Không có mobile" <30% lý do | >50% lý do |
| Có trả tiền không | Đặt trước trọn đời (trước ra mắt) | ≥5 đơn có trả tiền | 0 đơn sau 50 người ghé landing qua kênh cộng đồng |
| | Chuyển đổi Miễn phí → trả tiền sau 6 tháng | ≥3% | <1% |

Không có telemetry ([ADR-0001](../../../docs/adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md)): đo giữ chân bằng khảo sát beta và một bộ đếm cục bộ người dùng tự gửi, hoặc mở lại ADR-0001 cho số đo ẩn danh tối thiểu. Đây là một quyết định founder cần đưa ra trước beta.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không có telemetry thì không đo được giữ chân, chỉ số quan trọng nhất của MVP.
- Vòng lõi vẫn khoảng 8–10 nhóm tính năng thu gọn; với một người làm, "vài tháng" là giả định chưa kiểm.

**Cờ vàng (Yellow Flags):**
- Cắt agent khỏi 1.0 đi ngược khác biệt #1 hiện ghi ở `context/CONTEXT.md`; cần founder chốt bằng ADR.
- Hai nhóm Dữ liệu, Cài đặt và onboarding chưa có FR.
- Google Calendar giữ ở vòng lõi kéo theo xác minh OAuth (≥6 tuần).

## Nguồn
- `docs/product/PRD.md`, `docs/product/features/*.md` (đếm FR 06/12/2026); `01-discovery/target-audience.md`, `market-analysis.md`, `research-gate.md`; `02-strategy/business-model.md`, `go-to-market.md`.
