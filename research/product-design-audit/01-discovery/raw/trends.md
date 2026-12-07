# Xu hướng ngành: app lập kế hoạch cá nhân

> **Phase:** 01 Discovery (phát hiện thô) · **Agent:** A2 Xu hướng ngành và thời điểm · **Ngày:** 06/12/2026 · **Độ tin cậy:** Trung bình (số liệu hành vi và đầu tư có nguồn T1–T2; số liệu MCP, Obsidian, Tauri chủ yếu T3)
> Phạm vi: 4 vòng, khoảng 30 lượt WebSearch và WebFetch. Nhãn: [Data] số liệu có nguồn, [Estimate] ước tính của bên thứ ba hoặc của agent, [Assumption] giả định, [Opinion] nhận định.
> Tier nguồn: T1 là báo cáo phân tích, học thuật, chính phủ. T2 là báo công nghệ uy tín, thông cáo, tài liệu chính thức. T3 là blog, aggregator, mạng xã hội.
> Cờ **[CŨ]**: dữ liệu cũ hơn 18 tháng (trước 06/06/2025). Cờ **[SÁT NGƯỠNG]**: 17–18 tháng.

---

## Xu hướng công nghệ

### 1. AI agent lập kế hoạch thành tính năng mặc định của app năng suất

**Mô tả.** Trong 2025–2026 gần như mọi đối thủ trực tiếp đã gắn một lớp AI vào việc lập lịch, nhưng theo ba kiểu khác nhau:

| Kiểu | Đại diện | Cách làm | Nguồn |
|---|---|---|---|
| Tự xếp lịch hoàn toàn | Motion | Thuật toán tự đặt việc vào lịch; năm 2025 chuyển trọng tâm sang "agentic work suite" cho doanh nghiệp nhỏ (SMB) | SiliconANGLE 08/09/2025 (T2) |
| Gợi ý, người duyệt (human-in-the-loop) | Morgen AI Planner | Đưa đề xuất lịch, người dùng xem trước và duyệt rồi mới ghi vào lịch. Giá 15 USD/tháng (trả năm) | Morgen blog 2026 (T3, đối thủ tự viết) |
| Trợ lý ngôn ngữ tự nhiên | Akiflow Aki | Nhận lệnh bằng lời, không tự xếp lại lịch. Beta trong app từ 06/03/2025. Giá 19 USD/tháng (trả năm) | Akiflow changelog (T2), Morgen blog (T3) |
| Nghi thức + AI nhẹ + MCP | Sunsama | Không tự xếp lịch; giữ nghi thức Daily Planning. AI gán thời lượng, kênh, tên việc cho việc tạo từ MS Teams (04/2026). Ra **MCP server chính chủ** (OAuth) đầu 2026, hết beta 27/08/2026 | help.sunsama.com (T2), roadmap.sunsama.com (T2) |

Nền tảng lớn cũng vào cuộc:
- **Google Gemini**: Scheduled Actions (06/2025), Tasks/Spark kết nối Gmail, Calendar, Docs; tính năng "Help me schedule" (10/2025). Tasks trong Gemini miễn phí cho người 18+ ở Mỹ, Canada, Úc, Ấn Độ, Nhật, Hàn [Data] (support.google.com, TechCrunch 14/10/2025, T2).
- **OpenAI**: ChatGPT Pulse (25/09/2025) gửi bản tin sáng dựa trên lịch và email; tháng 06/2026 OpenAI thay Pulse bằng hub **scheduled tasks** [Data] (TechCrunch, 9to5Mac 17/06/2026, T2).
- **Notion**: Custom Agents ra 02/2026, người dùng đã tạo hơn 1 triệu agent [Data] (Wikipedia tổng hợp từ thông cáo, T2–T3). Notion Calendar (từ Cron) vẫn hoạt động.
- **Microsoft**: số agent trong hệ sinh thái Microsoft 365 tăng 15 lần so với cùng kỳ, 18 lần ở doanh nghiệp lớn [Data] (Work Trend Index 2026, 05/2026, T1).

**Giai đoạn chấp nhận.** Đa số sớm (early majority) ở phía nhà cung cấp: Gartner dự báo 40% ứng dụng doanh nghiệp có agent theo nhiệm vụ vào cuối 2026, so với dưới 5% năm 2025 [Data, dự báo] (Gartner 26/08/2025, T1). Phía người dùng cá nhân vẫn ở giai đoạn người dùng sớm (early adopters) [Opinion].

**Tác động tới Snow Rise: vừa đe doạ vừa cơ hội.**
- Đe doạ: "AI lập kế hoạch" không còn là điểm khác biệt; Sunsama, đối thủ gần nhất về định vị, đã có MCP server chính chủ nên agent của người dùng (Claude, ChatGPT) cũng lập kế hoạch được trên Sunsama [Data].
- Cơ hội: Sunsama chọn kiểu "MCP server trên cloud + OAuth", còn Snow Rise là MCP **chạy trên máy, dữ liệu trên máy**, agent có **trí nhớ thói quen** và **tự chạy theo lịch**. Tổ hợp này chưa thấy ở đối thủ nào [Opinion; KHOẢNG TRỐNG: chưa kiểm hết các app nhỏ].

**Mốc thời gian.** 2025: AI thành tính năng phổ biến. 2026: chuyển từ "AI trong app" sang "app phục vụ agent bên ngoài" (MCP). 2027: [Estimate] agent đa năng tự lập lịch thành phổ biến với người dùng phổ thông.

### 2. MCP: app tự cung cấp server để agent của người dùng điều khiển

**Mô tả.** Model Context Protocol ra 11/2024, đến 2026 đã thành chuẩn kết nối agent–app.
- 97 triệu lượt tải SDK mỗi tháng (TypeScript + Python) vào 05/2026, tăng từ khoảng 2 triệu lúc ra mắt [Data] (nhiều bài DEV Community, Nordic APIs, T3; số được lặp lại thống nhất ở 4+ nguồn nhưng gốc là thông báo của Anthropic, chưa đọc trực tiếp).
- Hơn 10.000 MCP server công khai đang hoạt động; MCP.so liệt kê hơn 21.000 [Data] (T3).
- OpenAI, Google, Microsoft, GitHub đều hỗ trợ MCP [Data] (T3, đối chiếu khớp với tài liệu Claude và ChatGPT connector directory).
- Thư mục connector của Claude có hơn 200 connector kể từ 07/2025; custom connector (remote MCP) có cả ở gói Free. "MCP Apps" cho phép MCP server mang giao diện riêng vào trong Claude [Data] (claude.com blog, T2).
- 38,7% MCP server không yêu cầu xác thực [Data] (T3, cần kiểm lại), một rủi ro bảo mật mà người dùng có thể lo ngại.

**Giai đoạn.** Hạ tầng đã ổn định; với người dùng cuối (không phải dev) vẫn đang ở giai đoạn người dùng sớm. a16z (01/2026) ghi nhận Apps Directory và Skills đang đưa MCP tới người dùng phổ thông [Opinion] (T2).

**Tác động tới Snow Rise: cơ hội lớn, có rủi ro.**
- Cơ hội: kiến trúc "app là nguồn dữ liệu, agent của người dùng là bộ não" đi đúng hướng ngành. Snow Rise không phải trả tiền mô hình nên chi phí biên gần bằng 0 [Opinion].
- Rủi ro: thiết lập MCP local với Claude Code vẫn khó với người không làm kỹ thuật; đối thủ cloud chỉ cần bấm OAuth trong thư mục connector [Opinion]. Cần lối vào dễ như connector directory.

**Mốc.** Đã chín về hạ tầng (2026). Cửa sổ khác biệt cho "MCP local + agent có trí nhớ" có lẽ kéo dài 12–24 tháng trước khi đối thủ làm theo [Estimate].

### 3. Mô hình "Bring your own AI" (người dùng tự mang gói AI)

**Mô tả.** Thay vì app trả tiền API rồi tính phí AI, app để người dùng dùng gói Claude, ChatGPT, Gemini họ đã trả.
- Số người trả tiền cho Claude tăng khoảng 75% từ tháng 1 đến giữa 2026, đa số mua gói Pro 20 USD/tháng [Data] (TechCrunch 28/03/2026 và 25/06/2026 dẫn dữ liệu giao dịch của Indagari trên khoảng 28 triệu người tiêu dùng Mỹ, T2).
- Số người dùng hoạt động hằng tuần của Claude Code tăng gấp đôi từ 01/01/2026; doanh thu Claude Code trên 2,5 tỷ USD/năm theo run-rate [Data] (Simon Willison 12/02/2026 dẫn thông báo Anthropic, T2–T3).
- Mâu thuẫn: các nguồn T3 đưa doanh thu năm của Anthropic rất khác nhau (19 tỷ USD so với 80 tỷ USD); không dùng các số này.

**Giai đoạn.** Người dùng sớm. Phần lớn ví dụ BYO là app dành cho dev (Cursor, các client MCP). App năng suất cho người dùng phổ thông hầu như vẫn tự tính phí AI (Motion, Akiflow, Morgen gộp AI vào gói 15–34 USD/tháng) [Data/Opinion].

**Tác động tới Snow Rise: cơ hội nhưng thu hẹp tệp người dùng.**
- Cơ hội: giá Pro có thể thấp hơn hẳn Sunsama hay Motion vì không gánh chi phí mô hình [Opinion].
- Đe doạ: tệp khách hàng bị giới hạn ở người **đã** trả Claude và chịu dùng Claude Code. Đây là tệp đang lớn nhanh nhưng vẫn nhỏ so với tệp người bận rộn nói chung [Assumption]. KHOẢNG TRỐNG DỮ LIỆU: không có số người dùng Claude Code không phải dev.

### 4. Phong trào local-first và sự trở lại của app desktop

**Mô tả.**
- Ink & Switch đưa ra khái niệm local-first (2019) và kỷ niệm 10 năm hoạt động (essay "Tenfold") [Data] (T1 học thuật, **[CŨ]** với bài gốc).
- FOSDEM 02/2026 dành nguyên một devroom 8 giờ, 24 phiên cho local-first [Data] (fosdem.org, T2). Smashing Magazine 05/2026 có bài kiến trúc local-first [Data] (T2). Sync engine (Automerge, ElectricSQL, PowerSync) được mô tả là đã chín trong 2026 [Opinion] (T3).
- Obsidian, ví dụ thành công tiêu biểu: khoảng 1,5 triệu MAU, tăng 22%/năm, ARR ước khoảng 25 triệu USD, không gọi vốn, khoảng 18 người [Estimate] (fueler.io, Taskade 2026, T3; 36Kr đưa định giá khoảng 350 triệu USD, T3). Các số này chưa có nguồn T1–T2 xác nhận.
- Tauri: trong 10.778 app Mac phân tích từ binary, Tauri chiếm 7,7% (827 app), đã vượt Qt (4,2%); Electron 19,4%; app Tauri có kích thước trung vị 26,2 MB [Data] (Desktop Insights 08/06/2026, T2–T3; **chỉ là dữ liệu Mac**, KHOẢNG TRỐNG cho Windows). Các bài T3 cho số "tăng 35%/năm sau bản 2.0" chưa kiểm được.

**Giai đoạn.** Với dev: đa số sớm. Với người dùng: "dữ liệu nằm trên máy" vẫn là giá trị ngách, mạnh ở nhóm quan tâm quyền riêng tư và người dùng thành thạo (power user) [Opinion].

**Tác động tới Snow Rise: cơ hội về định vị, đe doạ về phân phối.**
- Cơ hội: local-first cộng với nỗi lo quyền riêng tư khi dùng AI (xem phần hành vi) tạo một câu chuyện rõ ràng [Opinion].
- Đe doạ: không có tài khoản và không đồng bộ thì khó có bản di động, mà lập kế hoạch ngày thường cần điện thoại. Nhiều đối thủ có đủ web, mobile, desktop [Opinion]. Chỉ có Windows thì bỏ qua nhóm người dùng Mac, vốn đông trong giới mua app năng suất trả phí [Assumption].

---

## Hoạt động đầu tư

### Tổng quan

Vốn đổ mạnh vào **AI agent cá nhân đa năng**, còn mảng **lịch và lập kế hoạch chuyên biệt** đang co lại và hợp nhất.

- Vốn cho startup AI agent cá nhân: 87 triệu USD (2023) → 200 triệu (2024) → 620 triệu (2025) → **1,8 tỷ USD (2026, tính đến 30/09)** [Data] (Dealroom 30/09/2026, T1–T2). Riêng Instinct chiếm 1,4 tỷ, nên vốn **tập trung rất cao**.
- 9 trong 17 agent cá nhân của big tech tới tay người dùng trong 2026, 5 cái kể từ tháng 8 (Grok Bot, Meta Muse, Siri beta, OpenAI Dots...) [Data] (Dealroom, T1–T2).
- Tổng vốn "AI productivity" 8,6 tỷ USD năm 2025, 5,6 tỷ năm 2026 tính đến thời điểm báo cáo [Estimate] (aggregator T3, chưa kiểm được phương pháp).

### Bảng gọi vốn (mảng lịch, lập kế hoạch)

| Công ty | Vòng | Số tiền | Định giá | Ngày | Nguồn | Ghi chú |
|---|---|---|---|---|---|---|
| Motion | Series B/C/C2 | 60 triệu USD (C: 38 triệu, đăng ký vượt 5 lần) | 550 triệu USD | 09/2025 | Motion blog, SiliconANGLE (T2) | Tổng gọi 75 triệu (Motion) và 65 triệu (Dealroom): **mâu thuẫn**. Chuyển hướng sang SMB |
| Toki (Orion Arm) | Series A | 11 triệu USD | 100 triệu USD | 25/06/2025 | Webrazzi, App Store (T2–T3) | 3 triệu người đăng ký (01/2026), ARR khoảng 1,3 triệu USD, 12 người [Estimate] |
| Blockit AI | Seed | 5 triệu USD | n/a | 2025–2026 | Entrepreneur India (T2) | Pat Grady (Sequoia) dẫn vòng |
| Akiflow | Tổng | 1,9 triệu USD | n/a | n/a | Dealroom (T1–T2) | Gần như tự thân (bootstrap) |
| Sunsama | Seed (YC) | 0,15 triệu USD | n/a | 02/2019 **[CŨ]** | CB Insights (T2) | Có lãi từ 2022; run-rate khoảng 1,1 triệu USD (2023) **[CŨ]**. KHOẢNG TRỐNG cho ARR 2025–2026 |
| Amie | Seed | 7 triệu USD (tổng 8,3 triệu) | n/a | 07/2022 **[CŨ]** | CB Insights (T2) | Không thấy vòng mới từ 2022 |
| Reclaim.ai | Tổng | 13 triệu USD | n/a | n/a | Dealroom | Đã bị thâu tóm (xem dưới) |

### Thâu tóm và đóng cửa

| Sự kiện | Ngày | Chi tiết | Nguồn |
|---|---|---|---|
| Notion mua Cron → Notion Calendar | 06/2022 **[CŨ]**, ra mắt 01/2024 | Lịch thành tính năng trong bộ công cụ lớn | Wikipedia (T2–T3) |
| Dropbox mua Reclaim.ai | 20/08/2024 **[CŨ]** | Không công bố giá; cả 22 người sang Dropbox; Reclaim vẫn hoạt động | TechCrunch, GeekWire (T2) |
| Rise Calendar đóng cửa | Báo 27/01/2025, đóng 31/03/2025 **[CŨ]** | Sau hơn 4 năm, không đạt doanh thu bền vững, không gọi thêm được vốn | AlternativeTo, Product Hunt (T2–T3) |
| Clockwise đóng cửa, Salesforce tuyển cả đội (acquihire) | Báo 19–20/03/2026, đóng 27/03/2026 | Đội vào Agentforce. Salesforce nói **không mua** công ty hay công nghệ (một số nguồn T3 ghi sai là "mua"). CEO giới thiệu người dùng sang Reclaim | The Register, TechRadar, The Stack (T2), Reclaim blog (T3) |
| Notion khai tử Notion Mail | Báo 25–26/06/2026, đóng 22/09/2026 | "Hơn một nửa người dùng Notion Mail không mở hộp thư mà giao việc email cho agent" | 9to5Mac, AlternativeTo, Engadget (T2) |

### Xu hướng
1. **Vốn tăng tốc nhưng dồn về agent đa năng và các công ty lớn** [Data]. Mảng lịch chuyên biệt gần như không có vòng lớn mới năm 2026, ngoại trừ Motion (đã bỏ người dùng cá nhân để sang SMB) [Data/Opinion].
2. **Hợp nhất qua acquihire**: Reclaim (Dropbox), Clockwise (Salesforce), Cron (Notion). Người mua lấy đội ngũ và năng lực AI lập lịch để nhét vào nền tảng [Data].
3. **App lịch gọi vốn mạo hiểm (VC) dễ chết**: Rise và Clockwise đóng; Amie im ắng từ 2022 [Data]. Trong khi đó các app **tự thân, có lãi** (Sunsama, Akiflow, Obsidian) vẫn sống [Data/Estimate].
4. **Tín hiệu "agent thay giao diện"**: Notion đóng một app riêng vì agent đã làm thay [Data].

### Tín hiệu cho Snow Rise
- [Opinion] Mô hình side project, không gọi vốn, chi phí biên gần 0 hợp với thực tế: ở mảng này, người sống sót là các app nhỏ, có lãi và có cộng đồng trung thành, không phải các app đốt vốn.
- [Opinion] Không nên cạnh tranh ở mảng "AI tự xếp lịch". Đó là sân của Motion và Reclaim (có Dropbox chống lưng), và là thứ big tech đang làm miễn phí.
- [Opinion] Bài học từ Notion Mail: nếu giá trị của app chỉ là giao diện cho dữ liệu, agent sẽ ăn mất nó. Snow Rise cần một giá trị **agent không làm thay được**: cảm giác bình tĩnh, nghi thức, không mặc cảm, tầm nhìn tuần.

---

## Chuyển dịch hành vi

### Kiệt sức và cảm giác ngày làm việc không có điểm dừng
- **Gallup State of the Global Workplace 2026** (04/2026, dữ liệu năm 2025, khoảng 264.000 người, hơn 160 quốc gia) [Data, T1]:
  - Mức gắn kết toàn cầu 20% (đỉnh 23% năm 2022), giảm hai năm liền lần đầu tiên.
  - Chỉ 34% "thriving" (sống tốt); 40% căng thẳng nhiều trong ngày hôm trước; 22% cô đơn hằng ngày.
  - Mức gắn kết của quản lý giảm 9 điểm kể từ 2022.
  - Đông Nam Á: gắn kết 25%, căng thẳng hằng ngày 25% (thấp nhất các vùng). Không có số riêng cho Việt Nam (KHOẢNG TRỐNG).
  - Gallup ước tính gắn kết thấp làm mất khoảng 10 nghìn tỷ USD năng suất, tương đương 9% GDP toàn cầu [Estimate] (Korea Herald dẫn Gallup, T2).
- **Microsoft "Infinite Workday"** (17/06/2025 **[SÁT NGƯỠNG]**, dữ liệu tín hiệu Microsoft 365) [Data, T1]:
  - Bị ngắt quãng mỗi 2 phút, khoảng 275 lần mỗi ngày.
  - 48% thấy công việc "hỗn loạn và vụn vặt".
  - Họp sau 20h tăng 16%; hơn 50 tin nhắn ngoài giờ mỗi ngày; khoảng 20% check email sáng cuối tuần.
  - 1/3 nói nhịp làm việc khiến họ "không thể theo kịp".
- **Microsoft Work Trend Index 2025** (23/04/2025 **[CŨ]**, 31.000 người, 31 nước): 80% người lao động thiếu thời gian hoặc năng lượng; chat ngoài giờ tăng 15% [Data, T1].
- **Work Trend Index 2026** (05/2026, 20.000 người dùng AI, 10 thị trường): 49% dùng AI cho việc tư duy; 2/3 nói AI cho họ thêm thời gian làm việc giá trị cao [Data, T1]. Tức là AI giúp làm nhiều hơn, nhưng không có bằng chứng AI làm giảm kiệt sức.

### Calm productivity, slow productivity, chống văn hoá cày cuốc
- Sách *Slow Productivity* của Cal Newport ra 03/2024 **[CŨ]** và trở thành từ khoá phổ biến; IBM có trang định nghĩa riêng [Data] (T2).
- Lượng tìm kiếm "slow living" tăng hơn 250% toàn cầu năm 2024 [Data **[CŨ]**, T3, chưa kiểm gốc].
- Báo chí 2025–2026 (YourStory 11/2025, The National 08/2025, Fortune 12/2024) mô tả Gen Z chọn "slow living" và từ chối văn hoá cày cuốc [Opinion, T2].
- Sunsama tự định vị là trung tâm của "năng suất thời digital wellness" [Data, tự mô tả].
- KHOẢNG TRỐNG DỮ LIỆU: không có số liệu định lượng về quy mô thị trường hay lượt tải của nhóm app "calm productivity".

### Mệt mỏi với thuê bao
- Hơn một nửa người Mỹ định cắt bớt thuê bao trong 2026 [Data] (khảo sát NerdWallet, WABI 07/04/2026, T2).
- 41% người dùng trực tuyến ở Mỹ thấy hủy thuê bao quá khó [Data] (Forrester 2025, T1).
- 38% sẽ hủy nếu tăng giá [Data] (Motley Fool, T2). Số hộ gia đình trung bình có 2,8 thuê bao so với 4,1 năm 2024 [Data, T3, nguồn gốc không rõ, độ tin thấp].
- **RevenueCat State of Subscription Apps 2026** (03/2026, hơn 115.000 app, dữ liệu **mobile**) [Data, T1–T2]:
  - Năng suất là một trong những nhóm khó nhất.
  - Doanh thu trên mỗi lượt cài ở ngày 14 (D14 RPI) là 0,31 USD; ở ngày 60 là 0,50 USD; giá trị năm đầu trên mỗi người trả tiền là 24,95 USD (trung vị).
  - Theo bài tóm tắt (chưa kiểm hết trên trang gốc): khoảng 44% lượt hủy do giá; tỷ lệ gia hạn năm đầu chỉ khoảng 23%; tỷ lệ quay lại hằng tháng cao (36,1%).
- Có tín hiệu quay lại mua một lần: ví dụ plugin Obsidian trả phí "không server, không thuê bao, cấp phép offline" [Opinion, T3]. KHOẢNG TRỐNG: không có số liệu định lượng về xu hướng mua một lần.

### Lo ngại quyền riêng tư khi dùng AI
- **Pew** (06/2025 **[SÁT NGƯỠNG]**, 5.023 người lớn ở Mỹ, T1) [Data]:
  - 50% lo nhiều hơn hào hứng về AI (năm 2021 là 37%).
  - 57% đánh giá rủi ro xã hội của AI là cao.
  - Khoảng 60% muốn kiểm soát nhiều hơn cách AI được dùng trong đời mình.
  - Nhưng gần 3/4 sẵn lòng để AI giúp việc thường ngày.
- 71% người Mỹ nghĩ AI làm thông tin cá nhân kém an toàn hơn [Data, nguồn tóm tắt nói là khảo sát Pew 02/2026; **chưa kiểm trực tiếp**].
- Gartner (06/2025 **[SÁT NGƯỠNG]**): hơn 40% dự án agentic AI sẽ bị hủy vào cuối 2027 vì chi phí, giá trị không rõ, kiểm soát rủi ro kém; nhiều vendor chỉ "agent washing" (dán nhãn agent cho tính năng cũ) [Data, T1].

### Ảnh hưởng tới nhu cầu
- [Opinion] Nhu cầu về "làm ít hơn, có chủ đích, không mặc cảm" là thật và có dữ liệu đỡ lưng (căng thẳng 40%, chỉ 34% sống tốt, ngắt quãng mỗi 2 phút). Đây là nền cho định vị calm productivity.
- [Opinion] Mâu thuẫn quan trọng: người dùng **muốn AI giúp** (3/4) nhưng **không muốn mất quyền kiểm soát và dữ liệu** (60% muốn kiểm soát hơn, 50% lo hơn hào hứng). Một agent chạy trên máy, có duyệt, dữ liệu không rời máy đáp đúng mâu thuẫn này.
- [Opinion] Mệt mỏi thuê bao và độ nhạy giá cao ở nhóm năng suất (khoảng 44% hủy vì giá) ủng hộ giá Pro thấp, hoặc thêm lựa chọn mua một lần hay trọn đời.

---

## Dự đoán của chuyên gia

| # | Dự đoán | Nguồn | Ngày | Độ uy tín |
|---|---|---|---|---|
| 1 | 40% ứng dụng doanh nghiệp có agent theo nhiệm vụ vào cuối 2026 (dưới 5% năm 2025) | Gartner | 26/08/2025 | Cao (T1), nhưng nói về doanh nghiệp |
| 2 | Hơn 40% dự án agentic AI bị hủy vào cuối 2027; chỉ khoảng 130 vendor có agent thật | Gartner | 25/06/2025 **[SÁT NGƯỠNG]** | Cao (T1), quan điểm **ngược dòng** |
| 3 | Đến 2028, 1/3 trải nghiệm người dùng chuyển từ app native sang giao diện agent ("agentic front end") | Gartner (theo tóm tắt; chưa xác định chính xác thông cáo) | 2025 | Trung bình, cần kiểm |
| 4 | Lớp ứng dụng **sẽ không** bị mô hình nuốt; app "dày" (điều phối nhiều mô hình, thanh trượt mức tự chủ, context engineering, dữ liệu độc quyền) sẽ thắng | a16z, Anish Acharya, "Notes on AI Apps in 2026" | 08/01/2026 | Cao về ảnh hưởng (T2); có lợi ích đầu tư vào app |
| 5 | "Gói năng suất" (email, docs, sheets, slides) tan rã vì giao diện và đơn vị công việc thay đổi; chuyển từ app giúp người làm sang agent làm cùng người | Sapphire Ventures | 03/02/2026 | Cao (T2), nói về doanh nghiệp |
| 6 | ChatGPT muốn thành "super app" quản lý việc cả đời sống lẫn công việc; ChatGPT Work kết nối lịch | OpenAI qua Digital Trends, eMarketer | 2025–2026 | T2, là ý định của nhà cung cấp |
| 7 | Công việc dịch về "thiết kế công việc" quanh agent; truy cập AI thành mặc định | Microsoft WTI 2026 | 05/2026 | T1, có lợi ích thương mại |
| 8 | Agent thay giao diện chuyên biệt (bằng chứng thực tế: Notion Mail đóng vì hơn 50% người dùng giao cho agent) | Notion | 06/2026 | Cao, là dữ kiện chứ không phải dự đoán |

### Quan điểm đồng thuận [Opinion, tổng hợp]
Agent đa năng (ChatGPT, Gemini, Claude, Siri) sẽ đảm nhận phần **thực thi** của việc lập lịch: tạo sự kiện, nhắc việc, tóm tắt buổi sáng, việc lặp lại. Các tính năng này đã ra mắt và phần lớn miễn phí (Gemini Tasks, ChatGPT scheduled tasks). App lịch chuyên biệt chỉ có giá trị "xếp lịch tự động" sẽ bị thương mại hoá thành hàng phổ thông. Clockwise đóng cửa và Notion Mail khai tử là bằng chứng sớm.

### Quan điểm ngược dòng [Opinion, tổng hợp]
- a16z: lớp app sống được nhờ chuyên môn hoá sâu, dữ liệu độc quyền và UI theo miền. Startup lập trình đã kiếm hơn 1 tỷ USD doanh thu mới năm 2025 dù các phòng lab mô hình tập trung vào đúng mảng đó.
- Gartner: phần lớn dự án agent thất bại; người dùng cần quyền kiểm soát và giá trị rõ ràng.
- Sunsama và Morgen chọn hướng "con người duyệt", "nghi thức": lập kế hoạch là **hành vi phản tư** chứ không chỉ là bài toán tối ưu, và agent không thay được cảm giác chủ động của người dùng.
- Agent đa năng thiếu một **mô hình dữ liệu bền** cho việc, thói quen, tuần. Chúng cần một "hệ thống ghi nhận" (system of record) bên ngoài qua MCP, vị trí mà Snow Rise đang nhắm tới.

---

## Đánh giá thời điểm

**Kết luận: thời điểm tốt có điều kiện. Cửa sổ khoảng 12–24 tháng, đúng xu hướng về kiến trúc nhưng rủi ro cao về phân phối.** [Opinion]

### Vì sao đây là lúc tốt
1. **MCP vừa thành chuẩn** (97 triệu lượt tải SDK mỗi tháng, OpenAI, Google, Microsoft đều hỗ trợ) [Data]. Một app làm "hệ thống ghi nhận" cho agent của người dùng giờ mới khả thi; hai năm trước chưa có.
2. **Người trả tiền cho Claude tăng khoảng 75% trong nửa đầu 2026** [Data], nên tệp BYO đang lớn nhanh.
3. **Nhu cầu calm và chống kiệt sức có dữ liệu cứng** (Gallup: 40% căng thẳng, 34% sống tốt; Microsoft: ngắt quãng mỗi 2 phút) [Data].
4. **Lo ngại quyền riêng tư với AI cao** (Pew: 50% lo hơn hào hứng, khoảng 60% muốn kiểm soát) [Data] trong khi local-first đang chín về công nghệ.
5. **Đối thủ VC rút khỏi người dùng cá nhân**: Clockwise đóng, Motion sang SMB, Rise đóng [Data]. Phân khúc cá nhân, calm còn chỗ cho app nhỏ, chi phí thấp.
6. **Chi phí biên gần 0** nhờ BYO, phù hợp với độ nhạy giá cao của nhóm năng suất và mệt mỏi thuê bao [Data/Opinion].

### Điều làm thời điểm tệ hơn
1. **Big tech làm miễn phí phần thực thi**: Gemini Tasks, ChatGPT scheduled tasks, Siri agent (09/2026) [Data]. Nếu Snow Rise chỉ là "nơi agent ghi việc", lợi thế sẽ mất.
2. **Sunsama đã có MCP chính chủ** (hết beta 08/2026) [Data]; định vị "Sunsama + agent" không còn trống.
3. **Rào cản kỹ thuật**: Claude Code + MCP local + chỉ Windows + không đồng bộ di động nên tệp khả dụng hẹp [Opinion].
4. **Bài học Notion Mail**: app bị agent "ăn" khi giá trị nằm ở giao diện thao tác [Data].
5. **Lặp lại "agent washing"**: người dùng đã hoài nghi các lời hứa về agent (Gartner) [Data].

### Điều làm thời điểm tốt hơn
- Có một lối cài đặt agent dễ như connector directory (một chạm, không dòng lệnh) [Opinion].
- Định vị giá trị agent **không** thay được: nghi thức lập kế hoạch tuần, không mặc cảm, trí nhớ thói quen dài hạn nằm trên máy, quyền riêng tư [Opinion].
- Hỗ trợ cả agent khác ngoài Claude Code (Claude Desktop, ChatGPT qua MCP) để mở rộng tệp BYO [Opinion].
- Thêm lựa chọn mua một lần hoặc trọn đời cho Pro để khớp với tâm lý mệt mỏi thuê bao [Opinion].

---

## Khoảng trống dữ liệu

1. ARR và số người dùng hiện tại của Sunsama (số mới nhất là 2023), Akiflow, Morgen, Amie.
2. Số người dùng Claude Code **không phải dev**, cũng như tỷ lệ người dùng app năng suất có gói AI trả phí. Đây là cỡ thị trường thật cho mô hình BYO.
3. Thị phần runtime của app desktop **trên Windows** (số Desktop Insights chỉ cho Mac).
4. Số liệu định lượng về thị trường "calm productivity" và xu hướng mua một lần so với thuê bao.
5. Dữ liệu Việt Nam riêng: Gallup chỉ có tổng Đông Nam Á; không có khảo sát về lập kế hoạch, kiệt sức hay quyền riêng tư AI của người Việt.
6. Nguồn gốc chính xác của dự báo Gartner "1/3 trải nghiệm chuyển sang agentic front end vào 2028" và số Pew 71% (02/2026).
7. Số liệu MCP (97 triệu, 10.000 server) chủ yếu qua aggregator T3; chưa đọc trực tiếp thông báo gốc của Anthropic.
8. Số liệu Obsidian (MAU, ARR, định giá) đều là ước tính T3.
9. Tình trạng hiện tại của Amie (không thấy tin gọi vốn hay đóng cửa từ 2022).

---

## Cờ cảnh báo

- **Mâu thuẫn nguồn:** tổng vốn của Motion là 75 triệu USD (Motion) hay 65 triệu USD (Dealroom). Clockwise được một số nguồn T3 ghi là "bị Salesforce mua", nhưng Salesforce nói chỉ tuyển đội ngũ. Doanh thu năm của Anthropic lệch nhau rất xa giữa các nguồn T3 nên không dùng.
- **Dữ liệu cũ:** thâu tóm Reclaim (2024), Rise đóng cửa (2025), vòng seed của Amie (2022), ARR 2023 của Sunsama, WTI 2025 đều cũ hơn 18 tháng. Pew 06/2025, Gartner 06/2025 và Infinite Workday 06/2025 sát ngưỡng.
- **Phạm vi dữ liệu lệch:** phần lớn số liệu hành vi là của Mỹ hoặc toàn cầu, không có dữ liệu Việt Nam. RevenueCat là dữ liệu app di động, không phải app desktop. Desktop Insights chỉ đo app Mac.
- **Chưa kiểm trực tiếp:** Pew 71% (02/2026), Gartner "1/3 trải nghiệm chuyển sang agent vào 2028", RevenueCat 44% hủy vì giá và 23% gia hạn năm đầu, số liệu MCP 97 triệu lượt tải.
- **Thiên lệch nguồn:** bài so sánh của Morgen về Akiflow và Sunsama do đối thủ tự viết. a16z, Sapphire và Microsoft có lợi ích thương mại trong các dự đoán của mình.

---

## Nguồn

| # | URL | Tier | Ngày |
|---|---|---|---|
| 1 | https://help.sunsama.com/docs/integrations/mcp | T2 | 2026 |
| 2 | https://roadmap.sunsama.com/changelog | T2 | 2026 |
| 3 | https://www.usecarly.com/blog/claude-sunsama-integration/ | T3 | 2026 |
| 4 | https://www.morgen.so/blog-posts/akiflow-review | T3 | 2026 |
| 5 | https://akiflow.featurebase.app/en/changelog/aki-in-app-sparkles-your-personal-ai-executive-assistant-beta | T2 | 06/03/2025 [CŨ] |
| 6 | https://techcrunch.com/2024/08/22/dropbox-acquires-index-ventures-backed-ai-scheduling-tool-reclaim-ai | T2 | 22/08/2024 [CŨ] |
| 7 | https://www.geekwire.com/2024/dropbox-acquires-reclaim-a-calendar-app-that-uses-ai-scheduling-to-boost-productivity/ | T2 | 08/2024 [CŨ] |
| 8 | https://usemotion.com/blog/motion-raises-60m-to-build-the-agentic-work-suite-for-businesses | T2 | 09/2025 |
| 9 | https://siliconangle.com/2025/09/08/motion-lands-38m-funding-expand-agentic-ai-suite-smbs/ | T2 | 08/09/2025 |
| 10 | https://dealroom.co/charts/personal-ai-agent-startups | T1–T2 | 30/09/2026 |
| 11 | https://reclaim.ai/blog/clockwise-shutdown-news | T3 | 19/03/2026 |
| 12 | https://theregister.com/2026/03/20/salesforce_clockwise_team | T2 | 20/03/2026 |
| 13 | https://www.techradar.com/pro/salesforce-recuits-team-behind-calendar-app-clockwise-into-agentforce | T2 | 03/2026 |
| 14 | https://www.thestack.technology/clockwises-team-joins-salesforce-sunsetting-platform-as-they-go/ | T2 | 03/2026 |
| 15 | https://alternativeto.net/news/2025/1/rise-calendar-is-shutting-down-users-are-urged-to-export-their-data-by-march-31-2025 | T2–T3 | 01/2025 [CŨ] |
| 16 | https://www.cbinsights.com/company/amie-2/financials | T2 | 2022 [CŨ] |
| 17 | https://www.cbinsights.com/company/sunsama/financials | T2 | 2019 [CŨ] |
| 18 | https://webrazzi.com/2026/04/21/takvim-ve-hatirlatma-sureclerini-otomatiklestiren-yapay-zeka-asistani-toki/ | T2–T3 | 21/04/2026 |
| 19 | https://india.entrepreneur.com/news-and-trends/blockit-ai-raises-usd-5-mn-in-seed-funding-led-by-sequoias/502208 | T2 | 2025–2026 |
| 20 | https://alternativeto.net/news/2026/6/just-over-a-year-after-launch-notion-is-killing-notion-mail-as-it-shifts-to-ai-agents/ | T2–T3 | 26/06/2026 |
| 21 | https://9to5mac.com/2026/06/25/notion-shutting-down-its-ai-powered-email-client-including-mac-and-ios-apps/ | T2 | 25/06/2026 |
| 22 | https://en.wikipedia.org/wiki/Notion_(productivity_software) | T3 | truy cập 12/2026 |
| 23 | https://dev.to/gentic_news/mcp-hits-10k-servers-97m-monthly-sdk-downloads-by-may-2026-1jbk | T3 | 05/2026 |
| 24 | https://nordicapis.com/10-interesting-mcp-statistics/ | T3 | 2026 |
| 25 | https://claude.com/blog/interactive-tools-in-claude | T2 | 2026 |
| 26 | https://claude.com/blog/connectors-for-everyday-life | T2 | 2026 |
| 27 | https://techcrunch.com/2026/03/28/anthropics-claude-popularity-with-paying-consumers-is-skyrocketing/ | T2 | 28/03/2026 |
| 28 | https://techcrunch.com/2026/06/25/anthropics-claude-is-winning-over-paid-consumers-a-market-owned-by-chatgpt/ | T2 | 25/06/2026 |
| 29 | https://simonwillison.net/2026/Feb/12/anthropic/ | T2–T3 | 12/02/2026 |
| 30 | https://inkandswitch.com/local-first/ | T1 | 2019 [CŨ] |
| 31 | https://inkandswitch.com/essay/local-first/ | T1 | 2025–2026 |
| 32 | https://fosdem.org/2026/events/attachments/TDGH7X-local-first/slides/267225/devroom-i_zjzxpyu.pdf | T2 | 02/2026 |
| 33 | https://smashingmagazine.com/2026/05/architecture-local-first-web-development/ | T2 | 05/2026 |
| 34 | https://fueler.io/blog/obsidian-usage-revenue-valuation-growth-statistics | T3 | 2026 |
| 35 | https://www.taskade.com/blog/obsidian-history | T3 | 2026 |
| 36 | https://www.36kr.com/p/3755031628005892 | T3 | 2026 |
| 37 | https://desktopinsights.com/blog/state-of-desktop-app-runtimes-2026 | T2–T3 | 08/06/2026 |
| 38 | https://support.google.com/gemini/answer/17094507 | T2 | 2026 |
| 39 | https://blog.google/products-and-platforms/products/gemini/scheduled-actions-gemini-app/ | T2 | 06/2025 [SÁT NGƯỠNG] |
| 40 | https://techcrunch.com/2025/10/14/googles-gemini-can-now-help-you-schedule-google-calendar-meetings | T2 | 14/10/2025 |
| 41 | https://openai.com/index/introducing-chatgpt-pulse/ | T2 | 25/09/2025 |
| 42 | https://9to5mac.com/2026/06/17/openai-launches-scheduled-tasks-in-chatgpt-details-here/ | T2 | 17/06/2026 |
| 43 | https://www.gallup.com/workplace/697904/state-of-the-global-workplace-2026.aspx | T1 | 04/2026 |
| 44 | https://www.gallup.com/file/workplace/712607/SOGW_Global-Press-Release-2026-04.pdf | T1 | 04/2026 |
| 45 | https://www.koreaherald.com/article/10712646 | T2 | 2026 |
| 46 | https://microsoft.com/en-us/worklab/work-trend-index/breaking-down-infinite-workday | T1 | 17/06/2025 [SÁT NGƯỠNG] |
| 47 | https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born | T1 | 23/04/2025 [CŨ] |
| 48 | https://microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization | T1 | 05/2026 |
| 49 | https://www.unleash.ai/artificial-intelligence/analysis/ai-access-is-no-longer-the-advantage-work-design-is-according-to-microsoft-s-2026-work-trends-index | T2 | 11/05/2026 |
| 50 | https://www.ibm.com/think/topics/slow-productivity | T2 | n/a |
| 51 | https://yourstory.com/2025/11/slow-productivity-ends-hustle-culture | T2–T3 | 11/2025 |
| 52 | https://www.thenationalnews.com/lifestyle/2025/08/13/is-hustle-culture-dead-how-gen-z-is-embracing-slow-living | T2 | 13/08/2025 |
| 53 | https://fortune.com/2024/12/26/what-is-slow-living-trend-tiny-living-unstructured-play-hustle-culture/ | T2 | 26/12/2024 [CŨ] |
| 54 | https://www.wabi.tv/2026/04/07/more-than-half-americans-plan-cut-subscriptions-2026-survey-finds/ | T2 | 07/04/2026 |
| 55 | https://www.forrester.com/report/the-state-of-us-consumers-and-their-subscriptions-2025/RES184869 | T1 | 2025 |
| 56 | https://fool.com/the-ascent/personal-finance/articles/38-of-consumers-will-cancel-subscriptions-if-prices-rise-should-you/ | T2 | n/a |
| 57 | https://www.revenuecat.com/state-of-subscription-apps-2026-productivity | T1–T2 | 03/2026 |
| 58 | https://9to5mac.com/2026/03/04/new-report-looks-into-the-sustainability-of-the-subscription-app-market-for-2026/ | T2 | 04/03/2026 |
| 59 | https://www.pewresearch.org/internet/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/ | T1 | 17/09/2025 (khảo sát 06/2025) [SÁT NGƯỠNG] |
| 60 | https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025 | T1 | 26/08/2025 |
| 61 | https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027 | T1 | 25/06/2025 [SÁT NGƯỠNG] |
| 62 | https://gartner.com/en/newsroom/press-releases/2025-10-21-gartner-unveils-top-predictions-for-it-organizations-and-users-in-2026-and-beyond | T1 | 21/10/2025 |
| 63 | https://a16z.com/notes-on-ai-apps-in-2026/ | T2 | 08/01/2026 |
| 64 | https://sapphireventures.com/blog/ai-and-the-end-of-the-productivity-bundle/ | T2 | 03/02/2026 |
| 65 | https://digitaltrends.com/computing/openai-wants-chatgpt-to-become-a-super-app-for-work-life-and-everything-in-between | T2 | 2025–2026 |
| 66 | https://www.cio.com/article/4146639/ai-is-coming-for-your-office-productivity-suite-too.html | T2 | 2026 |
