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
| Nhấn | Cam (brand-primary) | bg-brand-primary (_hover, _press, _subtle, _subtle_hover), object-brand-primary, border-brand-primary | Nút brand, cột / ngày hôm nay, chấm báo cần chú ý, ProgressBar (chỉ hiển thị, không kéo được) trừ thanh tiến độ ngày | Đang chọn, focus, trang trí; thanh kéo, khoảng giá trị người dùng chọn; vạch, thang đo; mọi thứ mang nghĩa cảnh báo |
| Thành công | Xanh lá (Green) | bg-success, bg-success_subtle, object-success | ✓ hoàn thành; thanh tiến độ ngày (phần đầy); icon Hoàn thành của mục tiêu | Màu channel |
| Đang thực hiện | Tím (Violet) | object-in-progress | Icon trạng thái Đang thực hiện của mục tiêu | Việc đang chạy timer, nền, viền |
| Cảnh báo | Hổ phách (Amber) | bg-warning, bg-warning_subtle, object-warning | Khối lượng sắp chạm ngưỡng, xung đột timebox. Chữ cảnh báo: object-warning trên bg-warning_subtle hoặc nền trung tính; không đặt chữ lên bg-warning | Nhãn `Hạn 17:00`, `Hạn hôm nay`, `Hạn 16/12` trên dòng việc (không có màu nhấn, #15) |
| Nguy hiểm | Đỏ (Red) | bg-error (_hover, _press, _subtle, _subtle_hover), object-error, border-error | Quá tải, tag Quá hạn, lỗi, nút xoá | Màu channel |
| Priority | Gấp Red · Cao Orange · Thấp Blue. Trung bình dùng màu trung tính (object-priority-normal trỏ Gray 12) | object-priority-urgent, -high, -normal, -low | Icon cờ Priority; nhãn mức đang chọn trong menu Priority; nhãn trên chip Priority | Nền, viền, nút; nhãn mức chưa chọn trong menu; nền, viền của chip |
| Channel | 12 màu của bảng channel (`DESIGN-TOKEN.md`, mục channel) | bg-channel-{màu} (_subtle, _subtle_hover, _subtle_press), object-channel-{màu}, border-channel-{màu} | Dấu `#` trước tên channel; chấm màu ở dropdown, bộ lọc, ô chọn màu; block và badge giờ timebox trên lịch; vạch màu ở card và popup mục tiêu | Tên channel; dòng việc (không còn vạch màu); chữ trong block |
| Trung tính | Xám (Gray), 12 bậc | bg-layer-*, bg-hover*, bg-selected*, bg-inverse*, object-*, border-* trung tính | Nền, chữ, viền; đang chọn, focus; task Kế hoạch; chờ đồng bộ; mọi thứ không có tên ở các dòng trên | |

- **Cam dùng ít.** Một màn thường chỉ có một nút brand và (nếu có) cột hôm nay mang cam. Trước khi chốt màn, đếm chỗ có cam: quá hai là gần như chắc chắn sai. Màu Priority và màu channel (kể cả channel orange) không đếm vào số này.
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

Mỗi channel một màu riêng, chọn từ bảng 12 màu cố định; xám là một màu trong bảng và là màu mặc định. Channel không có loại (ADR-0016, thay quy tắc màu theo loại của #12). Bảng màu, thứ tự và token: `DESIGN-TOKEN.md`, mục channel.

Mỗi màu: dấu `#`, chấm, vạch, viền trái ở bậc 11 (object-channel-{màu}, bg-channel-{màu}, border-channel-{màu}); nền nhạt bậc 3 (_subtle); hover / nhấn bậc 4 / 5 (_subtle_hover, _subtle_press).

- **`#Channel` (dòng việc, card, ô soạn, chi tiết việc):** dấu `#` màu object-channel-{màu}, tên channel object-secondary. Không tô nền, không chấm.
- **Ngoại lệ, chip channel** (chip trong popup Thêm việc, Chi tiết việc): tên channel object-primary như chữ của mọi chip khác; dấu `#` vẫn object-channel-{màu} (#47).
- **Dropdown channel, bộ lọc channel:** chấm màu bg-channel-{màu} trước tên. Cuối dropdown là "Quản lý channel", mở Cài đặt › Channel.
- **Cài đặt › Channel:** ô chọn màu là 12 chấm theo thứ tự bảng; màu đang chọn có ✓ và viền border-selected. Mỗi chấm có nhãn tên màu cho trình đọc màn hình và tooltip.
- **Dòng việc:** không còn vạch màu.
- **Lịch:** block timebox nền _subtle, viền trái border-channel cùng màu; hover / nhấn đậm lên một / hai bậc cùng màu. Chữ trong block object-primary. Badge giờ timebox trên lịch nền _subtle, chữ object-primary.
- **Card và popup mục tiêu:** vạch màu bg-channel-{màu} theo channel của mục tiêu.
- Channel gray: block timebox nền Gray 3 dễ lẫn với event Google. Kiểm lại khi vẽ timebox và event (#16, #19).

### Sáng, tối và tương phản

- Vẽ sáng trước. Tối tự đổi qua token, không vẽ tay từng màn. Mặc định theo Windows. Kiểm cả hai chế độ trước khi chốt màn.
- object-onbrand và object-inverse cùng trỏ Gray 1: chữ trắng khi sáng, gần đen (#111) khi tối. Nền đặc bậc 9 giữ sắc ở cả hai chế độ, nên ở chế độ tối nút đặc có chữ tối. Cam brand, đỏ, xanh lá đặc đậm hơn ở chế độ sáng (cam #d14000, tối #ea580c) để chữ trắng đạt 4,5:1 (#108).
- bg-inverse và bg-selected_strong đảo theo chế độ (gần đen khi sáng, gần trắng khi tối), nên control đang chọn luôn tương phản với nền.

Mọi cặp chữ / nền đã đo đều đạt WCAG 2.2 AA ở cả hai chế độ; số đo ở `../DESIGN-TOKEN.md`, mục Tương phản. Chỗ chưa đạt hoặc chưa đo, tránh bằng cách dùng:

- **Không đặt chữ lên bg-warning.** Chế độ tối object-primary trên nền này chỉ 1,4:1. Chữ cảnh báo dùng object-warning trên bg-warning_subtle hoặc nền trung tính.
- **Không đặt ô nhập, Checkbox, Radio, Toggle trên bg-layer-3.** border-default_strong đạt 3,2:1 trên bg-layer-1, 3,15:1 trên bg-layer-2 (tối 3,5–3,7:1), nhưng chỉ 2,9:1 trên bg-layer-3.
- **Chữ màu trên nền màu nhạt khác sắc** (ví dụ cờ Priority trên nền channel): chưa đo, không dùng.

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
| Block timebox trên lịch | bg-channel-{màu}_subtle_hover (event: bg-hover) | bg-channel-{màu}_subtle_press (event: bg-hover_press) |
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

## Dòng việc

Dòng việc dùng chung cho Hôm nay, Bảng, Lưu trữ, Tìm kiếm (spec: `docs/product/features/viec.md` mục 3.15). Chỗ hẹp thì rút bớt cột. Dòng việc trong card và popup mục tiêu giữ như #14.

```
☐ | Tiêu đề | Ưu tiên | Mục tiêu | #Channel | ▶ | Kế hoạch | Thực tế
```

| Phần | Cách vẽ |
|---|---|
| Nền | Không viền, không vạch màu. Hover: cả dòng bg-hover. Việc đang chọn bằng phím: bg-selected |
| Cạnh tiêu đề | Giờ timebox (Caption, object-secondary, tnum, không màu channel), icon lặp, "2/5" (Caption, object-secondary); tag hạn chót |
| Tag Quá hạn | Badge nền bg-error_subtle, chữ object-error ("Quá hạn"): 5,3:1 sáng, 7,8:1 tối |
| Nhãn hạn chót chưa qua | `Hạn 17:00`, `Hạn hôm nay`, `Hạn 16/12`: Caption, object-secondary, không có màu nhấn |
| Ưu tiên | Cờ Bold + tên mức ("Gấp", "Cao", "Thấp"), màu object-priority-{mức}; ẩn khi Trung bình |
| Mục tiêu | Tên mục tiêu, Caption, object-secondary; ẩn khi chưa gắn |
| `#Channel` | Dấu `#` object-channel-{màu}, tên object-secondary; luôn hiện |
| ▶ | IconButton ghost, object-primary. Chỉ có ở việc chưa xong không ở Drift; hiện khi hover. Riêng danh sách hôm nay: luôn hiện ở việc chưa xong đầu tiên và việc đã có Thực tế; khi có việc đang chạy timer thì ▶ của việc chưa xong đầu tiên chỉ hiện khi hover (FR-VIEC-72) |
| ⏸ đang chạy | Thay chỗ ▶: icon ⏸ + thời gian đang chạy (Caption - B, tnum, object-primary). Trung tính, không cam |
| Kế hoạch, Thực tế | Caption, tnum, object-secondary; bấm được (hover bg-hover). Thực tế ẩn khi chưa có bản ghi |
| Icon khi hover | Ở chỗ trống trên dòng: icon lịch, cờ (Ưu tiên), mục tiêu (16 px, object-secondary, hover bg-hover). Mỗi icon có tooltip |
| Việc ở Drift | Nhãn "Lưu trữ · <ngăn>" (Caption, object-secondary); không có ▶, không ô Thực tế |

### Thanh tiến độ ngày

- Rãnh bg-layer-4, phần đầy bg-success. Không có chữ số; danh sách trống thì ẩn thanh.
- Phần đầy so với nền trang: 4,5:1 trở lên ở cả hai chế độ; so với rãnh 3,9:1 sáng, 4,6:1 tối (#108). Thanh là phần bổ trợ: tiến độ đọc được từ nhóm đã xong; trong code thanh có role progressbar và giá trị cho trình đọc màn hình.
- Chuyển động: mục Chuyển động.

### Icon trạng thái mục tiêu

Mới tạo: vòng **nét đứt** object-secondary. Đang thực hiện: vòng nét liền object-in-progress (tím). Hoàn thành: check object-success.

Mới tạo và Đang thực hiện khác nhau cả ở hình (nét đứt / nét liền), không chỉ ở màu: Gray 11 với Violet 11 gần như cùng độ sáng, người khó phân biệt màu vẫn thấy khác (nguyên tắc "màu không bao giờ là dấu hiệu duy nhất", #47).

## Chữ

Hai họ font, tối đa hai, một thang cỡ. Giá trị mọi token chữ: `../DESIGN-TOKEN.md`, mục Chữ.

- **Inter** cho mọi chữ, hai độ đậm: 400 và 600 (token có hậu tố "- B"). Không có 500.
- **Fraunces Soft** (serif bo tròn, custom font của project) chỉ ở token Display: một tiêu đề lớn mỗi màn (`../VISUAL-DIRECTION.md`, mục Pattern). Không dùng cho nhãn, nút, thân bài.

| Token | Cỡ / dòng | Dùng cho |
|---|---|---|
| Display | 40 / 48 | Fraunces Soft 400. Tiêu đề lớn duy nhất của màn: thứ của ngày ở Hôm nay |
| Caption sm (- B) | 10 / 16 | Chỉ số đếm trong badge; không dùng cho câu chữ |
| Caption (- B) | 12 / 18 | Nhãn phụ, thời gian tương đối, chip, phím tắt trong menu |
| Body (- B) | 14 / 20 | Thân bài, menu, tooltip; tiêu đề task trên card |
| Body lg (- B) | 16 / 24 | Tiêu đề trong chi tiết task, ô soạn |
| Heading 6 - B | 20 / 28 | Tiêu đề panel, dialog |
| Heading 5 - B | 24 / 32 | Tiêu đề bước wizard, Cài đặt; header cột ngày (DayColumnHeader) |
| Heading 4 - B | 32 / 40 | Onboarding, màn chào |
| Heading 2 | 48 / 56 | Đồng hồ Focus mode (tnum); số giờ lớn "08:00 – 18:00" ở màn Chọn giờ làm việc của onboarding (tnum, #122) |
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

- **Bóng:** chỉ có shadow-hover-state, cho card và block timebox khi nhấc lên lúc kéo. Hover dùng nền, không dùng bóng. Popover, dialog, toast phân tầng bằng viền border-default + nền khác lớp dưới, không dùng bóng nổi: bố cục phẳng của Snow Luxe tiết chế (`../VISUAL-DIRECTION.md`, mục Shape).
- **Viền:** Dash 1x / 2x / 4x (nét đứt) và Border 1x / 2x / 4x (nét liền), cùng màu border-default_strong.

## Bố cục

Bản 1.0 chỉ có app Windows: thiết kế ở Desktop 2k (≥ 1441) và Desktop F (811–1440). Không vẽ Tablet, Mobile. Cửa sổ app nhỏ nhất 960×600.

### Cửa sổ hẹp

Chốt ở ADR-0039 (#110). Cửa sổ hẹp là lúc làm việc cạnh app khác, nên vùng chính luôn đọc được trọn; thanh trái và thanh bên nhường chỗ.

- **Ba mốc chụp kiểm:** 960 (nhỏ nhất, Snap nửa màn), 1280 (laptop, cỡ khôi phục mặc định), 1440 (khổ chuẩn). Page vẽ ở 1440, chụp kiểm cả ba.
- **Độ rộng đang dùng:** thanh trái 192, dải icon khoảng 56; cột mục tiêu 192, cố định, không thu; thanh bên 320, dải icon khoảng 48.
- **Phần ngày của Hôm nay rộng tối thiểu 600** (tính cả lề): hàng việc đủ mọi cột, tiêu đề không dưới 136. Không bóp hàng việc; thiếu chỗ thì thu thanh.
- **Ngưỡng tự thu, theo bề rộng cửa sổ, chung cho mọi màn có thanh bên:** dưới 1304 thu thanh trái; dưới 1168 thu cả thanh bên. Công thức: thanh trái + cột mục tiêu + thanh bên + 600; đổi độ rộng thì tính lại. Cài đặt chỉ áp ngưỡng thanh trái; Tập trung theo luật riêng.
- **Tự thu là tạm:** không đổi cài đặt của máy, không báo gì; nới cửa sổ thì thanh về trạng thái đã lưu. App không bao giờ tự mở thanh người dùng đã thu.
- **Mở thanh đang bị tự thu:** thanh bên: bấm icon trên dải; thanh trái: bấm nút mở rộng (bấm icon mục thì đổi màn, FR-WIN-44). Thanh mở dạng phủ đè lên vùng chính (tách bằng viền border-default, không bóng; nằm dưới khối nút – □ ×), đúng tab đã bấm. Giữ mở suốt lúc kéo và sau khi thả; bấm ra ngoài hay Esc thì thu.
- **Khối nút – □ ×** (khoảng 138): khi thanh bên là dải, header vùng chính chừa trống phần khối đè; phần trống còn lại vẫn là vùng kéo cửa sổ. Rê chuột hay nhấn × thì nền đỏ kiểu Windows (bg-error, bg-error_press), icon × trắng (object-onbrand); – và □ dùng bg-hover như nút thường (người dùng chốt ở #114).
- **Bảng:** cột rộng tối thiểu 280, số cột là số cột vừa vùng chính, các cột giãn đều cho kín, cuộn dừng khớp mép trái một cột.
- **Lịch:** không tự đổi kiểu xem; ở 960 Tuần vẫn 7 cột, tiêu đề timebox cắt bằng "…".
- **Popup, dialog, menu:** bề rộng cố định; chiều cao tối đa bằng cửa sổ trừ 48 lề trên dưới, nội dung cuộn bên trong, hàng nút cuối luôn thấy. Onboarding: cột giữa giữ bề rộng, cuộn tương tự.
- **Chiều cao 600:** màn chính không có ngưỡng; header của body giữ nguyên, danh sách cuộn.

## Chuyển động

Chốt ở #111, bản thử ở nhánh `prototype/chuyen-dong`. Chỉ dùng chuyển động khi nó giải thích việc vừa xảy ra.

**Thang chung**

- **120 ms** cho thay đổi nhỏ (ô xong, chip, chữ) và **mọi lần ra** (đóng, ẩn).
- **200 ms** cho thay đổi vừa (thanh, popup, toast, kéo thả).
- **240 ms** chỉ cho việc đi xa sang nhóm đã xong.
- Easing: vào và phản hồi `cubic-bezier(.22,1,.36,1)` (ease-out); đi giữa hai chỗ trên màn `cubic-bezier(.65,0,.35,1)` (ease-in-out); ra `cubic-bezier(.4,0,1,1)`.
- Thao tác bằng phím (Alt+↑ / ↓, Esc, Alt+←) luôn đổi ngay, không chạy chuyển động.

**Từng chuyển động**

| Chuyển động | Thời lượng, easing | Khi Windows tắt hiệu ứng |
|---|---|---|
| Thanh tiến độ ngày đầy lên khi xong một việc, rút lại khi bỏ xong | 200 ms, ease-out. Mở màn hay đổi ngày thì thanh hiện ngay ở mức hiện tại, không chạy từ 0 | Đổi ngay, không fade |
| Ô xong của dòng việc | 120 ms, ease-out: vòng đổ xanh lá, ✓ vẽ ra, nảy 0,85 → 1 | Đổi ngay |
| Việc xuống nhóm đã xong | Chờ **500 ms** (để thấy ✓ và kịp bấm lại khi nhầm), rồi trượt 240 ms ease-in-out; các dòng còn lại khép 200 ms ease-out | Vẫn chờ 500 ms, rồi đổi chỗ ngay, fade 120 ms |
| Mở, đóng popup | Mở 200 ms ease-out: lớp phủ fade, popup 0,98 → 1. Đóng 120 ms | Chỉ fade 120 ms |
| Popup việc thay chỗ popup mục tiêu (ADR-0005) | Khung đứng yên; nội dung cũ mờ 120 ms, nội dung mới hiện 200 ms (trượt 4 px); chiều cao co giãn 200 ms | Chỉ fade 120 ms |
| Toast | Vào 200 ms (trượt lên 8 px), ra 120 ms; hiện 6 giây; toast mới nằm trên, toast cũ đứng yên | Chỉ fade 120 ms |
| Dòng xoá thu lại; Hoàn tác mở lại tại chỗ | 200 ms, ease-out | Đổi ngay |
| Kéo thả | Nhấc 120 ms (nền sáng lên, shadow-hover-state); bóng việc bám chuột không trễ; **chỗ thả là một vạch** nhảy theo chuột, các dòng không dịch ra nhường chỗ; thả về chỗ 200 ms; Esc thì về chỗ cũ 200 ms. Vạch dùng chung cho kéo sang ngày khác, Lịch, Lưu trữ | Không nhấc, không trượt; vạch vẫn hiện; thả là đổi chỗ ngay |
| Thanh trái, thanh bên thu và mở | Bề rộng 200 ms ease-in-out; chữ mờ 120 ms trước khi thu, hiện sau khi mở | Đổi ngay |
| Thanh mở dạng phủ ở cửa sổ hẹp (ADR-0039) | Trượt từ mép của thanh 200 ms ease-out, ra 120 ms | Chỉ fade 120 ms |
| ⏸ đang bấm giờ | Chip hiện 120 ms (0,96 → 1); **đứng yên**, không nhịp lặp; số giây đổi không chạy | Hiện ngay |
| Chúc mừng | ✓ nở nhẹ tại chỗ; xong việc cuối của hôm nay thì lớn hơn một lần, không phủ kín màn | Không nở, chỉ hiện ✓ |

Windows tắt hiệu ứng (A11Y-03): không trượt, không phóng; chỉ fade tối đa 120 ms hoặc đổi ngay như bảng trên.

## Khả năng truy cập (WCAG 2.2 AA)

Chuẩn theo SRS mục A11Y-01…05 (`docs/product/SRS.md`). Ngưỡng tương phản của 2.2 AA giống 2.1 AA.

- Tương phản ở cả sáng và tối: chữ ≥ 4,5:1; chữ lớn, icon, viền control ≥ 3:1.
- Mọi thao tác làm được bằng phím, kể cả kéo thả.
- Giao diện không vỡ ở scale 100–200% của Windows (SRS A11Y-04).
- Bố cục không vỡ khi bật text scaling 150% của Windows (cài đặt Text size, chỉ phóng to chữ).
- Tôn trọng cài đặt tắt hoạt ảnh của Windows (xem Chuyển động).

## Giọng văn

Tên hiển thị của các khái niệm, giọng của app và của agent, câu chữ thông báo: `UX-WRITING.md` (#25). Mục này không còn giữ luật riêng; luật cũ "giữ nguyên task, backlog, timebox, rollover, series trên giao diện" đã bỏ.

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
| RightRail | Drawer thu gọn; ở cửa sổ hẹp mở dạng phủ (mục Bố cục, Cửa sổ hẹp) |

### Ngữ nghĩa khi chuyển sang code

Subframe không giữ role, aria hay thẻ button cho component tự dựng. Design doc của từng component ghi phần cần làm trong code (mục RULES, "trong code"). Tối thiểu:

- Phần tử bấm được là `<button>`, liên kết là `<a>`.
- Banner có role alert / status; Collapse có aria-expanded; Steps có aria-current.
- Header và Toolbar là `<header>`; Separator có role separator.
- SearchInput là input type search có nhãn.
