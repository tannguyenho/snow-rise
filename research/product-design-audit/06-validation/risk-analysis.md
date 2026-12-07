# Phân tích rủi ro

**Phase:** 8 · Validation
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình

---

Khả năng xảy ra và tác động chấm 1–5 [Opinion]. Ưu tiên = khả năng × tác động; ≥12 là ưu tiên cao.

## Ma trận

| # | Rủi ro | Loại | Khả năng | Tác động | Ưu tiên |
|---|---|---|---|---|---|
| R1 | Người Việt không trả tiền cho app lập kế hoạch, hoặc chỉ trả rất ít | Kinh doanh | 4 | 5 | **20** |
| R2 | Không đủ người dùng từ kênh tự nhiên (không CAC, không quảng cáo) | Thị trường | 4 | 4 | **16** |
| R3 | Phạm vi và tốc độ: một người 10–20 giờ/tuần không ra được vòng lõi trước giữa 2027 | Đội ngũ, Sản phẩm | 4 | 4 | **16** |
| R4 | Thiếu app điện thoại làm người dùng bỏ ở VN | Sản phẩm | 3 | 5 | **15** |
| R5 | Không có khác biệt bền: đối thủ (TickTick có tiếng Việt; Musli, dayGLANCE, Hyperfocus, Open Sunsama) đã có từng phần | Thị trường | 4 | 3 | **12** |
| R6 | Founder kiệt sức hoặc mất động lực khi doanh thu năm 1–2 chỉ vài chục triệu đồng | Đội ngũ, Tài chính | 3 | 4 | **12** |
| R7 | Tauri không xuất được gói Microsoft Store dễ dàng; phải ký mã OV vượt ngân sách | Sản phẩm, Tài chính | 2 | 4 | 8 |
| R8 | Chính sách Anthropic đổi (Claude Code headless, quota) làm hỏng tính năng agent | Thị trường | 3 | 2 | 6 (agent đã xuống bản 1.2) |
| R9 | Google OAuth xác minh chậm hoặc bị từ chối | Pháp lý | 2 | 3 | 6 |
| R10 | Tranh chấp nhãn hiệu "Snow Rise" | Pháp lý | 2 | 3 | 6 |
| R11 | Big tech làm miễn phí "AI xếp ngày" (Microsoft, Google) | Thị trường | 3 | 2 | 6 |
| R12 | Thu tiền VN rườm rà, không tự gia hạn, gia hạn thấp | Tài chính | 3 | 2 | 6 |

Không có rủi ro xung đột đồng sáng lập (một người làm).

## Rủi ro ưu tiên cao: giảm thiểu và tín hiệu sớm

| # | Giảm thiểu | Tín hiệu cảnh báo sớm |
|---|---|---|
| R1 | Đặt trước gói trọn đời ở M0, trước khi code. Gói năm và trọn đời là gói chính; giá rẻ hơn TickTick VN ~38% | <3 đơn sau 4 tuần landing; người được phỏng vấn nói "app này nên miễn phí" |
| R2 | Thử 3 kênh nội dung trước code; build-in-public; Microsoft Store làm kênh khám phá | Cả ba kênh <30 lượt ghé; danh sách chờ <20 email |
| R3 | Cắt bản 1.0 xuống vòng lõi 10 tính năng (`04-product/mvp-definition.md`); agent xuống 1.2; khung đa ngôn ngữ làm sẵn nhưng không dịch | Đợt 1 (dữ liệu, Việc, Hôm nay) chưa xong sau 10 tuần |
| R4 | Đẩy kế hoạch lên Google Calendar trên điện thoại; kiểm bằng Wizard of Oz trước code | >50% người phỏng vấn hoặc beta loại vì thiếu mobile |
| R5 | Định vị bằng Windows native + tiếng Việt + mục tiêu đầu ngày; cạnh tranh bằng chất lượng thiết kế và tốc độ app | Người được phỏng vấn so sánh ngay với TickTick và không thấy khác |
| R6 | Đặt mục tiêu theo giai đoạn (M0 → M4), không theo doanh thu; giữ tiêu chí "app mình cần" là đủ thắng tối thiểu | Founder bỏ ≥3 tuần liền không làm; xem `kill-criteria.md` |

**Rủi ro lớn nhất:** R1. Chưa có bằng chứng người Việt trả tiền, và ở kịch bản cơ sở doanh thu năm 1 chỉ ~31 triệu đồng (`05-financial/projections.md`).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Ba rủi ro điểm ≥16 (R1, R2, R3) đều chưa có biện pháp đã kiểm, chỉ có kế hoạch kiểm.

**Cờ vàng (Yellow Flags):**
- R6 (động lực founder) khó đo và dễ bị xem nhẹ ở side project.

## Nguồn
- `01-discovery/research-gate.md`, `competitor-landscape.md`, `market-analysis.md`; `04-product/mvp-definition.md`, `feature-prioritization.md`; `05-financial/`.
