# Theo dõi giả định

**Phase:** 8 · Validation
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** —

---

Cập nhật cột Trạng thái sau mỗi thí nghiệm. Trạng thái: chưa kiểm · đang kiểm · đã xác nhận · đã bác bỏ. Số thí nghiệm trỏ về `validation-playbook.md`.

| # | Giả định | Độ tin cậy hiện tại | Cách kiểm | Thí nghiệm | Trạng thái |
|---|---|---|---|---|---|
| A1 | Người làm nhiều mảng trên laptop Windows thấy quá tải khi lập kế hoạch ngày | Trung bình (nghiên cứu cho thấy "quá tải/kiệt sức") | Phỏng vấn: nêu không cần gợi ý | 1 | chưa kiểm |
| A2 | Mục tiêu đầu ngày và "không trách việc dở" là lý do chọn app | Thấp | Phỏng vấn; tiêu đề nào thắng ở landing | 1, 2 | chưa kiểm |
| A3 | Người Việt trả ~400.000đ/năm hoặc ~800.000–1.000.000đ trọn đời | Thấp | Đặt trước trọn đời 799.000đ | 2 | chưa kiểm |
| A4 | Chuyển đổi Miễn phí → trả tiền 3% | Thấp (benchmark B2C 2–5%) | Đo sau ra mắt | 8 | chưa kiểm |
| A5 | 1.500 người dùng hoạt động cuối năm 1 từ kênh tự nhiên | Thấp | Thử 3 kênh nội dung; danh sách chờ | 5, 2 | chưa kiểm |
| A6 | Xem kế hoạch qua Google Calendar trên điện thoại là đủ | Thấp | Wizard of Oz; câu hỏi phỏng vấn; khảo sát thoát beta | 3, 1, 7 | chưa kiểm |
| A7 | Người dùng quay lại vào ngày thứ hai (khoảnh khắc aha) | Thấp | Beta: mở app ngày 2; tuần 4 ≥25% | 7 | chưa kiểm |
| A8 | Vòng lõi 10 tính năng xong trong 4–6 tháng với 10–20 giờ/tuần | Thấp | Đo tốc độ đợt 1 | 6 | chưa kiểm |
| A9 | Founder dùng Snow Rise làm app chính 2 tuần liền | Trung bình (founder là người dùng mục tiêu) | Tự dùng | 6 | chưa kiểm |
| A10 | Người trả tiền VN chọn 60% năm, 30% trọn đời, 10% tháng | Thấp | Đặt trước + tháng đầu bán | 2, 8 | chưa kiểm |
| A11 | Gia hạn gói năm 35% | Thấp | Sau 12 tháng | 8 | chưa kiểm |
| A12 | Có người trả tiền quốc tế từ năm 2 (30%, rồi 50%) | Thấp | Fake door tiếng Anh; ra bản tiếng Anh | 4 | chưa kiểm |
| A13 | Người rời To Do đáng nhắm (nhánh B) | Thấp (Snow Rise khó kịp ~04/2027) | Fake door tiếng Anh | 4 | chưa kiểm |
| A14 | Tauri xuất được gói MSIX cho Microsoft Store; tài khoản Store cá nhân bán được | Trung bình | Dựng thử gói rỗng, nộp Store | — (kỹ thuật, M1) | chưa kiểm |
| A15 | Chi phí tiền mặt ~1–3 triệu đồng/năm | Trung bình–Cao | Theo dõi chi thực | — | chưa kiểm |
| A16 | Google OAuth với scope Calendar không cần CASA | Cao [Data, T1] | Nộp xác minh ở M1 | — | chưa kiểm |
| A17 | Tên "Snow Rise" không vướng nhãn hiệu ở VN | Trung bình | Tra cứu IP Việt Nam, WIPO | — | chưa kiểm |
| A18 | Agent trên Claude Code của người dùng là phần cộng thêm, không cần cho bán bản 1.0 | Trung bình | Phỏng vấn: bao nhiêu người dùng Claude Code | 1 | chưa kiểm |

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- 18/18 giả định chưa kiểm; 12 ở độ tin cậy Thấp.

**Cờ vàng (Yellow Flags):**
- A3, A5, A6 nhân với nhau trong mô hình doanh thu; một cái sai là cả mô hình lệch.

## Nguồn
- `05-financial/revenue-model.md`, `projections.md`; `01-discovery/confidence-dashboard.md`; `06-validation/validation-playbook.md`.
