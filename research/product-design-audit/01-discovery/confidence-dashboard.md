# Bảng độ tin cậy của nghiên cứu

**Phase:** 3 · Market Research (tổng hợp)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** — (đây là lớp đánh giá độ tin cậy của các file khác)

---

## Tổng quan

- **Nền vững:** sự kiện về nền tảng và đối thủ (Microsoft To Do khai tử, Lemon Squeezy đóng, giá trên trang chính thức, MCP của đối thủ, điều khoản Anthropic, thị phần Windows). Phần lớn là nguồn T1/T2 năm 2026, nhiều cái đã tự kiểm.
- **Băng mỏng:** mọi con số về **doanh thu tương lai của Snow Rise** (SAM, SOM, giá, chuyển đổi), mọi điều về **hành vi người Việt với app năng suất**, và **nhu cầu "không tội lỗi" có thành tiền không**. Đây là phần chiến lược dựa vào nhiều nhất.
- Ước chừng: khoảng **40% khẳng định quan trọng có độ tin cậy Cao, 30% Trung bình, 30% Thấp** [Opinion]. Nhưng phần Thấp lại là phần quyết định có nên bán hay không.

## Độ tin cậy theo từng khẳng định

| Khẳng định | Tier nguồn | Số nguồn xác nhận | Độ tin cậy | Tuổi dữ liệu |
|---|---|---|---|---|
| Microsoft To Do khai tử 30/06/2027, tài khoản cá nhân không có thay thế | 1/2 | 6+ (trang hỗ trợ Microsoft, Thurrott, The Register, Windows Central, Neowin, 9to5mac) | **Cao** | 11/2026 |
| Lemon Squeezy ngừng xử lý thanh toán 31/03/2027 | 1 | Thông báo gốc (blog và docs Lemon Squeezy) + 4 bài nhắc lại | **Cao** | 11/2026 |
| Windows chiếm 87,3% desktop VN, 76% toàn cầu | 1 | 1 (StatCounter) | **Cao** (cho số đo của chính nó) | 11/2026 |
| Sunsama, Morgen, Akiflow, Todoist có MCP chính chủ | 1/2 | Trang chính thức từng hãng | **Cao** | 08–12/2026 |
| dayGLANCE có MCP local + hoàn tác trên Windows | 2 | 1 (release notes, GitHub) | Trung bình | ~09/2026 |
| Gọi `claude -p` bản gốc của người dùng hiện được phép | 1 | Trang legal Anthropic + xác nhận cho dự án (ADR-0002) | **Cao** | 10–12/2026 |
| Chính sách Anthropic đổi lớn ít nhất 6 lần trong 2026 | 1/2 | 5+; một số thay đổi chỉ thấy ở trang tổng hợp; số lần là cách đếm của A3 [Opinion] | Trung bình–Cao | 01–10/2026 |
| Nhu cầu của Snow Rise 3–6 lượt/ngày nằm vừa trong Pro (ước 5–30 lượt mỗi khung 5 giờ) | — | 0 (Anthropic không công bố quota) | **Thấp** | Ước tính |
| Google Calendar không cần CASA; trần 100 người dùng khi chưa xác minh | 1 | 2+ trang Google | **Cao** | 2026 |
| TAM to-do, planner ~1,38 tỷ USD (2026) | 1/3 | 3 báo cáo khớp nhau | Trung bình | 2025–2026 |
| SAM prosumer planner Windows ~50 triệu USD | — | Suy luận | **Thấp** | Ước tính |
| SOM năm 1 ~3–4 nghìn USD ARR | — | 2 cách tính ra cùng cỡ (A1 toàn cầu, D2 Việt Nam), nhưng khác phạm vi và cùng họ giả định, không độc lập | **Thấp** | Ước tính |
| Calm planner prosumer chỉ 1–3 triệu USD ARR sau 6–12 năm | 3 | Nhiều ước lượng T3, lệch nhau | Thấp–Trung bình | 2020–2025 ⚠ phần lớn |
| Quảng cáo trả phí lỗ (CAC 130–210 > LTV 60–100 USD) | 3 + suy luận | 2 | Trung bình (hướng đúng, số không chắc) | 2025–2026 |
| Benchmark chuyển đổi, giữ chân Productivity (RevenueCat) | 1 | 1 (báo cáo lớn) | **Cao cho mobile**, Thấp khi áp vào desktop | 2026 |
| TickTick VN 69.000đ/tháng, 639.000đ/năm | 1 | App Store VN | **Cao** | 12/2026 |
| App năng suất ở VN định giá ~50% giá Mỹ | 1 + suy luận | Vài app | Trung bình | 2026 |
| Người Việt chịu trả 399.000đ/năm hoặc 999.000đ trọn đời cho Snow Rise | — | 0 | **Thấp** | Chưa thử nghiệm |
| "Không tội lỗi" là nỗi đau có thật | 2/3 | ≥8 nguồn, phần lớn đọc gián tiếp | Trung bình | 2022–2026 |
| "Không tội lỗi" dẫn tới hành vi trả tiền | 3 | Bằng chứng phản bác (Product Hunt, hành vi bỏ app) | **Thấp, nghiêng về không** | 2026 |
| Người Việt không diễn đạt nỗi đau bằng chữ "tội lỗi" | 2/3 | Nguồn tiếng Việt đọc được (Voz, Tinhte, báo) | Trung bình | 2021–2026 |
| Thiếu app mobile làm giảm giữ chân ở VN | 1 (gián tiếp) | Suy luận từ thói quen mobile | **Thấp** (không có số đo trực tiếp) | 2025–2026 |
| Persona chính lõi 250–400 nghìn người | 1 + suy luận | TCTK + 3 lần lọc giả định | **Thấp** | 2024 |
| Nhóm Claude Code ở VN 3–15 nghìn người | 2 + suy luận | Sensor Tower | Thấp | H1/2026 |
| Goals-first kéo người dùng mạnh hơn "không tội lỗi" (Hyperfocus 312 upvote so với CapyPlan 6) | 2 | Product Hunt, n = 1 mỗi bên; Hyperfocus miễn phí, CapyPlan trả tiền, khác nền tảng | **Thấp** (không tách được tác động của giá) | 2026 |
| Định vị "planner chạy với mọi agent" đã có người chiếm (Open Sunsama) | 1 | 1 (trang Open Sunsama) | Trung bình | 01–11/2026 |
| Goals-first, local-first đã có đối thủ miễn phí (Hyperfocus, Mac) | 2 | 1 (Product Hunt, hunted.space) | Trung bình | 08/2026 |
| Gói tháng 49.000đ gần như không thu được qua VietQR | 2/3 + suy luận | 2 | Trung bình | 2026 |
| Microsoft Store tự thu 0% phí, dùng commerce 15% | 1 | Chính sách Microsoft | **Cao** | 2025–2026 |
| Thư mục plugin Claude nhận MCP local | 1 | Trang chính thức | Trung bình–Cao (D1 sửa B3) | 09/2026 |

## Phát hiện có độ tin cậy cao nhất

1. Microsoft To Do khai tử, tài khoản cá nhân không có thay thế.
2. MCP đã phổ biến ở đối thủ; không còn là khác biệt.
3. Gọi Claude Code bản gốc của người dùng hiện được phép, nhưng chính sách biến động.
4. Windows áp đảo desktop ở VN và Đông Nam Á.
5. Lemon Squeezy ngừng; kênh thu tiền cho người bán VN bị thu hẹp.

## Phát hiện có độ tin cậy thấp nhất

1. Mọi con số doanh thu tương lai (SAM, SOM, giá đề xuất).
2. Người Việt có trả tiền cho app năng suất không, bao nhiêu.
3. Thiếu app mobile có làm người dùng bỏ app không.
4. Quota thật của Claude Pro cho `claude -p`.
5. Doanh thu đối thủ (số T3 lệch tới 45 lần).

## Ẩn số then chốt

Những điều chưa biết có thể đổi chiến lược:

1. **Người trong persona chính có trả tiền cho một app lập kế hoạch không**, và vì điều gì. Nếu không, mô hình Miễn phí + Pro ở VN không đứng được; trọng tâm doanh thu phải chuyển sang quốc tế.
2. **Thiếu mobile có phải lý do bỏ app ở tuần 2 không.** Nếu có, phải tính đường ghi nhanh từ điện thoại trước khi ra mắt.
3. **Founder có ra được bản lõi trước khoảng 04/2027 không.** Quyết định có bắt được cửa sổ To Do.
4. **5+ cuộc trò chuyện của founder nói gì.** Có thể xác nhận hoặc lật ngược nhiều giả định ở trên.
5. **Anthropic có đưa quỹ credit riêng quay lại không.** Nếu có, agent chỉ còn 1,5–3 lượt/ngày với gói Pro.

## Khuyến nghị: kiểm gì trước, bằng cách nào

| Ưu tiên | Kiểm | Cách | Chi phí |
|---|---|---|---|
| 1 | Persona chính có nỗi đau và có trả tiền không | Phỏng vấn 10–15 người thuộc A × B (theo `references/customer-interview.md`); hỏi về lần cuối thêm việc, ở đâu, thiết bị gì, đang trả tiền cho phần mềm nào | Thời gian |
| 2 | Giá và mua một lần hay thuê bao | Trang đặt trước với gói trọn đời 799.000đ, đo số người để lại email và số người trả tiền thật | Gần 0 |
| 3 | Mobile có phải lý do bỏ không | Câu hỏi trong phỏng vấn + đo bỏ app tuần 2 của nhóm beta | Thời gian |
| 4 | Nhu cầu To Do bằng tiếng Việt | Viết bài "Thay thế Microsoft To Do" tiếng Việt, đo lượt xem và email để lại | Thời gian |
| 5 | Quota agent thật | Founder tự đo số lượt lập kế hoạch với gói Pro trong một tuần | Gần 0 |

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Phần nghiên cứu yếu nhất (người Việt có trả tiền không, "không tội lỗi" có thành tiền không) lại là phần quyết định có nên bán.

**Cờ vàng (Yellow Flags):**
- Benchmark kinh doanh gần như toàn bộ là mobile, áp vào desktop Windows có sai lệch chưa biết.
- Reddit, Facebook group, Capterra không đọc trực tiếp được; tiếng nói khách hàng phần lớn là gián tiếp.

## Nguồn
- Toàn bộ `raw/` (A1–A3, B1–B3, C1–C3, D1–D2) và bốn file tổng hợp trong `01-discovery/`.
