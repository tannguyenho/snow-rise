# Đối thủ trực tiếp
**Phase:** 3 · Market Research (Wave 2, B1)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (giá lấy thẳng từ trang chính thức hôm nay: cao; vốn, doanh thu, quy mô đội: phần lớn từ nguồn tier 2–3, nhiều số cũ hơn 18 tháng)
---

## Ghi chú phương pháp

- Hơn 30 lượt WebSearch/WebFetch chia bốn vòng: (1) trang giá chính thức, (2) hồ sơ vốn, đội, traction, (3) review và điểm yếu, (4) dò đối thủ mới nổi 2025–2026.
- Tier nguồn: **T1** = trang chính thức của công ty (giá, tài liệu, changelog, thông cáo); **T2** = báo chí công nghệ, nền tảng review (TechCrunch, BusinessWire, Capterra, G2, Product Hunt, GitHub); **T3** = blog so sánh của bên thứ ba, cơ sở dữ liệu ước tính (Latka, CB Insights, blog đối thủ).
- Nhãn: [Data] = số liệu có nguồn; [Estimate] = ước tính; [Assumption] = giả định chưa kiểm; [Opinion] = nhận định của người viết.
- ⚠ = dữ liệu cũ hơn 18 tháng (trước 06/2025).
- Không lập lại ma trận tính năng nền (đã có trong nghiên cứu 02/12/2026).
- **Thay đổi danh sách:** giữ 8 đối thủ được giao. Amie đã chuyển trọng tâm sang ghi chú cuộc họp AI nên mức đe doạ giảm. Thêm hai nhóm mới nổi đáng kể hơn Amie: **dayGLANCE** (Windows, local-first, MCP local có hoàn tác) và cụm **planner local-first có MCP chạy trong app** (Clearing, Kenotex) cùng **Context Board** (chạy trên Claude Code của người dùng). Ellie Planner ghi ngắn.

---

## Sunsama
- **Website:** sunsama.com
- **Thành lập:** khoảng 2017–2018, qua Y Combinator [Data, T2/T3] ⚠
- **Trụ sở:** San Francisco (Mỹ), đội làm từ xa [Assumption]
- **Quy mô đội:** 14 người (2023) [Data, T3 Latka] ⚠
- **Vốn:** con số mâu thuẫn: 150 nghìn USD (CB Insights), seed 2,4M hoặc "raising 3M" (Substack phỏng vấn) [Data, T3, mâu thuẫn] ⚠. Có YC. Vận hành như công ty nhỏ có lãi, không gọi vốn lớn [Estimate].
- **Giai đoạn:** trưởng thành, tăng trưởng chậm; doanh thu 1,1M USD năm 2023 [Data, T3 Latka] ⚠; Wave 1 ước 1,5–3M ARR [Estimate].

### Sản phẩm
- **Cốt lõi:** nghi thức lập kế hoạch ngày có hướng dẫn (guided daily planning) và tổng kết cuối ngày, kéo việc vào lịch để timebox.
- **5 tính năng chính:** daily planning ritual; timebox lên Google/Outlook Calendar; kéo việc từ Asana, ClickUp, Jira, Gmail, Notion; weekly objectives và channels; trợ lý AI "Sunny" (06/2026 thêm hiển thị quá trình suy nghĩ) [Data, T1 changelog].
- **Tech stack:** desktop là ứng dụng web đóng gói (Electron) [Assumption, phổ biến trong cộng đồng, chưa kiểm T1]; backend MongoDB [Data, T2 blog MongoDB] ⚠.
- **Nền tảng:** web, macOS, Windows, iOS, Android. Windows có app desktop nhưng không native; 04/2026 mới sửa lỗi tự cập nhật trên Windows [Data, T1 changelog].
- **Offline:** không; dữ liệu trên cloud, cần tài khoản [Data, T1].
- **AI/agent/MCP:** MCP server chính chủ, **hosted** tại `api.sunsama.com/mcp`, OAuth 2.1 PKCE, chạy với Claude, ChatGPT, Cursor, Claude Code, Codex, Gemini CLI, Raycast, Notion agent. Agent tạo, sửa, hoàn tất, dời việc và subtask; đọc, tạo, dời sự kiện lịch; timebox; bật tắt timer; quản lý weekly objectives và channels. Không đọc được Gmail, Jira. Hết beta 08–09/2026; thay đổi qua MCP kích hoạt automation và đồng bộ sang tool nối kèm. Hết trial thì AI không truy cập được dữ liệu [Data, T1 help.sunsama.com, roadmap].

### Giá (T1, 06/12/2026)
- **Pro:** 22 USD/tháng (trả tháng), 17 USD/tháng (trả năm, 204 USD/năm), tính theo đầu người; gồm AI, MCP, Zapier.
- **Enterprise:** liên hệ (SSO, SAML, SCIM, audit log).
- **Không có gói miễn phí.** Trial 14 ngày, không cần thẻ.
- **Mâu thuẫn:** blog bên thứ ba (Morgen, Saner) ghi 20/25 USD, "lần tăng giá đầu tiên sau năm năm" vào 2026 [Data, T3]. Trang chính thức hôm nay ghi 17/22 USD. Lấy số T1.

### Vị thế thị trường
- **Khách hàng mục tiêu:** knowledge worker cá nhân, chịu trả nhiều cho nghi thức lập kế hoạch có chủ đích.
- **Tagline nguyên văn (trang giá):** "Only pay if you love it." Định vị lâu năm: "calm, focused, and in control" / "daily planner for busy professionals" [Data T1 trang giá; câu định vị ⚠ theo trí nhớ, chưa kiểm hôm nay → Assumption].
- **Khác biệt tuyên bố:** nghi thức ngày có chủ đích, chống làm quá sức (cảnh báo khi lịch quá tải), không tự động xếp lịch.

### Tín hiệu traction
- Capterra 4,7/5 trên **27 review** (cập nhật 23/07/2026); G2 không đủ review để xếp hạng [Data, T2].
- Changelog cập nhật hàng tuần suốt 2026 [Data, T1] → đội vẫn ra tính năng đều.
- KHOẢNG TRỐNG DỮ LIỆU: số người dùng, số người trả tiền, tuyển dụng 2026.

### Điểm mạnh / Điểm yếu
- **Mạnh:** chuẩn mực của thể loại "calm planner"; MCP chính chủ đầy đủ nhất nhóm (có cả objectives, channels, timer); tích hợp rộng.
- **Yếu:** giá cao. Ý kiến người dùng Reddit (trích qua blog T3): "I love Sunsama, but I just can't justify the cost of it anymore… it's the most expensive subscription I have"; "I like Sunsama but do not think it is worth roughly $200/year". Không có bản miễn phí; không offline; Windows là công dân hạng hai; đắt nếu chủ yếu lập kế hoạch trên điện thoại [Data T3; Opinion người dùng].

### Mức đe doạ với Snow Rise: **Cao**
Gần nhất về triết lý (calm, channel, objectives, MCP đã có đủ channels và objectives). Người dùng nói tiếng Anh tìm "calm daily planner + Claude" sẽ thấy Sunsama trước. Nhưng Sunsama không local, không miễn phí, không tiếng Việt, không native Windows: đây là các khe Snow Rise chen vào được.

---

## Akiflow
- **Website:** akiflow.com
- **Thành lập:** 2019 [Data, T3] ⚠
- **Trụ sở:** Philadelphia (Mỹ) theo Latka; đội gốc Ý, phân tán 4 châu lục [Data, T3] ⚠
- **Quy mô đội:** khoảng 20 người [Data, T3] ⚠
- **Vốn:** tổng khoảng 2,3M USD; seed 1,8M USD tháng 05/2022 [Data, T3 Crunchbase/CB Insights] ⚠
- **Giai đoạn:** seed, tăng trưởng; ARR khoảng 1,8M USD (07/2025) theo Wave 1 [Data, T3]. Latka ghi doanh thu 2024 chỉ 200 nghìn USD: mâu thuẫn rõ, nghi Latka sai [Opinion].

### Sản phẩm
- **Cốt lõi:** hộp thư chung gom việc từ mọi nguồn rồi timebox nhanh bằng bàn phím.
- **5 tính năng chính:** universal inbox (10+ tích hợp); timeboxing trên lịch Google/Outlook; phím tắt và lệnh nhanh; trợ lý AI "Aki" (executive assistant); MCP Connector hosted.
- **Tech stack:** desktop Electron [Assumption].
- **Nền tảng:** macOS, Windows, web, iOS, Android. Windows không native.
- **Offline:** không [Assumption, cloud-based].
- **AI/agent/MCP:** Aki là trợ lý AI trong gói Pro; MCP Connector hosted có trong Pro (đọc, lọc lịch, tìm việc quá hạn, tạo việc, tạo và sửa sự kiện); AI Meeting Assistant là add-on trả thêm [Data, T1 trang giá]. Ra mắt Product Hunt 30/06/2026 với thông điệp "Manage tasks and calendars from Claude, ChatGPT or Cursor": 254 upvote, hạng 4 trong ngày [Data, T2].

### Giá (T1, 06/12/2026)
- **Pro:** 34 USD/tháng (trả tháng), 19 USD/tháng (trả năm, 228 USD/năm).
- **Không có gói miễn phí.** Trial 7 ngày, **cần thẻ**.
- Có cuộc gọi onboarding 1:1 miễn phí.

### Vị thế thị trường
- **Khách hàng mục tiêu:** power user, founder, người dùng nặng bàn phím, nhiều nguồn việc.
- **Tagline nguyên văn:** "Akiflow is designed for clarity. Built for speed." [Data, T1]
- **Khác biệt:** tốc độ thao tác, gom mọi nguồn việc về một chỗ.

### Tín hiệu traction
- Capterra 4,7/5 trên **106 review**, 90% sẵn lòng giới thiệu [Data, T2].
- Product Hunt: nhiều lần ra mắt (2.0, 3.0, Aki, MCP 06/2026) [Data, T2].
- KHOẢNG TRỐNG DỮ LIỆU: số người dùng, G2.

### Điểm mạnh / Điểm yếu
- **Mạnh:** nhanh, nhiều tích hợp, đã có cả AI trong app lẫn MCP.
- **Yếu (review Capterra):** giá cao ("a little high"); app di động yếu hoặc thiếu; xử lý danh sách lớn kém; không xuất dữ liệu; tích hợp thiếu hoặc nửa vời [Data T2, ý kiến người dùng]. Trial bắt buộc thẻ gây ma sát.

### Mức đe doạ với Snow Rise: **Trung bình**
Cùng nhóm "daily planner + MCP" nhưng hướng về tốc độ và power user, không về calm/không tội lỗi. Giá trả tháng 34 USD đẩy người dùng nhạy giá (như thị trường Việt Nam) ra xa.

---

## Morgen
- **Website:** morgen.so
- **Thành lập:** 2021 (spin-off ETH Zurich) [Data, T2/T3]
- **Trụ sở:** Zurich, Thuỵ Sĩ (Morgen AG) [Data, T1]
- **Quy mô đội:** 5 người lúc gọi pre-seed (2022) [Data, T2] ⚠; hiện tại: KHOẢNG TRỐNG DỮ LIỆU
- **Vốn:** pre-seed khoảng 1M USD (CHF 1M) tháng 07/2022, dẫn bởi VI Partners [Data, T2] ⚠; không thấy vòng mới năm 2025–2026.
- **Giai đoạn:** sau pre-seed, tăng trưởng hữu cơ.

### Sản phẩm
- **Cốt lõi:** lịch hợp nhất nhiều tài khoản và nhiều nguồn việc, có AI Planner gợi ý lịch ngày.
- **5 tính năng chính:** gom 6 nhà cung cấp lịch (Google, Outlook, iCloud, Fastmail, Zoho, CalDAV); gom việc từ 8 tool (Notion, Todoist, ClickUp, Linear, Google Tasks, MS To Do, Apple Reminders, Obsidian); AI Planner tạo lịch dạng "preview" cần người dùng duyệt; scheduling link thay Calendly; buffer và thời gian di chuyển tự động [Data, T1 morgen.so/for-ai].
- **Tech stack:** trang for-ai được tóm là "native, not Electron" [Data T1, qua tóm tắt]; nhưng cộng đồng biết Morgen desktop dùng Electron [Assumption]. **Mâu thuẫn, cần kiểm.**
- **Nền tảng:** macOS, **Windows**, **Linux**, iOS, iPadOS, Android, web; 6 ngôn ngữ (Anh, Đức, Tây Ban Nha, Pháp, Ý, Bồ Đào Nha Brazil). Không có tiếng Việt.
- **Offline:** KHOẢNG TRỐNG DỮ LIỆU (cần tài khoản, dữ liệu sync cloud [Assumption]).
- **AI/agent/MCP:** MCP server **beta, hosted** tại `mcp.morgen.so/mcp`, OAuth 2.0; Claude, ChatGPT, Cursor đọc và sửa sự kiện, việc, tag [Data, T1].

### Giá (T1, 06/12/2026)
- **Pro cá nhân:** 30 USD/tháng (trả tháng), 15 USD/tháng (trả năm).
- **Team:** 25 USD/người/tháng (trả tháng), 10 USD/người/tháng (trả năm), tối thiểu 2 người.
- **Không có gói miễn phí.** Trial 14 ngày không cần thẻ; hoàn tiền 30 ngày.

### Vị thế thị trường
- **Khách hàng mục tiêu:** chuyên gia nhiều lịch, nhiều tool, cần "một chỗ nhìn hết".
- **Tagline nguyên văn:** "AI daily planner" (trang for-ai); trang giá dùng lời chứng thực: "Instead of flipping between 10 different tabs, browsers and apps, I now open just one." [Data, T1]
- **Khác biệt tuyên bố:** AI đề xuất, người dùng duyệt (không tự xếp lịch như Motion); nằm trên tool có sẵn chứ không thay thế; client Linux duy nhất trong nhóm AI planner.

### Tín hiệu traction
- "248.000+ professionals" [Data, T1 tự công bố].
- G2 4,8/5 trên 25–26 review; Capterra 5,0 trên 1 review [Data, T2].
- Viết rất nhiều blog SEO so sánh đối thủ (Sunsama alternatives, Sunsama pricing) [Data, T1] → chiến lược tăng trưởng bằng nội dung.

### Điểm mạnh / Điểm yếu
- **Mạnh:** đa nền tảng thật (cả Windows, Linux), tích hợp lịch rộng nhất, triết lý "AI đề xuất, người duyệt" gần Snow Rise.
- **Yếu:** giá trả tháng 30 USD cao; đội nhỏ, vốn ít; review ít; không local [Opinion]. KHOẢNG TRỐNG DỮ LIỆU về phàn nàn cụ thể trên Reddit.

### Mức đe doạ với Snow Rise: **Trung bình**
Có Windows, có MCP, có AI planner kiểu "người duyệt". Nhưng nghiêng về lịch hợp nhất cho người nhiều tài khoản, không có cảm xúc calm/không tội lỗi, không local, không tiếng Việt.

---

## Motion
- **Website:** usemotion.com
- **Thành lập:** khoảng 2019, Y Combinator [Data, T2]
- **Trụ sở:** San Francisco [Data, T2]
- **Quy mô đội:** khoảng 40 người (09/2025) [Data, T2/T3]
- **Vốn:** tổng khoảng 75M USD; vòng gần nhất 60M USD (Series B, C, C2) công bố 05/09/2025 ở định giá 550M USD; Series C 38M dẫn bởi Scale Venture Partners; HOF Capital, 468 Capital, SignalFire tham gia [Data, T1/T2 BusinessWire, TechCrunch].
- **Giai đoạn:** growth, đã chuyển sang B2B SMB ("Agentic Work Suite for Businesses"). Hơn 100.000 khách hàng; ARR tăng gấp ba mỗi năm; "AI Employees" từ 0 lên 8 chữ số ARR trong khoảng 3–4 tháng [Data, T2]. Wave 1: khoảng 50M ARR.

### Sản phẩm
- **Cốt lõi:** AI tự động xếp lịch và xếp lại việc; nay mở rộng thành bộ công cụ làm việc có "AI Employees" (agent làm việc thay nhân viên).
- **5 tính năng chính:** auto-scheduling; dự án và task; docs, wiki, notes; AI Chat và Writer; AI Employees (agent theo vai trò) [Data, T1].
- **Nền tảng:** web, macOS, Windows, iOS, Android; desktop là web đóng gói [Assumption]. Không offline.
- **AI/agent/MCP:** agent nội bộ chạy bằng credit (7.500 credit/người/tháng ở Pro AI); KHOẢNG TRỐNG DỮ LIỆU về MCP server chính chủ.

### Giá (T1, 06/12/2026)
- **Pro AI:** 19 USD/người/tháng (trả tháng), 12,73 USD/người/tháng (trả năm); 7.500 credit/người/tháng.
- **Business AI:** 29 USD/người/tháng (trả tháng), 19,43 USD/người/tháng (trả năm); 15.000 credit; capacity planning, Gantt, time tracking.
- Credit mua thêm: 25 xu/100 credit (Pro), 19 xu/100 credit (Business).
- **Không có gói miễn phí**; có trial.
- **Mâu thuẫn lớn:** blog T3 (Saner, 2026) vẫn ghi gói cá nhân 49 USD/tháng, 29 USD/tháng trả năm, trial 7 ngày tự gia hạn. Trang chính thức hôm nay đã đổi sang mô hình "giá ghế + credit AI". Lấy số T1; giá hiệu dụng thực tế có thể cao hơn nếu dùng nhiều credit [Estimate].

### Vị thế thị trường
- **Khách hàng mục tiêu:** SMB và team nhỏ; cá nhân là thứ yếu.
- **Tagline nguyên văn:** "Finish 137% more work. Start using AI to 10x your Productivity in Every Aspect of Work" [Data, T1].
- **Khác biệt:** AI làm thay, tự động hoá tối đa.

### Tín hiệu traction
- G2 4,1/5 trên **157 review** (09/2026) [Data, T2].
- Trustpilot: nhiều phàn nàn về "dark pattern" (nút "Try for free" nhưng bị trừ tiền ngay), khó huỷ, bị trừ tiền hai lần [Data, T2 Trustpilot qua tìm kiếm; KHOẢNG TRỐNG DỮ LIỆU về điểm số cụ thể].

### Điểm mạnh / Điểm yếu
- **Mạnh:** vốn và đội lớn nhất nhóm; auto-scheduling mạnh; tốc độ ra tính năng AI.
- **Yếu:** giá tăng nhiều lần; cảm giác "máy xếp lịch thay tôi", gây áp lực, ngược với calm; phàn nàn về thanh toán; ngày càng bỏ người dùng cá nhân [Data T2; Opinion].

### Mức đe doạ với Snow Rise: **Thấp**
Đã chạy sang B2B, triết lý ngược (tự động hoá, năng suất tối đa). Motion còn giúp Snow Rise định vị: "Motion xếp lịch thay bạn; Snow Rise giúp bạn tự chọn việc, không tội lỗi".

---

## Amie
- **Website:** amie.so
- **Thành lập:** đầu 2020 [Data, T2 TechCrunch] ⚠
- **Trụ sở:** Berlin, Đức [Data, T2]
- **Quy mô đội:** khoảng 14 người (02/2025) [Data, T3] ⚠
- **Vốn:** tổng khoảng 8,3M USD qua hai vòng seed; vòng gần nhất 7M USD (07/2022); Creandum đầu tư từ đầu [Data, T2] ⚠. Không có Series A.
- **Giai đoạn:** seed, **đã pivot** trong 2025 sang AI ghi chú cuộc họp không cần bot [Data, T3 usecarly; T1 changelog #132, 03/09/2026 nói về ghi âm hệ thống].

### Sản phẩm
- **Cốt lõi hiện tại:** AI meeting notetaker (ghi âm không cần bot vào phòng họp), kèm lịch và to-do.
- **5 tính năng chính:** ghi chú cuộc họp AI không bot; chat với ghi chú; AI Scheduling; lịch Google/Apple và to-do; timer Pomodoro, lịch trên thanh menu [Data, T1 trang giá].
- **Nền tảng:** macOS, iOS, web; Windows bị mô tả mâu thuẫn: một số nguồn nói có app Windows "mới và chưa chín", nguồn khác nói "Mac- và iOS-centric, không có Windows" [Data T3, mâu thuẫn].
- **Offline:** không. **MCP:** KHOẢNG TRỐNG DỮ LIỆU.

### Giá
- Trang chính thức không hiện số khi tải bằng công cụ (render bằng JS). Gói **Pro** và **Business**, giảm 20% khi trả năm, "Start free, upgrade anytime" [Data, T1].
- Theo T3 (10/2026): Pro khoảng 20 USD/người/tháng trả năm (khoảng 25 USD trả tháng), Business khoảng 40 USD/người/tháng trả năm [Data, T3; chưa kiểm T1].
- Có bản miễn phí giới hạn [Data, T1 "Start free"].

### Vị thế thị trường
- **Khách hàng mục tiêu:** người họp nhiều, ưa thiết kế đẹp.
- **Tagline (trang giá):** "Start free, upgrade anytime." [Data, T1]
- **Khác biệt:** thiết kế đẹp nhất nhóm; ghi chú họp không bot.

### Tín hiệu traction
- KHOẢNG TRỐNG DỮ LIỆU về review G2/Capterra, số người dùng.
- Changelog vẫn đều (#132 vào 09/2026) [Data, T1].

### Điểm mạnh / Điểm yếu
- **Mạnh:** thẩm mỹ, thương hiệu được giới thiết kế yêu thích.
- **Yếu:** người dùng cũ thấy app "không nhận ra nữa" sau pivot; calendar và to-do bị bỏ rơi [Data T3, ý kiến]; Windows yếu.

### Mức đe doạ với Snow Rise: **Thấp**
Đã rời mảng daily planner. Bài học: một planner đẹp nhưng không có mô hình kinh doanh rõ sẽ phải pivot.

---

## Todoist (Doist)
- **Website:** todoist.com
- **Thành lập:** 2007 [Data, T2] ⚠
- **Trụ sở:** công ty làm việc từ xa hoàn toàn [Data, T2] ⚠
- **Quy mô đội:** khoảng 100 người [Assumption, theo hiểu biết chung, chưa kiểm]
- **Vốn:** bootstrapped, có lãi [Assumption, phổ biến, chưa kiểm hôm nay]
- **Giai đoạn:** trưởng thành; Wave 1 ước 20–25M USD ARR.

### Sản phẩm
- **Cốt lõi:** trình quản lý việc phổ thông, nhập bằng ngôn ngữ tự nhiên.
- **5 tính năng chính:** quick add ngôn ngữ tự nhiên; dự án, filter, label; **Ramble** (nói thành việc); Todoist Assist và Automations (beta, có bước AI và luồng duyệt); calendar view và reporting [Data, T1].
- **Ramble:** beta 19/11/2025, GA 21/01/2026; chạy trên Gemini 2.5 Flash Live qua Vertex AI; 3 tuần beta có 76.000 người dùng, khoảng 290.000 phiên; tỷ lệ tạo việc đúng tăng từ khoảng 40% lên khoảng 62%; người dùng miễn phí dùng Ramble nâng cấp lên trả phí **cao gấp khoảng 5 lần** [Data, T1/T2 TechCrunch, PR Newswire, Product Talk].
- **Nền tảng:** mọi nền tảng, Windows là app desktop web đóng gói [Assumption]. Offline giới hạn (cache) [Assumption].
- **AI/agent/MCP:** MCP server chính chủ, mã nguồn mở (`Doist/todoist-ai`) và bản hosted `ai.todoist.net/mcp` [Data, T1/T2 GitHub].

### Giá (T1, 06/12/2026)
- **Beginner (miễn phí):** 5 dự án cá nhân, 3 filter, lịch sử báo cáo 1 tuần, 10 phiên Ramble/tháng.
- **Pro:** 7 USD/tháng (trả tháng), 5 USD/tháng (trả năm, 60 USD/năm); Ramble không giới hạn; Automations beta.
- **Business:** 10 USD/người/tháng (trả tháng), 8 USD/người/tháng (trả năm).

### Vị thế thị trường
- **Khách hàng mục tiêu:** đại chúng, cá nhân đến team.
- **Tagline nguyên văn:** "Join 50 million+ people who rely on Todoist to manage work and life" [Data, T1].
- **Khác biệt:** đơn giản, tin cậy, mọi nền tảng, giá thấp.

### Tín hiệu traction
- 50 triệu+ người dùng [Data, T1].
- Ramble có trang Product Hunt riêng [Data, T2].
- KHOẢNG TRỐNG DỮ LIỆU: điểm G2/Capterra hôm nay.

### Điểm mạnh / Điểm yếu
- **Mạnh:** thương hiệu, phân phối, giá rẻ, MCP mở, Ramble chứng minh AI nhập liệu kéo chuyển đổi.
- **Yếu:** không phải daily planner (không có nghi thức ngày, không mục tiêu đứng đầu ngày); việc quá hạn đỏ rực gây tội lỗi, chính điểm Snow Rise định vị ngược [Opinion].

### Mức đe doạ với Snow Rise: **Trung bình**
Không cạnh tranh trực tiếp về triết lý, nhưng là lựa chọn mặc định rẻ. Người dùng Việt đã quen Todoist hoặc TickTick sẽ hỏi "tại sao phải đổi". Bài học Ramble: AI nhập việc bằng giọng nói là đòn bẩy chuyển đổi miễn phí sang trả phí.

---

## TickTick
- **Website:** ticktick.com
- **Thành lập:** khoảng 2013 [Assumption] ⚠
- **Trụ sở:** công ty phát hành Appest Limited; đội gốc Trung Quốc (bản nội địa tên 滴答清单 / Dida) [Data T2 App Store; Assumption về trụ sở]
- **Quy mô đội:** KHOẢNG TRỐNG DỮ LIỆU
- **Vốn:** KHOẢNG TRỐNG DỮ LIỆU (không thấy gọi vốn công khai)
- **Giai đoạn:** trưởng thành; 16 triệu+ người dùng [Data, T2 App Store].

### Sản phẩm
- **Cốt lõi:** to-do kèm lịch, Pomodoro, habit tracker trong một app giá rẻ.
- **5 tính năng chính:** danh sách, Kanban, timeline; nhiều kiểu lịch; Pomodoro và focus; habit tracker; ma trận Eisenhower; AI Assistant tạo việc, chia nhỏ dự án [Data, T1/T2].
- **Nền tảng:** mọi nền tảng gồm Windows (app desktop riêng; native hay không: KHOẢNG TRỐNG DỮ LIỆU).
- **Offline:** có dùng offline rồi sync [Assumption].
- **MCP:** không có MCP chính chủ; chỉ có nhiều MCP server cộng đồng (ekkyarmandi, alexarevalo9…) và Zapier MCP [Data, T2].
- **Có app tiếng Việt trên App Store VN** [Data, T2 apps.apple.com/vn].

### Giá (T1, 06/12/2026)
- **Miễn phí:** 9 danh sách, 99 việc/danh sách, NLP, nhắc việc, sync.
- **Premium:** 49,99 USD/năm (khoảng 4,2 USD/tháng); AI, nhiều lịch, timeline, thống kê. Hoàn tiền 14 ngày.

### Vị thế thị trường
- **Khách hàng mục tiêu:** đại chúng, sinh viên, người châu Á, người nhạy giá.
- **Tagline:** KHOẢNG TRỐNG DỮ LIỆU (không lấy được nguyên văn hôm nay).
- **Khác biệt:** "tất cả trong một" (to-do, lịch, Pomodoro, habit) với giá thấp nhất nhóm.

### Tín hiệu traction
- Capterra 4,7/5 trên **129 review**, 97% tích cực [Data, T2].
- 16 triệu+ người dùng [Data, T2].

### Điểm mạnh / Điểm yếu
- **Mạnh:** rẻ, đủ tính năng Snow Rise có (focus timer, lịch, widget), có tiếng Việt, mọi nền tảng.
- **Yếu:** nhiều tính năng nên rối; không có triết lý calm, không nghi thức ngày; AI cơ bản; không MCP chính chủ; dữ liệu trên server công ty Trung Quốc là mối lo riêng tư với một số người [Opinion; Assumption].

### Mức đe doạ với Snow Rise: **Cao (ở thị trường Việt Nam)**
Ở Việt Nam, TickTick là "đối thủ mặc định": có tiếng Việt, có Windows, giá 50 USD/năm, có Pomodoro. Snow Rise phải thắng bằng trải nghiệm calm và agent, không phải bằng danh sách tính năng.

---

## Super Productivity
- **Website:** super-productivity.com
- **Thành lập:** dự án mã nguồn mở của một lập trình viên (johannesjo), khoảng 2016–2017 [Assumption] ⚠
- **Trụ sở:** KHOẢNG TRỐNG DỮ LIỆU (Đức [Assumption])
- **Quy mô đội:** 1 người chính kèm cộng đồng đóng góp [Assumption]
- **Vốn:** không; donation qua GitHub Sponsors [Data, T1]
- **Giai đoạn:** dự án cộng đồng trưởng thành.

### Sản phẩm
- **Cốt lõi:** quản lý việc và theo dõi thời gian cho lập trình viên, local-first.
- **5 tính năng chính:** danh sách, Kanban, Eisenhower; Pomodoro, focus mode; time tracking và báo cáo; tích hợp GitHub, GitLab, Jira; lịch và time-boxing; plugin, theme [Data, T1].
- **Tech stack:** Electron (Angular) [Assumption].
- **Nền tảng:** Windows, macOS, Linux, Android, iOS, web [Data, T1].
- **Offline:** **có, local-first, không cần tài khoản**; sync tuỳ chọn qua Super Sync, WebDAV, Dropbox [Data, T1].
- **AI/MCP:** không có AI chính chủ; có MCP bridge cộng đồng `superproductivity-mcp` (Claude Desktop tạo, sửa, truy vấn việc), chỉ khoảng 4 sao GitHub [Data, T2 PyPI].

### Giá
- **Miễn phí hoàn toàn**, mã nguồn mở; nhận donation.

### Vị thế thị trường
- **Khách hàng mục tiêu:** lập trình viên, người coi trọng quyền riêng tư.
- **Tagline nguyên văn:** "Plan the day. Track the time. Keep your data." [Data, T1]
- **Khác biệt:** miễn phí, mở, dữ liệu của bạn.

### Tín hiệu traction
- GitHub khoảng 23,9–24 nghìn sao (11/2026) [Data, T1/T2].
- Google Play 4,9/5 (1.700+ đánh giá), 100.000+ lượt tải [Data, T1].
- Được Lifehacker, Android Police, How-To Geek nhắc tới [Data, T1].

### Điểm mạnh / Điểm yếu
- **Mạnh:** miễn phí, local-first, Windows, focus và time tracking tốt, tagline gần như trùng triết lý "local" của Snow Rise.
- **Yếu:** giao diện thiên kỹ thuật, không calm, không mục tiêu ngày; không Google Calendar hai chiều đầy đủ [Assumption]; AI chỉ qua bridge cộng đồng yếu [Opinion].

### Mức đe doạ với Snow Rise: **Trung bình**
Chiếm khe "local-first, miễn phí, Windows". Người dùng kỹ thuật (đúng nhóm có Claude Code) sẽ so sánh trực tiếp. Snow Rise phải chứng minh gói Miễn phí đủ tốt và gói Pro đáng tiền hơn "miễn phí mãi mãi".

---

## Đối thủ mới nổi 2025–2026 (thêm vào)

### dayGLANCE ⚠ đối thủ kiến trúc gần nhất
- **Website:** dayglance.app; GitHub `krelltunez/dayGLANCE`, khoảng 197 sao [Data, T2].
- **Sản phẩm:** daily planner local-first; Focus Mode (Pomodoro); Day Dial (dòng thời gian 24 giờ); goal và habit; nhập Google Calendar qua CalDAV/iCal; quick add bằng phím (N, I, V); widget màn hình chính (Android/iOS); tích hợp Obsidian, Stream Deck [Data, T2].
- **Tech stack:** React 18 + Vite + Tailwind; desktop **Electron** trên macOS, **Windows**, Linux [Data, T2].
- **AI/MCP:** desktop có **MCP server local** tại `127.0.0.1:7893`, không ra mạng; 12 tool và 3 resource; **mọi thay đổi hoàn tác được qua session journal**; AI dùng API key của người dùng (BYOK) cho giọng nói, gợi ý việc, tổng kết cuối ngày [Data, T2 release v4.4.0, khoảng 09/2026].
- **Giá:** mã nguồn MIT, bản web miễn phí không cần tài khoản; bản App Store, Google Play trả phí để nuôi dự án [Data, T2].
- **Mức đe doạ: Trung bình–Cao.** Trùng gần như nguyên khối kiến trúc agent của Snow Rise (local, MCP local, hoàn tác, Windows, focus, quick add). Còn nhỏ, không tiếng Việt, không định vị calm/không tội lỗi, không agent chạy theo lịch hay ghi nhớ thói quen. Bằng chứng rằng "MCP local + hoàn tác" không còn là moat.

### Clearing (Mac/iPhone, ra mắt 10/11/2026)
- Day planner local-first: dữ liệu trên Mac, sync iCloud, không tài khoản; **MCP server chạy trong app Mac** (`127.0.0.1:47821`, 14 tool, bearer token); brain dump giọng nói bằng AI on-device; prompt dựng sẵn cho lập kế hoạch và weekly review [Data, T2 blog danvega.dev].
- **Giá:** mua một lần 19,99 USD lúc ra mắt, sau đó 29,99 USD; không subscription [Data, T2].
- **Mức đe doạ: Thấp** (chỉ Apple, yêu cầu macOS 26+). Đáng chú ý vì là bản "Snow Rise cho Mac" ra trước một tháng và dùng **mua một lần**.

### Kenotex (Mac/iPhone)
- Planner local-first, sync iCloud; trên Mac có local API và MCP để Claude Code quản lý todo, sự kiện, habit [Data, T2 App Store].
- **Giá:** miễn phí kèm IAP; Pro 4,99 USD (tháng), 49,99 USD/năm [Data, T2].
- **Mức đe doạ: Thấp** (chỉ Apple).

### Context Board (contextbolt)
- Bảng web gộp lịch và việc (và nay mở rộng thành bảng kinh doanh: Stripe, Analytics); agent **chạy trên gói Claude Code, Codex, Grok, Cursor của chính người dùng qua "a small runner on your computer"** hoặc API key giữ trong trình duyệt; "plan my day" xếp việc vào giờ trống, không đụng sự kiện người dùng đặt; Google Calendar hai chiều [Data, T3 blog của chính contextbolt; T1 trang board].
- **Giá:** miễn phí 3 ngày, sau đó 12 USD/tháng [Data, T3].
- Không local-first (dữ liệu trên web), không native.
- **Mức đe doạ: Trung bình.** Cùng ý tưởng "agent chạy trên Claude Code của người dùng". Định vị đang trôi sang "business board".

### Ellie Planner (ghi ngắn)
- Timeboxing tối giản, brain dump và Kanban ngày; iOS, macOS, **Windows**, web; không Android native [Data, T3].
- **Giá:** miễn phí; Pro 9,99 USD/tháng, 99,99 USD/năm, **lifetime 299,99 USD** [Data, T3].
- **Mức đe doạ: Thấp–Trung bình.** Cùng chất "calm" nhưng không AI agent hay MCP rõ ràng (KHOẢNG TRỐNG DỮ LIỆU).

---

## Ma trận so sánh

| Tên | Sản phẩm | Giá (cuối 2026, T1 nếu có) | Đối tượng | Vốn | Traction | Windows native | Offline/local | AI agent/MCP | Điểm mạnh chính | Điểm yếu chính |
|---|---|---|---|---|---|---|---|---|---|---|
| **Sunsama** | Calm daily planner, nghi thức ngày | 22 USD/th; 17 USD/th trả năm; không free; trial 14 ngày | Knowledge worker cá nhân | YC + seed nhỏ (mâu thuẫn 0,15–3M) ⚠ | Capterra 4,7 (27); ARR ước 1,5–3M | Không (app web đóng gói) | Không | Sunny AI + **MCP hosted chính chủ** (objectives, channels, timer) | Chuẩn mực calm planner, MCP đầy đủ nhất | Đắt, không free, không local |
| **Akiflow** | Universal inbox + timebox | 34 USD/th; 19 USD/th trả năm; trial 7 ngày cần thẻ | Power user, founder | ~2,3M (seed 2022) ⚠ | Capterra 4,7 (106); PH #4 (06/2026); ARR ~1,8M | Không | Không | Aki AI + **MCP hosted** | Nhanh, nhiều tích hợp | Đắt, mobile yếu, không xuất dữ liệu |
| **Morgen** | Lịch hợp nhất + AI Planner | 30 USD/th; 15 USD/th trả năm; trial 14 ngày | Người nhiều lịch, nhiều tool | ~1M pre-seed (2022) ⚠ | 248k người dùng (tự công bố); G2 4,8 (26) | Có app Windows (native hay Electron: mâu thuẫn) | Không rõ | AI Planner người duyệt + **MCP hosted beta** | Đa nền tảng, kể cả Linux | Đắt, đội nhỏ, review ít |
| **Motion** | AI auto-schedule → Agentic Work Suite | Pro AI 19/12,73 USD/người; Business AI 29/19,43 USD + credit | SMB, team | ~75M; định giá 550M (09/2025) | 100k+ khách; G2 4,1 (157); ARR ~50M | Không | Không | AI Employees (agent nội bộ, credit) | Vốn lớn, AI mạnh | Gây áp lực, dark pattern thanh toán, bỏ cá nhân |
| **Amie** | Lịch đẹp → AI meeting notes | Pro ~20 USD/th trả năm (T3); có free | Người họp nhiều | ~8,3M seed (2022) ⚠ | Không rõ | Yếu/mâu thuẫn | Không | Ghi chú họp AI, AI Scheduling | Thẩm mỹ | Đã pivot, bỏ planner |
| **Todoist** | To-do đại chúng + Ramble | Free; Pro 7/5 USD; Business 10/8 USD | Đại chúng | Bootstrapped [Assumption] | 50M+ người dùng | Không (app web đóng gói) [Assumption] | Giới hạn | Ramble (Gemini), Assist, **MCP mở + hosted** | Thương hiệu, giá rẻ, phân phối | Không phải daily planner, quá hạn gây tội lỗi |
| **TickTick** | To-do + lịch + Pomodoro + habit | Free; Premium 49,99 USD/năm | Đại chúng, châu Á, sinh viên | Không rõ | 16M+ người dùng; Capterra 4,7 (129) | Có app Windows (native: chưa rõ) | Có cache offline [Assumption] | AI Assistant cơ bản; **chỉ MCP cộng đồng** | Rẻ, đủ tính năng, **có tiếng Việt** | Rối, không calm, không MCP chính chủ |
| **Super Productivity** | Task + time tracking mã nguồn mở | Miễn phí (donation) | Lập trình viên, người coi trọng riêng tư | Không | ~24k sao GitHub; Play 4,9 | Electron [Assumption] | **Có, local-first** | Chỉ MCP bridge cộng đồng (~4 sao) | Miễn phí, local, mở | UI kỹ thuật, không calm, không AI |
| **dayGLANCE** (mới) | Local-first daily planner | Miễn phí (MIT) + bản store trả phí | Người coi trọng riêng tư | Không | ~197 sao GitHub | Electron | **Có** | **MCP local + hoàn tác** (journal), BYOK AI | Kiến trúc trùng Snow Rise | Nhỏ, không calm, không tiếng Việt |
| **Clearing** (mới) | Day planner Mac/iPhone | Mua một lần 19,99→29,99 USD | Người dùng Apple | Không rõ | Ra mắt 11/2026 | Không có Windows | **Có** | **MCP trong app** (14 tool) | Một lần mua, local | Chỉ Apple |
| **Context Board** (mới) | Bảng lịch + việc + kinh doanh trên web | 12 USD/th | Solo founder dùng AI | Không rõ | Không rõ | Không (web) | Không | **Agent chạy trên Claude Code của người dùng** qua runner local | Tận dụng gói AI có sẵn | Định vị trôi, không local |

---

## Tóm tắt bức tranh cạnh tranh

### Mức tập trung
- **Phân mảnh cao** ở nhóm calm planner prosumer: không ai vượt 3M USD ARR ngoài Motion (đã sang B2B) và các to-do đại chúng (Todoist, TickTick) [Data Wave 1 + B1; Opinion].
- Hai cụm rõ: (a) **cloud SaaS trả phí cao** (Sunsama, Akiflow, Morgen, Motion) giá 15–34 USD/tháng, không free; (b) **đại chúng giá rẻ** (Todoist 5–7 USD, TickTick khoảng 4 USD/tháng) có free. Ở giữa là cụm **indie local-first** mới nổi (Super Productivity, dayGLANCE, Clearing, Kenotex), phần lớn miễn phí hoặc mua một lần.

### Xu hướng 2026 [Data + Opinion]
1. **MCP thành tính năng bắt buộc.** Sunsama, Akiflow, Morgen, Todoist đều có MCP chính chủ, đều **hosted cloud + OAuth**. MCP đã thành "table stakes", không còn là khác biệt.
2. **MCP local trong app desktop** đã xuất hiện từ giữa đến cuối 2026 (dayGLANCE có cả hoàn tác; Clearing, Kenotex trên Mac). Ý tưởng "agent ghi thẳng vào DB local, có hoàn tác" của Snow Rise **đã có người làm**.
3. **Mô hình "agent chạy trên gói AI của người dùng"** (Context Board, Clearing, dayGLANCE BYOK) đang lan: chi phí AI chuyển sang người dùng, app indie không phải trả tiền model.
4. **AI nhập liệu bằng giọng nói** (Todoist Ramble, Clearing brain dump) chứng minh đẩy chuyển đổi free → paid gấp khoảng 5 lần.
5. **Mua một lần và lifetime** quay lại ở indie (Clearing 29,99 USD, Ellie lifetime 299,99 USD) như phản ứng với "subscription fatigue".

### Khoảng trống thị trường [Opinion, dựa trên dữ liệu trên]
1. **Calm planner + local-first + Windows là ưu tiên số một:** chưa ai chiếm. Sunsama, Akiflow, Morgen là cloud, desktop đóng gói web; nhóm local MCP mới (Clearing, Kenotex) chỉ ở Apple; dayGLANCE có Windows nhưng không có giọng điệu calm/không tội lỗi.
2. **Tiếng Việt trước:** chỉ TickTick có bản địa hoá tiếng Việt; không calm planner nào có. Không ai nói về "mảng đời" theo cách người Việt dùng.
3. **Agent tự chạy theo lịch và ghi nhớ thói quen:** MCP của đối thủ đều là "agent bị gọi" (pull); chưa thấy ai có agent **chủ động** chạy theo lịch (lập kế hoạch sáng, dọn việc tối) trên máy người dùng [Opinion; cần kiểm thêm Sunsama Sunny].
4. **"Không tội lỗi" như trải nghiệm cốt lõi:** Sunsama có tinh thần này nhưng đắt; Todoist, TickTick gây tội lỗi bằng việc quá hạn đỏ.
5. **Giá cho thị trường mới nổi:** mọi calm planner định giá theo túi tiền Mỹ (15–34 USD/tháng). Không ai có giá theo vùng cho Đông Nam Á.

### Cơ hội định vị cho Snow Rise [Opinion]
- **Câu định vị đề xuất:** "Sunsama cho người dùng Windows, chạy trên máy bạn, agent là Claude của chính bạn". Tức nghi thức calm của Sunsama + quyền riêng tư của Super Productivity + agent chủ động mà chưa ai có.
- **Nói ngược với Motion:** "không xếp lịch thay bạn, không làm bạn thấy tội lỗi".
- **Thị trường Việt Nam là đầu cầu:** đối thủ thật ở VN là TickTick và Todoist bản miễn phí, không phải Sunsama. Thắng bằng ngôn ngữ, giọng điệu và mô hình "channel = mảng đời".
- **Gói Miễn phí phải đủ để thay TickTick free**; Pro bán phần agent chủ động (chạy theo lịch, ghi nhớ thói quen) và tiện ích Windows (widget, phím toàn cục). Cân nhắc giá theo vùng hoặc mua một lần/lifetime để cạnh tranh với Clearing, Ellie, Super Productivity.
- **Người dùng sớm hợp lý:** người Việt làm kỹ thuật hoặc sáng tạo, đã trả tiền Claude Pro/Max, dùng Windows. Nhóm này nhỏ nhưng trùng chính xác các yêu cầu kỹ thuật của Snow Rise.

### Đánh giá moat [Opinion]
- **Yếu:** MCP (ai cũng có), local-first (Super Productivity, dayGLANCE), hoàn tác (dayGLANCE đã có), focus timer, widget, quick add (TickTick, Super Productivity có).
- **Trung bình:** tổ hợp "calm + Windows native (Tauri, nhẹ hơn Electron) + tiếng Việt". Khó sao chép không phải vì kỹ thuật mà vì đối thủ lớn không ưu tiên Windows và tiếng Việt.
- **Tiềm năng mạnh nếu làm tốt:** agent chủ động có trí nhớ thói quen chạy cục bộ trên Claude Code (dữ liệu thói quen tích luỹ trên máy tạo chi phí chuyển đổi), và thương hiệu "calm" bằng tiếng Việt.
- **Kết luận:** moat của Snow Rise là **định vị và phân phối ngách**, không phải công nghệ. Phải ra nhanh trước khi dayGLANCE hoặc một app Mac như Clearing có bản Windows.

---

## Khoảng trống dữ liệu
- Sunsama: số người dùng và người trả tiền, quy mô đội 2026, tổng vốn (ba con số mâu thuẫn).
- Akiflow: số người dùng; Latka (200 nghìn USD 2024) mâu thuẫn với ARR 1,8M (07/2025).
- Morgen: quy mô đội hiện tại; desktop native hay Electron (mâu thuẫn); khả năng offline.
- Motion: MCP chính chủ có hay không; giá hiệu dụng sau credit; điểm Trustpilot cụ thể; giá T1 (19 USD) mâu thuẫn với T3 (49 USD).
- Amie: giá chính thức (trang render bằng JS, không đọc được); Windows có hay không (mâu thuẫn); review, người dùng.
- Todoist: quy mô đội, doanh thu 2026, điểm review; mức offline trên Windows.
- TickTick: trụ sở, đội, vốn, doanh thu; tagline; app Windows có native không.
- Super Productivity: quy mô người dùng desktop; tech stack chính thức.
- dayGLANCE, Clearing, Kenotex, Context Board: doanh thu, người dùng, đội.
- Chưa kiểm trực tiếp Reddit (chỉ trích qua blog T3).
- Chưa kiểm Sunsama Sunny có chạy chủ động theo lịch hay không.

---

## Cờ cảnh báo (Flags)

### Cờ đỏ
- **"MCP local + hoàn tác" không còn độc quyền:** dayGLANCE (MIT, Electron, có Windows) đã có MCP local tại 127.0.0.1 với session journal hoàn tác từ khoảng 09/2026; Clearing (11/2026) và Kenotex có MCP trong app trên Mac. Đừng dùng tính năng này làm thông điệp khác biệt chính.
- **Sunsama đã có MCP đủ objectives, channels, timer** và hết beta từ 08–09/2026: đối thủ trực tiếp nhất đã phủ đúng khái niệm domain của Snow Rise (channel, objective).
- **TickTick có tiếng Việt, có Windows, giá khoảng 4 USD/tháng:** rào cản chuyển đổi lớn nhất ở thị trường đầu cầu.

### Cờ vàng
- Mâu thuẫn giá Sunsama (T1 17/22 USD so với T3 20/25 USD) và Motion (T1 19 USD so với T3 49 USD): giá thay đổi nhanh trong 2026, nên kiểm lại trước khi chốt giá Snow Rise.
- Phần lớn số vốn, đội của Sunsama, Akiflow, Morgen, Amie là dữ liệu năm 2022–2023 (⚠ cũ hơn 18 tháng).
- Context Board và Clearing cho thấy mô hình "dùng gói AI của người dùng" đang được copy nhanh. Cửa sổ thời gian ngắn.
- Ramble cho thấy AI nhập việc bằng giọng nói kéo chuyển đổi gấp khoảng 5 lần, một tính năng Snow Rise 1.0 chưa có trong mô tả.
- Amie pivot là lời nhắc: planner đẹp có vốn 8M USD vẫn không sống được bằng planner thuần.

---

## Nguồn

| # | URL | Tier | Ngày truy cập / ngày dữ liệu |
|---|---|---|---|
| 1 | https://www.sunsama.com/pricing | T1 | 06/12/2026 |
| 2 | https://help.sunsama.com/docs/integrations/mcp | T1 | 06/12/2026 |
| 3 | https://roadmap.sunsama.com/changelog/weekly-product-changelog-august-28-2026 | T1 | 06/12/2026 (dữ liệu 08/2026) |
| 4 | https://roadmap.sunsama.com/changelog | T1 | 06/12/2026 |
| 5 | https://www.capterra.com/p/145616/Sunsama/ | T2 | 06/12/2026 (cập nhật 23/07/2026) |
| 6 | https://getlatka.com/companies/sunsama | T3 | 06/12/2026 (dữ liệu 2023 ⚠) |
| 7 | https://www.cbinsights.com/company/sunsama/financials | T3 | 06/12/2026 ⚠ |
| 8 | https://traction.substack.com/p/raising-3m-and-building-a-product | T3 | 06/12/2026 ⚠ |
| 9 | https://www.morgen.so/blog-posts/sunsama-pricing | T3 | 06/12/2026 |
| 10 | https://www.usecarly.com/blog/sunsama-review/ | T3 | 06/12/2026 |
| 11 | https://akiflow.com/pricing | T1 | 06/12/2026 |
| 12 | https://www.capterra.com/p/232035/Akiflow/reviews/ | T2 | 06/12/2026 |
| 13 | https://www.crunchbase.com/organization/akiflow | T3 | 06/12/2026 (dữ liệu 2022 ⚠) |
| 14 | https://getlatka.com/companies/akiflow | T3 | 06/12/2026 |
| 15 | https://www.producthunt.com/products/akiflow/launches/aki-2 | T2 | 06/12/2026 |
| 16 | https://hunted.space/dashboard/akiflow | T3 | 06/12/2026 (dữ liệu 30/06/2026) |
| 17 | https://www.morgen.so/pricing | T1 | 06/12/2026 |
| 18 | https://www.morgen.so/for-ai | T1 | 06/12/2026 |
| 19 | https://www.startupticker.ch/index.php/en/news/usd-1-million-for-smart-productivity-calendar | T2 | 06/12/2026 (dữ liệu 2022 ⚠) |
| 20 | https://www.morgen.so/blog-posts/morgen-funding-announcement | T1 | 06/12/2026 ⚠ |
| 21 | https://www.g2.com/products/morgen/reviews_and_filters | T2 | 06/12/2026 |
| 22 | https://www.usemotion.com/pricing | T1 | 06/12/2026 |
| 23 | https://www.businesswire.com/news/home/20250905188051/en | T1/T2 | 06/12/2026 (dữ liệu 05/09/2025) |
| 24 | https://techcrunch.com/2025/09/08/y-combinator-backed-motion-raises-fresh-38m-to-build-the-microsoft-office-of-ai-agents | T2 | 06/12/2026 |
| 25 | https://www.g2.com/products/motionapp/reviews | T2 | 06/12/2026 (dữ liệu 09/2026) |
| 26 | https://uk.trustpilot.com/review/www.usemotion.com | T2 | 06/12/2026 |
| 27 | https://blog.saner.ai/motion-reviews | T3 | 06/12/2026 |
| 28 | https://amie.so/pricing | T1 | 06/12/2026 (không đọc được số giá) |
| 29 | https://amie.so/changelog | T1 | 06/12/2026 |
| 30 | https://www.usecarly.com/blog/what-happened-to-amie/ | T3 | 06/12/2026 |
| 31 | https://techcrunch.com/2020/07/09/amie/ | T2 | 06/12/2026 ⚠ |
| 32 | https://www.cbinsights.com/company/amie-2/financials | T3 | 06/12/2026 ⚠ |
| 33 | https://ellieplanner.com/comparisons/amie-calendar-review | T3 | 06/12/2026 |
| 34 | https://www.todoist.com/pricing | T1 | 06/12/2026 |
| 35 | https://techcrunch.com/2026/01/21/todoists-app-now-lets-you-add-tasks-to-your-to-do-list-by-speaking-to-its-ai/ | T2 | 06/12/2026 |
| 36 | https://www.prnewswire.com/news-releases/introducing-todoist-ramble-ai-that-turns-natural-speech-into-structured-tasks-302666143.html | T1 | 06/12/2026 |
| 37 | https://www.producttalk.org/building-todoist-ramble-how-doist-turned-voice-braindumps-into-real-time-task-capture/ | T2 | 06/12/2026 |
| 38 | https://raw.githubusercontent.com/Doist/todoist-mcp/main/README.md | T1 | 06/12/2026 |
| 39 | https://ticktick.com/about/upgrade | T1 | 06/12/2026 |
| 40 | https://apps.apple.com/app/626144601 | T2 | 06/12/2026 |
| 41 | https://apps.apple.com/vn/app/id966085870 | T2 | 06/12/2026 |
| 42 | https://www.capterra.com/p/170641/TickTick/reviews/ | T2 | 06/12/2026 |
| 43 | https://mcpservers.org/servers/alexarevalo9/ticktick-mcp-server | T3 | 06/12/2026 |
| 44 | https://super-productivity.com/ | T1 | 06/12/2026 |
| 45 | https://github.com/johannesjo/super-productivity | T2 | 06/12/2026 (dữ liệu 11/2026) |
| 46 | https://pypi.org/project/superproductivity-mcp/ | T2 | 06/12/2026 |
| 47 | https://github.com/krelltunez/dayGLANCE | T2 | 06/12/2026 |
| 48 | https://newreleases.io/project/github/krelltunez/dayGLANCE/release/v4.4.0 | T2 | 06/12/2026 (dữ liệu khoảng 09/2026) |
| 49 | https://www.danvega.dev/blog/mac-iphone-planner-built-in-mcp-server | T2 | 06/12/2026 (dữ liệu 10/11/2026) |
| 50 | https://apps.apple.com/ca/app/kenotex/id6761688872 | T2 | 06/12/2026 |
| 51 | https://contextbolt.com/blog/sunsama-alternatives/ | T3 | 06/12/2026 |
| 52 | https://board.contextbolt.com/ | T1 | 06/12/2026 |
| 53 | https://ellieplanner.com/pricing | T1 | 06/12/2026 (qua tóm tắt tìm kiếm) |
| 54 | https://resources.rework.com/tools/productivity/best-sunsama-alternatives | T3 | 06/12/2026 |
