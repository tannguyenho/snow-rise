# Bức tranh cạnh tranh

**Phase:** 3 · Market Research (tổng hợp)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (giá lấy từ trang chính thức; vốn, đội, doanh thu phần lớn là nguồn T3 cũ)

---

## Tổng quan cạnh tranh

- **Đông và phân mảnh.** Không calm planner nào vượt 3 triệu USD ARR, trừ Motion (đã sang B2B) và to-do đại chúng (Todoist, TickTick) [Data + Estimate, `raw/direct-competitors.md`].
- **Ba cụm:** (a) cloud SaaS cao cấp 15–34 USD/tháng, không free: Sunsama, Akiflow, Morgen, Motion; (b) đại chúng giá rẻ có free: Todoist 5–7 USD, TickTick ~4 USD/tháng; (c) **indie local-first hoặc mã nguồn mở mới nổi**, miễn phí hoặc mua một lần: Super Productivity, dayGLANCE, Musli, Hyperfocus, Open Sunsama, Clearing, Kenotex [Data, B1–B3, C2].
- **Mức đe doạ tổng thể: Cao về tính năng, Trung bình về định vị** [Opinion]. Gần như mọi tính năng của Snow Rise đã có người làm; tổ hợp calm + Windows native + tiếng Việt thì chưa.

## Ma trận so sánh đối thủ

Nhãn: giá, nền tảng, tính năng là [Data] từ trang chính thức (T1) ngày 06/12/2026; vốn, số người dùng, ARR là [Data, T2/T3] hoặc [Estimate] như ghi trong ô; cột Đe doạ là [Opinion]. ⚠ = dữ liệu cũ hơn 18 tháng.

| Tên | Sản phẩm | Giá (06/12/2026) | Đối tượng | Vốn | Traction | Windows native | Local / offline | AI agent / MCP | Điểm mạnh chính | Điểm yếu chính | Đe doạ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Sunsama** | Calm daily planner, nghi thức ngày | 22 USD/th; 17 trả năm; không free; trial 14 ngày | Knowledge worker cá nhân | Nhỏ (mâu thuẫn 0,15–3M) ⚠ | ARR ước 1,5–3M [Estimate, Latka 2023–2024 ⚠] | Không (web đóng gói) | Không; request offline 231 vote | Sunny AI + MCP hosted chính chủ (objectives, channels, timer) | Chuẩn mực calm planner | Đắt, không free, không offline | **Cao** |
| **TickTick** | To-do + lịch + Pomodoro + habit | Free; 49,99 USD/năm; VN 69.000đ/th, 639.000đ/năm | Đại chúng, châu Á | Không rõ | 16M+ người dùng | Có app Windows (native chưa rõ) | Cache offline [Assumption] | AI cơ bản; MCP cộng đồng | **Có tiếng Việt**, rẻ, widget Windows | Rối, không calm | **Cao ở VN** |
| **Todoist** | To-do đại chúng + Ramble | Free; Pro 5–7 USD | Đại chúng | Tự thân [Assumption] | 50M+ người dùng | Không (web đóng gói) | Giới hạn | Ramble (giọng nói, ~5× chuyển đổi), MCP mở + hosted; **có trình nhập To Do miễn phí** | Thương hiệu, giá rẻ, tin cậy lâu dài | Quá hạn đỏ gây tội lỗi | Trung bình |
| **Akiflow** | Universal inbox + timebox | 34 USD/th; 19 trả năm; trial 7 ngày cần thẻ | Power user | 1,9–2,3M (nguồn lệch: Dealroom, Crunchbase) ⚠ | ARR ~1,8M [T3] | Không | Có offline (theo nguồn chính thức cũ) | Aki AI + MCP hosted | Nhanh, nhiều tích hợp | Đắt, bắt thẻ khi trial | Trung bình |
| **Morgen** | Lịch hợp nhất + AI Planner | 30 USD/th; 15 trả năm | Người nhiều lịch | ~1M ⚠ | 248k người dùng (tự công bố) | Có app Windows | Không rõ | AI Planner người duyệt + MCP beta | Đa nền tảng cả Linux | Đắt | Trung bình |
| **Super Productivity** | Task + time tracking mã nguồn mở | Miễn phí | Dev, người coi trọng riêng tư | Không | ~24k sao GitHub, ~135 sponsor | Electron, có trên Store | **Có** | Chỉ MCP cộng đồng | Miễn phí, local, mở | UI kỹ thuật, không calm | Trung bình |
| **dayGLANCE** (mới) | Local-first daily planner | Miễn phí (MIT) + bản store trả phí | Người coi trọng riêng tư | Không | ~197 sao | Electron | **Có** | **MCP local + hoàn tác qua journal**, BYOK | Kiến trúc agent trùng Snow Rise | Nhỏ, không calm, không tiếng Việt | **Trung bình–Cao** |
| **Musli** (mới) | Desktop planner | **49 USD một lần** | Prosumer desktop | Không rõ | Không rõ | Có (Windows, macOS, Linux) | **Có, offline** + đồng bộ Google Calendar | Không rõ | Hình dạng gần Snow Rise nhất; có trang SEO "X alternative" | Chưa kiểm (giọng điệu, chất lượng) | **Cao** |
| **Hyperfocus** (mới) | Planner goals-first, "ít việc hơn danh sách dài" | **Miễn phí** | Prosumer Mac | Không rõ | 312 upvote, #2 Product of the Day (30/08/2026) | Không (macOS) | **Có, local-first** | Có AI | Định vị gần Snow Rise nhất: **mục tiêu trước** | Chỉ Mac | Trung bình (Cao nếu ra Windows) |
| **Open Sunsama** (mới) | Planner mã nguồn mở, time blocking | **Miễn phí** | Solopreneur | Không | Đã xếp hạng cho "best Sunsama alternatives" | Không rõ | Không rõ | **"Works with any AI agent"** | Chiếm sẵn định vị "planner + mọi agent" | Không rõ | **Trung bình–Cao** |
| **Clearing** (mới) | Day planner Mac/iPhone | 19,99 → 29,99 USD một lần | Người dùng Apple | Không rõ | Ra mắt 11/2026 | Không | Có | MCP trong app | Mua một lần, local | Chỉ Apple | Thấp (cao nếu ra Windows) |
| **Motion** | AI work suite | 19 USD/người + credit | SMB | 65–75M (mâu thuẫn: Dealroom, Motion), định giá 550M | ARR ~50M | Không | Không | AI Employees | Vốn lớn | Đã bỏ cá nhân, gây áp lực | Thấp |
| **Microsoft To Do** | To-do đơn giản | Miễn phí | Người dùng Windows, Outlook | — | Không công bố | Có | Có | Không | Đơn giản, miễn phí, đa thiết bị | **Khai tử 30/06/2027** | Cơ hội, không phải đe doạ |

Nguồn: `raw/direct-competitors.md` (B1), `raw/indirect-competitors.md` (B2), `raw/competitor-gtm.md` (B3), `raw/demand-signals.md` (C2).

## Bản đồ định vị

Hai trục giúp thấy khoảng trống: **nơi dữ liệu ở** (cloud ↔ trên máy) và **giọng điệu** (năng suất, kỷ luật ↔ calm, cân bằng).

| | Năng suất, kỷ luật | Calm, cân bằng |
|---|---|---|
| **Cloud** | Motion, Akiflow, Todoist, TickTick, Morgen | Sunsama, Tiimo, Structured |
| **Trên máy** | Super Productivity, dayGLANCE | Hyperfocus, Clearing, Kenotex (đều chỉ Apple). **Musli** (Windows) chưa kiểm giọng điệu, có thể nằm ở đây |

Trục giọng điệu **không đủ chắc** để làm khoảng trống: Musli có Windows, chạy offline, giọng điệu chưa kiểm [Data gap]. Trục có bằng chứng chắc là **ngôn ngữ**: chỉ TickTick có tiếng Việt, và TickTick ở ô cloud + năng suất. Khoảng trống đứng được là **"trên máy + Windows + tiếng Việt"**; "calm" là lớp cộng thêm, chưa phải khoảng trống đã chứng minh [Opinion, dựa trên B1, B3].

## Tóm tắt GTM của đối thủ

Nhãn: tỉ lệ truy cập, số ambassador, số người dùng là [Data] theo nguồn ghi trong ô; cột Mức bão hoà là [Opinion].

| Kênh | Ai đang dùng | Mức bão hoà | Ghi chú |
|---|---|---|---|
| SEO tiếng Anh | Morgen (~60% truy cập từ tìm kiếm tự nhiên), Musli (trang "X alternative") | **Cao**; "Sunsama alternative" đã bão hoà | [Data, Similarweb 10/2026, T2] |
| Creator, affiliate | Sunsama (600+ ambassador, ~50% giá năm; 100 USD mỗi khách), Akiflow (YouTube) | Trung bình ở tiếng Anh; **gần như trống ở tiếng Việt** | Số Sunsama từ case study của nhà cung cấp, thiên lệch [T3] |
| Quảng cáo tìm kiếm | Sunsama (9,7% truy cập) | Cao | Không hợp: CAC > LTV |
| Trial như marketing | Sunsama, Morgen: 14 ngày không thẻ; Akiflow bắt thẻ và bị chê | — | Chính sách giá dạng manifesto của Sunsama là nội dung quảng bá |
| Launch lặp lại | Akiflow (Product Hunt mỗi bản lớn) | Trung bình | Product Hunt 2026 phân cực: sản phẩm miễn phí hoặc mã nguồn mở lên top (Hyperfocus 312 upvote), sản phẩm trả tiền với thông điệp calm/local-first/pay once gần như vô hình (CapyPlan 6, PlainList 2) [Data, C2]. Chưa tách được tác động của giá với tác động của thông điệp |
| Microsoft Store | Super Productivity; đối thủ lớn không đầu tư | **Thấp** | ~250 triệu người dùng/tháng; đăng ký miễn phí cho cá nhân [Data, D1] |
| Cộng đồng tiếng Việt | Không đối thủ quốc tế nào | **Trống** | Group Notion VN, người bán template Notion [Data, B3, D1] |
| Thư mục plugin Claude | 342 plugin chính thức | Thấp | **Nhận cả MCP local** (D1 sửa kết luận của B3); cổng nộp GA 25/09/2026 [Data, T1] |

## Đánh giá rủi ro nền tảng

| Nền tảng | Có thể nuốt phần nào | Khả năng | Mốc | Giảm thiểu |
|---|---|---|---|---|
| **Google** (Gemini Daily Brief, Tasks, Scheduled Actions, "Your Day") | "AI xếp ngày cho bạn" | **Cao** ở Mỹ (miễn phí từ 04/09/2026); chưa rõ khi nào tới VN, có tiếng Việt không [Data, T2] | 6–18 tháng | Đừng bán "AI xếp ngày"; bán nơi ở của kế hoạch và nghi thức cá nhân; dùng Google Calendar làm nền chứ không cạnh tranh |
| **Microsoft** (Copilot, Planner Agent) | Lập kế hoạch trong Outlook | **Thấp** cho cá nhân: Microsoft đang **rút** khỏi to-do cá nhân [Data, T1] | — | Biến việc rút lui thành cơ hội |
| **OpenAI, Anthropic** (connector Calendar, scheduled tasks) | Agent tự quản lịch | Trung bình. Agent ghi được lịch nhưng **không có chỗ lưu việc**: Claude chỉ có connector Gmail, Calendar, Drive; ChatGPT không có Google Tasks native [Data, T1] | 12–24 tháng | Mở MCP cho agent khác giảm phụ thuộc vào một nhà cung cấp. Nhưng "kho kế hoạch cho mọi agent" **không còn trống**: Open Sunsama (miễn phí, mã nguồn mở) đã chiếm định vị này, Todoist có MCP mở [Data, B1, B3]. Chỉ có giá trị khi đi cùng Windows native và tiếng Việt [Opinion, độ tin cậy Thấp] |
| **Anthropic** (chính sách gói thuê bao) | Làm hỏng tính năng agent | **Cao** (6 lần đổi lớn trong 2026) | Bất cứ lúc nào | App phải đủ dùng không có agent; thêm đường lui API key của người dùng; lớp "nguồn AI" trừu tượng |

Bài học Notion Mail (đóng 22/09/2026 vì hơn 50% người dùng giao việc cho agent thay vì mở app) [Data, T2]: app mà giá trị chỉ nằm ở giao diện thao tác sẽ bị agent ăn mất. Giá trị phải nằm ở **dữ liệu kế hoạch tích luỹ** và **trải nghiệm lúc lập, lúc khép ngày**.

## Phân tích chi phí chuyển đổi

- **Giữ người dùng ở lại app cũ:** dữ liệu và thói quen; tích hợp (Outlook với To Do, Jira với Super Productivity); đa thiết bị; miễn phí [Data, B2, C1].
- **Thời điểm người ta chịu chuyển nhất là khi bị ép**: app bị khai tử hoặc tăng giá. App hopping chỉ là giai thoại [Data, B2]. Đây là lý do cửa sổ To Do quan trọng.
- **Cách giảm chi phí vào:** trình nhập từ To Do, Todoist, Google Tasks; dùng Google Calendar làm nền để người dùng không bỏ lịch đang có.
- **Cách giữ chân mà không khoá dữ liệu:** lịch sử theo channel, nhìn lại tuần, ghi nhớ thói quen của agent tích luỹ trên máy. Local-first còn giúp người dùng quay lại dễ: nhóm Productivity có tỉ lệ tái kích hoạt 36% [Data, T1].

## Khuyến nghị chiến lược

**Cạnh tranh ở đâu**
- Ô "calm + trên máy + Windows native + tiếng Việt". Đối thủ thật ở Việt Nam là **TickTick và Todoist bản miễn phí**, không phải Sunsama.
- Người dùng Windows rời To Do, **chỉ khi** ra kịp bản tiếng Anh và trình nhập trước khoảng 04/2027.

**Tránh ở đâu**
- Đừng dùng MCP, local-first, hoàn tác làm thông điệp khác biệt chính: dayGLANCE, Musli, Super Productivity đã có.
- Đừng bán "AI xếp ngày cho bạn": Gemini làm miễn phí.
- Đừng tranh từ khoá "Sunsama alternative" hay chạy quảng cáo trả phí.

**Khác biệt hoá thế nào** [Opinion]
- **Mục tiêu đứng đầu ngày** đáng giữ, nhưng **không độc quyền**: Hyperfocus (miễn phí, Mac) đã làm goals-first và được đón nhận tốt. Bằng chứng Product Hunt không tách được tác động của giá miễn phí với thông điệp, nên chưa chứng minh goals-first mạnh hơn "không tội lỗi" [Data, C2; độ tin cậy Thấp]. Khác biệt của Snow Rise là goals-first **trên Windows, bằng tiếng Việt**.
- Tauri nhẹ hơn Electron: đáp đúng lời chê "ngốn RAM", "WebView2 wrapper" của người dùng To Do và Voz [Data, C1].
- Agent chủ động có trí nhớ thói quen: chưa thấy ai làm, nhưng chỉ hấp dẫn nhóm nhỏ và có rủi ro nền tảng, nên là móc cho người dùng sớm, không phải thông điệp đại chúng.
- Gói Miễn phí phải đủ thay TickTick free; gói trọn đời cạnh tranh trực tiếp với Musli (49 USD) và Clearing (29,99 USD).
- **Sửa một khẳng định của brainstorm:** `00-intake/brainstorm.md` viết "không đối thủ nào có giá theo vùng cho Đông Nam Á". Thực tế TickTick bán ở VN 639.000đ/năm, khoảng 49% giá Mỹ [Data, T1, C2]. Giá VN là khác biệt so với Sunsama, Akiflow, Morgen, **không phải** so với TickTick.

## Phân tích điểm yếu

| Đối thủ | Điểm yếu dễ tấn công | Snow Rise thắng bằng |
|---|---|---|
| Sunsama | Đắt, không free, không offline (231 vote), không có giá theo vùng | Giá VN, chạy trên máy, miễn phí đủ dùng |
| TickTick | Rối, quá nhiều tính năng, không calm, bản free giới hạn lịch và 9 list. Đã có giá theo vùng ở VN | Gọn, ít lựa chọn mỗi màn, mục tiêu đầu ngày, tiếng Việt tự nhiên hơn; không thắng được bằng giá |
| Microsoft To Do | Bị khai tử; tài khoản cá nhân không có thay thế | Native Windows, My Day kiểu "trang sạch" nhưng việc dở trôi có chủ đích |
| Super Productivity | UI kỹ thuật, không calm, không AI | Thiết kế chất lượng cao, calm |
| dayGLANCE | Nhỏ, Electron, không định vị | Định vị rõ, Tauri, tiếng Việt |

## Khoảng trống dữ liệu

- Số người dùng và người trả tiền của Sunsama, Akiflow; doanh thu Musli, dayGLANCE.
- TickTick và Morgen trên Windows là native hay Electron.
- Sunsama Sunny có chạy chủ động theo lịch không.
- Review 1–3 sao trực tiếp trên G2, Capterra, Microsoft Store; Reddit chỉ đọc gián tiếp qua blog.
- Microsoft Store ở Việt Nam có thu VND hay MoMo không.

## Liên kết chiến lược

- Khoảng trống "calm + Windows + tiếng Việt" khớp với nỗi đau P3 (app quá rối) và P6 (phụ thuộc cloud) ở `target-audience.md`, nhưng **không** khớp với P8 (kiệt sức) theo cách trực tiếp: người Việt không gắn kiệt sức với app.
- Giá trọn đời đề xuất 999.000đ / 99 USD (`target-audience.md`, mục Thẩm định nhu cầu) cao gấp đôi Musli (49 USD): cần lý do rõ (calm, tiếng Việt, agent) hoặc hạ giá quốc tế. Gói năm đề xuất 399.000đ rẻ hơn TickTick VN (639.000đ) khoảng 38%.
- Rủi ro nền tảng Google ở đây nối với xu hướng "agent nuốt app" ở `industry-trends.md`.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- MCP local + hoàn tác không còn độc quyền (dayGLANCE trên Windows từ ~09/2026).
- Sunsama có MCP phủ đúng channel, objective, timer.
- TickTick có tiếng Việt, Windows, ~4 USD/tháng, đã có giá theo vùng ở VN: rào cản lớn nhất ở đầu cầu.
- Gemini Daily Brief miễn phí làm phần "AI xếp ngày".
- **Open Sunsama** (miễn phí, mã nguồn mở) đã chiếm định vị "planner chạy với mọi agent AI": hướng "kho kế hoạch cho mọi agent" không còn trống.
- **Hyperfocus** (miễn phí, goals-first, local-first) đã làm đúng khác biệt "mục tiêu đứng đầu ngày", hiện chỉ trên Mac.
- **Musli** có hình dạng gần Snow Rise nhất (desktop Windows, offline, đồng bộ Google Calendar, 49 USD một lần) và đã làm SEO "X alternative".
- **Super Productivity** miễn phí, có trên Microsoft Store, có daily planner và timeboxing, tăng 883 sao/30 ngày: trùng nhóm người dùng kỹ thuật trên Windows.

**Cờ vàng (Yellow Flags):**
- Todoist đã có trình nhập To Do miễn phí.
- Giá đối thủ đổi nhanh trong 2026 (Sunsama, Motion có số mâu thuẫn).
- Cửa sổ "MCP local trên Windows" ngắn, khoảng 12–24 tháng.

## Nguồn
- `raw/direct-competitors.md` (B1), `raw/indirect-competitors.md` (B2), `raw/competitor-gtm.md` (B3), `raw/demand-signals.md` (C2), `raw/channels.md` (D1); URL đầy đủ và tier trong từng file.
- `soucre/research-ma-tran-tinh-nang-doi-thu.md` (nhánh `research/ma-tran-tinh-nang-doi-thu`, 02/12/2026): ma trận tính năng nền của 6 app.
