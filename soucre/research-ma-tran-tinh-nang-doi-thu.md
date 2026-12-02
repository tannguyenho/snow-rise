# Ma trận tính năng của các app lập kế hoạch ngày

- **Nguồn:** trang sản phẩm, help center, bảng giá chính thức của Sunsama, Akiflow, Structured, Tiimo, Morgen, TickTick; tài liệu kiểm chứng Sunsama của repo `tannguyenho/wakeup`; review người dùng trên Capterra, Trustpilot, G2, Product Hunt và blog cá nhân (chỉ dùng cho phần khen/chê). URL đầy đủ ở mục 7.
- **Ngày lấy:** 02/12/2026.
- **Ticket:** [tannguyenho/snow-rise#3](https://github.com/tannguyenho/snow-rise/issues/3), thuộc map #1.
- **Câu hỏi:** các app lập kế hoạch ngày cùng phân khúc có những tính năng gì, và phần nền nào Snow Rise 1.0 không thể thiếu?

Đây là tài liệu tham khảo, chưa phải quyết định của Snow Rise. Tầm nhìn để đối chiếu nằm ở `context/CONTEXT.md`.

## 0. Cách đọc

- Mỗi ô có mã nguồn trong ngoặc vuông, ví dụ `[S6]`. Mã trỏ tới URL ở mục 7.
- ✅ có, theo nguồn chính thức. ◐ có một phần hoặc có điều kiện (gói trả phí, chỉ một nền tảng…). ❌ nguồn chính thức nói là không có. **?** = không tìm thấy trong nguồn chính thức đã đọc. **?** không có nghĩa là app không có tính năng đó.
- Thông tin từ bên thứ ba hoặc người dùng được ghi rõ là "(bên thứ ba)" hoặc "(ý kiến người dùng)".

## 1. Sáu app được khảo sát

| App | Định vị | Có trên Windows | Chạy offline | Giá (theo trang chính thức) |
|---|---|---|---|---|
| **Sunsama** | Lập kế hoạch ngày "calm", có nghi thức đầu và cuối ngày [S11] | ✅ App desktop Windows (và macOS, Linux) [S1][S10] | **?** Không thấy tài liệu chính thức nhắc tới offline | $22/tháng, hoặc $17/tháng nếu trả theo năm; dùng thử 14 ngày; không có gói miễn phí [S10] |
| **Akiflow** | Gom việc từ nhiều công cụ, timeblock nhanh bằng bàn phím [A7] | ✅ App desktop macOS và Windows [A2] | ✅ "Work offline… All changes will sync automatically once you're back online" [A2] | $34/tháng; trả theo năm thì trang ghi cả $19 và $12/tháng (giá khuyến mãi); dùng thử 7 ngày [A7] |
| **Structured** | Timeline trực quan cho cả ngày, mạnh trên di động [T2] | ❌ Không có app Windows; chỉ có Structured Web (beta, thiếu tính năng) [T1] | **?** | Miễn phí; gói Pro mở khoá lặp lại, nhập lịch, AI [T2] |
| **Tiimo** | Planner trực quan cho người neurodivergent (ADHD, tự kỷ) [I1][I4] | ◐ Chỉ có bản web, và web chỉ dành cho gói Pro [I1] | **?** | Bản miễn phí chỉ có trên iOS và Android; Pro trả theo tháng hoặc năm [I1][I3] |
| **Morgen** | Lịch kèm việc, AI Planner xếp lịch nhưng chờ người dùng duyệt [M1][M2] | ✅ Mac, Windows, Linux, iOS, Android, web [M1] | **?** | Pro $15/tháng nếu trả theo năm, $30 nếu trả theo tháng; dùng thử 14 ngày [M1] |
| **TickTick** | To-do list kèm lịch, Pomodoro, theo dõi thói quen [K2] | ✅ App Windows native: ghi nhanh, sticky note, widget [K1] | ◐ Một bài bên thứ ba nói có offline đầy đủ; không tìm thấy trang chính thức [X1] | Có gói miễn phí (ý kiến người dùng, [R8]) |

Ghi chú về lựa chọn app: Motion và Amie không được khảo sát. Morgen được chọn vì có app Windows thật và có AI Planner, gần với phần "lập kế hoạch" của Snow Rise. TickTick được chọn vì là app Windows native, phổ biến, có nhiều tính năng nền nhất, nên dùng làm mốc tham chiếu.

## 2. Ma trận (a): tính năng nền

| Tính năng nền | Sunsama | Akiflow | Structured | Tiimo | Morgen | TickTick |
|---|---|---|---|---|---|---|
| Tạo, sửa, xoá việc | ✅ [S12] | ✅ [A9] | ✅ [T2] | ✅ to-do list [I4] | ✅ [M1] | ✅ nhập ngày giờ bằng ngôn ngữ tự nhiên [K5] |
| Subtask, ghi chú | ✅ [S1] | ✅ subtask, mô tả, link, đính kèm [A3][A9] | ✅ subtask, notes [T2] | ◐ checklist do AI tạo [I4] | **?** | ✅ subtask có ngày và nhắc riêng [K5] |
| Khôi phục việc đã xoá | ✅ thùng rác giữ 7 ngày [S1][S13] | ◐ tìm kiếm cho xem việc trong thùng rác [A6] | **?** | **?** | **?** | **?** |
| Danh sách chờ (inbox, backlog) | ✅ backlog chia theo mốc "tuần sau", "tháng sau", "someday" [S9] | ✅ Inbox, Someday [A9][A5] | ✅ Inbox [T3] | ✅ to-do list chưa xếp giờ [I4] | ◐ danh sách việc kéo về từ các tích hợp [M1] | ✅ list, smart list Today / Next 7 Days [K5] |
| Nhắc việc, thông báo | ◐ không tự nhắc sự kiện, dùng thông báo của app lịch; có nhắc nghi thức [S1][S11] | ✅ [A2][A4] | ◐ có trên iOS và Android, **không** có trên web; tuỳ chỉnh thông báo cần Pro [T2] | ✅ iOS, Android, web; có nhắc theo giờ trong ngày [I2] | ◐ thông báo khi có việc hôm qua chưa xong [M2] | ✅ nhiều mốc nhắc, nhắc liên tục tới khi xong, nhắc qua email [K2] |
| Lặp lại | ✅ hằng ngày, ngày thường, hằng tuần (cách 1–8 tuần), hằng tháng, hằng năm; không có ngày kết thúc [S5][S13] | ✅ nhập bằng ngôn ngữ tự nhiên; sửa "chỉ lần này" hoặc "lần này và về sau" [A5] | ◐ chỉ có ở gói Pro [T2] | ◐ có routine, chi tiết không công bố [I1][I3] | **?** | ✅ tuần, tháng, năm, tuỳ chỉnh [K2] |
| Lịch, timebox (xếp việc theo giờ) | ✅ timebox lên lịch [S14] | ✅ time blocking [A8] | ✅ timeline là màn chính [T2] | ✅ timeline trực quan; xem ngày, tuần, tháng [I4][I5] | ✅ time blocking, Frames [M1][M3] | ✅ lịch năm, tháng, tuần, nhiều ngày; kéo để chỉnh thời lượng [K2] |
| Kết nối lịch ngoài (Google, Outlook…) | ✅ [S1] | ✅ đồng bộ hai chiều [A7] | ◐ chỉ nhập lịch, gói Pro [T2] | ✅ nhập Apple, Google, Outlook [I1] | ✅ rất nhiều nguồn, kể cả CalDAV [M1] | ✅ Google Calendar [K2] |
| Tìm kiếm | ✅ Ctrl+F, có bộ lọc [S1] | ✅ `/` hoặc Ctrl+F; tìm cả việc lẫn sự kiện, lọc và sắp xếp [A6] | **?** | **?** | **?** | **?** (không thấy trong các trang đã đọc) |
| Phím tắt, command palette | ✅ phím đơn (A, C, S, F…), Cmd/Ctrl+K, tự chỉnh được [S7] | ✅ Command Bar, trang cài đặt Shortcuts [A2][A4] | ◐ chỉ trên web (Q tạo việc, I thêm vào inbox…) [T7] | **?** | **?** | ✅ Ctrl, Shift để chọn nhiều việc [K4] |
| Ghi nhanh toàn cục (khi app không mở) | ✅ Global add task, chỉ có trên desktop [S7] | ✅ phím tắt toàn cục để hiện hoặc ẩn app; Capture từ trang web [A2] | ❌ không có app desktop [T1] | ❌ | **?** | ✅ Alt+Shift+A trên Windows [K1] |
| Cài đặt | ✅ giờ làm, ngưỡng khối lượng, thông báo, phím tắt [S13] | ✅ 12 nhóm, có Rituals, Notifications, Appearance [A4] | ✅ màu, layout, cỡ chữ, ngôn ngữ (một phần không có trên web) [T2] | ✅ màu, âm thanh, font, profile [I1] | ✅ tham số cho Planner [M2] | ✅ hơn 40 theme [K2] |
| Onboarding | ✅ 7 màn rồi "plan ngày đầu tiên"; bắt nhập ít nhất 1 việc [S13] | **?** | ✅ timeline có sẵn 2 việc mẫu "Rise and Shine" và "Wind Down" [T3] | **?** | **?** | ◐ bài hướng dẫn người mới trong help center [K5] |
| Xuất dữ liệu, backup | ✅ Settings > Export my data [S1] | **?** (ý kiến người dùng: không xuất được việc [R4]) | ✅ xuất JSON, backup và khôi phục [T5][T6] | **?** | **?** | ✅ tạo backup ở bản web [K3] |
| Widget, cửa sổ nhỏ trên desktop | ◐ menu bar [S14] | **?** | ✅ widget iOS và Android, web thì không [T2] | ✅ widget, Live Activities [I3][I5] | **?** | ✅ widget desktop, sticky note, cửa sổ mini [K1] |

## 3. Ma trận (b): tính năng nghi thức

| Tính năng nghi thức | Sunsama | Akiflow | Structured | Tiimo | Morgen | TickTick |
|---|---|---|---|---|---|---|
| Lập kế hoạch ngày có dẫn dắt | ✅ 5 bước: Process, Plan, Prioritize, Prepare, Publish [S11]; nay có thêm planning agent AI [S2] | ✅ Daily Planning: điểm lại hôm qua, xem inbox, chọn việc, hẹn giờ shutdown [A1] | ❌ không có nghi thức; AI chỉ có ở Pro [T2] | ◐ AI co-planner biến brain dump thành kế hoạch [I5] | ✅ AI Planner đề xuất, người dùng duyệt rồi mới "Schedule all" [M2] | ❌ không có nghi thức dẫn dắt |
| Giới hạn sức chứa, cảnh báo quá tải | ✅ thanh khối lượng vàng / đỏ [S6]; mặc định 8 giờ, vàng từ 75% [S13] | **?** | ✅ Energy Monitor: điểm năng lượng, xanh / cam / đỏ; chỉ trên di động [T4] | **?** | ✅ xếp theo sức chứa còn trống; cộng thêm 20% thời lượng cho "planning fallacy" [M2] | **?** |
| Dời việc (defer, rollover) | ✅ bước "What can wait?"; việc chưa xong tự rollover [S11][S1] | ✅ "defer non-urgent tasks" [A1] | ◐ kéo vào Inbox [T4]; Replan chỉ có trên iOS Pro [T2] | ✅ "Review today" cho dời việc chưa xong bằng một chạm [I2] | ✅ việc hôm qua chưa xong: dời ngay, xếp lại, hoặc bỏ khỏi lịch [M2] | **?** |
| Shutdown, tổng kết cuối ngày | ✅ "Today in review" rồi highlights, nút "Done for the day" [S3] | ✅ Daily Shutdown: xem việc đã xong, chấm điểm ngày, lên kế hoạch mai [A1] | ◐ chỉ có việc mẫu "Wind Down" [T3] | ✅ "Review today": dời việc rồi ghi mood; chỉ có trên iOS [I2] | **?** | ◐ Daily Review tóm tắt việc đã xong [K1]; có nhắc review hằng ngày [K2] |
| Review tuần, kế hoạch tuần | ✅ Weekly planning và Weekly review; review mặc định thứ Sáu 15:00 [S4] | ◐ có nhắc tới "Weekly Rituals" nhưng chỉ mô tả chi tiết phần hằng ngày [A1] | ◐ chỉ có màn xem tuần [T8] | ✅ nhắc "Review your week" vào Chủ nhật [I2] | ◐ Planner xếp trước tối đa 8 ngày; không có review [M2] | **?** |
| Mục tiêu (tuần, ngày) | ✅ weekly objectives [S4] | ✅ goal management [A1] | **?** | **?** | **?** | **?** |
| Cân bằng work / life | ◐ context "Personal" **không tính** vào khối lượng; review tuần có "How you spent your time" theo channel [S8][S4] | **?** | ◐ chia mức năng lượng của việc: thư giãn, trung tính, tốn sức [T4] | ◐ hướng tới đời sống (routine, thuốc, việc nhà) [I5] | ◐ Frames định sẵn khung cho từng loại việc [M3] | **?** |
| Suy ngẫm, cảm xúc | ✅ ô "Today was…", emoji vibe [S13] | ✅ chấm điểm ngày, reflection [A1] | **?** | ✅ mood check-in [I5] | **?** | **?** |
| Focus, timer | ✅ focus mode, timer, nhắc nghỉ [S14][S7] | **?** | ✅ focus timer [T9] | ✅ focus timer trực quan [I1] | ◐ Frame "deep work" [M1] | ✅ Pomodoro [K7] |
| Chuỗi ngày (streak), gamification | **?** | **?** | **?** | ✅ có streak [I3] | **?** | ✅ thống kê habit [K2] |
| AI hỗ trợ lập kế hoạch | ✅ [S2] | ✅ Aki [A7] | ◐ Pro, không có trên web [T2] | ✅ [I5] | ✅ [M2] | ◐ AI assistant tạo việc [K5] |

## 4. Windows và offline: tóm tắt

- **Có app Windows thật:** Sunsama [S1], Akiflow [A2], Morgen [M1], TickTick [K1].
- **Chỉ chạy trên trình duyệt:** Structured, bản web còn beta, thiếu thông báo và Energy Monitor [T1][T2]. Tiimo, bản web chỉ cho gói Pro [I1].
- **Offline:** chỉ Akiflow khẳng định chính thức là chạy offline rồi đồng bộ lại [A2]. TickTick có offline theo một bài bên thứ ba [X1]. Bốn app còn lại không có tài liệu chính thức về offline.
- **Hệ quả cho Snow Rise:** cả sáu app đều cần tài khoản đám mây và kết nối lịch ngoài. Không app nào trong nhóm "calm, trực quan" (Sunsama, Structured, Tiimo) vừa có app Windows native vừa chạy local-first. Đây là khoảng trống thật, nhưng cũng là lý do Snow Rise 1.0 phải tự lo phần backup (xem mục 6).

## 5. Người dùng khen và chê

Phần này là **ý kiến người dùng** trên các trang review, không phải thông tin chính thức. Nội dung được tóm tắt từ các trang tổng hợp review, chưa đọc từng review một.

**Sunsama**
- Khen: nghi thức sáng và tối giúp "switch off" đúng giờ; ít tính năng thừa ("just the right amount of bloat") [R3].
- Chê: giá cao và không có gói miễn phí. Có người nói 14 ngày dùng thử là quá ngắn cho một app cần tạo thói quen [R1][R2]. App di động yếu hơn desktop [R10].

**Akiflow**
- Khen: nhanh, dễ dùng, timeblock tốt, nhiều tích hợp [R4].
- Chê: giá $34/tháng; app di động hay lỗi, "làm cho có". Không xuất được việc. Có phàn nàn bị trừ tiền sau khi đã huỷ [R4][R5].

**Structured**
- Khen: timeline nhiều màu dễ nhìn, được người ADHD ưa chuộng; Pro rẻ [R6].
- Chê: lặp lại và tuỳ chỉnh thông báo nằm sau paywall, trong khi đó lại là hai thứ cần nhất cho routine (ý kiến từ blog bên thứ ba) [R6]. Đồng bộ với Apple Watch và widget đôi khi lỗi [R6].

**Tiimo**
- Khen: timer trực quan, routine từng bước, tuỳ chỉnh cảm quan (màu, âm thanh, font) [R7].
- Chê: giá cao so với bản miễn phí quá hạn chế; timer có lỗi; app nhắc đánh giá nhiều [R7].

**Morgen**
- Khen: AI Planner không tự xếp hay dời lịch khi chưa được duyệt; có bản Linux và Windows [R9].
- Chê: đồng bộ giữa di động và desktop đôi khi lỗi. AI Planner chỉ có trên desktop. App di động khoá sau gói trả phí [R9].

**TickTick**
- Khen: nhiều tính năng, lịch tốt, có gói miễn phí; có habit và Pomodoro [R8].
- Chê: giao diện rối, "overwhelming" vì quá nhiều thứ [R8].

**Mẫu chung:** chê nhiều nhất là **giá** và **app phụ yếu hơn app chính**. Khen nhiều nhất là **nghi thức giúp kết thúc ngày** (Sunsama) và **nhìn được thời gian** (Structured, Tiimo). App càng nhiều tính năng (TickTick) càng bị chê rối, khớp với nguyên tắc "Ít chữ" và "ít lựa chọn trên mỗi màn hình" của Snow Rise.

## 6. Tính năng nền gần như app nào cũng có: ứng viên bắt buộc cho Snow Rise 1.0

Đếm trên sáu app, chỉ tính ô ✅ hoặc ◐ có nguồn chính thức.

| # | Tính năng nền | Số app có | Ghi chú cho Snow Rise 1.0 |
|---|---|---|---|
| 1 | Tạo, sửa, xoá việc | 6/6 | Bắt buộc. Nên có Hoàn tác cho thao tác xoá (Sunsama có toast kèm UNDO [S13]). |
| 2 | Lịch theo giờ, timebox, kéo thả | 6/6 | Bắt buộc. Với Snow Rise, đây là Sun Arc. |
| 3 | Danh sách chờ (inbox, backlog) | 6/6 | Bắt buộc. Với Snow Rise, đây là Drift. |
| 4 | Cài đặt (giờ làm, giao diện, thông báo) | 6/6 | Bắt buộc. Tối thiểu: giờ bắt đầu và kết thúc ngày, ngưỡng sức chứa, bật / tắt thông báo. |
| 5 | Nhắc việc, thông báo | 6/6 (3 app chỉ một phần) | Bắt buộc, qua thông báo Windows. Sunsama không tự nhắc sự kiện và Structured web không có thông báo: đó là điểm yếu bị người dùng thấy. |
| 6 | Lặp lại | 5/6 (2 app chỉ một phần) | Bắt buộc ở mức đơn giản: hằng ngày, ngày thường, hằng tuần, hằng tháng. Mốc đời sống lặp lại (gym, bữa tối gia đình) là cốt lõi của Weekly Settle. |
| 7 | Subtask, ghi chú | 5/6 (1 app chỉ một phần) | Nên có, ít nhất là ghi chú. |
| 8 | Phím tắt, ghi nhanh toàn cục | Phím tắt: 4/6 có nguồn. Ghi nhanh toàn cục: 3/6 (Sunsama, Akiflow, TickTick), đều là app desktop | Bắt buộc với app Windows. `CONTEXT.md` đã có phím tắt ghi nhanh vào Drift. |
| 9 | Xuất dữ liệu, backup | 3/6 có nguồn | **Bắt buộc với Snow Rise**, dù chỉ nửa số app có: app chỉ lưu local thì hỏng máy là mất hết. Gợi ý: xuất JSON và tự backup, như Structured [T5][T6]. |
| 10 | Tìm kiếm | 2/6 có nguồn, 4 không rõ | Nên có. Tìm trên dữ liệu local thì rẻ. |
| 11 | Onboarding | 3/6 có nguồn | Nên có, ngắn. Sunsama bắt nhập ít nhất một việc [S13]; Structured có sẵn việc mẫu "Rise and Shine" và "Wind Down" [T3], gần với Morning Rise và Snow Path. |
| 12 | Khôi phục việc đã xoá | 1–2/6 có nguồn | Chưa phổ biến, nhưng nên có Hoàn tác thay cho thùng rác. |
| — | Kết nối lịch ngoài | 6/6 | **Mâu thuẫn với 1.0 chạy local.** Mọi đối thủ đều có, nên đây là kỳ vọng mặc định của người dùng. Cần một quyết định riêng: bỏ ở 1.0, hay chỉ nhập `.ics` một chiều. |

**Nghi thức phổ biến trong nhóm:** lập kế hoạch ngày (4/6 có dẫn dắt hoặc AI), tổng kết cuối ngày (5/6 ít nhất một phần), dời việc chưa xong (5/6), cảnh báo sức chứa (3/6: Sunsama, Structured, Morgen). Snow Rise đã có đủ bốn nghi thức trong concept. Điểm khác chỉ nằm ở cách làm, không nằm ở danh sách tính năng.

**Chỗ Snow Rise khác nhóm, kèm bằng chứng:**
- Không app nào đo **cân bằng work / life** như một chỉ số chính. Sunsama còn làm ngược lại: việc ở context Personal **không tính** vào khối lượng [S8], trong khi Snow Rise muốn đời sống ngang hàng công việc.
- Tiimo có **streak** [I3]. Snow Rise chủ ý không có streak (`CONTEXT.md` mục 5).
- Ngưỡng sức chứa: Sunsama mặc định 8 giờ, vàng từ 75% [S13]. Snow Rise chọn 6 giờ và chỉ nhắc nhẹ. Morgen cộng thêm 20% vào thời lượng ước tính [M2], một ý đáng cân nhắc cho thanh sức chứa.
- Shutdown của Akiflow có chấm điểm ngày [A1]; Snow Rise chỉ chấm cân bằng ở mức tuần (1–5).

## 7. Nguồn

**Sunsama (chính thức)**
- [S1] FAQ: https://help.sunsama.com/docs/faq/faq/
- [S2] Daily Planning: https://help.sunsama.com/docs/usage-guides/daily-planning/
- [S3] Shutdown and highlights: https://help.sunsama.com/docs/usage-guides/daily-highlights/
- [S4] Weekly Planning and Review: https://help.sunsama.com/docs/usage-guides/weekly-objectives/weekly-planning/
- [S5] Recurring tasks: https://help.sunsama.com/docs/usage-guides/tasks/recurring-tasks
- [S6] Planned and actual times: https://help.sunsama.com/docs/usage-guides/tasks/planned-and-actual-times
- [S7] Keyboard shortcuts: https://help.sunsama.com/docs/usage-guides/keyboard-driven-actions/keyboard-shortcuts
- [S8] Channels and contexts: https://help.sunsama.com/docs/usage-guides/channels-and-contexts
- [S9] Backlog: https://help.sunsama.com/docs/usage-guides/backlog
- [S10] Pricing: https://www.sunsama.com/pricing
- [S11] Daily planning and shutdown: https://www.sunsama.com/features/daily-planning-and-shutdown
- [S12] Getting started: https://help.sunsama.com/docs/getting-started
- [S13] Kiểm chứng Sunsama bằng Chrome, ngày 04/11/2026 (repo `tannguyenho/wakeup`): https://github.com/tannguyenho/wakeup/blob/main/docs/research/kiem-chung-sunsama-chrome.md
- [S14] Danh mục Usage Guides (timeboxing, focus mode, breaks, menu bar, analytics, archive): https://help.sunsama.com/docs/usage-guides

**Akiflow (chính thức)**
- [A1] Rituals: https://product.akiflow.com/help/articles/0805246-rituals
- [A2] Desktop App: https://product.akiflow.com/help/articles/0883150-desktop-app
- [A3] Task features: https://product.akiflow.com/help/articles/0006630-task-features
- [A4] Settings: https://product.akiflow.com/help/articles/7791811-settings
- [A5] Recurrent tasks: https://product.akiflow.com/help/articles/3380938-recurrent-tasks
- [A6] Searching tasks and events: https://product.akiflow.com/help/articles/4980981-searching-tasks-and-events
- [A7] Pricing: https://akiflow.com/pricing
- [A8] Time Blocking 101: https://product.akiflow.com/help/articles/3677363-time-blocking-101
- [A9] Bộ bài Task Management (tạo việc, Inbox, Today, subtask, bulk edit): https://product.akiflow.com/help/collections/8429656-task-management

**Structured (chính thức)**
- [T1] Nền tảng hỗ trợ: https://help.structured.app/en/articles/324738
- [T2] Tính năng Free và Pro theo nền tảng: https://help.structured.app/en/articles/1897986
- [T3] Getting Started: https://help.structured.app/en/articles/380546
- [T4] Energy Monitor: https://help.structured.app/en/articles/998530
- [T5] Xuất việc: https://help.structured.app/en/articles/333506
- [T6] Backup và khôi phục: https://help.structured.app/en/articles/1313282
- [T7] Structured Web và phím tắt: https://help.structured.app/en/articles/2050050
- [T8] Structured 4.0 (màn tuần, màn tháng): https://structured.app/blog/4-0
- [T9] Trang chủ ("your all in one focus timer"): https://structured.app/

**Tiimo (chính thức)**
- [I1] FAQ: https://www.tiimoapp.com/faq
- [I2] Notifications, Review today, Review your week: https://www.tiimoapp.com/faq/notifications
- [I3] Pricing: https://www.tiimoapp.com/pricing
- [I4] Product: https://www.tiimoapp.com/product
- [I5] Trang chủ: https://www.tiimoapp.com/

**Morgen (chính thức)**
- [M1] Pricing: https://www.morgen.so/pricing
- [M2] Plan your day using the Planner: https://www.morgen.so/guides/plan-your-day-using-the-ai-planner
- [M3] How to use Frames: https://www.morgen.so/guides/how-to-use-frames

**TickTick (chính thức)**
- [K1] TickTick for Windows: https://ticktick.com/windows
- [K2] Features: https://ticktick.com/features
- [K3] Data Backup and Import: https://help.ticktick.com/articles/7055781405648748544
- [K4] FAQ: https://help.ticktick.com/articles/7055792921664028672
- [K5] New User Guide: https://help.ticktick.com/articles/7054286604315131904
- [K7] Pomodoro: https://help.ticktick.com/articles/7055782025193586688

**Bên thứ ba (không phải nguồn chính thức)**
- [X1] Bài về app desktop TickTick, nói có offline: https://lifestack.ai/blog/ticktick-desktop-app

**Review người dùng (chỉ dùng cho mục 5)**
- [R1] Sunsama trên Capterra: https://www.capterra.com/p/145616/Sunsama/reviews/
- [R2] Sunsama trên Product Hunt: https://www.producthunt.com/products/sunsama/reviews
- [R3] Blog cá nhân dùng Sunsama: https://ashwinnarayan.com/post/sunsama-review/
- [R4] Akiflow trên Capterra: https://www.capterra.com/p/232035/Akiflow/reviews/
- [R5] Akiflow trên Trustpilot: https://ca.trustpilot.com/review/akiflow.com
- [R6] Structured: App Store https://apps.apple.com/app/structured-daily-planner/id1499198946 và review bên thứ ba https://habitbox.app/blog/structured-app-review
- [R7] Tiimo: Trustpilot https://ca.trustpilot.com/review/tiimo.dk và G2 https://www.g2.com/products/tiimo
- [R8] TickTick trên Capterra: https://www.capterra.com/p/170641/TickTick/reviews/
- [R9] Morgen trên G2: https://www.g2.com/products/morgen/reviews
- [R10] Review Sunsama (di động yếu hơn desktop): https://focuzed.io/blog/sunsama-review/

## 8. Giới hạn của tài liệu này

- Không dùng thử trực tiếp app nào ngoài Sunsama (dữ liệu Sunsama lấy từ [S13]). Mọi ô **?** là "không tìm thấy trong nguồn đã đọc".
- Giá đổi thường xuyên và khác theo khu vực. Chỉ dùng để so sánh tương đối.
- Phần khen / chê là tóm tắt từ các trang tổng hợp review, chưa đọc từng review và chưa đếm tần suất.
