# Hành trình người dùng

**Phase:** 6 · Product
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp–Trung bình (dựa trên persona và hành vi mua suy từ nghiên cứu; chưa quan sát người dùng thật)

---

Persona: Minh Thư, 29 tuổi, designer full-time kiêm freelance, laptop Windows, TP.HCM (`01-discovery/target-audience.md`). Phạm vi: MVP vòng lõi (`mvp-definition.md`).

## Bản đồ hành trình

| Giai đoạn | Điểm chạm | Thư làm gì | Cảm xúc | Rủi ro rơi rụng | Giảm thiểu |
|---|---|---|---|---|---|
| **1. Khám phá** | Bài trong group Notion VN; video ngắn "khép ngày lúc 7 giờ"; tìm "phần mềm nhắc việc trên máy tính"; Microsoft Store | Thấy ảnh màn Hôm nay, đọc một câu | Tò mò, nghi ngờ ("lại một app nữa") | "Mình đã có TickTick / Notion rồi" | Nói vào điều TickTick, Notion không có: mục tiêu đầu ngày, tối được nghỉ, nhẹ. Ảnh thật, không mockup |
| **2. Cân nhắc** | Landing page, trang Store | Xem giá, xem có app điện thoại không | Cân nhắc, lo "app của một người làm" | Không có mobile; sợ app bị bỏ | Nói thẳng: "Kế hoạch hiện trên Google Calendar ở điện thoại"; cam kết xuất dữ liệu mọi lúc; build-in-public cho thấy người làm còn đó |
| **3. Cài đặt** | Microsoft Store hoặc winget | Cài, mở lần đầu | Hy vọng | SmartScreen cảnh báo; app nặng | Ký mã; phát hành qua Store; app mở nhanh |
| **4. Onboarding** | 3 bước: giờ làm, 2–3 channel, kết nối Google (bỏ qua được) | Đặt channel "Công ty", "Freelance", "Nhà" | Thấy được hiểu ("đúng là mình làm nhiều mảng") | Bắt nhập quá nhiều; OAuth Google đáng sợ | Tối đa 3 bước; Google để sau được; giải thích một câu vì sao cần quyền lịch |
| **5. Ngày đầu** | Màn Hôm nay | Thêm 5–8 việc, đặt một mục tiêu tuần | Nhẹ hơn khi thấy hết việc một chỗ | Danh sách trống, không biết bắt đầu | Gợi ý thêm mục tiêu đầu tiên; Thêm việc nhanh bằng phím N |
| **6. ⭐ Khoảnh khắc aha** | **Sáng ngày thứ hai**: mở app, thấy việc dở hôm qua nằm gọn ở đầu danh sách, không đỏ, mục tiêu ở trên | Chọn việc cho hôm nay trong vài phút | **"À, không bị trách. Biết ngay hôm nay làm gì."** | Không quay lại vào ngày thứ hai | Nhắc đầu ngày (bản 1.1); app tự khởi động ở khay |
| **7. Thói quen tuần 1–2** | Thêm việc nhanh khi đang làm; kéo việc vào Bảng tuần tối Chủ Nhật | Lập kế hoạch tuần | Kiểm soát | Việc giao qua Zalo trên điện thoại không vào được app | Thêm việc nhanh từ desktop; đường ghi nhanh từ điện thoại xem xét sau (Google Tasks/Calendar) |
| **8. Khép ngày** | Tối 7 giờ: việc dở tự sang hôm sau | Đóng laptop | **Tối được nghỉ** | Không có khoảnh khắc khép ngày rõ trong vòng lõi | Nhắc cuối ngày (bản 1.1) |
| **9. Chạm giới hạn Miễn phí** | Muốn kết nối Google Calendar hoặc widget | Xem gói Pro | Cân nhắc giá | "Sao phải trả khi TickTick miễn phí?" | Giá 399.000đ/năm rẻ hơn TickTick VN ~38%; trọn đời cho người ngại thuê bao |
| **10. Trả tiền** | VietQR hoặc Microsoft Store | Mua gói năm hoặc trọn đời | Ủng hộ người làm | Thanh toán rườm rà; không tự gia hạn | VietQR có webhook kích hoạt ngay; nhắc gia hạn trước 7 ngày |
| **11. Dùng lâu dài, giới thiệu** | Nhìn lại tuần; chia sẻ ảnh màn | Kể cho đồng nghiệp | Gắn bó | Productivity giữ chân kém nhất các nhóm (28,2% sau 12 tháng) [Data, T1] | Dữ liệu trên máy giúp quay lại dễ (tái kích hoạt 36%); màn người dùng muốn khoe (như "Done for the day" của Sunsama) |

## Khoảnh khắc aha

**Sáng ngày thứ hai, khi việc dở hôm qua xuất hiện gọn ở đầu danh sách Hôm nay, không bị tô đỏ, và mục tiêu nằm phía trên.** Đây là lúc ba khác biệt (mục tiêu đầu ngày, việc dở trôi có chủ đích, không trách) hiện ra cùng lúc mà không cần giải thích [Opinion].

Hệ quả cho sản phẩm:
- Mọi thứ trong ngày đầu phải dẫn tới việc **có ít nhất vài việc và một mục tiêu** trước khi tắt máy, để sáng hôm sau có gì để thấy.
- **Nhắc đầu ngày** (Should, bản 1.1) là đòn bẩy giữ chân trực tiếp nhất cho khoảnh khắc này; cân nhắc kéo nó vào 1.0.

## Điểm rơi rụng lớn nhất

1. **Giữa giai đoạn 2 và 3** vì không có mobile. Chưa có số đo; là khoảng trống lớn nhất ở `target-audience.md`.
2. **Ngày thứ hai** nếu người dùng không mở lại app. Không có telemetry thì không thấy được (`mvp-definition.md`, cờ đỏ).
3. **Giai đoạn 9** vì thói quen miễn phí ở VN.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Khoảnh khắc aha rơi vào ngày thứ hai; người không quay lại sẽ không bao giờ thấy nó, và vòng lõi chưa có nhắc đầu ngày.

**Cờ vàng (Yellow Flags):**
- Việc giao qua Zalo trên điện thoại không có đường vào app.
- Hành trình chưa được quan sát với người dùng thật.

## Nguồn
- `01-discovery/target-audience.md`, `raw/customer-voice.md`, `raw/competitor-gtm.md`, `market-analysis.md`; `02-strategy/business-model.md`, `go-to-market.md`; `04-product/mvp-definition.md`.
