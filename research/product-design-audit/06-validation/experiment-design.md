# Thiết kế 3 thí nghiệm hàng đầu

**Phase:** 8 · Validation
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình

---

Ba thí nghiệm này chạy trong tháng đầu (`../action-plan-30-days.md`), trước khi viết code. Cả ba cộng lại tốn ~30 giờ và ~0,5 triệu đồng, và trả lời ba giả định nặng nhất của mô hình tài chính: A1/A3 (đau và trả tiền), A6 (chỉ desktop là đủ), A5 (đủ người dùng) ở `assumptions-tracker.md`.

---

## Thí nghiệm 1: Phỏng vấn khách hàng

| | |
|---|---|
| **Giả thuyết** | Người 24–35 tuổi làm nhiều mảng (full-time + freelance/học/việc nhà) trên laptop Windows thấy lập kế hoạch ngày làm họ quá tải; họ đã thử app hoặc tự chế cách xoay xở; xem kế hoạch qua Google Calendar trên điện thoại là đủ |
| **Phương pháp** | Ghi lại 5+ cuộc đã có (`[Founder-reported]`); phỏng vấn mới đến đủ 10–15 người. 25–30 phút, qua Google Meet hoặc gặp trực tiếp. Không cho xem Snow Rise trước khi hết phần vấn đề |
| **Chỉ số** | Tỉ lệ nêu nỗi đau không cần gợi ý; tỉ lệ đang trả tiền hoặc tự chế; tỉ lệ loại vì thiếu mobile; số người dùng Claude Code |
| **Thành công** | ≥6/10 nêu nỗi đau; ≥3/10 trả tiền hoặc tự chế; <30% loại vì thiếu mobile |
| **Dòng thời gian** | Tuần 1: nhắn 30 người, xếp lịch, phỏng vấn 5. Tuần 2: phỏng vấn 5–10, tổng hợp |

**Tìm người (Tuần 1):** mạng quen biết (đồng nghiệp design, freelancer); group Notion Việt Nam; group freelancer, designer Việt trên Facebook; người bình luận về TickTick/Notion trên Voz. Lọc bằng 3 câu: dùng laptop Windows hằng ngày? làm từ 2 mảng việc trở lên? tuần qua có lập kế hoạch bằng bất cứ cách nào?

**Tin nhắn mời (mẫu):**

> Chào [tên], mình là [tên], đang tìm hiểu cách người làm nhiều việc cùng lúc lên kế hoạch ngày. Mình không bán gì cả, chỉ muốn nghe bạn kể khoảng 25 phút qua Meet. Bạn có rảnh một buổi trong tuần này không? Cảm ơn bạn nhiều.

**Kịch bản phỏng vấn:**

*Mở đầu (2 phút):* "Cảm ơn bạn. Mình đang tìm hiểu, không bán gì. Không có câu trả lời đúng sai; bạn càng kể thật càng giúp mình. Mình ghi chú được không?"

*Bối cảnh (5 phút):*
1. Kể mình nghe một ngày làm việc hôm qua của bạn, từ lúc mở máy.
2. Bạn đang làm những mảng việc nào? Mảng nào chiếm nhiều nhất?
3. Bạn dùng gì để nhớ và sắp việc? (app, sổ, Zalo tự nhắn, lịch…)

*Vấn đề (10 phút):*
4. Lần gần nhất bạn thấy ngày của mình bị rối là khi nào? Chuyện gì đã xảy ra?
5. Cuối ngày còn việc chưa xong thì bạn làm gì với nó? Cảm thấy thế nào?
6. Việc như vậy xảy ra bao lâu một lần?
7. Bạn đã thử những app hay cách nào? Sao bạn bỏ?
8. Nếu sửa được một điều trong cách bạn lên kế hoạch, bạn sửa gì?

*Tín hiệu hành vi (8 phút):*
9. Bạn từng trả tiền cho app hay sổ lập kế hoạch chưa? Cái gì, bao nhiêu, còn trả không?
10. Bạn có tự làm template, bảng tính, hệ thống riêng không? Cho mình xem được không?
11. Trên điện thoại bạn xem việc của ngày bằng gì? Nếu kế hoạch chỉ hiện trong Google Calendar trên điện thoại thì có đủ không?
12. Bạn có dùng ChatGPT hay Claude để sắp việc không? Có dùng Claude Code không?

*Kết thúc (3 phút):*
13. Có điều gì về chuyện này mình chưa hỏi mà bạn thấy quan trọng?
14. Bạn có biết ai cũng hay bị như vậy không?
15. Khi mình có bản thử, mình nhắn bạn được không?

**Mẫu ghi chép:** dùng mẫu trong `references/customer-interview.md` của skill, lưu ở `00-intake/interviews/interview-{N}.md`; tổng hợp ở `00-intake/interview-synthesis.md`. Khi xong, chạy lại skill để vào Interview Gate và nâng tài chính lên Stage B.

---

## Thí nghiệm 2: Landing page + đặt trước trọn đời

| | |
|---|---|
| **Giả thuyết** | Người Việt thuộc persona chính trả 799.000đ đặt trước gói trọn đời cho một planner Windows chưa ra mắt |
| **Phương pháp** | Một trang tĩnh, hai biến thể tiêu đề chia đều. Danh sách chờ miễn phí + đặt trước qua VietQR (SePay/PayOS), cam kết hoàn tiền đủ nếu chưa ra mắt trước 12/2027 |
| **Chỉ số** | Lượt ghé theo kênh (UTM); tỉ lệ để email; số đơn đặt trước; tiêu đề thắng |
| **Thành công** | ≥20 email và ≥5 đơn có trả tiền trong 4 tuần |
| **Dòng thời gian** | Tuần 2: dựng trang. Tuần 2–4: đưa link vào thí nghiệm kênh và cuối mỗi buổi phỏng vấn |

**Dàn ý copy:**

1. **Tiêu đề A (kết quả):** "Mỗi sáng biết hôm nay làm gì. Tối được nghỉ."
   **Tiêu đề B (sản phẩm):** "Planner gọn cho Windows, bằng tiếng Việt."
2. **Câu phụ:** "Snow Rise đặt mục tiêu của bạn ở đầu ngày, để việc dở tự sang hôm sau mà không tô đỏ, và nằm gọn trên laptop của bạn."
3. **Ảnh:** màn Hôm nay từ Subframe, dữ liệu thật của một ngày (công ty, freelance, nhà).
4. **Ba điểm:**
   - Mục tiêu ở đầu ngày: biết việc nào thật sự quan trọng.
   - Việc dở không bị trách: tự sang hôm sau, sau 4 ngày thì vào danh sách chờ.
   - Native Windows, dữ liệu trên máy: mở nhanh, không cần tài khoản, xuất dữ liệu bất cứ lúc nào.
5. **Câu hỏi về điện thoại:** "Kế hoạch hiện trên Google Calendar ở điện thoại của bạn."
6. **Giá:** Miễn phí cho phần lập kế hoạch ngày. Pro 399.000đ/năm. **Trọn đời 999.000đ, đặt trước 799.000đ.**
7. **Ai làm:** một câu về founder, link build-in-public.
8. **Nút:** "Nhận tin khi ra mắt" (email) · "Đặt trước trọn đời 799.000đ".
9. **Cam kết:** hoàn tiền đủ nếu chưa ra mắt trước 12/2027.

Không dùng chữ "task", "rollover" trên landing (`03-brand/tone-of-voice.md`).

---

## Thí nghiệm 3: Wizard of Oz Google Calendar

| | |
|---|---|
| **Giả thuyết** | Người dùng chấp nhận xem kế hoạch ngày trên điện thoại qua Google Calendar, không cần app riêng |
| **Phương pháp** | 5–8 người từ thí nghiệm 1 có dùng Google Calendar trên điện thoại. Mỗi tối họ nhắn founder 3–6 việc cho ngày mai; founder tạo lịch "Snow Rise (thử)" và đẩy các khối giờ vào. 5 ngày làm việc |
| **Chỉ số** | Số ngày mở lịch trên điện thoại (tự báo mỗi tối); số lần muốn sửa việc trên điện thoại; trả lời khảo sát cuối |
| **Thành công** | ≥5/8 dùng ≥3/5 ngày và trả lời "đủ dùng" |
| **Dòng thời gian** | Tuần 3 |

**Khảo sát cuối (5 câu):**
1. Trong 5 ngày, bạn mở lịch trên điện thoại mấy ngày?
2. Lúc nào bạn cần xem việc trên điện thoại nhất?
3. Có lúc nào bạn muốn thêm hoặc sửa việc ngay trên điện thoại không? Bao nhiêu lần?
4. Nếu chỉ xem được trên điện thoại (sửa trên laptop), bạn có dùng không? (Có / Có nhưng phiền / Không)
5. Điều gì làm bạn khó chịu nhất trong tuần thử?

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện cờ nào ở thiết kế; rủi ro nằm ở việc có chạy hay không.

**Cờ vàng (Yellow Flags):**
- Người quen của founder dễ trả lời dễ chịu; cần ít nhất một nửa số người phỏng vấn là người lạ.
- Wizard of Oz đo hành vi trong một tuần, chưa đo được thói quen dài hạn.

## Nguồn
- `references/customer-interview.md` của skill; `01-discovery/target-audience.md`; `02-strategy/positioning.md`, `business-model.md`; `03-brand/tone-of-voice.md`; `04-product/user-journey.md`.
