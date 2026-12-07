# Phân tích thị trường

**Phase:** 3 · Market Research (tổng hợp)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình cho TAM và pháp lý; Thấp cho SAM, SOM và Việt Nam

---

## Tóm tắt điều hành

1. Snow Rise nằm trong mảng app to-do và lập kế hoạch khoảng **1,38 tỷ USD năm 2026, tăng ~10%/năm** [Data, T1/T3]. Nhưng phần thật sự trả tiền cho "calm daily planner" rất nhỏ: các app dẫn đầu nhóm này chỉ đạt **1–3 triệu USD ARR sau 6–12 năm** [Estimate, dựa trên ước lượng T3 2023–2025 ⚠].
2. Đây là **ngách sinh lời cho đội nhỏ nhưng trần thấp**. Với một side project, trần thấp không phải vấn đề; vấn đề là vào được ngách.
3. Việt Nam là nơi **kiểm sản phẩm tốt nhưng nguồn tiền nhỏ**: Windows chiếm 87,3% desktop, nhưng kịch bản giữa chỉ khoảng **90 triệu đồng/năm** (~3.500 USD) [Estimate].
4. Thời điểm có một cú hích hiếm: **Microsoft khai tử To Do ngày 30/06/2027**, tài khoản cá nhân không có thay thế [Data, T1/T2]. Cửa sổ này mở cho người nói tiếng Anh và đóng nhanh (Todoist đã có trình nhập).
5. Rủi ro pháp lý lúc ra mắt thấp. Rủi ro **nền tảng** cao: tính năng agent phụ thuộc chính sách của Anthropic, đã đổi lớn ít nhất 6 lần trong 2026 [Data, T1/T2; đếm theo A3].

## Quy mô thị trường

| Tầng | Con số | Cách tính | Độ tin cậy |
|---|---|---|---|
| TAM rộng (productivity apps) | 11,96–14,46 tỷ USD (2025–2026), CAGR 8,6–9,9% | Mordor (09/2026), Fortune BI [Data, T1] | Trung bình. Doanh nghiệp lớn chiếm 71,8% (số năm 2024 ⚠), nên không phản ánh phân khúc của Snow Rise |
| **TAM hẹp** (to-do, planner) | **~1,38 tỷ USD (2026)**, CAGR ~10,4% | Ba báo cáo khớp 1,25–1,31 tỷ USD cho 2025 [Data, T1/T3]; hai trong ba là T3, có thể không độc lập | Trung bình |
| **SAM** (prosumer daily planner, desktop Windows) | **30–90 triệu USD/năm, mốc 50 triệu** | Từ trên xuống: TAM × 50% cá nhân × 25% daily planner × 50% chi tiêu Windows ≈ 86 triệu; từ dưới lên: cộng doanh thu đối thủ lộ diện chỉ 6–15 triệu, cả đuôi dài 50–100 triệu cho mọi nền tảng [Estimate] | Thấp. Nghiêng về nửa dưới vì từ dưới lên nhỏ hơn |
| SAM Việt Nam | Có lẽ **dưới 5–10 triệu USD/năm cho cả nhóm productivity**, phần lớn là ChatGPT, Canva | Proxy: doanh thu in-app ngoài game VN × tỉ trọng 6% của productivity toàn cầu [Estimate] | Thấp |
| **SOM năm 1** | **~3–4 nghìn USD ARR** (khoảng 0,2–24 nghìn) | 1.500 người dùng hoạt động × 3% chuyển đổi × ARPU 6 USD/tháng [Estimate] | Thấp |

Ba yếu tố làm SAM thật của bản 1.0 nhỏ hơn số trên (`raw/market-size.md`): chỉ có desktop; agent cần Claude Code (ở VN chỉ ~3–15 nghìn người [Estimate], `raw/target-audience.md`); giao diện chỉ tiếng Việt phần lớn năm 1.

Hai cách tính cho năm 1 ra cùng cỡ: A1 từ benchmark toàn cầu ra ~3.200 USD ARR, D2 từ thị trường VN ra ~90 triệu đồng (~3.500 USD) cho kịch bản giữa. Hai cách đo **hai phạm vi khác nhau** và đều dựa vào cùng họ giả định chuyển đổi 3–5%, nên khớp số **không phải xác nhận độc lập**. Dùng **~3–4 nghìn USD ARR** làm con số làm việc cho Phase 7, độ tin cậy **Thấp** [Estimate].

## Quỹ đạo tăng trưởng

**Lực đẩy**
- Kiệt sức có số liệu: Gallup 2026 cho thấy 40% người lao động toàn cầu căng thẳng hằng ngày, nhưng **Đông Nam Á chỉ 25%, thấp nhất các vùng** [Data, T1]. Với VN, số chính là ICC 2026: 41,2% thường xuyên căng thẳng, 51,2% khó ngừng nghĩ về việc sau giờ làm, **mẫu nhỏ (211)** [Data, T2]. Lực đẩy này ở đầu cầu yếu hơn số toàn cầu gợi ý.
- Mệt mỏi vì thuê bao và app indie mua một lần quay lại (Clearing, Musli, Structured trọn đời) [Data].
- Local-first và Tauri đang lên (FOSDEM 2026 có phòng riêng; Tauri 7,7% app Mac) [Data, T2/T3].
- Người Việt bắt đầu trả tiền cho phần mềm: chi tiêu app AI H1/2026 là 14,4 triệu USD, gần gấp đôi cùng kỳ [Data, T2].

**Lực cản**
- Nhóm Productivity giữ chân kém nhất: sau 12 tháng còn 28,2% gói tháng, gia hạn năm đầu 23% [Data, T1, RevenueCat 2026, mobile].
- App mới khó chen: app ra mắt từ 2025 chỉ chiếm 3% doanh thu subscription [Data, T1].
- Big tech làm miễn phí phần "AI xếp ngày": Gemini Daily Brief miễn phí ở Mỹ từ 09/2026 [Data, T2].
- Quảng cáo trả phí lỗ: CAC 130–210 USD so với LTV 60–100 USD [Estimate].

## Độ trưởng thành của thị trường

**Trưởng thành và phân mảnh** [Opinion]. To-do đại chúng (Todoist, TickTick) đã ổn định; calm planner cao cấp (Sunsama, Akiflow, Morgen) đứng yên ở mức vài triệu USD; app lịch AI gọi vốn mạo hiểm chết hoặc bị hút đội ngũ (Rise 2025, Clockwise 03/2026, Reclaim về Dropbox). Phần **đang mới nổi** là cụm indie local-first có MCP (dayGLANCE, Clearing, Kenotex), xuất hiện từ giữa 2026.

## Benchmark unit economics (dùng cho Phase 7)

| Chỉ số | Giá trị | Phạm vi benchmark |
|---|---|---|
| Giá trung vị Productivity | 8 USD/tháng; 34,80 USD/năm | Mobile, RevenueCat 2026 [Data, T1] |
| Chuyển đổi freemium (ngày 35) | 2,1% (hard paywall 10,7%) | Mobile [Data, T1] |
| Chuyển đổi free→paid 6 tháng, SaaS | 3–5% là tốt | Lenny 2023 ⚠ [Data, T2] |
| Trial 17–32 ngày → trả tiền | 42,5% | Mobile [Data, T1] |
| Giữ chân gói tháng sau 12 tháng | 28,2% | Mobile, đúng nhóm [Data, T1] |
| Churn tháng, ARPU dưới 25 USD | ~5–6% | SaaS giá thấp [Data, T2/T3] |
| LTV | 60–100 USD | ARPU 6 USD / churn 6–10% [Estimate] |
| CAC trả phí mỗi người trả tiền | 130–210 USD | Từ 52 USD/trial [Estimate, T3] |
| Gói trọn đời | Thường 2–12 lần giá năm; khoảng 10% chọn khi đặt ~3 lần giá năm | RevenueCat 11/2025; Kinopio (không rõ ngày ⚠) [Data, T2/T3] |

**Giới hạn:** gần như mọi benchmark là subscription mobile. Không có benchmark cho app desktop Windows (`raw/market-size.md`, Khoảng trống 2).

## Tóm tắt pháp lý và nền tảng

| Vấn đề | Yêu cầu | Chi phí, thời gian | Mức rủi ro |
|---|---|---|---|
| **Anthropic (agent)** | Gọi bản Claude Code gốc của người dùng hiện được phép rõ ràng; Anthropic xác nhận với dự án ngày 04/12/2026 ([ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)). `claude -p` trừ vào giới hạn thuê bao thường; quỹ credit riêng công bố 13/05/2026 tạm dừng "For now" từ 15/06 [Data, T1] | 0 | **Cao** cho rủi ro đổi chính sách (ít nhất 6 lần đổi lớn trong 2026). Nhu cầu của Snow Rise khoảng 3–6 lượt/ngày; Pro ước chạy được 5–30 lượt mỗi khung 5 giờ nếu người dùng không dùng Claude vào việc khác; chỉ 1,5–3 lượt/ngày nếu quỹ credit quay lại [Estimate, thấp]. Người vốn code nhiều bằng Claude Code có thể hết lượt đúng lúc cần |
| Trường quota trong stream-json | Không có trong tài liệu chính thức | — | Trung bình–cao, có thể hỏng không báo trước |
| Google Calendar OAuth | Scope sensitive, **không cần CASA**; chưa xác minh thì trần 100 người dùng trọn đời project [Data, T1] | Miễn phí; 2–3 ngày xác minh thương hiệu + tới ~10 ngày làm việc; nộp ≥6 tuần trước ra mắt công khai [Opinion] | Thấp–Trung bình (trần 100 người dùng không reset được) |
| Limited Use khi gửi dữ liệu lịch Google cho Claude | Người dùng Free/Pro/Max có thể đã bật cho Anthropic dùng dữ liệu huấn luyện (mặc định từ 08/2025, lưu 5 năm) [Data, T1]. Gửi sự kiện Google cho agent là vùng xám với chính sách Limited Use [Opinion] | Ghi rõ trong privacy policy và hồ sơ xác minh; chỉ gửi dữ liệu tối thiểu | **Trung bình** |
| Quyền riêng tư, lúc ra mắt local-only | GDPR chỉ chạm phần dữ liệu tới tay nhà phát triển; CCPA không áp dụng; EU AI Act chỉ minh bạch theo Điều 50 [Data] | Gần 0 | Thấp |
| Quyền riêng tư, khi có cloud | Luật BVDLCN 91/2025/QH15 và Nghị định 356/2025 (hiệu lực 01/01/2026): DPIA, TIA, DPO; phạt tới 5% doanh thu nếu vi phạm chuyển dữ liệu xuyên biên giới [Data, T1] | 5.000–15.000 USD khi mở rộng [Estimate] | Trung bình |
| Ký mã Windows | EV không còn được SmartScreen tin ngay; chứng chỉ tối đa 460 ngày từ 03/2026; Azure Artifact Signing không mở cho VN [Data] | OV vài trăm USD/năm [Estimate] | Trung bình |
| Thu tiền | **Lemon Squeezy ngừng 31/03/2027** (thông báo gốc trên blog Lemon Squeezy, T1); Stripe Managed Payments chưa nhận doanh nghiệp VN; Polar có VN; Paddle chưa rõ; Microsoft Store tự thu 0%, dùng commerce của Microsoft 15% [Data, T1/T2/T3]. Snow Rise chưa phụ thuộc Lemon Squeezy, nhưng lựa chọn thu tiền quốc tế cho người bán VN bị thu hẹp | MoR 5% + 0,50 USD | Trung bình |
| Thuế VN | Doanh thu hộ/cá nhân ≤ 500 triệu đồng/năm không chịu GTGT, TNCN nhưng vẫn phải khai (từ 2026) [Data, T2] | — | Thấp; cần kế toán xác nhận việc nhận tiền từ nền tảng nước ngoài |
| Nhãn hiệu "Snow Rise" | Tìm web không thấy xung đột; chưa tra CSDL nhãn hiệu USPTO, EUIPO, WIPO, Cục SHTT [Data gap]. Chữ "SNOW" rất đông trong nhóm phần mềm (app camera SNOW, Snowpal) | Phí tra cứu, đăng ký tuỳ nước | **Trung bình** |

Chi phí tuân thủ năm đầu lúc ra mắt khoảng **50–1.500 USD** [Estimate] (`raw/regulatory.md`).

## Phân tích địa lý

| Thị trường | Windows desktop | Tiếng Anh (EF EPI 2025) | Sức chi | Phù hợp |
|---|---|---|---|---|
| **Việt Nam** | 87,3% | 500 | Thấp | Đầu cầu: kiểm sản phẩm |
| Philippines | 87,2% | 569 (cao) | Thấp | Đi kèm bản tiếng Anh |
| Indonesia | 87,8% | 471 | Thấp | Không: phải dịch thêm |
| Thái Lan | 78,6% | 402 | Thấp–vừa | Không: phải dịch thêm |
| Anh, Mỹ | 71,4%, 64,4% | — | Cao | Nhóm rời To Do; cần bản tiếng Anh |

[Data, StatCounter 11/2026; EF EPI 2025; `raw/geographic.md`]

**Đầu cầu đề xuất:** knowledge worker ở TP.HCM và Hà Nội, có việc chính và ít nhất một mảng phụ, đã quen trả tiền cho phần mềm (Claude, ChatGPT, Spotify). **Lộ trình:** Việt Nam → người dùng Windows nói tiếng Anh rời To Do (Mỹ, Anh, Philippines) → thị trường tiếng Anh rộng. Indonesia, Thái Lan không nằm trong lộ trình vì chi phí dịch [Opinion].

**Thắng ở Việt Nam chứng minh sản phẩm, chưa chứng minh mô hình doanh thu** [Opinion, `raw/geographic.md`]. Hai app Việt từng thành công (Habitify ~21 nghìn USD/tháng năm 2020 ⚠; Money Lover) đều kiếm tiền chính ở thị trường quốc tế.

## Đánh giá thời điểm

**Tại sao là bây giờ**
- Cửa sổ To Do: hàng triệu người dùng Windows cá nhân phải chọn app mới trước 30/06/2027 [Data; số người dùng To Do không công bố].
- Cụm local-first có MCP mới nổi chưa có ai chiếm Windows **bằng tiếng Việt**. Về giọng calm trên Windows thì chưa chắc: dayGLANCE còn nhỏ, không calm; Musli (Windows, offline) chưa kiểm giọng điệu [Opinion].
- Người dùng muốn AI giúp nhưng giữ quyền kiểm soát: Pew, khoảng 60% muốn kiểm soát nhiều hơn [Data, T1, sát ngưỡng].

**Lực cản thời điểm**
- Snow Rise **chưa có code** (`context/CONTEXT.md`: "concept và prototype, chưa phát triển"), trong khi cửa sổ To Do cần bản tiếng Anh, trình nhập, Store và kênh thu tiền quốc tế xong trước khoảng **04/2027** (`raw/geographic.md`). Với 12 nhóm tính năng Bắt buộc, khó kịp [Opinion].
- Cửa sổ "MCP local trên Windows" ngắn: khoảng 12–24 tháng trước khi dayGLANCE trưởng thành hoặc một app Mac như Clearing ra bản Windows [Opinion].

**Kết luận thời điểm: tốt có điều kiện** [Opinion]. Điều kiện là ra được một bản lõi nhỏ sớm, không phải bản đủ 12 nhóm.

## Khoảng trống dữ liệu

1. Quy mô riêng của phân khúc daily planner prosumer; tỉ trọng chi tiêu Windows so với Mac.
2. Benchmark chuyển đổi, churn, giá cho app desktop Windows (mọi số hiện là mobile).
3. Doanh thu app năng suất ở Việt Nam và Đông Nam Á.
4. Doanh thu đã kiểm chứng của Sunsama, Akiflow, TickTick, Morgen (số T3 lệch tới 45 lần).
5. Số người dùng Microsoft To Do (Microsoft không công bố).
6. Quota cụ thể của Claude Pro cho `claude -p`.
7. CSDL nhãn hiệu cho "Snow Rise"; điều kiện Paddle duyệt người bán cá nhân VN; tài khoản Microsoft Store cá nhân có bán được không.
8. **CAC của kênh tự nhiên** (SEO, Product Hunt, cộng đồng, Store) cho app desktop: toàn bộ chiến lược phân phối dựa vào kênh này nhưng chỉ có số CAC mobile từ blog T3.
9. Nghĩa vụ thuế của cá nhân VN nhận tiền từ nền tảng nước ngoài (Microsoft Store, Polar, Paddle); có phải đăng ký hộ kinh doanh không. Cần kế toán xác nhận.

## Liên kết chiến lược

- Cửa sổ To Do (mục Thời điểm) gặp đúng nhu cầu "native Windows, nhanh, không phải web wrapper" của người dùng To Do (`target-audience.md`, mục nỗi đau P4), nhưng Todoist đã có trình nhập (`competitor-landscape.md`).
- Benchmark LTV < CAC trả phí buộc chiến lược phân phối dựa vào kênh tự nhiên (`competitor-landscape.md`, mục GTM; `raw/channels.md`).
- Rủi ro nền tảng Anthropic (mục Pháp lý) cộng với việc MCP không còn độc quyền (`competitor-landscape.md`) làm agent khó là lý do mua chính (`industry-trends.md`).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Trần doanh thu thấp: calm planner prosumer chỉ 1–3 triệu USD ARR sau 6–12 năm (ước lượng T3 2023–2025 ⚠); năm 1 thực tế ~3–4 nghìn USD ARR.
- Kênh trả phí lỗ (CAC > LTV).
- Rủi ro chính sách Anthropic Cao cho tính năng agent.
- Việt Nam một mình khó nuôi side project: kịch bản giữa ~90 triệu đồng/năm.
- Gói tháng ở VN gần như không thu được qua VietQR (không tự gia hạn; phí cố định MoR ăn ~25% đơn 49.000đ).
- Cửa sổ To Do cần bản tiếng Anh, trình nhập, Store và thu tiền quốc tế xong trước ~04/2027; khó kịp nếu giữ phạm vi 12 nhóm Bắt buộc.

**Cờ vàng (Yellow Flags):**
- Nhóm Productivity giữ chân kém nhất.
- Lemon Squeezy ngừng 31/03/2027; kênh thu tiền quốc tế cho người bán VN chưa chắc. (Hạ từ cờ đỏ của C2 vì Snow Rise chưa phụ thuộc Lemon Squeezy và còn Microsoft Store, Polar.)
- Limited Use khi gửi dữ liệu Google Calendar cho Claude là vùng xám.
- Nhãn hiệu "Snow Rise" chưa tra CSDL; chữ "SNOW" đông trong nhóm phần mềm.

## Nguồn
- `raw/market-size.md` (A1), `raw/trends.md` (A2), `raw/regulatory.md` (A3), `raw/geographic.md` (D2); URL đầy đủ và tier trong từng file.
- Tự kiểm: Microsoft To Do (thurrott.com, theregister.com, windowscentral.com, 11/2026, T2); Lemon Squeezy (mjtsai.com, checkoutpage.com, techstartups.com, 11/2026, T2/T3).
