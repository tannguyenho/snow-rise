# Brainstorm: các biến thể của Snow Rise

**Phase:** 2 · Brainstorm
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp (khám phá ý tưởng, chưa có dữ liệu nghiên cứu)
**Trạng thái:** xong; founder chọn V0 + V1 + V7 (06/12/2026)

---

Ý tưởng gốc (`context/CONTEXT.md`, `docs/product/PRD.md`): app lập kế hoạch ngày và tuần "calm", không gây cảm giác tội lỗi, mục tiêu đứng đầu ngày, việc chia theo channel (mảng đời). Bản 1.0 là app Windows native, dữ liệu trên máy, agent chạy trên Claude Code của người dùng, giao diện tiếng Việt. Người dùng đầu tiên là founder.

## Mở rộng: 8 biến thể

| # | Biến thể | Điều hấp dẫn | Rủi ro, chỗ khó | Bức tranh cạnh tranh thay đổi ra sao |
|---|---|---|---|---|
| V0 | **Bản hiện tại**: Windows native, local-first, agent tự mang (BYO Claude Code), tiếng Việt trước | Đã có PRD đủ 12 nhóm; ít người làm đúng tổ hợp Windows + local-first + calm | Ba lớp lọc chồng nhau: dùng Windows × đọc tiếng Việt × có gói Claude. Thị trường thực tế có thể rất nhỏ [Opinion] | Đối đầu thẳng Sunsama, Akiflow, Morgen ở tính năng; né được nhờ chỉ có trên máy |
| V1 | **Việt Nam trước, giá theo sức mua Việt Nam**: người làm nhiều việc (freelancer, founder SME, quản lý) ở Việt Nam | Gần như không có app "calm" bản địa tiếng Việt; founder hiểu người dùng; kênh cộng đồng sẵn | Sẵn lòng chi trả thấp; người dùng Việt dùng mobile nhiều hơn desktop [Assumption] | Đối thủ thật là Google Calendar, Notion, sổ giấy, Zalo nhắc việc, không phải Sunsama |
| V2 | **Đảo mô hình, "planner cho agent"**: Snow Rise là kho dữ liệu kế hoạch + MCP server cho mọi agent (Claude, ChatGPT, Gemini); giao diện là nơi xem và chỉnh | Đi đúng xu hướng agent và MCP; không phụ thuộc riêng Anthropic; chi phí AI bằng 0 | Ngách nhỏ (người dùng AI nặng); dễ bị bắt chước; tính năng có thể bị chính các agent nuốt | Cạnh tranh với Todoist, Linear, Notion khi họ mở MCP, không phải với app calm |
| V3 | **Nhỏ hơn, companion**: chỉ widget + Thêm việc nhanh + khép ngày không tội lỗi, chạy trên Google Calendar / Todoist người dùng đang có | Ra mắt nhanh trong vài tuần; không đòi người dùng bỏ app cũ (rào cản lớn nhất của app năng suất) | Khó thu phí cho một "tiện ích"; phụ thuộc API bên khác | Đứng cạnh đối thủ thay vì thay thế họ |
| V4 | **Lớn hơn, 10x: "life balance OS"**: cân bằng work/life được đo, sức chứa, Sun Arc, đa nền tảng + mobile + cloud | Đúng tầm nhìn dài hạn ở CONTEXT mục 2; câu chuyện thương hiệu mạnh | Ôm cả đại dương cho một side project một người; mobile và cloud là hai sản phẩm nữa | Vào sân của Sunsama, Motion, Notion, có vốn hàng chục triệu USD |
| V5 | **Vấn đề lân cận: người kiệt sức hoặc neurodivergent (ADHD)** | Với nhóm này, "không tội lỗi" và "ít lựa chọn mỗi màn" là nhu cầu cốt lõi chứ không phải điểm cộng; Tiimo, Structured cho thấy nhóm này chịu trả tiền [Assumption, cần kiểm ở Wave 3] | Cần hiểu sâu nhóm người dùng; trách nhiệm cao khi chạm sức khoẻ tinh thần | Cạnh tranh với Tiimo, Structured, Goblin Tools: chủ yếu mobile, yếu trên desktop Windows |
| V6 | **Phân khúc "nhiều mũ"**: fractional, freelancer, agency làm cho 2–5 công ty cùng lúc; channel = công ty, có báo cáo giờ theo channel | Channel đã là khái niệm cốt lõi; báo cáo giờ theo khách hàng là thứ người ta chịu trả tiền (để xuất hoá đơn) | Kéo sản phẩm về phía time tracking, xa tinh thần "calm" | Gặp Toggl, Clockify, Harvest ở phần báo giờ |
| V7 | **Đảo cách thu tiền: mua một lần, local-first trọn đời** (kiểu Things 3, Obsidian Catalyst) thay vì Miễn phí + Pro | Hợp với local-first (không có chi phí server để biện minh cho thuê bao); hợp xu hướng mệt mỏi vì thuê bao | Doanh thu không lặp lại; phải ra bản lớn mới thu tiền tiếp | Khác biệt rõ với Sunsama ($17–22/tháng), Akiflow |

## Phân tích nhanh

- **Lực kéo chung:** "không tội lỗi" và "channel = mảng đời" xuất hiện trong mọi biến thể đáng giữ. Đây có thể là lõi thật, còn Windows và agent là cách giao hàng [Opinion].
- **Điểm căng lớn nhất:** khác biệt #1 (agent trên Claude Code) vừa là thứ mới nhất, vừa là thứ thu hẹp thị trường nhiều nhất và phụ thuộc nền tảng nhất (`00-intake/preflight.md`). V2 giữ được ý tưởng agent mà bỏ phụ thuộc vào một nhà cung cấp.
- **Phù hợp với side project:** V3, V1 và V7 có chi phí thấp nhất để kiểm tra; V4 không hợp với một người làm.

## Hội tụ và tinh chỉnh

Founder chọn **V0 + V1 + V7** sau khi xem kết quả Wave 1 và Wave 2 (06/12/2026).

**Ý tưởng đã tinh chỉnh:** calm planner cho Windows, dữ liệu trên máy, **giao diện tiếng Việt và giá theo sức mua Việt Nam trước**, thu tiền bằng **Miễn phí + Pro, kèm lựa chọn mua một lần**. Agent trên Claude Code giữ làm phần tuỳ chọn, không phải lý do chính để mua.

Bằng chứng nghiên cứu đã có cho lựa chọn này:
- Chưa có calm planner nào bằng tiếng Việt; không đối thủ nào có giá theo vùng cho Đông Nam Á [Data, `01-discovery/raw/direct-competitors.md`]. Windows chiếm 87,3% desktop ở Việt Nam [Data, StatCounter 11/2026, `raw/market-size.md`].
- Microsoft khai tử To Do ngày 30/06/2027, tài khoản cá nhân không có thay thế [Data, `raw/indirect-competitors.md`]: một nhóm người dùng Windows bị buộc phải chuyển app đúng lúc Snow Rise ra mắt.
- App indie mua một lần đang quay lại: Musli $49, Clearing $29,99, Structured trọn đời $99,99, Obsidian Catalyst $25 [Data, `raw/direct-competitors.md`, `raw/competitor-gtm.md`].
- MCP, local-first và hoàn tác không còn độc quyền (Sunsama, Morgen, Todoist có MCP; dayGLANCE có MCP local trên Windows) [Data, `raw/direct-competitors.md`], nên agent không nên là thông điệp khác biệt chính.

Điều cần Wave 3 kiểm: người Việt có chịu trả tiền cho app năng suất không, mức giá nào; thiếu app mobile có phải lý do loại bỏ lớn không; ở Việt Nam đối thủ thật là TickTick (có tiếng Việt, $49,99/năm).

Không chọn: V2 (planner cho agent) làm hướng chính, nhưng ý "MCP mở cho mọi agent" vẫn đáng giữ để giảm phụ thuộc vào Anthropic; V3, V4, V5, V6.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện ở bước brainstorm. (Cờ của hướng đã chọn sẽ xét ở Research Gate.)

**Cờ vàng (Yellow Flags):**
- Ba điều kiện của bản hiện tại (Windows, tiếng Việt, có gói Claude) nhân nhau, có thể làm thị trường ban đầu rất nhỏ. Cần số liệu ở Phase 3.
- Dấu hiệu "ôm cả đại dương": 12 nhóm tính năng Bắt buộc cho bản 1.0 của một người làm (`docs/product/PRD.md` mục 4).

## Nguồn
- `context/CONTEXT.md`, `docs/product/PRD.md`, `00-intake/preflight.md`
- `soucre/research-ma-tran-tinh-nang-doi-thu.md` (nhánh `research/ma-tran-tinh-nang-doi-thu`, 02/12/2026)
