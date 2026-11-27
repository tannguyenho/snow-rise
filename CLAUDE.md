# CLAUDE.md

Wakeup: app lập kế hoạch ngày, bản 1.0 là app Windows viết bằng Tauri + React + TypeScript, backend TypeScript trên Linux (ADR-0010). Tài liệu và trao đổi bằng tiếng Việt. Thuật ngữ ở `GLOSSARY.md`, danh mục PRD / SRS theo nhóm ở `docs/00-danh-muc-nhom-tinh-nang.md`.

`README.md` viết cho người đọc. Chỉ dẫn cho agent nằm ở file này và các tài liệu file này trỏ tới.

## Cách làm việc

Bốn nguyên tắc dưới đây nghiêng về cẩn trọng hơn tốc độ. Việc vặt (sửa typo, đổi một dòng) thì tự phán đoán.

### 1. Nghĩ trước khi code

- Nêu giả định thành lời trước khi làm.
- Yêu cầu có nhiều cách hiểu thì trình bày các cách hiểu để user chọn.
- Thấy cách đơn giản hơn thì nói ra; phản biện khi có lý do.
- Gặp chỗ mơ hồ thì dừng, gọi tên chỗ mơ hồ và hỏi.

### 2. Đơn giản trước

Viết lượng code tối thiểu giải quyết đúng yêu cầu: chỉ tính năng được yêu cầu, abstraction chỉ khi đã có hai chỗ dùng, cấu hình chỉ khi được yêu cầu, xử lý lỗi chỉ cho tình huống xảy ra được.

Phép thử: một senior engineer có bảo chỗ này rườm rà không? Có thì viết lại cho ngắn.

### 3. Sửa surgical

Mỗi dòng trong diff truy được về yêu cầu của user.

- Giữ nguyên code, comment và format lân cận; viết theo style sẵn có của file.
- Dọn import, biến, hàm mà chính thay đổi của mình làm thừa.
- Dead code có từ trước thì báo cho user và để nguyên.

### 4. Làm theo mục tiêu kiểm chứng được

Đổi việc thành mục tiêu kiểm chứng được, rồi lặp tới khi đạt:

- "Thêm validation" → viết test cho input sai, rồi làm test pass.
- "Sửa bug" → viết test tái hiện bug, rồi làm test pass.
- "Refactor X" → test pass cả trước lẫn sau.

Việc nhiều bước thì nêu kế hoạch ngắn trước khi làm, mỗi bước kèm cách kiểm: `1. [Bước] → kiểm: [cách kiểm]`.

Xong khi: mọi bước trong kế hoạch đã qua bước kiểm của nó, và kết quả kiểm được báo lại cho user.

## Changelog

Mọi thay đổi đáng kể đều có một dòng trong `CHANGELOG.md`, ghi trên cùng nhánh và đẩy lên **trước khi merge** vào `main`:

1. Thêm dòng dưới `## [Chưa phát hành]`, ở mục ngày hôm nay (`### dd/mm/yyyy`; chưa có thì tạo, ngày mới nhất trên cùng), đúng nhóm **Thêm / Đổi / Sửa / Bỏ**.
2. Dòng ghi: phạm vi (G0x, `ds`, `server`, `tools`…), thay đổi bằng lời người đọc hiểu được (mã mới, quyết định PO), rồi link PR và issue liên quan. Tạo PR trước rồi điền số PR vào dòng.
3. Một PR có nhiều commit thì gộp thành một đến ba dòng theo ý chính, không chép từng commit.

Xong khi: diff của PR có `CHANGELOG.md`, và mỗi dòng mới trỏ tới PR đó.

## Subframe

Quy tắc cho agent khi làm việc với Subframe nằm ở doc **Agent Rule** (doc được ghim) của project Subframe Wakeup. Quy tắc mới cho Subframe thì ghi vào đó.

### Bản đồ màn hình

`docs/design-brief/02-ban-do-subframe-code.md` nối mỗi page Subframe với route, file code và trạng thái làm. Cập nhật bảng ngay trong cùng lượt (và cùng PR, nếu có) mỗi khi:

- page Subframe được thêm, đổi tên, xoá hoặc chuyển canvas;
- route hoặc file màn hình trong `apps/desktop/src` được thêm, đổi tên, xoá;
- một trạng thái trong code chuyển Chưa làm → Một phần → Đã làm, hoặc ngược lại.

Xong khi: mọi page trong `list_pages` có đúng một dòng, không còn dòng của page đã xoá, và cột Route / file trỏ tới file đang tồn tại.

## Agent skills

### Issue tracker

Issue nằm trên GitHub Issues của `tannguyenho/wakeup`, thao tác qua `gh`. Xem `docs/agents/issue-tracker.md`.

### Triage labels

Dùng năm label chuẩn: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. Xem `docs/agents/triage-labels.md`.

### Domain docs

Single-context: một `GLOSSARY.md` và `docs/adr/` ở gốc repo. Xem `docs/agents/domain.md`.
