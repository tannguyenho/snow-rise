Snow Rise điềm tĩnh: nhiều khoảng trắng, ít màu, nhấn đúng chỗ.

Doc này nói **dùng gì, ở đâu**. Kiến trúc và cách tạo token màu: `DESIGN-TOKEN-RULE.md`. Cách dựng page và component (template, Snowflake, tầng component): `TEMPLATE-RULE.md`, `MAIN-COMPONENT-RULE.md`, `SNOWFLAKE-RULE.md`.

## Thương hiệu

- **Tên:** Snow Rise.
- **Màu brand:** cam (brand-primary). Cách dùng: mục Màu.
- **Biểu tượng:** sáu mũi tên hướng vào tâm, ghép thành hình bông tuyết.

## Nguyên tắc

Khi lưỡng lự, theo bốn nguyên tắc:

1. **Màu chỉ để báo trạng thái hoặc chỉ chỗ cần nhìn.** Mặc định là trung tính.
2. **Chuột là chính, phím tắt để nhanh.** Tính năng hay dùng có phím tắt, hiện trong tooltip và menu bằng Kbd. Trạng thái đang chọn luôn thấy được và khác hover.
3. **Trung thực về trạng thái.** Chờ đồng bộ, lỗi, do AI làm, có Hoàn tác đều hiện rõ: icon chờ đồng bộ trên card, chip "AI", toast nói đúng việc vừa xảy ra.
4. **Gõ là xong.** Không bắt điền form: mặc định tốt, sửa tại chỗ, lưu ngay. Chi tiết task không có nút Lưu; ô soạn chỉ cần tiêu đề.

## Màu

### Mặc định trung tính

Mọi phần tử mới (control, thanh, vạch, nền, viền, icon) bắt đầu bằng token trung tính. Chỉ dùng màu khi phần tử có tên trong cột "Dùng cho" của bảng Vai trò màu. Không có tên → trung tính, kể cả khi trông nhạt. Lưỡng lự giữa cam và trung tính → trung tính.

Page và component dùng thẳng token ngữ nghĩa; không dùng bảng gốc hay mã hex. Thiếu vai trò thì dừng lại, báo PO, không lấy tạm bảng gốc.

### Vai trò màu

| Vai trò | Sắc | Token | Dùng cho | Không dùng cho |
|---|---|---|---|---|
| Nhấn | Cam (brand-primary) | bg-brand-primary (_hover, _press, _subtle, _subtle_hover), object-brand-primary, border-brand-primary | Nút brand, cột / ngày hôm nay, chấm báo cần chú ý, ProgressBar (chỉ hiển thị, không kéo được) | Đang chọn, focus, trang trí; thanh kéo, khoảng giá trị người dùng chọn; vạch, thang đo; mọi thứ mang nghĩa cảnh báo |
| Thành công | Xanh lá (Green) | bg-success, bg-success_subtle, object-success | ✓ hoàn thành, thanh tiến độ ngày | |
| Cảnh báo | Hổ phách (Amber) | bg-warning, bg-warning_subtle, object-warning | "Dời n ngày", due sắp tới, khối lượng sắp chạm ngưỡng, xung đột timebox | |
| Nguy hiểm | Đỏ (Red) | bg-error (_hover, _press, _subtle, _subtle_hover), object-error, border-error | Quá tải, quá hạn, lỗi, nút xoá | |
| Priority | Gấp Red · Cao Orange · Thấp Blue. Trung bình dùng màu trung tính (object-priority-normal trỏ Gray 12) | object-priority-urgent, -high, -normal, -low | Icon cờ Priority; nhãn mức đang chọn trong menu Priority; nhãn trên chip Priority | Nền, viền, nút; nhãn mức chưa chọn trong menu; nền, viền của chip |
| Trung tính | Xám (Gray), 12 bậc | bg-layer-*, bg-hover*, bg-selected*, bg-inverse*, object-*, border-* trung tính | Nền, chữ, viền; đang chọn, focus; task Kế hoạch; chờ đồng bộ; mọi thứ không có tên ở các dòng trên | |

- **Cam dùng ít.** Một màn thường chỉ có một nút brand và (nếu có) cột hôm nay mang cam. Trước khi chốt màn, đếm chỗ có cam: quá hai là gần như chắc chắn sai. Màu Priority không đếm vào số này.
- **Priority luôn có một mức** (mặc định Trung bình). Chip và menu Priority không có trạng thái "chưa có mức", menu có đúng bốn mức, không có "Bỏ chọn" hay dấu ×. Dòng việc chỉ hiện priority khác Trung bình (#12).
- **Màu không bao giờ là dấu hiệu duy nhất.** Quá tải, quá hạn, do AI làm, đang chọn luôn kèm icon, chữ hoặc hình dạng. Màu Priority luôn đi kèm cờ Bold + tên mức (trong menu thêm ✓).
- **Không dùng màu info.** Token info đã bỏ; thông tin trung tính (banner offline, toast thường) dùng xám + màu nhấn.
- **Viền trạng thái chỉ có** border-error và border-brand-primary. Cảnh báo / thành công cần viền thì dùng border-default_strong + icon.

### Đang chọn

Dùng trung tính, không dùng cam. Phân biệt bằng hình dạng (nền, viền, chữ đậm, ✓), không chỉ bằng sắc độ.

| Phần tử | Cách vẽ |
|---|---|
| Control nhỏ: Checkbox, Radio, Toggle, ToggleGroup, ngày trong DatePicker, bước hiện tại của Steps | Nền bg-selected_strong, nội dung object-inverse, viền border-selected |
| Card lựa chọn (CheckboxCard) | Viền border-selected 1 px, nhãn đậm (- B), ✓ object-primary |
| Mục danh sách (NavItem, Chip) | Nền bg-selected (hover là bg-hover), chữ đậm object-primary |
| Item Select / Combobox / Menu | ✓ + chữ đậm |
| Tabs | Gạch chân border-selected |
| Thanh kéo / chọn khoảng (slider, range giờ làm việc) | Rãnh bg-layer-3, đoạn đã chọn bg-selected_strong, nút kéo nền bg-layer-1 viền 2 px border-selected |

Thang đo dưới thanh kéo sáng theo khoảng đã chọn:

| | Nấc chính | Nấc phụ | Nhãn |
|---|---|---|---|
| Ngoài khoảng | border-default_strong | border-default | Caption, object-secondary |
| Trong khoảng | border-selected | border-default_strong_hover | Caption - B, object-primary |

### Quy ước bậc

1–2 nền trang · 3–5 nền nhạt / hover · 6–8 viền · 9–10 nền đặc · 11–12 chữ và icon.

Ngoại lệ: viền control (ô nhập, Checkbox, Radio, Toggle) dùng bậc 9 (border-default_strong), hover bậc 10, để đạt 3:1. Viền trang trí (card, divider, popover) giữ bậc 6 (border-default).

### Màu channel

Màu của việc theo **loại** channel, không theo từng channel: việc làm là Alpenglow (hồng, `work`), việc đời sống là Gold (vàng, `life`). Channel không có màu riêng và không có channel "chưa phân loại" (glossary, #12).

Mỗi loại: vạch, chấm, chữ, viền ở bậc 11 (bg-channel-{loại}, object-channel-{loại}, border-channel-{loại}); nền nhạt bậc 3 (_subtle); hover / nhấn bậc 4 / 5 (_subtle_hover, _subtle_press). Mã hex của hai họ màu chưa có [cần chốt].

- **Dòng việc:** vạch màu theo loại channel, kèm tên channel khi có.
- **Card, ô soạn, bộ lọc:** chấm màu + "#tên", không tô nền đặc. Hai channel cùng loại có cùng màu, nên tên channel là thứ phân biệt chúng.
- **Lịch:** block timebox nền _subtle, viền trái border-channel cùng màu; hover / nhấn đậm lên một / hai bậc cùng màu.
- **Badge giờ timebox trên card:** màu channel của task, không dùng cam.

### Sáng, tối và tương phản

- Vẽ sáng trước. Tối tự đổi qua token, không vẽ tay từng màn. Mặc định theo Windows. Kiểm cả hai chế độ trước khi chốt màn.
- object-onbrand và object-inverse cùng trỏ Gray 1: chữ trắng khi sáng, gần đen (#111) khi tối. Nền đặc bậc 9 giữ màu ở cả hai chế độ, nên ở chế độ tối nút đặc có chữ tối.
- bg-inverse và bg-selected_strong đảo theo chế độ (gần đen khi sáng, gần trắng khi tối), nên control đang chọn luôn tương phản với nền.

Chỗ tương phản cần để ý:

- **Chữ trên nút đặc:** object-onbrand trên bg-brand-primary, bg-error, bg-success ở chế độ sáng chỉ 3,1–3,8:1 (tối 4,8–6:1). Dùng tối thiểu Body - B (600); token cần chỉnh [cần chốt].
- **Nền cảnh báo:** trên bg-warning, chế độ sáng dùng object-primary (10:1), không chữ trắng. Chế độ tối object-primary chỉ còn 1,4:1 [cần chốt token chữ cho nền cảnh báo].
- **Viền control trên bg-layer-3:** border-default_strong đạt 3,2:1 trên bg-layer-1, 3,15:1 trên bg-layer-2 (tối 3,5–3,7:1), nhưng chỉ 2,9:1 trên bg-layer-3. Không đặt ô nhập, Checkbox, Radio, Toggle trên bg-layer-3.

## Trạng thái tương tác

Mọi thứ bấm được có Hover, Press, và Disabled nếu tắt được. Active (đang bật / đang mở, ví dụ nút đang mở menu) dùng khi có.

| Loại control | Hover | Press |
|---|---|---|
| Nút brand (cam) | bg-brand-primary_hover | bg-brand-primary_press |
| Nút primary (đen) | bg-inverse_hover | bg-inverse_press |
| Nút danger (đỏ đặc) | bg-error_hover | bg-error_press |
| Control đặc đang chọn (Checkbox / Radio đã chọn, Toggle bật, ToggleGroup, ngày đang chọn) | bg-selected_strong_hover | bg-selected_strong_press |
| Trung tính trong suốt hoặc trên bg-layer-1 (ghost, secondary, tab, dòng / card bấm được, menu item, Collapse, Link; nút trong Toast nền sáng) | bg-hover | bg-hover_press |
| Mục danh sách đang chọn (NavItem, Chip) | bg-selected_hover | — |
| Nguy hiểm dạng ghost (danger-ghost, menu item xoá) | bg-error_subtle | bg-error_subtle_hover |
| Ngày hôm nay (DatePicker) | bg-brand-primary_subtle_hover | — |
| Block timebox trên lịch | bg-channel-{loại}_subtle_hover (event: bg-hover) | bg-channel-{loại}_subtle_press (event: bg-hover_press) |
| Checkbox / Radio / Toggle chưa chọn | Viền border-default_strong_hover | Nền bg-hover_press (Toggle: bg-layer-4_press) |
| Nút kéo của thanh kéo | Vòng 4 px border-default_subtle | Vòng border-default_subtle_press |
| Ô nhập (TextField, TextArea, Select, NumberInput, TimeInput, SearchInput, ô soạn task, DayThemeRow) | Viền border-default_strong → border-default_strong_hover | — |
| Nút trên nền tối (inverse-ghost) | bg-inverse_hover | bg-inverse_press |

### Focus

- **Click chuột không hiện vòng focus.** Trong Subframe, Button, IconButton, Checkbox, Radio, Toggle, Tabs không vẽ trạng thái Focused.
- **Bàn phím (trong code):** mọi control tới được bằng Tab. Vòng focus dùng focus-visible (không dùng focus): viền 2 px border-focus, cách control 2 px.
- **Ô nhập luôn có focus**, cả khi click lẫn Tab: TextField, TextArea, Select, NumberInput, TimeInput, SearchInput, ô soạn task có viền border-focus 1 px (trung tính, không cam).
- **Ô nhập báo lỗi:** viền border-error.

### Disabled

- **Control** (nút, ô nhập, Checkbox, Radio, Toggle, menu item…): nền bg-disabled, chữ / icon object-disabled, không đổi khi hover, nhấn.
- **Phần tử mang màu nhận diện** (Badge, ChannelTag, mọi component có biến thể theo màu channel hoặc màu trạng thái): giữ màu, làm mờ cả phần tử 40% (opacity-40 trên root). Không đổi sang bg-disabled vì mọi màu sẽ thành một xám; không tạo token _disabled riêng. Trong component: prop boolean `disabled` (mặc định tắt), chỉ gắn opacity-40 lên root.

## Chữ

Inter, hai độ đậm: 400 và 600 (token có hậu tố "- B"). Không có 500. Tối đa hai họ font (hiện một).

| Token | Cỡ / dòng | Dùng cho |
|---|---|---|
| Caption sm (- B) | 10 / 16 | Chỉ số đếm trong badge; không dùng cho câu chữ |
| Caption (- B) | 12 / 18 | Nhãn phụ, thời gian tương đối, chip, phím tắt trong menu |
| Body (- B) | 14 / 20 | Thân bài, menu, tooltip; tiêu đề task trên card |
| Body lg (- B) | 16 / 24 | Tiêu đề trong chi tiết task, ô soạn |
| Heading 6 - B | 20 / 28 | Tiêu đề panel, dialog |
| Heading 5 - B | 24 / 32 | Tiêu đề bước wizard, Cài đặt; header cột ngày (DayColumnHeader) |
| Heading 4 - B | 32 / 40 | Onboarding, màn chào |
| Heading 2 | 48 / 56 | Đồng hồ Focus mode (tnum) |
| Heading 3, Heading 1 | 40 / 48, 56 / 64 | Không dùng trong 1.0 |

- **Số thời gian dùng tnum:** timer, "1:30 / 2:00", tổng ngày, giờ projection.
- **Dấu tiếng Việt hai tầng** ("Ế", "ỗ") dễ bị cắt: kiểm mọi component bằng chuỗi "Ếch ỗng Ữ Ặ" ở cỡ nhỏ nhất nó dùng. Body 14 / 20 (≈1,43) thấp hơn mức 1,5 khuyên dùng; nếu cắt thì tăng line-height của token, không sửa riêng từng chỗ.

## Icon

Bộ Solar đã upload vào project: lưới 24, nét 1,5, đầu nét và góc nối tròn. Chỉ dùng bộ này; không dùng icon Lucide của Subframe (tên bắt đầu bằng Feather), không trộn hai bộ.

- **Tên:** Nhóm + Tên + Kiểu, ví dụ TimeCalendarLinear.
- **Kiểu:** Linear là mặc định. Bold chỉ báo trạng thái đang chọn / đã bật của chính icon đó (mục sidebar đang mở, toggle đang bật); không dùng để nhấn mạnh hay trang trí.
- **Cỡ:** 16 px trong chip / dòng / card, 20 px ở toolbar / sidebar.
- **Màu:** monotone, cùng token object-* với chữ. Icon mang nghĩa (cảnh báo, lỗi) dùng object-primary hoặc màu ngữ nghĩa, không object-secondary (nét 1,5 ở 16 px khá mảnh).
- **Icon không chữ** luôn có nhãn cho trình đọc màn hình và tooltip.
- **Icon Solar không có** (chip "AI", biến thể riêng): vẽ đúng lưới 24, nét 1,5, đầu nét tròn, đủ bản Linear và Bold.

### Icon cho khái niệm của app

Một khái niệm một icon, ở mọi màn. Bảng là đề xuất ban đầu; đổi thì đổi ở đây trước.

| Khái niệm | Icon |
|---|---|
| ✨ Trợ lý AI | AstronomyStarsLinear |
| Lịch, timebox | TimeCalendarLinear |
| Timer, Focus | TimeStopwatchLinear |
| Backlog | MessagesConversationInboxLinear |
| Lưu trữ | NotesArchiveLinear |
| Thùng rác, xoá | EssentionalUiTrashBinMinimalisticLinear |
| Daily planning | WeatherSunriseLinear |
| Daily shutdown | WeatherMoonLinear |
| Channel | NetworkItProgrammingHashtagLinear |
| Series lặp | VideoAudioSoundRepeatLinear |
| Chờ đồng bộ | WeatherCloudUploadLinear |
| Hoàn thành | EssentionalUiCheckCircleLinear |
| Hoàn tác | ArrowsActionUndoLeftLinear |
| Cảnh báo | EssentionalUiDangerTriangleLinear |
| Lỗi | EssentionalUiDangerCircleLinear |
| Thông tin | EssentionalUiInfoCircleLinear |
| Thông báo | NotificationsBellLinear |
| Search | SearchMagniferLinear |
| Cài đặt | SettingsFineTuningSettingsLinear |
| Bảng phím tắt | ElectronicDevicesKeyboardLinear |

## Bo góc, bóng, viền

| Token | Giá trị | Dùng cho |
|---|---|---|
| rounded-sm | 4 | Checkbox, chip, badge, phím tắt |
| rounded-md | 8 | Nút, ô nhập, card task, menu item |
| rounded-lg | 12 | Popover, menu, toast, block timebox |
| rounded-xl | 16 | Dialog, Cài đặt |
| rounded-full | — | Avatar, chấm channel, toggle |
| rounded-xxl | 24 | Không dùng trong 1.0 |

- **Bóng:** chỉ có shadow-hover-state, cho card và block timebox khi nhấc lên lúc kéo. Hover dùng nền, không dùng bóng. Popover, dialog, toast phân tầng bằng viền border-default + nền khác lớp dưới; chưa có token bóng nổi [cần thêm nếu cần].
- **Viền:** Dash 1x / 2x / 4x (nét đứt) và Border 1x / 2x / 4x (nét liền), cùng màu border-default_strong.

## Bố cục

Bản 1.0 chỉ có app Windows: thiết kế ở Desktop 2k (≥ 1441) và Desktop F (811–1440). Không vẽ Tablet, Mobile. Quy tắc cửa sổ hẹp (panel trượt, sidebar thu): chưa có [cần chốt].

## Chuyển động

120 ms (nhanh) / 200 ms (cơ bản), ease-out. Chỉ dùng khi nó giải thích việc vừa xảy ra:

- Task xong ở ngày khác bay về cột hôm nay.
- Card nhấc khi kéo, thả đúng vạch.
- Panel / lớp trượt đi vào.
- Dòng xoá thu lại; Hoàn tác hiện lại tại chỗ.
- Chúc mừng: ✓ nở nhẹ tại chỗ; xong task cuối của hôm nay thì lớn hơn một lần, không phủ kín màn.

Khi Windows tắt hoạt ảnh: chỉ fade ≤ 120 ms.

## Khả năng truy cập (WCAG 2.1 AA)

- Tương phản ở cả sáng và tối: chữ ≥ 4,5:1; chữ lớn, icon, viền control ≥ 3:1.
- Mọi thao tác làm được bằng phím, kể cả kéo thả.
- Bố cục không vỡ ở text scaling 150% của Windows.
- Tôn trọng cài đặt tắt hoạt ảnh của Windows (xem Chuyển động).

## Giọng văn

- Giao diện tiếng Việt, sentence case.
- Không xưng khi không cần; cần thì "bạn". Câu ngắn, mở đầu bằng động từ: "Kết nối lại lịch Google".
- Không dấu chấm than, không đùa trong lỗi. Lỗi nói đủ hai ý: việc gì không làm được + làm gì tiếp.
- Toast nói đúng việc đã xảy ra: "Đã chuyển 3 task vào Lưu trữ", "Đã xoá · Hoàn tác".
- Help text chỉ thêm khi chức năng không phổ thông, cần giải thích, hoặc khi báo lỗi.
- Giữ nguyên thuật ngữ đã chốt, không dịch: task, backlog, channel, timebox, rollover, series. Priority trên giao diện: Gấp, Cao, Trung bình, Thấp (token và code: urgent, high, normal, low). Instance gọi là "lần".
- Không pha tiếng Anh ngoài các thuật ngữ trên ("Hoàn tác", không "Undo").
- Ngày giờ kiểu Việt: "Thứ Năm 06/11", "09:40", thời lượng "1:30". Không "Nov 6", "9:40 AM".
- Tên trợ lý không chứa "Claude".

## Tham chiếu

### Đối chiếu với component.gallery

Tên trong thư viện component của Snow Rise khác tên chuẩn ở component.gallery. Đọc tài liệu ngoài thì tìm theo cột phải; dựng trong Subframe thì dùng tên cột trái.

| Snow Rise | component.gallery |
|---|---|
| Banner | Alert |
| Collapse | Accordion, Disclosure |
| Steps | Progress indicator (không phải Stepper) |
| Stepper (phần của NumberInput, TimeInput) | Stepper: nút tăng / giảm số |
| ToggleGroup | Segmented control |
| Menu | Dropdown menu |
| Dialog | Modal |
| Chip | Badge / Tag có tương tác (chọn, gỡ) |
| Badge | Badge chỉ để đọc |
| Toggle | Toggle, Switch |
| TextField, TextArea | Text input, Textarea |
| SearchInput | Search input |
| Heading | Heading |
| Text | (không có mục riêng; chữ thân bài) |
| Link | Link |
| Separator | Separator, Divider |
| RangeSlider | Slider |
| Spinner | Spinner, Loader |
| EmptyState | Empty state |
| Header | Header (màn ngoài app shell) |
| Toolbar | App bar của màn trong app. Không phải "Toolbar = Button group" của component.gallery |
| RightRail | Drawer thu gọn (cần xác nhận khi vẽ panel trượt ở cửa sổ hẹp) |

### Ngữ nghĩa khi chuyển sang code

Subframe không giữ role, aria hay thẻ button cho component tự dựng. Design doc của từng component ghi phần cần làm trong code (mục RULES, "trong code"). Tối thiểu:

- Phần tử bấm được là `<button>`, liên kết là `<a>`.
- Banner có role alert / status; Collapse có aria-expanded; Steps có aria-current.
- Header và Toolbar là `<header>`; Separator có role separator.
- SearchInput là input type search có nhãn.
