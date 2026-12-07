# Xu hướng ngành

**Phase:** 3 · Market Research (tổng hợp)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (nhiều số liệu MCP và AI lấy qua nguồn tổng hợp T3; pháp lý từ nguồn chính chủ)

---

## Xu hướng vĩ mô

| Xu hướng | Mốc | Tác động tới Snow Rise | Căn cứ |
|---|---|---|---|
| **Agent cá nhân thành mặc định** của big tech: Gemini Tasks, Scheduled Actions, Daily Brief; ChatGPT scheduled tasks; 9/17 agent cá nhân của big tech ra mắt người dùng trong 2026 | Đang diễn ra | **Đe doạ** phần "AI xếp ngày"; **cơ hội** làm nơi lưu kế hoạch cho agent | [Data, T2, `raw/trends.md`] |
| **Agent nuốt app giao diện**: Notion đóng Notion Mail 22/09/2026 vì hơn 50% người dùng giao việc cho agent | 2026 | App chỉ có giá trị ở giao diện thao tác sẽ mất chỗ; giá trị phải nằm ở dữ liệu tích luỹ và trải nghiệm | [Data, T2] |
| **Kiệt sức và phản ứng với hustle**: Gallup 2026 gắn kết 20%, 40% căng thẳng hằng ngày toàn cầu, nhưng **Đông Nam Á 25%, thấp nhất các vùng**; slow productivity | Ổn định | Ủng hộ định vị calm, nhưng chưa thành hành vi mua app (`target-audience.md`); ở đầu cầu VN yếu hơn số toàn cầu | [Data, T1] |
| **Mệt mỏi vì thuê bao**: hơn một nửa người Mỹ định cắt thuê bao trong 2026; ~44% lượt huỷ ở app do giá | 2026 | Ủng hộ gói trọn đời, giá thấp | [Data, T2/T3] |
| **Microsoft rút khỏi to-do cá nhân**: To Do khai tử 30/06/2027 | 11/2026 → 06/2027 | **Cơ hội có hạn** cho app Windows | [Data, T1/T2, đã tự kiểm] |

## Chuyển dịch công nghệ

| Công nghệ | Giai đoạn | Tác động | Ghi chú |
|---|---|---|---|
| **MCP** | **Trưởng thành nhanh**: 97 triệu lượt tải SDK/tháng (05/2026), hơn 10.000 server công khai; OpenAI, Google, Microsoft đều hỗ trợ [Data, T3 tổng hợp] | Trung tính: **đã thành điều kiện cần**, không còn khác biệt. Sunsama, Morgen, Akiflow, Todoist có MCP hosted | Chưa đọc thông báo gốc của Anthropic |
| **MCP local trong app desktop** | Mới nổi (giữa–cuối 2026): dayGLANCE (Windows), Clearing, Kenotex (Mac) | Đe doạ khác biệt "agent ghi thẳng vào DB local" | [Data, T2] |
| **Agent chạy trên gói AI của người dùng** (BYO subscription, BYOK) | Mới nổi: Context Board, dayGLANCE, Clearing; Open Sunsama quảng bá "works with any AI agent" | Xác nhận hướng [ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md); nhưng cũng cho thấy bị copy nhanh | Số người trả tiền Claude tăng ~75% nửa đầu 2026 [Data, T2] |
| **Nhập việc bằng giọng nói AI** (Todoist Ramble, Clearing brain dump) | Đang lên | Ramble kéo chuyển đổi free→paid ~5×; Snow Rise 1.0 chưa có | [Data, T2] |
| **Local-first, Tauri** | Đang lên: FOSDEM 2026 có phòng riêng 24 phiên; Tauri 7,7% app Mac, vượt Qt | Ủng hộ kiến trúc; không có số cho Windows | [Data, T2/T3] |

## Tín hiệu đầu tư và M&A

- Vốn cho startup agent cá nhân: 620 triệu USD (2025) → **1,8 tỷ USD** (2026, tới 30/09), nhưng riêng Instinct chiếm 1,4 tỷ [Data, Dealroom, T2]. Tiền dồn về agent đa năng, không về app lịch chuyên biệt.
- App lịch gọi vốn mạo hiểm: Rise đóng 03/2025 ⚠; **Clockwise đóng 27/03/2026** (Salesforce chỉ tuyển đội); Reclaim về Dropbox 2024 ⚠; Amie pivot sang ghi chú họp; Motion gọi 60 triệu USD (09/2025, tổng 65–75 triệu tuỳ nguồn) rồi chuyển B2B [Data, T2].
- App tự thân có lãi vẫn sống: Sunsama (gọi rất ít), Akiflow (vốn 1,9–2,3 triệu USD, nguồn lệch), Obsidian (ước ~25 triệu USD ARR, tự thân) [Data/Estimate].
- **Dòng tiền thông minh nói gì [Opinion]:** mảng này không hợp vốn mạo hiểm, nhưng hợp đội nhỏ tự thân. Một side project không cần gọi vốn đúng là hình dạng sống sót được.

## Chuyển dịch hành vi

- **Muốn AI giúp nhưng giữ quyền kiểm soát:** Pew, 50% lo nhiều hơn hào hứng về AI, khoảng 60% muốn kiểm soát nhiều hơn, gần 3/4 vẫn để AI giúp việc thường ngày [Data, T1, sát ngưỡng 18 tháng]. Người dùng To Do phản ứng gay gắt với việc bị ép dùng Copilot [Data, C1].
- **Người Việt bắt đầu trả tiền:** chi tiêu app AI ở VN H1/2026 là 14,4 triệu USD, gần gấp đôi cùng kỳ; Claude 1,71 triệu USD, ~470 nghìn MAU mobile [Data, Sensor Tower qua báo chí, T2]. Crack giảm từ ~80% xuống 30–40% theo một chuỗi sửa laptop [Data, T2, giai thoại].
- **Người Việt muốn cân bằng:** 46% người trẻ ưu tiên cân bằng hơn thăng tiến (Anphabe); gần 60% từ chối làm thêm giờ (Navigos 2026); 76,9% sẵn sàng đổi bớt lương lấy môi trường lành mạnh [Data, T2].
- **Mobile-first ở VN:** 63,5% lưu lượng web từ mobile [Data, T1].

## Quỹ đạo pháp lý

- **Anthropic:** hướng đi trong 2026 là **siết rồi nới có điều kiện**: cấm OAuth gói thuê bao trong sản phẩm bên thứ ba (02/2026), chuyển `claude -p` sang quỹ credit riêng (13/05), tạm dừng việc chuyển (15/06, "For now"). Hướng dài hạn có vẻ là tách việc dùng tự động ra khỏi gói thuê bao [Opinion, `raw/regulatory.md`].
- **Việt Nam:** Luật BVDLCN 91/2025/QH15 hiệu lực 01/01/2026, nặng khi có cloud và chuyển dữ liệu ra nước ngoài; VAT dịch vụ số nước ngoài vào VN 10% từ 07/2026 [Data, T1].
- **EU AI Act:** nghĩa vụ minh bạch Điều 50 áp dụng từ 02/08/2026 [Data, T1].
- **Thanh toán cho indie:** Lemon Squeezy ngừng 31/03/2027, dồn người bán về Stripe Managed Payments (chưa nhận doanh nghiệp VN) [Data, T2, đã tự kiểm].

## Điều này có ý nghĩa gì với Snow Rise

1. **Agent không thể là lý do mua chính** [Opinion]. MCP đã phổ biến, MCP local đã có người làm, big tech làm miễn phí phần "AI xếp ngày", và chính sách Anthropic đổi liên tục. Giữ agent làm phần tăng tốc cho người dùng sớm, đúng như ADR-0002 đã viết: "Không có agent, app vẫn dùng đủ".
2. **Hướng "kho kế hoạch cho mọi agent" (phần V2) giảm rủi ro nhưng không tạo khác biệt** [Opinion, độ tin cậy Thấp]: agent đa năng ghi được lịch nhưng không có chỗ lưu việc, và mở MCP cho agent khác ngoài Claude Code giảm phụ thuộc vào Anthropic. Nhưng định vị này **đã có người chiếm**: Open Sunsama (miễn phí, mã nguồn mở, "works with any AI agent"), Todoist có MCP mở [Data, B1, B3]. Nó chỉ có giá trị khi đi cùng Windows native và tiếng Việt. PRD đã ghi "hỗ trợ agent khác ngoài Claude Code" là Sau 1.0.
3. **Hình dạng kinh doanh đúng là tự thân, nhỏ, có lãi**, không phải tăng trưởng nhanh.
4. **Thời điểm có một cửa sổ cụ thể (To Do) và một cửa sổ mềm (MCP local trên Windows)**; cả hai đều đòi ra sớm hơn kế hoạch 12 nhóm Bắt buộc hiện tại.
5. **Nhập việc bằng giọng nói** là tính năng có bằng chứng chuyển đổi mạnh nhất mà Snow Rise chưa có.

## Bảng điểm thời điểm

| Lực | Hướng | Trọng số [Opinion] |
|---|---|---|
| Microsoft To Do khai tử, tài khoản cá nhân không có thay thế | Đẩy | Cao, nhưng có hạn (06/2027) và cần tiếng Anh |
| Ô calm + local + Windows + tiếng Việt còn trống | Đẩy | Trung bình |
| Người Việt bắt đầu trả tiền phần mềm | Đẩy | Thấp–Trung bình |
| Mệt mỏi thuê bao, mua một lần quay lại | Đẩy | Trung bình |
| Big tech làm miễn phí "AI xếp ngày" | Cản | Cao (ở Mỹ), chưa rõ ở VN |
| MCP, local-first, "chạy với mọi agent" không còn độc quyền (dayGLANCE, Open Sunsama, Musli) | Cản | Cao |
| Chính sách Anthropic biến động | Cản | Cao cho tính năng agent |
| Nhóm Productivity giữ chân kém, app mới khó chen | Cản | Trung bình |
| Snow Rise chưa có code | Cản | **Cao**: quyết định có tận dụng được lực đẩy hay không |

**Kết luận: thời điểm tốt có điều kiện** [Opinion]. Lực đẩy có thật nhưng phần lớn có hạn; lực cản lớn nhất nằm ở tốc độ ra mắt của chính Snow Rise.

## Khoảng trống dữ liệu

- Số người dùng Claude Code không phải dev (nguồn T3 lệch: 2 triệu và 6,8 triệu tổng).
- Khi nào Gemini Daily Brief tới VN, có tiếng Việt không.
- ARR hiện tại của Sunsama, Akiflow, Morgen; quy mô thị trường "calm productivity".
- Số liệu MCP lấy qua nguồn tổng hợp, chưa đọc thông báo gốc.
- Runtime app desktop trên Windows (Tauri, Electron).
- Không có dữ liệu kiệt sức hay thói quen lập kế hoạch riêng của Việt Nam ở quy mô lớn; ICC 2026 chỉ có mẫu 211.

## Liên kết chiến lược

- Xu hướng agent nuốt app nối với rủi ro nền tảng Google, OpenAI ở `competitor-landscape.md`.
- Mệt mỏi thuê bao nối với khoảng giá trọn đời ở `target-audience.md` và cạnh tranh từ Musli, Clearing.
- Cửa sổ To Do nối với lộ trình địa lý ở `market-analysis.md`.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Agent cá nhân của big tech làm miễn phí phần "AI xếp ngày".
- Chính sách Anthropic đổi lớn ít nhất 6 lần trong 2026.
- Định vị "planner chạy với mọi agent" đã có Open Sunsama (miễn phí, mã nguồn mở).

**Cờ vàng (Yellow Flags):**
- MCP đã là điều kiện cần, không còn là khác biệt.
- Nhập việc bằng giọng nói là đòn bẩy chuyển đổi Snow Rise chưa có.
- Nhiều số liệu xu hướng lấy qua nguồn tổng hợp T3.

## Nguồn
- `raw/trends.md` (A2), `raw/regulatory.md` (A3), `raw/demand-signals.md` (C2), `raw/customer-voice.md` (C1), `raw/target-audience.md` (C3); URL đầy đủ và tier trong từng file.
