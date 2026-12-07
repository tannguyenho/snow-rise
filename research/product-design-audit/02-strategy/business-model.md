# Mô hình kinh doanh

**Phase:** 4 · Strategy
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp (giá và chuyển đổi chưa thử nghiệm; benchmark là mobile)

---

## Mô hình doanh thu

**Miễn phí + Pro, có gói trọn đời** (V7). Không quảng cáo, không bán dữ liệu (local-first không có dữ liệu để bán).

### Ranh giới Miễn phí và Pro [Assumption, cần kiểm]

Nguyên tắc: gói Miễn phí phải **đủ thay TickTick free** cho việc lập kế hoạch ngày (`competitor-landscape.md`); Pro bán **tiện ích Windows, kết nối và agent**, không khoá vòng lõi.

| Gói Miễn phí | Gói Pro |
|---|---|
| Hôm nay, mục tiêu, Drift, việc lặp lại, subtask | Bảng và Lịch theo tuần |
| Channel không giới hạn | Kết nối Google Calendar (xem sự kiện, đồng bộ timebox) |
| Thêm việc nhanh bằng phím toàn cục | Widget desktop |
| Chế độ tập trung, timer | Agent trên Claude Code (ghi nhớ thói quen, lịch chạy) |
| Xuất, nhập, sao lưu bằng tay | Tự sao lưu định kỳ; giao diện thêm |

Lý do đặt Bảng/Lịch và Google Calendar ở Pro: TickTick cũng khoá Calendar view sau gói trả phí, và người dùng Tinhte chấp nhận điều đó [Data, `raw/customer-voice.md`]. Rủi ro: Google Calendar là lối thoát cho bài toán mobile (`target-audience.md`); khoá nó có thể làm hỏng giữ chân ở gói Miễn phí. **Phương án thay thế cần cân nhắc:** Google Calendar chỉ đọc ở Miễn phí, đồng bộ timebox ở Pro.

### Bảng giá [Estimate, chưa thử nghiệm]

| Gói | Việt Nam | Quốc tế (khi có tiếng Anh) | Kênh thu |
|---|---|---|---|
| Pro tháng | 49.000đ | 5 USD | **Chỉ Microsoft Store** (tự gia hạn được; VietQR không tự gia hạn) |
| Pro năm | **399.000đ** | 39 USD | VietQR có webhook (SePay/PayOS); Microsoft Store; Polar |
| Trọn đời | **999.000đ**; đặt sớm 799.000đ có thời hạn | 79–99 USD; đặt sớm 79 USD | Như trên |

Mỏ neo: TickTick VN 639.000đ/năm (gói năm Snow Rise rẻ hơn ~38%); Spotify 59.000đ/tháng; Musli 49 USD trọn đời; Clearing 29,99 USD [Data, T1, `raw/demand-signals.md`]. Gói trọn đời quốc tế 99 USD cao gấp đôi Musli, nên mốc 79 USD hợp lý hơn [Opinion].

**Biến thể nên cân nhắc:** "trọn đời kèm 1 năm cập nhật" (kiểu TablePlus) để không gánh bảo trì vô hạn [Data, `raw/demand-signals.md`].

## Unit economics

| Chỉ số | Giá trị | Ghi chú |
|---|---|---|
| ARPU thực tế/tháng | ~4–6 USD (~100–150 nghìn đồng) | Trộn gói năm VN, trọn đời phân bổ, giá quốc tế [Estimate] |
| Churn tháng | 5–10% | Benchmark SaaS giá thấp và Productivity mobile [Data, T1/T2] |
| LTV | **60–100 USD** | ARPU / churn [Estimate] |
| CAC kênh tự nhiên | ~0 tiền mặt; tính bằng thời gian founder | Chưa có số CAC thật cho kênh tự nhiên [Data gap] |
| CAC quảng cáo | 130–210 USD | **Lỗ**, không dùng [Estimate] |
| Hoa hồng affiliate | 30–40% doanh thu năm đầu | Đề xuất của D1; Sunsama trả 100 USD/khách [Data, T3] |
| Phí thanh toán | Microsoft Store 0% (tự thu) hoặc 15%; Polar 5% + 0,50 USD (+1,5% thẻ ngoài Mỹ); VietQR qua cổng nội địa ~0–1% | [Data, `raw/geographic.md`] |
| Biên lợi nhuận gộp | **~85–100%** | Không server, không chi phí mô hình; chỉ trừ phí thanh toán [Estimate] |

**Điểm đáng chú ý:** gói năm 399.000đ qua MoR quốc tế mất ~10% (0,50 USD cố định + 5%); qua VietQR gần như không mất gì. Gói tháng 49.000đ qua MoR mất ~25% [Estimate].

## Khả năng mở rộng

- **Chi phí biên gần 0** mỗi người dùng nhờ local-first, không server ([ADR-0001](../../../docs/adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md)). Đây là điểm mạnh thật của mô hình.
- **Giới hạn mở rộng thật là thời gian hỗ trợ của một người**: cài đặt trên nhiều cấu hình Windows, lỗi Google OAuth, câu hỏi về Claude Code.
- **Khi thêm cloud sync** (Sau 1.0), chi phí server và gánh nặng pháp lý tăng (Luật BVDLCN 91/2025/QH15: DPIA, TIA, DPO) [Data, `market-analysis.md`]. Lúc đó gói thuê bao có lý do rõ hơn gói trọn đời.
- **Trần doanh thu** của ngách: 1–3 triệu USD ARR cho người giỏi nhất sau nhiều năm (ước lượng T3 ⚠). Đủ cho side project; không đủ cho công ty gọi vốn.

## Phụ thuộc và đối tác chính

| Phụ thuộc | Rủi ro | Giảm thiểu |
|---|---|---|
| Anthropic (Claude Code cho agent) | Cao: chính sách đổi ít nhất 6 lần trong 2026 | App dùng đủ không có agent; lớp "nguồn AI" trừu tượng; đường lui API key của người dùng; giữ agent ở Pro, không đặt vào UVP |
| Google (Calendar OAuth) | Thấp–Trung bình: trần 100 người dùng khi chưa xác minh | Nộp xác minh ≥6 tuần trước ra mắt công khai |
| Microsoft Store | Thấp: kênh và cổng thu tiền | Tài khoản cá nhân có thể không bán được; có thể cần tài khoản công ty [Data, `raw/geographic.md`] |
| Cổng thanh toán (SePay/PayOS, Polar) | Trung bình: Lemon Squeezy vừa đóng; Paddle chưa rõ | Hai kênh song song (nội địa + Microsoft Store) |
| Tauri, WebView2 | Thấp | — |

**Đối tác tiềm năng:** người bán template Notion VN (affiliate), creator năng suất VN (rất mỏng), thư mục plugin Claude.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Mọi con số doanh thu là giả định; chưa có ai trả tiền hay đặt trước.

**Cờ vàng (Yellow Flags):**
- Ranh giới Miễn phí/Pro chưa kiểm; khoá Google Calendar có thể phá lối thoát mobile.
- Gói trọn đời cắt doanh thu lặp lại; chỉ hợp khi chưa có chi phí server.
- Tài khoản Microsoft Store cá nhân có thể không bán được.
- App local-first dễ bị crack.

## Nguồn
- `01-discovery/market-analysis.md` (benchmark), `competitor-landscape.md`, `target-audience.md`; `raw/demand-signals.md`, `raw/geographic.md`, `raw/channels.md`, `raw/regulatory.md`.
