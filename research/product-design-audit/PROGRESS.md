# PROGRESS: Snow Rise · product-design audit

- **Dự án:** snow-rise (audit một dự án đang có, không phải ý tưởng mới)
- **Bắt đầu:** 06/12/2026
- **Ngôn ngữ:** tiếng Việt
- **Chế độ:** Full mode
- **Độ sâu nghiên cứu:** Standard (điểm 8/9 theo ma trận, ghi đè: theo lựa chọn của user)
- **Nhánh git:** `research/product-design-audit`
- **Nguồn nghiên cứu:** WebSearch trực tiếp (không phải chế độ dựa trên kiến thức)

## Checklist

- [x] Phase 0.5: Pre-Flight Check → `00-intake/preflight.md`
- [x] Phase 1: Intake → `00-intake/brief.md` (còn thiếu: nền tảng founder, thời gian/ngân sách, chi tiết 5+ cuộc trò chuyện, câu hỏi khó; ghi là khoảng trống)
- [x] Phase 2: Brainstorm → `00-intake/brainstorm.md` (chọn V0 + V1 + V7)
- [x] Phase 2.5: Research Depth → Standard, 11 agent
- [x] Phase 3: Market Research (Wave 1 · 2 · 3 · 4, tổng hợp) → `01-discovery/`
- [x] Phase 3.5a: Research Verification → `01-discovery/verification-report.md` (2 Critical, 13 Warning đã sửa)
- [x] Phase 3.5: Research Gate → `01-discovery/research-gate.md` (🟡 Đèn vàng; founder chọn đi tiếp)
- [x] Phase 3.7: Customer Discovery → **đã hoãn** (0 cuộc phỏng vấn ghi nhận; 5+ cuộc trò chuyện founder báo chưa có chi tiết). Tài chính Stage A; phỏng vấn là thí nghiệm #1
- [x] Phase 4: Strategy → `02-strategy/` (lean-canvas, value-proposition, business-model, positioning, go-to-market)
- [x] Phase 5: Brand → `03-brand/` (đối chiếu tài liệu có sẵn; phát hiện mâu thuẫn "task"/"việc" giữa DESIGN-GUIDELINE và GLOSSARY)
- [x] Phase 6: Product → `04-product/` (vòng lõi 10 tính năng; agent sang 1.1/1.2; aha = sáng ngày thứ hai)
- [x] Phase 7: Financial → `05-financial/` (Stage A; cơ sở ~31 triệu đồng năm 1, ~173 triệu năm 3; chi phí ~1–3 triệu/năm qua Microsoft Store)
- [x] Phase 8: Validation → `06-validation/` (điểm 5/10: lo ngại đáng kể, thẩm định trước khi xây để bán)
- [x] README.md, action-plan-30-days.md

## Ghi chú

- 06/12/2026: Audit dựa trên `context/CONTEXT.md`, `docs/product/PRD.md`, 28 ADR và nghiên cứu cũ ở nhánh `research/ma-tran-tinh-nang-doi-thu` (`soucre/research-ma-tran-tinh-nang-doi-thu.md`, 02/12/2026, chưa merge).
- Vòng intake 1: mục tiêu là **side project có thể bán**; mô hình **Miễn phí + Pro**; đã nói chuyện với **5+ người**; chạy **Full · Standard**.
- Wave 1 chạy nền song song với intake vòng 2, vì định cỡ thị trường, xu hướng và pháp lý không phụ thuộc vào câu trả lời còn thiếu.
- Wave 1: A2 xong (`01-discovery/raw/trends.md`). Phát hiện cần mang sang Wave 2: Sunsama đã có MCP server chính chủ (hết beta 27/08/2026), Clockwise đóng cửa 27/03/2026, Notion Mail đóng 22/09/2026. A3 xong (`01-discovery/raw/regulatory.md`): `claude -p` hiện trừ vào giới hạn thuê bao thường; quỹ credit riêng công bố 13/05/2026 đã tạm dừng từ 15/06 ("For now"); rủi ro chính sách đổi tiếp Cao (6 lần đổi lớn trong 2026); Pro ước 3–6 lượt/ngày cho người dùng nhẹ [Estimate, thấp]; Google không cần CASA, trần 100 user khi chưa xác minh. A1 xong (`01-discovery/raw/market-size.md`): TAM hẹp (to-do, planner) khoảng 1,38 tỷ USD 2026; SAM prosumer planner trên Windows khoảng 50 triệu USD [Estimate, thấp]; SOM năm 1 cơ sở khoảng 3 nghìn USD ARR; nhóm calm planner prosumer chỉ ở mức 1–3 triệu USD ARR sau 6–12 năm; quảng cáo trả phí lỗ (CAC 130–210 USD so với LTV 60–100 USD).
- Wave 1 xong. Wave 2 khởi động trước khi có câu trả lời intake vòng 2, vì danh sách đối thủ không đổi theo biến thể; B2 phủ thêm nhóm planner cho ADHD (V5) và time tracking (V6) để khỏi phải chạy lại.
- Wave 2: B2 xong (`01-discovery/raw/indirect-competitors.md`). Phát hiện lớn: **Microsoft khai tử To Do ngày 30/06/2027**, cả tài khoản cá nhân, không có thay thế cho người dùng cá nhân (đã tự kiểm lại: thurrott.com, The Register, Windows Central, 9to5mac, 11/2026). Gemini Daily Brief miễn phí ở Mỹ từ 09/2026 (đe doạ phần "AI xếp ngày"). B3 xong (`01-discovery/raw/competitor-gtm.md`): đối thủ mới gần nhất là **Musli** (desktop Windows/macOS/Linux, offline, đồng bộ Google Calendar, 49 USD một lần) và **Open Sunsama** (mã nguồn mở, chạy với mọi agent); Sunsama, Morgen đã có MCP; kênh chưa ai chiếm: cộng đồng Việt, plugin Claude Code, Microsoft Store. B3 tốn khoảng 9.000 credit Similarweb qua Firecrawl. B1 xong (`01-discovery/raw/direct-competitors.md`): đe doạ Cao là Sunsama và TickTick (ở Việt Nam); đối thủ mới **dayGLANCE** (MIT, Electron, Windows, MCP local, hoàn tác thay đổi của agent) trùng kiến trúc agent; MCP, local-first, hoàn tác không còn độc quyền; khoảng trống còn lại: calm + Windows + tiếng Việt, agent tự chạy theo lịch và ghi nhớ thói quen.
- **Wave 2 xong.** Wave 3 chờ câu trả lời intake vòng 2 (chân dung người dùng, 5+ cuộc trò chuyện, biến thể được chọn).
- 06/12/2026: founder chọn V0 + V1 + V7 và yêu cầu chạy tiếp Wave 3 mà chưa trả lời các câu intake còn lại. Wave 3 chạy với chân dung người dùng suy từ tài liệu và nghiên cứu (nhóm A–E ở C3).
- Wave 3: C2 xong (`01-discovery/raw/demand-signals.md`): giá đề xuất VN Pro 49.000đ/tháng, 399.000đ/năm, trọn đời 999.000đ; quốc tế $5/$39/$99 [chưa thử nghiệm]. Đã tự kiểm: **Lemon Squeezy ngừng xử lý thanh toán 31/03/2027**, chuyển sang Stripe Managed Payments (mjtsai.com, checkoutpage.com, techstartups.com, 11/2026). Thanh toán trong nước (VietQR) khó tự gia hạn → gói năm và trọn đời nên là chính [Assumption]. C1, C3 đang chạy.
- Wave 3: C3 xong (`01-discovery/raw/target-audience.md`): persona chính là giao A × B (knowledge worker đô thị có việc chính + mảng phụ), lõi ước 250–400 nghìn người [Estimate, thấp]; nhóm E (Claude Code không phải dev) ở VN chỉ ~3–15 nghìn; **cờ đỏ "chỉ có desktop"**: 63,5% lưu lượng web VN từ mobile, việc giao qua Zalo; nhóm D (rời To Do) xung đột với tiếng Việt trước. C1 đang chạy.
- Wave 3: C1 xong (`01-discovery/raw/customer-voice.md`): nỗi đau "app làm mình tội lỗi" có thật nhưng người đau thường bỏ app về giấy, không tìm app để trả tiền; người Việt nói "quá tải, kiệt sức, rối tung", không nói "tội lỗi"; người rời To Do muốn app Windows native nhanh, miễn phí, My Day, không Copilot, có importer, cần list chung gia đình và đa thiết bị. **Wave 3 xong.** Wave 4 (D1 kênh, D2 địa lý) đang chạy.
- Wave 4: D2 xong (`01-discovery/raw/geographic.md`): đầu cầu knowledge worker TP.HCM/Hà Nội có mảng phụ, đã trả tiền Claude/ChatGPT; trần doanh thu VN kịch bản giữa ~90 triệu đồng/năm [Estimate]; cửa sổ To Do cần 4 thứ xong trước ~04/2027 (bản tiếng Anh, nhập To Do, Microsoft Store, thu tiền quốc tế); gói tháng 49.000đ gần như không thu được qua VietQR; Microsoft Store tự thu 0% phí. D1 đang chạy.
- Wave 4: D1 xong (`01-discovery/raw/channels.md`); sửa kết luận B3: thư mục plugin Claude nhận cả MCP local. **Cả 4 wave xong.**
- Phase 3 tổng hợp xong: `01-discovery/market-analysis.md`, `competitor-landscape.md`, `target-audience.md`, `industry-trends.md`, `confidence-dashboard.md`. File thô giữ ở `01-discovery/raw/`.
- Phase 3.5a: V1 xong (`01-discovery/verification-report.md`): 2 Critical, 13 Warning, 6 Info. Đã tự kiểm hai Critical, cả hai đúng: bản tổng hợp bỏ sót **Open Sunsama** (mã nguồn mở, "works with any AI agent", cờ đỏ ở `raw/competitor-gtm.md`) và **Hyperfocus** (miễn phí, goals-first, local-first, cờ đỏ ở `raw/demand-signals.md`), lại dùng Hyperfocus làm bằng chứng ủng hộ goals-first. Chờ founder chọn sửa trước hay đi tiếp.
- Phase 3.5a xong: founder chọn sửa cả 2 Critical và 13 Warning; đã sửa trong 5 file + brief, ghi kết quả cuối `verification-report.md`.
- 06/12/2026: Research Gate 🟡; founder chọn đi tiếp và hoãn phỏng vấn. Bắt đầu Phase 4.
- 06/12/2026: Phase 4 xong. Định vị: "App lập kế hoạch ngày cho Windows", bằng tiếng Việt; agent ở Pro, không trong UVP. Chờ checkpoint Phase 5 với founder.
- 06/12/2026: founder xác nhận chiến lược (checkpoint Phase 5); Phase 5 xong.
- 06/12/2026: Phase 6 xong. Chờ checkpoint Phase 7 (giả định tài chính).
- 06/12/2026: checkpoint Phase 7: founder 10–20 giờ/tuần, ngân sách tiền mặt dưới 5 triệu đồng, giữ nguyên giả định. Phase 7 xong: với giá VN, doanh thu năm 1 cơ sở chỉ ~31 triệu đồng (~1.200 USD), thấp hơn SOM "~3–4 nghìn USD" của A1 (A1 dùng ARPU quốc tế 6 USD/tháng). ARPU dưới ngưỡng cờ đỏ 5 USD.
- 06/12/2026: Phase 8 xong. Sửa mục tiêu M4 ở `02-strategy/go-to-market.md` từ 100 xuống 30 người trả tiền cho khớp mô hình tài chính. Scorecard 5/10; ghi rõ mâu thuẫn thang dashboard (1–5 = NO-GO) và thang trung thực (4–5 = thử trước khi cam kết).
- **Audit xong.** Làm tiếp: sau khi có phỏng vấn (`00-intake/interviews/`), chạy lại skill để qua Interview Gate, nâng tài chính lên Stage B và chấm lại scorecard.
