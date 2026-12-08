# Quy trình một nhóm tính năng

Mỗi nhóm tính năng (PRD mục 4) đi qua hai issue của bản đồ #1: issue `wayfinder:grilling` để chốt flow, rồi issue `wayfinder:task` để viết `features/<nhóm>.md` và `tests/<nhóm>.md`. Các thao tác `gh` (claim, sub-issue, chặn, resolve) xem ở [`issue-tracker.md`](issue-tracker.md). Ví dụ đầy đủ: grilling #16 (PR #52), rồi task #51 (PR #53).

## Issue grilling

Chạy skill `grill-with-docs` trên nhánh `grill/flow-<nhóm>`.

1. **Ghi ngay khi một ý vừa chốt:**
   - thuật ngữ vào `context/GLOSSARY.md`. Thuật ngữ hay quy tắc bị bỏ thì chuyển vào mục **Đã bỏ** của glossary, để `check-docs.py` bắt chỗ còn sót;
   - hành vi đã viết ở tài liệu mà bị đổi hay bỏ thì thêm cách viết cũ vào [`cum-da-bo.md`](cum-da-bo.md), một mẫu cho mỗi cách viết (vd. "tab Agent ẩn", "mở Thùng rác"). Chạy `check-docs.py` để thử mẫu: chỗ nó báo là danh sách cần quét;
   - quyết định khó đảo ngược thì viết thành ADR mới;
   - ADR cũ bị thay một phần thì nối dòng `Ghi chú dd/mm/yyyy: …` vào cuối, kèm link tới ADR mới.
2. **Hết biên của cây quyết định:** sửa PRD (mục của nhóm, kiến trúc thông tin, danh mục màn hình), SRS (dữ liệu, yêu cầu chung bị đụng tới) và CHANGELOG. Commit, push, mở PR vào `main`.
3. **Tạo ticket viết tài liệu** (`wayfinder:task`):
   - tiêu đề `Viết features/<nhóm>.md và tests/<nhóm>.md`;
   - thân ticket gồm nguồn (comment kết quả, ADR mới) và những thay đổi `check-docs.py` không bắt được (con số, luật mới không có cách viết cũ để dò);
   - thân ticket có mục **checklist bắt buộc**: mỗi quyết định đã chốt trong phiên là một ô `- [ ]`, gom theo chủ đề, ghi đủ số liệu (phím, kích thước, vị trí) để dò được mà không cần mở lại phiên. Ví dụ: #68;
   - gắn ticket làm sub-issue của #1, chặn bởi issue grilling.
4. **Comment "Kết quả"** lên issue grilling:
   - mỗi chủ đề một mục, mục nào có ADR thì ghi mã ADR;
   - giữ một hành vi đã có thì trích mã FR của nó (vd. "như FR-VIEC-53"); không tìm ra FR thì ghi "chưa có FR". Ở #17, câu "có toast Hoàn tác như cũ" trái với FR-VIEC-53 ngay lúc viết;
   - mục cuối là "Điểm suy ra (#<ticket> duyệt)";
   - xong thì đóng issue và nối con trỏ vào mục "Các quyết định đã chốt" của #1.

**Xong khi:** PR grilling đã mở, ticket viết tài liệu đã tồn tại và bị chặn đúng, issue grilling đã đóng, và #1 đã có con trỏ tới kết quả.

## Issue viết tài liệu

1. **Bắt đầu một phiên mới** (`/clear`), không viết tiếp trong phiên grilling. Phiên viết đọc lại comment "Kết quả" và các ADR từ đầu file, kể cả các dòng ghi chú ở cuối. Ở #51, một ghi chú ADR viết trước lần compact đã bị quên, và features viết ngược lại nó.
2. **Tạo nhánh** `task/<nhóm>-docs`. Nếu PR grilling chưa merge thì tách nhánh từ nhánh grilling, nhưng vẫn mở PR vào `main`: PR có base là nhánh grilling sẽ bị GitHub đóng khi nhánh đó bị xoá lúc merge (đã xảy ra ở #53, #60).
3. **Viết hai file:**
   - `features/<nhóm>.md` theo [`features/khuon.md`](../product/features/khuon.md);
   - `tests/<nhóm>.md` theo [`tests/khuon.md`](../product/tests/khuon.md).
   - Chỗ nào nguồn không nói tới thì ghi vào mục 7 "Điểm suy ra", không tự quyết.
   - Viết theo một câu nguồn mà ra kết quả hỏng hay mâu thuẫn thì hỏi người dùng trước khi viết. Chưa hỏi được thì FR ghi theo câu nguồn, đề xuất khác ghi ở đầu mục 7, nhóm "Khác câu nguồn, cần quyết". Điểm suy ra chỉ lấp chỗ nguồn không nói tới ([`review-tai-lieu.md`](review-tai-lieu.md) mục Đối chiếu nguồn).
4. **Quét các file đã viết** theo quyết định mới:
   - chạy `check-docs.py`: mỗi lỗi `cum-da-bo` là một chỗ còn cách viết cũ; sửa theo cách viết mới, hoặc đánh "(bỏ)" FR, test, bước test chỉ còn mô tả hành vi đã bỏ;
   - sửa FR, test và bảng truy vết theo các thay đổi ticket liệt kê;
   - thay "chờ #<grilling>" ở `tests/xuyen-nhom.md` bằng mã FR thật;
   - thêm file mới vào bảng của `docs/CLAUDE.md`.
5. **Dò checklist của ticket:** với mỗi ô, tìm FR trong file vừa viết hay file đã quét, ghi mã FR cạnh ô rồi tick trên ticket. Ô chưa có FR thì sửa file cho có, không tick suông.
6. **Chạy `python scripts/check-docs.py --gh`** cho tới khi báo "ổn".
7. **Cho subagent review độc lập** theo [`review-tai-lieu.md`](review-tai-lieu.md):
   - subagent chỉ đọc, không sửa;
   - đưa subagent nguồn (comment kết quả, ADR), không đưa kết luận của mình.
   - Xử lý phát hiện theo mục "Nhận phát hiện review" trong file đó.
8. **Mở PR** vào `main`, thân PR có `Closes #<ticket>`, comment link PR lên ticket. Comment liệt kê đủ mọi điểm suy ra, mỗi điểm một dòng kèm FR, để người dùng duyệt một lượt. Ticket để mở và PR chưa merge tới khi người dùng duyệt xong các điểm suy ra.
9. **Khi người dùng duyệt:**
   - điểm người dùng đổi thì sửa FR, test theo quyết định, và ghi "Người dùng chốt ở #<ticket>" ở điểm đó;
   - dòng trạng thái của hai file thành `điểm suy ra đã duyệt (#<ticket>)`; câu đầu mục 7 thành "Mọi điểm đã duyệt <dd/mm/yyyy> ở #<ticket>; điểm … đổi theo quyết định của người dùng";
   - file khác có mục "chờ duyệt ở #<ticket>" thì đổi thành "đã duyệt ở #<ticket>"; sửa câu về điểm suy ra ở CHANGELOG;
   - chạy `check-docs.py --gh`, commit, push lên nhánh của PR, comment lên ticket. Merge khi người dùng bảo. Ví dụ: #76, #79.

**Xong khi:** mọi ô checklist của ticket đã tick kèm mã FR, `check-docs.py --gh` báo "ổn", mọi phát hiện review đã được xếp loại, PR đã mở, và mọi điểm suy ra được liệt kê trong comment trên ticket. Bước 9 chạy sau, khi người dùng trả lời.
