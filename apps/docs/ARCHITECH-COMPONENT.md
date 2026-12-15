Bản đồ toàn bộ component của Snow Rise theo bốn tầng. Doc này cho biết mỗi component nằm ở đâu, dựng từ gì và đang được ai dùng, để biết sửa một component sẽ ảnh hưởng tới đâu. Quy tắc tầng (ai được dùng ai, folder, đặt tên) nằm ở `design/.rules/MAIN-COMPONENT-RULE.md`, mục Tầng main component. Prop, variant và quy tắc chi tiết của từng component nằm ở design doc của chính component đó.

```
_EL_ (47)  →  _MC_ (34)       →  _SF_ (35)  →  _TP_ (5)  →  Page
Element       Main Component     Snowflake     Template     1 _TP_ làm root + các _SF_ trong slot
```

Cộng 15 component ở mục Draft, không tính vào bốn tầng.

Mũi tên chỉ chiều được dùng: tầng bên phải dựng từ tầng bên trái, không bao giờ ngược lại.

## Cách đọc bảng

- **Component:** tên, bấm để mở component trong Subframe.
- **ID:** id của component, dùng cho tool và code.
- **Mô tả, Dùng khi:** tóm tắt từ design doc; chữ sau "→" là component nên dùng thay trong trường hợp đó.
- **Dựng từ:** các component khác nằm trực tiếp trong code, kể cả nội dung mặc định của slot (phần này chỉ để xem trước, bị bỏ khi export).
- **Dùng trong:** chiều ngược lại của "Dựng từ", chỉ tính component, không tính page.

## Cập nhật

Khi nào và sửa gì trong file này: xem `design/.rules/MAIN-COMPONENT-RULE.md` (mục Việc đi kèm) và `design/.rules/CONNECT-CODE-RULE.md`. Lần cập nhật cuối: 15/12/2026 (#106: chuyển 12 component của tính năng đã bỏ vào folder Draft; ghi sáu component chưa có dòng vào mục Lệch cấu trúc; #122: vẽ lại Splash và onboarding, thêm _EL_IntroCard, _EL_StepDots, _EL_WorkHoursSlider, _MC_ConnectStatus, năm _SF_ mới, sửa _TP_Onboarding, chuyển ba _SF_ onboarding cũ vào Draft).

## Element · `_EL_` (47)

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|
| [_EL_Avatar](https://app.subframe.com/3b0e90d7a62f/design/aa5fcddb-b8c3-4a24-8ef1-39a8a32ea3e6/edit) | `aa5fcddb-b8c3-4a24-8ef1-39a8a32ea3e6` | Ảnh tròn của một người, hiện ảnh hoặc chữ cái đầu tên. | Nhận diện người dùng đang đăng nhập hoặc chủ của một mục. Logo app → Logo. | — | — |
| [_EL_Badge](https://app.subframe.com/3b0e90d7a62f/design/9d52f58b-ea1a-40f2-8d15-96f4259d516e/edit) | `9d52f58b-ea1a-40f2-8d15-96f4259d516e` | Nhãn nhỏ chỉ để đọc: trạng thái, số đếm hoặc phân loại, nền nhạt; tô icon theo mức Priority (iconColor), tnum (tabular). | Trạng thái hoặc số đếm cạnh nội dung (quá hạn, AI, "3"); giờ timebox trên card theo màu channel. Bấm được → Chip. | — | _MC_ActionRow, _MC_TaskCard, _MC_TaskDetail, _SF_AgentSetupCard, _SF_BucketSection, _SF_PlanChangeRow (Draft), _SF_PlanningAgentCard (Draft), _SF_ReviewTaskRow (Draft) |
| [_EL_Banner](https://app.subframe.com/3b0e90d7a62f/design/30aa00c7-2340-46b3-9972-53340b637564/edit) | `30aa00c7-2340-46b3-9972-53340b637564` | Dải ngang hiện trạng thái hoặc thông báo kéo dài, có hành động và nút đóng. | Trạng thái còn đúng tới khi xử lý (offline, mất kết nối lịch), cảnh báo view hiện tại. Xác nhận hành động → Toast. | _EL_Button | _MC_TaskDetail, _SF_DayEmptyState (Draft), _SF_StatusBanner |
| [_EL_Button](https://app.subframe.com/3b0e90d7a62f/design/ef35a780-490c-42f6-bee5-bc82c00893be/edit) | `ef35a780-490c-42f6-bee5-bc82c00893be` | Nút bấm có nhãn chữ và icon tuỳ chọn, kích hoạt một hành động. | Xác nhận, gửi, hành động phụ hoặc nguy hiểm (Xoá), ô giữ chỗ "thêm" (dashed). Chỉ icon → IconButton. | — | _EL_Banner, _MC_ActionRow, _MC_CalendarPanel, _MC_Card, _MC_DatePicker, _MC_Dialog, _MC_EmptyState, _MC_Form, _MC_SidePanel, _MC_TaskDetail, _MC_Toast, _MC_Toolbar, _SF_AgentSetupCard, _SF_AiChangeChip, _SF_AppToolbar, _SF_ArchiveRow, _SF_ChannelFilter, _SF_ChatComposer, _SF_ConnectionCard, _SF_DayEmptyState (Draft), _SF_DayPickerPopover, _SF_FocusSection, _SF_FocusTimer, _SF_OnboardingAgent, _SF_OnboardingCalendar, _SF_OnboardingWelcome, _SF_OnboardingWorkHours, _SF_PlanChangeRow (Draft), _SF_PlanningAgentCard (Draft), _SF_SchedulePopover, _SF_StatusBanner, _SF_Toast, _TP_FocusLayout |
| [_EL_ChannelDot](https://app.subframe.com/3b0e90d7a62f/design/e2e709c4-7381-4c21-9083-24b5e052c7c4/edit) | `e2e709c4-7381-4c21-9083-24b5e052c7c4` | Chấm tròn 8 px mang một trong 12 màu channel hoặc xám (none). | Đánh dấu channel dạng gọn khi tên đã hiện chỗ khác: chú thích, bộ lọc, bên trong chip, tag. Kèm "#tên" thì dùng ChannelTag. | — | _EL_ChannelTag, _EL_Chip, _SF_ChannelFilter, _SF_FocusBar |
| [_EL_ChannelTag](https://app.subframe.com/3b0e90d7a62f/design/4a9e61fe-0438-46bd-a921-3f16ebdf3f27/edit) | `4a9e61fe-0438-46bd-a921-3f16ebdf3f27` | Nhãn channel gồm chấm màu và tên "#tên". | Hiện channel của task trên TaskCard, ô soạn nhanh, chi tiết task. Không tô nền đặc; bộ lọc bấm được thì dùng Chip. | _EL_ChannelDot | _MC_TaskCard, _SF_ArchiveRow, _SF_FocusTimer, _SF_ReviewTaskRow (Draft), _TP_FocusLayout |
| [_EL_Checkbox](https://app.subframe.com/3b0e90d7a62f/design/1dc44db4-50fb-436c-a436-1d2d54067a23/edit) | `1dc44db4-50fb-436c-a436-1d2d54067a23` | Ô vuông nhỏ kèm nhãn, bật hoặc tắt một lựa chọn độc lập. | Lựa chọn có / không trong form, danh sách; nhiều lựa chọn trong CheckboxGroup. Có hiệu lực ngay → Toggle. | — | _EL_Subtask, _MC_CalendarPanel, _MC_CheckboxGroup, _MC_Form, _SF_ChannelFilter, _SF_FocusBar, _SF_FocusSection, _SF_PlanChangeRow (Draft), _TP_FocusLayout |
| [_EL_CheckButton](https://app.subframe.com/3b0e90d7a62f/design/c0efbd41-597c-4765-b3e6-efa3c94e3951/edit) | `c0efbd41-597c-4765-b3e6-efa3c94e3951` | Nút tròn đánh dấu hoàn thành task: vòng ✓ nét khi chưa xong, ✓ đặc khi xong. | Nút hoàn thành cạnh tiêu đề task (TaskDetail), mọi chỗ đánh dấu xong cả task bằng một click. Tick subtask thì dùng Checkbox. | — | _MC_TaskCard, _MC_TaskDetail |
| [_EL_Chip](https://app.subframe.com/3b0e90d7a62f/design/1183de4a-b668-4333-b36e-8d039e00149a/edit) | `1183de4a-b668-4333-b36e-8d039e00149a` | Viên nhỏ hiện một thuộc tính ngắn, có icon hoặc chấm channel và nút gỡ ×. | Hiện / chọn thuộc tính task tại chỗ (channel, ngày, thời lượng, Priority), bộ lọc, ô "thêm" (empty). Chỉ đọc → Badge. | _EL_ChannelDot | _MC_ChannelDropdown, _MC_DateDropdown, _MC_DurationDropdown, _MC_PriorityDropdown, _MC_TaskDetail, _SF_ActualTimePrompt (Draft), _SF_SchedulePopover, _SF_TaskPropertyChips |
| [_EL_CommandSnippet](https://app.subframe.com/3b0e90d7a62f/design/6e0cab25-0c85-44a2-95db-968ad409e798/edit) | `6e0cab25-0c85-44a2-95db-968ad409e798` | Ô một dòng hiện lệnh hoặc đoạn mã để sao chép, slot hành động bên phải. | Hiện lệnh terminal, cấu hình, URL hoặc key cần sao chép chính xác; đặt trong SetupStep hoặc AgentSetupCard. Chữ sửa được thì dùng TextField. | — | _SF_AgentSetupCard |
| [_EL_CompletionMarker](https://app.subframe.com/3b0e90d7a62f/design/5761a882-889d-4de4-8ce4-a16296c0e12c/edit) | `5761a882-889d-4de4-8ce4-a16296c0e12c` | Chấm tròn xanh lá có ✓, đánh dấu giờ một task hoàn thành trên lưới lịch. | Lớp "Task đã hoàn thành" của CalendarPanel, đặt ở mép trái lưới tại giờ xong. Nút đánh dấu xong → CheckButton. | — | _MC_CalendarPanel, _SF_CalendarPanel |
| [_EL_DropTimeLabel](https://app.subframe.com/3b0e90d7a62f/design/fe0b77eb-662f-4c1f-8c1a-0acb86076f63/edit) | `fe0b77eb-662f-4c1f-8c1a-0acb86076f63` | Nhãn nền tối hiện khoảng giờ task đang kéo sẽ rơi vào trên lịch. | Chỉ trong lúc kéo task vào CalendarPanel, cạnh khối xem trước chỗ thả. Giờ của timebox đã đặt dùng TimeboxBlock. | _EL_Text | _SF_CalendarPanel |
| [_EL_FieldHelp](https://app.subframe.com/3b0e90d7a62f/design/eaef2532-49b9-470c-b363-e5686bccd704/edit) | `eaef2532-49b9-470c-b363-e5686bccd704` | Dòng chữ trợ giúp hoặc báo lỗi dưới ô nhập, có icon lỗi khi variant error. | Không dùng riêng. Là phần của TextField, TextArea, Select, NumberInput, TimeInput, đặt qua prop helpText và variant của chúng. | — | _EL_NumberInput, _EL_Select, _EL_TextArea, _EL_TextField, _EL_TimeInput |
| [_EL_Heading](https://app.subframe.com/3b0e90d7a62f/design/deea475b-376c-4e19-a315-9b52329b22c7/edit) | `deea475b-376c-4e19-a315-9b52329b22c7` | Tiêu đề của một màn, panel hoặc nhóm nội dung đứng riêng. | Tiêu đề màn Cài đặt, bước wizard, panel, nhóm nội dung không nằm trong component có sẵn prop title. Đoạn chữ thì dùng Text. | — | _SF_DayColumnHeader, _SF_OnboardingAgent, _SF_OnboardingCalendar, _SF_OnboardingWelcome, _SF_OnboardingWorkHours |
| [_EL_HistoryItem](https://app.subframe.com/3b0e90d7a62f/design/a20f6be2-4776-4c89-9878-1182f56c16eb/edit) | `a20f6be2-4776-4c89-9878-1182f56c16eb` | Một dòng trong dòng thời gian lịch sử: chấm, đường nối dọc và câu kèm giờ. | Lịch sử chỉnh sửa task trong TaskDetail, log thay đổi, hoạt động trợ lý. Thông báo cần hành động thì dùng Toast / Banner. | _EL_Text | _MC_TaskDetail |
| [_EL_Icon](https://app.subframe.com/3b0e90d7a62f/design/b9cc9032-b9d7-450a-a39b-f7641737cf1f/edit) | `b9cc9032-b9d7-450a-a39b-f7641737cf1f` | Một icon tĩnh bộ Solar, không bấm được, cỡ 16 / 20 px, màu theo token object-*. | Icon trang trí hoặc báo trạng thái bên trong _MC_ / _SF_ / _TP_ (dấu cộng, chờ đồng bộ, lặp, đồng hồ cát). Bấm được → IconButton; kèm nhãn → prop icon của Badge / Chip. | — | _MC_ConnectStatus, _MC_TaskCard, _MC_TimeboxBlock, _SF_AddTaskRow, _SF_DayColumnHeader |
| [_EL_IconButton](https://app.subframe.com/3b0e90d7a62f/design/f5cd742a-e4e0-482b-bc9d-6679f433f139/edit) | `f5cd742a-e4e0-482b-bc9d-6679f433f139` | Nút vuông chỉ có icon cho hành động gọn trong toolbar, dòng, card. | Hành động quen thuộc gói được trong icon (⋯, ✕, cài đặt, xoá) khi chỗ hẹp; luôn kèm Tooltip. | — | _EL_SearchInput, _EL_Subtask, _MC_ActionRow, _MC_CalendarPanel, _MC_DateDropdown, _MC_DatePicker, _MC_Dialog, _MC_Popover, _MC_RightRail, _MC_SidePanel, _MC_TaskDetail, _MC_Toast, _MC_Toolbar, _SF_ActualTimePrompt (Draft), _SF_AgentSetupCard, _SF_AppToolbar, _SF_ChatComposer, _SF_DayColumnHeader, _SF_DayPickerPopover, _SF_FocusBar, _SF_FocusTimer, _SF_RightRail, _SF_SchedulePopover, _SF_Toast, _TP_FocusLayout, _TP_RitualLayout (Draft), _TP_SettingsLayout |
| [_EL_IntroCard](https://app.subframe.com/3b0e90d7a62f/design/683da120-3e96-458c-a2aa-a3c6867fcd09/edit) | `683da120-3e96-458c-a2aa-a3c6867fcd09` | Card giới thiệu một điều Snow Rise giúp người dùng: icon trong ô vuông, tiêu đề, một câu mô tả; xám lúc thường, đổi màu khi rê chuột (color). | Ba card của màn Giới thiệu trong onboarding. Card chọn được → CheckboxCard; khối nội dung chung → Card. | — | _SF_OnboardingWelcome |
| [_EL_Kbd](https://app.subframe.com/3b0e90d7a62f/design/a24e7140-9628-4c90-9021-7a1c8e5ae84e/edit) | `a24e7140-9628-4c90-9021-7a1c8e5ae84e` | Ô phím nhỏ hiện một phím của phím tắt (Ctrl, K, Enter). | Phím tắt trong Tooltip, Menu, NavItem, Combobox; mỗi phím một Kbd, tên phím kiểu Windows. | — | _EL_NavItem, _EL_StaticMenu, _EL_Tooltip, _MC_AddTaskPopup, _MC_Combobox, _MC_Menu, _MC_Sidebar, _MC_TaskDetail, _SF_AddTaskRow, _SF_AppSidebar, _SF_AppToolbar, _SF_DayPickerPopover, _TP_SettingsLayout |
| [_EL_Link](https://app.subframe.com/3b0e90d7a62f/design/356363e2-0a1f-4213-9ccb-88ff0387518b/edit) | `356363e2-0a1f-4213-9ccb-88ff0387518b` | Chữ gạch chân bấm được, dẫn tới trang, tài liệu hoặc màn khác. | "Tìm hiểu thêm", mở tài liệu hay trang ngoài, chuyển màn từ trong câu. Hành động (lưu, xoá) thì dùng Button. | — | _SF_OnboardingAgent, _SF_OnboardingWelcome, _SF_PlanningAgentCard (Draft) |
| [_EL_Logo](https://app.subframe.com/3b0e90d7a62f/design/528b0d3c-ca43-41b4-a719-b7b653625c2a/edit) | `528b0d3c-ca43-41b4-a719-b7b653625c2a` | Cụm nhận diện brand Snow Rise: biểu tượng bông tuyết sáu mũi tên và chữ "Snow Rise", nhiều bố cục. | Hiện brand ở khung app (Header, Sidebar), màn chào và onboarding. Chỉ cần một phần thì dùng variant no-text / no-mark. | _EL_LogoMark, _EL_LogoText | _MC_Header, _MC_Sidebar, _SF_Splash |
| [_EL_LogoMark](https://app.subframe.com/3b0e90d7a62f/design/6aebd5e0-d281-4c62-bf02-84c9f4633ea6/edit) | `6aebd5e0-d281-4c62-bf02-84c9f4633ea6` | Biểu tượng của logo: sáu mũi tên hướng vào tâm ghép thành bông tuyết, màu cam, nhiều cỡ. | Không dùng riêng. Là phần của Logo; cần chỉ biểu tượng thì dùng Logo variant no-text. | — | _EL_Logo |
| [_EL_LogoText](https://app.subframe.com/3b0e90d7a62f/design/d5e47a0a-76e7-4c81-94db-0f453f070de0/edit) | `d5e47a0a-76e7-4c81-94db-0f453f070de0` | Chữ "Snow Rise" của logo, ba cỡ (prop size). | Không dùng riêng. Là phần của Logo; cần chỉ chữ thì dùng Logo variant no-mark. | — | _EL_Logo |
| [_EL_NavItem](https://app.subframe.com/3b0e90d7a62f/design/a98a80c2-b771-4cc9-b436-d1aac0100572/edit) | `a98a80c2-b771-4cc9-b436-d1aac0100572` | Một dòng điều hướng trong sidebar: icon, nhãn, chấm chú ý, phím tắt khi hover. | Link tới một khu vực của app trong Sidebar và đánh dấu khu vực đang mở. Đổi view cùng màn → Tabs. | _EL_Kbd | _MC_Sidebar, _SF_AppSidebar, _TP_SettingsLayout |
| [_EL_NowIndicator](https://app.subframe.com/3b0e90d7a62f/design/03b62388-04d0-4e6f-945e-f89b9dc71a8c/edit) | `03b62388-04d0-4e6f-945e-f89b9dc71a8c` | Vạch giờ hiện tại trên lưới lịch: chấm và vạch ngang đỏ. | Đánh dấu "bây giờ" trên lưới giờ của CalendarPanel; ngày đã qua thì không đặt. Ngăn vùng → Separator. | — | _MC_CalendarPanel, _SF_CalendarPanel |
| [_EL_NumberInput](https://app.subframe.com/3b0e90d7a62f/design/4ba51552-7834-4dce-ae74-191d82cec433/edit) | `4ba51552-7834-4dce-ae74-191d82cec433` | Ô nhập gọn cho một số nguyên, có Stepper tăng / giảm và đơn vị. | Nhập số đếm hoặc thời lượng trong cài đặt (phút, ngày), hay tăng giảm từng bước. Giờ đồng hồ → TimeInput. | _EL_FieldHelp, _EL_Stepper | — |
| [_EL_ProgressBar](https://app.subframe.com/3b0e90d7a62f/design/3b106055-82eb-4edd-b518-591024033058/edit) | `3b106055-82eb-4edd-b518-591024033058` | Thanh mảnh chỉ hiển thị tiến độ, ghép từ một hoặc nhiều đoạn màu. | Tiến độ ngày, khối lượng so với ngưỡng, phân bổ thời gian theo channel. Kéo chọn giá trị → RangeSlider. | — | _SF_DayColumnHeader, _SF_FocusBar, _SF_FocusTimer, _SF_WorkloadMeter (Draft), _TP_FocusLayout |
| [_EL_RangeSlider](https://app.subframe.com/3b0e90d7a62f/design/ab3a387b-fbbc-4085-848a-118c6b1e9bbf/edit) | `ab3a387b-fbbc-4085-848a-118c6b1e9bbf` | Rãnh ngang có hai nút kéo, đánh dấu một khoảng đã chọn. | Chọn một khoảng liên tục bằng cách kéo, hoặc làm thanh kéo bên trong WorkHoursSlider. Giờ làm có số lớn và thang đo thì dùng WorkHoursSlider. | — | _EL_WorkHoursSlider, _SF_WorkHoursRange (Draft) |
| [_EL_SearchInput](https://app.subframe.com/3b0e90d7a62f/design/6b57ea9b-4ade-467c-9906-20e66f770224/edit) | `6b57ea9b-4ade-467c-9906-20e66f770224` | Ô tìm kiếm một dòng, icon kính lúp và nút xoá nội dung tuỳ chọn. | Tìm task, channel hoặc lọc danh sách theo chữ gõ vào. Nhập dữ liệu có nhãn thì dùng TextField; chọn từ danh sách dài thì Combobox. | _EL_IconButton | — |
| [_EL_Select](https://app.subframe.com/3b0e90d7a62f/design/83f29715-2181-46f9-8d93-31a91f916514/edit) | `83f29715-2181-46f9-8d93-31a91f916514` | Ô thả xuống chọn một giá trị từ danh sách ngắn cố định. | Chọn đúng một giá trị trong 5–15 mục biết trước. Danh sách dài cần tìm → Combobox; 2–5 mục → RadioGroup. | _EL_FieldHelp | _MC_Form, _SF_OnboardingWorkHours, _SF_SchedulePopover |
| [_EL_Separator](https://app.subframe.com/3b0e90d7a62f/design/1b266787-d92b-48eb-913f-86d2fe1d59bc/edit) | `1b266787-d92b-48eb-913f-86d2fe1d59bc` | Đường kẻ mảnh ngăn hai vùng nội dung, ngang hoặc dọc, liền hoặc nét đứt (dashed). | Ngăn các nhóm trong page hoặc hai cột khi khoảng trắng không đủ. Ngăn item Menu thì dùng Menu.DropdownDivider, Sidebar thì Sidebar.Divider. | — | _MC_CalendarPanel, _MC_Sidebar, _SF_AppToolbar, _SF_ChannelFilter, _SF_DayPickerPopover |
| [_EL_SetupStep](https://app.subframe.com/3b0e90d7a62f/design/1738dba3-a7ae-4f6d-9799-d9ef42963c08/edit) | `1738dba3-a7ae-4f6d-9799-d9ef42963c08` | Một bước đánh số trong hướng dẫn cài đặt: số tròn, tiêu đề, mô tả, nội dung. | Liệt kê các bước người dùng tự làm bằng tay (cài đặt, sao chép lệnh, dán key) trong AgentSetupCard hoặc onboarding. Tiến độ wizard thì dùng Steps. | — | _SF_AgentSetupCard |
| [_EL_Skeleton](https://app.subframe.com/3b0e90d7a62f/design/b7ad2dc4-88de-4e40-891a-b70dc4f3768d/edit) | `b7ad2dc4-88de-4e40-891a-b70dc4f3768d` | Hình giữ chỗ xám thay nội dung lúc tải, giữ bố cục không xô lệch. | Lần tải đầu của danh sách, card, panel, lịch đã biết hình dạng. Bận ngắn trên nút → Spinner. | — | _MC_SidePanel |
| [_EL_Spinner](https://app.subframe.com/3b0e90d7a62f/design/fe505bce-fa27-45ed-9608-9d88a763b469/edit) | `fe505bce-fa27-45ed-9608-9d88a763b469` | Vòng xoay nhỏ báo đang tải hoặc đang xử lý, chưa biết bao lâu. | Nút hoặc ô nhập đang bận, vùng nhỏ đang tải chưa biết bố cục. Đã biết hình dạng → Skeleton. | — | _MC_ConnectStatus, _SF_PlanningAgentCard (Draft) |
| [_EL_StaticMenu](https://app.subframe.com/3b0e90d7a62f/design/46b5e69c-8004-4f47-872e-c203102dc6f7/edit) | `46b5e69c-8004-4f47-872e-c203102dc6f7` | Thân menu tĩnh luôn mở (Item, Label, Divider) để vẽ trạng thái "menu đang mở" trên canvas; có icon, phím tắt Kbd, mục đang chọn, item danger. | Dựng `_MC_` / `_SF_` vẽ menu đang mở trên page tĩnh (ví dụ _MC_DurationMenu). Dropdown thật trong code → _MC_Menu. Page không đặt trực tiếp mà qua một _SF_. Trước 24/11/2026 tên là _SF_TaskActionMenu. | _EL_Kbd | _MC_DurationMenu |
| [_EL_StepDots](https://app.subframe.com/3b0e90d7a62f/design/54eec09b-ccdf-4525-94db-4e99a066b109/edit) | `54eec09b-ccdf-4525-94db-4e99a066b109` | Bốn chấm tiến trình của onboarding, chấm của màn đang xem đậm (step). | Đáy các màn Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent. Tiến độ có lượng → ProgressBar. | — | _SF_OnboardingAgent, _SF_OnboardingCalendar, _SF_OnboardingWelcome, _SF_OnboardingWorkHours |
| [_EL_Stepper](https://app.subframe.com/3b0e90d7a62f/design/3e680146-635c-48fc-a64f-696f27fb3761/edit) | `3e680146-635c-48fc-a64f-696f27fb3761` | Cặp nút mũi tên tăng / giảm một giá trị số. | Không dùng riêng. Là phần của NumberInput và TimeInput. Không nhầm với Steps (các bước của luồng). | — | _EL_NumberInput, _EL_TimeInput |
| [_EL_Subtask](https://app.subframe.com/3b0e90d7a62f/design/514d9ff4-a6b7-4e6d-9b40-efd99f9f4365/edit) | `514d9ff4-a6b7-4e6d-9b40-efd99f9f4365` | Một dòng nhiệm vụ phụ: Checkbox, nhãn và nút xoá hiện khi rê chuột. | Danh sách nhiệm vụ phụ trong chi tiết task, mọi danh sách việc con tick và xoá được tại chỗ. Xong cả task thì dùng CheckButton. | _EL_Checkbox, _EL_IconButton, _EL_Text | _MC_TaskDetail |
| [_EL_Text](https://app.subframe.com/3b0e90d7a62f/design/16c2f9c6-b3a7-4a73-a687-3fd60e3c41a5/edit) | `16c2f9c6-b3a7-4a73-a687-3fd60e3c41a5` | Đoạn chữ đứng riêng dùng đúng token chữ của theme, có gạch ngang và tnum. | Câu mô tả, nhãn phụ, giá trị đứng riêng, và mọi chữ bên trong `_MC_` trở lên không phải prop của element con. Tiêu đề thì dùng Heading. | — | _EL_DropTimeLabel, _EL_HistoryItem, _EL_Subtask, _EL_TimeStat, _MC_CalendarPanel, _MC_ConnectStatus, _MC_Popover, _MC_SidePanel, _MC_TaskCard, _MC_TaskDetail, _MC_TimeboxBlock, _SF_AddTaskRow, _SF_ChannelFilter, _SF_DayColumnHeader, _SF_OnboardingAgent, _SF_OnboardingCalendar, _SF_OnboardingWelcome, _SF_Splash |
| [_EL_TextArea](https://app.subframe.com/3b0e90d7a62f/design/fedeaf5e-36b9-4f12-8ad8-8dc3a09664a6/edit) | `fedeaf5e-36b9-4f12-8ad8-8dc3a09664a6` | Ô nhập nhiều dòng cho chữ tự do dài, có nhãn và help text / lỗi. | Chữ có thể dài hơn một dòng: ghi chú, mô tả task hay cài đặt. Một dòng → TextField. | _EL_FieldHelp | — |
| [_EL_TextField](https://app.subframe.com/3b0e90d7a62f/design/fe7bda01-1367-4dbd-82da-b2c69ade5f28/edit) | `fe7bda01-1367-4dbd-82da-b2c69ade5f28` | Ô nhập một dòng cho chữ ngắn tự do, có nhãn, icon và help text / lỗi. | Gõ chữ ngắn tự do trong form, cài đặt; borderless cho ô tiêu đề trong khung đã có viền. Tìm kiếm → SearchInput. | _EL_FieldHelp | _MC_AddTaskPopup, _MC_Form, _SF_PlanningAgentCard (Draft) |
| [_EL_TimeInput](https://app.subframe.com/3b0e90d7a62f/design/bd4fd351-0be7-456c-902f-7b29d7ce3da0/edit) | `bd4fd351-0be7-456c-902f-7b29d7ce3da0` | Ô nhập giờ trong ngày (24h, "09:40"), có icon đồng hồ và Stepper. | Đặt một mốc giờ: bắt đầu / kết thúc làm việc, giờ nhắc, giờ bắt đầu timebox. Khoảng giờ → WorkHoursRange. | _EL_FieldHelp, _EL_Stepper | _MC_SettingRow, _SF_DayScheduleRow (Draft) |
| [_EL_TimeStat](https://app.subframe.com/3b0e90d7a62f/design/29ec952a-eace-4d83-bf46-0a5a8e4ae11e/edit) | `29ec952a-eace-4d83-bf46-0a5a8e4ae11e` | Ô số liệu thời gian bấm được: nhãn ở trên, giá trị tnum ở dưới. | Hiện và mở menu sửa thời lượng Thực tế / Kế hoạch trong chi tiết task, làm trigger kiểu stat của DurationDropdown. | _EL_Text | _MC_DurationDropdown, _MC_TaskDetail |
| [_EL_Toggle](https://app.subframe.com/3b0e90d7a62f/design/ecd1e56d-0077-4b43-a79a-97e420d8d0e3/edit) | `ecd1e56d-0077-4b43-a79a-97e420d8d0e3` | Công tắc viên thuốc bật / tắt một cài đặt, có hiệu lực ngay. | Bật tắt cài đặt lưu ngay, thường trong SettingRow, DayScheduleRow; luôn bật thì checked + disabled. | — | _MC_Form, _SF_DayScheduleRow (Draft) |
| [_EL_ToggleGroup](https://app.subframe.com/3b0e90d7a62f/design/f842bf32-d78b-4746-9665-2689c45ef4fe/edit) | `f842bf32-d78b-4746-9665-2689c45ef4fe` | Hàng nút nhỏ có viền, một nút đang chọn, để chuyển giữa vài lựa chọn ngắn. | Đổi view hoặc chế độ với 2–6 lựa chọn ngắn, áp dụng ngay (Ngày / Tuần, thời lượng đặt sẵn). Chuyển vùng nội dung thì dùng Tabs. | — | _SF_AppToolbar |
| [_EL_Tooltip](https://app.subframe.com/3b0e90d7a62f/design/a250c2b9-d61d-4e58-b095-dfdcddc948c7/edit) | `a250c2b9-d61d-4e58-b095-dfdcddc948c7` | Nhãn nhỏ nền tối khi hover / focus, gọi tên control, kèm phím tắt. | Gọi tên control chỉ có icon, hiện phím tắt, hiện đủ chữ bị cắt. Có nút hoặc form → Popover. | _EL_Kbd | _TP_RitualLayout (Draft) |
| [_EL_WorkHoursSlider](https://app.subframe.com/3b0e90d7a62f/design/53035ccc-4dc6-4ec8-9889-cac9bd9f0222/edit) | `53035ccc-4dc6-4ec8-9889-cac9bd9f0222` | Chọn giờ làm trong ngày: số giờ lớn, thanh kéo hai đầu 00:00–24:00 và thang đo giờ; dragging cho đầu đang kéo. | Màn Chọn giờ làm việc của onboarding. Khoảng giá trị không phải giờ làm → RangeSlider. | _EL_RangeSlider | _SF_OnboardingWorkHours |

## Main Component · `_MC_` (34)

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|
| [_MC_ActionRow](https://app.subframe.com/3b0e90d7a62f/design/4064ddcc-243a-4a90-83a3-bb3cd63e9c06/edit) | `4064ddcc-243a-4a90-83a3-bb3cd63e9c06` | Hàng ngang không nền, không viền: nhãn / badge bên trái, nút hành động bên phải. | Xếp ngang vài component ngay cạnh khối nội dung nó tác động. Không thay Toolbar, SettingRow hay hàng nút Dialog. | _EL_Badge, _EL_Button, _EL_IconButton | — |
| [_MC_AddTaskPopup](https://app.subframe.com/3b0e90d7a62f/design/668b6970-2f3d-4d99-9a44-40cf7abc4538/edit) | `668b6970-2f3d-4d99-9a44-40cf7abc4538` | Panel thêm nhanh task: ô tiêu đề, hàng dropdown thuộc tính và gợi ý Enter. | Dựng _SF_AddTaskPopup. Page không dùng trực tiếp; thêm tại chỗ trong cột ngày dùng _SF_AddTaskRow. | _EL_Kbd, _EL_TextField, _MC_ChannelDropdown, _MC_DateDropdown, _MC_DurationDropdown, _MC_PriorityDropdown | _SF_AddTaskPopup |
| [_MC_CalendarPanel](https://app.subframe.com/3b0e90d7a62f/design/ab1beaf7-00f1-40d4-9c7e-3c1e76d5a9a5/edit) | `ab1beaf7-00f1-40d4-9c7e-3c1e76d5a9a5` | Panel lịch 340 px bên phải: header có bộ lọc, lưới giờ và lớp events. | Dựng _SF_CalendarPanel hoặc làm nội dung xem trước cho slot panel của `_TP_`. Page không đặt trực tiếp. | _EL_Button, _EL_Checkbox, _EL_CompletionMarker, _EL_IconButton, _EL_NowIndicator, _EL_Separator, _EL_Text, _MC_Popover | _SF_CalendarPanel |
| [_MC_Card](https://app.subframe.com/3b0e90d7a62f/design/642f4d67-1700-4ce1-a5e3-07d790021354/edit) | `642f4d67-1700-4ce1-a5e3-07d790021354` | Khung có viền gồm icon, tiêu đề, mô tả tuỳ chọn và nội dung tự do. | Gom nội dung hoặc cài đặt liên quan vào một khối, hoặc ô tóm tắt bấm được. Task trên board → TaskCard. | _EL_Button | — |
| [_MC_ChannelDropdown](https://app.subframe.com/3b0e90d7a62f/design/461cd564-f59d-47a8-942d-7ea733d43512/edit) | `461cd564-f59d-47a8-942d-7ea733d43512` | Chip channel (chấm màu + #tên) mở menu chọn channel; hover hiện × để bỏ. | Chọn hoặc bỏ channel của task tại chỗ (popup thêm task, chi tiết task). Chỉ hiện channel thì dùng _EL_ChannelTag. | _EL_Chip, _MC_Menu | _MC_AddTaskPopup, _MC_TaskDetail, _SF_TaskPropertyChips |
| [_MC_CheckboxGroup](https://app.subframe.com/3b0e90d7a62f/design/807ace8a-b2c0-4365-8f12-7753a87e242e/edit) | `807ace8a-b2c0-4365-8f12-7753a87e242e` | Khung có nhãn sắp xếp nhiều Checkbox hoặc CheckboxCard, kèm help text tuỳ chọn. | Câu hỏi chọn được nhiều lựa chọn, cần chung tiêu đề (công cụ đang dùng, ngày trong tuần). Chọn một → RadioGroup. | _EL_Checkbox | — |
| [_MC_Collapse](https://app.subframe.com/3b0e90d7a62f/design/d68dc32b-ca76-44a8-9c5a-980ec5595d5e/edit) | `d68dc32b-ca76-44a8-9c5a-980ec5595d5e` | Mục mở ra / thu lại nội dung khi bấm dòng trigger (Accordion). | Ẩn nội dung phụ hoặc nâng cao tới khi cần, chia nội dung dài thành mục mở rộng được. View ngang hàng → Tabs. | — | — |
| [_MC_Combobox](https://app.subframe.com/3b0e90d7a62f/design/c7fb08ec-a24d-437c-af31-13bad167400e/edit) | `c7fb08ec-a24d-437c-af31-13bad167400e` | Panel danh sách có ô tìm ở trên, lựa chọn lọc được, dòng tạo mới và footer. | Chọn từ danh sách dài bằng cách gõ (channel, dự án), có thể tạo giá trị mới. Danh sách ngắn cố định → Select. | _EL_Kbd | — |
| [_MC_ConnectStatus](https://app.subframe.com/3b0e90d7a62f/design/6f9690d9-30d3-4686-8e15-c7918e690647/edit) | `6f9690d9-30d3-4686-8e15-c7918e690647` | Khung trạng thái một kết nối hay một lần dò: icon khái niệm, dòng trạng thái (spinner, ✓, dấu lỗi) kèm chữ, link tuỳ chọn, nút bên phải. | Khung kết nối Google Calendar, khung dò Claude Code ở onboarding; sau này khối dò ở Cài đặt › Agent và tab Agent. Dòng cài đặt có control → SettingRow; thông báo cả màn → Banner. | _EL_Icon, _EL_Spinner, _EL_Text | _SF_OnboardingAgent, _SF_OnboardingCalendar |
| [_MC_DateDropdown](https://app.subframe.com/3b0e90d7a62f/design/80c046c2-b00f-4c06-93a6-ad7373acf261/edit) | `80c046c2-b00f-4c06-93a6-ad7373acf261` | Chip ngày dự định mở menu bucket backlog và lịch tháng; hover hiện × để xoá. | Đặt, đổi, xoá ngày dự định của task tại chỗ. Chọn ngày trong form dùng _MC_DatePicker. | _EL_Chip, _EL_IconButton, _MC_DatePicker, _MC_Menu | _MC_AddTaskPopup, _MC_TaskDetail, _SF_TaskPropertyChips |
| [_MC_DatePicker](https://app.subframe.com/3b0e90d7a62f/design/ed517427-b3e3-4d2f-80bd-6de3d1404696/edit) | `ed517427-b3e3-4d2f-80bd-6de3d1404696` | Panel lịch tháng (T2…CN) để chọn một ngày, có nút chuyển tháng và lối tắt. | Chọn ngày đến hạn, ngày lên kế hoạch hoặc dời task. Chọn giờ → TimeInput; lịch trong ngày → DayColumn / CalendarPanel. | _EL_Button, _EL_IconButton | _MC_DateDropdown, _SF_DayPickerPopover |
| [_MC_Dialog](https://app.subframe.com/3b0e90d7a62f/design/b173da71-2572-42b9-81ea-f78011b149bb/edit) | `b173da71-2572-42b9-81ea-f78011b149bb` | Hộp modal giữa màn hình gồm tiêu đề, nội dung và hàng nút hành động. | Xác nhận hành động nguy hiểm, khó hoàn tác, hoặc việc ngắn phải xong trước khi quay lại. Báo việc vừa xảy ra → Toast. | _EL_Button, _EL_IconButton | — |
| [_MC_DialogOverlay](https://app.subframe.com/3b0e90d7a62f/design/63b4bf66-740c-4a4d-a8a1-6c68f206a2c3/edit) | `63b4bf66-740c-4a4d-a8a1-6c68f206a2c3` | Lớp phủ mờ phủ kín màn, căn giữa một Dialog. | Vẽ một dialog thành page overlay riêng; bọc đúng một Dialog hoặc TaskDetail, không vẽ lại màn nền. | — | _TP_Overlay |
| [_MC_DurationDropdown](https://app.subframe.com/3b0e90d7a62f/design/87e219ad-43dc-4996-9840-63abeaa2958b/edit) | `87e219ad-43dc-4996-9840-63abeaa2958b` | Chọn thời lượng kế hoạch 5 phút – 8 giờ (danh sách chốt 24/11/2026), nút mở dạng chip hoặc stat. | Đặt thời lượng kế hoạch trong popup thêm task (chip) hoặc ô Kế hoạch của chi tiết task (stat). Không dùng cho thời gian thực tế. | _EL_Chip, _EL_TimeStat, _MC_Menu | _MC_AddTaskPopup, _MC_TaskDetail |
| [_MC_DurationMenu](https://app.subframe.com/3b0e90d7a62f/design/da419005-992f-4b7e-9f56-175e28507fd7/edit) | `da419005-992f-4b7e-9f56-175e28507fd7` | Menu thời lượng tĩnh luôn mở (5 phút – 8 giờ, Bỏ chọn), ✓ theo duration, nhãn nhóm đổi được. | Vẽ menu thời lượng đang mở trên canvas qua _SF_DurationMenu. Chọn thời lượng thật trong code → _MC_DurationDropdown. | _EL_StaticMenu | _SF_DurationMenu |
| [_MC_EmptyState](https://app.subframe.com/3b0e90d7a62f/design/4b97dd02-d490-42b0-bc5d-188ecbd51564/edit) | `4b97dd02-d490-42b0-bc5d-188ecbd51564` | Khối giữ chỗ căn giữa: ô icon, tiêu đề, mô tả ngắn và hành động. | Màn hoặc danh sách không có nội dung. Lỗi, offline dùng Banner; đang tải dùng Skeleton / Spinner. | _EL_Button | _SF_DayEmptyState (Draft) |
| [_MC_Form](https://app.subframe.com/3b0e90d7a62f/design/7d92dad1-d9d4-4871-b898-488fd9a600dc/edit) | `7d92dad1-d9d4-4871-b898-488fd9a600dc` | Bố cục dọc cho nhóm ô nhập: tiêu đề, mô tả, các ô nhập và hàng hành động. | Sắp nhiều ô nhập được điền và gửi cùng nhau, ví dụ trong Dialog. Một cài đặt một dòng → SettingRow. | _EL_Button, _EL_Checkbox, _EL_Select, _EL_TextField, _EL_Toggle | — |
| [_MC_Header](https://app.subframe.com/3b0e90d7a62f/design/eda513f8-12ce-4ff2-af4b-5271a4bf4ec7/edit) | `eda513f8-12ce-4ff2-af4b-5271a4bf4ec7` | Thanh trên cùng đơn giản: Logo bên trái, hành động tuỳ chọn bên phải. | Welcome, các bước Onboarding và mọi màn toàn trang không có Sidebar. Thanh trên trong app → Toolbar. | _EL_Logo | — |
| [_MC_ListGroup](https://app.subframe.com/3b0e90d7a62f/design/091f09d1-9b09-4228-9a7b-12c417b36c76/edit) | `091f09d1-9b09-4228-9a7b-12c417b36c76` | Khung có viền và nhãn, xếp các dòng (cài đặt, lựa chọn, liên kết) thành nhóm. | Gom các dòng liên quan dưới một tiêu đề nhỏ, ví dụ khối SettingRow trong Cài đặt. Nhiều cột → Table. | _SF_DayScheduleRow (Draft) | — |
| [_MC_Menu](https://app.subframe.com/3b0e90d7a62f/design/d61f2f02-67f7-4aa1-9f4c-c272fc26c97d/edit) | `d61f2f02-67f7-4aa1-9f4c-c272fc26c97d` | Danh sách hành động nổi mở từ nút hoặc chuột phải, có icon, phím tắt, ✓, menu con. | Nút ⋯ hoặc chuột phải cần nhiều hành động. Chọn giá trị form → Select; vẽ menu đang mở trên page tĩnh → _EL_StaticMenu (qua một _SF_). | _EL_Kbd | _MC_ChannelDropdown, _MC_DateDropdown, _MC_DurationDropdown, _MC_PriorityDropdown, _MC_TaskDetail, _SF_ArchiveRow |
| [_MC_Popover](https://app.subframe.com/3b0e90d7a62f/design/390dcf86-8041-4fce-9426-3141effa1642/edit) | `390dcf86-8041-4fce-9426-3141effa1642` | Panel nổi nhỏ neo vào trigger, header tuỳ chọn và nội dung tự do, không chặn app. | Sửa / chọn nhanh tại chỗ gắn với một control, xem thêm chi tiết không rời view. Danh sách lệnh → Menu; cần quyết định → Dialog. | _EL_IconButton, _EL_Text | _MC_CalendarPanel, _SF_DayPickerPopover, _SF_SchedulePopover |
| [_MC_PriorityDropdown](https://app.subframe.com/3b0e90d7a62f/design/ee1829fd-696a-48f8-9a13-82669707300b/edit) | `ee1829fd-696a-48f8-9a13-82669707300b` | Chip Priority (cờ + tên mức) mở menu chọn Gấp, Cao, Trung bình, Thấp. | Đặt, đổi, bỏ Priority của task tại chỗ. Chỉ hiện Priority trên card thì dùng cờ của _MC_TaskCard. | _EL_Chip, _MC_Menu | _MC_AddTaskPopup, _MC_TaskDetail, _SF_TaskPropertyChips |
| [_MC_RadioGroup](https://app.subframe.com/3b0e90d7a62f/design/d0ddd387-ce56-4b0f-ae31-4e89dc417fdf/edit) | `d0ddd387-ce56-4b0f-ae31-4e89dc417fdf` | Nhóm lựa chọn hình tròn có nhãn, chỉ chọn được đúng một. | Chọn một trong 2–5 lựa chọn loại trừ nhau cần hiện hết. Chọn nhiều → CheckboxGroup; nhiều lựa chọn hơn → Select. | — | — |
| [_MC_RightRail](https://app.subframe.com/3b0e90d7a62f/design/c68db825-5d41-482a-9476-1dfd818ec297/edit) | `c68db825-5d41-482a-9476-1dfd818ec297` | Thanh icon dọc, hẹp, ở mép phải để mở các panel bên. | Đổi panel bên đang mở (lịch, trợ lý) cạnh nội dung chính; chỉ chứa IconButton có Tooltip. | _EL_IconButton | _SF_RightRail |
| [_MC_SettingRow](https://app.subframe.com/3b0e90d7a62f/design/4d80d1dd-1b56-414b-b11f-0c37535ca0ce/edit) | `4d80d1dd-1b56-414b-b11f-0c37535ca0ce` | Dòng một cài đặt: icon, tiêu đề, mô tả và control bên phải. | Màn cài đặt hoặc onboarding liệt kê tuỳ chọn bật / tắt, chọn giá trị; nhiều dòng thì đặt trong ListGroup và bật inList. | _EL_TimeInput | _SF_OnboardingWorkHours |
| [_MC_Sidebar](https://app.subframe.com/3b0e90d7a62f/design/01427280-5ffd-4ef1-b99c-14f17a29d430/edit) | `01427280-5ffd-4ef1-b99c-14f17a29d430` | Cột điều hướng trái của app: Logo, danh sách NavItem và vùng footer. | Điều hướng chính của app shell, gom NavItem bằng Sidebar.Divider. Thanh logo Welcome / Onboarding → Header; panel phải → RightRail. | _EL_Kbd, _EL_Logo, _EL_NavItem, _EL_Separator | _SF_AppSidebar |
| [_MC_SidePanel](https://app.subframe.com/3b0e90d7a62f/design/528717e1-fc91-4c22-9b85-eecca6c4b8cf/edit) | `528717e1-fc91-4c22-9b85-eecca6c4b8cf` | Panel phải 340 px: header (tiêu đề, hành động, tab), mô tả, nội dung cuộn, footer. | Nội dung phụ mở từ RightRail: Backlog gọn, Lưu trữ · Thùng rác, Trợ lý, Search. Lịch dùng CalendarPanel. | _EL_Button, _EL_IconButton, _EL_Skeleton, _EL_Text, _MC_Tabs | — |
| [_MC_Table](https://app.subframe.com/3b0e90d7a62f/design/87a3257c-e304-4043-bfc7-0ae4ef277da5/edit) | `87a3257c-e304-4043-bfc7-0ae4ef277da5` | Bảng dữ liệu gồm hàng tiêu đề và các hàng ô để so sánh nhiều bản ghi. | Hiện bản ghi có cấu trúc nhiều cột (phím tắt, lịch sử, tích hợp). Danh sách một cột → ListGroup; dòng cài đặt → SettingRow. | — | — |
| [_MC_Tabs](https://app.subframe.com/3b0e90d7a62f/design/c72796c7-58df-47c0-b0a5-e4b0e9cdf99c/edit) | `c72796c7-58df-47c0-b0a5-e4b0e9cdf99c` | Hàng tab ngang có gạch chân, chuyển giữa các view của cùng một nội dung. | Chia màn hoặc panel thành các view ngang hàng, mỗi lúc hiện một. Điều hướng khu vực app → NavItem; chọn giá trị gọn → ToggleGroup. | — | _MC_SidePanel |
| [_MC_TaskCard](https://app.subframe.com/3b0e90d7a62f/design/553194b1-8ec8-4809-ab87-952a973b875e/edit) | `553194b1-8ec8-4809-ab87-952a973b875e` | Thẻ task trong danh sách ngày: nút xong, tiêu đề, thời lượng, giờ, Priority, channel, badge phụ. | Hiện một task trong cột ngày hoặc backlog. Page không đặt trực tiếp, dùng _SF_TaskCard. | _EL_Badge, _EL_ChannelTag, _EL_CheckButton, _EL_Icon, _EL_Text | _SF_DayColumn, _SF_TaskCard |
| [_MC_TaskDetail](https://app.subframe.com/3b0e90d7a62f/design/441aff00-ad3d-4fa3-bbe4-630f93026796/edit) | `441aff00-ad3d-4fa3-bbe4-630f93026796` | Panel xem và sửa một task: chip thuộc tính, tiêu đề, timer, ghi chú, subtask, lịch sử. | Dựng _SF_TaskDetail; page không dùng trực tiếp. Bật readOnly cho task trong Lưu trữ, Thùng rác. | _EL_Badge, _EL_Banner, _EL_Button, _EL_CheckButton, _EL_Chip, _EL_HistoryItem, _EL_IconButton, _EL_Kbd, _EL_Subtask, _EL_Text, _EL_TimeStat, _MC_ChannelDropdown, _MC_DateDropdown, _MC_DurationDropdown, _MC_Menu, _MC_PriorityDropdown | _SF_TaskDetail |
| [_MC_TimeboxBlock](https://app.subframe.com/3b0e90d7a62f/design/6dc1b9cf-65ba-4e76-9cd8-b56bbe94ac52/edit) | `6dc1b9cf-65ba-4e76-9cd8-b56bbe94ac52` | Khối trên lưới lịch: task đã timebox, event, thời gian thực tế hoặc task dự kiến. | Đặt task hoặc event lên dòng thời gian trong CalendarPanel; chiều cao khối thể hiện thời lượng. | _EL_Icon, _EL_Text | _SF_CalendarPanel |
| [_MC_Toast](https://app.subframe.com/3b0e90d7a62f/design/c0e62f5b-f58f-49a4-80d8-b18e99555016/edit) | `c0e62f5b-f58f-49a4-80d8-b18e99555016` | Thông báo ngắn nền sáng có viền, nói việc vừa xảy ra, kèm hành động tuỳ chọn. | Xác nhận việc vừa làm, đưa Hoàn tác sau khi xoá / chuyển. Trạng thái phải luôn hiện → Banner; cần quyết định → Dialog. | _EL_Button, _EL_IconButton | _SF_Toast |
| [_MC_Toolbar](https://app.subframe.com/3b0e90d7a62f/design/407d11e1-e423-403e-9061-f04b35be829d/edit) | `407d11e1-e423-403e-9061-f04b35be829d` | Thanh trên cùng của vùng nội dung chính, slot start và end. | Đầu một màn trong app (Today, bảng tuần): điều hướng ngày, đổi view, hành động. Không dùng để nhóm vài nút. | _EL_Button, _EL_IconButton | _SF_AppToolbar |

## Snowflake · `_SF_` (35)

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|
| [_SF_AddTaskPopup](https://app.subframe.com/3b0e90d7a62f/design/d872f3ed-2a4b-4f89-bd9b-20a86211b9e9/edit) | `d872f3ed-2a4b-4f89-bd9b-20a86211b9e9` | Popup thêm task trên page, bọc _MC_AddTaskPopup với cấu hình chốt theo state. | Lớp phủ "Thêm task" toàn cục, đặt trong _TP_Overlay position composer; page chỉ chọn state và điền tiêu đề. | _MC_AddTaskPopup | — |
| [_SF_AddTaskRow](https://app.subframe.com/3b0e90d7a62f/design/82271d82-40ee-4af2-ab11-e9986508738c/edit) | `82271d82-40ee-4af2-ab11-e9986508738c` | Dòng viền nét đứt có dấu cộng và nhãn, mở phần tạo task, kèm phím tắt theo variant (with-shortcut / plain). | Đầu hoặc cuối cột ngày / danh sách task để bắt đầu thêm task. Ô gõ tiêu đề thì dùng TaskQuickInput. | _EL_Icon, _EL_Kbd, _EL_Text | _SF_BoardRow, _TP_Home |
| [_SF_AgentSetupCard](https://app.subframe.com/3b0e90d7a62f/design/62a6c9d4-38d3-40da-b53e-d3c18aa557d1/edit) | `62a6c9d4-38d3-40da-b53e-d3c18aa557d1` | Thẻ mở rộng được hướng dẫn kết nối agent AI: header trạng thái, các bước, hành động. | Kết nối agent hoặc công cụ cần lệnh, nhiều bước; thu gọn khi xong. Một lần bấm là đủ thì dùng ConnectionCard. | _EL_Badge, _EL_Button, _EL_CommandSnippet, _EL_IconButton, _EL_SetupStep | — |
| [_SF_AiChangeChip](https://app.subframe.com/3b0e90d7a62f/design/a9d76f84-db22-4c47-b530-3972dd136248/edit) | `a9d76f84-db22-4c47-b530-3972dd136248` | Thẻ nhỏ cho một task trợ lý vừa đổi: tiêu đề, loại thay đổi, ngày giờ, nút Hoàn tác. | Dưới câu trả lời của trợ lý, mỗi task bị đổi một chip, đặt trong children của ChatMessage. | _EL_Button | — |
| [_SF_AppSidebar](https://app.subframe.com/3b0e90d7a62f/design/a4e9c5c0-b8a4-472d-80e2-c54194a264e1/edit) | `a4e9c5c0-b8a4-472d-80e2-c54194a264e1` | Sidebar điều hướng chính của app, dựng sẵn; page chỉ chọn mục đang mở (active). | Slot sidebar của _TP_Home ở mọi màn chính. Không tự dựng Sidebar + NavItem trong page. | _EL_Kbd, _EL_NavItem, _MC_Sidebar | _TP_Home |
| [_SF_AppToolbar](https://app.subframe.com/3b0e90d7a62f/design/510652b8-050f-4ef7-87b6-bb137b420c6f/edit) | `510652b8-050f-4ef7-87b6-bb137b420c6f` | Thanh trên cùng của các màn chính, nút chốt theo context: today / week / week-calendar / week-month / focus / focus-empty / archive-backlog / archive-list / day-tomorrow / day-yesterday / day-other / today-filtered. | Slot toolbar của _TP_Home ở mọi màn chính (Today, Bảng tuần, Tập trung, Lưu trữ, Trợ lý, Search, Thông báo…). Màn có bố cục mới thì thêm context, không tạo _SF_ toolbar riêng. | _EL_Button, _EL_IconButton, _EL_Kbd, _EL_Separator, _EL_ToggleGroup, _MC_Toolbar | _TP_Home |
| [_SF_ArchiveRow](https://app.subframe.com/3b0e90d7a62f/design/502c1fdf-3b8e-48e8-84c5-6fe4e2941d58/edit) | `502c1fdf-3b8e-48e8-84c5-6fe4e2941d58` | Dòng task đã lưu trữ hoặc đã xoá, có channel, thời lượng, ngày, lý do và nút Khôi phục. | Liệt kê task ở tab Lưu trữ hoặc Thùng rác của trang Lưu trữ, để khôi phục về hôm nay hoặc Backlog. | _EL_Button, _EL_ChannelTag, _MC_Menu | — |
| [_SF_BoardRow](https://app.subframe.com/3b0e90d7a62f/design/5f80e49c-1ac3-46f8-a60c-f96d34082f9e/edit) | `5f80e49c-1ac3-46f8-a60c-f96d34082f9e` | Hàng các cột ngày cuộn ngang ở bảng tuần. | Nội dung chính ở bảng tuần, xếp nhiều DayColumn cạnh nhau. Một ngày dùng DayColumn; trục giờ dùng CalendarPanel. | _SF_AddTaskRow, _SF_DayColumn, _SF_DayColumnHeader | — |
| [_SF_BucketSection](https://app.subframe.com/3b0e90d7a62f/design/64832e6c-c3aa-46c0-90ff-c55b0c3b59b6/edit) | `64832e6c-c3aa-46c0-90ff-c55b0c3b59b6` | Nhóm task thu gọn được trong Backlog, theo bucket thời gian hoặc folder người dùng tạo. | Trang Backlog và panel Backlog gọn: mỗi bucket hoặc folder một BucketSection, bên trong là TaskCard. | _EL_Badge | — |
| [_SF_CalendarPanel](https://app.subframe.com/3b0e90d7a62f/design/5850c0c8-7c5a-4201-846c-46d19778e2bd/edit) | `5850c0c8-7c5a-4201-846c-46d19778e2bd` | Lịch ngày 05:00–23:00 dùng trên page, block và vạch giờ chốt sẵn theo state. | Slot panel của _TP_Home (Today, Bảng tuần, Lặp lại, Trợ lý) và slot aside của _TP_RitualLayout ở bước Chốt. | _EL_CompletionMarker, _EL_DropTimeLabel, _EL_NowIndicator, _MC_CalendarPanel, _MC_TimeboxBlock | _TP_Home |
| [_SF_ChannelFilter](https://app.subframe.com/3b0e90d7a62f/design/dc64742e-6e7c-4e86-bf7f-e6a5e5403cb6/edit) | `dc64742e-6e7c-4e86-bf7f-e6a5e5403cb6` | Bảng Bộ lọc channel (SCR-06) đang mở, vẽ tĩnh: Tất cả channel, Context, Channel, Quản lý channel; state all / filtered. | Vẽ bộ lọc đang mở dưới nút Lọc của _SF_AppToolbar (Today, Bảng tuần, Lưu trữ), trong slot overlay của _TP_Home. Đã lọc xong thì dùng toolbar context today-filtered. | _EL_Button, _EL_ChannelDot, _EL_Checkbox, _EL_Separator, _EL_Text | — |
| [_SF_ChatComposer](https://app.subframe.com/3b0e90d7a62f/design/10b53d08-5a51-420a-9a33-9a51d2146d70/edit) | `10b53d08-5a51-420a-9a33-9a51d2146d70` | Ô soạn tin nhắn cho trợ lý, có chọn model, mức suy nghĩ, nút gửi và danh sách skill nổi. | Footer panel Trợ lý để gõ câu hỏi, chọn skill bằng "/", đổi model hoặc mức suy nghĩ. | _EL_Button, _EL_IconButton | — |
| [_SF_ChatMessage](https://app.subframe.com/3b0e90d7a62f/design/aa47bd42-10b8-4358-b46a-b1744dee1685/edit) | `aa47bd42-10b8-4358-b46a-b1744dee1685` | Một tin nhắn trong khung chat trợ lý: bong bóng người dùng hoặc chữ trơn của trợ lý. | Mỗi lượt chat ở panel Trợ lý; câu trả lời kèm AiChangeChip trong children, trạng thái nghĩ ở meta. | — | — |
| [_SF_ConnectionCard](https://app.subframe.com/3b0e90d7a62f/design/f800d4e8-37c1-4e06-9304-30c4b609b6aa/edit) | `f800d4e8-37c1-4e06-9304-30c4b609b6aa` | Card dòng bấm được cho một tích hợp: icon, tên, nút kết nối hoặc ✓ đã kết nối. | Liệt kê dịch vụ có thể kết nối (lịch, agent) ở onboarding, cài đặt; dashed cho "thêm cái khác". Nhiều bước thì dùng AgentSetupCard. | _EL_Button | — |
| [_SF_DayColumn](https://app.subframe.com/3b0e90d7a62f/design/d5425cf7-49a2-4a0a-9d2e-f1d43e742d36/edit) | `d5425cf7-49a2-4a0a-9d2e-f1d43e742d36` | Cột danh sách task một ngày gồm header, dòng thêm task, danh sách task. | default trên board (Today, Bảng tuần); embedded trong RitualLayout, Lưu trữ; panel trong slot panel của Home. Không override padding ở page. | _MC_TaskCard | _SF_BoardRow, _TP_Home |
| [_SF_DayColumnHeader](https://app.subframe.com/3b0e90d7a62f/design/11befd02-3e42-4228-b478-b4db50328e4d/edit) | `11befd02-3e42-4228-b478-b4db50328e4d` | Header cột ngày: tiêu đề ngày, tổng giờ kế hoạch (thường / quá tải / vượt giờ làm), nút … mở menu cột, thanh tiến độ việc đã xong. | Đặt trên cùng DayColumn; bật tiến độ bằng prop done. | _EL_Heading, _EL_Icon, _EL_IconButton, _EL_ProgressBar, _EL_Text | _SF_BoardRow, _TP_Home |
| [_SF_DayDateLabel](https://app.subframe.com/3b0e90d7a62f/design/5087dc77-6a37-4bc2-968b-eb4318d0eec3/edit) | `5087dc77-6a37-4bc2-968b-eb4318d0eec3` | Dòng ngày nhỏ trên mỗi cột ngày ở bảng tuần, làm nổi ngày hôm nay. | Đầu mỗi DayColumn trong BoardRow, hiện "21/11" hoặc "Hôm nay · 20/11". Mỗi board chỉ một cột bật today. | — | — |
| [_SF_DayPickerPopover](https://app.subframe.com/3b0e90d7a62f/design/fe6815d5-1896-4453-ab2c-3c88e5cf7ba3/edit) | `fe6815d5-1896-4453-ab2c-3c88e5cf7ba3` | Popover chọn ngày đang xem (SCR-04): lối tắt Hôm nay / Ngày sau / Ngày trước và lịch tháng; state today / other-day / limit. | Vẽ popover đang mở sau khi bấm nhãn ngày trên _SF_AppToolbar, trong slot overlay của _TP_Home. Chọn ngày cho một task → _MC_DateDropdown. | _EL_Button, _EL_IconButton, _EL_Kbd, _EL_Separator, _MC_DatePicker, _MC_Popover | — |
| [_SF_DropPlaceholder](https://app.subframe.com/3b0e90d7a62f/design/f3cd9027-5e67-4648-9cd2-2afa5aff496b/edit) | `f3cd9027-5e67-4648-9cd2-2afa5aff496b` | Ô trống viền nét đứt chỉ chỗ TaskCard đang kéo sẽ được thả. | Trong DayColumn.TaskList khi đang kéo một TaskCard. Thêm task dùng AddTaskRow; danh sách trống dùng EmptyState. | — | — |
| [_SF_DurationMenu](https://app.subframe.com/3b0e90d7a62f/design/f22379cc-930d-43d5-bd9a-6eaa6b5af5ee/edit) | `f22379cc-930d-43d5-bd9a-6eaa6b5af5ee` | Menu thời lượng đang mở trên page Today, bọc _MC_DurationMenu, chốt nhãn "Thời lượng" và mục đang chọn 45 phút. | Click chip thời lượng trên card ở Today ("Today · Đặt lịch"), đặt trong slot overlay của _TP_Home. | _MC_DurationMenu | — |
| [_SF_FocusBar](https://app.subframe.com/3b0e90d7a62f/design/73d0f7ff-fd63-4659-ac69-8df843214ddd/edit) | `73d0f7ff-fd63-4659-ac69-8df843214ddd` | Cửa sổ mini luôn trên cùng, hiện task đang focus, đồng hồ và nút điều khiển timer. | Khi thu nhỏ app từ màn Tập trung lúc timer đang chạy hoặc tạm dừng; mở rộng để tích subtask. | _EL_ChannelDot, _EL_Checkbox, _EL_IconButton, _EL_ProgressBar | — |
| [_SF_FocusSection](https://app.subframe.com/3b0e90d7a62f/design/971a60cc-cb22-4f5d-aa11-3403b249c381/edit) | `971a60cc-cb22-4f5d-aa11-3403b249c381` | Khối có tiêu đề dưới FocusTimer, chứa subtask, ghi chú hoặc task tiếp theo. | Trong FocusLayout, sau FocusTimer: Subtask, Ghi chú, Tiếp theo. Nhóm dòng cài đặt dùng ListGroup. | _EL_Button, _EL_Checkbox | _TP_FocusLayout |
| [_SF_FocusTimer](https://app.subframe.com/3b0e90d7a62f/design/553c01a0-affb-4ae4-bd1e-6abb3d69ddc7/edit) | `553c01a0-affb-4ae4-bd1e-6abb3d69ddc7` | Đầu chế độ Focus: task đang làm, đồng hồ, tiến độ so với kế hoạch và hành động chính. | Ở đầu FocusLayout cho task đang làm. Task trong danh sách dùng TaskCard; không có gì để làm dùng EmptyState. | _EL_Button, _EL_ChannelTag, _EL_IconButton, _EL_ProgressBar | _TP_FocusLayout |
| [_SF_OnboardingAgent](https://app.subframe.com/3b0e90d7a62f/design/d4b22866-3568-4e8e-a7a9-ebbca49420e7/edit) | `d4b22866-3568-4e8e-a7a9-ebbca49420e7` | Màn Kết nối agent: tiêu đề, câu dẫn, khung dò Claude Code, Quay lại và Tiếp tục hoặc Xong, chấm 4/4; enum state (checking, found, not-installed, not-signed-in, outdated). | Màn cuối của onboarding, đặt trong _TP_Onboarding. Khối dò ở Cài đặt hay tab Agent → _MC_ConnectStatus trong _SF_ của flow đó. | _EL_Button, _EL_Heading, _EL_Link, _EL_StepDots, _EL_Text, _MC_ConnectStatus | — |
| [_SF_OnboardingCalendar](https://app.subframe.com/3b0e90d7a62f/design/b1746dbb-4778-4ef7-9437-8fbb04eecb66/edit) | `b1746dbb-4778-4ef7-9437-8fbb04eecb66` | Màn Kết nối lịch: tiêu đề, câu dẫn, khung kết nối Google Calendar, Quay lại / Tiếp tục, chấm 3/4; enum state (not-connected, waiting, connected, missing-permission). | Màn thứ tư của onboarding, đặt trong _TP_Onboarding. Kết nối ở Cài đặt › Lịch → màn Cài đặt. | _EL_Button, _EL_Heading, _EL_StepDots, _EL_Text, _MC_ConnectStatus | — |
| [_SF_OnboardingWelcome](https://app.subframe.com/3b0e90d7a62f/design/5d5dba5c-c377-4c16-b23f-1b4892203520/edit) | `5d5dba5c-c377-4c16-b23f-1b4892203520` | Màn Giới thiệu: lời chào, câu dẫn, ba IntroCard, "Bắt đầu nào", "Khôi phục từ bản sao lưu", chấm 1/4; enum state (default, hover-habit, hover-goal, hover-agent). | Màn thứ hai của onboarding, sau Splash, đặt trong _TP_Onboarding. Màn có Quay lại / Tiếp tục → OnboardingWorkHours, OnboardingCalendar, OnboardingAgent. | _EL_Button, _EL_Heading, _EL_IntroCard, _EL_Link, _EL_StepDots, _EL_Text | _TP_Onboarding |
| [_SF_OnboardingWorkHours](https://app.subframe.com/3b0e90d7a62f/design/eb7f5d4d-1b1e-49f7-aee2-4146c066650a/edit) | `eb7f5d4d-1b1e-49f7-aee2-4146c066650a` | Màn Chọn giờ làm việc: câu hỏi, WorkHoursSlider, card "Thời gian lập kế hoạch mỗi ngày", Quay lại / Tiếp tục, chấm 2/4; enum state (default, dragging). | Màn thứ ba của onboarding, đặt trong _TP_Onboarding. Chỉnh giờ làm sau onboarding → Cài đặt › Lịch. | _EL_Button, _EL_Heading, _EL_Select, _EL_StepDots, _EL_WorkHoursSlider, _MC_SettingRow | — |
| [_SF_RightRail](https://app.subframe.com/3b0e90d7a62f/design/3865623c-7678-4e6d-9fb9-399c5d2419a5/edit) | `3865623c-7678-4e6d-9fb9-399c5d2419a5` | Thanh icon bên phải (Lịch, Trợ lý AI, Thêm task); page chỉ chọn panel đang mở. | Slot rail của _TP_Home ở mọi màn chính. Thêm, bớt nút thì sửa component, không sửa page. | _EL_IconButton, _MC_RightRail | _TP_Home |
| [_SF_SchedulePopover](https://app.subframe.com/3b0e90d7a62f/design/aa1a01fc-2a08-4628-8f76-9386ea8dbc8f/edit) | `aa1a01fc-2a08-4628-8f76-9386ea8dbc8f` | Popover đặt giờ bắt đầu, thời lượng, lặp lại hoặc bỏ timebox cho một task. | full: chọn "Timebox lên lịch" trong menu task; compact: hỏi nhanh giờ bắt đầu trên card. Chỉ đổi thời lượng dùng _SF_DurationMenu. | _EL_Button, _EL_Chip, _EL_IconButton, _EL_Select, _MC_Popover | — |
| [_SF_Splash](https://app.subframe.com/3b0e90d7a62f/design/6f366795-0c3c-47f0-973f-a8c552934bf0/edit) | `6f366795-0c3c-47f0-973f-a8c552934bf0` | Màn che lúc app tải: logo bông tuyết và chữ "Snow Rise" ở giữa, một tip ở đáy (tip); không enum. | Mỗi lần app khởi động có mở cửa sổ, đặt trong _TP_Onboarding. | _EL_Logo, _EL_Text | — |
| [_SF_StatusBanner](https://app.subframe.com/3b0e90d7a62f/design/591ac399-536f-47e1-9481-4581e8e8b0a5/edit) | `591ac399-536f-47e1-9481-4581e8e8b0a5` | Banner trạng thái duy nhất đầu vùng nội dung chính: offline, lịch cần kết nối lại, rollover lỗi; nội dung chốt theo variant. | Đặt đầu tiên trong vùng nội dung của _TP_Home (Today, Bảng tuần, Lưu trữ, Search), tối đa một banner, ưu tiên offline → lịch cần kết nối lại → rollover lỗi. Banner trong Cài đặt, dialog → _EL_Banner. | _EL_Banner, _EL_Button | — |
| [_SF_TaskCard](https://app.subframe.com/3b0e90d7a62f/design/596a08ea-b313-4008-a5aa-62bfc1e4923d/edit) | `596a08ea-b313-4008-a5aa-62bfc1e4923d` | Thẻ task dùng trên page, bọc _MC_TaskCard; cấu hình chốt theo state, page điền chữ. | Mọi danh sách task trên page (cột ngày, Bảng tuần, Backlog, Kế hoạch, Tập trung, Search). Không đặt _MC_TaskCard lên page. | _MC_TaskCard | _TP_Home |
| [_SF_TaskDetail](https://app.subframe.com/3b0e90d7a62f/design/23c3d491-89fe-48a7-a719-487a2bed92dd/edit) | `23c3d491-89fe-48a7-a719-487a2bed92dd` | Chi tiết một task trên page, bọc _MC_TaskDetail, cấu hình chốt theo state. | Mở task đã có từ card hoặc menu, trên overlay; xem task Lưu trữ chỉ xem. Tạo task mới dùng _SF_AddTaskPopup. | _MC_TaskDetail | — |
| [_SF_TaskPropertyChips](https://app.subframe.com/3b0e90d7a62f/design/f0d6b45c-f7ab-431d-9c95-ff179614a742/edit) | `f0d6b45c-f7ab-431d-9c95-ff179614a742` | Hàng chip thuộc tính task (channel, ngày, giờ, Priority), chốt theo state. | Slot properties của _SF_TaskDetail. Cần tổ hợp mới thì thêm giá trị state, không mở prop. | _EL_Chip, _MC_ChannelDropdown, _MC_DateDropdown, _MC_PriorityDropdown | — |
| [_SF_Toast](https://app.subframe.com/3b0e90d7a62f/design/94cc4ad3-11ac-441e-9634-26f08c09734b/edit) | `94cc4ad3-11ac-441e-9634-26f08c09734b` | Toast dựng sẵn từ _MC_Toast, có một nút hành động (mặc định Hoàn tác) và nút đóng. | Xác nhận việc vừa xảy ra trên mọi màn, đặt trong slot overlay của _TP_Home. Trạng thái thường trực dùng Banner. | _EL_Button, _EL_IconButton, _MC_Toast | — |

## Template · `_TP_` (5)

Cột "Dựng từ" của `_TP_` phần lớn là nội dung mặc định của slot, chỉ để xem trước; page tự đặt các `_SF_` vào slot.

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|
| [_TP_FocusLayout](https://app.subframe.com/3b0e90d7a62f/design/10d3455d-59ef-4941-9c66-21237908462d/edit) | `10d3455d-59ef-4941-9c66-21237908462d` | Vùng chính cuộn được của chế độ Focus, một cột giữa rộng tối đa 560 px. | Nội dung chính màn Tập trung: FocusTimer đứng đầu, rồi các FocusSection, hoặc một EmptyState khi trống. | _EL_Button, _EL_ChannelTag, _EL_Checkbox, _EL_IconButton, _EL_ProgressBar, _SF_FocusSection, _SF_FocusTimer | — |
| [_TP_Home](https://app.subframe.com/3b0e90d7a62f/design/41ecb1e5-a735-4ead-8581-cde1c1d2b5c7/edit) | `41ecb1e5-a735-4ead-8581-cde1c1d2b5c7` | Khung cửa sổ chính của app: sidebar, toolbar, nội dung, panel, rail và lớp overlay nổi. | Root của mọi màn chính sau onboarding (Today, Bảng tuần, Tập trung, Lưu trữ, ritual, Trợ lý, Search). Slot chỉ nhận `_SF_`. | _SF_AddTaskRow, _SF_AppSidebar, _SF_AppToolbar, _SF_CalendarPanel, _SF_DayColumn, _SF_DayColumnHeader, _SF_RightRail, _SF_TaskCard | — |
| [_TP_Onboarding](https://app.subframe.com/3b0e90d7a62f/design/3f27fac4-262b-4585-8abf-9551576d61d5/edit) | `3f27fac4-262b-4585-8abf-9551576d61d5` | Khung cửa sổ của Splash và onboarding: không sidebar; dải 48 px trên cùng là vùng kéo cửa sổ có nút – □ ×; vùng nội dung căn giữa. | Root của page Splash và các màn onboarding, slot nhận đúng một _SF_ của flow Onboarding. Màn chính có sidebar → _TP_Home. | _EL_WindowControls, _SF_OnboardingWelcome | — |
| [_TP_Overlay](https://app.subframe.com/3b0e90d7a62f/design/21612664-5077-49fe-ac42-fcd0cd32addc/edit) | `21612664-5077-49fe-ac42-fcd0cd32addc` | Khung page overlay: lớp phủ mờ kín cửa sổ, đặt một Snowflake nổi ở giữa hoặc neo trên. | Root của page "Overlay · …" và page dialog riêng (chi tiết task, thêm task, xác nhận). Menu, toast trên màn chính dùng slot overlay của _TP_Home. | _MC_DialogOverlay | — |
| [_TP_SettingsLayout](https://app.subframe.com/3b0e90d7a62f/design/c4a75b18-0ed9-41cf-b456-7777738ea85e/edit) | `c4a75b18-0ed9-41cf-b456-7777738ea85e` | Khung màn Cài đặt dạng lớp phủ: cột điều hướng trái và vùng nội dung cuộn bên phải. | Màn Cài đặt và mọi nhóm bên trong (Chung, Hiển thị, Lịch, Trợ lý AI…), đặt trong DialogOverlay. | _EL_IconButton, _EL_Kbd, _EL_NavItem | — |

## Draft (15)

Component của tính năng đã bỏ hoặc để sau 1.0, chỉ còn page trong canvas Draft dùng (hoặc không page nào dùng). Nằm ở folder **Draft** trên Subframe, giữ tên cũ, không xoá, không đồng bộ về code, không dùng cho page mới. Chuyển ngày 15/12/2026 (#106); _SF_OnboardingStep, _SF_WelcomeHero, _SF_WorkHoursRange chuyển cùng ngày khi vẽ lại onboarding (#122). Bảng giữ nguyên dòng như lúc chuyển; tên component ở folder Draft được ghi kèm "(Draft)" trong cột "Dựng từ" và "Dùng trong" của các bảng trên.

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|
| [_EL_CheckboxCard](https://app.subframe.com/3b0e90d7a62f/design/2b072f56-38c3-4c82-974b-bb7e0c5eb0f6/edit) | `2b072f56-38c3-4c82-974b-bb7e0c5eb0f6` | Ô lựa chọn có viền, rộng hết ngang, icon tuỳ chọn và nhãn, hiện ✓ khi chọn. | Chọn nhiều đáp án cần vùng bấm lớn (onboarding, chọn công cụ), xếp lưới trong CheckboxGroup. Form dày thì dùng Checkbox. | — | — |
| [_MC_Steps](https://app.subframe.com/3b0e90d7a62f/design/c1b3f6f9-cc6f-4b47-93e2-f60e2005a465/edit) | `c1b3f6f9-cc6f-4b47-93e2-f60e2005a465` | Hàng ngang các bước đánh số nối bằng đường kẻ: đã xong, đang làm, sắp tới. | Luồng nhiều bước cần hiện tên mọi bước và vị trí hiện tại (ritual). Tiến độ gọn onboarding → OnboardingStep; phần trăm → ProgressBar. | — | — |
| [_SF_ActualTimePrompt](https://app.subframe.com/3b0e90d7a62f/design/e541a0d0-b5f8-4845-bc33-71759e4be555/edit) | `e541a0d0-b5f8-4845-bc33-71759e4be555` | Dòng dưới TaskCard vừa xong, hỏi thời gian thực tế bằng chip chọn nhanh. | Ngay sau khi task được đánh dấu xong, đặt liền dưới card. Đặt thời lượng kế hoạch dùng TimeInput / SchedulePopover. | _EL_Chip, _EL_IconButton | — |
| [_SF_DayEmptyState](https://app.subframe.com/3b0e90d7a62f/design/c1a3597a-d7cf-4fef-b56d-d1fc6a868f0c/edit) | `c1a3597a-d7cf-4fef-b56d-d1fc6a868f0c` | Trạng thái trống của cột ngày (nút Kế hoạch ngày mới, Mở backlog) hoặc lỗi tải "Chưa tải được · Thử lại". | Cột ngày ở Today chưa có task, đặt trong _SF_DayColumn sau _SF_AddTaskRow. | _EL_Banner, _EL_Button, _MC_EmptyState | — |
| [_SF_DayScheduleRow](https://app.subframe.com/3b0e90d7a62f/design/bcde1614-fced-4795-bb1e-32a4022390df/edit) | `bcde1614-fced-4795-bb1e-32a4022390df` | Dòng giờ làm việc một ngày: Toggle, tên ngày, giờ bắt đầu và kết thúc, hoặc "Nghỉ". | Đặt giờ làm việc theo từng thứ ở onboarding hoặc cài đặt; xếp bảy dòng trong ListGroup. | _EL_TimeInput, _EL_Toggle | _MC_ListGroup |
| [_SF_DayThemeRow](https://app.subframe.com/3b0e90d7a62f/design/2b9b2507-c3ac-40de-843c-5518bac98a50/edit) | `2b9b2507-c3ac-40de-843c-5518bac98a50` | Dòng ghép nhãn thứ trong tuần với ô nhập chủ đề của ngày đó. | Đặt chủ đề cho từng thứ trong tuần, như onboarding "Chủ đề tuần". Không đặt trên nền bg-layer-3. | — | — |
| [_SF_OnboardingStep](https://app.subframe.com/3b0e90d7a62f/design/46ba1a63-ba24-45c5-bbde-1a4a3bacddd0/edit) | `46ba1a63-ba24-45c5-bbde-1a4a3bacddd0` | Một bước wizard onboarding: chấm tiến trình, nhãn bước, tiêu đề, mô tả, nội dung, hành động. | Phần thân mỗi màn onboarding, đặt trong _TP_Onboarding; mỗi bước hỏi một việc, có Quay lại / Tiếp tục. | — | — |
| [_SF_PlanChangeRow](https://app.subframe.com/3b0e90d7a62f/design/f8e44ff3-10d9-48dc-b30b-5acf73bd7c34/edit) | `f8e44ff3-10d9-48dc-b30b-5acf73bd7c34` | Dòng thay đổi do trợ lý AI tạo cho kế hoạch: loại, task, trước → sau, channel. | Danh sách thay đổi ở Review Plan hoặc thẻ chờ duyệt của trợ lý, trong ListGroup. Dòng xử lý ritual dùng ReviewTaskRow. | _EL_Badge, _EL_Button, _EL_Checkbox | — |
| [_SF_PlanningAgentCard](https://app.subframe.com/3b0e90d7a62f/design/1a1e0f26-0037-4190-81d3-5d9fbdc560d9/edit) | `1a1e0f26-0037-4190-81d3-5d9fbdc560d9` | Khối trợ lý lập kế hoạch ở bước 1: nhập mục tiêu, chạy trợ lý, xem tiến độ hoặc lỗi. | Đầu bước 1 Kế hoạch ngày mới khi trợ lý AI bật và sẵn sàng. Chưa cài dùng AgentSetupCard; AI tắt thì không hiện. | _EL_Badge, _EL_Button, _EL_Link, _EL_Spinner, _EL_TextField | — |
| [_SF_ReviewTaskRow](https://app.subframe.com/3b0e90d7a62f/design/f7fc775f-8903-4e9c-ba34-9a34ecd7aaee/edit) | `f7fc775f-8903-4e9c-ba34-9a34ecd7aaee` | Dòng task cần quyết định trong wizard ritual, có nhóm lựa chọn xử lý bên phải. | "Xem lại hôm qua" của Daily planning, "Xử lý task chưa xong" của Daily shutdown; xếp trong ListGroup. Task kéo thả dùng TaskCard. | _EL_Badge, _EL_ChannelTag | — |
| [_SF_TaskQuickInput](https://app.subframe.com/3b0e90d7a62f/design/eb2d36b3-adfe-400d-89dc-876c823694f5/edit) | `eb2d36b3-adfe-400d-89dc-876c823694f5` | Ô soạn một dòng để gõ tiêu đề task mới, Enter là thêm. | Tạo task tại chỗ trong cột ngày hoặc backlog, không cần form. Lúc chưa gõ thì dùng AddTaskRow. | — | — |
| [_SF_WelcomeHero](https://app.subframe.com/3b0e90d7a62f/design/6b71be16-08f3-4f6c-a774-12e17c52bdcb/edit) | `6b71be16-08f3-4f6c-a774-12e17c52bdcb` | Dòng tiêu đề chào cỡ lớn, căn giữa, mở đầu màn chào. | Chỉ cho màn đầu tiên người dùng mới thấy (Welcome Page), mỗi màn một cái. | — | — |
| [_SF_WorkHoursRange](https://app.subframe.com/3b0e90d7a62f/design/27ed1a55-182e-4146-9328-ff57e2b36c42/edit) | `27ed1a55-182e-4146-9328-ff57e2b36c42` | Card chọn khung giờ làm việc: giờ bắt đầu, kết thúc, thời lượng, thanh kéo 24 giờ. | Đặt một khung giờ làm việc chung hằng ngày ở onboarding, cài đặt. Mỗi thứ một giờ khác thì dùng DayScheduleRow. | _EL_RangeSlider | — |
| [_SF_WorkloadMeter](https://app.subframe.com/3b0e90d7a62f/design/2d6f057d-25ce-48ec-a9a1-93ac4740fe33/edit) | `2d6f057d-25ce-48ec-a9a1-93ac4740fe33` | So sánh tổng planned của task chưa xong với thời gian trống còn lại trong ngày. | Bước "Kiểm tra khối lượng" của Daily planning và tổng khối lượng ở Review Plan. Tiến độ trên header cột dùng DayColumnHeader. | _EL_ProgressBar | — |
| [_TP_RitualLayout](https://app.subframe.com/3b0e90d7a62f/design/8bf26111-48fb-4737-bbbe-633c92b2162b/edit) | `8bf26111-48fb-4737-bbbe-633c92b2162b` | Khung wizard ritual: header, thanh bước, nội dung bước, cột phụ tuỳ chọn và footer điều hướng. | Mọi bước của Kế hoạch ngày mới và Tổng kết ngày, đặt trong slot children của _TP_Home. | _EL_IconButton, _EL_Tooltip | — |

## Lệch cấu trúc hiện tại

Rút ra từ cột "Dựng từ" và folder ngày 23/11/2026. Sửa xong chỗ nào thì xoá dòng đó.

**Tầng dưới dùng tầng trên** (sai chiều EL → MC → SF → TP):

- _MC_ListGroup dùng _SF_DayScheduleRow (Draft) trong nội dung mặc định của slot: bỏ khỏi slot mặc định khi sửa ListGroup

**`_SF_` dùng `_SF_` khác** (`MAIN-COMPONENT-RULE.md`: `_SF_` chỉ dựng từ MC + Element):

- _SF_BoardRow dùng _SF_DayColumn, _SF_AddTaskRow, _SF_DayColumnHeader (nội dung mặc định của slot)

**Page đặt `_EL_` thẳng vào slot** (`TEMPLATE-RULE.md`: page chỉ đặt `_SF_`). Ghi ngày 24/11/2026 khi `_SF_TaskActionMenu` được chuyển xuống tầng Element thành `_EL_StaticMenu`; mỗi page cần một `_SF_` bọc menu (theo mẫu `_SF_DurationMenu`), không tự điền Item:

- Lưu trữ · Chọn bucket · Bảng tuần · Chọn ngày · Bảng tuần · Bộ lọc channel · Lưu trữ · Lọc channel · Lặp lại · Menu sửa series
- Bảy page còn lại của danh sách cũ đã chuyển vào canvas Draft ngày 15/12/2026 (#106), không cần sửa: Today · Menu task, Lưu trữ · Menu ngày dự định, Lưu trữ · Menu folder, Tập trung · Đổi task, Task lặp lại · Menu dòng, Lưu trữ · Menu khôi phục, Command menu

**Component có trên Subframe nhưng chưa có dòng trong bản đồ** (thấy ngày 15/12/2026, #106): thêm dòng, design doc và dòng đồng bộ cho từng cái.

- Element: _EL_GoalStatus, _EL_PriorityFlag, _EL_TimerButton, _EL_WindowControls
- Snowflake: _SF_GoalColumn, _SF_RightSidebar

## Giới hạn của bản đồ

- Cột "Dựng từ" đọc từ code có metadata của editor, nên gồm cả nội dung mặc định của slot. Riêng 11 component chỉ có chữ, icon và stack (CheckboxCard, CommandSnippet, SetupStep, ToggleGroup, OnboardingStep, WelcomeHero, TaskQuickInput, DayThemeRow, DayDateLabel, DropTimeLabel, DropPlaceholder) được đọc từ code export. Nếu slot mặc định của chúng có component con thì cột này đang thiếu.
- Cột "Dùng trong" không tính page. Muốn biết page nào dùng một component, hỏi agent: `get_component_info` trả về danh sách page đang dùng component đó.

## Đồng bộ với code

Component trên Subframe được Subframe CLI đồng bộ về repo, vào `apps/src/components/<Tên>/`. Mỗi component có ba file: `<Tên>.tsx` do Subframe sinh, không sửa tay; `index.tsx` là file bọc để thêm logic; `<Tên>.md` là design doc. Page không đồng bộ bằng CLI.

Tên thư mục trong code là tên export của component: `_EL_` → `_El_`, `_MC_` → `_Mc_`, `_SF_` → `_Sf_`, `_TP_` → `_Tp_` (ví dụ `_TP_Home` → `_Tp_Home/`). Cách đổi hoa thường này suy từ lần đồng bộ ở repo cũ; kiểm lại ở lần đồng bộ đầu tiên của repo này rồi sửa cột Thư mục sau khi đồng bộ nếu lệch.

**Tình trạng ngày 01/12/2026:** repo mới, `apps/` chỉ có khung thư mục. Chưa có component nào trong code. Chưa cài Subframe CLI, chưa có script đồng bộ và file cấu hình sync; thêm tên script và đường dẫn file cấu hình vào mục này khi tạo. Chưa có bản đồ page ↔ file code.

Trạng thái: **Đã đồng bộ** = có thư mục trong code, cùng phiên bản với Subframe · **Cần đồng bộ lại** = đã có thư mục, nhưng component đã được sửa trên Subframe sau lần đồng bộ cuối · **Chưa có** = chưa có trong code.

| Component | Thư mục hiện tại | Thư mục sau khi đồng bộ | Trạng thái |
|---|---|---|---|
| _EL_Avatar | — | `_El_Avatar/` | Chưa có |
| _EL_Badge | — | `_El_Badge/` | Chưa có |
| _EL_Banner | — | `_El_Banner/` | Chưa có |
| _EL_Button | — | `_El_Button/` | Chưa có |
| _EL_ChannelDot | — | `_El_ChannelDot/` | Chưa có |
| _EL_ChannelTag | — | `_El_ChannelTag/` | Chưa có |
| _EL_Checkbox | — | `_El_Checkbox/` | Chưa có |
| _EL_CheckboxCard | — | Không đồng bộ (Draft) | Chưa có |
| _EL_CheckButton | — | `_El_CheckButton/` | Chưa có |
| _EL_Chip | — | `_El_Chip/` | Chưa có |
| _EL_CommandSnippet | — | `_El_CommandSnippet/` | Chưa có |
| _EL_CompletionMarker | — | `_El_CompletionMarker/` | Chưa có |
| _EL_DropTimeLabel | — | `_El_DropTimeLabel/` | Chưa có |
| _EL_FieldHelp | — | `_El_FieldHelp/` | Chưa có |
| _EL_Heading | — | `_El_Heading/` | Chưa có |
| _EL_HistoryItem | — | `_El_HistoryItem/` | Chưa có |
| _EL_Icon | — | `_El_Icon/` | Chưa có |
| _EL_IconButton | — | `_El_IconButton/` | Chưa có |
| _EL_IntroCard | — | `_El_IntroCard/` | Chưa có |
| _EL_Kbd | — | `_El_Kbd/` | Chưa có |
| _EL_Link | — | `_El_Link/` | Chưa có |
| _EL_Logo | — | `_El_Logo/` | Chưa có |
| _EL_LogoMark | — | `_El_LogoMark/` | Chưa có |
| _EL_LogoText | — | `_El_LogoText/` | Chưa có |
| _EL_NavItem | — | `_El_NavItem/` | Chưa có |
| _EL_NowIndicator | — | `_El_NowIndicator/` | Chưa có |
| _EL_NumberInput | — | `_El_NumberInput/` | Chưa có |
| _EL_ProgressBar | — | `_El_ProgressBar/` | Chưa có |
| _EL_RangeSlider | — | `_El_RangeSlider/` | Chưa có |
| _EL_SearchInput | — | `_El_SearchInput/` | Chưa có |
| _EL_Select | — | `_El_Select/` | Chưa có |
| _EL_Separator | — | `_El_Separator/` | Chưa có |
| _EL_SetupStep | — | `_El_SetupStep/` | Chưa có |
| _EL_Skeleton | — | `_El_Skeleton/` | Chưa có |
| _EL_Spinner | — | `_El_Spinner/` | Chưa có |
| _EL_StaticMenu | — | `_El_StaticMenu/` | Chưa có |
| _EL_StepDots | — | `_El_StepDots/` | Chưa có |
| _EL_Stepper | — | `_El_Stepper/` | Chưa có |
| _EL_Subtask | — | `_El_Subtask/` | Chưa có |
| _EL_Text | — | `_El_Text/` | Chưa có |
| _EL_TextArea | — | `_El_TextArea/` | Chưa có |
| _EL_TextField | — | `_El_TextField/` | Chưa có |
| _EL_TimeInput | — | `_El_TimeInput/` | Chưa có |
| _EL_TimeStat | — | `_El_TimeStat/` | Chưa có |
| _EL_Toggle | — | `_El_Toggle/` | Chưa có |
| _EL_ToggleGroup | — | `_El_ToggleGroup/` | Chưa có |
| _EL_Tooltip | — | `_El_Tooltip/` | Chưa có |
| _EL_WorkHoursSlider | — | `_El_WorkHoursSlider/` | Chưa có |
| _MC_ActionRow | — | `_Mc_ActionRow/` | Chưa có |
| _MC_AddTaskPopup | — | `_Mc_AddTaskPopup/` | Chưa có |
| _MC_CalendarPanel | — | `_Mc_CalendarPanel/` | Chưa có |
| _MC_Card | — | `_Mc_Card/` | Chưa có |
| _MC_ChannelDropdown | — | `_Mc_ChannelDropdown/` | Chưa có |
| _MC_CheckboxGroup | — | `_Mc_CheckboxGroup/` | Chưa có |
| _MC_Collapse | — | `_Mc_Collapse/` | Chưa có |
| _MC_Combobox | — | `_Mc_Combobox/` | Chưa có |
| _MC_ConnectStatus | — | `_Mc_ConnectStatus/` | Chưa có |
| _MC_DateDropdown | — | `_Mc_DateDropdown/` | Chưa có |
| _MC_DatePicker | — | `_Mc_DatePicker/` | Chưa có |
| _MC_Dialog | — | `_Mc_Dialog/` | Chưa có |
| _MC_DialogOverlay | — | `_Mc_DialogOverlay/` | Chưa có |
| _MC_DurationDropdown | — | `_Mc_DurationDropdown/` | Chưa có |
| _MC_DurationMenu | — | `_Mc_DurationMenu/` | Chưa có |
| _MC_EmptyState | — | `_Mc_EmptyState/` | Chưa có |
| _MC_Form | — | `_Mc_Form/` | Chưa có |
| _MC_Header | — | `_Mc_Header/` | Chưa có |
| _MC_ListGroup | — | `_Mc_ListGroup/` | Chưa có |
| _MC_Menu | — | `_Mc_Menu/` | Chưa có |
| _MC_Popover | — | `_Mc_Popover/` | Chưa có |
| _MC_PriorityDropdown | — | `_Mc_PriorityDropdown/` | Chưa có |
| _MC_RadioGroup | — | `_Mc_RadioGroup/` | Chưa có |
| _MC_RightRail | — | `_Mc_RightRail/` | Chưa có |
| _MC_SettingRow | — | `_Mc_SettingRow/` | Chưa có |
| _MC_Sidebar | — | `_Mc_Sidebar/` | Chưa có |
| _MC_SidePanel | — | `_Mc_SidePanel/` | Chưa có |
| _MC_Steps | — | Không đồng bộ (Draft) | Chưa có |
| _MC_Table | — | `_Mc_Table/` | Chưa có |
| _MC_Tabs | — | `_Mc_Tabs/` | Chưa có |
| _MC_TaskCard | — | `_Mc_TaskCard/` | Chưa có |
| _MC_TaskDetail | — | `_Mc_TaskDetail/` | Chưa có |
| _MC_TimeboxBlock | — | `_Mc_TimeboxBlock/` | Chưa có |
| _MC_Toast | — | `_Mc_Toast/` | Chưa có |
| _MC_Toolbar | — | `_Mc_Toolbar/` | Chưa có |
| _SF_ActualTimePrompt | — | Không đồng bộ (Draft) | Chưa có |
| _SF_AddTaskPopup | — | `_Sf_AddTaskPopup/` | Chưa có |
| _SF_AddTaskRow | — | `_Sf_AddTaskRow/` | Chưa có |
| _SF_AgentSetupCard | — | `_Sf_AgentSetupCard/` | Chưa có |
| _SF_AiChangeChip | — | `_Sf_AiChangeChip/` | Chưa có |
| _SF_AppSidebar | — | `_Sf_AppSidebar/` | Chưa có |
| _SF_AppToolbar | — | `_Sf_AppToolbar/` | Chưa có |
| _SF_ArchiveRow | — | `_Sf_ArchiveRow/` | Chưa có |
| _SF_BoardRow | — | `_Sf_BoardRow/` | Chưa có |
| _SF_BucketSection | — | `_Sf_BucketSection/` | Chưa có |
| _SF_CalendarPanel | — | `_Sf_CalendarPanel/` | Chưa có |
| _SF_ChannelFilter | — | `_Sf_ChannelFilter/` | Chưa có |
| _SF_ChatComposer | — | `_Sf_ChatComposer/` | Chưa có |
| _SF_ChatMessage | — | `_Sf_ChatMessage/` | Chưa có |
| _SF_ConnectionCard | — | `_Sf_ConnectionCard/` | Chưa có |
| _SF_DayColumn | — | `_Sf_DayColumn/` | Chưa có |
| _SF_DayColumnHeader | — | `_Sf_DayColumnHeader/` | Chưa có |
| _SF_DayDateLabel | — | `_Sf_DayDateLabel/` | Chưa có |
| _SF_DayEmptyState | — | Không đồng bộ (Draft) | Chưa có |
| _SF_DayPickerPopover | — | `_Sf_DayPickerPopover/` | Chưa có |
| _SF_DayScheduleRow | — | Không đồng bộ (Draft) | Chưa có |
| _SF_DayThemeRow | — | Không đồng bộ (Draft) | Chưa có |
| _SF_DropPlaceholder | — | `_Sf_DropPlaceholder/` | Chưa có |
| _SF_DurationMenu | — | `_Sf_DurationMenu/` | Chưa có |
| _SF_FocusBar | — | `_Sf_FocusBar/` | Chưa có |
| _SF_FocusSection | — | `_Sf_FocusSection/` | Chưa có |
| _SF_FocusTimer | — | `_Sf_FocusTimer/` | Chưa có |
| _SF_OnboardingAgent | — | `_Sf_OnboardingAgent/` | Chưa có |
| _SF_OnboardingCalendar | — | `_Sf_OnboardingCalendar/` | Chưa có |
| _SF_OnboardingWelcome | — | `_Sf_OnboardingWelcome/` | Chưa có |
| _SF_OnboardingWorkHours | — | `_Sf_OnboardingWorkHours/` | Chưa có |
| _SF_PlanChangeRow | — | Không đồng bộ (Draft) | Chưa có |
| _SF_PlanningAgentCard | — | Không đồng bộ (Draft) | Chưa có |
| _SF_ReviewTaskRow | — | Không đồng bộ (Draft) | Chưa có |
| _SF_RightRail | — | `_Sf_RightRail/` | Chưa có |
| _SF_SchedulePopover | — | `_Sf_SchedulePopover/` | Chưa có |
| _SF_Splash | — | `_Sf_Splash/` | Chưa có |
| _SF_StatusBanner | — | `_Sf_StatusBanner/` | Chưa có |
| _SF_TaskCard | — | `_Sf_TaskCard/` | Chưa có |
| _SF_TaskDetail | — | `_Sf_TaskDetail/` | Chưa có |
| _SF_TaskPropertyChips | — | `_Sf_TaskPropertyChips/` | Chưa có |
| _SF_TaskQuickInput | — | Không đồng bộ (Draft) | Chưa có |
| _SF_Toast | — | `_Sf_Toast/` | Chưa có |
| _SF_WorkloadMeter | — | Không đồng bộ (Draft) | Chưa có |
| _TP_FocusLayout | — | `_Tp_FocusLayout/` | Chưa có |
| _TP_Home | — | `_Tp_Home/` | Chưa có |
| _TP_Onboarding | — | `_Tp_Onboarding/` | Chưa có |
| _TP_Overlay | — | `_Tp_Overlay/` | Chưa có |
| _TP_RitualLayout | — | Không đồng bộ (Draft) | Chưa có |
| _TP_SettingsLayout | — | `_Tp_SettingsLayout/` | Chưa có |
