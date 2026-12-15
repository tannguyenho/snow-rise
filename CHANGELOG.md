# Changelog

Milestone chính của dự án, mới nhất ở trên. Thêm một mục khi có commit lớn; thay đổi nhỏ xem `git log`.

## 2026-12-15 · Vẽ Thùng rác trên Subframe (#127)

- Canvas Cài đặt có 5 page Thùng rác: có việc, trống, Chi tiết việc chỉ đọc, đã khôi phục (toast), 960 thu thanh trái. Dữ liệu theo `design/DU-LIEU-MAU.md` mục 6.3 và 12. Kiểm ở 1440, 1280, 960.
- Component mới `_SF_SettingsTrash` (root `_MC_SettingsSection`, đặt trong `_TP_Home` cạnh `_SF_SettingsNav` theo khung Cài đặt của #128). `_SF_TaskDetail` thêm state `trashed`. Hai page Thùng rác cũ của canvas Lưu trữ chuyển sang Draft.

## 2026-12-15 · Vẽ Cài đặt: khung chung và mục Channel trên Subframe (#128)

- Khung Cài đặt mới theo FR-CD-02: `_TP_Home` với thanh trái `_SF_AppSidebar` (thêm `settings-collapsed` cho cửa sổ dưới 1304), cột mười mục `_SF_SettingsNav` (Thùng rác là một mục) và `_MC_SettingsSection` làm khung nội dung của mỗi mục. `_TP_SettingsLayout` (dạng lớp phủ) lỗi thời.
- Canvas "Cài đặt" có 13 page Quản lý channel và Xoá channel: danh sách, rê chuột, thêm, tên trùng, đổi tên, đổi màu (12 màu), sắp thứ tự, còn một channel, xoá kèm chọn channel nhận, channel chưa có việc, 1280 và 960 tự thu thanh trái. Kiểm ở 1440, 1280, 960. Hai page Context & channel cũ chuyển sang canvas Draft.
- Component mới: `_MC_SettingsSection`, `_MC_ChannelRow`, `_SF_SettingsChannel`, `_SF_ChannelColorPicker`, `_SF_DeleteChannelDialog`; `apps/docs/ARCHITECH-COMPONENT.md` cập nhật theo.

## 2026-12-15 · Vẽ popup Thêm việc trên Subframe (#125)

- Canvas "Thêm việc" có 9 page mở từ màn Hôm nay: trống, đang gõ, Kế hoạch lấy theo việc trùng tên, chọn ngày, chọn Kế hoạch, chọn channel, chọn mục tiêu, chọn ưu tiên, hỏi bỏ việc đang viết. Kiểm ở 1440, 1280, 960. Hai page cũ "Overlay · Thêm task" chuyển vào Draft.
- `_MC_AddTaskPopup` đủ năm chip theo FR-VIEC-01 (Ngày, Kế hoạch, Channel, Mục tiêu, Ưu tiên), vẽ được menu mở của từng chip và dòng "Bỏ việc đang viết?". Thêm `_MC_GoalDropdown`. `_MC_DurationDropdown` theo 16 mức FR-VIEC-09, mặc định 30p, bỏ "Bỏ chọn"; `_MC_DateDropdown` có sáu ngăn Lưu trữ, không chọn ngày đã qua; `_EL_StaticMenu` thêm màu mức ưu tiên. `_SF_AddTaskPopup` có chín state.
- `design/DU-LIEU-MAU.md` thêm mục 9.6 Popup Thêm việc; `apps/docs/ARCHITECH-COMPONENT.md` cập nhật theo.

## 2026-12-15 · Vẽ Hôm nay: danh sách, dòng việc và hiện ké (#123)

- Canvas Hôm nay theo FR-HN: ⏸ đang chạy thành chữ trung tính (sửa ở `_EL_TimerButton`, áp mọi page); chỗ thả là vạch (`_SF_DropPlaceholder`), dòng gốc mờ tại chỗ, khối hiện ké là một mốc; phím T đưa việc ra ngay dưới khối. Page mới: Rê lên dòng việc, Chưa có mục tiêu, Đổi Kế hoạch. Sửa Kéo đổi chỗ, Phím T, Kéo vào Lưu trữ, Đã dời vào hôm nay. Kiểm ở 1440, 1280, 960.
- `_MC_TaskCard` thêm prop hovered, `_SF_TaskCard` thêm state hovered, `_SF_DurationMenu` thêm state planned-row (nhãn Kế hoạch). `hom-nay.md` sửa dòng phím T còn ghi "giữ vị trí"; `VISUAL-DIRECTION.md` bỏ chip lớn cạnh tiêu đề ngày.

## 2026-12-15 · Vẽ khung cửa sổ trên Subframe (#114)

- Canvas "Khung cửa sổ" có 8 page: hai thanh mở, người dùng thu hai thanh, 1280 tự thu thanh trái, 960 tự thu hai thanh, 960 thanh trái dạng phủ, 960 thanh bên dạng phủ, Tập trung, hai toast chồng nhau. Kiểm ở 1440, 1280, 960.
- Chiều rộng component khớp công thức FR-WIN-42: `_SF_AppSidebar` 192 (dải 56), `_SF_RightSidebar` 320 (dải 48). `_SF_RightSidebar` thêm bộ tab của màn Lịch và màn Lưu trữ (giá trị `-screen`); `_MC_Tabs` hẹp lại để năm tab vừa 320.
- `_TP_Home`: lớp overlay nằm dưới khối – □ ×. `_SF_AppToolbar`: mép phải chừa chỗ cho khối – □ ×, thêm context focus cho màn Tập trung. Doc của `_SF_Toast` ghi cách chồng toast; `apps/docs/ARCHITECH-COMPONENT.md` cập nhật theo.

## 2026-12-15 · Khung app Tauri chạy được (#87)

- `apps/` có app Tauri 2 chạy được: workspace Cargo (`crates/core`, `src-tauri`), Vite ba trang cho ba cửa sổ (chính, widget, Thêm việc nhanh; cửa sổ phụ tạo khi cần, đóng thì ẩn), identifier `io.github.tannguyenho.snowrise` (ADR app 0007), single instance.
- Cửa sổ chính không thanh tiêu đề, nhỏ nhất 960×600, khối nút – □ × tự vẽ và vùng kéo. Mỗi cửa sổ một capability; test Rust xác nhận command không khai bị từ chối. CSP chỉ nạp tài nguyên đóng gói. Bản cài NSIS theo user.

## 2026-12-15 · Chốt chuyển động chung và các rule design đã duyệt (#111)

- `DESIGN-GUIDELINE.md` mục Chuyển động: thang 120 / 200 ms (240 ms cho việc đi xa sang nhóm đã xong), ba đường easing, bảng từng chuyển động kèm hành vi khi Windows tắt hiệu ứng; chờ 500 ms trước khi việc xuống nhóm đã xong, chỗ thả là vạch, ⏸ đứng yên. Thêm ngoại lệ chip channel (tên object-primary, #47), icon Mới tạo của mục tiêu là vòng nét đứt (#47), Heading 2 cho số giờ ở onboarding (#122). `TEMPLATE-RULE.md`: `_TP_` được lấy `_SF_` làm nội dung mặc định của slot (#113). Trên Subframe: `_EL_GoalStatus` đổi vòng Mới tạo sang nét đứt, doc DESIGN-GUIDELINE và TEMPLATE-RULE đồng bộ theo repo.

## 2026-12-15 · Phạm vi màn ở bản 0.1: phần thuộc lát sau ẩn hẳn (#112)

- [ADR-0040](docs/adr/0040-phan-thuoc-lat-sau-an-han-moi-lat-bat-phan-cua-minh.md): mỗi lát build trọn màn của mình, phần thuộc lát sau ẩn hẳn, không disable; bước trôi vào Drift tắt ở 0.1, bật ở 0.2 với số ngày bị hoãn đếm từ ngày 0.2 chạy lần đầu. Bảng phần ẩn ở `planning/phien-ban.md`.

## 2026-12-15 · Vẽ Splash và onboarding trên Subframe (#122)

- Canvas Onboarding có 16 page theo FR-OB: Splash; Giới thiệu và ba trạng thái rê lên card; Chọn giờ làm việc (thường, đang kéo); Kết nối lịch (chưa kết nối, đang chờ trình duyệt, đã kết nối, thiếu quyền); Kết nối agent (đang dò, đã tìm thấy, chưa cài, chưa đăng nhập, cần cập nhật). Kiểm ở 1440, 1280, 960 và 960 × 600.
- Component mới: `_EL_IntroCard`, `_EL_StepDots`, `_EL_WorkHoursSlider`, `_MC_ConnectStatus` (khối dò dùng chung), `_SF_Splash` và bốn `_SF_Onboarding…`. `_TP_Onboarding` thành khung cửa sổ có vùng kéo và nút cửa sổ, bỏ Header. `_EL_RangeSlider` thêm trạng thái đang kéo.
- Page onboarding cũ chuyển sang canvas Draft; `_SF_OnboardingStep`, `_SF_WelcomeHero`, `_SF_WorkHoursRange` chuyển vào folder Draft. `apps/docs/ARCHITECH-COMPONENT.md` cập nhật theo.

## 2026-12-15 · Kết quả prototype dời việc, kéo việc và chip bấm giờ (#115, #116, #123)

- Việc tới hạn hôm nay không trôi vào Drift (FR-DRIFT-26); lần bỏ lỡ tính theo ngày của quy tắc lặp; khối hiện ké là một mốc, việc mới hiện ké chen theo tuổi (FR-HN-14, 15, 16, 20); nhóm đã xong không kéo đổi chỗ; kéo đổi chỗ có Ctrl+Z (FR-VIEC-54); kéo việc dở về cột cũ thì Hoàn thành (FR-BL-12); thả lên tiêu đề ngăn đang mở vào cuối ngăn (FR-DRIFT-14); bỏ chip bấm giờ cạnh tiêu đề ngày, ⏸ chữ trung tính thay nền xanh lá. Test TC-HN-40, 41, TC-DRIFT-44, 45, TC-BL-63.

## 2026-12-15 · Cách app co lại khi cửa sổ hẹp (#110, ADR-0039)

- Cửa sổ hẹp là lúc làm việc cạnh app khác: vùng chính luôn đọc được trọn, phần ngày của Hôm nay rộng tối thiểu 600. Dưới 1304 app tự thu thanh trái, dưới 1168 thu cả thanh bên, chung cho mọi màn có thanh bên; tự thu không đổi cài đặt của máy. Bấm icon trên thanh đang bị tự thu thì thanh mở dạng phủ.
- Cột mục tiêu giữ rộng cố định. Bảng: cột tối thiểu 280, giãn đều. Lịch không tự đổi kiểu xem. Popup giới hạn chiều cao theo cửa sổ, nội dung cuộn bên trong.
- Ba mốc chụp kiểm cho ticket vẽ: 960, 1280, 1440. `DESIGN-GUIDELINE.md` mục Bố cục ghi đủ số đo; PRD mục 5.1 tóm tắt.
- Ghi vào features/tests ở #148: FR-WIN-42 đến 47 (`windows.md` mục 3.4, mục Cửa sổ hẹp), FR-HN-01, 02, FR-BL-03, 16; test TC-WIN-33 đến 37, TC-HN-39, TC-BL-61, 62. Điểm suy ra 25–33 của `windows.md` đã duyệt ở #148; điểm 25 (icon trên dải thanh trái đang bị tự thu vẫn đổi màn, chỉ nút mở rộng mới mở dạng phủ) theo đề xuất.

## 2026-12-15 · Bộ dữ liệu mẫu dùng chung cho design (#109)

- `design/DU-LIEU-MAU.md`: một tuần dùng thật trong tuần tham chiếu 07–13/12/2026, hôm nay T4 09/12 10:40, cụ thể hoá MAU-TUAN. Bốn channel (Công việc, Cá nhân, Dự án Hoa Sen, Sức khoẻ), năm mục tiêu đủ ba trạng thái, ba series, việc ở bốn trạng thái kèm việc dở, quá hạn, hiện ké, lần bỏ lỡ; bước, bản ghi thời gian, khung giờ, sự kiện Google, sáu ngăn Lưu trữ, thùng rác, bốn cuộc trò chuyện với agent, lịch chạy, ghi nhớ.
- Tính sẵn cho từng màn: thứ tự danh sách hôm nay, tổng Kế hoạch / Thực tế từng ngày và từng mục tiêu, khung giờ tạm theo FR-BL-28, kết quả tìm kiếm, nên page ở màn nào cũng ra cùng con số.

## 2026-12-15 · Bộ design token sáng và tối theo Snow Luxe tiết chế (#108)

- Mọi cặp chữ / nền đạt WCAG 2.2 AA ở cả sáng lẫn tối. Ở chế độ sáng làm đậm bậc 11 của Red, Orange, Amber, Green, Blue, brand và bậc 9–11 của brand, Red, Green (chỉ đổi độ sáng, giữ sắc); chỉnh nhẹ Gray 10, Gray 11. Nút đặc giữ chữ trắng, cam brand sáng thành #d14000, tối giữ #ea580c. Bảng mã gốc và mã đã chỉnh, bảng số đo ở `design/DESIGN-TOKEN.md`.
- Không đặt chữ lên bg-warning (chế độ tối chỉ 1,4:1); chữ cảnh báo dùng object-warning trên bg-warning_subtle.
- `DESIGN-TOKEN.md` thêm cụm Chữ, Bo góc, Bóng, Viền; `DESIGN-TOKEN-RULE.md` thêm mục Chỉnh một bậc của tầng 1 hoặc 2. Trên Subframe: theme cập nhật, xoá 6 token channel đỏ (chỗ đang dùng chuyển sang pink), ba doc DESIGN-TOKEN, DESIGN-TOKEN-RULE, DESIGN-GUIDELINE đồng bộ theo repo.

## 2026-12-15 · Chốt định hướng hình ảnh: Snow Luxe tiết chế (#107)

- Dựng thử màn Hôm nay theo hướng F · Snow Luxe trên canvas Subframe "Định hướng hình ảnh", hai bản: đầy đủ (khối nổi bo 28, nút viên thuốc) và tiết chế. Chọn bản tiết chế: giữ thang bo góc 4/8/12/16, bố cục phẳng chia bằng kẻ 1 px, serif Fraunces Soft cho một tiêu đề lớn mỗi màn, một điểm cam mỗi màn.
- `design/VISUAL-DIRECTION.md` ghi lý do, tone & voice, inspiration, reference, shape, pattern. Chip bấm giờ cạnh tiêu đề ngày còn chờ chốt ở spec Hôm nay.
- `DESIGN-GUIDELINE.md` mục Chữ: hai họ font, thêm token Display (Fraunces Soft 40/48). Trên Subframe: thêm custom font Fraunces Soft (400, 600) và token Display; doc DESIGN-GUIDELINE đồng bộ lại theo repo.

## 2026-12-15 · Kế hoạch design và build tới 1.0 (ADR-0038)

- Bản 1.0 build thật theo lát dọc: lát đầu là Onboarding → Hôm nay với dữ liệu trên máy, mỗi lát là một bản `0.MINOR.0`, mỗi ticket build ra một bản patch. Mỗi màn vẽ trên Subframe (đủ trạng thái, người dùng duyệt) rồi mới build. Các lát ở `planning/phien-ban.md`.
- Prototype chỉ để trả lời một câu hỏi: ba prototype logic (dời việc, bấm giờ, kéo việc giữa ngày và Lưu trữ) và bốn spike Tauri (OAuth Google, khay, dò Claude Code, widget nổi).
- ADR-0001 thêm ghi chú: giữ dấu xoá khi có đồng bộ; ID tất định cho instance của series.

## 2026-12-14 · Quét tài liệu theo tên hiển thị của #100 (#103)

- 11 cụm cũ vào `docs/agents/cum-da-bo.md`; sửa 140 chỗ ở `features/`, `tests/`, PRD, SRS: "+ Thêm bước", "Phím bấm giờ", "Hiện việc đang bấm giờ khi rời Snow Rise", "Chọn bản sao lưu…", "Hết giới hạn dùng tới 14:30", "Cuộc này đầy 42%" và "làm mới 14:30", "Mở vào màn", "phần mềm khác", "vì Snow Rise đã thoát", channel mẫu "#Cá nhân".
- FR-AG-12 (danh sách `/` không tiêu đề, trống thì "Chưa có dữ liệu"), FR-AG-14 (bỏ số token), FR-AG-15 (effort chữ Việt, icon thay nhãn), FR-AG-45 (khối đề xuất "Opus · Trung bình"); TC-AG-13, 15, 45 theo. Sửa thêm `UX-WRITING.md` mục Thông báo, glossary **Đang lọc · Bỏ lọc**, `apps/docs/database.md`.
- Điểm suy ra: `du-lieu.md` điểm 31 (file xuất cũng gọi là "bản sao lưu") đã duyệt; `agent.md` điểm 57 (ánh xạ mức effort, mức lạ hiện nguyên tên) đã duyệt ở #103.

## 2026-12-14 · Tên hiển thị cho chữ tiếng Anh còn sót (#100)

- Subtask trên giao diện là "bước" ("+ Thêm bước"); timer là "bấm giờ", chỉ dùng như động từ ("Phím bấm giờ"). Luật ba chữ tiếng Anh của ADR-0037 giữ nguyên.
- Chữ kỹ thuật không có tên mới, gọi tên vật hoặc viết lại câu: công tắc "Hiện việc đang bấm giờ khi rời Snow Rise" (widget), "Chọn bản sao lưu…" (file), "Hết giới hạn dùng tới 14:30" và "làm mới 14:30" (quota, reset), "Cuộc này đầy 42%" (context, bỏ số token), danh sách `/` không tiêu đề (skills), "Mở vào màn", "phần mềm khác", "vì Snow Rise đã thoát" (app). Effort: Thấp, Trung bình, Cao, Rất cao, Tối đa, có icon thay nhãn; tên model giữ nguyên. Channel mẫu "#Cá nhân" thay "#personal".
- `design/.rules/UX-WRITING.md` thêm hai dòng tên hiển thị và bảng chữ kỹ thuật; glossary **Chế độ tập trung**, **Widget nổi**, **Subtask**; ghi chú ADR-0037. Thêm 11 cụm cũ vào `docs/agents/cum-da-bo.md` và quét `features/`, `tests/`, PRD, SRS ở ticket kế tiếp.

## 2026-12-11 · Quét câu chữ features/ và tests/ theo UX-WRITING (#99)

- Ba lời nhắc mới ở FR-TB-09, 11, 13 (dòng 1 Nhắc cuối tuần là "Nhìn lại tuần 07 – 13/12"); lời nhắn tổng kết FR-TB-15 xưng "mình"; thông báo kết quả lượt agent (FR-AG-52) là chữ cố định theo giọng agent: "Mình xong rồi · n thay đổi", "Mình cần bạn trả lời"; lượt theo lịch thất bại báo đủ hai ý: "Mình chưa chạy được «Kế hoạch sáng»" / "Hết quota tới 14:30 · Mở cuộc để thử lại".
- Tập trung khi hết việc: "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn"; widget nổi chỉ hiện dòng 1. "Snow Rise xin chào" bỏ chấm than; câu dẫn màn Giới thiệu bỏ "Mình sẽ" vì app không xưng.
- Tên hiển thị: câu gợi ý "Dọn Lưu trữ", khối Đã thay đổi ghi "Lưu trữ", nhật ký ghi "Tách khỏi việc lặp". Harness (mục 3.3, FR-AG-06) đưa luật giọng agent và bảng tên đọc từ nhóm `ten` của file ngôn ngữ. FR-OB-28, 29 và `onboarding.md` mục 3.10 theo ADR app 0013; TC-OB-24 kiểm tham chiếu hỏng, vòng và build.
- Dòng "câu chữ cuối do #25 chốt" ở đầu các file thành "đã soát theo UX-WRITING". Chữ tiếng Anh còn lại trên giao diện (subtask, widget, timer, quota, context, reset, file, skills) chờ đặt tên ở #100. Mọi điểm suy ra đã duyệt 11/12/2026 ở #99. `UX-WRITING.md` mục Thông báo ghi rõ thông báo kết quả lượt agent là chữ cố định theo giọng agent.

## 2026-12-11 · UX writing và tên hiển thị tiếng Việt (#25)

- Giao diện thuần Việt; tên hiển thị tách khỏi thuật ngữ chuẩn: việc (không "task"), Lưu trữ (Drift, giữ tên), khung giờ (timebox), "lặp" thay danh từ series, Giữ lại / Cho qua (Keep / Let go); chỉ giữ tiếng Anh "channel" và "agent". Agent không có tên riêng, xưng "mình", gọi "bạn" ([ADR-0037](docs/adr/0037-giao-dien-thuan-viet-ten-hien-thi-tach-thuat-ngu.md)).
- `design/.rules/UX-WRITING.md` (mới): bảng tên hiển thị, giọng của app (không xưng, không chấm than, không emoji, không đếm việc chưa xong), giọng của agent, ba lời nhắc viết lại, năm khoảnh khắc được dùng ẩn dụ. Mục Giọng văn của `DESIGN-GUIDELINE.md` trỏ sang file này.
- File ngôn ngữ là YAML chia theo màn trong `apps/locales/`, tên khái niệm ở `chung.yaml` gọi qua `$t(ten.…)`, comment ghi ngữ cảnh, script build ra JSON cho frontend, Rust và harness (ADR app 0013, `apps/docs/file-ngon-ngu.md`).
- Rule đặt tên màn theo mục đích chỉ áp cho màn đi theo luồng; sáu màn chính giữ tên nơi (CLAUDE.md gốc). Glossary ghi tên hiển thị ở **Việc**, **Channel**, **Drift**, **Keep / Let go**, **Series**, **Instance**, **Timebox**, **Trợ lý AI**; PRD mục 11. Quét `features/`, `tests/` ở ticket viết tài liệu.

## 2026-12-10 · Viết hợp đồng MCP local (#95)

- `docs/product/mcp-local.md`: 21 tool (9 đọc, 11 ghi, `ask_user`), mỗi tool có mô tả tiếng Anh gửi mô hình, tham số, kết quả, luật, lỗi kèm mã ổn định, ví dụ, nhãn tiếng Việt của dòng đang chạy; dạng lỗi chung (`items_rejected` kèm từng đối tượng); kênh named pipe theo SID, token theo lượt và các trường hợp bị từ chối; 25 điểm suy ra, đã duyệt hết theo đề xuất.
- `features/agent.md`: thêm FR-AG-55 (kênh và xác thực), FR-AG-56 (hợp đồng chung); sửa FR-AG-06, 26, 28, 29, 31, 32, 35, 45 và mục 3.3, 3.10, 3.11, 3.12, 3.16 theo #24; thêm điểm 55, 56. `tests/agent.md`: dùng tên tool thật, thêm TC-AG-55 đến 59. Quét con trỏ "#24" và luật giờ bận ở các nhóm Bảng và lịch, Drift, Dữ liệu, Lịch Google, Mục tiêu, Việc, Hôm nay, PRD, SRS; FR-VIEC-60 áp cả việc agent tạo.

## 2026-12-10 · Chốt hợp đồng MCP local (#24)

- Tool chia theo việc người dùng giao cho agent, khoảng 20 tool; một tool đọc trả đủ một khoảng ngày cho việc lập kế hoạch; tool ghi nhận nhiều đối tượng, một lời gọi được hết hoặc không gì; giờ địa phương, UUID đầy đủ; MCP thuần, `mcp-local.md` là nguồn duy nhất. Agent không chạy timer, không nhân bản, không xoá mục tiêu ([ADR-0033](docs/adr/0033-hop-dong-mcp-local-tool-theo-viec-ghi-hang-loat.md)).
- Ba giới hạn cứng là không có tool; tiến trình chính chỉ nhận lệnh có trong hợp đồng ([ADR-0034](docs/adr/0034-gioi-han-cung-cua-agent-la-khong-co-tool.md)). Lịch chạy chỉ được tạo hay sửa khi người dùng bấm [Tạo lịch] ([ADR-0035](docs/adr/0035-lich-chay-chi-tao-khi-nguoi-dung-bam.md)). Agent không có WebFetch ([ADR-0036](docs/adr/0036-agent-khong-co-webfetch.md)).
- Named pipe chỉ user hiện tại mở được, không cổng mạng nào; token theo lượt, cấu hình MCP truyền bằng chuỗi, không ghi file (ADR app 0012). SRS CLD-07, SAFE-05, GC-09 (agent chỉ xếp chồng giờ bận khi người dùng yêu cầu); PRD mục Agent; glossary **Trợ lý AI**, **MCP local**, **Lịch chạy**; ghi chú ADR-0006, 0024, 0025, 0026, ADR app 0002. Sửa theo: FR-AG-04, 27, 45, TC-AG-05, 27, 45, TC-SRS-22. Viết `mcp-local.md` và quét phần còn lại ở ticket kế tiếp.

## 2026-12-08 · Nền kỹ thuật trước milestone code (#84)

- 11 ADR app đầu tiên trong `apps/docs/adr/`: Cargo workspace với crate `core` không phụ thuộc Tauri; MCP local là chính binary của app chạy với `--mcp`; `rusqlite` bundled, một kết nối, `synchronous=FULL`, bảng `STRICT`; kiểu lưu (UUID chuỗi, thời điểm mili giây UTC, file xuất dùng chung giá trị); migration tự viết, file xuất cũ nâng cấp bằng chính các migration; `quick_check` khi mở, `integrity_check` trước sao lưu; identifier `io.github.tannguyenho.snowrise`, dữ liệu trong `%LOCALAPPDATA%`; Rust là nguồn đúng duy nhất, event `data-changed`, TanStack Query, không optimistic update; Hoàn tác ở Rust; thứ tự bằng khoá phân số; "đã xoá" không phải trạng thái.
- `apps/docs/database.md`: 18 bảng, sơ đồ khoá ngoại, quy ước (FK đầy đủ, hạn chế M:N, không FK vòng, `CHECK`, cột JSON, quy tắc lặp, tìm kiếm `fold()`), xuất và nhập.
- `apps/ARCHITECTURE.md` viết lại: nguyên tắc ưu tiên, cây thư mục đích, bảng nhóm tính năng, ranh giới, bảo mật (CSP, capability từng cửa sổ, `claude -p`, OAuth, markdown, feature `test-hooks`), phần chọn khi lập milestone.
- SRS: CLD-06 trỏ sang crate `core`, CLD-12 về nâng file nhập cũ, mục 2 trỏ tới `database.md`, ghi chú "trạng thái trước khi xoá" ở thực thể Việc.

## 2026-12-08 · Features và test case nhóm Dữ liệu (#83)

- `features/du-lieu.md`: 28 FR `FR-DL`, 8 dòng nghiệm thu, 30 điểm suy ra (6 điểm từ comment kết quả #23) và 3 điểm khác câu nguồn, đã duyệt hết ở #83. Người dùng chốt: màn Khôi phục dữ liệu hiện thêm "Bắt đầu mới" từ lần khôi phục lỗi đầu; lỗi schema mới hơn ở màn Khôi phục dữ liệu và màn Giới thiệu chỉ là dòng đỏ, không có nút; thông báo sao lưu lỗi là toast khi cửa sổ app có focus; app sao lưu ngay khi vừa có hồ sơ, nên ngày đầu đã có một bản (ghi chú cuối ADR-0032). Gồm nội dung file, sao lưu tự động (giữ 7 bản, chỉ xoá file đúng mẫu tên), Cài đặt › Dữ liệu, xuất, nhập và khôi phục (kiểm file trước, sao lưu trước khi thay; bản này lỗi thì không nhập), sao lưu lỗi, màn Khôi phục dữ liệu, khôi phục ở màn Giới thiệu ([ADR-0032](docs/adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md)). `tests/du-lieu.md`: 32 test case `TC-DL`. SRS mục 2.4 thêm dữ liệu hệ thống của máy: ngày của bản sao lưu tự động gần nhất, ngày đã báo lỗi sao lưu.
- Quét theo #23: dừng lượt và bỏ hàng chờ khi nhập (`agent.md` FR-AG-17, 50); timer tự dừng khi nhập (`tap-trung.md` FR-TT-18); thông báo sao lưu lỗi không có công tắc (`thong-bao.md` FR-TB-01); đối chiếu Google sau khi nhập trỏ về flow nhập (`lich-google.md` FR-GC-28); mục Dữ liệu, đường vào thẳng từ thông báo, màn mở app sau khi nhập (`cai-dat.md` FR-CD-03, 08, 13); mở lại cửa sổ và phím tắt toàn cục ở màn Khôi phục dữ liệu (`windows.md` FR-WIN-02, 09, 24); link khôi phục và đường tạo hồ sơ thứ hai (`onboarding.md` FR-OB-01, 08, 09, 23). Test case tương ứng: TC-OB-07, TC-TB-31, TC-GC-35, TC-CD-11; `tests/xuyen-nhom.md` TC-XN-15 có FR thật; `tests/chung.md` thêm TC-DL vào bảng truy vết; `tests/khuon.md` ghi bộ dữ liệu mẫu nạp vào app chưa có hồ sơ. PRD mục 6.1 dòng Khôi phục dữ liệu theo quyết định ở #83. `docs/CLAUDE.md` thêm hai file.

## 2026-12-08 · Flow nhóm Dữ liệu (#23)

- Bản sao lưu là file xuất JSON do app tự làm; khôi phục là nhập, thay thế toàn bộ. Bật sẵn, không có công tắc; thư mục mặc định `Documents\Snow Rise\Sao lưu`; mỗi ngày lịch tối đa một bản; giữ 7 bản mới nhất. Nhập không hỏi xác nhận, app tự sao lưu ngay trước đó ([ADR-0032](docs/adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md)).
- Nội dung mục Cài đặt › Dữ liệu; màn mới Khôi phục dữ liệu khi DB hỏng (SAFE-02); link "Khôi phục từ bản sao lưu" ở màn Giới thiệu của onboarding (ghi chú ADR-0029); thông báo khi sao lưu lỗi. File xuất gồm cả cuộc trò chuyện với agent.
- Glossary: thêm mục Dữ liệu với **Bản sao lưu**, **Khôi phục**; "khôi phục" không còn chỉ dành cho thùng rác. PRD nhóm 12, điểm vào app, danh mục màn hình; SRS mục 2.4, CLD-05, CLD-13, SAFE-02, mục 5.4. `cum-da-bo.md` thêm hai cụm.

## 2026-12-08 · check-docs bắt cách viết cũ; bước duyệt trong quy trình nhóm

- `docs/agents/cum-da-bo.md`: cách viết cũ của hành vi đã đổi hay bỏ, dạng regex; `check-docs.py` thêm luật `cum-da-bo` báo chỗ còn sót. Thay danh sách file cần quét viết tay ở ticket. Chạy trên `main` trước #79, luật báo 65 chỗ, gồm mọi lỗi cụm cũ mà review #79 tìm ra.
- `quy-trinh-nhom.md`: grilling ghi cụm cũ; bước 8 liệt kê đủ điểm suy ra; thêm bước 9 "Khi người dùng duyệt".
- Sửa chỗ sót luật mới bắt được: `drift.md` (đổi lịch làm việc là sau 1.0), TC-OB-23 (vào màn mở app).

## 2026-12-08 · Features và test case nhóm Cài đặt (#79)

- `features/cai-dat.md`: 32 FR `FR-CD`, 10 dòng nghiệm thu, mục Prototype kỹ thuật của cập nhật (installer chạy ngầm, SmartScreen, tự mở lại, khoá ký updater), 29 điểm suy ra và 1 điểm khác câu nguồn (8 điểm từ comment kết quả #74), đã duyệt hết ở #79. Kiểm cập nhật lỗi thì giữ kết quả lần kiểm được gần nhất, nút "Cập nhật" vẫn còn. SRS thêm TEST-06 (GitHub giả trong bản build test). Gồm lối vào ⚙ và khung, mười mục, mục Chung (Giao diện, Màn mở app, Ẩn việc đã xong), mục Lịch (một giờ làm, thanh trượt như onboarding), mục Agent, mục Tập trung, mục Thùng rác, mục Cập nhật ([ADR-0030](docs/adr/0030-tu-cap-nhat-tu-github-releases.md)), đổi timezone ([ADR-0031](docs/adr/0031-doi-timezone-hom-nay-khong-di-lui.md)). `tests/cai-dat.md`: 26 test case `TC-CD`.
- Quét theo #74: tab Agent luôn hiện, đường lui theo lần dò gần nhất chưa đạt (`agent.md` FR-AG-01, 02, 48, 49; `thong-bao.md` FR-TB-14, 17; `onboarding.md` FR-OB-20, 22; `drift.md`); một giờ làm cho mọi ngày (`bang-va-lich.md` FR-BL-02, 28; `onboarding.md` FR-OB-13, 23; `thong-bao.md` FR-TB-08; `lich-google.md` FR-GC-01); màn mở app (`windows.md` FR-WIN-02, 03, 09; `onboarding.md` FR-OB-08); nhóm đã xong ẩn được (`hom-nay.md` FR-HN-10, 11, 19); mục Tập trung thay mục Widget, thời lượng nghỉ (`tap-trung.md` FR-TT-01, 25, 26, 29, 30); Thùng rác là mục của Cài đặt (`viec.md` FR-VIEC-50). Test case tương ứng; `tests/xuyen-nhom.md` TC-XN-01, 04, 11 đến 13 (ADR-0031), 16 (cập nhật trong app); `tests/chung.md` bỏ hai bước trợ năng đề xuất; `tests/khuon.md` mặc định Claude Code và Cài đặt. Glossary: **Giờ làm mặc định** vào mục Đã bỏ. `docs/CLAUDE.md` thêm hai file.
- Bỏ vì lịch làm việc cố định: FR-VIEC-41, TC-VIEC-41, TC-DRIFT-30, TC-BL-23 bước 7. [ADR-0031](docs/adr/0031-doi-timezone-hom-nay-khong-di-lui.md) có ghi chú sửa độ dài ngày ví dụ (41 giờ).

## 2026-12-08 · Features và test case nhóm Onboarding (#76)

- `features/onboarding.md`: 31 FR `FR-OB`, 9 dòng nghiệm thu, 25 điểm suy ra đã duyệt ở #76 (10 điểm từ comment kết quả #22), gồm Splash, năm màn, tạo hồ sơ khi bấm Xong hay Tiếp tục ở màn Kết nối agent, đóng và thoát giữa chừng, file ngôn ngữ. `tests/onboarding.md`: 26 test case `TC-OB`. Khi duyệt: bốn màn đổi tên theo mục đích (Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent); không có nút "Bỏ qua", bước không bắt buộc đi tiếp bằng "Tiếp tục"; "Công việc" màu cam, "Cá nhân" xám; tip của Splash nằm trong một bảng ở DB; card màn Giới thiệu gray, hover thì đổi màu. Ghi chú cuối ADR-0029; PRD, SRS (thực thể Tip, CLD-05, CLD-13), glossary, `viec.md`, `tests/khuon.md` (MAU-TRONG), DESIGN-TOKEN theo đó.
- Màn Chọn giờ làm việc thêm card "Thời gian lập kế hoạch mỗi ngày" (giờ chẵn 00:00–23:00, mặc định 07:00): giờ đó là giờ Nhắc đầu ngày ở ngày làm việc, không còn tính theo giờ làm (FR-OB-31). `thong-bao.md` FR-TB-08, 33, 38 và Cài đặt › Thông báo theo đó; test Nhắc đầu ngày ở `tests/thong-bao.md`, `tests/xuyen-nhom.md`, `tests/khuon.md` đổi sang 07:00; ghi chú cuối ADR-0028.
- Rule chung ở `CLAUDE.md`: tên màn nói mục đích của màn.
- Quét theo #22: `agent.md` FR-AG-01 dò thêm ở màn Agent của onboarding, FR-AG-10 trỏ câu gợi ý sau Xong sang FR-OB-21; `lich-google.md` FR-GC-06 hoãn phần của hồ sơ khi kết nối trong onboarding; `windows.md` FR-WIN-02, 09, 24 mở lại đúng màn onboarding đang làm; `bang-va-lich.md`, `thong-bao.md` (FR-TB-38) trỏ sang FR-OB; SRS mục 2.4 thêm lần dò ở onboarding. `tests/xuyen-nhom.md` TC-XN-01, 02, 16 theo năm màn và hồ sơ tạo khi xong; các "chờ #22" về timezone, trợ năng thành "chờ #74". `docs/CLAUDE.md` thêm hai file.

## 2026-12-08 · Flow màn Cài đặt (#74)

- Cài đặt hiếm khi mở: icon ⚙ không chữ cuối thanh trái, luôn mở mục Chung; Thùng rác rời thanh trái, thành một mục của Cài đặt. Mười mục: Chung, Lịch, Channel, Thông báo, Agent, Windows, Tập trung (thay Widget), Dữ liệu (#23), Thùng rác, Cập nhật. Mọi thay đổi tự lưu.
- Cài đặt mới: Màn mở app, Ẩn việc đã xong ở Hôm nay (mục Chung); Vào màn Tập trung khi bấm ▶, Thời lượng nghỉ 5–30 phút (mục Tập trung).
- Lịch làm việc 1.0: Thứ Hai–Thứ Sáu cố định, một giờ làm cho mọi ngày; giờ riêng từng ngày để sau 1.0 (ghi chú ADR-0017, ADR-0029).
- Cập nhật trong app từ GitHub Releases: tự kiểm mỗi ngày, tải xong thì thoát, cài, tự mở lại ([ADR-0030](docs/adr/0030-tu-cap-nhat-tu-github-releases.md)). Đổi timezone: hôm nay không đi lùi, sang ngày lúc 00:00 theo timezone mới ([ADR-0031](docs/adr/0031-doi-timezone-hom-nay-khong-di-lui.md)).
- Tab Agent luôn hiện; chưa kết nối thì hiện khối hướng dẫn kết nối (ghi chú ADR-0002). Bỏ hai điểm trợ năng đang chờ (Esc trả focus, Narrator đọc trạng thái).
- PRD nhóm 1, 6, 7, 11, thanh trái, điểm vào, danh mục màn hình, Sau 1.0 (các cài đặt tham khảo chưa làm); SRS mục 2.4, CLD-03, PRIV-02, UPD-03. Glossary: **Ngày làm việc** (đổi timezone), **Lịch làm việc**, **Nghỉ**.

## 2026-12-08 · Flow onboarding (#22)

- Onboarding năm màn: Splash, Giới thiệu (ba card tính năng), Giờ làm (thanh trượt, chọn sẵn 08:00–18:00), Lịch (kết nối Google, bỏ qua được), Agent (tự dò Claude Code, bỏ qua được); cửa sổ không có thanh trái và thanh bên. Ngày làm việc không hỏi, mặc định Thứ Hai–Thứ Sáu ([ADR-0029](docs/adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md)).
- Hồ sơ, hai channel và cài đặt của hồ sơ chỉ tạo khi xong onboarding; đóng giữa chừng giữ đúng màn, thoát hẳn thì làm lại; cài lại khi dữ liệu còn thì vào thẳng Hôm nay. Xong khi dò đạt thì tab Agent mở ở cuộc mới có câu gợi ý chưa gửi.
- Splash ở mọi lần khởi động có mở cửa sổ. Chữ nằm trong file ngôn ngữ `vi`/`en` cùng bộ khoá; câu chữ onboarding là bản tạm, chốt trên design.
- Phần Cài đặt tách sang #74. PRD nhóm 11, điểm vào, danh mục màn hình (thêm Splash); SRS mã nhóm OB và CD, mục 2.4, CLD-05. Glossary: thêm **Onboarding**, **Splash**. Prototype ở nhánh `prototype/onboarding`.

## 2026-12-05 · Features và test case nhóm Thông báo (#72)

- `features/thong-bao.md`: 38 FR `FR-TB`, 9 dòng nghiệm thu, mục Prototype kỹ thuật (hạn hết của thông báo), 29 điểm suy ra, đã duyệt theo đề xuất ở #72 (điểm 14: model, effort của cuộc tổng kết là lựa chọn gần nhất), gồm 1 điểm khác câu nguồn đã quyết: đường agent hay đường lui theo tab Agent đang hiện hay ẩn (FR-TB-17). `tests/thong-bao.md`: 35 test case `TC-TB`.
- Quét theo #21: `agent.md` FR-AG-06 thêm tổng kết ngày vào harness, FR-AG-07 thêm lời nhắn tổng kết, FR-AG-52, 53 trỏ sang FR-TB; `bang-va-lich.md`, `lich-google.md`, `windows.md` trỏ phần nhắc sang FR-TB; `tests/chung.md` TC-SRS-14 kiểm nút Bắt đầu; `tests/khuon.md` ghi mặc định của nhắc; `tests/agent.md` TC-AG-07, 08, 52; "chờ #21" ở `tests/xuyen-nhom.md` thay bằng FR-TB, các test trọn ngày, trọn tuần có lời nhắc. `lich-google.md` và SRS GC-05: lỗi kết nối không báo về lỗi, lời nhắc Sự kiện Google vẫn có. `docs/CLAUDE.md` thêm hai file.

## 2026-12-05 · Features và test case nhóm Windows (#68)

- `features/windows.md`: 41 FR `FR-WIN` (FR-WIN-32 Nên có), 9 dòng nghiệm thu, mục Prototype kỹ thuật, 24 điểm suy ra, đã duyệt theo đề xuất ở #68, gồm 2 điểm khác câu nguồn: nhỏ nhất 960×600, vùng làm việc nhỏ hơn thì bằng vùng làm việc (FR-WIN-13, PRD mục 5.1); ô phím không nhận Alt+F4, Alt+Space và phím trong app (FR-WIN-27). `tests/windows.md`: 32 test case `TC-WIN`.
- Quét theo #20: `agent.md` thêm FR-AG-54 (thoát hẳn giữa lượt thì lượt bị ngắt, có Thử lại), FR-AG-52 không báo lượt bị ngắt; `viec.md` mục 3.2 (giữa màn hình chính, bấm ra ngoài giữ nội dung, onboarding, Cài đặt › Windows); `tap-trung.md` trỏ hành vi cửa sổ widget sang FR-WIN; `tests/chung.md` bỏ test Mica, đo 960×600; "chờ #20" ở `tests/xuyen-nhom.md` thay bằng FR-WIN. PRD mục 5.4: bấm icon khay khi cửa sổ đang hiện thì giữ màn đang xem. SRS mục 2.2 nhớ dòng chạy gần nhất cho phím timer; `docs/CLAUDE.md` thêm hai file.

## 2026-12-05 · Flow nhóm Thông báo (#21)

- Sáu loại thông báo: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, Việc tới giờ, Sự kiện Google, Agent. Ba lời nhắc ngày và tuần quay lại dưới dạng thông báo, không phải nhịp; bấm Nhắc cuối ngày hay cuối tuần thì agent tổng kết trong một cuộc mới, không có Claude Code thì mở Hôm nay hay màn Lịch ([ADR-0028](docs/adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md); ghi chú ADR-0023, ADR-0026).
- Nhắc cuối ngày và cuối tuần chỉ khi có dữ liệu để tổng kết. Giờ nhắc ngày bám giờ làm (mặc định trước 15 phút); cuối tuần chỉ Thứ Sáu, Thứ Bảy, Chủ Nhật, mặc định Chủ Nhật 20:00.
- Việc tới giờ chỉ nhắc timebox đã đặt, nút Bắt đầu chạy timer; không nhắc hạn chót. Đang có timer chạy thì không nhắc việc khác; nhắc ngày và tuần lùi tới lúc timer dừng.
- Cửa sổ app không có focus thì thông báo Windows, trong app thì toast; không nhắc bù, không gộp. Cài đặt › Thông báo có sáu dòng.
- PRD nhóm 10, điểm vào, dòng Cài đặt, Sau 1.0 (màn Tổng kết ngày ưu tiên cho bản kế tiếp; agent đặt chữ thông báo). SRS mục 2.4, WIN-06, PRIV-02. CONTEXT mục 4. Glossary: thêm mục **Thông báo**.

## 2026-12-05 · Flow nhóm Windows (#20)

- Đóng cửa sổ (×, Alt+F4) là chạy nền, không báo gì; thoát hẳn chỉ từ menu khay, không hỏi, kể cả khi timer chạy hay agent đang chạy lượt. Khay: bấm trái mở app, menu Mở Snow Rise · Thêm việc nhanh · Thoát. Tự khởi động thì chỉ nằm ở khay.
- Cửa sổ app không có thanh tiêu đề của Windows, ba nút – □ × do app vẽ ở góc phải trên, kéo ở vùng trống của header (WIN-12 mới). Lần đầu mở phóng to; nhỏ nhất 960×600.
- Cửa sổ Thêm việc nhanh ở giữa màn hình chính, nằm trên mọi cửa sổ trừ widget; bấm ra ngoài thì đóng, giữ nội dung đang viết; đóng chỉ ẩn, giữ renderer (WIN-09).
- Widget nền đặc bo góc (WIN-08), lần đầu ở góc phải trên màn hình chính, kéo thả được, nhớ vị trí theo màn hình, không giành focus. Prototype kỹ thuật làm ở milestone code, không chặn flow.
- Cài đặt › Windows: tự khởi động, phím Thêm việc nhanh, phím bật/dừng timer (*Nên có*, Ctrl+Alt+Space); phím bị chiếm hay trùng thì dòng đỏ dưới ô. Mica (WIN-07) chuyển sang sau 1.0.
- SRS mục 2.4 và 4, PRD nhóm 9, khung cửa sổ, điểm vào, danh mục màn; CONTEXT mục 6. Glossary: thêm **Thêm việc nhanh**, **Chạy nền**, **Thoát hẳn**.

## 2026-12-05 · Features và test case nhóm Google Calendar (#65)

- `features/lich-google.md`: 28 FR `FR-GC`, 9 dòng nghiệm thu, 33 điểm suy ra, đã duyệt theo đề xuất ở #65 (9 từ comment kết quả #19, 3 khác câu nguồn, còn lại phát sinh khi viết và review). `tests/lich-google.md`: 36 test case `TC-GC`, phủ cả GC-01 đến GC-17; test Giao diện chạy bằng Google giả (TEST-05 mới, điểm 29).
- Ba điểm khác câu nguồn sửa SRS: GC-02 (thiếu scope đọc danh sách lịch thì không có tên tài khoản), GC-06 (lần đầu không chọn lịch tên "Snow Rise"), GC-14 (ngắt kết nối khi thiếu scope vẫn thu hồi token, xoá lịch nếu còn quyền); ghi chú vào ADR-0027. Thêm TEST-05 vào SRS mục 5.6 và TC-SRS-24.
- Quét theo #19: mục Cài đặt tên "Lịch" ở `hom-nay.md` (mục 3.12, FR-HN-24, 25) và `tests/hom-nay.md`; `bang-va-lich.md` thêm nút ↻ trên block (FR-BL-26, 27), ngày đã qua nhận thả để log không áp cho sửa bên Google (mục 3.6, FR-BL-12); FR-TT-31 không có ↻ và dòng báo lỗi kết nối; "#19" thay bằng mã FR/TC ở `tests/agent.md`, `tests/viec.md`, `tests/chung.md` (TC-SRS-18). SRS mục 6 trỏ tới hai file mới; `docs/CLAUDE.md` thêm hai file.

## 2026-12-05 · Flow nhóm Google Calendar (#19)

- Kết nối, ngắt kết nối, chọn lịch ở mục **Lịch** trong Cài đặt (gộp với lịch làm việc). Trình duyệt luôn hiện màn chọn tài khoản; chờ trình duyệt có nút Huỷ; từ chối thì về lại nút kết nối, không chữ. Nhận ra tài khoản bằng ID lịch chính, không thêm scope.
- Vòng đời lịch Snow Rise: ngắt kết nối thì xoá lịch trên Google, không hỏi; lịch bị xoá bên Google thì app tạo lại, không gỡ timebox; kết nối lại cùng hay khác tài khoản; nhập dữ liệu thì đối chiếu một lần lấy dữ liệu nhập làm chuẩn. ADR-0027, ghi chú vào ADR-0003.
- Lỗi kết nối gồm token chết, quyền bị thu hồi và thiếu scope: dòng báo đầu lịch kèm "Kết nối lại", không thông báo Windows; 5xx, 429 xử lý như offline.
- Có mạng thì đẩy ngay sau mỗi thay đổi; timebox chưa đồng bộ có nút ↻ trên khối, bấm là chạy một lượt; kéo thêm khi có mạng lại. Sửa bên Google dính tới ngày đã qua thì app không dời việc.
- SRS mục 6: sửa GC-02, 05, 06, 07, 10, 12, 13; thêm GC-14 đến GC-17. PRD nhóm 8, danh mục màn (Lịch, tab Lịch, Cài đặt). Glossary: thêm **Lịch Snow Rise**, **Lỗi kết nối**, **Chưa đồng bộ**.

## 2026-12-05 · Features và test case nhóm Agent (#62)

- `features/agent.md`: 53 FR `FR-AG` (FR-AG-12 gõ `/` là Nên có), 15 dòng nghiệm thu, 49 điểm suy ra, đã duyệt theo đề xuất ở #62 (10 từ comment kết quả #18, 39 phát sinh khi viết). `tests/agent.md`: 53 test case `TC-AG`, chạy bằng agent giả (TEST-03).
- Quét theo #18: `drift.md` mục 3.11 thành "Agent dọn Drift" (FR-DRIFT-29 bỏ, FR-DRIFT-30 đến 33 viết lại: agent ghi thẳng, app tính việc đến lượt hỏi Keep / Let go), `muc-tieu.md` (mục 3.13, NT-MT-11, FR-MT-06, 08, 37), `viec.md` (thay đổi của agent không vào Ctrl+Z), `hom-nay.md`, `bang-va-lich.md`; "nhịp còn chạy" của timer đổi thành "mốc còn chạy" (`tap-trung.md`, SRS). Test: TC-DRIFT-36 bỏ, TC-DRIFT-37 đến 41, TC-MT-40, TC-SRS-22, 23 (PRIV-02 với lịch chạy), TC-XN-02 đến 07 (TC-XN-07 bỏ), 10, 11; `tests/khuon.md` mục 10 (agent giả không còn thẻ). Review độc lập: 18 phát hiện, cả 18 đã sửa; 4 điểm cần chọn (thứ tự hàng chờ giữa các cuộc, câu hỏi làm hàng chờ tạm ngưng, công tắc tắt mọi lịch chạy, FR-DRIFT-29/30) đã duyệt theo đề xuất.
- SRS: bỏ khoá bản ghi theo ngày, tuần ở CLD-09. Glossary, mục Đã bỏ: "Nhịp", "Morning Rise", "Snow Path", "Weekly Settle", "Let it snow", "Thẻ duyệt", "Duyệt thẻ", "Mốc đời sống", "Bản ghi theo ngày", "Bản ghi theo tuần". CONTEXT giữ ba nhịp làm ý tưởng sau 1.0, ghi rõ là đã bỏ.

## 2026-12-05 · Flow nhóm Agent (#18)

- Bỏ ba nhịp Morning Rise, Snow Path, Weekly Settle ở bản 1.0: tab Agent là khung trò chuyện tự do, lịch sử nhiều cuộc, hàng chờ tin nhắn (Enter vào hàng chờ, Ctrl+Enter dừng lượt và gửi ngay). ADR-0023, thay phần ba nhịp của ADR-0002.
- Agent chỉ có MCP của Snow Rise, tool web và skills của người dùng; tắt Bash và tool ghi file. ADR-0024.
- Agent ghi thẳng không cần duyệt, kể cả xong việc và hoàn thành mục tiêu; xem lại và hoàn tác ở khối Đã thay đổi lưu trong DB; ba giới hạn cứng; hỏi lại bằng nút. ADR-0025, thay một phần ADR-0004.
- Agent ghi nhớ thói quen và tự chạy theo lịch chạy khi app đang chạy, lỡ giờ không bù; thông báo khi lượt xong hoặc cần trả lời. Sửa PRIV-02. ADR-0026.
- Vòng context window, hover hiện quota 5 giờ và 7 ngày; chọn model và effort; gõ `/` hiện skills.
- Glossary: sửa **Tuần**, **Keep / Let go**, **Hoàn tác**, **Nháp**, **Trợ lý AI**, **Nhịp**, **Let it snow**; thêm **Harness**, **Cuộc trò chuyện**, **Lượt**, **Đã thay đổi**, **Ghi nhớ**, **Lịch chạy**. PRD nhóm 7, 10, 11, điểm vào app, danh mục màn hình (bỏ mục Thẻ); SRS mô hình dữ liệu, cài đặt, PRIV-02; CONTEXT.

## 2026-12-05 · Features và test case nhóm Chế độ tập trung (#58)

- `features/tap-trung.md`: 33 FR `FR-TT`, 14 dòng nghiệm thu, 45 điểm suy ra, đã duyệt ở #58 (4 điểm thay câu chữ của #17: chỉ gộp bản ghi cùng subtask, bản ghi phần chênh lùi về trước, xong việc không toast, ▶ subtask đặt timebox). `tests/tap-trung.md`: 34 test case `TC-TT`.
- Quét theo #17: `viec.md` (subtask có Kế hoạch, Thực tế, ▶ ở FR-VIEC-76 mới; dropdown Thực tế bỏ Clear; ⏸ kèm tổng Thực tế; Tập trung không toàn màn hình), `hom-nay.md`, `muc-tieu.md` (bản ghi qua 00:00 tách làm hai), `bang-va-lich.md` (tự dừng cắt timebox, FR-BL-32), các file test (TC-VIEC-25–28, 76, 78, mới 82, 83; TC-BL-01, 50; TC-DRIFT-26, 31, 35; TC-MT-43), TC-XN-03, 04, 10, 17 và TC-SRS-04, 16. Review độc lập: 18 phát hiện, 14 đã sửa, 4 chờ người dùng quyết.
- Glossary, mục Đã bỏ: "Tập trung toàn màn hình", "Che cả taskbar", "Thu nhỏ chế độ tập trung".

## 2026-12-05 · Flow nhóm Chế độ tập trung (#17)

- Màn Tập trung nằm trong cửa sổ app, không toàn màn hình: thanh trái thu gọn, thanh bên ẩn, lịch của hôm nay trượt ra ở mép phải. Vào từ thanh trái thì chưa chạy timer; Esc về màn trước.
- Subtask có Kế hoạch (không cộng vào việc), Thực tế và ▶ ở màn Tập trung và Chi tiết việc. ADR-0021, thay một phần ADR-0012.
- Timer tự dừng khi khoá màn hình, máy ngủ, thoát app, tắt máy hay crash, và cắt timebox; ⏸ vẫn không cắt. Lần chạy dưới 5 phút không lưu, trừ khi kết thúc bằng xong việc. Bản ghi qua 00:00 tách làm hai. ADR-0022.
- Dropdown Thực tế đặt thành một mức, hiện 3 bản ghi gần nhất và mở popup Thời gian thực tế (sửa, xoá, thêm bản ghi; lịch một ngày). Bỏ Clear.
- Widget nổi tự hiện khi có timer chạy mà rời cửa sổ app; có Xong, Nghỉ 5 phút, ẩn widget, Cài đặt › Widget. Chuông khi chạm Kế hoạch và hết giờ nghỉ.
- Glossary: sửa **Chế độ tập trung**, **Bản ghi thời gian**, **Thời gian thực tế**, **Subtask**; thêm **Tự dừng**, **Widget nổi**, **Nghỉ**. PRD nhóm 6, 9, mục 5.3 và danh mục màn hình (thêm popup Thời gian thực tế); SRS mô hình dữ liệu và cài đặt.

## 2026-12-04 · graphify chỉ tự chạy khi merge PR vào main

- `graphify-sync.py` chỉ cập nhật đồ thị khi pull `main` mang về ít nhất một PR đã merge (commit `Merge pull request #N` hoặc squash `(#N)` trên nhánh chính). Pull không có PR, commit, checkout nhánh khác thì không chạy.
- Bỏ hook Claude Code `graphify hook-guard`: không còn chạy mỗi lần agent đọc hay tìm file.

## 2026-12-04 · Đồ thị tri thức graphify cho agent

- Cài graphify: skill `/graphify`, hook Claude Code nhắc hỏi đồ thị trước khi grep hay đọc file, rule trong `CLAUDE.md`. Đồ thị nằm ở `graphify-out/`, không đưa vào git; mỗi máy tự dựng.
- Tự cập nhật đồ thị khi pull `main`: hook `post-merge`, `post-rewrite` gọi `scripts/graphify-sync.py` ở nền (tài liệu đổi thì `claude -p "/graphify --update"`, trần $10; chỉ code đổi thì `graphify update .`). `scripts/graphify-normalize.py` nối node bản sao về node gốc và biến link markdown thành cạnh.
- `check-docs.py` thêm luật `adr-link`: lần nhắc đầu tiên của mỗi ADR trong một file ở `docs/`, `context/` phải là link tới file ADR. Sửa 41 chỗ.
- Link tới tài liệu chưa viết trong SRS và PRD ghi rõ "chưa viết, #N".
- `DESIGN-GUIDELINE.md`: khả năng truy cập theo WCAG 2.2 AA như SRS A11Y-02; thêm yêu cầu không vỡ ở scale 100–200% (A11Y-04), tách khỏi text scaling 150%.

## 2026-12-04 · Môi trường cho agent sau retro phiên #16, #51

- `.gitattributes`: mọi file văn bản lưu LF, cả trên máy.
- `scripts/check-docs.py`: kiểm truy vết FR/NT/TC, từ ở mục "Đã bỏ" mới của glossary, link và mã ADR, "chờ #N" đã đóng. Chạy bằng hook `scripts/hooks/pre-commit` (bật bằng `git config core.hooksPath scripts/hooks`) và workflow CI `docs.yml`. Sửa ba lỗi truy vết script bắt được ở `tests/drift.md`, `tests/viec.md`, `tests/chung.md`.
- `docs/agents/review-tai-lieu.md`: chuẩn review tài liệu sản phẩm. `docs/agents/quy-trinh-nhom.md`: các bước của issue grilling và issue viết tài liệu. `docs/product/features/khuon.md`: khuôn file features.
- `docs/agents/domain.md` bỏ phần multi-context không dùng.

## 2026-12-04 · Tài liệu nhóm Bảng và Lịch (#51)

- Thêm `docs/product/features/bang-va-lich.md`: flow, 14 dòng checklist `NT-BL`, 38 FR `FR-BL`, đều Bắt buộc. Mục 7 liệt kê 64 điểm suy ra (điểm 28 gộp vào 42, điểm 34 bỏ), đã duyệt; điểm 54 đổi khi duyệt, điểm 64 giữ như cũ.
- Việc tới hạn có ngày dự định sau hôm nay không còn hiện ké (điểm 54): kéo nó từ cột hôm nay sang cột sau thì nó rời cột hôm nay. Ghi chú ở ADR-0015; sửa glossary (**Hạn chót**, **Hiện ké**), PRD, FR-HN-12, 13, FR-BL-07; test sửa theo: TC-BL-01, 09, 51, 53, TC-HN-03, 30, 31, 32, 36.
- Thêm `docs/product/tests/bang-va-lich.md`: 60 test case `TC-BL`, bảng truy vết; mỗi FR có ít nhất một test case Dạng Chính.
- Quét bỏ mốc đầu ngày ở mọi file `features/` và `tests/`: quy tắc theo ngày chạy lúc 00:00; khuôn test có mặc định giờ làm 09:00–18:00; TC-XN-10, TC-XN-13 viết lại.
- Sửa quy tắc ngày đã qua (FR-HN-05, 22–24, FR-DRIFT-10, 11, FR-VIEC-18, 19), bộ lọc dạng nút (FR-HN-08, FR-DRIFT-19), FR-VIEC-71 (timer và xong việc không đổi Kế hoạch), FR-VIEC-33 (mở Chi tiết việc là sinh lần dự kiến, theo ADR-0010), FR-HN-15 (cột hôm nay của Bảng và ô hôm nay của Tháng xếp ngầm); test case sửa theo.
- Sửa thêm cho khớp FR-BL: FR-HN-18; FR-VIEC-03, 12, 20, 35, 69, 72; FR-DRIFT-12, 17, 27, 28, 30; FR-MT-13, 15, 32.
- `tests/xuyen-nhom.md` thay "chờ #16" bằng mã FR-BL.
- Review bằng subagent; từng phát hiện được đánh giá trước khi sửa. Sửa chính: làm tròn timebox theo bây giờ (đầu xuống, cuối lên), ▶ việc khác thì timebox cũ kết thúc ở đầu timebox mới, thả vào ngày đã qua không muộn hơn 23:59, Delete trên timebox chỉ gỡ timebox.

## 2026-12-04 · Flow nhóm Bảng và Lịch (#16)

- Bỏ mốc đầu ngày: ngày làm việc là ngày lịch 00:00–24:00. Lịch làm việc có giờ làm (bắt đầu – kết thúc), onboarding có màn chọn giờ làm, thêm giờ làm mặc định. ADR-0017.
- Bảng cuộn ngang liên tục, hôm nay ở cột đầu; mỗi cột như phần ngày của Hôm nay, có thanh tiến độ. ADR-0020.
- Lịch có bốn kiểu xem Ngày · 5 ngày · Tuần · Tháng; trục 00:00–24:00, lưới 5 phút; thanh bên có tab Hôm nay; khối chồng giờ chia cột; Tháng là danh sách sự kiện rồi việc trong từng ô.
- Timebox có hai trạng thái: đã đặt (lưu, ghi lên Google) và tạm (hàng suy ra theo thứ tự danh sách, không lưu, vẽ mờ chấm chấm). ADR-0018.
- Ngày đã qua ở mọi chỗ: mờ một bậc, `+ Thêm việc` disable, nhận việc thả vào và việc thành Hoàn thành; việc đã xong kéo sang hôm nay thì thành chưa xong. ADR-0019.
- Bộ lọc kiểu `#personal +2 ×` thay "Đang lọc · Bỏ lọc". Lần dự kiến hiện như việc thường.
- Label `subframe` cho task design trên Subframe, thay `ready-for-human` (#33, #47).

## 2026-12-04 · Design theo màu channel riêng và dòng việc mới (#47)

- Bảng 12 màu channel theo thứ tự cấp màu mặc định: gray, blue, grass, orange, violet, cyan, pink, amber, indigo, jade, plum, lime. Không có đỏ, xanh lá Green. Token `*-channel-{màu}` thay `*-channel-{loại}`; bỏ Alpenglow, Gold. Bậc 11 cho dấu `#`, chấm, vạch, viền trái; bậc 3/4/5 cho block timebox. Đo tương phản cả 12 màu ở sáng và tối: dấu `#` và chấm ≥ 3,96:1 (mức cần 3,5:1, PO chốt), chữ trong block ≥ 8,8:1, viền trái ≥ 3,99:1.
- Token mới `object-in-progress` (Violet 11) cho mục tiêu Đang thực hiện; Hoàn thành dùng object-success; thanh tiến độ ngày rãnh bg-layer-4, phần đầy bg-success.
- `DESIGN-GUIDELINE.md` thêm mục Dòng việc (cột, tag Quá hạn, nhãn hạn không màu nhấn, ▶ / ⏸, icon khi hover) và thanh tiến độ ngày.
- Component trên Subframe (ChannelTag, ChannelDot, dòng việc, TimeboxBlock) chưa sửa.

## 2026-12-04 · Tài liệu nhóm Hôm nay (#46)

- Thêm `docs/product/features/hom-nay.md`: flow, 11 dòng checklist `NT-HN`, 25 FR `FR-HN`, đều Bắt buộc. Mục 7 liệt kê 16 điểm suy ra, đã duyệt: giữ hết, trừ Space ở ngày đã qua đổi thành không có tác dụng.
- Thêm `docs/product/tests/hom-nay.md`: 37 test case `TC-HN`, bảng truy vết; mỗi FR có ít nhất một test case Dạng Chính.
- Quy tắc hiện ké gom về `hom-nay.md`: FR-VIEC-75 chuyển thành FR-HN-15, 16; phần hiện ké của FR-DRIFT-17, 25 và TC-VIEC-79 chuyển sang; glossary, PRD, `viec.md`, `drift.md` chỉ còn dòng trỏ tới.
- `tests/xuyen-nhom.md` thay "chờ #46" bằng mã FR-HN.

## 2026-12-04 · Flow màn Hôm nay (#15)

- Bỏ khu Cần xử lý. Việc dở và việc tới hạn chưa xếp hôm nay hiện ké ở đầu danh sách hôm nay; dữ liệu giữ nguyên nên mọi quy tắc của #7 vẫn đúng. Việc quá hạn có tag "Quá hạn". Không có thao tác hàng loạt trên giao diện. ADR-0015.
- Màn Hôm nay:
  - header `‹ Hôm nay ›` xem được ngày khác, có "Quay lại hôm nay" và bộ lọc channel;
  - thanh tiến độ không có chữ số, đầy dần màu xanh lá;
  - thanh thêm việc có tổng Kế hoạch / Thực tế của ngày;
  - danh sách hai nhóm, kéo sắp trong nhóm, Alt+↑ ↓.
- Hai thanh trái và phải đều thu gọn được.
- Dòng việc mới cho mọi danh sách: bỏ vạch màu; ▶ chạy timer và mở Tập trung; ⏸ dừng và lưu bản ghi; hover hiện icon đặt ngày, Ưu tiên, mục tiêu.
- Kế hoạch luôn có, mặc định 30 phút, tự lấy theo việc trùng tiêu đề; co kéo timebox thì Kế hoạch đổi theo.
- Mỗi channel một màu từ bảng 12 màu, hiện ở dấu `#`; bỏ loại việc làm / việc đời sống; quản lý channel chuyển vào Cài đặt, bỏ popup Quản lý channel và tạo nhanh channel. ADR-0016; design theo ở #47.
- Tab Lịch ở Hôm nay đi theo ngày đang xem, có menu Hiện lịch. Bảng và Lịch không có tab Hôm nay.
- Ticket viết `features/hom-nay.md` và `tests/hom-nay.md`: #46.

## 2026-12-03 · Test case cho yêu cầu chung của SRS (#29)

- Thêm `docs/product/tests/chung.md`: 24 test case `TC-SRS` (2 P1) cho PERF, A11Y, WIN, CLD-01/08/11, SAFE-04/05, PRIV, TEST; bảng truy vết mọi yêu cầu chung của SRS mục 3–5. GC-01 đến GC-13 để `tests/lich-google.md` (#19).
- Cách đo hiệu năng: bản phát hành trên máy của người làm sản phẩm; mỗi phép đo 10 lần, đạt khi ít nhất 9 lần dưới ngưỡng; cuộn mượt là không khung hình nào quá 50 ms.
- SRS thêm TEST-04: bản phát hành ghi log thời gian của các phép đo PERF, không có nội dung việc.
- MAU-5NAM có thêm 1.000 việc ở Drift cho PERF-08.

## 2026-12-03 · Tài liệu nhóm Mục tiêu (#39)

- Thêm `docs/product/features/muc-tieu.md`: phạm vi, thuộc tính, 13 flow, 11 dòng checklist `NT-MT`, 38 FR `FR-MT`, đều Bắt buộc. Mục 7 liệt kê 15 điểm suy ra chờ duyệt.
- Thêm `docs/product/tests/muc-tieu.md`: 43 test case `TC-MT` (14 P1, 5 Unit), bảng truy vết; mỗi FR có ít nhất một test case Dạng Chính.
- `tests/xuyen-nhom.md`: TC-XN-06 điền FR-MT-06, 11, 13, 15 thay cho "chờ #39".
- Sửa theo review độc lập:
  - Đồng bộ quy tắc Thời gian thực tế (việc chưa xong chưa có bản ghi tính 0) sang PRD, FR-VIEC-25, TC-XN-03, ADR-0004.
  - Đầu card có tên channel. Popup hiện mọi việc đã xong.
  - Làm rõ khi nào gắn việc mở lại mục tiêu. Thêm ba test Unit cho quy tắc ngày giờ.
  - SRS thêm quan hệ Mục tiêu–Series, tuần bắt đầu là ngày thuần, Hoàn tác cho mục tiêu.
- Xong và bỏ xong một việc không còn toast ở mọi chỗ, chỉ Ctrl+Z (theo Q3 của #14, thay quyết định ở #12): sửa viec.md mục 3.10, FR-VIEC-53, 54, FR-DRIFT-17, TC-VIEC-55, TC-DRIFT-18, các test của Mục tiêu.
- Duyệt điểm suy ra của `features/muc-tieu.md` mục 7.

## 2026-12-03 · Flow nhóm Mục tiêu (#14)

- Mục tiêu có tiêu đề, channel, tuần bắt đầu (Tuần này, Tuần sau, Tháng sau) và ghi chú; không có hạn chót hay ngày đích. Tổng Kế hoạch và Thực tế cộng từ việc; không có số đếm hay thanh tiến độ.
- Chỉ người dùng mới hoàn thành mục tiêu, kể cả khi còn việc chưa xong; không tự hoàn thành, không có toast. Gắn việc vào mục tiêu đã hoàn thành thì mục tiêu mở lại, trừ lần lặp do series tự sinh. ADR-0004.
- Cột mục tiêu ở Hôm nay chỉ có icon trạng thái và tiêu đề; giữ cả tab Mục tiêu như một ngoại lệ có chủ đích của nguyên tắc thanh bên. Tab xem theo tuần, mỗi mục tiêu là một card; kéo việc vào để gắn; icon lịch tạo việc nhắc lên kế hoạch.
- Popup việc và mục tiêu thay chỗ nhau, quay lại bằng nút lùi của chuột hoặc Alt+←. ADR-0005.
- Sửa FR-VIEC-04, 16, 63, 69 và bảng phím; TC-VIEC-02, 15, 71; TC-XN-06. Glossary thêm **Tuần bắt đầu**, sửa Mục tiêu và Thời gian thực tế. Ticket viết `features/muc-tieu.md` và `tests/muc-tieu.md`: #39.

## 2026-12-03 · ADR nhóm Việc (#12, #31)

- Thêm ADR-0010: series sinh trước lần thật trong 14 ngày, không sinh bù, không có điều kiện kết thúc, series đã dừng không bật lại.
- Thêm ADR-0011: đổi timezone thì timebox lập lịch cứng đã sinh giữ thời điểm, còn hạn chót chỉ có ngày giữ ngày.
- Thêm ADR-0012: subtask là thực thể riêng một cấp, không phải việc con.
- Thêm ADR-0013: Priority luôn có một mức, mặc định Trung bình.
- Thêm ADR-0014: một popup Thêm việc tối giản cho mọi điểm vào, kể cả cửa sổ Thêm việc nhanh; lặp lại chỉ bật trong Chi tiết việc.

## 2026-12-03 · ADR nhóm Drift (#13)

- ADR-0006: Drift chia sáu ngăn theo ý định, việc vào Nháp trước, không có số đếm.
- ADR-0007: việc dở trôi vào Drift ở một mốc đầu ngày; nhật ký ghi mốc muộn hơn giữa mốc sau ngày thứ 4 và mốc đầu tiên sau lần chạy trước.
- ADR-0008: Lưu trữ có màn riêng; nguyên tắc thanh bên chỉ hiện bản gọn của các màn khác.
- ADR-0009: dữ liệu nằm trong một file SQLite, không chia theo tháng; hiệu năng giữ bằng PERF-08.

## 2026-12-03 · Sửa tài liệu nhóm Drift sau review

- Ghi rõ vào FR-DRIFT-27, 28: việc chỉ trôi ở một mốc đầu ngày, kể cả khi mở lại app trong ngày; chưa có lần chạy trước thì chỉ dùng mốc sau ngày thứ 4. Thêm TC-DRIFT-42; TC-DRIFT-34 thêm bước mở lại app.
- Đổi lịch làm việc không đưa việc đã trôi ra khỏi Drift. Dòng việc ở Drift không có nút Tập trung. Agent tạo việc vào Drift lúc nào cũng đề xuất ngăn.
- Chip Ngày ở viec.md, tests/viec.md ghi "Lưu trữ · Nháp"; bảng ngày mặc định thêm phím N ở màn Lưu trữ. PRD: tab Lưu trữ có nút "+ Thêm việc", bộ lọc dùng chung. SRS: thời điểm chạy gần nhất của bước trôi thuộc Hồ sơ.
- Sửa số ngày đếm ở TC-DRIFT-30, điền kết quả mong đợi còn trống, thêm FR-DRIFT-27 vào TC-XN-06. tests/drift.md có 42 test case.

## 2026-12-03 · Tài liệu nhóm Drift (#35)

- Thêm `docs/product/features/drift.md`: phạm vi, sáu ngăn, 11 flow, 8 dòng checklist `NT-DRIFT`, 33 FR `FR-DRIFT`, đều Bắt buộc.
- Thêm `docs/product/tests/drift.md`: 41 test case `TC-DRIFT` (11 P1), bảng truy vết; mỗi FR có ít nhất một test case Dạng Chính.
- `tests/xuyen-nhom.md` điền mã FR-DRIFT thay cho "chờ #35"; TC-XN-14 chip Ngày là "Lưu trữ · Nháp".
- Duyệt 14 điểm suy ra (features/drift.md mục 7). Thời điểm trôi không sớm hơn lần chạy trước của bước trôi, nên việc chỉ trôi ở mốc đầu ngày; SRS mục 2.5 và glossary ghi theo, app lưu thời điểm chạy gần nhất của bước trôi.

## 2026-12-03 · Flow nhóm Drift (#13)

- Drift chia thành sáu ngăn: Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó. Ngăn chỉ ghi ý định, không gắn ngày, không tự chuyển. Việc vào Drift thì vào Nháp, trừ khi người dùng tự chọn ngăn.
- Lưu trữ thành màn riêng trên thanh trái (Ctrl+5), có lọc channel và Priority, nút + của từng ngăn, kéo để đổi chỗ và đổi ngăn. Không có số đếm, không giới hạn số việc (PERF-08), dữ liệu vẫn một file SQLite.
- Nguyên tắc thanh bên: mỗi màn hiện bản gọn của các màn khác, không lặp lại chính nó. Màn Lưu trữ có tab Hôm nay và Lịch, đổi được ngày, thả việc vào để xếp ngày hoặc tạo timebox.
- Việc trong Drift không có Bắt đầu và Thực tế; phím F, D và Space không có tác dụng ở đó. Sửa FR-VIEC-12, 13, 27, 44, 69 và bảng phím.
- Weekly Settle chỉ hỏi Keep / Let go việc ở các ngăn ngoài Nháp; Keep không hỏi lại trong 4 tuần. Thêm bước xếp Nháp vào ngăn theo đề xuất của agent. Morning Rise lấy ứng viên từ Nháp và 1–2 tuần tới.
- Trôi vào Drift ghi nhật ký theo thời điểm lẽ ra việc trôi, không miễn cho việc vừa có hoạt động. Số ngày bị hoãn tính theo lịch làm việc hiện tại.
- Glossary thêm **Ngăn**, **Nháp**; sửa Drift, Keep / Let go, Trôi vào Drift. Ticket viết `features/drift.md` và `tests/drift.md`: #35.

## 2026-12-03 · Tài liệu nhóm Việc (#31)

- Thêm `docs/product/features/viec.md`, file `features/` đầu tiên: phạm vi, thuộc tính, 15 flow, 20 dòng checklist `NT-VIEC`, 69 FR `FR-VIEC`, đều Bắt buộc.
- Thêm `docs/product/tests/viec.md`: 71 test case `TC-VIEC` (20 P1), bảng truy vết; mỗi FR có ít nhất một test case Dạng Chính.
- `tests/xuyen-nhom.md` và `tests/khuon.md` điền mã FR-VIEC thay cho "chờ #31".
- Đổi timezone thì timebox lập lịch cứng đã sinh giữ nguyên thời điểm ban đầu; lần sinh sau đó theo timezone mới. TC-XN-11 bước 5 sửa theo.

## 2026-12-03 · Flow nhóm Việc (#12)

- Popup Thêm việc tối giản và giống nhau ở mọi chỗ: tiêu đề cùng chip Ngày, Kế hoạch, Channel, Mục tiêu, Ưu tiên. Channel tự chọn theo tiêu đề, không thì theo việc người dùng tạo gần nhất. Chi tiết việc tự lưu từng trường; lặp lại, mục tiêu, nhân bản và xoá nằm trong menu ⋯.
- Priority luôn có, mặc định Trung bình; bỏ "chưa có mức". Hạn chót có thể chỉ có ngày. Thời lượng dự kiến chọn từ 5 phút tới 8 giờ.
- Việc lặp lại: năm loại quy tắc cộng "Các ngày trong lịch làm việc", không có điều kiện kết thúc. Sinh instance trước 14 ngày, không sinh bù ngày đã qua. "Vào lúc" là lập lịch cứng: mỗi lần lặp có timebox. Lần lặp không vào Drift, chỉ "bỏ lần này".
- Hoàn tác bằng toast và Ctrl+Z (20 thao tác, không lưu qua lần mở app, gồm cả tạo việc); việc đã bị đổi ở chỗ khác thì báo và bỏ qua. Thùng rác không có xoá vĩnh viễn bằng tay; subtask và lần lặp bị bỏ vẫn gắn `deleted_at` (CLD-04).
- Hạn chót chỉ có ngày lưu theo kiểu Ngày làm việc. Lần lặp không vào Drift bằng bất kỳ đường nào. Dừng lặp bỏ các lần đã sinh từ ngày mai.
- Tìm kiếm và phím tắt trong app nâng lên bắt buộc. Phím tắt toàn cục Ctrl+Alt+N mở cửa sổ Thêm việc nhanh, thay cho ô ghi nhanh một dòng.
- Glossary thêm Subtask, Hoàn tác, Lần dự kiến; sửa Priority, Hạn chót, Channel, Thùng rác, Series, Instance, Lập lịch cứng. Ticket viết `features/viec.md` và `tests/viec.md`: #31.

## 2026-12-02 · Cách kết nối Google Calendar (#11)

- Thêm ADR-0003. Kết nối chạy hoàn toàn trên máy: OAuth cho app desktop (loopback `127.0.0.1` cộng PKCE), một tài khoản Google, app tự kéo thay đổi mỗi 5 phút vì Google không gửi push được tới app desktop.
- App đọc sự kiện của các lịch được chọn. Timebox chưa diễn ra được ghi lên lịch riêng "Snow Rise", chỉ mang tiêu đề việc. Người dùng đổi giờ hay xoá sự kiện bên Google thì timebox đổi theo.
- SRS thêm mục 6 Tích hợp Google Calendar (GC-01 đến GC-13) và thực thể Sự kiện ngoài: bản sao dẫn xuất, không nằm trong file xuất.
- OAuth app để ở trạng thái In production, chưa xác minh (tối đa 100 người dùng). Xác minh với Google, nhiều tài khoản và kéo sự kiện thành việc để sau 1.0.
- Glossary thêm **Sự kiện ngoài**. **Timebox liên kết sự kiện** để sau 1.0.

## 2026-12-02 · Khuôn test case và test xuyên nhóm (#10)

- Thêm `docs/product/tests/khuon.md`: mã `TC-<NHÓM>-xx`, `TC-XN-xx`, `TC-SRS-xx`; các trường; ưu tiên P1 (smoke) / P2; cách chạy Unit, Tích hợp, Giao diện, Thủ công; môi trường mặc định và tuần tham chiếu 07–13/12/2026; bộ dữ liệu mẫu là file xuất JSON; agent giả.
- Thêm `docs/product/tests/xuyen-nhom.md`: 17 test case xuyên nhóm (mở lần đầu, trọn ngày, trọn tuần, mở lại sau nhiều ngày, qua mốc đầu ngày, đổi timezone, ghi nhanh, an toàn dữ liệu).
- SRS thêm mục 5.6 Khả năng kiểm thử (TEST-01 đến TEST-03): đồng hồ truyền vào, bản build test, agent giả.
- Kết quả chạy không ghi trong file test, mà ở issue "Chạy test <phiên bản>".

## 2026-12-02 · SRS chung bản 1.0 (#9)

- Thêm `docs/product/SRS.md`: quy ước mã, mô hình dữ liệu khái niệm, 13 ràng buộc sẵn sàng cloud, yêu cầu Windows, yêu cầu phi chức năng.
- Quy ước mã: `NT-<NHÓM>-xx` cho dòng checklist, `FR-<NHÓM>-xx` cho FR (mỗi FR truy về một dòng NT), `TC-<NHÓM>-xx` cho test case.
- Hỗ trợ chính thức Windows 11 x64. Đóng gói bằng installer NSIS, chưa ký số, cập nhật bằng tay.
- Hạn chót lưu theo UTC. Ngày của bản ghi thời gian lưu lúc tạo. Tuần bắt đầu Thứ Hai (ISO). Giao diện sáng/tối là cài đặt của máy.
- Glossary thêm thuật ngữ **Tuần**.

## 2026-12-02 · PRD tổng quan bản 1.0 (#8)

- Thêm `docs/product/PRD.md`: vấn đề, người dùng, mục tiêu và tiêu chí xong, 12 nhóm tính năng kèm mức ưu tiên, kiến trúc thông tin, danh mục màn hình, sau 1.0.
- Bản 1.0 để chính người làm sản phẩm dùng hằng ngày trước; chưa đo chỉ số, không telemetry.
- Điều hướng: thanh trái Hôm nay, Bảng, Lịch, Tập trung (cuối thanh: Thùng rác, Cài đặt); thanh bên phải dùng chung cho ba màn; việc và mục tiêu mở bằng popup.
- Widget nổi nâng lên bắt buộc, là dạng thu nhỏ của Tập trung. Tab Agent ẩn khi chưa có Claude Code.

## 2026-12-02 · Vòng đời của một việc (#7)

- Việc có bốn trạng thái: Đã xếp, Drift, Hoàn thành, Đã xoá. Thuật ngữ chuẩn đổi từ "Task" thành "Việc" (code vẫn là `task`).
- Bỏ Rollover: việc dở giữ nguyên ngày dự định và hiện ở khu Cần xử lý của màn Hôm nay; hết ngày thứ 4 trong lịch làm việc thì trôi vào Drift, trừ việc quá hạn và instance.
- Let it snow là nút duyệt thẻ của Snow Path, không có trạng thái "ngày đã khép". Thùng rác giữ 30 ngày; Keep / Let go ở Weekly Settle.
- Glossary gỡ Rollover và trạng thái Lưu trữ cũ; thêm Việc dở, Cần xử lý, Trôi vào Drift, Let it snow, Hoàn thành, Thùng rác, Keep / Let go.

## 2026-12-02 · Chốt danh sách tính năng bản 1.0 (#6)

- 12 nhóm tính năng cho `docs/product/features/`, kèm `docs/product/mcp-local.md` là hợp đồng tool cho agent.
- Ba nhịp Morning Rise, Snow Path, Weekly Settle chạy bằng agent trên Claude Code của người dùng (ADR-0002); app vẫn dùng đủ khi không có agent.
- Sun Arc, sức chứa, thanh cân bằng chuyển sang sau 1.0. Thêm mục tiêu, channel, chế độ tập trung, Google Calendar.
- Viết lại mục định vị và concept trong `context/CONTEXT.md`; "nghi thức" đổi thành "nhịp"; glossary thêm Drift, Channel, Mục tiêu và các thuật ngữ thời gian.

## 2026-12-01 · Cấu trúc lại repo

- Chia repo thành `context/`, `design/`, `apps/`, `docs/`, `planning/`, `scripts/`, `soucre/`. Mỗi folder có `CLAUDE.md` riêng; `CLAUDE.md` gốc giữ rule chung và bản đồ folder.
- Đổi tiền tố tầng component: `_EL_` Element, `_MC_` Main Component, `_SF_` Snowflake, `_TP_` Template.
- Tạo sẵn khung thư mục của app trong `apps/`.
