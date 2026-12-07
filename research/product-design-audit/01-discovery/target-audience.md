# Đối tượng mục tiêu

**Phase:** 3 · Market Research (tổng hợp)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–Thấp (không có khảo sát Việt Nam về app năng suất; Reddit chỉ đọc gián tiếp; chưa có phỏng vấn đã ghi nhận)

---

## Persona chính: "người làm nhiều mảng" ở đô thị Việt Nam

| Mục | Nội dung |
|---|---|
| Tên (hư cấu) | Nguyễn Minh Thư, 29 tuổi |
| Vai trò | Senior UI/UX designer full-time, kiêm freelance cho 1–2 khách mỗi quý |
| Nhân khẩu học | 25–35 tuổi, đại học, TP.HCM hoặc Hà Nội; thu nhập chính 18–30 triệu đồng/tháng, freelance thêm 5–15 triệu [Assumption, dựa trên mức 12,1 triệu bình quân của nhóm chuyên môn bậc cao, TCTK, T1]. Laptop Windows + một điện thoại |
| Mục tiêu | Không trễ hạn ở cả việc chính lẫn việc phụ; giữ buổi tối và một phần cuối tuần; biết mỗi ngày việc nào quan trọng nhất; kiếm thêm mà không kiệt sức |
| Nỗi bực bội | Việc rải rác ở Jira, Zalo, Messenger và trong đầu; không thấy tổng thể ngày, tuần; làm cuối tuần thành mặc định; Notion phải tự dựng hệ thống |
| Công cụ hiện tại | Zalo hoặc Teams, Google Calendar, Sheets hoặc Excel, Notion bỏ dở, Google Keep, giấy note; một số dùng TickTick hoặc To Do [Assumption] |
| Câu nói | *"I need a clear boundary between my job and personal life more than any amount of money."* (designer, TP.HCM, VnExpress 09/08/2026) [Data, T2] |

**Quy mô:** lõi khoảng **250–400 nghìn người** (7,3 triệu lao động tri thức × lọc 25–40 tuổi, hai thành phố lớn, dùng Windows, làm nhiều mảng) [Estimate, thấp, ba lần lọc đều là giả định; `raw/target-audience.md`].

**Vì sao chọn:** nhóm lớn nhất có số liệu, và **channel = mảng đời** khớp trực tiếp với tình huống nhiều vai. Lưu ý: chưa tìm thấy lời người dùng nào **đòi** tính năng kiểu channel [Data gap, `raw/customer-voice.md`].

## Persona phụ

**1. Power user AI không lập trình (nhóm E).** PM hoặc marketer có dự án cá nhân, trả Claude Pro/Max, muốn agent đọc lịch và việc để đề xuất kế hoạch, dữ liệu ở máy mình. Ở Việt Nam chỉ **3–15 nghìn người** [Estimate], nhưng là người dùng sớm và người lan truyền tốt nhất, với tới được cả quốc tế qua r/ClaudeAI. Anthropic: khoảng 30% session Claude Code đến từ nghề không phải phần mềm [Data, T1].

**2. Người rời Microsoft To Do (nhóm D), quốc tế, theo cơ hội.** Dùng To Do bằng tài khoản cá nhân trên PC Windows, cần app thay thế đơn giản, native, nhập được dữ liệu. Có hạn chót 30/06/2027. Chỉ với tới được nếu có bản tiếng Anh và trình nhập trước khoảng 04/2027. Quen miễn phí và đa thiết bị [Data + Opinion].

## Anti-persona

| Ai | Vì sao không nhắm |
|---|---|
| Quản lý SME cần giao việc cho nhóm | Cần cộng tác; Zalo, Lark, Base.vn đã phục vụ. Nhắm nhóm này kéo sản phẩm sang quản lý dự án |
| Người chỉ dùng điện thoại | 63,5% lưu lượng web VN từ mobile; không ngồi trước PC |
| Sinh viên | Nhạy giá nhất, mobile-first, ít channel |
| Người mê Notion, Obsidian | Muốn tự dựng hệ thống, sẽ chê "thiếu tính năng" |
| Người thích streak, gamification | Ngược định vị calm. Có thật và đông: Fitbit bỏ streak năm 2023 phải đưa lại [Data, T2 ⚠] |
| Người dùng Mac | Bản 1.0 chỉ có Windows |
| Người sống trong Outlook | Snow Rise đi theo Google Calendar, không có Outlook |

## Thứ bậc nỗi đau

Xếp theo tần suất × cường độ, và **có dẫn tới hành vi trả tiền hay không** (`raw/customer-voice.md`). Nhãn: tần suất là số nguồn độc lập trong lượt nghiên cứu [Data]; cường độ và cột "Dẫn tới trả tiền?" là [Opinion] dựa trên hành vi được ghi nhận.

| # | Nỗi đau | Tần suất | Cường độ | Dẫn tới trả tiền? | Snow Rise đáp ứng |
|---|---|---|---|---|---|
| P4 | **Mất Microsoft To Do**, không có thay thế cho tài khoản cá nhân, mệt vì cứ phải chuyển app | Rất cao (11–12/2026) | 4 | Có thể: bị ép chuyển, nhưng quen miễn phí | Có, nếu có bản tiếng Anh + trình nhập |
| P3 | **App quá rối**, quản lý thành một việc nữa | Cao | 3 | Có: lý do chọn app gọn | Có: nguyên tắc "ít lựa chọn mỗi màn" |
| P1 | **Tội lỗi khi mở app**: đỏ quá hạn, streak gãy | Cao (≥8 nguồn) | 4 | **Yếu**: người đau thường bỏ app về giấy | Có: không gạch đỏ, không streak |
| P8 | **Nhiều vai, kiệt sức**, khó dừng nghĩ về việc | Cao ở VN | 4–5 | **Yếu**: ít khi gắn trực tiếp với app | Một phần: channel, mục tiêu |
| P6 | **Phụ thuộc cloud**: không offline, chậm, dữ liệu không thuộc về mình | Trung bình | 3 | Có ở nhóm nhỏ (HN 883 điểm, Sunsama 231 vote) | Có: local-first |
| P2 | **Việc dở không có chỗ đi**: dồn đỏ hoặc biến mất | Trung bình | 3 | Trung bình | Có: việc dở hiện ké, trôi vào Drift sau 4 ngày |
| P5 | **Giá kiểu Mỹ quá cao** | Trung bình–cao | 3 | Có: lý do chọn app rẻ hơn | Có: giá VN |
| P7 | **Bị ép dùng AI** | Trung bình, tăng | 3 | Gián tiếp | Có, nếu agent thật sự tuỳ chọn |

**Kết luận [Opinion]:** hai nỗi đau mà Snow Rise đặt làm trung tâm (P1 tội lỗi, P8 cân bằng) là có thật nhưng **yếu về hành vi mua**. Căn cứ chính là hành vi: người đau vì tội lỗi thường bỏ app, quay về giấy, không tìm app khác để trả tiền; nhiều indie app "no-guilt" ra mắt gần như không ai để ý (`raw/customer-voice.md`, Bằng chứng phản bác). Lý do mua mạnh hơn nằm ở P3, P4, P5, P6: gọn, native Windows, giá hợp lý, dữ liệu trên máy. "Không tội lỗi" nên là **trải nghiệm** giữ chân người dùng, không phải **lời chào hàng**.

## Jobs-to-be-done

**Chức năng**
- Sáng ra, chọn vài việc thật sự quan trọng từ lịch, email và trong đầu để biết hôm nay làm gì.
- Việc chưa xong tự sang hôm khác mà không mất dấu, không phải dời tay từng việc.
- Đang làm việc khác trên máy, vẫn ghi nhanh hoặc nhận nhắc ngay trên desktop (Voz 2021: muốn nhắc hiện lên màn hình mà không rời chương trình đang dùng).
- Mất mạng vẫn xem và thêm việc.
- App cũ bị khai tử, mang dữ liệu sang không mất gì.

**Xã hội**
- Giữ gia đình ngăn nắp, dùng chung danh sách với vợ/chồng (Snow Rise 1.0 **chưa** đáp ứng).
- Có cảm giác kiểm soát trước sếp và gia đình [Assumption].

**Cảm xúc**
- Mở app thấy nhẹ, không bị trách.
- Tối được dừng nghĩ về việc, biết việc dở đã có chỗ đi (51,2% người Việt được khảo sát khó dừng nghĩ về việc).
- Yên tâm dữ liệu là của mình và app không biến mất.

## Bản đồ ngôn ngữ

| Loại | Tiếng Anh (nguyên văn) | Tiếng Việt (nguyên văn) |
|---|---|---|
| Vấn đề | "wall of red", "the guilt is too much", "graveyard of good intentions", "bloated, web app-like", "sick of having to constantly migrate" | "rối tung", "quá tải", "kiệt sức", "vắt kiệt", "chờ trang tải hết 30 giây", "ngốn RAM" |
| Kết quả mong muốn | "clean slate", "roll quietly to tomorrow", "carried over", "fast, smooth, and native", "I can stop thinking about it" | "hòa hợp thay vì vắt kiệt", "đi được đường dài", "đơn giản, sync nhanh" |
| Bực bội | "Do you actually hate your users?", "Not everything needs to be put into an AI/Copilot agent", "most expensive subscription" | "dữ liệu không thuộc về người dùng", "phải trả phí" |

**Gợi ý chữ [Opinion]:** tiếng Việt nên nói bằng **kết quả** ("nhẹ đầu", "tối được nghỉ", "ngày nào cũng bắt đầu sạch"), vì không thấy người Việt nào nói "app làm tôi tội lỗi". Tránh "quá hạn"; dùng "còn dở từ hôm qua".

## Hành vi mua

- **Ai quyết định:** chính người dùng, không ai duyệt.
- **Khám phá:** Facebook, Zalo, TikTok, YouTube chiếm gần 80% thời gian dùng app; 39% thường xem video review [Data, T2]. Diễn đàn Voz, Tinhte (Tinhte cấm quảng bá sản phẩm, D1).
- **Thời gian quyết định:** thử trong vài phút, bỏ hay ở trong 1–2 tuần, trả tiền sau khi chạm giới hạn gói Miễn phí [Assumption].
- **Tiêu chí (giả định, cần phỏng vấn):** (1) miễn phí đủ dùng hoặc rẻ; (2) dùng được ở nơi cần, gồm xem nhanh trên điện thoại; (3) dễ, ít phải dựng hệ thống; (4) gắn với Google Calendar; (5) tiếng Việt, "hiểu người Việt".
- **Phản đối thường gặp:** "Không có app điện thoại thì sao?"; "Đã quen Notion, Calendar, giấy"; "Sao phải trả khi TickTick miễn phí?"; "Việc của mình nằm trong Zalo"; "App của một người làm, có bị bỏ giữa chừng?"; "Cần Claude Code mới có AI à?".

## Tiếp cận họ ở đâu

Nhãn: số thành viên, follower, số app là [Data, D1/C3]; mật độ là [Opinion]; mức hoa hồng là [Estimate, đề xuất của D1].

| Kênh | Mật độ persona chính | Chi phí | Ghi chú |
|---|---|---|---|
| SEO tiếng Việt: "phần mềm nhắc việc trên máy tính", "app to do list trên windows", "thay thế Microsoft To Do", "time blocking là gì" | Cao | Thời gian | Autocomplete có gợi ý thật; chưa có bài tiếng Việt nào về To Do khai tử [Data, D1] |
| Microsoft Store + winget | Trung bình | Miễn phí | ~250 triệu người dùng/tháng |
| Group Facebook năng suất, Notion Việt Nam (84k+, số 2021 ⚠) | Cao | Miễn phí | Xin phép admin, đăng kiểu build-in-public. Nội quy cụ thể chưa đọc được; Tinhte cấm quảng bá sản phẩm dưới mọi hình thức [Data, T1, D1] |
| Video ngắn founder tự quay | Cao | Thời gian | Creator năng suất VN mỏng, không ai trên 100k follower |
| Người bán template Notion VN (Annie Hoang, Notionking, Một đám mây, QuocHuyCreator, notion.hung ~11.500 follower) | Trung bình | Hoa hồng 30–40% năm đầu | Đề xuất của D1 |
| Thư mục plugin Claude, r/ClaudeAI | Thấp với persona chính, cao với persona phụ 1 | Miễn phí | Nhận MCP local |
| AlternativeTo (trang To Do có 410 app thay thế), Product Hunt | Persona phụ 2 | Miễn phí | Cần bản tiếng Anh |

Chi tiết kế hoạch kênh 90 ngày: `raw/channels.md`.

## Rủi ro "chỉ có desktop"

- **Nghiêng về cần mobile:** 63,5% lưu lượng web VN từ mobile (StatCounter 06/2026); việc giao qua Zalo trên điện thoại; đồng bộ desktop–mobile là tiêu chí hàng đầu ở các bài đánh giá app to-do; To Do vốn đồng bộ miễn phí mọi nền tảng [Data].
- **Nghiêng về desktop đủ:** persona chính ngồi máy 8–10 giờ/ngày; lập kế hoạch và time-blocking diễn ra ở bàn làm việc; 87,3% desktop VN là Windows.
- **Lối thoát có sẵn:** việc xếp vào Google Calendar thì xem được trên điện thoại [Opinion: biện pháp giảm nhẹ quan trọng nhất].
- **Đánh giá:** rủi ro **cao với giữ chân**, **trung bình với thu hút**. Đây là **khoảng trống dữ liệu lớn nhất** về khách hàng.

## Thẩm định nhu cầu

| Tiêu chí | Mức | Căn cứ |
|---|---|---|
| Nhu cầu tìm kiếm toàn cầu | Vừa | "daily planner" đỉnh tháng 1, đáy tháng 3–7 (proxy, T3) |
| Nhu cầu tìm kiếm VN | Yếu–Vừa | Kết quả bị Lark, ClickUp, MISA chiếm; có gợi ý autocomplete cho nhắc việc trên PC |
| Cạnh tranh | Mạnh | Thị trường đã được chứng minh, đông |
| Chi tiêu toàn cầu | Vừa | Productivity giá trung vị 8 USD/tháng |
| Chi tiêu VN | Yếu–Vừa | Miễn phí là mặc định; chi cho AI tăng nhanh |
| **Tổng thể** | **Vừa, nghiêng thận trọng** | `raw/demand-signals.md` |

**Mỏ neo giá VN:** Spotify 59.000đ/tháng; YouTube Premium 79.000đ; Google One 100GB 45.000đ; TickTick 69.000đ/tháng, 639.000đ/năm (~49% giá Mỹ); Microsoft 365 Personal 2.099.000đ/năm [Data, T1]. App năng suất ở VN định giá khoảng 50% giá Mỹ [Estimate].

**Khoảng giá đề xuất (chưa thử nghiệm):**

| | Pro tháng | Pro năm | Trọn đời |
|---|---|---|---|
| Việt Nam | 49.000đ (chủ yếu làm mỏ neo) | 399.000đ | 999.000đ (đặt sớm 799.000đ) |
| Quốc tế | 5 USD | 39 USD | 99 USD (đặt sớm 79 USD) |

**Ràng buộc thu tiền:** ở VN, VietQR không tự gia hạn và phí cố định 0,50 USD của MoR quốc tế ăn ~25% đơn 49.000đ, nên **gói tháng ở VN gần như không thu được** ngoài Microsoft Store; gói năm và trọn đời là sản phẩm chính [Opinion, `raw/geographic.md`].

## Khoảng trống dữ liệu

1. **Thiếu app mobile có khiến người Việt bỏ app kế hoạch không**: lớn nhất.
2. Tỉ lệ người Việt trả tiền cho app năng suất; chọn mua một lần hay thuê bao.
3. Lời người dùng đòi tính năng kiểu channel.
4. Thread r/microsoft về To Do; review 1–3 sao trực tiếp.
5. Chi tiết 5+ cuộc trò chuyện founder đã có (chưa ghi lại).
6. Lượng tìm kiếm thật cho từ khoá tiếng Việt.

## Liên kết chiến lược

- Khoảng giá đề xuất nằm dưới Sunsama (17–22 USD) và rẻ hơn TickTick ở VN khoảng 38% (399.000đ so với 639.000đ/năm) (`competitor-landscape.md`), nhưng giá trọn đời quốc tế 99 USD cao gấp đôi Musli.
- Nỗi đau P4 (To Do) là cửa sổ có hạn (`market-analysis.md`, Thời điểm), cần bản tiếng Anh: mâu thuẫn với chiến lược tiếng Việt trước của V1.
- P1 yếu về hành vi mua; Product Hunt cho thấy app trả tiền với thông điệp calm gần như vô hình, nhưng không tách được tác động của giá (`competitor-landscape.md`, mục GTM).
- Gói Miễn phí phải đối đầu với ba lựa chọn miễn phí: TickTick/Todoist free, Super Productivity, Hyperfocus (Mac) (`competitor-landscape.md`).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- "Không tội lỗi" chưa chứng minh được là lý do trả tiền; người đau nhất thường bỏ app về giấy.
- Thói quen mobile-first, Zalo-first mâu thuẫn với bản chỉ có desktop.
- Không có dữ liệu Việt Nam về hành vi chọn và trả tiền cho app năng suất; chưa có phỏng vấn nào được ghi lại.
- Nhóm rời To Do quen miễn phí và cần đa thiết bị, list chung gia đình: ba thứ Snow Rise 1.0 không có.
- Gói tháng ở VN gần như không thu được (VietQR không tự gia hạn; phí cố định của MoR ăn ~25% đơn 49.000đ).
- Kênh cộng đồng VN có thể bị chặn vì quảng bá (Tinhte cấm; nội quy group Facebook chưa đọc được).

**Cờ vàng (Yellow Flags):**
- Nhóm Claude Code ở VN quá nhỏ (3–15 nghìn [Estimate]) để làm động cơ tăng trưởng.
- Creator năng suất Việt Nam mỏng; founder phải tự làm nội dung.
- App local-first dễ bị crack; tỉ lệ dùng phần mềm lậu ở VN đang giảm nhưng số liệu chỉ là giai thoại.

## Nguồn
- `raw/customer-voice.md` (C1), `raw/demand-signals.md` (C2), `raw/target-audience.md` (C3), `raw/channels.md` (D1), `raw/geographic.md` (D2); URL đầy đủ và tier trong từng file.
