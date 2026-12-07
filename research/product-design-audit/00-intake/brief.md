# Brief: Snow Rise

**Phase:** 1 · Intake
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (phần sản phẩm lấy từ tài liệu dự án; phần founder và khách hàng còn thiếu)

---

Audit này đánh giá một dự án đã có tài liệu sản phẩm đầy đủ, không phải một ý tưởng thô. Phần sản phẩm lấy từ `context/CONTEXT.md`, `docs/product/PRD.md` và 28 ADR ở `docs/adr/`. Phần founder lấy từ hai vòng hỏi trong phiên 06/12/2026.

## 1. Ý tưởng

| Hạng mục | Nội dung |
|---|---|
| Sản phẩm | Snow Rise: app lập kế hoạch ngày và tuần, tagline "Every morning, a fresh start." |
| Vấn đề | Danh sách việc luôn dài hơn ngày; app năng suất thúc làm nhiều hơn nên việc lấn sang tối và cuối tuần; việc chưa xong bị coi là thất bại; thời gian cho đời sống không được lên kế hoạch nên bị hy sinh trước (PRD mục 1) |
| Giải pháp | Mục tiêu đứng đầu ngày; mỗi việc thuộc một channel (mảng đời); việc chưa xong trôi sang hôm khác hoặc vào Drift, không gạch đỏ, không streak; agent lập kế hoạch cùng người dùng (tuỳ chọn) |
| Nguồn gốc | Nỗi đau cá nhân của founder: làm việc cả 7 ngày, lập kế hoạch theo tuần, làm nhiều mảng cùng lúc |
| Đã có gì | PRD bản nháp, SRS, flow và FR của 10/12 nhóm tính năng, test case, 28 ADR, concept hình ảnh. Chưa có code chạy được (`context/CONTEXT.md`: "concept và prototype, chưa phát triển") |
| Hướng sau brainstorm | V0 + V1 + V7: Windows, local-first, tiếng Việt và giá Việt Nam trước, Miễn phí + Pro kèm mua một lần (`00-intake/brainstorm.md`) |

## 2. Founder

| Hạng mục | Nội dung |
|---|---|
| Nền tảng | **Chưa trả lời.** Repo cho thấy founder tự viết toàn bộ tài liệu sản phẩm và làm design trên Subframe [Assumption] |
| Đội | Một người (PRD mục 2: "chính người làm sản phẩm") |
| Thời gian, ngân sách | **Chưa trả lời** |
| Mục tiêu | **Side project có thể bán**: trước hết dùng cho mình, tín hiệu tốt thì bán |
| Lợi thế không công bằng | **Chưa trả lời.** Ứng viên: hiểu người dùng Việt, làm được design chất lượng cao [Assumption] |

## 3. Thị trường

| Hạng mục | Nội dung |
|---|---|
| Khách hàng lý tưởng | Người có quá nhiều việc, làm nhiều mảng cùng lúc (một hoặc vài công ty, dự án cá nhân, gia đình), khó cân bằng công việc với đời sống (PRD mục 2). Sau brainstorm: ưu tiên người Việt dùng Windows |
| Hiện họ làm gì | Chưa có dữ liệu từ founder; Wave 3 nghiên cứu |
| Đối thủ founder biết | Sunsama (PRD mục 1: "đã chiếm hình ảnh calm productivity") |
| Khu vực | Việt Nam trước, quốc tế sau khi có tiếng Anh |

## 4. Kinh doanh

| Hạng mục | Nội dung |
|---|---|
| Mô hình | Miễn phí + Pro, thêm lựa chọn mua một lần (V7) |
| Giá | Chưa có ý tưởng; Wave 3 (C2) đề xuất khoảng giá |
| Thành công 6, 12 tháng | **Chưa trả lời.** Tiêu chí xong của bản 1.0 hiện chỉ là founder dùng 2 tuần liền (PRD mục 3) |
| Lo lắng nhất | **Chưa trả lời** |

## 5. Ràng buộc

- Bản 1.0 không có server, không tài khoản, không telemetry ([ADR-0001](../../../docs/adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md)). Muốn đo chỉ số sử dụng phải mở lại ADR-0001.
- Agent cần người dùng tự có Claude Code và gói thuê bao Anthropic ([ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)).
- Thương hiệu: hiện đại, sang một chút, bo tròn; brand màu cam.
- Pháp lý: kiểm tra nhãn hiệu "Snow Rise" chưa làm (`context/CONTEXT.md` mục 3).

## 6. Khách hàng đã trò chuyện

Founder báo đã nói chuyện với **5+ người** về vấn đề này. **Chưa có chi tiết** (họ là ai, đang dùng gì, nói gì). Phase 3.7 cần chi tiết này để ghi lại theo mẫu phỏng vấn với nhãn `[Founder-reported]`. Không có chi tiết thì coi như 0 cuộc phỏng vấn đã ghi nhận.

## 7. Câu hỏi khó (chưa trả lời)

- Lập luận mạnh nhất chống lại Snow Rise là gì? Điều gì sẽ khiến founder dừng?
- Nếu Sunsama ra app Windows có offline và agent ngày mai thì sao? (Wave 2: Sunsama đã có app Windows và MCP chính chủ; chỉ chưa có offline.)

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện ở bước intake.

**Cờ vàng (Yellow Flags):**
- "Xây trong bí mật quá lâu": 12 nhóm tính năng Bắt buộc, trong đó 10 nhóm đã có FR và test case, trước khi có code hay người dùng thứ hai; bằng chứng khách hàng hiện chỉ là "5+ cuộc trò chuyện" chưa ghi lại.
- Thiếu thông tin về thời gian và ngân sách của founder, nên chưa đánh giá được độ khả thi của 12 nhóm Bắt buộc.

## Nguồn
- `context/CONTEXT.md`, `docs/product/PRD.md`, `docs/adr/0001…`, `docs/adr/0002…`
- Hai vòng hỏi founder trong phiên 06/12/2026
