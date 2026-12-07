# Cấu trúc chi phí

**Phase:** 7 · Financial
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (chi phí ít và dễ biết; chi phí thời gian là ước tính)

**Giai đoạn mô hình tài chính:** A — Dựa trên giả định | Mọi dự phóng là giả thuyết cần kiểm chứng, không phải dự báo.

---

Ràng buộc: ngân sách tiền mặt năm đầu **dưới 5 triệu đồng**; một người làm, **không trả lương cho mình**; 10–20 giờ/tuần (founder xác nhận 06/12/2026).

## Chi phí cố định (mỗi năm)

| Khoản | Chi phí | Ghi chú |
|---|---|---|
| Domain | ~0,3–0,5 triệu đồng | Cần cho landing page và xác minh Google OAuth |
| Hosting landing page | 0 | Trang tĩnh trên dịch vụ miễn phí |
| Microsoft Store (tài khoản cá nhân) | 0 | Miễn phí cho cá nhân từ 06/2025 [Data, T1]. Kiểm tài khoản cá nhân có được bán không; nếu cần tài khoản công ty thì phát sinh phí đăng ký doanh nghiệp |
| Ký mã | **0 nếu chỉ phát hành qua Store** (Store ký gói MSIX); ~5–10 triệu đồng/năm nếu phát hành tải trực tiếp với chứng chỉ OV [Estimate] | Azure Artifact Signing không mở cho VN [Data, A3]. **Phát hành tải trực tiếp vượt ngân sách** |
| Google OAuth xác minh | 0 | Không cần CASA với scope Calendar [Data, T1] |
| Công cụ (thiết kế, email) | 0–2 triệu đồng | Giả định founder đã có Subframe, Claude; email xác nhận đơn dùng gói miễn phí |
| Server, chi phí mô hình AI | **0** | Local-first; agent chạy trên gói Claude của người dùng ([ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)) |
| **Cộng (phát hành qua Store)** | **~1–3 triệu đồng/năm** | Trong ngân sách |

## Chi phí biến đổi

| Khoản | Mức | Áp vào |
|---|---|---|
| Cổng VietQR (SePay/PayOS) | ~0–1% hoặc phí cố định nhỏ | Gói năm, trọn đời ở VN |
| Microsoft Store commerce | 15% (0% nếu tự thu) | Gói tháng; gói năm/trọn đời nếu bán qua Store |
| Polar (quốc tế) | 5% + 0,50 USD, +1,5% thẻ ngoài Mỹ | Từ năm 2 |
| Affiliate | 30–40% doanh thu năm đầu của đơn qua affiliate | Giả định 20% đơn đi qua affiliate → ~7% doanh thu |
| Hoàn tiền | ~5% | Productivity có tỉ lệ hoàn tiền cao nhất, 4,7% [Data, T1] |
| Thuế | 0 dưới ngưỡng 500 triệu đồng/năm (vẫn phải khai) [Data, T2] | Cần kế toán xác nhận việc nhận tiền từ nền tảng nước ngoài |
| **Tổng chi phí biến đổi** | **~10–15% doanh thu** [Estimate] | |

## Chi phí một lần

| Khoản | Chi phí | Khi |
|---|---|---|
| Phát triển vòng lõi | **~500–1.000 giờ của founder** (4–6 tháng × 10–20 giờ/tuần) [Estimate] | 12/2026 – 06/2027 |
| Landing page, trang đặt trước | ~20–40 giờ | M0 |
| Privacy policy, điều khoản | ~5–10 giờ tự viết; 0 tiền | Trước xác minh Google |
| Tra cứu, đăng ký nhãn hiệu "Snow Rise" ở VN | ~1–3 triệu đồng phí nhà nước nếu tự nộp [Estimate] | Nên làm trước ra mắt; **chưa nằm trong ngân sách 5 triệu nếu cộng các khoản khác ở mức cao** |

## Điểm hoà vốn

**Hoà vốn tiền mặt:** chi phí cố định ~1–3 triệu đồng/năm ÷ ~450.000đ biên mỗi người trả tiền (515.000đ trừ ~12% chi phí biến đổi) ≈ **3–7 người trả tiền mỗi năm**. Kịch bản cơ sở (~55 người năm 1, gồm đặt trước) vượt xa, ngay cả kịch bản thận trọng (~12 người) cũng hoà vốn tiền mặt [Estimate].

**Hoà vốn theo thời gian của founder** (câu hỏi thật của một side project): với 500–1.000 giờ/năm, nếu quy thời gian ra 100.000–200.000đ/giờ [Assumption], chi phí cơ hội là **50–200 triệu đồng/năm**.

| Kịch bản | Doanh thu năm 1 | Doanh thu năm 3 | Hoà vốn thời gian? |
|---|---|---|---|
| Thận trọng | 6,7 triệu | 35,5 triệu | Không |
| Cơ sở | 31,2 triệu | 173 triệu | Năm 3 ở mức 100.000đ/giờ; chưa ở mức 200.000đ/giờ |
| Lạc quan | 212 triệu | 1,0 tỷ | Từ năm 1 |

**Kết luận [Opinion]:** chi phí tiền mặt không phải rủi ro; rủi ro là **thời gian**. Với kịch bản cơ sở, Snow Rise chỉ trả lại thời gian của founder từ năm 3, và chỉ khi có bản tiếng Anh.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Ở kịch bản cơ sở, doanh thu không bù được thời gian của founder trong 2 năm đầu.

**Cờ vàng (Yellow Flags):**
- Phát hành tải trực tiếp (ký mã OV) vượt ngân sách; phụ thuộc Microsoft Store.
- Tài khoản Store cá nhân có thể không bán được; đăng ký doanh nghiệp phát sinh chi phí.
- Đăng ký nhãn hiệu chưa có trong ngân sách.

## Nguồn
- `01-discovery/market-analysis.md` (pháp lý, thu tiền), `raw/regulatory.md`, `raw/geographic.md`; `02-strategy/business-model.md`; `05-financial/revenue-model.md`.
