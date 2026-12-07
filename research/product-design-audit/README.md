# Snow Rise: audit sản phẩm

**Phase:** Tổng kết
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình về thị trường và đối thủ; Thấp về khách hàng và tài chính

---

## Tổng quan

Snow Rise là app lập kế hoạch ngày cho Windows (Tauri + React, dữ liệu SQLite trên máy, Google Calendar, agent chạy trên Claude Code của người dùng). Dự án có tài liệu rất kỹ (PRD 12 nhóm Bắt buộc, ~404 FR, 28 ADR) nhưng chưa có code và chưa có phỏng vấn nào được ghi lại. Audit này chạy skill `product-design` (Full · Standard, 11 agent nghiên cứu) để trả lời: **Snow Rise có đáng làm thành một side project bán được không?** Hướng được chọn sau brainstorm: Windows local-first (V0), Việt Nam trước (V1), có gói trọn đời (V7).

**Kết luận: 5/10, có lo ngại đáng kể. Chưa xây để bán cho tới khi qua thí nghiệm tháng đầu** (`06-validation/scorecard.md`). Thí nghiệm rẻ: phỏng vấn 10–15 người và mở đặt trước trọn đời, ~25 giờ và ~0,5 triệu đồng, trước dòng code đầu tiên.

## Phát hiện chính

1. **Không còn khác biệt về công nghệ.** MCP (Sunsama, Morgen, Todoist), MCP local + hoàn tác trên Windows (dayGLANCE), desktop offline mua một lần (Musli), goals-first local-first (Hyperfocus), "chạy với mọi agent" (Open Sunsama). Ở VN, TickTick có tiếng Việt, Windows và giá vùng. Khác biệt còn lại là **định vị (Windows native + tiếng Việt + mục tiêu đầu ngày) và chất lượng thực thi** [Data, Cao].
2. **Nỗi đau có thật nhưng là lý do mua yếu.** Người Việt nói "quá tải, kiệt sức", không nói "tội lỗi"; người đau thường bỏ app về giấy [Data, Trung bình].
3. **Thị trường Việt Nam nhỏ.** Kịch bản cơ sở: ~31 triệu đồng năm 1, ~173 triệu năm 3 (khi có tiếng Anh). ARPU dưới ngưỡng cờ đỏ 5 USD/tháng của benchmark B2C [Estimate, Thấp].
4. **Chi phí tiền mặt không phải rủi ro, thời gian mới là rủi ro.** Phát hành qua Microsoft Store giữ chi phí ~1–3 triệu đồng/năm, hoà vốn tiền mặt với ~3–7 người trả tiền; nhưng chỉ trả lại 500–1.000 giờ/năm của founder từ năm 3 [Estimate].
5. **Cửa sổ thời gian có thật nhưng khó kịp.** Microsoft To Do khai tử 30/06/2027 cho cả tài khoản cá nhân [Data, Cao]; bắt được cần bản tiếng Anh, trình nhập, Store và thu tiền quốc tế trước ~04/2027. Founder đã chọn bỏ cửa sổ này.
6. **Chỉ có desktop là rủi ro giữ chân ở VN** (63,5% lưu lượng web từ mobile, việc giao qua Zalo). Lối thoát: kế hoạch hiện trên Google Calendar ở điện thoại [Data + Assumption].

## Định vị chiến lược

- **Danh mục:** App lập kế hoạch ngày cho Windows, bằng tiếng Việt.
- **UVP:** "Mỗi sáng biết hôm nay làm gì, tối được nghỉ."
- **Khác biệt nói ra ngoài:** mục tiêu ở đầu ngày; việc dở tự sang hôm sau mà không bị trách; native Windows, dữ liệu trên máy. Agent là phần Pro cho người dùng sớm, không nằm trong lời chào hàng.
- **Mô hình:** Miễn phí (vòng lõi lập kế hoạch) + Pro (Bảng/Lịch tuần, Google Calendar, widget, agent, tự sao lưu). VN: 399.000đ/năm, 999.000đ trọn đời (đặt sớm 799.000đ), gói tháng 49.000đ chỉ qua Microsoft Store.
- **GTM:** Nhánh A, Việt Nam trước: cộng đồng Notion VN, Voz, nội dung ngắn, Microsoft Store; tiếng Anh từ năm 2.
- **MVP:** vòng lõi 10 tính năng (Việc, Hôm nay, Mục tiêu, Drift rút gọn, Channel, Bảng tuần, khung Windows + Thêm việc nhanh, Google Calendar, Dữ liệu, onboarding), ước 4–6 tháng với 10–20 giờ/tuần. Agent sang 1.2. Khoảnh khắc aha: sáng ngày thứ hai.

## 3 rủi ro hàng đầu

| Rủi ro | Giảm thiểu |
|---|---|
| **Người Việt không trả tiền**, hoặc trả quá ít để đáng thời gian | Đặt trước trọn đời 799.000đ trước khi code; ngưỡng dừng K2 |
| **Không đủ người dùng từ kênh tự nhiên** | Thử 3 kênh nội dung trước khi code; Microsoft Store làm kênh khám phá |
| **Phạm vi và tốc độ**: một người 10–20 giờ/tuần, 12 nhóm Bắt buộc | Cắt xuống vòng lõi 10 tính năng; ngưỡng dừng K5 nếu đợt 1 quá 10 tuần |

Chi tiết: `06-validation/risk-analysis.md`.

## Điều mình biết và điều đang đoán

| Biết (Cao) | Đoán (Thấp) |
|---|---|
| To Do khai tử 30/06/2027 | Người Việt có trả ~400.000đ/năm không |
| Đối thủ đã có MCP, local-first, offline mua một lần, goals-first | Chuyển đổi 3%, 1.500 người dùng hoạt động năm 1 |
| 87,3% desktop VN là Windows | Google Calendar có đủ thay app điện thoại không |
| Google OAuth scope Calendar không cần CASA; Store miễn phí cho cá nhân | Persona chính lớn cỡ nào (ước 250–400 nghìn) |
| TickTick VN 639.000đ/năm; Lemon Squeezy ngừng 31/03/2027 | SAM, SOM; gia hạn gói năm |

Chi tiết: `01-discovery/confidence-dashboard.md`.

## Anti-pattern phát hiện được

- **Xây trong bí mật quá lâu.** ~404 FR và 28 ADR đã viết, chưa ghi lại cuộc phỏng vấn nào. Chưa có code nên chưa muộn: phỏng vấn trước khi viết thêm FR hoặc code.
- **Ôm cả đại dương.** Bản 1.0 có 12 nhóm Bắt buộc gồm agent, Google Calendar, widget, timer, thông báo. Đề xuất cắt xuống vòng lõi 10 tính năng (`04-product/mvp-definition.md`).
- **Giải pháp đi tìm vấn đề (một phần).** Bốn khác biệt trong `context/CONTEXT.md` mục 2 mở đầu bằng công nghệ (agent, MCP, local-first); nỗi đau người Việt nói ra là "quá tải", không phải thiếu agent. Đề xuất đảo thứ tự khác biệt (`02-strategy/positioning.md`).
- **Không có chỉ số activation.** Vòng lõi không có telemetry, nên không thấy được khoảnh khắc aha ngày thứ hai. Cần đo tối thiểu có xin phép cho beta.

## Khuyến nghị chờ founder quyết định

Các khuyến nghị dưới đây không tự thay đổi `context/CONTEXT.md` hay PRD. Muốn áp dụng thì ghi ADR ở `docs/adr/`.

1. Cắt bản 1.0 xuống vòng lõi 10 tính năng; agent sang 1.2.
2. Bỏ cửa sổ To Do (nhánh A) và ghi ADR.
3. Đổi thứ tự khác biệt trong CONTEXT: mục tiêu đầu ngày, Windows native + tiếng Việt lên trước; agent xuống sau.
4. Giá VN 399.000đ/năm, 999.000đ trọn đời; gói tháng chỉ qua Store.
5. Phát hành chỉ qua Microsoft Store ở năm 1 (không cần ký mã OV).
6. Thống nhất thuật ngữ "Việc" giữa DESIGN-GUIDELINE và GLOSSARY (`03-brand/tone-of-voice.md`).
7. Sửa mục tiêu M4 từ 100 xuống 30 người trả tiền (`06-validation/kill-criteria.md`).

## Việc tiếp theo

`action-plan-30-days.md`: 4 tuần từ 07/12/2026 đến 03/01/2027, kết thúc bằng quyết định go/no-go cho việc bán.

## Mục lục

| Thư mục | File |
|---|---|
| `00-intake/` | [preflight](00-intake/preflight.md) · [brief](00-intake/brief.md) · [brainstorm](00-intake/brainstorm.md) |
| `01-discovery/` | [market-analysis](01-discovery/market-analysis.md) · [competitor-landscape](01-discovery/competitor-landscape.md) · [target-audience](01-discovery/target-audience.md) · [industry-trends](01-discovery/industry-trends.md) · [confidence-dashboard](01-discovery/confidence-dashboard.md) · [verification-report](01-discovery/verification-report.md) · [research-gate](01-discovery/research-gate.md) |
| `01-discovery/raw/` | [market-size](01-discovery/raw/market-size.md) · [trends](01-discovery/raw/trends.md) · [regulatory](01-discovery/raw/regulatory.md) · [direct-competitors](01-discovery/raw/direct-competitors.md) · [indirect-competitors](01-discovery/raw/indirect-competitors.md) · [competitor-gtm](01-discovery/raw/competitor-gtm.md) · [customer-voice](01-discovery/raw/customer-voice.md) · [demand-signals](01-discovery/raw/demand-signals.md) · [target-audience](01-discovery/raw/target-audience.md) · [channels](01-discovery/raw/channels.md) · [geographic](01-discovery/raw/geographic.md) |
| `02-strategy/` | [lean-canvas](02-strategy/lean-canvas.md) · [value-proposition](02-strategy/value-proposition.md) · [business-model](02-strategy/business-model.md) · [positioning](02-strategy/positioning.md) · [go-to-market](02-strategy/go-to-market.md) |
| `03-brand/` | [mission-vision-values](03-brand/mission-vision-values.md) · [tone-of-voice](03-brand/tone-of-voice.md) · [brand-personality](03-brand/brand-personality.md) |
| `04-product/` | [mvp-definition](04-product/mvp-definition.md) · [feature-prioritization](04-product/feature-prioritization.md) · [user-journey](04-product/user-journey.md) |
| `05-financial/` | [revenue-model](05-financial/revenue-model.md) · [cost-structure](05-financial/cost-structure.md) · [projections](05-financial/projections.md) |
| `06-validation/` | [validation-playbook](06-validation/validation-playbook.md) · [risk-analysis](06-validation/risk-analysis.md) · [assumptions-tracker](06-validation/assumptions-tracker.md) · [experiment-design](06-validation/experiment-design.md) · [kill-criteria](06-validation/kill-criteria.md) · [scorecard](06-validation/scorecard.md) |
| Gốc | [PROGRESS](PROGRESS.md) · [action-plan-30-days](action-plan-30-days.md) |

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không có khác biệt công nghệ bền.
- Chưa có bằng chứng khách hàng; 0 phỏng vấn ghi lại.
- Doanh thu kịch bản cơ sở không bù thời gian founder trong 2 năm đầu.

**Cờ vàng (Yellow Flags):**
- Chỉ desktop ở thị trường mobile-first.
- Rủi ro chính sách Anthropic với agent (đã giảm vì agent sang 1.2).
- Phụ thuộc Microsoft Store để giữ chi phí trong ngân sách.

## Nguồn
- Toàn bộ file trong thư mục này; `context/CONTEXT.md`, `docs/product/PRD.md`, `docs/adr/`.
