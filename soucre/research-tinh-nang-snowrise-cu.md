# Tính năng ứng viên từ tài liệu SnowRise cũ

- **Nguồn:** repo công khai [`tannguyenho/wakeup`](https://github.com/tannguyenho/wakeup) (bộ tài liệu SnowRise/Wakeup cũ, nhánh mặc định), đọc qua GitHub API.
- **Ngày lấy:** 02/12/2026.
- **File đã đọc:**
  - `GLOSSARY.md`
  - `docs/00-danh-muc-nhom-tinh-nang.md`, `docs/01-quy-tac-dung-chung.md`, `docs/02-tinh-nang-ban-sau.md`
  - `docs/features/prd-g01-tai-khoan.md` … `prd-g12-workspace-billing.md` (12 PRD; đọc mục Phạm vi, Nguyên tắc, Quy tắc cấu hình và danh sách user story; không đọc SRS)
  - `docs/design-brief/flow/README.md` và mục lục của 10 file flow `g01`…`g12` (grep thêm chi tiết phím tắt toàn cục, khay hệ thống)
  - `docs/adr/0001` … `0010`
- **Đối chiếu với:** `context/CONTEXT.md` của Snow Rise (bản cập nhật 02/12/2026).
- **Ticket:** [snow-rise#2](https://github.com/tannguyenho/snow-rise/issues/2).

> Đây là tài liệu tham khảo, không phải quyết định. Danh sách chỉ đưa ứng viên; chọn hay bỏ là việc của các ticket sau.

Trích nguồn viết tắt: `prd-g06 §5` = `docs/features/prd-g06-backlog-rollover.md`, mục 5; `QC-04` = mục QC-04 trong `docs/01-quy-tac-dung-chung.md`; `flow-g02` = `docs/design-brief/flow/g02-quan-ly-task.md`; `ADR-0004` = `docs/adr/0004-…`.

## Bối cảnh: tài liệu cũ là gì

- Bộ tài liệu cũ mô tả một app lập kế hoạch ngày cho **một người dùng**, mô phỏng sát Sunsama (nhiều chỗ ghi "Sunsama: …" làm đối chiếu), gồm 12 nhóm tính năng G01–G12 (`00-danh-muc`).
- Bản 1.0 cũ là app Windows nhưng **có tài khoản và dữ liệu trên cloud**: đăng ký, OAuth lịch, đồng bộ nhiều thiết bị qua server, rollover chạy bằng job phía server (`ADR-0005`, `ADR-0006`, `ADR-0007`, `ADR-0010`). Điều này ngược với quyết định mới của Snow Rise là bản 1.0 chạy local, không tài khoản, không server.
- Mô hình cũ thiên về **công việc**: "lịch làm việc" mặc định T2–T6 09:00–17:00, ritual không nhắc vào ngày nghỉ, sức chứa tính từ giờ làm (`QC-02`). Đời sống chỉ xuất hiện gián tiếp qua context `personal` và khung giờ channel kiểu `#Cá nhân` T2–CN 19:00–22:00 (`prd-g02 §5`, `QC-02` mục 5).

## Chú thích

Cột **Đối chiếu**:

- **Hợp**: khớp với tầm nhìn mới, có thể lấy gần như nguyên.
- **Điều chỉnh**: ý tưởng dùng được nhưng phải đổi để khớp bốn nghi thức, Drift, không phạt, đời sống ngang công việc.
- **Xung đột**: đi ngược một nguyên tắc trong `CONTEXT.md` nếu giữ nguyên.

Cột **Cờ** (bản 1.0 chạy local):

- `SERVER`: tài liệu cũ đặt việc này ở server (job, webhook, gửi email, đồng bộ).
- `TÀI KHOẢN`: cần tài khoản người dùng của app.
- `THANH TOÁN`: gắn gói, trial, thanh toán.
- `AI`: gắn trợ lý AI.
- `OAUTH`: cần kết nối tài khoản bên thứ ba (Google, Microsoft, Jira…).

## 1. Task cơ bản (G02)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Ghi nhanh task | Chỉ tiêu đề là bắt buộc; ngày lấy theo cột, thời lượng và channel lấy từ gợi ý; lưu ngay, không có nút Lưu | `prd-g02 §3.1, §4.1, §4.4` | **Hợp** với "đổ hết ý nghĩ" của Morning Rise. Mỗi ý nghĩ là một bông tuyết cần ghi cực nhanh | |
| Phím toàn cục thêm task | Ctrl+Shift+A mở ô thêm nhanh kể cả khi app chạy nền; task vào hôm nay | `prd-g02` US1.1 AC07, `flow-g02` UC-01 A7 | **Điều chỉnh**: `CONTEXT.md` §6 đã có phím tắt ghi nhanh vào **Drift**; cũ ghi vào hôm nay | |
| Tạo task từ link | Dán URL thành task | `prd-g02` US1.2 | Hợp, phụ | |
| Thuộc tính task | Thời lượng kế hoạch (preset 5 phút–1 giờ), priority 4 mức, hạn chót, notes rich text, comment, nhật ký hoạt động | `prd-g02 §5` | **Điều chỉnh**: thời lượng cần cho thanh sức chứa 6 giờ. Priority 4 mức, comment và nhật ký có thể thừa với nguyên tắc "ít lựa chọn" | |
| Subtask một cấp | Tối đa 100 subtask, có thời lượng riêng | `prd-g02` US2.2, `§5` | Hợp, phụ | |
| Hoàn thành / bỏ hoàn thành | Có Hoàn tác; bỏ hoàn thành trong ngày trả lại mọi tác dụng phụ | `QC-03` mục 4, `prd-g02` UC3 | Hợp | |
| Xoá mềm, Thùng rác 30 ngày | Mọi xoá có toast Hoàn tác; khôi phục về đúng trạng thái cũ | `prd-g02 §4.3`, `QC-03` mục 3 | **Hợp** với "không thao tác mất trắng" | |
| Nhân bản task | Tạo bản sao | `prd-g02` US4.1 | Hợp, phụ | |
| Context và channel | Context `work` / `personal` tạo sẵn; channel thuộc context; channel hệ thống "Chưa phân loại" | `prd-g02 §5`, US5.1–5.2 | **Điều chỉnh**: hạt giống cho tách **việc làm (Alpenglow) / đời sống (Gold)**. Mô hình hai tầng context + channel có thể quá nặng cho 1.0 | |
| Khung giờ riêng cho channel | Mỗi channel có ngày và giờ riêng (ví dụ `#Cá nhân` T2–CN 19:00–22:00), thay lịch chung cho task của channel đó | `QC-02` mục 5–7, `prd-g02` US5.3 | **Điều chỉnh**: gần với "đời sống nằm phía hoàng hôn" trên Sun Arc và "giữ chỗ trước" cho việc đời sống, nhưng cũ coi đó là ngoại lệ của lịch làm việc | |
| Gợi ý thời lượng và channel bằng AI | Biểu tượng ✨ cho giá trị AI gợi ý; người dùng sửa thì mất | `prd-g02 §4.2`, `prd-g10` US10.1 | Điều chỉnh | `AI` |
| Hiệu ứng pháo giấy khi xong task | Bật mặc định | `prd-g01 §5` | **Điều chỉnh**: có thể ngược "chậm có chủ đích"; nên đổi thành chuyển động tuyết nhẹ | |

## 2. Task lặp lại (G03)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Quy tắc lặp 6 kiểu | Daily, T2–T6, Weekly (mỗi N tuần), Monthly theo ngày / theo "thứ N", Yearly; khoảng 1–99 | `prd-g03 §3.1` | **Hợp**: cần cho mốc đời sống lặp hằng tuần (gym, bữa tối gia đình) mà Weekly Settle giữ chỗ trước | |
| Giờ "khoảng" | Lưu và hiện giờ dự kiến (At roughly), không tạo timebox ở 1.0 | `prd-g03 §3.1–3.2` | Hợp: đặt khối lên đúng vị trí trên Sun Arc | |
| Instance hiện trước dạng dự kiến | Sinh tới 60 ngày phía trước, hiện mờ trên board | `prd-g03 §4.2` | Hợp: Seven Hills thấy trước độ đầy của tuần sau | |
| Sửa một là một | Sửa một lần lặp chỉ đổi lần đó; muốn đổi cả chuỗi thì vào "Sửa series" (6 thao tác) | `prd-g03 §4.1`, `§3.1` | Hợp; menu 6 thao tác có thể rút gọn | |
| Ngày ngoại lệ | Xoá một lần lặp thì series không sinh lại ngày đó | `prd-g03 §4.5` | Hợp | |
| Một series, một ngày, một instance | Không tự đặt hai lần lặp cùng series vào một ngày | `QC-06`, `prd-g03 §4.3` | Hợp | |
| Quản lý mọi task lặp | Danh sách tất cả series | `prd-g03` US6.1 | Hợp, phụ | |

## 3. Board ngày, khối lượng, điều hướng (G04)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Board cột ngày cuộn ngang | Mỗi ngày một cột, header có tổng thời lượng và tiến độ | `prd-g04 §3.1` | **Xung đột / điều chỉnh**: Snow Rise thay board bằng **Sun Arc** (cung mặt trời 6:00–22:00) cho hôm nay và Seven Hills cho tuần | |
| Today view và các chế độ xem | Today, Calendar 1 / 3 ngày, Weekdays, Week, Month (phím Tab) | `prd-g04 §3.1` | Điều chỉnh: quá nhiều chế độ so với "ít lựa chọn"; Sun Arc là Today view mới | |
| Cảnh báo quá tải trên sức chứa | Tổng thời lượng vượt sức chứa thì đỏ và nói còn bao nhiêu giờ trống | `prd-g04 §4.1`, US4.2 | **Hợp về ý**, khác số: Snow Rise dùng thanh 6 giờ khi bắt việc và ngưỡng 7 giờ trên Sun Arc rồi hỏi "Việc nào có thể chờ?". Đỏ cho quá tải được phép theo `CONTEXT.md` §5 | |
| Projection giờ dự kiến | Card hiện giờ dự kiến mờ, chỉ trong app, không chặn lịch | `prd-g04 §4.2`, US4.1 | **Hợp**: chính là cách đặt khối lên Sun Arc | |
| "Dự kiến xong lúc" và giờ kết thúc ngày | Cảnh báo khi dự kiến xong muộn hơn giờ kết thúc ngày | `prd-g08` US1.5 AC03–04 | **Hợp** với "giờ kết thúc công việc hôm nay" trên widget (`CONTEXT.md` §6) | |
| Di chuyển task bằng kéo và phím | Kéo giữa ngày; D sang ngày làm việc kế tiếp; S về hôm nay; Hoãn 1 tuần | `prd-g04` US3.1–3.2 | Điều chỉnh: giữ kéo thả; bộ phím một ký tự có thể giữ cho người dùng quen phím | |
| Sắp lại theo 7 tiêu chí, tự sắp | Giờ, priority, ngắn / dài nhất, mới / cũ nhất, channel | `prd-g04` US3.3, `§5` | Điều chỉnh: có thể thừa | |
| Lọc channel, tìm kiếm (gồm Lưu trữ) | Shift+F, Ctrl+F, không phân biệt dấu | `prd-g04` UC5 | Hợp, phụ | |
| Command menu và bảng phím tắt | Ctrl+K, phím `?`; khoá phím tắt khi gõ nhanh | `prd-g04` UC6, `§4.4` | Hợp, phụ | |
| Một banner, hàng chờ theo ưu tiên | Không chồng nhiều banner | `flow/README` (IA-17) | **Hợp** với "mỗi màn hình một câu dẫn chính" | |

## 4. Lịch và timebox (G05)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Kết nối Google Calendar / Outlook | Nhiều tài khoản (tối đa 5), chọn lịch hiển thị, màu, lịch ghi timebox | `prd-g05 §3.1` | **Điều chỉnh**: sự kiện thật giúp Sun Arc và sức chứa đúng. Tài liệu cũ đặt OAuth và token ở server (`ADR-0010`); làm local cần cách khác, nghiên cứu này chưa kiểm chứng | `OAUTH` `SERVER` |
| Timebox kéo task vào lịch | Kéo, đổi giờ, kéo cạnh đổi thời lượng; một task nhiều timebox | `prd-g05` UC3 | **Hợp**: kéo khối trên Sun Arc là timebox | |
| Đồng bộ 2 chiều ra lịch ngoài | Ghi timebox thành sự kiện, nhận xoá / dời; quy tắc xung đột duy nhất; ghi tối thiểu (không ghi notes) | `prd-g05 §4.1–4.4`, UC5–UC6 | Điều chỉnh, phụ thuộc dòng trên. Cũ nhận thay đổi bằng webhook | `OAUTH` `SERVER` |
| Timebox liên kết sự kiện | Kéo cuộc họp có sẵn thành task, giờ đi theo sự kiện, không tạo sự kiện mới | `prd-g05` US3.6, `QC-05` ngoại lệ | Hợp nếu có lịch | `OAUTH` |
| Không bao giờ dời việc của người khác | Họp mới đè timebox thì chỉ cảnh báo, không tự dời | `prd-g05 §4.2` | Hợp | |
| Khối thời gian thực tế trên lịch | Vẽ bản ghi timer lên lịch | `prd-g05` UC7 | Điều chỉnh: có thể thành "dấu chân" trên Snow Path | |
| Auto-schedule, lập lịch cứng task lặp | Xếp task vào khe trống; tự timebox lần lặp | `prd-g05` UC4, UC8 (cũ để 1.1) | Điều chỉnh, để sau | |

## 5. Backlog, rollover, lưu trữ (G06) — gần nhất với Drift

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Backlog 6 bucket | Tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó, Không bao giờ; phím Z + số | `prd-g06 §5`, US1.1 | **Điều chỉnh**: Drift là **một** danh sách chờ. Bucket có thể thành thuộc tính phụ hoặc bỏ | |
| Hoãn không bắt chọn ngày | "Hôm nay chỉ chứa việc của hôm nay"; chọn một khoảng là đủ | `prd-g06 §4.1` | **Hợp** với "việc không bắt sẽ trôi vào Drift" | |
| Folder backlog | Nhóm tuỳ chọn, tối đa 50 | `prd-g06` US2.2 | Điều chỉnh: có thể thừa | |
| Rollover tự động | Task chưa xong tự sang hôm nay; job mỗi 15 phút ở server, chạy bù khi mở app; không Hoàn tác | `prd-g06 §3.1`, `§4.4` | **Điều chỉnh**: Snow Path dời việc chưa xong **có chủ đích** sang chỗ khác ("Weekly report → Monday 9:00 AM"). Rollover có thể chỉ là mặc định khi người dùng không khép ngày. Bản local phải chạy trên máy | `SERVER` (cũ) |
| Nhãn "Dời n ngày" | Card hiện số ngày bị hoãn | `QC-04` mục 4, `prd-g06 §4.3` | **Xung đột tiềm ẩn**: cũ coi là "tín hiệu, không phải hình phạt", nhưng một bộ đếm ngày bị hoãn dễ thành cảm giác tội lỗi, trái nguyên tắc "không phạt" | |
| Priority về Normal khi rollover | Việc cũ không chiếm chỗ việc mới | `prd-g06 §4.3`, `§5` | Hợp | |
| Tự lưu trữ việc bị hoãn ≥ 4 ngày | Chuyển sang Lưu trữ lý do `stale`; miễn khi đã có hoạt động | `QC-04` mục 5, `prd-g06` US4.1 | **Điều chỉnh**: gần với "Let go" của Weekly Settle, nhưng Snow Rise để người dùng tự chọn Keep / Let go thay vì hệ thống tự dọn | |
| Lưu trữ và khôi phục | Panel Lưu trữ ghi rõ lý do; khôi phục về hôm nay; "Xoá tất cả" | `prd-g06` UC4, `§4.2` | **Hợp** với "không việc nào biến mất im lặng" | |

## 6. Focus và timer (G07)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Timer trên task | Một timer toàn cục, chạy trên task cha; dừng tạo bản ghi thời gian | `prd-g07 §3.1`, `§4.1` | Điều chỉnh: cho số "giờ làm / giờ sống" thật ở Snow Path và Seven Hills. Cũ lưu timer ở server; local thì lưu trên máy | `SERVER` (cũ) |
| Nhập tay thời gian thực tế | Phím E, theo thời lượng hoặc khoảng giờ | `prd-g07` UC2, `QC-07` mục 3 | Hợp | |
| "Tính planned là actual" | Không bấm timer thì lấy thời lượng kế hoạch làm thực tế (chỉ hiển thị) | `QC-07` mục 4 | **Hợp**: đỡ bắt người dùng bấm giờ, hợp "chậm có chủ đích" | |
| Focus mode | Một task, tiêu đề lớn, subtask, notes; vào / thoát một phím | `prd-g07` UC3, `§4.4` | **Hợp** với "ít chữ, ít lựa chọn" | |
| Âm báo theo thời lượng kế hoạch | Còn 10 / 5 / 0 phút | `prd-g07` US3.2 | Hợp, phụ | |
| Nhắc timer chạy lâu, tự đóng | Nhắc sau 4 giờ, tự đóng ở 24 giờ và hỏi giờ dừng | `prd-g07` UC5 | Hợp | |
| Phím toàn cục bật / dừng timer | Ctrl+Shift+Space | `prd-g07 §3.1` (D11) | Hợp với tính năng riêng cho Windows | |
| Thu về khay khi đóng cửa sổ; menu khay có timer | Timer chạy tiếp ở khay | `prd-g07` US1.1 AC07, US1.2 AC06 | **Hợp** với icon khay (`CONTEXT.md` §6) | |
| Pomodoro, màn nghỉ | Phiên 25 / nghỉ 5 (cũ để 1.1) | `prd-g07` UC4 | Hợp, để sau | |
| Focus Bar desktop | Thanh nổi khi đang focus (cũ để 1.2) | `prd-g07` UC6 | **Hợp**: gần với **widget nổi trên desktop** của `CONTEXT.md` §6 | |

## 7. Nghi thức ngày (G08) — gần Morning Rise và Snow Path

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Daily planning 6 bước | Xem lại hôm qua → Thêm task → Kiểm tra khối lượng → Chốt → Daily plan → Chia sẻ | `prd-g08 §3.1`, UC1 | **Điều chỉnh**: khung tốt cho Morning Rise nhưng phải gọn lại theo "thở → đổ ý nghĩ → bắt việc vừa sức → Drift". Không có bước thở | |
| Xem lại hôm qua | Mỗi việc dở: giữ hôm nay, dời, vào backlog, xong; bỏ qua nếu đã shutdown hôm trước | `prd-g08` US1.2 | Hợp nếu thay "Dời n ngày" bằng cách hiện không gây tội lỗi | |
| Kiểm tra khối lượng | Giờ trống còn lại sau khi trừ họp; mẹo "ngày 9–5 chỉ đủ khoảng 5,5 giờ việc"; quá tải không chặn | `prd-g08` US1.4 | **Hợp**: rất gần thanh sức chứa 6 giờ và "đủ là đủ" | |
| Daily plan và ô "Trở ngại" | Tự sinh danh sách kế hoạch hôm nay, có ô ghi trở ngại | `prd-g08` US1.6 | Điều chỉnh: ít chữ hơn | |
| Ảnh chụp kế hoạch | Lưu kế hoạch buổi sáng để so với thực tế sau này | `prd-g08` US1.7 | **Hợp**: dữ liệu cho Seven Hills (độ đầy ngày, ngày quá tải) | |
| Daily shutdown 5 bước | Việc đã xong → Xử lý việc dở → Highlights + ghi chú riêng → Chia sẻ → Hoàn tất | `prd-g08 §3.1`, UC3 | **Điều chỉnh**: khung cho Snow Path. Thêm hình dấu chân / nhà ấm, tóm tắt giờ làm và giờ sống, nút "Let it snow" | |
| Xử lý việc dở cuối ngày | "Ngày mai" theo lịch của task, vào backlog, xong; nút "Để tự chuyển sang mai" | `prd-g08` US3.3 | **Hợp**: đúng tinh thần "dời sang lịch khác, không gạch đỏ" | |
| Ghi chú suy ngẫm riêng | Tách khỏi highlights, không bao giờ gửi đi | `prd-g08` US3.4 AC03 | Hợp | |
| Thông điệp cuối ngày | "Hôm nay vậy là đủ. Hẹn gặp lại ngày mai." | `prd-g08 §5` | **Hợp** với "đủ là đủ" và "Let it snow" | |
| Dẫn dắt, không ép buộc | Mọi bước bỏ qua được; "Bỏ qua bước này từ lần sau"; thoát giữa chừng không mất gì | `prd-g08 §4.1` | **Hợp** | |
| Nhắc một lần là đủ | Tự mở tối đa 1 lần / ngày; vắng nhiều ngày chỉ nhắc hôm nay, không bắt làm bù | `prd-g08 §4.2`, EC-27 | **Hợp** với "không phạt" | |
| Chỉ ghi khi hoàn tất | Mở xem rồi thoát không tạo task ghi chép | `prd-g08 §4.3`, EC-26 | Hợp | |
| Task ghi chép ritual | Tạo task đã xong chứa nội dung ritual, tính thời gian ritual | `prd-g08` UC4 | Điều chỉnh: có thể thành lịch sử nghi thức thay vì một task | |
| Chia sẻ kết quả ritual qua email | Gửi bản sao cho mình, email người khác (tối đa 20 / ngày) | `prd-g08` UC2 | Điều chỉnh, ưu tiên thấp | `SERVER` (gửi email) |
| Ritual chỉ vào ngày làm việc | Không nhắc, không tự mở vào ngày nghỉ của lịch chung | `QC-02` mục 8, `prd-g08 §5` | **Xung đột**: Snow Rise coi đời sống ngang công việc, nên cuối tuần vẫn có kế hoạch đời sống; ngày nghỉ hoàn toàn là Snow Day | |

## 8. Nghi thức tuần, objective, analytics (G09, cũ để 1.1) — gần Weekly Settle

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Weekly review | What got done (cột giờ theo ngày, donut theo channel) → Finished this week + rà soát objective → Chia sẻ | `prd-g09` UC1 | **Điều chỉnh**: biểu đồ cột theo ngày gần **Seven Hills**; cần thêm vạch giờ sống và Snow Day | |
| Weekly planning | Objective tuần → xếp việc từ backlog "Tuần tới" vào ngày → kế hoạch tuần | `prd-g09` UC2 | Điều chỉnh: Weekly Settle giữ chỗ **mốc đời sống trước**, rồi mới tới việc làm | |
| Gộp review vào planning | Một luồng, một bước chia sẻ | `prd-g09` US2.4 | **Hợp**: Weekly Settle là một nghi thức gộp | |
| Objective tuần | Tối đa 20 / tuần, gắn task, tiến độ theo giờ và x/y task; đạt / chuyển tuần / chưa đạt | `prd-g09` UC3–UC4 | Điều chỉnh: "Chưa đạt" tự gán có thể trái "không phạt"; có thể thay bằng câu suy ngẫm | |
| Analytics tuần | Tổng tuần, giờ theo ngày, phân bổ channel, tỉ lệ hoàn thành, lệch planned / actual, số ngày vượt ngưỡng, **chuỗi ngày làm Daily planning**; lọc personal / work; xuất CSV | `prd-g09` US5.1 | **Điều chỉnh / xung đột**: lọc work / personal và số ngày vượt ngưỡng hợp với đo cân bằng; **chuỗi ngày** trái "không có streak bị gãy" | |
| Số liệu trung thực | Ít dữ liệu thì nói rõ, không ngoại suy | `prd-g09 §4.3` | Hợp | |
| Không bắt làm bù ritual tuần | Bỏ lỡ thì chỉ nhắc tuần hiện tại | `prd-g09 §4.4` | Hợp | |
| Recap tuần qua email | Gửi Thứ Bảy 04:00 | `prd-g09` UC6 | Điều chỉnh, ưu tiên thấp | `SERVER` (gửi email) |
| Chấm cân bằng 1–5, "Điều gì cho bạn năng lượng?" | — | Không có trong tài liệu cũ | Tính năng mới của Snow Rise (`CONTEXT.md` §4.4) | |

## 9. Cài đặt, onboarding, nền tảng Windows (G01, phần không cần tài khoản)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Onboarding 5 bước | Ngôn ngữ + timezone → kết nối lịch → công cụ đang dùng → lịch làm việc + giờ plan → 3 task đầu tiên; rồi Daily planning có hướng dẫn | `prd-g01` US2.1–2.2 | **Điều chỉnh**: giữ "thấy giá trị trước, hỏi sau" (`prd-g01 §4.1`); thay lịch làm việc bằng giờ thức / giờ làm / mốc đời sống; bỏ bước công cụ | |
| Lịch làm việc chung | Chọn ngày làm việc và giờ làm từng ngày | `QC-02` mục 1–4, `prd-g01` US4.4 | **Điều chỉnh**: cần thiết cho giờ kết thúc công việc và ngưỡng quá tải, nhưng không được biến ngày nghỉ thành ngày "không có gì" | |
| Mốc đầu ngày, timezone, ngày đầu tuần | Mặc định 04:00, Thứ Hai | `prd-g01 §5`, US4.2 | Hợp (xem quy tắc ở cuối file) | |
| Giao diện sáng / tối / theo hệ thống | Phím Shift+L | `prd-g01 §5` | Hợp | |
| Lưu ngay, áp dụng ngay | Không cần khởi động lại | `prd-g01 §4.3` | Hợp | |
| Tooltip theo ngữ cảnh hiện một lần | — | `prd-g01` US2.3 | Hợp | |
| Xuất dữ liệu JSON / CSV | Cũ gửi link qua email trong 24 giờ | `prd-g01` US5.4 | **Hợp về ý** (người dùng giữ dữ liệu của mình); bản local có thể xuất file trực tiếp | `SERVER` (cách cũ) |

## 10. Thông báo (G12, phần 1.0 cũ)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Thông báo Windows | Nhắc ritual, nhắc timer chạy lâu, kể cả khi app ở khay | `prd-g12 §3.1` (D12), `prd-g07` UC5 | Hợp | |
| Trung tâm thông báo trong app | Toast lúc cửa sổ ẩn đi vào trung tâm thông báo | `prd-g12` US6.2, `flow/README` (F6) | Hợp, phụ | |
| Cài đặt thông báo theo sự kiện × kênh | Tắt được từng loại | `prd-g12` US6.1 | Hợp; kênh email cần server | `SERVER` (kênh email) |
| Ít mà đủ | Gộp thông báo trùng | `prd-g12 §4.4` | Hợp | |

## 11. Trợ lý AI (G10) — toàn bộ nhóm gắn AI

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| AI qua Claude Code CLI + MCP local | App không gọi LLM; dùng Claude Code người dùng tự cài và đăng nhập; app mở MCP server local | `ADR-0004`, `QC-12` | **Điều chỉnh**: chạy local, không cần server của app, nên không trái quyết định local. Có rủi ro điều khoản Anthropic mà PO cũ đã chấp nhận (`ADR-0004`, `ADR-0009`) | `AI` |
| Planning Agent "Plan my day" | AI lập kế hoạch ngày, áp dụng ngay, có "Hoàn tác kế hoạch AI" | `prd-g10` UC1 | **Xung đột tiềm ẩn**: Morning Rise là nghi thức **tự tay, chậm lại**; để AI lập kế hoạch thay làm mất phần cốt lõi | `AI` |
| Chat trợ lý | Hỏi đáp, ra lệnh tạo / sửa / dời task | `prd-g10` UC2 | Điều chỉnh | `AI` |
| Highlights AI cuối ngày | Nháp highlights tự soạn, người dùng duyệt | `prd-g10` UC3 | Điều chỉnh | `AI` |
| Rào chắn AI | Mặc định tắt, cần đồng ý; mọi thay đổi có chip "AI", nhật ký, Hoàn tác; AI lỗi thì về luồng thủ công | `QC-12` mục 2–8, `prd-g10 §4` | Hợp nếu làm AI | `AI` |
| Gợi ý thời lượng và channel | Xem nhóm 1 | `prd-g10` UC10 | Điều chỉnh | `AI` |

## 12. Tích hợp công cụ (G11, cũ để 1.1+)

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Gmail, Jira, Notion thành task | Panel item, kéo thành task, "một item, một task", đồng bộ hoàn thành 2 chiều | `prd-g11 §3.1`, `§4` | **Điều chỉnh, ưu tiên thấp**: tăng lượng việc đổ vào, ngược "đủ là đủ"; thuộc phần sẵn sàng cloud | `OAUTH` `SERVER` |
| Slack / Teams | Chia sẻ ritual, tự bật DND khi focus (cũ để 1.2) | `prd-g11` UC5 | Điều chỉnh, để sau | `OAUTH` `SERVER` |

## 13. Tài khoản, workspace, thanh toán (G01, G12) — gắn server

| Tính năng | Mô tả một dòng | Nguồn | Đối chiếu | Cờ |
|---|---|---|---|---|
| Đăng ký, đăng nhập, quên mật khẩu, phiên | Email + mã 6 số, Google, Microsoft; khoá tạm khi sai nhiều lần | `prd-g01` UC1, UC3, `§5` | Không thuộc 1.0 local; giữ làm tham khảo cho bản cloud | `TÀI KHOẢN` `SERVER` |
| Hồ sơ, đổi email / mật khẩu, đăng xuất mọi phiên, xoá tài khoản, rút đồng ý | — | `prd-g01` UC5 | Như trên | `TÀI KHOẢN` `SERVER` |
| Đồng bộ nhiều thiết bị, offline | Hàng đợi lệnh kèm `baseVersion`; từ chối `VERSION_CONFLICT`; "Chờ đồng bộ" | `QC-08`, `ADR-0006`, `ADR-0010` | Không cần ở 1.0; **đáng tham khảo cho kiến trúc sẵn sàng cloud** | `SERVER` `TÀI KHOẢN` |
| Workspace cá nhân | Mỗi tài khoản một workspace | `prd-g12 §3.1` | Không cần ở 1.0 | `TÀI KHOẢN` |
| Trial 14 ngày, gói cá nhân, Billing, hoá đơn điện tử | Cũ để 1.1 | `prd-g12` UC1–UC2, `ADR-0002` | Ngoài 1.0 | `THANH TOÁN` `SERVER` |
| Chế độ chỉ đọc khi hết gói | "Không giữ dữ liệu làm con tin": đóng băng toàn bộ, vẫn xem và xuất được | `QC-09`, `prd-g12 §4.1` | Ngoài 1.0; nguyên tắc "không giữ dữ liệu làm con tin" đáng giữ khi có gói | `THANH TOÁN` |
| Quyền theo gói | Hạn mức đọc từ bảng cấu hình, không viết cứng | `QC-10` | Ngoài 1.0 | `THANH TOÁN` |
| Thành viên, ghế, Privacy, giao / follow task | Cũ để 1.2+ | `02-tinh-nang-ban-sau`, `prd-g12` UC3–UC5 | Ngoài tầm nhìn hiện tại (app cá nhân) | `TÀI KHOẢN` `SERVER` `THANH TOÁN` |

## Tổng hợp tính năng gắn server, tài khoản, thanh toán, AI

- **Bỏ khỏi 1.0 vì cần tài khoản hoặc thanh toán:** toàn bộ nhóm 13 (đăng ký / đăng nhập, workspace, đồng bộ nhiều thiết bị, trial, Billing, chế độ chỉ đọc, quyền theo gói, thành viên).
- **Tài liệu cũ đặt ở server, bản local cần cách khác:**
  - rollover tự động (job 15 phút);
  - timer lưu theo giờ bắt đầu;
  - xuất dữ liệu qua email.
  
  Logic của ba việc này không cần server: tài liệu cũ đã có đường "đảm bảo rollover" chạy bù khi mở app (`prd-g06 §3.1`, `flow-g06` UC-07).
- **Cần gửi email (cần server):** chia sẻ ritual qua email, recap tuần, kênh thông báo email, link huỷ đăng ký.
- **Cần OAuth bên thứ ba:** lịch Google / Outlook (nhóm 4), Gmail / Jira / Notion / Slack / Teams (nhóm 12). Tài liệu cũ giữ token ở server và nhận webhook; chưa kiểm chứng phương án làm local.
- **Gắn AI:** toàn bộ nhóm 11 và gợi ý ✨ ở nhóm 1. Cách cũ (Claude Code CLI + MCP local) không cần server của app.

## Điểm xung đột rõ nhất với tầm nhìn mới

1. **Mô hình lấy công việc làm trung tâm.** Lịch làm việc T2–T6, ritual không chạy vào ngày nghỉ, sức chứa tính từ giờ làm (`QC-02`). Snow Rise cần mốc đời sống được giữ chỗ trước và có Snow Day.
2. **Bộ đếm "Dời n ngày" và tự lưu trữ.** Cách này được thiết kế như tín hiệu (`prd-g06 §4.3`), nhưng dễ thành cảm giác nợ nần. Snow Rise để người dùng chủ động dời ở Snow Path và chọn Keep / Let go ở Weekly Settle.
3. **Streak.** Analytics có "chuỗi ngày làm Daily planning" (`prd-g09` US5.1), trái nguyên tắc không có streak bị gãy.
4. **Planning Agent lập kế hoạch thay người dùng** (`prd-g10` UC1), trái "nghi thức chậm lại chính là sản phẩm".
5. **Số lượng tuỳ chọn và phím tắt** sao theo Sunsama: 6 chế độ xem, 7 tiêu chí sắp, 6 bucket, priority 4 mức. Cách này trái "ít lựa chọn trên mỗi màn hình".
6. **Con số sức chứa khác nhau.** Cũ dùng ngưỡng 8 giờ và mẹo 5,5 giờ (`prd-g01 §5`, `prd-g08` US1.4); mới dùng thanh 6 giờ và ngưỡng 7 giờ trên Sun Arc.

## Quy tắc nghiệp vụ cũ đáng cân nhắc

| Quy tắc | Nội dung cũ | Nguồn | Ghi chú cho Snow Rise |
|---|---|---|---|
| Ngày làm việc | Ngày D chạy từ mốc đầu ngày của D tới mốc đầu ngày D+1 theo timezone người dùng; hàm chung `workday(t)` = ngày lịch của (t − mốc đầu ngày); không nhóm nào dùng nửa đêm | `QC-01` mục 1–2, `ADR-0001`, `GLOSSARY` | Người thức khuya tới 2 giờ sáng vẫn ở "hôm nay". Cần đối chiếu với Sun Arc 6:00–22:00. Có bảng ca kiểm thử chuẩn trong `QC-01` |
| Mốc đầu ngày | Mặc định 04:00, chỉnh 00:00–06:00; đổi mốc hoặc timezone có hiệu lực từ ngày làm việc kế tiếp | `QC-01` mục 1, 3 | Morning Rise có thể mở sau mốc này |
| Đổi timezone | Task giữ ngày dự định; timebox giữ thời điểm tuyệt đối; lệch thì không tự sửa | `QC-01` mục 4, `ADR-0001` | |
| Ngày làm việc kế tiếp | Ngày đầu tiên sau D có trong lịch (của task nếu có khung channel) | `QC-02` mục 2, 6 | Cần định nghĩa lại khi việc đời sống có lịch riêng (cuối tuần) |
| Sức chứa và quá tải | Sức chứa = giờ trống trong hợp của lịch chung và mọi khung channel trong ngày, đã trừ sự kiện bận; quá tải khi tổng planned việc chưa xong > sức chứa; quá tải không chặn | `QC-02` mục 7, `prd-g08` US1.4 | Snow Rise dùng số cố định (6 giờ, 7 giờ); cần quyết định dùng số cố định hay tính từ lịch |
| Năm trạng thái task | Kế hoạch, Backlog, Hoàn thành, Lưu trữ (lý do `stale` / `skipped`), Đã xoá; "đã dời" là thuộc tính suy ra, không phải trạng thái | `QC-03` mục 1–2 | Drift ≈ Backlog; "Let go" ≈ Lưu trữ |
| Khôi phục đúng trạng thái | Khôi phục từ Thùng rác trả về trạng thái trước khi xoá; ngày đã qua thì về hôm nay | `QC-03` mục 3 | |
| Số ngày bị hoãn | Đếm ngày trong lịch từ lần đặt ngày có chủ đích gần nhất; đẩy thụ động không reset, đặt có chủ đích thì reset; ≥ 4 thì tự lưu trữ | `QC-04` | Phân biệt "dời thụ động" và "dời có chủ đích" đáng giữ nội bộ dù không hiện số |
| Bảng đổi ngày task | Mỗi đường đổi ngày (kéo, phím, shutdown, rollover, backlog, hoàn thành, xoá) quy định rõ số phận timebox, sự kiện ngoài, timer, số ngày bị hoãn | `QC-05` | Cách lập bảng một nguồn cho mọi đường đổi ngày đáng tái dùng |
| Chặn ngày quá khứ | Không đặt task chưa xong vào ngày đã qua; hoàn thành task tương lai thì về hôm nay (trừ lần lặp) | `QC-05` | |
| Rollover | Idempotent theo người dùng + ngày; nhiều ngày lỡ gộp một lần; chờ shutdown dở tối đa 2 giờ sau mốc; rollover và tự lưu trữ không có Hoàn tác, chỉ ghi nhật ký; task rollover đặt đầu danh sách, sau lần lặp của hôm nay | `prd-g06 §4.4`, `§5`, `QC-05` | Bản local chạy khi mở app hoặc qua mốc đầu ngày |
| Ân hạn nghi thức qua mốc đầu ngày | Shutdown mở trước mốc được hoàn tất cho ngày cũ trong 2 giờ | `prd-g08` US3.6 | Hợp cho Snow Path làm muộn |
| Lần lặp trùng series | Đường tự động đưa lần lặp vào ngày đã có lần lặp cùng series thì lưu trữ `skipped`; đường thủ công cho đặt kèm cảnh báo; ngoại lệ lần lặp đã sửa riêng | `QC-06` | |
| Bản ghi thời gian | Nguồn `timer` / `manual` / `auto_closed` / `ritual`; thuộc ngày của giờ bắt đầu, không chia khi vắt qua mốc; planned-as-actual chỉ là giá trị hiển thị | `QC-07` | Cần cho giờ làm / giờ sống thật |
| Nhắc nghi thức | Tự mở tối đa 1 lần / ngày; vắng nhiều ngày chỉ nhắc hôm nay; không nhắc sau giờ shutdown hoặc khi đã shutdown | `prd-g08 §4.2`, EC-27 | Cần bỏ điều kiện "chỉ ngày làm việc" |
| Hoàn tác và thông báo | Mọi thao tác người dùng có toast Hoàn tác; kéo trong cùng danh sách dùng Ctrl+Z; hai thông báo gộp một toast; chữ không chứa ký hiệu, icon đặt cạnh | `QC-13` | |
| Phần của bản sau ẩn hẳn | Không hiện mờ tính năng chưa có | `QC-13` mục 6 | Hợp "ít lựa chọn" |
| Giới hạn là cấu hình | Mọi con số (ngưỡng, giới hạn) đặt trong cấu hình, không viết cứng | `prd-g04 §5`, `prd-g06 §5`, `QC-10` | |
| Local-first, đồng bộ theo hàng đợi lệnh | Giao diện đọc / ghi SQLite mã hoá trên máy; lệnh nghiệp vụ kèm `baseVersion`; logic ngày làm việc nằm ở package dùng chung | `ADR-0010`, `ADR-0006`, `QC-08` | Tham khảo trực tiếp cho "kiến trúc sẵn sàng cloud" |
