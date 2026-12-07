# Kế hoạch 30 ngày

**Phase:** Tổng kết
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình

---

07/12/2026 – 03/01/2027. Mỗi tuần 10–20 giờ, tiền mặt cả tháng ~0,5 triệu đồng (domain). **Không viết code sản phẩm trong tháng này**, trừ một thử kỹ thuật nhỏ ở tuần 3. Template ở `06-validation/experiment-design.md`; ngưỡng dừng ở `06-validation/kill-criteria.md`.

## Tuần 1 (07–13/12): Khám phá khách hàng

1. **Ghi lại 5+ cuộc trò chuyện đã có** vào `00-intake/interviews/interview-{N}.md`, nhãn `[Founder-reported]`: họ là ai, đang dùng gì, nói gì nguyên văn. ~2 giờ.
2. **Nhắn 30 người** theo tin nhắn mẫu: 10 người quen (đồng nghiệp design, freelancer), 10 người trong group Notion Việt Nam và group freelancer, 10 người bình luận về TickTick/Notion trên Voz. Ít nhất một nửa là người lạ. ~2 giờ.
3. **Phỏng vấn 5 người** theo kịch bản 15 câu, 25–30 phút mỗi buổi; ghi chép ngay sau buổi. ~5 giờ.
4. **Mua domain**, giữ tên trên Microsoft Store (tài khoản cá nhân), tra nhanh nhãn hiệu "Snow Rise" trên IP Việt Nam và WIPO. ~2 giờ.

## Tuần 2 (14–20/12): Thí nghiệm thẩm định

1. **Phỏng vấn thêm 5–10 người** để đủ 10–15. Tới cuối tuần, viết `00-intake/interview-synthesis.md`: bao nhiêu người nêu nỗi đau không cần gợi ý, bao nhiêu đang trả tiền hoặc tự chế, bao nhiêu loại vì thiếu mobile. ~7 giờ.
2. **Dựng landing page** theo dàn ý copy, hai tiêu đề A/B, ảnh màn Hôm nay từ Subframe, nút danh sách chờ và đặt trước 799.000đ qua VietQR (SePay hoặc PayOS), cam kết hoàn tiền. ~5 giờ.
3. **Dựng bản tiếng Anh** của landing (chỉ danh sách chờ) cho fake door người rời To Do. ~1 giờ.
4. **Kiểm K1** (`kill-criteria.md`): dưới 4/10 nêu nỗi đau hoặc dưới 2/10 trả tiền/tự chế thì dừng ý định bán, chuyển Snow Rise về app cá nhân.

## Tuần 3 (21–27/12): Chốt phạm vi MVP

1. **Đăng 3 nội dung** có UTM về landing: bài "Cách mình khép ngày lúc 7 giờ" ở group Notion Việt Nam, bài ở Voz mục phần mềm, một video ngắn quay màn thiết kế. Đăng bản tiếng Anh một lần ở r/productivity hoặc r/microsoft_todo. ~4 giờ.
2. **Chạy Wizard of Oz** 5 ngày với 5–8 người từ phỏng vấn: tối họ nhắn việc, founder đẩy khối giờ vào lịch "Snow Rise (thử)" trong Google Calendar của họ; cuối tuần gửi khảo sát 5 câu. ~5 giờ.
3. **Thử kỹ thuật:** dựng app Tauri rỗng, xuất gói MSIX, nộp thử lên Microsoft Store tài khoản cá nhân. Trả lời giả định A14 trước khi tin "chi phí ~1–3 triệu/năm". ~3 giờ.
4. **Chốt phạm vi** dựa trên phỏng vấn: giữ, làm giả hoặc bỏ từng tính năng trong vòng lõi 10 tính năng (`04-product/mvp-definition.md`). Nếu người được phỏng vấn đòi một tính năng không có trong danh sách nhiều lần, ghi lại. ~2 giờ.

## Tuần 4 (28/12 – 03/01/2027): Quyết định go/no-go

1. **Đọc số:** email, đơn đặt trước, tiêu đề thắng, kênh tốt nhất, email quốc tế, kết quả Wizard of Oz. Kiểm K2, K3, K4. ~2 giờ.
2. **Chạy lại skill `product-design`** với dữ liệu phỏng vấn để qua Interview Gate và nâng tài chính lên Stage B (dùng số đặt trước, tỉ lệ email thật). ~2 giờ.
3. **Quyết định và ghi ADR:**
   - Đi tiếp để bán hay giữ làm app cá nhân.
   - Cắt bản 1.0 xuống vòng lõi (sửa PRD).
   - Bỏ hay nhắm cửa sổ To Do.
   ~3 giờ.
4. **Nếu đi tiếp:** lập kế hoạch đợt 1 (dữ liệu, hoàn tác, Việc, Channel, Hôm nay) trong `planning/`, mốc 10 tuần (K5), và lịch đăng build-in-public hằng tuần. **Nếu dừng ý định bán:** hoàn tiền đặt trước, viết một dòng cảm ơn danh sách chờ, cắt PRD về phạm vi founder tự dùng. ~3 giờ.

## Chỉ số cuối tháng

| Chỉ số | Mục tiêu |
|---|---|
| Phỏng vấn đã ghi lại | ≥10 (gồm 5+ đã có) |
| Nêu nỗi đau không cần gợi ý | ≥6/10 |
| Email danh sách chờ (VN) | ≥20 |
| Đơn đặt trước có trả tiền | ≥5 |
| Wizard of Oz "đủ dùng" | ≥5/8 |
| Quyết định go/no-go ghi thành ADR | Có |

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện cờ nào ở kế hoạch.

**Cờ vàng (Yellow Flags):**
- Tuần 3–4 rơi vào Giáng sinh và Tết Dương lịch: người được mời có thể trả lời chậm. Nếu thiếu số liệu, kéo dài tuần 4 thêm một tuần thay vì hạ ngưỡng.
- Tuần 2 nặng (~13 giờ); với 10 giờ/tuần, bỏ bản tiếng Anh sang tuần 3.

## Nguồn
- `06-validation/validation-playbook.md`, `experiment-design.md`, `kill-criteria.md`; `04-product/mvp-definition.md`; `02-strategy/go-to-market.md`.
