# Sổ tay thẩm định

**Phase:** 8 · Validation
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (thiết kế thí nghiệm dựa trên các khoảng trống đã xác định; kết quả chưa có)

---

Thí nghiệm xếp từ rẻ, nhanh nhất đến đắt nhất. Phỏng vấn đã hoãn ở Phase 3.7 nên là **thí nghiệm #1, không có ngoại lệ**. Ngân sách: founder 10–20 giờ/tuần, tiền mặt dưới 5 triệu đồng. Thí nghiệm 1–5 chạy **trước khi viết code**; chúng trả lời ba giả định hàng đầu ở `05-financial/projections.md` (trả tiền, đủ người dùng, chỉ desktop là đủ).

Chi tiết và template của thí nghiệm 1–3 ở `experiment-design.md`. Ngưỡng dừng ở `kill-criteria.md`.

## Danh sách

| # | Thí nghiệm | Kiểm giả định | Thời gian | Tiền |
|---|---|---|---|---|
| 1 | Phỏng vấn khách hàng 10–15 người | Nỗi đau có thật, có người đang trả tiền hoặc tự chế, thiếu mobile có chấp nhận được không | 2 tuần, ~10 giờ | 0 |
| 2 | Landing page + danh sách chờ + đặt trước gói trọn đời 799.000đ | Người Việt trả tiền; thông điệp nào kéo | 3–4 tuần, ~15 giờ | ~0,5 triệu (domain) |
| 3 | Wizard of Oz: Google Calendar thay app điện thoại | Chỉ desktop là đủ | 1 tuần, ~5 giờ | 0 |
| 4 | Trang tiếng Anh cho người rời Microsoft To Do (fake door) | Có đáng nhắm cửa sổ To Do không (nhánh A/B) | 2 tuần chạy song song, ~4 giờ | 0 |
| 5 | Thử kênh nội dung: 3 bài/video ngắn | Kênh tự nhiên VN kéo được người | 2–3 tuần, ~8 giờ | 0 |
| 6 | Founder tự dùng vòng lõi (đợt 1–2) | App đủ thay app cũ cho chính founder | 2 tuần liền sau khi xong đợt 2 | 0 |
| 7 | Beta kín 30 người | Người dùng quay lại; khoảnh khắc aha ngày thứ hai có xảy ra | 4 tuần | 0 |
| 8 | Ra mắt Microsoft Store + gói Pro | Chuyển đổi ≥3% | 6 tháng | Phí cổng thanh toán |

## Từng thí nghiệm

### 1. Phỏng vấn khách hàng (bắt buộc đầu tiên)

- **Giả định:** người làm nhiều mảng trên laptop Windows thấy quá tải khi lập kế hoạch ngày; họ đang trả tiền hoặc tự chế cách xoay xở; xem kế hoạch trên điện thoại qua Google Calendar là chấp nhận được.
- **Cách chạy:** ghi lại trước 5+ cuộc trò chuyện founder đã có theo mẫu, nhãn `[Founder-reported]`. Rồi phỏng vấn thêm để đủ 10–15 người thuộc persona chính (`01-discovery/target-audience.md`). 25–30 phút, hỏi về lần gần nhất, không chào hàng.
- **Đo:** số người nêu nỗi đau không cần gợi ý; số người đang trả tiền cho công cụ lập kế hoạch hoặc tự chế (sổ, Excel, Notion template); số người loại vì thiếu mobile; từ ngữ họ dùng.
- **Xác nhận:** ≥6/10 nêu nỗi đau không cần gợi ý, ≥3/10 đang trả tiền hoặc tự chế, <30% coi thiếu mobile là lý do loại.
- **Bác bỏ:** <4/10 nêu nỗi đau, hoặc >50% loại vì thiếu mobile.

### 2. Landing page + đặt trước

- **Giả định:** người Việt trả 799.000đ trọn đời cho một planner Windows chưa có, dựa trên lời hứa và ảnh thiết kế.
- **Cách chạy:** một trang, ảnh màn Hôm nay thật từ Subframe, hai biến thể tiêu đề (kết quả "Mỗi sáng biết hôm nay làm gì, tối được nghỉ" vs. sản phẩm "Planner gọn cho Windows, bằng tiếng Việt"). Nút danh sách chờ miễn phí và nút đặt trước qua VietQR, hoàn tiền đủ nếu không ra mắt trước 12/2027. Đưa link vào các bài ở thí nghiệm 5.
- **Đo:** lượt ghé, tỉ lệ để email, số đơn đặt trước, tiêu đề nào thắng.
- **Xác nhận:** ≥20 email và ≥5 đơn có trả tiền (mốc M0 ở `02-strategy/go-to-market.md`).
- **Bác bỏ:** 0 đơn sau ≥50 lượt ghé có chủ đích từ cộng đồng, hoặc <3 đơn sau 4 tuần và ≥300 lượt ghé.

### 3. Wizard of Oz: Google Calendar thay mobile

- **Giả định:** người dùng chấp nhận xem kế hoạch trên điện thoại qua Google Calendar thay vì một app riêng.
- **Cách chạy:** chọn 5–8 người từ thí nghiệm 1. Mỗi tối họ nhắn founder việc ngày mai; founder đẩy thành khối giờ vào một lịch "Snow Rise" trong Google Calendar của họ. Chạy 5 ngày làm việc.
- **Đo:** số ngày họ mở lịch trên điện thoại; họ có muốn tự sửa trên điện thoại không; phản hồi cuối tuần.
- **Xác nhận:** ≥5/8 dùng ≥3/5 ngày và nói đủ dùng.
- **Bác bỏ:** đa số bỏ sau 2 ngày hoặc cần sửa việc trên điện thoại hằng ngày.

### 4. Fake door tiếng Anh cho người rời To Do

- **Giả định:** người dùng To Do cá nhân trên Windows tìm một thay thế local-first và trả tiền.
- **Cách chạy:** bản tiếng Anh của landing ("A calm Microsoft To Do replacement for Windows"), danh sách chờ, không đặt trước. Đăng một lần ở r/microsoft_todo hoặc r/productivity, một lần trên AlternativeTo nếu được.
- **Đo:** email quốc tế, câu hỏi về trình nhập, mobile, Outlook.
- **Xác nhận:** ≥100 email trong 2 tuần → cân nhắc lại nhánh B ở M1.
- **Bác bỏ:** <20 email → bỏ hẳn cửa sổ To Do, ghi ADR.

### 5. Thử kênh nội dung

- **Giả định:** kênh tự nhiên ở VN (group Notion VN, Voz, TikTok/Threads về productivity) đưa được người tới landing.
- **Cách chạy:** 3 nội dung: bài "Cách mình khép ngày lúc 7 giờ" (group Notion VN), bài trên Voz mục phần mềm, một video ngắn quay màn thiết kế. Không quảng cáo trả tiền.
- **Đo:** lượt click về landing theo kênh (UTM), email theo kênh.
- **Xác nhận:** ít nhất một kênh mang ≥100 lượt ghé và ≥10 email.
- **Bác bỏ:** cả ba kênh <30 lượt ghé → mô hình người dùng hoạt động ở `05-financial/` quá lạc quan.

### 6. Founder tự dùng

- **Giả định:** vòng lõi (đợt 1–2) thay được app founder đang dùng.
- **Cách chạy:** dùng Snow Rise làm app duy nhất 14 ngày liền. Ghi nhật ký mỗi lần muốn quay lại app cũ.
- **Xác nhận:** 2 tuần liền (tiêu chí xong của PRD).
- **Bác bỏ:** quay lại app cũ trước 14 ngày vì thiếu tính năng lõi.

### 7. Beta kín 30 người

- **Giả định:** người dùng quay lại vào ngày thứ hai và sau 4 tuần.
- **Cách chạy:** mời từ danh sách chờ, ưu tiên người đặt trước. Telemetry tối thiểu có xin phép (mở app theo ngày) hoặc khảo sát hằng tuần, vì vòng lõi chưa có telemetry (`04-product/mvp-definition.md`).
- **Xác nhận:** ≥60% dùng ≥3 ngày tuần đầu; ≥25% còn dùng tuần 4.
- **Bác bỏ:** <30% tuần đầu hoặc <10% tuần 4.

### 8. Ra mắt và bán

- **Giả định:** chuyển đổi Miễn phí → trả tiền ≥3%.
- **Đo:** người cài từ Store, người hoạt động, người trả tiền, cơ cấu gói.
- **Xác nhận:** ≥3% sau 6 tháng; ≥30 người trả tiền (không tính đặt trước).
- **Bác bỏ:** <1% sau 6 tháng.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không có thí nghiệm nào đã chạy; mọi kết luận về khả năng bán vẫn là giả thuyết.

**Cờ vàng (Yellow Flags):**
- Thí nghiệm 7 cần đo giữ chân mà vòng lõi chưa có telemetry; phải thêm đo tối thiểu có xin phép hoặc dùng khảo sát.
- Thí nghiệm 2 dùng ảnh thiết kế, có thể đánh giá cao hơn sản phẩm thật.

## Nguồn
- `01-discovery/research-gate.md`, `target-audience.md`; `02-strategy/go-to-market.md`; `04-product/mvp-definition.md`, `user-journey.md`; `05-financial/projections.md`; `references/customer-interview.md` của skill.
