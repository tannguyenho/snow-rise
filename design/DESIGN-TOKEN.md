# Design token

Toàn bộ design token của Snow Rise. Kiến trúc ba tầng, cách đặt tên và quy trình thêm token: `.rules/DESIGN-TOKEN-RULE.md`. Dùng token nào ở đâu: `.rules/DESIGN-GUIDELINE.md`.

Alias trỏ một chiều: semantic → brand hoặc primitive; brand → primitive hoặc mã hex; primitive → mã hex. Chế độ tối đổi ở tầng primitive; tầng semantic giữ nguyên alias.

Ô ghi `?` là giá trị chưa có trong tài liệu của repo: đối chiếu với theme trên Subframe rồi điền, không đoán.

## Màu

### Tầng 1 · Primitive

Thang Radix, mỗi họ 12 bậc (`Gray 1` … `Gray 12`).

| Họ màu | Dùng làm | Mã hex sáng / tối |
|---|---|---|
| Gray | Trung tính: nền, chữ, viền, đang chọn | ? |
| Red | Nguy hiểm; Priority Gấp; channel red | ? |
| Orange | Priority Cao; channel orange | ? |
| Amber | Cảnh báo; Priority Trung bình; channel amber | ? |
| Green | Thành công | ? |
| Blue | Priority Thấp; channel blue | ? |
| Lime, Grass, Jade, Cyan, Indigo, Violet, Plum, Pink | Channel cùng tên | ? |
| Black A (alpha) | Lớp phủ; `Black A7` = đen 32% ở chế độ sáng, 60% ở chế độ tối | ? |

### Tầng 2 · Brand

| Token | Alias | Ghi chú |
|---|---|---|
| brand-primary-1 … brand-primary-12 | ? | Cam, màu brand của Snow Rise |

Chưa có: brand-secondary.

### Tầng 3 · Semantic

`{màu}` của channel: red, orange, amber, lime, grass, jade, cyan, blue, indigo, violet, plum, pink, none (none trỏ Gray).

#### bg

| Token | Alias | Dùng cho |
|---|---|---|
| bg-layer-1 | Gray 1 | Khung app: sidebar, toolbar; card, dialog |
| bg-layer-2 | ? | Vùng nội dung chính, panel, cột ngày, ô icon |
| bg-layer-3 | Gray 3 | Rãnh, nền tĩnh nhạt |
| bg-layer-4 | ? | Rãnh Toggle tắt, bước đã xong |
| bg-layer-4_press | ? | Rãnh Toggle tắt khi nhấn |
| bg-layer-4_strong | Gray 7 | Nền xám đặc: đoạn trung tính của ProgressBar, chấm chú thích "kế hoạch" |
| bg-hover | Gray 3 | Hover trung tính trên nền trong suốt hoặc bg-layer-1 |
| bg-hover_press | Gray 4 | Nhấn trung tính |
| bg-hover_active | ? | Đang bật / đang mở |
| bg-selected | ? | Mục danh sách đang chọn: NavItem, Chip |
| bg-selected_hover | ? | Mục danh sách đang chọn khi hover |
| bg-selected_strong | Gray 12 | Control đặc đang chọn: Checkbox, Radio, Toggle, ToggleGroup, ngày, bước hiện tại, đoạn đã chọn |
| bg-selected_strong_hover | Gray 11 | Control đặc đang chọn khi hover |
| bg-selected_strong_press | Gray 10 | Control đặc đang chọn khi nhấn |
| bg-inverse | Gray 12 | Tooltip, nút primary đen |
| bg-inverse_hover | Gray 11 | Nút primary đen khi hover |
| bg-inverse_press | Gray 10 | Nút primary đen khi nhấn |
| bg-disabled | ? | Nền control bị tắt |
| bg-skeleton | ? | Hình giữ chỗ lúc tải |
| bg-overlay | Black A7 | Lớp phủ sau dialog |
| bg-brand-primary | brand-primary-9 | Nút brand, cột / ngày hôm nay, chấm báo cần chú ý, ProgressBar |
| bg-brand-primary_hover | brand-primary-10 | Nút brand khi hover |
| bg-brand-primary_press | brand-primary-11 | Nút brand khi nhấn |
| bg-brand-primary_subtle | brand-primary-3 | Nền brand nhạt |
| bg-brand-primary_subtle_hover | brand-primary-4 | Nền brand nhạt khi hover (ngày hôm nay trong DatePicker) |
| bg-error | Red 9 | Nút danger đặc; quá tải, quá hạn, lỗi |
| bg-error_hover | Red 10 | Nút danger khi hover |
| bg-error_press | Red 11 | Nút danger khi nhấn |
| bg-error_subtle | Red 3 | Nền lỗi nhạt; hover của danger-ghost |
| bg-error_subtle_hover | Red 4 | Nhấn của danger-ghost |
| bg-success | Green 9 | ✓ hoàn thành, thanh tiến độ ngày |
| bg-success_subtle | Green 3 | Nền thành công nhạt |
| bg-warning | Amber 9 | Cảnh báo |
| bg-warning_subtle | Amber 3 | Nền cảnh báo nhạt |

#### object

Chữ và icon dùng chung một token.

| Token | Alias | Dùng cho |
|---|---|---|
| object-primary | ? | Chữ và icon chính |
| object-secondary | ? | Chữ và icon phụ |
| object-placeholder | ? | Chữ gợi ý trong ô nhập |
| object-disabled | ? | Chữ và icon của control bị tắt |
| object-inverse | Gray 1 | Nội dung trên nền đảo và trên control đặc đang chọn |
| object-onbrand | Gray 1 | Chữ trên mọi nền đặc màu: brand, error, success |
| object-brand-primary | ? | Chữ và icon màu brand |
| object-error | ? | Chữ và icon báo lỗi, nguy hiểm |
| object-success | ? | Chữ và icon báo thành công |
| object-warning | ? | Chữ và icon cảnh báo |
| object-priority-urgent | Red 11 | Icon cờ Priority Gấp; nhãn mức đang chọn trong menu Priority |
| object-priority-high | Orange 11 | Như trên, mức Cao |
| object-priority-normal | Amber 11 | Như trên, mức Trung bình |
| object-priority-low | Blue 11 | Như trên, mức Thấp |

#### border

| Token | Alias | Dùng cho |
|---|---|---|
| border-default | Gray 6 | Viền trang trí: card, divider, popover, menu, dialog |
| border-default_hover | ? | ToggleGroup khi hover |
| border-default_subtle | ? | Vòng sáng nhạt khi hover, ví dụ nút kéo của thanh kéo |
| border-default_subtle_press | ? | Vòng sáng nhạt khi nhấn |
| border-default_strong | Gray 9 | Viền control: ô nhập, Checkbox, Radio, Toggle; viền nét đứt |
| border-default_strong_hover | Gray 10 | Viền control khi hover |
| border-selected | ? | Viền, gạch chân, nấc thang đo của phần tử đang chọn |
| border-selected_hover | ? | Như trên, khi hover |
| border-focus | ? | Viền ô nhập đang focus; vòng focus bàn phím |
| border-error | ? | Viền ô nhập báo lỗi |
| border-brand-primary | ? | Viền màu brand |

Chưa có, thêm khi cần: border-warning, border-success, border-information, bg-information, bg-brand-secondary.

#### channel

| Token | Alias | Dùng cho |
|---|---|---|
| bg-channel-{màu} | {màu} 11 | Chấm màu channel |
| bg-channel-{màu}_subtle | {màu} 3 | Nền nhạt: block timebox |
| bg-channel-{màu}_subtle_hover | {màu} 4 | Block timebox khi hover |
| bg-channel-{màu}_subtle_press | {màu} 5 | Block timebox khi nhấn |
| object-channel-{màu} | {màu} 11 | Chữ màu channel |
| border-channel-{màu} | {màu} 11 | Viền trái của block timebox |

## Cụm khác

Chữ, bo góc, bóng, viền: tên token, giá trị và chỗ dùng hiện ghi ở `.rules/DESIGN-GUIDELINE.md` (mục Chữ; mục Bo góc, bóng, viền).
