# Đối thủ gián tiếp & sản phẩm thay thế

**Phase:** 3 · Market Research (Wave 2, B2)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình. Phần rủi ro nền tảng (Microsoft, Google, Anthropic, OpenAI) có nguồn Tier 1–2 và mới (2026). Phần quy mô "giải pháp hiện trạng" (planner giấy, tỉ lệ dùng giấy và app) yếu: số liệu lệch nhau tới 5 lần, nhiều khảo sát cũ hơn 18 tháng hoặc từ trang nội dung không kiểm chứng được. Không có dữ liệu riêng cho Việt Nam.

Quy ước nhãn: [Data] số liệu có nguồn · [Estimate] ước tính · [Assumption] giả định · [Opinion] nhận định của người viết. Tier nguồn: 1 = nguồn gốc (trang chính thức, tài liệu hỗ trợ, bài báo khoa học, GitHub); 2 = báo công nghệ, chuyên gia uy tín; 3 = blog, trang review, trang tổng hợp báo cáo thị trường, trang nội dung SEO.

---

## Tóm tắt nhanh

1. **Phát hiện lớn nhất:** Microsoft khai tử app Microsoft To Do vào **30/06/2027**, gồm cả bản Windows, cả tài khoản cá nhân (Microsoft 365 Personal/Family). Tài khoản cá nhân **không có Planner thay thế**, Microsoft cũng **không làm app Planner native cho Windows**, và việc **không được chuyển sang Planner** [Data, Tier 1]. Đây là một nhóm người dùng Windows sắp phải tìm app việc cá nhân mới, đúng lúc Snow Rise ra bản 1.0 cho Windows.
2. Nền tảng lớn đang nuốt phần "tóm tắt buổi sáng" và "tạo sự kiện bằng lời": Gemini Daily Brief miễn phí ở Mỹ từ 04/09/2026; Planner Agent trong M365 Copilot GA 06/2026; Claude và ChatGPT đều có connector Google Calendar ghi được. Nhưng **chưa ai có Google Tasks native qua connector** (ChatGPT tính tới 07/2026; Claude theo trang hỗ trợ) [Data, Tier 1–2].
3. Nhóm ADHD planner đã đông và được trả tiền: Tiimo (iPhone App of the Year 2025, Pro ~$7,99/tháng), Structured (có gói trọn đời), Routinery (5 triệu người dùng, tự công bố), Lunatask (có app Windows). Hầu hết ưu tiên mobile/Apple; trên Windows chủ yếu là bản web [Data, Tier 1–3].
4. Mã nguồn mở đủ mạnh ở mảng "planner + bấm giờ cho dân kỹ thuật": Super Productivity ~23,9 nghìn sao GitHub, có trên Microsoft Store; Obsidian Day Planner ~917 nghìn lượt tải [Data, Tier 1–2].

---

## Giải pháp hiện trạng

### 1. Sổ giấy, planner giấy, bullet journal
- **Là gì:** sổ kế hoạch in sẵn (daily/weekly planner), bullet journal tự kẻ, lịch giấy để bàn.
- **Phổ biến cỡ nào:**
  - Quy mô thị trường "diaries & planners" toàn cầu lệch nhau rất xa giữa các hãng: **2,87 tỷ USD (2025) → 2,99 tỷ USD (2026), CAGR 5,27%** (360iResearch); **1,12 tỷ USD (2025) → 1,17 tỷ USD (2026)** (một báo cáo khác); riêng "daily planner products" là **523 triệu USD (2025) → 541 triệu USD (2026), CAGR 4,72% tới 2034** (Fortune Business Insights) [Data, Tier 3, đọc qua đoạn trích báo cáo trả phí, không đọc được bản đầy đủ]. Châu Á–Thái Bình Dương chiếm 34,38%; học sinh, sinh viên chiếm 43,58% [Data, Tier 3].
  - **Mâu thuẫn:** chênh nhau tới 5 lần vì mỗi hãng định nghĩa phân khúc khác nhau (có tính sổ nhật ký, sổ công ty hay không). Chỉ nên dùng làm tín hiệu "thị trường giấy vẫn lớn và tăng chậm 4–5%/năm", không dùng để tính TAM.
  - Tỉ lệ dùng giấy và dùng số: khảo sát ECAL ở Úc (1.000 người, **2018**): 70% dựa chủ yếu vào lịch số (46,7% điện thoại, 23,3% máy tính), 28,3% dùng lịch, sổ giấy [Data, Tier 2, **cờ: cũ hơn 18 tháng**].
  - Các con số hay được trích như "67% knowledge worker lập kế hoạch bằng công cụ số (tăng từ 42% năm 2019)", "68% người dùng planner số bỏ trong 3 tháng (Productivity Research Institute 2023)", "64% millennials thích giấy", "54% dân văn phòng thích giấy" chỉ xuất hiện trên trang nội dung SEO, không truy được nguồn gốc. **Không dùng** [Tier 3, không kiểm chứng].
- **Vì sao vẫn dùng:** nghiên cứu Huang & Morwitz (Journal of Consumer Psychology, 04/2022) cho thấy người dùng lịch giấy lập kế hoạch chi tiết hơn và hoàn thành nhiều hơn so với lịch trên điện thoại, chủ yếu vì **nhìn được cả tuần, cả tháng trong một lần nhìn**. Chính nhóm tác giả khuyên app lịch nên giúp người dùng thấy bức tranh tổng [Data, Tier 1–2, **cờ: cũ hơn 18 tháng**, nhưng là nghiên cứu đã bình duyệt]. Ngoài ra: viết tay tạo cảm giác "nghi lễ", không thông báo, không xao nhãng [Opinion].
- **Gãy ở đâu:** không nhắc giờ, không đồng bộ với lịch họp, việc không xong phải chép tay sang ngày sau, mất sổ là mất hết, không thống kê được [Opinion].
- **Hàm ý cho Snow Rise:** Snow Rise nên học hai điểm của giấy: một màn nhìn cả tuần, và nghi thức lập kế hoạch buổi sáng không có thông báo làm phiền. Điều này khớp với hướng "calm" và người dùng lập kế hoạch theo tuần [Opinion].

### 2. Notion template (planner, "life OS", second brain)
- **Là gì:** người dùng tự dựng hoặc mua template planner trong Notion, nối Notion Calendar để kéo việc lên lịch.
- **Phổ biến cỡ nào:** KHOẢNG TRỐNG DỮ LIỆU (không có số người dùng Notion cho mục đích lập kế hoạch cá nhân). Notion Calendar miễn phí hoàn toàn, có bản Windows, cập nhật gần nhất 15/12/2025 [Data, Tier 3].
- **Vì sao vẫn dùng:** linh hoạt, đẹp, một chỗ cho ghi chú và việc, cộng đồng bán template.
- **Gãy ở đâu:** phải tự dựng và bảo trì; chậm khi mở hằng ngày; không có offline thật; không có nghi thức lập kế hoạch ngày dựng sẵn; công cụ trở thành dự án riêng [Opinion]. Notion đóng Notion Mail ngày 22/09/2026 (Wave 1) cho thấy Notion đang dồn sức vào agent, không vào trải nghiệm lập kế hoạch cá nhân [Assumption].

### 3. Google Calendar + Google Tasks
- **Là gì:** combo miễn phí phổ biến nhất với người dùng Gmail; việc có ngày hiện trên lịch.
- **Phổ biến cỡ nào:** KHOẢNG TRỐNG DỮ LIỆU (Google không công bố số người dùng Tasks).
- **Vì sao vẫn dùng:** miễn phí, đã có sẵn, đồng bộ mọi thiết bị, Gemini Daily Brief đọc lịch và đánh dấu việc xong được [Data, Tier 2].
- **Gãy ở đâu:** Tasks rất mỏng (không có mục tiêu ngày, không phân mảng đời, không có nghi thức lập kế hoạch hay nhìn lại); Daily Brief miễn phí mới chỉ ở Mỹ và đang rollout dần [Data, Tier 2]. Đáng chú ý: **Google Tasks không có connector native trong ChatGPT** (tính tới 07/2026) và trang hỗ trợ Claude chỉ liệt kê Gmail, Calendar, Drive [Data, Tier 1–3]. Agent bên ngoài khó chạm vào việc của Google Tasks.

### 4. Microsoft To Do + Outlook
- **Là gì:** combo mặc định của người dùng Windows và Microsoft 365; To Do có app Windows native, "My Day" là nghi thức chọn việc trong ngày.
- **Phổ biến cỡ nào:** KHOẢNG TRỐNG DỮ LIỆU (Microsoft không công bố số người dùng To Do).
- **Biến động quan trọng (11/2026):** Microsoft thông báo **khai tử mọi app To Do (web, Windows, Mac, iOS, Android) ngày 30/06/2027, cho cả tài khoản công việc và tài khoản cá nhân, gồm Microsoft 365 Personal và Family**. Trích nguyên văn trang hỗ trợ: *"Planner is not available for these accounts"*; *"Native Planner apps for Windows and Mac are not planned as replacements for the To Do desktop apps"*; *"Existing To Do tasks and lists will not migrate to Planner"*. Microsoft sẽ cho xuất dữ liệu trước khi khai tử [Data, Tier 1]. Office365itpros (20/11/2026) bình luận rằng người dùng cá nhân "phải chọn một app quản lý việc khác" và dữ liệu xuất ra "có thể không nhập được vào Planner hay app khác" [Data, Tier 2]. My tasks mới của Planner bắt đầu rollout từ 12/2026 [Data, Tier 2].
- **Vì sao vẫn dùng (tới 2027):** miễn phí, native Windows, My Day đơn giản, gắn với email gắn cờ trong Outlook.
- **Gãy ở đâu:** sắp không còn; người dùng cá nhân bị bỏ lại không có đường chuyển.
- **Hàm ý cho Snow Rise:** đây là cửa sổ thu hút người dùng rõ nhất trong toàn bộ nghiên cứu B2. Một trình **nhập dữ liệu từ file xuất của To Do** cộng thông điệp "nhà mới cho My Day trên Windows" là việc đáng làm sớm [Opinion]. Cần kiểm định dạng file xuất khi Microsoft phát hành (KHOẢNG TRỐNG DỮ LIỆU).

### 5. Excel / Google Sheets
- **Là gì:** bảng việc, bảng chấm giờ tự làm; phổ biến với người làm nhiều khách hàng để tính giờ [Assumption].
- **Phổ biến cỡ nào:** KHOẢNG TRỐNG DỮ LIỆU.
- **Gãy ở đâu:** không nhắc, không nối lịch, nhập tay; nhưng xuất báo cáo giờ thì dễ. Nếu đi V6, Snow Rise phải xuất ra CSV/Excel vì đây là định dạng khách hàng chấp nhận [Opinion].

### 6. Sticky Notes trên Windows
- **Là gì:** ghi chú dán trên desktop, đồng bộ với OneNote và Outlook.
- **Phổ biến cỡ nào:** KHOẢNG TRỐNG DỮ LIỆU.
- **Vì sao vẫn dùng:** luôn nhìn thấy trên màn hình, không cần mở app. Đây chính là nhu cầu mà widget desktop của Snow Rise nhắm tới [Opinion].
- **Gãy ở đâu:** không có cấu trúc, không có ngày giờ, không có việc lặp lại.

---

## Sản phẩm lân cận

### A. Hệ sinh thái lớn

| Sản phẩm | Giải được phần nào | Thiếu gì (chỗ Snow Rise chen vào) | Có thể thêm tính năng của Snow Rise? |
|---|---|---|---|
| Notion + Notion Calendar | Việc trong database hiện lên lịch, time blocking bằng phím tắt, miễn phí, có Windows [Data, Tier 3] | Không có nghi thức ngày, không có mục tiêu đầu ngày, phải tự dựng; không local-first | Có, nhưng Notion đang ưu tiên agent và cộng tác nhóm [Assumption] |
| Microsoft To Do / Planner / Outlook | My Day; Planner Agent GA 06/2026 (tạo việc từ email, hỏi đáp về việc) [Data, Tier 1] | To Do khai tử 30/06/2027; Planner chỉ cho tài khoản công việc/trường học; Copilot cần license | Về kỹ thuật có, nhưng Microsoft đã chọn **bỏ** mảng cá nhân [Data, Tier 1] |
| Google Calendar + Tasks + Gemini | Daily Brief tóm tắt ưu tiên mỗi sáng từ Gmail, Calendar; miễn phí ở Mỹ từ 04/09/2026 [Data, Tier 2] | Tasks mỏng; không có mảng đời; không có nhìn lại tuần; Daily Brief chưa có ở Việt Nam (chưa xác nhận) | Có, và đang làm (CC agent của Google Labs, Daily Brief) [Data, Tier 2] |
| Apple Reminders (đối chiếu) | Miễn phí, tích hợp sâu hệ điều hành | Không có trên Windows | Không liên quan thị trường Windows |

### B. Local-first / PKM

| Sản phẩm | Giải được phần nào | Thiếu gì | Có thể thêm? |
|---|---|---|---|
| Obsidian + Day Planner / Tasks | Day Planner ~917 nghìn lượt tải, có lịch kéo thả và bấm giờ cơ bản; hệ plugin dày (Time Ruler ~64 nghìn, Morgen Tasks ~14 nghìn) [Data, Tier 1–2] | Phải ghép nhiều plugin; giao diện kỹ thuật; không có widget desktop; Google Calendar qua plugin bên thứ ba | Cộng đồng có thể viết plugin "Snow Rise-like" bất cứ lúc nào [Opinion] |
| Logseq | Outliner local-first, nhật ký theo ngày | Bản DB mới beta từ 13/07/2026, mobile và đồng bộ thời gian thực còn alpha, có nguy cơ mất dữ liệu [Data, Tier 1–2] | Không tập trung vào lập kế hoạch ngày |

### C. Planner cho ADHD / neurodivergent

| Sản phẩm | Nền tảng | Giá | Giải được phần nào | Thiếu gì |
|---|---|---|---|---|
| Tiimo | iOS, Android, web; free chỉ mobile | Pro ~$7,99/tháng hoặc $79,99/năm; Family $119,99/năm (giá lệch theo nguồn, có nguồn ghi $5,99/tháng) [Data, Tier 2–3] | Timeline trực quan, AI Co-Planner (2026), iPhone App of the Year 2025 [Data, Tier 1] | Không có app Windows native; widget Android còn thiếu [Data, Tier 3] |
| Structured | iOS, Android, web (Windows chỉ qua trình duyệt) | ~$6,99/tháng, $29,99/năm, **$99,99 trọn đời** (UK £59,99 trọn đời) [Data, Tier 3] | Timeline ngày, free khá rộng | Không có app Windows; không có mục tiêu ngày, mảng đời |
| Goblin Tools | iOS, Android, web | App ~$3,99 một lần; web miễn phí [Data, Tier 1–3] | Magic ToDo bẻ việc lớn thành bước nhỏ bằng AI | Công cụ lẻ, không phải planner; nhiều app nhái trùng tên |
| Llama Life | Web, mobile | $6/tháng hoặc $39/năm [Data, Tier 3] | Đếm ngược từng việc, nối Todoist | Không lập kế hoạch tuần |
| Routinery | iOS, Android | ~$4,99/tháng, $29,99/năm, trọn đời ~$71,99 [Data, Tier 3] | Routine có hẹn giờ từng bước; tự công bố 5 triệu người dùng [Data, Tier 3, tự công bố] | Chỉ routine, không phải kế hoạch ngày |
| Lunatask | **Có app Windows**, mã hoá đầu cuối | $6/tháng, $72/năm, $300 trọn đời [Data, Tier 3] | Việc + thói quen + nhật ký + tâm trạng, thiết kế cho ADHD | Nhiều tính năng, có thể nặng; không có agent MCP local (chưa xác minh) |

Ghi chú: nhóm này chứng minh **người dùng neurodivergent chịu trả $5–8/tháng hoặc ~$70–300 trọn đời** cho một planner dịu mắt [Data]. Hầu hết đi mobile trước, Windows yếu. Đó là khoảng trống cho Snow Rise, nhưng cũng là tín hiệu người dùng V5 sống chủ yếu trên điện thoại [Assumption].

### D. Time tracking

| Sản phẩm | Giá | Giải được phần nào | Thiếu gì |
|---|---|---|---|
| Toggl Track | Free vĩnh viễn; trả phí từ $9/người/tháng (năm) [Data, Tier 2–3] | Bấm giờ theo dự án, khách hàng; free đủ cho cá nhân | Không lập kế hoạch ngày |
| Clockify | Free giới hạn 5 người dùng từ 04/2026; giá theo giờ và xuất CSV/Excel chuyển sang gói trả phí; trả phí từ $3,99 [Data, Tier 3] | Bấm giờ không giới hạn dự án | Báo cáo cho khách giờ phải trả tiền |
| Rize | $12,99–39,99/tháng [Data, Tier 3] | Tự động ghi giờ theo app đang dùng, không cần bấm | Đắt; không lập kế hoạch |
| Timing | KHOẢNG TRỐNG DỮ LIỆU (chưa tra giá); chỉ macOS [Assumption] | Tự động ghi giờ | Không có Windows |

Ghi chú: tính năng "báo cáo giờ theo công ty" (V6) đã có sẵn, rẻ hoặc miễn phí ở Toggl và Clockify. Snow Rise chỉ thắng nếu **kế hoạch và giờ thực tế nằm cùng một chỗ** (kế hoạch so với thực tế theo từng channel), không thắng bằng bấm giờ thuần [Opinion].

### E. Mua một lần (mô hình tham chiếu)

| Sản phẩm | Mô hình | Ghi chú |
|---|---|---|
| Things 3 | $49,99 Mac, $19,99 iPad, $9,99 iPhone; mua một lần mỗi nền tảng; chỉ Apple, không có Windows hay web [Data, Tier 3, giá ổn định nhiều năm] | Bằng chứng rằng app việc cá nhân, local, không subscription vẫn sống được lâu dài; nhưng nó có lợi thế thương hiệu từ 2017 |
| Structured, Lunatask, Routinery | Subscription + gói trọn đời | Xu hướng "hybrid": cho người ghét subscription một lối ra |

[Opinion] Với side project một người, gói **trọn đời** cạnh gói Pro theo năm đáng cân nhắc: Structured và Lunatask cho thấy người dùng planner chấp nhận mức $60–300.

---

## Đánh giá rủi ro nền tảng

| Ai | Đang làm gì (bằng chứng) | Khả năng nuốt phần "lập kế hoạch ngày" | Mốc thời gian | Giảm thiểu |
|---|---|---|---|---|
| **Microsoft** | Planner Agent trong M365 Copilot GA 06/2026: tạo việc từ email, hỏi đáp việc [Data, Tier 1]; agent lịch trong Copilot cần license M365 Copilot (Wave 1); **khai tử To Do 30/06/2027**, không cho tài khoản cá nhân dùng Planner [Data, Tier 1] | **Thấp với người dùng cá nhân**, cao với người dùng doanh nghiệp. Microsoft đang rút khỏi mảng cá nhân trên Windows | 12/2026 → 06/2027 | Nhắm người dùng cá nhân Windows (không có license Copilot); làm trình nhập To Do; không cạnh tranh trong tenant doanh nghiệp |
| **Google** | Daily Brief (I/O 05/2026, miễn phí ở Mỹ từ 04/09/2026): danh sách ưu tiên mỗi sáng từ Gmail, Calendar, chat cũ; đánh dấu việc xong [Data, Tier 2]; CC agent (Labs) [Data, Tier 2]; "Your Day" [Data, Tier 2] | **Cao** với phần "bản tóm tắt buổi sáng". Thấp hơn với nghi thức tự chọn mục tiêu, mảng đời, nhìn lại tuần | Đã có ở Mỹ; Việt Nam chưa rõ (KHOẢNG TRỐNG DỮ LIỆU), ước 6–18 tháng [Estimate] | Đừng bán "AI tóm tắt ngày" làm giá trị lõi; bán **nghi thức và cảm giác** (mục tiêu đầu ngày, không tội lỗi, channel); coi Google Calendar là nguồn dữ liệu chứ không đối đầu |
| **Anthropic (Claude)** | Connector Google Calendar tạo, sửa, xoá sự kiện, quản lý người tham dự, sự kiện lặp [Data, Tier 1]; MCP là chuẩn (Wave 1) | **Trung bình**: người dùng có thể nói "xếp lịch tuần cho tôi" mà không cần app. Nhưng agent không có chỗ lưu việc, mục tiêu, lịch sử theo mảng đời | Đã có | Đây chính là cơ sở của V2: làm Snow Rise thành **kho dữ liệu việc mà agent ghi vào**, thay vì cạnh tranh với agent |
| **OpenAI (ChatGPT)** | Scheduled tasks rollout cho Go, Plus, Pro, Business, Enterprise (Wave 1: 06/2026); connector Google Calendar; **Google Tasks không native tính tới 07/2026**, chỉ qua MCP bên thứ ba [Data, Tier 2–3] | Trung bình: chạy "brief mỗi sáng" theo lịch được | Đã có | Cung cấp MCP server để ChatGPT cũng dùng được (nếu đi V2) |

**Mâu thuẫn nguồn cần ghi lại:** một số trang tổng hợp (Tier 3) ghi connector Google Calendar của Claude là "chỉ đọc", ra mắt 03/2026; trang hỗ trợ chính thức của Anthropic (Tier 1) ghi rõ "Create, update, and delete events". Ưu tiên Tier 1: **connector ghi được**. Trang Tier 1 không ghi ngày ra mắt.

**Đánh giá chung [Opinion]:** rủi ro nền tảng nằm ở tầng "AI đọc lịch rồi tóm tắt". Tầng "nơi người dùng tự chọn và giữ cam kết của mình" chưa bị ai chiếm: Microsoft đang bỏ, Google mỏng ở Tasks, agent thì không có bộ nhớ việc. Mốc nguy hiểm: khi Gemini Daily Brief có tiếng Việt và ghi được vào Google Tasks.

---

## Lựa chọn mã nguồn mở & miễn phí

| Lựa chọn | Tình trạng | Hấp dẫn với ai |
|---|---|---|
| Super Productivity | ~23.913 sao, ~2.407 fork, +883 sao trong 30 ngày; commit gần nhất 21/11/2026; có trên Microsoft Store, offline, không cần tài khoản; nối Jira, GitLab, GitHub; có daily planner kéo thả, lịch tuần, Pomodoro, timeboxing [Data, Tier 1–2] | Dev, freelancer kỹ thuật; **đè lên V6** (bấm giờ + nhiều nguồn việc) |
| Obsidian (miễn phí cá nhân, lõi đóng nguồn) + plugin | Day Planner ~917 nghìn lượt tải [Data, Tier 1–2] | Người thích local-first, markdown, tự lắp |
| Logseq | Mã nguồn mở; DB beta từ 07/2026 [Data, Tier 1–2] | Dân outliner; đang trong giai đoạn chuyển, kém ổn định |
| Notion Calendar | Miễn phí hoàn toàn, có Windows [Data, Tier 3] | Người đã dùng Notion |
| Google Calendar + Tasks, Toggl free, Clockify free | Miễn phí | Đại chúng |

**Vì sao người ta vẫn trả tiền thay vì dùng miễn phí** (phần lớn là [Opinion], ít dữ liệu cứng):
- **Có sẵn quan điểm:** app trả phí bán một phương pháp dựng sẵn (nghi thức ngày của Sunsama, timeline của Tiimo). Obsidian và Super Productivity bắt người dùng tự lắp. Nhóm ADHD, kiệt sức trả tiền để **khỏi phải tự lắp**.
- **Thẩm mỹ và cảm xúc:** Tiimo thắng App of the Year 2025 nhờ thiết kế, không nhờ tính năng [Data về giải thưởng, Opinion về nguyên nhân].
- **Hỗ trợ và độ bền:** người dùng sợ app miễn phí bỏ dở (Logseq đổi kiến trúc nhiều năm là ví dụ) [Opinion].
- **Tích hợp được bảo trì:** đồng bộ Google Calendar ổn định là thứ mã nguồn mở hay thiếu [Assumption].
- KHOẢNG TRỐNG DỮ LIỆU: không tìm được khảo sát định lượng về lý do trả tiền cho app năng suất.

---

## Phân tích chi phí chuyển đổi

**Điều giữ người dùng ở app cũ:**
1. **Dữ liệu và lịch sử:** việc lặp lại, dự án, ghi chú tích luỹ. To Do là ví dụ ngược: Microsoft nói dữ liệu xuất ra có thể không nhập được vào app khác [Data, Tier 2], tức chi phí chuyển do chính nền tảng gây ra.
2. **Thói quen:** phím tắt, nghi thức sáng, vị trí trên màn hình.
3. **Tích hợp:** Outlook gắn cờ email thành việc; Gmail; Jira/GitHub (Super Productivity).
4. **Đã trả tiền:** gói năm, gói trọn đời (Things, Structured).

**Điều khiến người dùng chuyển:**
1. **Bị ép:** app bị khai tử hoặc đổi giá (To Do 06/2027; Clockify thu hẹp free 04/2026) [Data]. Đây là nguồn chuyển đổi đáng tin nhất.
2. **"Đồ mới sáng bóng" (app hopping):** bài viết về r/productivity, r/ADHD mô tả người dùng thử 3–5 app trong 2 năm rồi bỏ sau vài tuần; xu hướng bình luận gần đây là "chọn cái đơn giản, ở yên 90 ngày" [Data, Tier 3, số liệu không truy được nguồn gốc, coi là giai thoại].
3. **Hệ thống quá nặng:** người dùng tìm app "để khỏi phải tìm app nữa" [Tier 3, giai thoại].
4. **Đổi thiết bị, hệ điều hành:** chuyển từ Mac sang Windows thì mất Things 3.

**Hàm ý [Opinion]:**
- App hopping vừa là cơ hội (dễ thu hút) vừa là rủi ro (dễ rời đi). Snow Rise nên giảm chi phí **vào** (nhập từ To Do, Todoist, Google Tasks; dùng Google Calendar làm nền) và giữ chân bằng **giá trị tích luỹ** (lịch sử theo channel, nhìn lại tuần), không bằng khoá dữ liệu. Với định vị local-first, xuất dữ liệu mở là lời hứa nên giữ.
- Thông điệp "ở yên" hợp với Snow Rise: calm, ít tính năng, không cần cài đặt nhiều.

---

## Hàm ý cho các biến thể V2, V3, V5, V6

**V2: Snow Rise là kho dữ liệu + MCP cho mọi agent**
- *Ủng hộ:* Claude và ChatGPT đã ghi được Google Calendar nhưng **không có chỗ lưu việc có cấu trúc** (Google Tasks không native ở ChatGPT tới 07/2026, không có trong danh sách connector Google của Claude) [Data]. Một kho việc local có MCP lấp đúng chỗ đó.
- *Phản đối:* kho dữ liệu không có giao diện thì người dùng phổ thông không thấy giá trị; Todoist, Notion đã có MCP và sẽ là lựa chọn mặc định của agent [Assumption]. Đi V2 thuần là cạnh tranh với hạ tầng, không với trải nghiệm.

**V3: companion nhỏ chạy cùng app người dùng đang có**
- *Ủng hộ:* Sticky Notes, My Day của To Do cho thấy nhu cầu "luôn nhìn thấy trên desktop"; To Do sắp biến mất trên Windows, để trống chỗ đó [Data]. Companion đọc Google Calendar thì chi phí chuyển gần bằng không.
- *Phản đối:* companion phụ thuộc vào app gốc; nếu app gốc là Microsoft To Do thì nó sẽ chết theo. Gemini Daily Brief, Copilot đang làm đúng vai "lớp phủ thông minh" trên dữ liệu có sẵn [Data].

**V5: nhắm người kiệt sức / ADHD**
- *Ủng hộ:* thị trường đã được chứng minh: Tiimo (App of the Year 2025), Routinery (tự công bố 5 triệu người dùng), Structured, Lunatask, người dùng chịu trả $5–8/tháng [Data]. Tỉ lệ ADHD người lớn toàn cầu ~2,6% (dai dẳng) tới ~6,8% (có triệu chứng), tương đương 140–366 triệu người (meta-analysis JOGH 2021, **cờ: cũ hơn 18 tháng**) [Data, Tier 1]. Hầu hết đối thủ yếu trên Windows.
- *Phản đối:* nhóm này đông đối thủ, cạnh tranh bằng thiết kế mobile; người ADHD cần nhắc trên điện thoại, mà Snow Rise 1.0 chỉ có desktop [Assumption]. Định vị y tế, sức khoẻ tâm thần cần cẩn trọng về lời hứa.

**V6: người làm cho nhiều công ty, channel = công ty, báo cáo giờ**
- *Ủng hộ:* khoảng 58% freelancer làm cho nhiều khách hàng cùng lúc [Data, Tier 3]; Clockify vừa đẩy xuất báo cáo và giá theo giờ sang gói trả phí (04/2026), tạo động lực tìm chỗ khác [Data, Tier 3]. "Kế hoạch so với thực tế theo từng công ty" chưa có app nào làm gọn.
- *Phản đối:* Toggl free, Super Productivity miễn phí và mã nguồn mở đã phủ bấm giờ + nhiều nguồn việc [Data]; người dùng V6 cần xuất hoá đơn, ngưỡng tính năng cao hơn một side project. Định vị "calm, không tội lỗi" xung đột nhẹ với "đếm giờ để tính tiền" [Opinion].

---

## Khoảng trống dữ liệu

1. **Việt Nam:** không có khảo sát nào về cách người Việt lập kế hoạch ngày (giấy, Notion, Google Tasks, Excel), cũng không có dữ liệu thị phần app việc tại Việt Nam.
2. **Quy mô thị trường planner giấy:** ba con số lệch nhau tới 5 lần (0,52 / 1,12 / 2,87 tỷ USD); chỉ đọc được đoạn trích, không đọc được phương pháp.
3. **Tỉ lệ dùng giấy và dùng số gần đây:** khảo sát đáng tin duy nhất là ECAL 2018 ở Úc; các con số mới hơn không truy được nguồn.
4. **Số người dùng** Google Tasks, Microsoft To Do (để ước lượng nhóm sắp phải chuyển khỏi To Do), Notion Calendar.
5. **Định dạng file xuất của To Do** và ngày Microsoft phát hành công cụ xuất.
6. **Ngày Gemini Daily Brief ra ngoài Mỹ** và có tiếng Việt hay không.
7. **Lý do trả tiền cho app năng suất:** không có khảo sát định lượng.
8. **Tỉ lệ bỏ app planner** (churn, app hopping): chỉ có giai thoại và số không rõ nguồn.
9. Giá Timing, giá chính thức của Tiimo (các nguồn lệch nhau: $5,99 và $7,99/tháng).
10. Lunatask và các ADHD planner khác đã có MCP server hay chưa.

---

## Cờ cảnh báo (Flags)

### Cờ đỏ
- **Gemini Daily Brief miễn phí** (Mỹ, 09/2026) làm đúng "bản tóm tắt ưu tiên buổi sáng" từ Gmail và Calendar, đánh dấu việc xong được. Nếu giá trị lõi của Snow Rise bị hiểu là "AI xếp ngày cho bạn", Google cho không thứ đó. Khi Daily Brief tới Việt Nam, khoảng cách này mất [Data + Opinion].
- **Super Productivity miễn phí, mã nguồn mở, có trên Microsoft Store**, đã có daily planner, lịch tuần, timeboxing, bấm giờ và đang tăng (+883 sao/30 ngày). Với người dùng kỹ thuật Windows (cũng là nhóm dùng Claude Code và MCP), đây là đối thủ trực tiếp về chức năng mà giá bằng 0 [Data].

### Cờ vàng
- **Cơ hội có hạn:** người dùng To Do phải rời đi trước 30/06/2027. Nếu Snow Rise ra bản 1.0 muộn sau giữa 2027, cửa sổ này đóng; các đối thủ (TickTick, Todoist) chắc chắn sẽ làm trình nhập To Do [Assumption].
- **Nhóm ADHD sống trên điện thoại:** đối thủ mạnh nhất đều mobile trước; Snow Rise chỉ có desktop ở bản 1.0 [Assumption].
- **Agent ghi thẳng vào Google Calendar** (Claude, ChatGPT) có thể làm người dùng thấy không cần app trung gian cho phần xếp lịch [Data].
- **Nhiều số liệu lan truyền trên mạng là bịa hoặc không rõ nguồn** (ví dụ "68% bỏ planner số sau 3 tháng"). Không đưa vào tài liệu gọi vốn hay landing page.
- **Dữ liệu cũ:** ECAL (2018), Huang & Morwitz (2022), meta-analysis ADHD (2021) đều cũ hơn 18 tháng.

---

## Nguồn

| # | Nguồn | URL | Tier | Ngày (xuất bản / truy cập) |
|---|---|---|---|---|
| 1 | Microsoft Support: Moving from Microsoft To Do to Microsoft Planner | https://support.microsoft.com/planner/to-do-to-planner | 1 | Truy cập 06/12/2026 |
| 2 | Office365itpros: Microsoft Drops the To Do Apps in Favor of Unified Plans | https://office365itpros.com/2026/11/20/to-do-apps-retirement/ | 2 | 20/11/2026 |
| 3 | Neowin: Microsoft is killing To Do… (chỉ đọc tiêu đề, trang chặn 403) | https://www.neowin.net/news/microsoft-is-killing-to-do-sidelining-planner-premium-and-calling-it-simplification/ | 2 | 2026, không đọc được |
| 4 | Windows Latest: Planner as bait… To Do is the loser | https://www.windowslatest.com/2026/08/07/microsoft-is-using-planner-as-bait-to-get-you-off-outlook-classic-and-microsoft-to-do-is-the-loser/ | 2 | 07/08/2026 (chỉ đọc tiêu đề) |
| 5 | Microsoft Tech Community: Planner Agent in Microsoft 365 Copilot is now generally available | https://techcommunity.microsoft.com/blog/plannerblog/planner-agent-in-microsoft-365-copilot-is-now-generally-available/4527629 | 1 | 06/2026 |
| 6 | Microsoft Support: What can you do with Planner Agent in Copilot? | https://support.microsoft.com/en-us/planner/what-can-you-do-with-planner-agent-in-copilot | 1 | Truy cập 06/12/2026 |
| 7 | Claude Help Center: Use Google Workspace connectors | https://support.claude.com/en/articles/10166901-use-google-workspace-connectors | 1 | Truy cập 06/12/2026 |
| 8 | Dragapp: Best Claude Connectors for Productivity in 2026 (ghi "chỉ đọc", mâu thuẫn với #7) | https://www.dragapp.com/blog/best-claude-connectors-for-productivity/ | 3 | 2026 |
| 9 | 9to5Google: Gemini Daily Brief free | https://9to5google.com/2026/09/08/gemini-daily-brief-free/ | 2 | 08/09/2026 |
| 10 | TechCrunch: Google updates its Gemini app… at I/O 2026 | https://techcrunch.com/2026/05/19/google-updates-its-gemini-app-to-take-on-chatgpt-and-claude-at-io-2026/ | 2 | 19/05/2026 |
| 11 | Google: Gemini Daily Brief overview | https://gemini.google/overview/daily-brief | 1 | Truy cập 06/12/2026 |
| 12 | Android Authority: Gemini "Your Day" | https://www.androidauthority.com/gemini-your-day-3657108/ | 2 | 2026 |
| 13 | eWeek: Google launches CC AI agent | https://www.eweek.com/news/google-launches-cc-ai-agent/ | 2 | 2026 |
| 14 | OpenAI Developers: Scheduled tasks walkthrough | https://developers.openai.com/training/walkthroughs/scheduled-tasks | 1 | Truy cập 06/12/2026 |
| 15 | Carly blog: ChatGPT Google Tasks integration (Google Tasks không native tới 07/2026) | https://www.usecarly.com/blog/chatgpt-google-tasks-integration/ | 3 | 07/2026 |
| 16 | OpenAI Community: Native Google Tasks Integration in ChatGPT | https://community.openai.com/t/native-google-tasks-integration-in-chatgpt/1399175 | 2 | 2026 |
| 17 | 360iResearch qua MarketResearch.com: Diaries & Planners | https://www.marketresearch.com/360iResearch-v4164/Diaries-Planners-Product-Type-Agenda-43528408 | 3 | 2026 (đoạn trích) |
| 18 | Fortune Business Insights: Daily Planner Products Market | https://www.fortunebusinessinsights.com/daily-planner-products-market-115916 | 3 | 2026 (đoạn trích) |
| 19 | Global Growth Insights: Diaries and Planners Market | https://www.globalgrowthinsights.com/market-reports/diaries-and-planners-market-121587 | 3 | 2026 (đoạn trích) |
| 20 | ECAL: 70 percent of adults rely on digital calendar | https://ecal.com/70-percent-of-adults-rely-on-digital-calendar | 2 | 2018 (**cũ**) |
| 21 | Columbia Business School: Do paper calendars help us plan better than digital calendars? | https://business.columbia.edu/faculty/press/do-paper-calendars-help-us-plan-better-digital-calendars | 1–2 | Nghiên cứu 04/2022 (**cũ**) |
| 22 | Phys.org: paper calendars vs digital | https://phys.org/news/2023-07-paper-calendars-digital.html | 2 | 07/2023 (**cũ**) |
| 23 | Alibaba product insights (nguồn số liệu không kiểm chứng, KHÔNG dùng) | https://www.alibaba.com/product-insights/digital-planner-vs-paper-planner-productivity-compared-by-users.html | 3 | Không rõ |
| 24 | Notion Calendar download | https://www.notion.com/product/calendar/download | 1 | Truy cập 06/12/2026 |
| 25 | Aisotools: Notion Calendar review 2026 | https://aisotools.com/blog/notion-calendar-review-2026 | 3 | 2026 |
| 26 | App Store: Tiimo (ghi iPhone App of the Year 2025) | https://apps.apple.com/app/id1480220328 | 1 | Truy cập 06/12/2026 |
| 27 | Neurolaunch: Tiimo review | https://neurolaunch.com/tiimo-review/ | 3 | 2026 |
| 28 | Lifestack: Tiimo pricing | https://lifestack.ai/blog/tiimo-pricing | 3 | 2026 |
| 29 | App Store: Structured | https://apps.apple.com/app/id1499198946 | 1 | Truy cập 06/12/2026 |
| 30 | Coolcuration: Structured daily planner (giá, Windows qua web) | https://coolcuration.com/cool/apps-structured-daily-planner | 3 | 2026 |
| 31 | App Store: Goblin Tools | https://apps.apple.com/us/app/goblin-tools/id6449003064 | 1 | Truy cập 06/12/2026 |
| 32 | Capterra: Llama Life | https://www.capterra.com/p/253326/Llama-Life/ | 3 | 2026 |
| 33 | App Store: Routinery | https://apps.apple.com/app/id1450486923 | 1 | Truy cập 06/12/2026 |
| 34 | Aisotools: Routinery pricing | https://aisotools.com/pricing/routinery | 3 | 2026 |
| 35 | Lunatask | https://www.lunatask.app | 1 | Truy cập 06/12/2026 |
| 36 | Capterra: Lunatask | https://www.capterra.com/p/219690/Lunatask/ | 3 | 2026 |
| 37 | Obsidian Community: Day Planner plugin | https://community.obsidian.md/plugins/obsidian-day-planner | 1 | Truy cập 06/12/2026 |
| 38 | Obsidian Stats: Day Planner | https://www.moritzjung.dev/obsidian-stats/plugins/obsidian-day-planner/ | 2 | 2026 |
| 39 | Logseq forum: What's New with Logseq DB, 16/05/2026 | https://discuss.logseq.com/t/whats-new-with-logseq-db-may-16th-2026/35020 | 1 | 16/05/2026 |
| 40 | Kompozy: Logseq 2.0 DB version beta | https://kompozy.io/news/logseq-2-0-db-version-beta | 3 | 07/2026 |
| 41 | GitHub: Super Productivity | https://github.com/johannesjo/super-productivity | 1 | Truy cập 06/12/2026 |
| 42 | OSS Insight: Super Productivity | https://ossinsight.io/analyze/super-productivity/super-productivity | 2 | 2026 |
| 43 | Microsoft Store: Super Productivity | https://apps.microsoft.com/detail/9NHFVG8361TW | 1 | Truy cập 06/12/2026 |
| 44 | Toggl Track feature list / pricing | https://toggl.com/track/feature-list/ | 1 | Truy cập 06/12/2026 |
| 45 | Rize pricing | https://rize.io/pricing | 1 | Truy cập 06/12/2026 |
| 46 | Rize blog: Clockify vs Toggl (Clockify giới hạn free 04/2026; nguồn của đối thủ, có thiên lệch) | https://rize.io/blog/clockify-vs-toggl | 3 | 2026 |
| 47 | Things Mac store | https://culturedcode.com/things/mac/store | 1 | Truy cập 06/12/2026 |
| 48 | TechRadar: Things 3 review | https://www.techradar.com/reviews/things-3 | 2 | Không rõ ngày |
| 49 | JOGH: Prevalence of adult ADHD, global systematic review and meta-analysis | https://jogh.org/the-prevalence-of-adult-attention-deficit-hyperactivity-disorder-a-global-systematic-review-and-meta-analysis/ | 1 | 2021 (**cũ**) |
| 50 | Upwork: Freelancing Stats 2026 | https://www.upwork.com/resources/freelancing-stats | 2 | 2026 |
| 51 | Product Hunt / Klaris: Most productivity apps make you less productive (app hopping) | https://www.producthunt.com/p/klaris/most-productivity-apps-make-you-less-productive-here-s-why | 3 | Không rõ |
| 52 | Get Alfred: Why every productivity app failed | https://get-alfred.ai/blog/why-every-productivity-app-failed | 3 | Không rõ |
| 53 | Toodledo blog: The Best Task Management App Is the One You Stop Fighting | https://blog.toodledo.com/best-task-management-app-stop-fighting | 3 | Không rõ |
