# Lean Canvas

**Phase:** 4 · Strategy
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp–Trung bình (dựa trên nghiên cứu, chưa có phỏng vấn khách hàng)

---

Hướng: V0 + V1 + V7 (`00-intake/brainstorm.md`). Research Gate 🟡, founder chọn đi tiếp, hoãn phỏng vấn (`01-discovery/research-gate.md`).

| Ô | Nội dung |
|---|---|
| **1. Vấn đề** | (1) **Việc rải rác, không thấy tổng thể ngày và tuần** khi làm nhiều mảng (việc chính, việc phụ, gia đình) [Data, `target-audience.md` persona chính]. (2) **App năng suất quá rối hoặc làm mình thấy bị trách**: đỏ quá hạn, quá nhiều tính năng (P1, P3) [Data]. (3) **Không có app lập kế hoạch Windows gọn, nhanh, bằng tiếng Việt**; To Do sắp chết, Notion nặng, TickTick rối (P3, P4, P6) [Data]. **Lựa chọn thay thế hiện có:** TickTick free, Google Calendar + Keep hoặc "Cloud của tôi" trên Zalo, Notion, giấy, Microsoft To Do (tới 30/06/2027) |
| **2. Phân khúc khách hàng** | Knowledge worker đô thị Việt Nam 25–35 tuổi, có việc chính và ít nhất một mảng phụ, làm việc trên laptop Windows; lõi ước 250–400 nghìn người [Estimate, thấp]. **Người dùng sớm:** người Việt làm thiết kế, sản phẩm, công nghệ đã quen trả tiền phần mềm (Claude, ChatGPT, Spotify), trong đó có nhóm dùng Claude Code (3–15 nghìn người ở VN [Estimate]) |
| **3. UVP** | **"Mỗi sáng biết hôm nay làm gì, tối được nghỉ."** App lập kế hoạch ngày cho Windows, bằng tiếng Việt, dữ liệu nằm trên máy bạn. Công thức: chúng tôi giúp người làm nhiều mảng nhìn rõ ngày và tuần bằng một planner Windows gọn, đặt mục tiêu lên đầu, việc dở tự trôi sang hôm khác |
| **4. Giải pháp** | (1) Màn **Hôm nay** với mục tiêu ở đầu và việc chia theo channel (mảng đời). (2) **Việc dở trôi có chủ đích**: hiện ké ở danh sách hôm nay, sau 4 ngày vào Drift, không gạch đỏ. (3) **Native Windows**: Thêm việc nhanh bằng phím toàn cục, widget desktop, chạy offline, Google Calendar để xem trên điện thoại |
| **5. Kênh** | **Inbound:** SEO tiếng Việt ("phần mềm nhắc việc trên máy tính", "app to do list trên windows", "thay thế Microsoft To Do"); Microsoft Store + winget; group Facebook năng suất, Notion Việt Nam; video ngắn founder tự quay; người bán template Notion VN (affiliate). **Cho người dùng sớm:** thư mục plugin Claude, r/ClaudeAI. Không chạy quảng cáo trả phí [Data, `raw/channels.md`] |
| **6. Dòng doanh thu** | Miễn phí + Pro. VN: Pro năm 399.000đ, trọn đời 999.000đ (đặt sớm 799.000đ); gói tháng 49.000đ chỉ qua Microsoft Store. Quốc tế (sau khi có tiếng Anh): 39 USD/năm, trọn đời 79–99 USD [Estimate, chưa thử nghiệm, `target-audience.md`]. LTV 60–100 USD [Estimate]. Biên lợi nhuận gộp cao (không server, không chi phí mô hình); trừ phí thanh toán 0–15% |
| **7. Cấu trúc chi phí** | Thời gian của founder (chi phí chính). Tiền mặt năm 1 ước **3–15 triệu đồng**: chứng chỉ ký mã OV, domain, landing page, công cụ [Estimate]. Không hosting, không chi phí mô hình ([ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)). CAC tiền mặt gần 0 vì chỉ dùng kênh tự nhiên |
| **8. Chỉ số chính** | **Kích hoạt:** người dùng mới lập kế hoạch ít nhất 3 ngày trong tuần đầu. **Giữ chân:** còn dùng ở tuần 4 ≥ 25%. **Doanh thu:** chuyển đổi Miễn phí → trả tiền ≥ 3% trong 6 tháng; số đơn đặt trước gói trọn đời. **Giới thiệu:** tỉ lệ người dùng đến từ người quen hoặc bài chia sẻ. Ngưỡng theo `raw/geographic.md` (500 người dùng tháng 3, 100 người trả tiền tháng 6) |
| **9. Lợi thế không công bằng** | **Chưa có lợi thế không công bằng rõ** [Opinion]. Ứng viên, đều chưa kiểm: founder tự làm design chất lượng cao; hiểu người dùng Việt; tài liệu sản phẩm đã rất chi tiết (28 ADR, PRD, FR) nên build nhanh hơn khi bắt đầu; thói quen của người dùng do agent ghi nhớ tích luỹ trên máy (chỉ có tác dụng khi có người dùng) |

## Ghi chú

- Lean Canvas này cố ý **không** đặt agent vào UVP hay Giải pháp top 3, theo kết luận của `industry-trends.md` (mục "Điều này có ý nghĩa gì"): MCP không còn độc quyền, big tech làm miễn phí "AI xếp ngày", chính sách Anthropic biến động. Agent nằm ở gói Pro và kênh cho người dùng sớm.
- "Không tội lỗi" nằm trong Giải pháp (2) như một **trải nghiệm**, không nằm trong UVP, theo `target-audience.md` (Thứ bậc nỗi đau).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không có lợi thế không công bằng rõ.
- Mọi ô doanh thu và chỉ số dựa trên giả định; 0 cuộc phỏng vấn đã ghi nhận.

**Cờ vàng (Yellow Flags):**
- Giải pháp (3) dựa vào Google Calendar để thay app mobile; chưa kiểm người dùng có chấp nhận không.
- Phân khúc lõi 250–400 nghìn người là ước tính qua ba lần lọc giả định.

## Nguồn
- `01-discovery/target-audience.md`, `competitor-landscape.md`, `market-analysis.md`, `industry-trends.md`, `research-gate.md`; `01-discovery/raw/channels.md`, `raw/geographic.md`.
