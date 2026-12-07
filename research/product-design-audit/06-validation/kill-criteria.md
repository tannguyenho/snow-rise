# Điều kiện dừng hoặc pivot

**Phase:** 8 · Validation
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình

---

Viết ra trước khi có kết quả để chống tư duy chi phí chìm. "Dừng" ở đây là **dừng ý định bán**; Snow Rise vẫn có thể là app founder tự dùng. Mỗi điều kiện gắn với một thí nghiệm ở `validation-playbook.md`.

| # | Điều kiện | Thí nghiệm | Khi nào kiểm | Làm gì nếu xảy ra |
|---|---|---|---|---|
| K1 | **Ít hơn 4/10 người được phỏng vấn** nêu nỗi đau lập kế hoạch ngày (quá tải, rối, việc dở) mà không cần gợi ý, **hoặc ít hơn 2/10** đang trả tiền hay tự chế cách xoay xở | 1 | Cuối tuần 2 (~20/12/2026) | Dừng ý định bán. Giữ làm app cá nhân với phạm vi nhỏ nhất |
| K2 | **0 đơn đặt trước** sau ≥50 lượt ghé có chủ đích từ cộng đồng, **hoặc dưới 3 đơn** sau 4 tuần và ≥300 lượt ghé | 2 | ~03/01/2027 | Thử một lần với giá thấp hơn (gói năm 299.000đ); vẫn dưới ngưỡng thì dừng ý định bán ở VN, xem lại nhánh quốc tế |
| K3 | **Hơn 50%** người phỏng vấn hoặc người thử Wizard of Oz loại vì thiếu app điện thoại | 1, 3 | Cuối tuần 3 | Pivot: nhắm người làm việc chủ yếu trên desktop (designer, dev) thay vì persona rộng; hoặc cân nhắc thêm đường ghi nhanh từ điện thoại trước 1.0 |
| K4 | **Ít hơn 20 email** quốc tế sau 2 tuần fake door tiếng Anh | 4 | Cuối tuần 4 | Bỏ hẳn cửa sổ To Do; ghi ADR; không làm bản tiếng Anh trong 2027 |
| K5 | **Đợt 1 chưa xong sau 10 tuần**, hoặc vòng lõi chưa đủ cho beta trước **09/2027** | 6 | 02/2027 và 09/2027 | Cắt tiếp phạm vi (bỏ Bảng tuần hoặc Google Calendar ra khỏi 1.0); nếu vẫn trễ, dừng ý định bán |
| K6 | **Founder quay lại app cũ** trước khi dùng vòng lõi 14 ngày liền | 6 | Sau đợt 2 | Sửa đúng chỗ khiến founder bỏ trước khi mời beta; lặp lại 2 lần vẫn bỏ thì dừng |
| K7 | Beta: **dưới 30%** dùng ≥3 ngày tuần đầu, **hoặc dưới 10%** còn dùng ở tuần 4 | 7 | Cuối beta | Không ra mắt bán; phỏng vấn người bỏ; chỉ ra mắt khi qua ngưỡng |
| K8 | Sau 6 tháng bán: chuyển đổi **dưới 1%**, hoặc **dưới 15 người trả tiền** (không tính đặt trước) | 8 | ~12/2027 | Dừng đầu tư thời gian cho phần bán; giữ app miễn phí hoặc mã nguồn mở |

**Ghi chú về ngưỡng M4:** `02-strategy/go-to-market.md` đặt M4 là 100 người trả tiền, cao hơn kịch bản cơ sở (~25–30 người sau 6 tháng bán, `05-financial/revenue-model.md`). Nên dùng **30 người** làm mục tiêu M4 và **15 người** làm ngưỡng dừng (K8).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện cờ nào ở điều kiện; cờ đỏ thật là nếu founder bỏ qua chúng khi kết quả xấu.

**Cờ vàng (Yellow Flags):**
- Mục tiêu M4 100 người trả tiền ở GTM không khớp mô hình tài chính.

## Nguồn
- `06-validation/validation-playbook.md`; `04-product/mvp-definition.md` (ngưỡng đạt/dừng); `02-strategy/go-to-market.md`; `05-financial/revenue-model.md`.
