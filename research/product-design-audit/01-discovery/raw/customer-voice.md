# Tiếng nói khách hàng: lập kế hoạch ngày, tội lỗi và cân bằng
**Phase:** 3 · Market Research (Wave 3, C1)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–thấp. Nỗi đau "app làm mình thấy tội lỗi" và "To Do bị khai tử, không có thay thế" có nhiều bằng chứng nhất quán. Còn hai khoảng trống lớn. (1) Reddit, Indie Hackers, Tinhte và Facebook group đều chặn công cụ đọc, nên các câu trích Reddit dưới đây là **trích lại qua nguồn thứ cấp**. (2) Dữ liệu về việc người Việt có trả tiền hay không rất mỏng.

Quy ước: [Data] = số liệu/trích dẫn đọc được trực tiếp; [Estimate] = ước lượng; [Assumption] = giả định; [Opinion] = nhận định của người viết. Tier 1 = nguồn gốc (diễn đàn chính chủ, bài của người dùng, khảo sát gốc); Tier 2 = báo chí/công ty uy tín trích lại; Tier 3 = blog, trang của nhà làm app, trích lại không kiểm chứng được.

---

## Trích dẫn nguyên văn (Top 20)

| # | Trích dẫn | Nguồn + link | Bối cảnh người nói | Tín hiệu đồng tình | Nhóm nỗi đau |
|---|---|---|---|---|---|
| 1 | "My to-do list has become a graveyard of good intentions. I don't even open it anymore because the guilt is too much." *(Danh sách việc thành nghĩa địa của ý tốt; tôi không mở nó nữa vì quá tội lỗi.)* | r/productivity, trích lại bởi SingleFocus: https://singlefocus.co/feeling-overwhelmed-to-do-list (Tier 3, không tới được thread gốc) | Người dùng Reddit ẩn danh | Không rõ | P1 Tội lỗi / né app |
| 2 | "Some tasks, which are set to be recurring everyday, do not need to be highlighted red with an overdue date if not completed. Can this be turned off?" *(Việc lặp hằng ngày không cần bị tô đỏ quá hạn khi chưa xong. Tắt được không?)* | Microsoft Tech Community, Hazel001, 11/01/2022: https://techcommunity.microsoft.com/t5/microsoft-to-do/remove-red-overdue-date-from-recurring-tasks/m-p/3589301 (Tier 1) | Người dùng Microsoft To Do | 1 trả lời, 0 like | P1 Tội lỗi (màu đỏ) |
| 3 | "the streak-based model is basically a guilt trip in app form." *(Mô hình streak thực chất là một chuyến đi tội lỗi dưới dạng app.)* | Bình luận của Sam Rivera trên DEV, 18/05/2026: https://dev.to/vaicurious/why-most-productivity-apps-slowly-become-anxiety-machines-57c1 (Tier 2) | Founder app cai thuốc, từng bỏ 12 năm hút thuốc | Không rõ | P1 Tội lỗi (streak) |
| 4 | "Most productivity apps don't fail because they're missing features. They fail because they slowly become emotionally heavy to use." *(App năng suất không chết vì thiếu tính năng, mà vì dần trở nên nặng nề về cảm xúc.)* | Bài DEV (cùng link #3) (Tier 2) | Người viết bài, cũng là người làm sản phẩm | Không rõ | P1, P3 |
| 5 | "I have adult ADHD. I have owned OmniFocus 1, 2 and now 3 Pro, hoping it will help organize my life. And I have basically never used it." *(Mua OmniFocus 3 đời, gần như chưa bao giờ dùng.)* | Diễn đàn Mac Power Users, trích lại bởi SingleFocus (link #1) (Tier 3) | Người lớn có ADHD | Không rõ | P3 App quá phức tạp, bỏ dở |
| 6 | "How do I get all my tasks to show from days prior. Some days I click on to do and it takes me to my tasks and shows the ones from previous days. Other days I click on the to do button and it is blank?" *(Làm sao thấy việc của những ngày trước? Có hôm mở ra trống trơn.)* | Microsoft Q&A, Suzanne Blair, 02/06/2026: https://learn.microsoft.com/en-us/answers/questions/5909135/task-display (Tier 1) | Người dùng To Do; My Day tự xoá lúc nửa đêm | Không rõ | P2 Việc chưa xong biến mất / không trôi |
| 7 | "At $20 a month, it's the most expensive subscription I have in my set of tools" *(20 USD/tháng, đắt nhất trong bộ công cụ của tôi.)* | r/Sunsama, 02/2026, trích lại bởi Carly: https://www.usecarly.com/blog/sunsama-review/ (Tier 3) | Người dùng Sunsama, chuyển sang Todoist miễn phí | Không rõ | P5 Giá |
| 8 | "Of all the apps I've ever tried, this is the only one I've never cancelled and use every single day" *(Trong mọi app từng thử, đây là app duy nhất tôi chưa từng huỷ và dùng mỗi ngày.)* | App Store review Sunsama, 09/2026, trích lại bởi Carly (link #7) (Tier 3) | Người dùng Sunsama trả tiền | Không rõ | Tích cực: nghi thức lập kế hoạch đáng tiền |
| 9 | "I just paid for an annual sub" (rồi mới biết không có offline) *(Vừa trả gói năm.)* | Sunsama roadmap "Offline mode for desktop app", Ericka, 21/07/2026: https://roadmap.sunsama.com/improvements/p/offline-mode-for-desktop-app (Tier 1) | Khách Sunsama trả phí | Request có **231 vote**, mở từ 06/2020 | P6 Phụ thuộc mạng/cloud |
| 10 | "Just a basically functional see list and add a local task until online" *(Chỉ cần xem danh sách và thêm việc tạm trên máy tới khi có mạng.)* | Sunsama roadmap (link #9), Christopher Rompré, 13/08/2025 (Tier 1) | Khách Sunsama | 231 vote cho request | P6 |
| 11 | "I use To Do every day on my phone and PC, and the Windows app is fast, smooth, and native, not another WebView2 wrapper." *(App Windows nhanh, mượt, native, không phải lớp vỏ WebView2.)* | Windows Latest, 19/11/2026: https://windowslatest.com/2026/11/19/microsoft-is-killing-to-do-and-telling-you-to-choose-another-app-after-it-reportedly-paid-up-to-200-million-for-wunderlist-and-killed-it-for-to-do (Tier 2) | Tác giả bài, người dùng To Do hằng ngày | — | P4 Mất To Do / muốn app Windows native |
| 12 | "Choose another task-management application that meets your needs." *(Hãy chọn một app quản lý việc khác.)* | Hướng dẫn chuyển đổi của Microsoft, trích bởi Windows Latest (link #11) (Tier 2) | Microsoft nói với người dùng tài khoản cá nhân | — | P4 |
| 13 | "Do you actually hate your users?" / "We don't use and will not use Copilot or Cowork, most Microsoft end users haven't even started exploring AI" *(Các anh ghét người dùng à? Chúng tôi không và sẽ không dùng Copilot.)* | Tech Community, siavashvj, trích bởi Windows Latest 22/11/2026: https://windowslatest.com/2026/11/22/do-you-actually-hate-your-users-people-are-fed-up-as-microsoft-keeps-killing-apps-they-love-from-mail-to-to-do-and-yours-could-be-next/ (Tier 2) | Người dùng To Do phản hồi gợi ý "dùng Copilot để chuyển việc" | Thành tiêu đề bài báo | P4, P7 Không muốn AI ép buộc |
| 14 | "Copilot (and AI in general) is a nondeterministic product whereas tasks are highly structured and depend on consistent predictable outcomes for successful migration of tasks." *(AI không tất định, còn việc cần chuyển chính xác, đoán trước được.)* | Tech Community, David_Swenson, trích bởi Windows Latest (link #13) (Tier 2) | Người dùng To Do | — | P7 |
| 15 | "Really hope this isn't true. To-do is an excellent app, and one of the main tools I use to keep my family organized." *(To Do là công cụ chính để giữ gia đình ngăn nắp.)* | X, Ben Rudolph (cựu giám đốc truyền bá Windows Phone), trích bởi Windows Latest (link #13) (Tier 2) | Người dùng lâu năm, dùng cho gia đình | — | P4, P8 Việc gia đình |
| 16 | "Now I have to find another app and get my wife to migrate with me, so we can still have shared lists." *(Giờ phải tìm app khác và kéo vợ chuyển theo để còn danh sách chung.)* | AlternativeTo, Johannes Deml, 22/11/2026: https://alternativeto.net/news/2026/11/microsoft-is-replacing-its-to-do-with-planner-leaving-personal-users-without-an-option/ (Tier 1) | Người dùng To Do cá nhân | 1 like | P4, P8 |
| 17 | "I'm sick of having to constantly migrate from app to app." *(Phát ngán vì cứ phải chuyển hết app này sang app khác.)* | AlternativeTo, Jose4726, 24/11/2026 (link #16) (Tier 1) | Người dùng To Do (từng chạy từ Wunderlist sang) | 0 like | P4 Mệt vì chuyển app / sợ app chết |
| 18 | "Teams is one of the prime examples of why super apps are terrible, with a bloated, web app-like experience." *(Teams là ví dụ điển hình vì sao super app tệ: nặng nề, như web app.)* | Bình luận 9to5Mac, Nutmac, 19/11/2026: https://9to5mac.com/2026/11/19/microsoft-to-do-is-retiring-including-mac-and-ios-apps?extended-comments=1 (Tier 1) | Độc giả, nói về việc dồn To Do vào Planner/Teams | **14 like** | P3, P4 |
| 19 | "nothing really suits all the needs. And relying on many tools...will burn you out" *(Không công cụ nào đủ mọi nhu cầu; dựa vào nhiều công cụ sẽ làm bạn kiệt sức.)* | Hacker News "Ask HN: What's your favorite tool for planning your day?", immnn, 24/10/2021: https://news.ycombinator.com/item?id=28979602 (Tier 1) | Dân kỹ thuật, quay về sổ giấy | Thread 112 điểm | P3 Quá nhiều công cụ |
| 20 | "I'm sick of everyone trying to come up with a use case to get all my data in everyone's cloud so I have to pay a subscription fee" *(Ngán việc ai cũng tìm cớ đưa dữ liệu của tôi lên cloud để bắt trả phí thuê bao.)* | Hacker News "Local-first software", DataDaoDe, 05/07/2025: https://news.ycombinator.com/item?id=44473135 (Tier 1) | Dân kỹ thuật | Thread **883 điểm** | P5, P6 Cloud + subscription |

Trích dẫn bổ sung (tiếng Việt):

- "chờ trang tải hết 30 giây (nếu mạng ổn định)": Voz, duykhanh471, chê Notion chậm và dữ liệu không thuộc về mình. https://voz.vn/t/tai-sao-cac-phan-mem-productivity-nhu-notion-hay-trello-deu-rac.973142/ (Tier 1) · P6
- "không có phần mềm hoàn hảo, chỉ có phần mềm phù hợp nhu cầu": Voz, library(shiny), cùng thread trên (Tier 1)
- "Mọi thứ rối tung mà em không biết cách xử lý, cũng không thể chia sẻ cùng ai. Em tách biệt hoàn toàn với mọi người": Quỳnh Như (sinh 2001, nhân viên văn phòng TP.HCM, cùng lúc làm việc, làm luận văn thạc sĩ, học tiếng Hàn). Báo SGGP, 07/06/2025: https://www.sggp.org.vn/noi-lo-qua-tai-cong-viec-o-nguoi-tre-post798501.html (Tier 2) · P8
- "Mỗi khi bị burnout, em thường trốn trong nhà, không muốn gặp ai. Em cũng mất hứng thú học, dễ mất tập trung, mất bình tĩnh hơn trước một sự việc bình thường": Hải Quỳnh (sinh 1994, growth manager công ty công nghệ Hà Nội), SGGP (link trên) (Tier 2) · P8
- "Mình là người chọn đường đi, thì cơ thể là bạn đồng hành, phải biết hòa hợp thay vì vắt kiệt cả hai": Quỳnh Như, SGGP (Tier 2) · kết quả mong muốn

---

## Nhóm nỗi đau

Tần suất: số nguồn độc lập nhắc tới trong lượt nghiên cứu này (không phải tỷ lệ thị trường). Cường độ: 1–5, [Opinion] dựa trên mức cảm xúc trong lời người nói và hành vi kéo theo (bỏ app, huỷ gói).

| Mã | Tên nỗi đau | Tần suất | Cường độ | Cách xoay xở hiện tại | Trích dẫn đại diện |
|---|---|---|---|---|---|
| P1 | **Tội lỗi, xấu hổ khi mở app**: màu đỏ quá hạn, số đếm, streak gãy khiến người dùng né app | Cao: ≥8 nguồn (Reddit qua thứ cấp, MS Tech Community, DEV, hơn 6 indie app làm riêng cho nỗi đau này, Tiimo, Affine) | 4 | Bỏ app ("todo bankruptcy"), xoá sạch list, quay về giấy, đổi sang app "no-guilt" nhỏ (Cuppalist, CapyPlan, Lunelo, PlanHourly, Composed) | #1, #2, #3 |
| P2 | **Việc chưa xong không có chỗ đi**: hoặc dồn thành đống đỏ (Todoist, TickTick), hoặc biến mất khỏi tầm mắt (My Day của To Do reset nửa đêm) | Trung bình: 3–4 nguồn | 3 | Mỗi sáng dời lịch tay, Smart Schedule của Todoist, nút Suggestions của To Do | #6; Todoist từng nói "70% người dùng tích cực có ít nhất một việc quá hạn" (chỉ thấy trong snippet tìm kiếm, chưa kiểm chứng) |
| P3 | **App quá rối, quá nhiều tính năng, bản thân việc quản lý thành một việc nữa** | Cao: TickTick (Capterra/G2), OmniFocus, Teams/Planner, HN | 3 | Chọn app tối giản (Google Keep, To Do), giấy A4, plain text/Markdown | #5, #18, #19 |
| P4 | **Mất Microsoft To Do (30/06/2027), không có thay thế cho tài khoản cá nhân**, mệt vì cứ phải chuyển app | Rất cao trong 11–12/2026: hơn 15 bài báo, 3 diễn đàn | 4 (với người đang dùng) | Đang tìm: Todoist (có importer), TickTick, Any.do, Superlist, Apple Reminders, Super Productivity, Habitica | #11–#18 |
| P5 | **Giá thuê bao kiểu Mỹ quá cao** cho app cá nhân (Sunsama 16–20 USD/tháng, không có gói free) | Trung bình–cao | 3 | Chuyển sang Todoist free, TickTick free, bản free có giới hạn | #7, #20 |
| P6 | **Phụ thuộc cloud và mạng**: không có offline, chậm, dữ liệu không thuộc về mình | Trung bình: Sunsama roadmap 231 vote, HN 883 điểm, Voz | 3 | Obsidian/Markdown + Git, Super Productivity, Everdo, giấy | #9, #10, #20, Voz |
| P7 | **Bị ép dùng AI/Copilot**, không tin AI làm việc cần chính xác | Trung bình, tăng mạnh từ đợt khai tử To Do | 3 | Từ chối, đòi công cụ "đơn giản, tất định" | #13, #14; Register: "Not everything needs to be put into an AI/Copilot agent." |
| P8 | **Nhiều vai cùng lúc, mất cân bằng, kiệt sức**: công việc, học, gia đình chồng lên nhau; khó dừng nghĩ về việc sau giờ làm | Cao ở dữ liệu Việt Nam (khảo sát) và nhóm To Do dùng cho gia đình | 4–5 (đời sống), nhưng **ít khi gắn trực tiếp với app** | Viết nhật ký, nghỉ ngơi, ưu tiên theo mức quan trọng (SGGP); Sunsama shutdown ritual | SGGP; #15, #16 |

---

## Riêng: người dùng Microsoft To Do muốn gì ở app thay thế

Bối cảnh [Data, Tier 2]: Microsoft công bố 11/2026, To Do ngừng ngày **30/06/2027** trên Windows, Mac, iOS, Android, web. Việc chuyển sang Planner chỉ áp dụng cho tài khoản công việc/trường học, và **việc cũ không tự chuyển sang**. Tài khoản cá nhân, kể cả Microsoft 365 Personal/Family, **không có thay thế**. Microsoft hứa có công cụ export nhưng chưa có hướng dẫn. (The Register 19/11/2026; Windows Latest 19/11/2026; AlternativeTo 21/11/2026.)

Họ muốn gì (suy ra từ lời người dùng, [Data] với trích dẫn, [Opinion] với tổng hợp):

1. **App Windows native, nhanh, không phải web wrapper**: "fast, smooth, and native, not another WebView2 wrapper" (#11). Chê Teams/Planner "bloated, web app-like" (#18, 14 like). The Register: Planner thiếu app desktop native cho Windows/Mac, thiếu list group, in ấn, email list.
2. **Đơn giản, miễn phí, đủ dùng**: bendywire gọi To Do là app việc dễ dùng nhất từng dùng, khen Smart Due Date và chuyển list (Windows Latest diễn giải lời bình luận). Review: "the best free, simple task list for people who already use Outlook" (ClickUp review, Tier 3).
3. **Một "My Day" sáng nào cũng sạch**, nhưng **không làm mất dấu việc cũ**: My Day là tính năng được khen nhất, đồng thời gây bối rối khi danh sách trống (#6). → Cơ hội: bắt đầu ngày sạch, việc cũ trôi sang có chủ đích, nhẹ nhàng.
4. **Danh sách chung với gia đình**: #15 (dùng To Do để giữ gia đình ngăn nắp), #16 (phải kéo vợ cùng chuyển). [Opinion] Đây là điểm Snow Rise (local-first, cá nhân) **chưa đáp ứng**. Rủi ro: một phần người dùng To Do cá nhân cần chia sẻ list.
5. **Không AI ép buộc, không bị thu dữ liệu**: #13, #14, LR88 "I'm not giving MS access to my personal information".
6. **Chuyển dữ liệu dễ (importer)**: Todoist được khuyên số 1 nhờ "free official importer" (Akiflow blog, Tier 3). Jose4726 "sick of having to constantly migrate" (#17).
7. **Chắc chắn app sẽ còn sống**: chuỗi Wunderlist → To Do → khai tử làm mất niềm tin ("lack of integrity actually makes me less likely to buy your newest app", Simone Manganelli qua mjtsai.com). Trên HN: Todoist được tin vì "they never allow themselves to be bought".
8. **Tích hợp Outlook/flagged email**: lý do chính người dùng công việc giữ To Do. [Opinion] Snow Rise đi theo Google Calendar nên **không phục vụ nhóm sống trong Outlook**.

Hệ quả cho Snow Rise [Opinion]: điểm khớp mạnh nhất là native Windows, đơn giản, My Day/mục tiêu đầu ngày, không AI ép buộc, dữ liệu trên máy. Điểm lệch là list chung gia đình, Outlook, đồng bộ di động (To Do có trên iPhone/Android; Snow Rise 1.0 chỉ có Windows). Người chuyển từ To Do quen **miễn phí**, nên muốn họ trả tiền thì cần lý do rõ.

---

## Riêng: người dùng Việt Nam

[Data] Bối cảnh áp lực:
- Báo cáo ICC 2026 (211 phản hồi, công bố 26/09/2026, Hà Nội): **41,2%** thường xuyên căng thẳng vì công việc; **51,2%** khó ngừng nghĩ về công việc sau giờ làm; **62,8%** cho rằng khối lượng việc và deadline là nguồn áp lực. https://vietnamnet.vn/en/vietnam-workplace-survey-finds-over-40-frequently-stressed-by-work-2559543.html (Tier 2, mẫu nhỏ)
- Cốc Cốc Research và Việc Làm 24h (2026): **76,9%** người lao động sẵn sàng đánh đổi thu nhập để có môi trường làm việc lành mạnh; 56% chấp nhận giảm 1–10% lương; nhưng **40%** vẫn coi thu nhập ổn định là nền tảng quan trọng nhất. https://baovanhoa.vn/doi-song/gan-77-lao-dong-viet-san-sang-doi-luong-de-co-moi-truong-lam-viec-lanh-manh-202736.html (Tier 2)
- TS Phạm Thị Thúy (Học viện Chính trị KV II): "khoảng 60%-70% cá nhân cảm thấy mình đang bị burnout do áp lực công việc" (dựa trên chương trình cộng đồng, không phải khảo sát ngẫu nhiên). SGGP 07/06/2025 (Tier 2)

[Data] Người Việt dùng gì (Voz, Tinhte, qua bản tóm tắt đọc được):
- Thread Voz "[Hỏi] Phần mềm quản lí việc cần làm" (14/10/2021): người hỏi muốn thông báo hiện chi tiết lên màn hình desktop mà không phải rời chương trình đang dùng. Được gợi ý TickTick (được đánh giá đáng tin nhất), Microsoft To Do, Notion, Trello, Teams; nhiều người dùng giấy bút, Excel, ghi chú điện thoại. https://voz.vn/t/hoi-phan-mem-quan-li-viec-can-lam.409805/ (Tier 1) → **nhu cầu nhắc việc/widget trên desktop Windows có thật**.
- Thread Voz "Tại sao các phần mềm Productivity như Notion hay Trello đều rác?": chê Notion nặng, chậm, dữ liệu trên server, khó export; chê app Electron ngốn RAM; nhiều người dùng **Google Keep + "Cloud của tôi" của Zalo (miễn phí)**, Memos, Obsidian. Chỉ một người trả tiền (Obsidian Sync), và bị người khác chê là "phải trả phí". (Tier 1)
- Tinhte: TickTick là "công cụ nhắc việc được nhiều thành viên Tinhte đề xuất"; các điểm được nêu: đa nền tảng, widget Windows 10, Pomodoro; bản free bị giới hạn (Calendar view chỉ có ở bản trả phí, tối đa 9 list). Có bài "TOP 10 ứng dụng thay thế tốt nhất khi Microsoft khai tử To-Do vào năm 2027" → **sự kiện khai tử To Do có lan tới cộng đồng Việt**. Bình luận Tinhte không đọc được (403).
- Giá TickTick Premium trên App Store Việt Nam: **69.000đ/tháng, 639.000đ/năm** [Data, Tier 1]. App Store VN chưa đủ đánh giá để hiện điểm, một tín hiệu cho thấy lượng người trả tiền qua App Store VN còn nhỏ [Estimate].

[Opinion] Người Việt nói gì:
- Ngôn ngữ họ dùng là "quản lý công việc", "nhắc việc", "to-do list", "burnout", "kiệt sức", "quá tải", "rối tung", "vắt kiệt". **Không thấy ai nói "app làm tôi thấy tội lỗi"** trong nguồn tiếng Việt đọc được. Spiderum có bài về to-do list dài làm nản và làm thêm giờ "để đỡ tội lỗi", nhưng nội dung không đọc được (503).
- Nỗi đau tiếng Việt nằm ở **quá tải, nhiều vai, kiệt sức**, ít gắn với giao diện app. Câu "app không gây tội lỗi" có thể phải dịch thành lợi ích kiểu "nhẹ đầu", "không bị dí", "ngày nào cũng bắt đầu sạch".
- Thói quen **miễn phí là mặc định** (Keep, Zalo, To Do, TickTick free). Trả tiền chỉ thấy lẻ tẻ (Obsidian Sync, TickTick Premium). [Assumption] Mua một lần có thể hợp tâm lý ngại thuê bao hơn, nhưng chưa có bằng chứng trực tiếp.

---

## Jobs-to-Be-Done

**Chức năng**
- Khi bắt đầu ngày, tôi muốn chọn vài việc thật sự quan trọng từ nhiều nguồn (lịch, email, đầu) để biết hôm nay làm gì. (Sunsama Trustpilot: "pulls it ALL into one place that you look at right at the start of the day and you basically pick and plan what you will do that day")
- Khi một việc chưa xong, tôi muốn nó tự sang hôm khác mà không mất dấu và không phải dời tay từng việc. (#6, P2)
- Khi đang làm việc khác trên máy, tôi muốn ghi nhanh hoặc nhận nhắc việc ngay trên desktop mà không rời chương trình. (Voz 2021; widget TickTick được Tinhte khen)
- Khi mất mạng (đi tàu, máy bay), tôi vẫn muốn xem và thêm việc. (#9, #10)
- Khi app cũ bị khai tử, tôi muốn mang dữ liệu sang mà không mất gì. (#17; importer của Todoist)

**Xã hội**
- Giữ gia đình ngăn nắp, dùng chung danh sách với vợ/chồng. (#15, #16)
- Không bị coi là người "lười" hay "thất bại"; có cảm giác kiểm soát trước sếp và gia đình. [Assumption, suy ra từ P1/P8]

**Cảm xúc**
- Mở app thấy nhẹ nhõm, không bị trách. (#1, #2, #3, #4)
- Tối được dừng nghĩ về việc, biết việc dở đã có chỗ đi. (51,2% khó ngừng nghĩ về việc sau giờ làm; Sunsama shutdown ritual)
- Yên tâm dữ liệu là của mình và app sẽ không biến mất. (#17, #20, Voz)
- Cảm thấy đời mình cân bằng, không "vắt kiệt" thân thể. (SGGP)

---

## Bản đồ ngôn ngữ

| Loại | Tiếng Anh (nguyên văn) | Tiếng Việt (nguyên văn) |
|---|---|---|
| Vấn đề | "graveyard of good intentions", "the guilt is too much", "wall of red", "overdue", "emotionally heavy", "guilt trip in app form", "anxiety machines", "bloated, web app-like", "burn you out", "sick of having to constantly migrate" | "rối tung", "không biết cách xử lý", "burnout", "kiệt sức", "quá tải", "áp lực", "chờ trang tải hết 30 giây", "rác" (về Notion/Trello), "vắt kiệt" |
| Kết quả mong muốn | "clean slate", "measure my day by calm, not by checkmarks", "roll quietly to tomorrow", "carried over" (thay cho "overdue"), "fast, smooth, and native", "keep my family organized", "I can stop thinking about it" | "hòa hợp thay vì vắt kiệt", "chăm sóc bản thân", "đi được đường dài", "phù hợp nhu cầu", "đơn giản, sync nhanh" |
| Bực bội | "Do you actually hate your users?", "Not everything needs to be put into an AI/Copilot agent", "most expensive subscription", "no offline… massive downside", "I just paid for an annual sub" | "dữ liệu không thuộc về người dùng", "phải trả phí", "ngốn RAM" |

Gợi ý chữ cho Snow Rise [Opinion]: tránh "overdue/quá hạn", dùng "chuyển sang hôm sau", "còn dở từ hôm qua", "Thêm 3 ngày trước". Tiếng Việt nên nói về kết quả ("nhẹ đầu", "tối được nghỉ") thay vì nói về cảm giác tội lỗi, vì người Việt ít diễn đạt bằng chữ "tội lỗi".

---

## Nhu cầu chưa được đáp ứng

1. **App lập kế hoạch ngày, native Windows, local-first, giá rẻ**: Sunsama là cloud, không offline, 16–20 USD/tháng; To Do sắp chết; TickTick rối; Super Productivity miễn phí nhưng thiên về kỹ thuật. [Opinion] Đây là khoảng trống rõ nhất trong dữ liệu.
2. **Việc dở trôi sang có chủ đích**: nằm giữa "đống đỏ" (Todoist/TickTick) và "biến mất" (My Day của To Do). Chưa app lớn nào làm thành nguyên tắc mặc định.
3. **Ranh giới cuối ngày giữa việc và đời**: 51,2% người Việt được khảo sát khó dừng nghĩ về việc; Sunsama có shutdown ritual nhưng đắt và tiếng Anh.
4. **Phân mảng đời (channel) cho người làm nhiều công ty/dự án + gia đình**: dữ liệu cho thấy nỗi đau "nhiều vai" (SGGP, HN "relying on many tools… burn you out"), nhưng **không tìm thấy lời người dùng đòi cụ thể tính năng channel** [Data gap].
5. **Không AI ép buộc, AI là tuỳ chọn**: phản ứng mạnh với Copilot (#13, #14). Agent AI tuỳ chọn của Snow Rise khớp với thái độ này, miễn là không đẩy lên mặt tiền.
6. **Danh sách chung gia đình** (từ người dùng To Do): **Snow Rise chưa đáp ứng**.

---

## Bằng chứng phản bác

1. **Streak/gamification có người rất thích và sẵn lòng phản đối khi bị lấy mất.** Năm 2023 Fitbit bỏ Step Streak, hàng trăm bài phản đối kiểu "MAIN motivator"; Fitbit phải đưa lại sau "outpour of love for it" (techradar/piunikaweb qua kết quả tìm kiếm, Tier 2, không đọc được nguyên văn). Todoist Karma (streak, cấp độ) tồn tại từ 2013 tới nay. → Một nhóm đáng kể **muốn kỷ luật và trách nhiệm giải trình**, không muốn "calm".
2. **Thị trường "no-guilt planner" chật indie app nhưng ít lực kéo.** Cuppalist, CapyPlan, Lunelo, PlanHourly, Composed, Drift, Rollover Tasks đều kể cùng câu chuyện. Bài của founder Lunelo "I measure my day by calm, not by checkmarks" có **5 lượt xem, 0 upvote, 0 trả lời** trên Product Hunt. Chính founder thừa nhận bỏ streak là "sacrifices retention mechanisms". → "Không tội lỗi" là **câu chuyện của người làm app** nhiều hơn là thứ người dùng tự gọi tên khi đi mua [Opinion].
3. **Người bỏ app vì tội lỗi lại là người ít trả tiền.** Hành vi ghi nhận ở P1 là **bỏ app, quay về giấy**, chứ không phải tìm app khác để trả tiền. Nhóm ADHD có "nghĩa địa planner". [Opinion] Rủi ro: phân khúc đau nhất lại có tỷ lệ giữ chân và trả tiền thấp nhất.
4. **Người trả tiền cho "calm" (Sunsama) trả vì nghi thức và gom một chỗ, không phải vì "không tội lỗi".** Lời khen Sunsama tập trung vào "pulls it ALL into one place", "use every single day". Họ chịu trả 20 USD, nhưng là thu nhập phương Tây.
5. **Microsoft đã thử "clean slate" (My Day reset) và người dùng bối rối** (#6). Chỉ "quên đi" thôi chưa đủ; người dùng muốn **liên tục và kiểm soát**, không chỉ muốn nhẹ nhàng.
6. **Người Việt: miễn phí là mặc định, và không diễn đạt nỗi đau bằng "tội lỗi".** Không tìm thấy lời người Việt nói về guilt với app; 40% vẫn ưu tiên thu nhập ổn định; công cụ phổ biến là Keep, Zalo, To Do, TickTick free.
7. **Người dùng To Do muốn đơn giản và miễn phí, không đòi "calm philosophy".** Lý do họ ở lại To Do là miễn phí, đơn giản, tích hợp Outlook, đa thiết bị, list chung. Không ai nói "To Do làm tôi bình tâm".

---

## Khoảng trống dữ liệu

- **Reddit**: WebFetch và bộ lọc domain của WebSearch đều bị chặn. Không đọc được trực tiếp r/productivity, r/getdisciplined, r/ADHD, r/microsoft, r/Windows, r/Sunsama. Mọi trích dẫn Reddit là qua nguồn thứ cấp (Tier 3). **Thread r/microsoft về To Do (11–12/2026) chưa đọc được.**
- **Indie Hackers** (2 bài về guilt-retention): 403.
- **Tinhte** (TickTick, Top 10 thay thế To Do): 403, không đọc được bình luận. **Spiderum**: 503.
- **Facebook group Việt Nam**: không truy cập được. Không có dữ liệu về nhóm năng suất, Notion Việt, freelancer.
- **G2/Capterra review 1–3 sao** (TickTick, Sunsama, Todoist): Capterra 403; Trustpilot Sunsama chỉ có 4 review, không có review 1–3 sao. **Microsoft Store review của To Do: chưa lấy được.**
- **Mức sẵn lòng trả của người Việt** cho app năng suất cá nhân: không có số liệu. Mua một lần so với thuê bao ở VN: không có bằng chứng.
- **Nhu cầu "channel/mảng đời"**: không tìm thấy lời người dùng gọi tên trực tiếp.
- Con số "70% người dùng Todoist có việc quá hạn" chỉ thấy trong snippet tìm kiếm (Fast Company 2016), chưa xác minh.
- Không có upvote cho phần lớn trích dẫn; tín hiệu đồng tình yếu.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ**
- 🔴 **"Calm, không tội lỗi" chưa chứng minh được là lý do để trả tiền.** Bằng chứng mạnh nhất cho thấy người đau vì tội lỗi thì **bỏ app**, không mua app. Các indie app cùng định vị ít lực kéo (Lunelo 0 upvote). Định vị cần một móc chức năng đi kèm (native Windows, offline, gom lịch, thêm nhanh), không thể chỉ bán cảm xúc.
- 🔴 **Người Việt không gọi tên nỗi đau "tội lỗi".** Ngôn ngữ VN là "quá tải, kiệt sức, rối tung". Nếu marketing dùng chữ "không tội lỗi" ở thị trường Việt, rủi ro là không ai nhận ra mình trong đó.
- 🔴 **Người dùng To Do cá nhân quen miễn phí, cần đa thiết bị và list chung.** Snow Rise 1.0 chỉ Windows, local-first, không chia sẻ, nên sẽ chỉ hút được một phần nhỏ của làn sóng này.

**Cờ vàng**
- 🟡 Một nhóm lớn **muốn streak/kỷ luật** (Fitbit, Todoist Karma). Bỏ hẳn streak có thể mất nhóm này; cân nhắc thống kê nhẹ, tắt được.
- 🟡 "Clean slate" thuần tuý gây bối rối (My Day). Việc trôi sang phải **nhìn thấy được và có chủ đích**.
- 🟡 Cửa sổ To Do có hạn: từ nay tới 30/06/2027, và Todoist/TickTick/Any.do đã có importer.
- 🟡 Phản ứng chống AI ép buộc rất mạnh, nên agent AI của Snow Rise phải thật sự tuỳ chọn và không lên mặt tiền.
- 🟡 Dữ liệu khảo sát Việt Nam có mẫu nhỏ (ICC 211) hoặc không ngẫu nhiên (60–70% burnout).

---

## Nguồn (URL đầy đủ, tier, ngày đọc 06/12/2026)

| Nguồn | URL | Tier | Ngày nội dung |
|---|---|---|---|
| Windows Latest: To Do bị khai tử | https://windowslatest.com/2026/11/19/microsoft-is-killing-to-do-and-telling-you-to-choose-another-app-after-it-reportedly-paid-up-to-200-million-for-wunderlist-and-killed-it-for-to-do | 2 | 19/11/2026 |
| Windows Latest: "Do you actually hate your users?" | https://windowslatest.com/2026/11/22/do-you-actually-hate-your-users-people-are-fed-up-as-microsoft-keeps-killing-apps-they-love-from-mail-to-to-do-and-yours-could-be-next/ | 2 | 22/11/2026 |
| The Register: To Do → Done | https://www.theregister.com/personal-tech/2026/11/19/microsoft-to-do-will-soon-become-microsoft-done/5310973 | 2 | 19/11/2026 |
| AlternativeTo news + bình luận | https://alternativeto.net/news/2026/11/microsoft-is-replacing-its-to-do-with-planner-leaving-personal-users-without-an-option/ | 1 (bình luận) | 21–24/11/2026 |
| 9to5Mac + bình luận | https://9to5mac.com/2026/11/19/microsoft-to-do-is-retiring-including-mac-and-ios-apps?extended-comments=1 | 1 (bình luận) | 19/11/2026 |
| Michael Tsai blog (tổng hợp) | https://mjtsai.com/blog/2026/11/23/microsoft-retires-to-do-app/ | 2 | 23/11/2026 |
| Microsoft Tech Community: red overdue | https://techcommunity.microsoft.com/t5/microsoft-to-do/remove-red-overdue-date-from-recurring-tasks/m-p/3589301 | 1 | 11/01/2022 |
| Microsoft Q&A: My Day trống | https://learn.microsoft.com/en-us/answers/questions/5909135/task-display | 1 | 02/06/2026 |
| Akiflow blog: To Do alternatives 2027 | https://akiflow.com/blog/best-to-do-list-apps-windows-2027 | 3 | 2026 |
| ClickUp: review Microsoft To Do | https://clickup.com/learn/topic/task-management/tools/microsoft-to-do/ | 3 | 2026 |
| Sunsama roadmap: Offline mode (231 vote) | https://roadmap.sunsama.com/improvements/p/offline-mode-for-desktop-app | 1 | 06/2020–07/2026 |
| Carly: Sunsama review (trích Reddit/App Store) | https://www.usecarly.com/blog/sunsama-review/ | 3 | 29/09/2026 |
| Trustpilot Sunsama | https://ca.trustpilot.com/review/sunsama.com | 1 | 2024 |
| SingleFocus (trích r/productivity) | https://singlefocus.co/feeling-overwhelmed-to-do-list | 3 | không rõ |
| DEV: productivity apps → anxiety machines | https://dev.to/vaicurious/why-most-productivity-apps-slowly-become-anxiety-machines-57c1 | 2 | 18/05/2026 |
| Drift blog: to-do list guilt | https://suraj1074.github.io/Drift-Website/blog/todo-list-guilt.html | 3 | không rõ |
| Composed: the problem with overdue labels | https://staycomposed.pages.dev/blog/the-problem-with-overdue-labels | 3 | không rõ |
| Product Hunt: Lunelo "calm, not checkmarks" | https://www.producthunt.com/p/lunelo/i-measure-my-day-by-calm-not-by-checkmarks | 1 | ~06/2026 |
| Hacker News: Ask HN planning your day | https://news.ycombinator.com/item?id=28979602 | 1 | 24/10/2021 |
| Hacker News: Local-first software | https://news.ycombinator.com/item?id=44473135 | 1 | 05/07/2025 |
| Todoist Karma | https://todoist.com/karma | 1 | hiện hành |
| Fitbit Step Streak (qua kết quả tìm kiếm) | https://techradar.com/health-fitness/fitbit-responds-to-furious-fans-with-five-much-needed-app-fixes ; https://piunikaweb.com/2023/09/27/fitbit-app-step-streak-missing-or-not-showing-after-latest-update/ | 2 | 2023 |
| Voz: phần mềm quản lí việc cần làm | https://voz.vn/t/hoi-phan-mem-quan-li-viec-can-lam.409805/ | 1 | 14/10/2021 |
| Voz: Notion/Trello "rác" | https://voz.vn/t/tai-sao-cac-phan-mem-productivity-nhu-notion-hay-trello-deu-rac.973142/ | 1 | không rõ |
| Tinhte: trải nghiệm TickTick (chỉ snippet) | https://tinhte.vn/thread/trai-nghiem-ticktick-mot-cong-cu-nhac-viec-duoc-nhieu-thanh-vien-tinhte-de-xuat-p1.3135165/ | 1 (snippet) | không rõ |
| Tinhte: Top 10 thay thế To Do (chỉ tiêu đề) | https://tinhte.vn/thread/top-10-ung-dung-thay-the-tot-nhat-khi-microsoft-khai-tu-to-do-vao-nam-2027.4196814/ | 1 (tiêu đề) | 11–12/2026 |
| App Store VN: TickTick (giá VND) | https://apps.apple.com/vn/app/id966085870 | 1 | hiện hành |
| SGGP: quá tải công việc ở người trẻ | https://www.sggp.org.vn/noi-lo-qua-tai-cong-viec-o-nguoi-tre-post798501.html | 2 | 07/06/2025 |
| VietNamNet: ICC 2026 (41,2% căng thẳng) | https://vietnamnet.vn/en/vietnam-workplace-survey-finds-over-40-frequently-stressed-by-work-2559543.html | 2 | 26/09/2026 |
| Báo Văn hoá: 77% đổi lương lấy môi trường lành mạnh | https://baovanhoa.vn/doi-song/gan-77-lao-dong-viet-san-sang-doi-luong-de-co-moi-truong-lam-viec-lanh-manh-202736.html | 2 | 2026 |
| Spiderum (chỉ snippet, trang 503) | https://spiderum.com/bai-dang/PRODUCTIVITY-101-P2-1-To-do-list-hoan-toan-khac-b01 | 3 (snippet) | không rõ |
