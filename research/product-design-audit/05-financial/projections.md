# Dự phóng

**Phase:** 7 · Financial
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp

**Giai đoạn mô hình tài chính:** A — Dựa trên giả định | Mọi dự phóng là giả thuyết cần kiểm chứng, không phải dự báo.

---

## Ba kịch bản

| | Thận trọng | **Cơ sở** | Lạc quan |
|---|---|---|---|
| Người dùng hoạt động cuối năm 1 / 2 / 3 | 500 / 1.500 / 3.000 | 1.500 / 4.000 / 8.000 | 5.000 / 12.000 / 25.000 |
| Chuyển đổi | 2% | 3% | 5% |
| Gia hạn gói năm | 25% | 35% | 45% |
| Tiếng Anh, quốc tế | Từ năm 2, tỉ trọng 20–30% | Từ năm 2, 30–50% | Từ năm 1 (kịp cửa sổ To Do), 30–60% |
| Đặt trước ở M0 | 2 | 10 | 30 |
| Điều phải đúng | — | Kênh tự nhiên VN chạy; tiếng Anh ra trong 2027 | Một lần lan truyền mạnh + bản tiếng Anh kịp ~04/2027 |
| **Doanh thu năm 1** | 6,7 triệu đồng | **31 triệu** | 212 triệu |
| **Doanh thu năm 2** | 17 triệu | **77 triệu** | 459 triệu |
| **Doanh thu năm 3** | 36 triệu | **173 triệu** | 1,0 tỷ |
| Chi phí tiền mặt mỗi năm | ~1–3 triệu + ~12% doanh thu | như bên | như bên |
| **Lãi tiền mặt năm 3** | ~29 triệu | **~150 triệu** | ~880 triệu |

[Estimate. Cách tính ở `revenue-model.md`; chi phí ở `cost-structure.md`.]

Kịch bản lạc quan đòi bản tiếng Anh và trình nhập To Do trước ~04/2027, mà `04-product/feature-prioritization.md` cho thấy gần như không khả thi với 10–20 giờ/tuần. **Nên coi kịch bản lạc quan là trần lý thuyết, không phải mục tiêu** [Opinion].

## Dòng tiền

| Giai đoạn | Tiền vào (cơ sở) | Tiền ra | Số dư cộng dồn |
|---|---|---|---|
| 12/2026 – 01/2027 (M0) | 8 triệu (đặt trước) | ~0,5 triệu (domain) | +7,5 triệu |
| 02 – 05/2027 (build) | 0 | ~1 triệu | +6,5 triệu |
| 06 – 12/2027 (ra mắt VN) | ~13 triệu | ~2 triệu | +17,5 triệu |
| 01 – 05/2028 | ~13 triệu | ~2 triệu | +28,5 triệu |
| Năm 2 (06/2028 – 05/2029) | ~77 triệu | ~10 triệu | ~+95 triệu |
| Năm 3 | ~173 triệu | ~22 triệu | ~+245 triệu |

[Estimate, triệu đồng.] Dòng tiền **dương từ M0** nhờ đặt trước và chi phí gần 0. Nếu thí nghiệm đặt trước không ra đơn nào, dòng tiền âm vài triệu đồng tới ra mắt, vẫn trong ngân sách.

## Nhu cầu gọi vốn và runway

- **Không cần gọi vốn.** Chi phí tiền mặt ~1–3 triệu đồng/năm nằm trong ngân sách dưới 5 triệu.
- **Runway tiền mặt: không giới hạn** với mô hình side project.
- **Runway thật là thời gian và động lực của founder.** Mảng này không hợp vốn mạo hiểm (`01-discovery/industry-trends.md`); gọi vốn chỉ đáng xét khi có traction quốc tế rõ ở kịch bản lạc quan.

## Bảng độ nhạy giả định

5 giả định mà nếu sai sẽ làm thay đổi dự phóng nhiều nhất.

| # | Giả định | Giá trị hiện tại | Nếu tệ hơn 50% | Cách thẩm định |
|---|---|---|---|---|
| 1 | Người Việt trả tiền cho app lập kế hoạch | ≥10 đơn đặt trước 799.000đ; chuyển đổi 3% | 5 đơn; chuyển đổi 1,5% → doanh thu năm 1 ~15 triệu, năm 3 ~85 triệu | Trang đặt trước ở M0; phỏng vấn 10–15 người |
| 2 | Số người dùng hoạt động từ kênh tự nhiên | 1.500 cuối năm 1 | 750 → doanh thu giảm một nửa; không đủ 100 người trả tiền ở M4 | Đo lượt đọc bài SEO, cài từ Store, thành viên beta trong 3 tháng đầu |
| 3 | Chỉ desktop là đủ (Google Calendar thay mobile) | Không làm giảm giữ chân đáng kể | Giữ chân tuần 4 còn ~12% → người dùng hoạt động giảm ~50% | Câu hỏi trong phỏng vấn; khảo sát thoát ở beta |
| 4 | Có bản tiếng Anh và người trả tiền quốc tế từ năm 2 | 30% năm 2, 50% năm 3 | 15% / 25% → năm 3 giảm ~25% (~130 triệu) | Ra bản tiếng Anh, đo trang Store quốc tế, r/ClaudeAI, AlternativeTo |
| 5 | Gia hạn gói năm | 35% | 17,5% → doanh thu năm 3 giảm ~5%; tác động nhỏ vì phần lớn doanh thu là người mới | Chỉ biết sau 12 tháng; theo dõi tỉ lệ dùng tháng 10–12 của người mua năm |

**Đọc bảng:** ba giả định đầu là **một câu hỏi duy nhất**: persona chính có dùng và trả tiền không. Thí nghiệm rẻ nhất trả lời được cả ba là **phỏng vấn + đặt trước** trước khi viết code.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Kịch bản cơ sở năm 1 chỉ ~31 triệu đồng; Snow Rise chưa phải nguồn thu đáng kể trong 2 năm đầu.
- Kịch bản lạc quan phụ thuộc mốc 04/2027 gần như không khả thi.

**Cờ vàng (Yellow Flags):**
- Mọi kịch bản dựa trên giả định chưa kiểm (Stage A).
- Doanh thu dài hạn dựa vào bản tiếng Anh, mâu thuẫn với chiến lược tiếng Việt trước (V1).

## Nguồn
- `05-financial/revenue-model.md`, `cost-structure.md`; `04-product/feature-prioritization.md`; `01-discovery/industry-trends.md`, `market-analysis.md`.
