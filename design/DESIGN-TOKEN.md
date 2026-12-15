# Design token

Toàn bộ design token của Snow Rise. Kiến trúc ba tầng, cách đặt tên và quy trình thêm token: `.rules/DESIGN-TOKEN-RULE.md`. Dùng token nào ở đâu: `.rules/DESIGN-GUIDELINE.md`.

Alias trỏ một chiều: semantic → brand hoặc primitive; brand → primitive hoặc mã hex; primitive → mã hex. Chế độ tối đổi ở tầng primitive và brand; tầng semantic giữ nguyên alias.

Giá trị khớp theme Default trên Subframe ngày 15/12/2026 (#108). Ô ghi `?` là thông tin theme không có: hỏi PO, không đoán.

Bộ token theo hướng Snow Luxe tiết chế (`VISUAL-DIRECTION.md`): ít màu, trung tính là chính, một họ chữ cho giao diện cộng một serif cho tiêu đề lớn, bo 4/8/12/16, phẳng. Mọi chữ đọc được đạt WCAG 2.2 AA ở cả sáng lẫn tối: số đo ở mục Tương phản.

## Màu

### Tầng 1 · Primitive

Thang Radix, mỗi họ 12 bậc (`Gray 1` … `Gray 12`). Mã hex xếp theo bậc 1 → 12. Bậc 9 của phần lớn họ màu không có giá trị tối riêng nên dùng chung mã sáng; riêng Red 9, Green 9 và brand-primary-9 có mã tối riêng (bảng dưới).

**Bậc đã chỉnh khỏi Radix (#108).** Ở chế độ sáng, Radix gốc không đủ 4,5:1 cho chữ: bậc 11 trên nền hover, nền đang chọn chỉ 3,7–4,4:1; chữ trắng trên nền đặc bậc 9 chỉ 3,1–3,8:1. Các bậc dưới đây được làm đậm hơn, giữ nguyên sắc (chỉnh độ sáng trong OKLCH), chỉ ở chế độ sáng trừ khi ghi khác:

| Bậc | Radix gốc | Đã chỉnh |
|---|---|---|
| Gray 10 | #838383 (tối #7b7b7b) | #737373 (tối #7e7e7e) |
| Gray 11 | #646464 | #626262 |
| Red 9 · 10 · 11 | #e5484d · #dc3e42 · #ce2c31 | #d43740 · #c82936 · #c11b26 (tối của Red 9 giữ #e5484d) |
| Green 9 · 10 · 11 | #30a46c · #2b9a66 · #218358 | #00844f · #007945 · #007147 (tối của Green 9 giữ #30a46c) |
| Orange 11 | #cc4e00 | #b33600 |
| Amber 11 | #ab6400 | #955000 |
| Blue 11 | #0d74ce | #0062ba |

Thêm họ màu mới hoặc đổi bậc: đo lại các cặp ở mục Tương phản trước khi lưu.

| Họ màu | Dùng làm | Sáng (1 → 12) | Tối (1 → 12) |
|---|---|---|---|
| Gray | Trung tính: nền, chữ, viền, đang chọn; channel gray | #fcfcfc #f9f9f9 #f0f0f0 #e8e8e8 #e0e0e0 #d9d9d9 #cecece #bbbbbb #8d8d8d #737373 #626262 #202020 | #111111 #191919 #222222 #2a2a2a #313131 #3a3a3a #484848 #606060 #6e6e6e #7e7e7e #b4b4b4 #eeeeee |
| Red | Nguy hiểm, quá hạn; Priority Gấp. Không làm màu channel | #fffcfc #fff7f7 #feebec #ffdbdc #ffcdce #fdbdbe #f4a9aa #eb8e90 #d43740 #c82936 #c11b26 #641723 | #191111 #201314 #3b1219 #500f1c #611623 #72232d #8c333a #b54548 #e5484d #ec5d5e #ff9592 #ffd1d9 |
| Orange | Priority Cao; channel orange | #fefcfb #fff7ed #ffefd6 #ffdfb5 #ffd19a #ffc182 #f5ae73 #ec9455 #f76b15 #ef5f00 #b33600 #582d1d | #17120e #1e160f #331e0b #462100 #562800 #66350c #7e451d #a35829 #f76b15 #ff801f #ffa057 #ffe0c2 |
| Amber | Cảnh báo; channel amber | #fefdfb #fefbe9 #fff7c2 #ffee9c #fbe577 #f3d673 #e9c162 #e2a336 #ffc53d #ffba18 #955000 #4f3422 | #16120c #1d180f #302008 #3f2700 #4d3000 #5c3d05 #714f19 #8f6424 #ffc53d #ffd60a #ffca16 #ffe7b3 |
| Green | Thành công: ✓ hoàn thành, thanh tiến độ ngày, mục tiêu Hoàn thành. Không làm màu channel | #fbfefc #f4fbf6 #e6f6eb #d6f1df #c4e8d1 #adddc0 #8eceaa #5bb98b #00844f #007945 #007147 #193b2d | #0e1512 #121b17 #132d21 #113b29 #174933 #20573e #28684a #2f7c57 #30a46c #33b074 #3dd68c #b1f1cb |
| Blue | Priority Thấp; channel blue | #fbfdff #f4faff #e6f4fe #d5efff #c2e5ff #acd8fc #8ec8f6 #5eb1ef #0090ff #0588f0 #0062ba #113264 | #0d1520 #111927 #0d2847 #003362 #004074 #104d87 #205d9e #2870bd #0090ff #3b9eff #70b8ff #c2e6ff |
| Lime | Channel lime | #fcfdfa #f8faf3 #eef6d6 #e2f0bd #d3e7a6 #c2da91 #abc978 #8db654 #bdee63 #b0e64c #5c7c2f #37401c | #11130c #151a10 #1f2917 #29371d #334423 #3d522a #496231 #577538 #bdee63 #d4ff70 #bde56c #e3f7ba |
| Grass | Channel grass | #fbfefb #f5fbf5 #e9f6e9 #daf1db #c9e8ca #b2ddb5 #94ce9a #65ba74 #46a758 #3e9b4f #2a7e3b #203c25 | #0e1511 #141a15 #1b2a1e #1d3a24 #25482d #2d5736 #366740 #3e7949 #46a758 #53b365 #71d083 #c2f0c2 |
| Jade | Channel jade | #fbfefd #f4fbf7 #e6f7ed #d6f1e3 #c3e9d7 #acdec8 #8bceb6 #56ba9f #29a383 #26997b #208368 #1d3b31 | #0d1512 #121c18 #0f2e22 #0b3b2c #114837 #1b5745 #246854 #2a7e68 #29a383 #27b08b #1fd8a4 #adf0d4 |
| Cyan | Channel cyan | #fafdfe #f2fafb #def7f9 #caf1f6 #b5e9f0 #9ddde7 #7dcedc #3db9cf #00a2c7 #0797b9 #107d98 #0d3c48 | #0b161a #101b20 #082c36 #003848 #004558 #045468 #12677e #11809c #00a2c7 #23afd0 #4ccce6 #b6ecf7 |
| Indigo | Channel indigo | #fdfdfe #f7f9ff #edf2fe #e1e9ff #d2deff #c1d0ff #abbdf9 #8da4ef #3e63dd #3358d4 #3a5bc7 #1f2d5c | #11131f #141726 #182449 #1d2e62 #253974 #304384 #3a4f97 #435db1 #3e63dd #5472e4 #9eb1ff #d6e1ff |
| Violet | Channel violet; mục tiêu Đang thực hiện | #fdfcfe #faf8ff #f4f0fe #ebe4ff #e1d9ff #d4cafe #c2b5f5 #aa99ec #6e56cf #654dc4 #6550b9 #2f265f | #14121f #1b1525 #291f43 #33255b #3c2e69 #473876 #56468b #6958ad #6e56cf #7d66d9 #baa7ff #e2ddfe |
| Plum | Channel plum | #fefcff #fdf7fd #fbebfb #f7def8 #f2d1f3 #e9c2ec #deade3 #cf91d8 #ab4aba #a144af #953ea3 #53195d | #181118 #201320 #351a35 #451d47 #512454 #5e3061 #734079 #92549c #ab4aba #b658c4 #e796f3 #f4d4f4 |
| Pink | Channel pink | #fffcfe #fef7fb #fee9f5 #fbdcef #f6cee7 #efbfdd #e7acd0 #dd93c2 #d6409f #cf3897 #c2298a #651249 | #191117 #21121d #37172f #4b143d #591c47 #692955 #833869 #a84885 #d6409f #de51a8 #ff8dcc #fdd1ea |
| Black A (alpha) | Lớp phủ. Theme chỉ có `Black A7` | #00000052 (đen 32%) | #00000099 (đen 60%) |

### Tầng 2 · Brand

| Token | Alias | Ghi chú |
|---|---|---|
| brand-primary-1 … brand-primary-12 | Mã hex riêng, không trỏ tầng 1. Sáng: #fefcfb #fff7f4 #ffece6 #ffdccf #ffcdbb #ffbda5 #faa88a #ef8f6b #d14000 #c43300 #b53400 #592c1b. Tối: #15100d #1e1511 #371a0f #4b1a06 #5b2108 #6b2e15 #833e24 #a9512f #ea580c #dc5000 #ff9a74 #fdd7c9 | Cam, màu brand của Snow Rise. Bậc 9–11 sáng làm đậm (#108, trước là #ea580c #d6510f #cc4a00) để chữ trắng trên nút brand đạt 4,5:1; bậc 10 tối #dc5000 (trước #d84e00) để chữ tối trên nút hover đạt 4,5:1 |

Chưa có: brand-secondary.

### Tầng 3 · Semantic

`{màu}` của channel: một trong 12 màu của bảng channel (mục channel dưới đây). Mỗi channel một màu riêng; channel không có loại (ADR-0016).

#### bg

| Token | Alias | Dùng cho |
|---|---|---|
| bg-layer-1 | Gray 1 | Khung app: sidebar, toolbar; card, dialog |
| bg-layer-2 | Gray 2 | Vùng nội dung chính, panel, cột ngày, ô icon |
| bg-layer-3 | Gray 3 | Rãnh, nền tĩnh nhạt |
| bg-layer-3_hover | Gray 5 | Chưa dùng |
| bg-layer-4 | Gray 4 | Rãnh Toggle tắt, bước đã xong; rãnh thanh tiến độ ngày |
| bg-layer-4_hover | Gray 6 | Chưa dùng |
| bg-layer-4_press | Gray 7 | Rãnh Toggle tắt khi nhấn |
| bg-layer-4_strong | Gray 7 | Nền xám đặc: đoạn trung tính của ProgressBar, chấm chú thích "kế hoạch" |
| bg-hover | Gray 3 | Hover trung tính trên nền trong suốt hoặc bg-layer-1 |
| bg-hover_press | Gray 4 | Nhấn trung tính |
| bg-hover_active | Gray 4 | Đang bật / đang mở |
| bg-selected | Gray 4 | Mục danh sách đang chọn: NavItem, Chip |
| bg-selected_hover | Gray 5 | Mục danh sách đang chọn khi hover |
| bg-selected_strong | Gray 12 | Control đặc đang chọn: Checkbox, Radio, Toggle, ToggleGroup, ngày, bước hiện tại, đoạn đã chọn |
| bg-selected_strong_hover | Gray 11 | Control đặc đang chọn khi hover |
| bg-selected_strong_press | Gray 10 | Control đặc đang chọn khi nhấn |
| bg-inverse | Gray 12 | Tooltip, nút primary đen |
| bg-inverse_hover | Gray 11 | Nút primary đen khi hover |
| bg-inverse_press | Gray 10 | Nút primary đen khi nhấn |
| bg-disabled | Gray 3 | Nền control bị tắt |
| bg-skeleton | Gray 3 | Hình giữ chỗ lúc tải |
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
| bg-success | Green 9 | ✓ hoàn thành; phần đầy của thanh tiến độ ngày |
| bg-success_subtle | Green 3 | Nền thành công nhạt |
| bg-warning | Amber 9 | Cảnh báo: thanh, chấm. Không đặt chữ lên (mục Tương phản) |
| bg-warning_subtle | Amber 3 | Nền cảnh báo nhạt |

#### object

Chữ và icon dùng chung một token.

| Token | Alias | Dùng cho |
|---|---|---|
| object-primary | Gray 12 | Chữ và icon chính |
| object-secondary | Gray 11 | Chữ và icon phụ |
| object-placeholder | Gray 11 | Chữ gợi ý trong ô nhập |
| object-disabled | Gray 8 | Chữ và icon của control bị tắt |
| object-inverse | Gray 1 | Nội dung trên nền đảo và trên control đặc đang chọn |
| object-onbrand | Gray 1 | Chữ trên mọi nền đặc màu: brand, error, success |
| object-brand-primary | brand-primary-11 | Chữ và icon màu brand |
| object-error | Red 11 | Chữ và icon báo lỗi, nguy hiểm |
| object-success | Green 11 | Chữ và icon báo thành công; icon trạng thái Hoàn thành của mục tiêu |
| object-warning | Amber 11 | Chữ và icon cảnh báo |
| object-in-progress | Violet 11 | Icon trạng thái Đang thực hiện của mục tiêu (vòng tím, #14) |
| object-error-light | Red 4 | Chưa dùng |
| object-success-light | Green 7 | Chưa dùng |
| object-warning-light | Amber 4 | Chưa dùng |
| object-priority-urgent | Red 11 | Icon cờ Priority Gấp; nhãn mức đang chọn trong menu Priority |
| object-priority-high | Orange 11 | Như trên, mức Cao |
| object-priority-normal | Gray 12 | Nhãn mức Trung bình trong menu và chip Priority. Trung bình không có màu nhấn và không hiện trên dòng việc (#12) |
| object-priority-low | Blue 11 | Như trên, mức Thấp |

Năm token ghi "Chưa dùng" (bg-layer-3_hover, bg-layer-4_hover và ba token `-light`) có trong theme nhưng không component nào dùng (rà ngày 02/12/2026). PO chốt giữ lại. Ba token `-light` có tên không theo mẫu `loại-vai trò_mức độ_trạng thái`: trước khi dùng, hỏi PO để đổi tên cho đúng mẫu.

#### border

| Token | Alias | Dùng cho |
|---|---|---|
| border-default | Gray 6 | Viền trang trí: card, divider, popover, menu, dialog |
| border-default_hover | Gray 7 | ToggleGroup khi hover |
| border-default_subtle | Gray 4 | Vòng sáng nhạt khi hover, ví dụ nút kéo của thanh kéo |
| border-default_subtle_press | Gray 5 | Vòng sáng nhạt khi nhấn |
| border-default_strong | Gray 9 | Viền control: ô nhập, Checkbox, Radio, Toggle; viền nét đứt |
| border-default_strong_hover | Gray 10 | Viền control khi hover |
| border-selected | Gray 12 | Viền, gạch chân, nấc thang đo của phần tử đang chọn |
| border-selected_hover | Gray 11 | Như trên, khi hover |
| border-focus | Gray 12 | Viền ô nhập đang focus; vòng focus bàn phím |
| border-error | Red 9 | Viền ô nhập báo lỗi |
| border-brand-primary | brand-primary-9 | Viền màu brand |

Chưa có, thêm khi cần: border-warning, border-success, border-information, bg-information, bg-brand-secondary.

#### channel

Bảng 12 màu channel (ADR-0016). Thứ tự dưới đây là thứ tự trong ô chọn màu ở Cài đặt › Channel và thứ tự cấp màu mặc định cho channel mới (FR-VIEC-74): channel mới nhận màu đầu tiên chưa channel nào dùng, hết màu thì quay vòng. Thứ tự xen kẽ các sắc cách xa nhau, để vài channel đầu luôn khác màu rõ.

| Thứ tự | `{màu}` | Họ màu | Nhãn (cho trình đọc màn hình, tooltip) |
|---|---|---|---|
| 1 | gray | Gray | Xám (màu của channel "Cá nhân" tạo sẵn) |
| 2 | blue | Blue | Xanh dương |
| 3 | grass | Grass | Xanh cỏ |
| 4 | orange | Orange | Cam (màu của channel "Công việc" tạo sẵn, gần màu brand nhất) |
| 5 | violet | Violet | Tím |
| 6 | cyan | Cyan | Xanh lơ |
| 7 | pink | Pink | Hồng |
| 8 | amber | Amber | Hổ phách |
| 9 | indigo | Indigo | Chàm |
| 10 | jade | Jade | Ngọc |
| 11 | plum | Plum | Mận |
| 12 | lime | Lime | Vàng chanh |

Nhãn là nhãn làm việc; câu chữ cuối do #25 chốt. Không có đỏ (dành cho quá hạn, lỗi, Priority Gấp) và xanh lá Green (dành cho thành công, thanh tiến độ ngày).

Mỗi `{màu}` có sáu token, cùng mẫu:

| Token | Alias | Dùng cho |
|---|---|---|
| bg-channel-{màu} | {Họ màu} 11 | Chấm màu (dropdown channel, bộ lọc channel, ô chọn màu); vạch màu ở card và popup mục tiêu |
| bg-channel-{màu}_subtle | {Họ màu} 3 | Nền block timebox; nền badge giờ timebox trên lịch |
| bg-channel-{màu}_subtle_hover | {Họ màu} 4 | Block timebox khi hover |
| bg-channel-{màu}_subtle_press | {Họ màu} 5 | Block timebox khi nhấn |
| object-channel-{màu} | {Họ màu} 11 | Dấu `#` đứng trước tên channel |
| border-channel-{màu} | {Họ màu} 11 | Viền trái của block timebox |

Ví dụ: `object-channel-blue` → Blue 11, `bg-channel-gray_subtle` → Gray 3.

Tên channel và chữ trong block, badge timebox **không** dùng màu channel: tên channel là object-secondary, chữ trong block và badge là object-primary.

Tương phản, đo ngày 15/12/2026 trên cả 12 màu (số là mức thấp nhất):

| Cặp | Sáng | Tối | Mức cần |
|---|---|---|---|
| object-channel / bg-channel trên bg-layer-1, bg-layer-2, bg-hover | 4,09:1 (jade trên bg-hover) | 7,53:1 | 3,5:1 |
| object-primary trên _subtle, _subtle_hover, _subtle_press | 11,51:1 | 8,86:1 | 4,5:1 |
| border-channel trên _subtle | 4,19:1 (jade) | 7,08:1 | 3:1 |

Dấu `#` và chấm màu là ký hiệu nhận diện: tên channel đứng cạnh (hoặc nhãn của chấm) mang nghĩa. Mức cần là 3,5:1, không phải 4,5:1 của chữ (PO chốt 04/12/2026, review PR #49). Không dùng bậc 11 làm chữ trên nền bậc 3: ở chế độ sáng cyan, jade, lime chỉ đạt 4,2–4,3:1. Không dùng bậc 9 làm viền trái: amber, lime chỉ đạt 1,2–1,5:1 trên nền bậc 3.

Channel đỏ đã bỏ khỏi theme Subframe ngày 15/12/2026 (#108), chỗ duy nhất đang dùng chuyển sang pink.

### Tương phản

Đo ngày 15/12/2026 (#108) theo công thức WCAG 2.2, trên giá trị ở bảng Tầng 1. Số là mức thấp nhất của cả nhóm. G1–G5 là các nền trung tính chữ có thể nằm trên: bg-layer-1 … bg-layer-4, bg-hover, bg-selected, bg-selected_hover.

| Cặp | Sáng | Tối | Mức cần |
|---|---|---|---|
| object-primary trên G1–G5 | 12,34:1 | 11,21:1 | 4,5:1 |
| object-secondary, object-placeholder trên G1–G5 | 4,62:1 | 6,27:1 | 4,5:1 |
| object-inverse trên bg-inverse (nghỉ, hover, nhấn) | 4,62:1 | 4,65:1 | 4,5:1 |
| object-onbrand trên bg-brand-primary, bg-error, bg-success (nghỉ, hover, nhấn) | 4,61:1 | 4,67:1 | 4,5:1 |
| object-brand-primary, -error, -success, -warning, -priority-* trên G1–G5 | 4,60:1 | 6,17:1 | 4,5:1 |
| object-brand-primary, -error, -success, -warning trên nền _subtle cùng màu (bậc 3, 4) | 4,74:1 | 6,66:1 | 4,5:1 |
| object-in-progress trên G1–G5 | 4,68:1 | 6,23:1 | 3:1 (icon) |
| border-default_strong trên bg-layer-1, bg-layer-2 | 3,15:1 | 3,45:1 | 3:1 |
| border-error, bg-brand-primary, bg-success trên bg-layer-1, bg-layer-2 | 4,49:1 | 4,49:1 | 3:1 |
| Tag Quá hạn: object-error trên bg-error_subtle | 5,30:1 | 7,75:1 | 4,5:1 |

Cặp không đạt, tránh bằng rule:

- **Chữ trên bg-warning:** object-primary đạt 10,32:1 khi sáng nhưng chỉ 1,36:1 khi tối. Không đặt chữ lên bg-warning; chữ cảnh báo dùng object-warning trên bg-warning_subtle hoặc nền trung tính.
- **Viền control trên bg-layer-3:** border-default_strong chỉ 2,91:1. Không đặt ô nhập, Checkbox, Radio, Toggle trên bg-layer-3.
- object-disabled không tính: chữ của control bị tắt được miễn theo WCAG.

## Chữ

Hai họ chữ: Inter cho mọi chữ giao diện; Fraunces Soft (serif bo tròn, custom font của project) chỉ ở token Display. Một thang cỡ, mỗi cỡ hai độ đậm: 400 và 600 (hậu tố `- B`). Letter spacing 0. Chữ không đổi theo chế độ tối. Dùng token nào ở đâu: `.rules/DESIGN-GUIDELINE.md`, mục Chữ.

| Token | Họ chữ | Cỡ / dòng (px) | Độ đậm |
|---|---|---|---|
| Caption sm, Caption sm - B | Inter | 10 / 16 | 400, 600 |
| Caption, Caption - B | Inter | 12 / 18 | 400, 600 |
| Body, Body - B | Inter | 14 / 20 | 400, 600 |
| Body lg, Body lg - B | Inter | 16 / 24 | 400, 600 |
| Heading 6, Heading 6 - B | Inter | 20 / 28 | 400, 600 |
| Heading 5, Heading 5 - B | Inter | 24 / 32 | 400, 600 |
| Heading 4, Heading 4 - B | Inter | 32 / 40 | 400, 600 |
| Heading 3, Heading 3 - B | Inter | 40 / 48 | 400, 600 |
| Display | Fraunces Soft | 40 / 48 | 400 |
| Heading 2, Heading 2 - B | Inter | 48 / 56 | 400, 600 |
| Heading 1, Heading 1 - B | Inter | 56 / 64 | 400, 600 |

Font mặc định của theme: Inter; màu chữ mặc định: object-primary.

## Bo góc

| Token | Giá trị (px) |
|---|---|
| rounded-none | 0 |
| rounded-sm | 4 |
| rounded-md | 8 |
| rounded-lg | 12 |
| rounded-xl | 16 |
| rounded-xxl | 24 (không dùng trong 1.0) |
| rounded-full | 9999 |

Thang dùng là 4/8/12/16 (`VISUAL-DIRECTION.md`, mục Shape). Chỗ dùng: `.rules/DESIGN-GUIDELINE.md`, mục Bo góc, bóng, viền.

## Bóng

| Token | Sáng | Tối |
|---|---|---|
| Hover State (`shadow-hover-state`) | 0 8 10 0 #1212120d | 0 8 10 0 #f0f0f00d |

Token bóng duy nhất. Bố cục phẳng của Snow Luxe tiết chế không có panel nổi: popover, dialog, toast phân tầng bằng viền border-default và nền khác lớp dưới.

## Viền

| Token | Độ dày | Nét | Màu |
|---|---|---|---|
| Border 1x · 2x · 4x | 1 · 2 · 4 px | Liền | border-default_strong |
| Dash 1x · 2x · 4x | 1 · 2 · 4 px | Đứt | border-default_strong |

Màu viền theo chế độ sáng / tối qua token border-default_strong.
