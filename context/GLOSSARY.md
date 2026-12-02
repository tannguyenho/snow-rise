# Snow Rise — lập kế hoạch ngày

## Thời gian

**Ngày làm việc**:
Khoảng thời gian từ mốc đầu ngày của một ngày tới mốc đầu ngày hôm sau, theo timezone của người dùng. Mọi khái niệm "hôm nay", "ngày mai", "ngày của task" đều chỉ ngày làm việc, không chỉ ngày lịch.
_Avoid_: ngày lịch, ngày dương lịch (khi nói về task)

**Mốc đầu ngày**:
Giờ mà một ngày làm việc bắt đầu; mặc định 04:00, người dùng chỉnh trong khoảng 00:00–06:00. Thay đổi có hiệu lực từ ngày làm việc kế tiếp.
_Avoid_: day_start_time (trong văn bản nghiệp vụ), nửa đêm

**Lịch làm việc**:
Các ngày làm việc trong tuần và giờ làm của từng ngày do người dùng chọn; mặc định Thứ Hai–Thứ Sáu. "Ngày làm việc kế tiếp" bỏ qua các ngày không nằm trong lịch làm việc.
_Avoid_: work schedule, giờ hành chính

**Bản ghi thời gian**:
Một khoảng thời gian thực tế người dùng đã làm cho một task, từ chế độ tập trung hoặc nhập tay. Thuộc về ngày làm việc của thời điểm bắt đầu.
_Avoid_: TimeEntry (trong văn bản nghiệp vụ), log giờ

**Thời lượng dự kiến**:
Số giờ người dùng định dành cho một task khi lập kế hoạch.
_Avoid_: estimate, planned time (trong văn bản nghiệp vụ)

**Thời gian thực tế**:
Tổng các bản ghi thời gian của một task. Task chưa có bản ghi nào thì số liệu tổng kết lấy thời lượng dự kiến thay vào (chốt 02/12/2026).
_Avoid_: actual time (trong văn bản nghiệp vụ), thời gian hoàn thành

**Chế độ tập trung**:
Màn làm một task duy nhất; bật nó là chạy timer cho task đó, dừng thì tạo một bản ghi thời gian. Mỗi lúc chỉ một timer chạy.
_Avoid_: focus mode (trong văn bản nghiệp vụ), Pomodoro

## Nhịp

**Nhịp**:
Một khoảnh khắc có dẫn dắt để người dùng chậm lại, lập kế hoạch hoặc khép lại ngày hay tuần, ví dụ Morning Rise, Snow Path, Weekly Settle. Tên hiển thị trên giao diện chốt khi viết UX writing (chốt 02/12/2026).
_Avoid_: nghi thức, ritual

## Task

**Task**:
Một việc người dùng cần làm, nằm ở đúng một trong năm trạng thái: Kế hoạch, Backlog, Hoàn thành, Lưu trữ, Đã xoá.
_Avoid_: việc, item (item dùng cho dữ liệu nguồn tích hợp)

**Priority**:
Mức ưu tiên của task: Gấp, Cao, Trung bình hoặc Thấp. Task có thể chưa có mức nào; task mới tạo chưa có mức (chốt 21/11/2026). Thuật ngữ "Priority" giữ tiếng Anh; tên bốn mức dùng tiếng Việt trên giao diện, trong code là `urgent`, `high`, `normal`, `low`, chưa có mức là `none` (tên mức tiếng Việt chốt 20/11/2026, thay quyết định O-16 ngày 10/11/2026; `high` thay `priority` chốt 21/11/2026).
Nhãn của trường này trên giao diện là "Ưu tiên" (chip chưa chọn, tiêu đề menu), mã vẫn là `priority` (chốt 23/11/2026, theo design Subframe).
_Avoid_: độ ưu tiên; Urgent / Priority / Normal / Low, Khẩn cấp / Bình thường (tên mức trên giao diện)

**Channel**:
Một mảng trong đời người dùng mà task thuộc về, ví dụ "Công ty A", "Dự án cá nhân", "Gia đình". Danh sách phẳng, không có tầng trên; mỗi task thuộc đúng một channel. App tạo sẵn "Công việc" và "Cá nhân" (chốt 02/12/2026).
_Avoid_: context, folder, dự án

**Việc làm / Việc đời sống**:
Hai loại của channel. Loại quyết định màu của task (việc làm là Alpenglow, việc đời sống là Gold) và phía nào của cân bằng work/life mà task được tính vào.
_Avoid_: work / personal, công việc / cá nhân (khi nói về loại; đó là tên hai channel mặc định)

**Mục tiêu**:
Điều người dùng muốn đạt được, gom các task phục vụ nó; có thể kéo dài nhiều tuần. Một task gắn với không hoặc một mục tiêu, và người dùng luôn xem được danh sách task của một mục tiêu. Có ba trạng thái: Mới tạo, Đang thực hiện, Hoàn thành; không có trạng thái "Chưa đạt" (chốt 02/12/2026).
_Avoid_: objective, goal, mục tiêu tuần

**Hạn chót**:
Thời điểm (ngày và giờ) mà task cần xong. Khác ngày dự định: ngày dự định là ngày định làm, hạn chót là lúc phải xong.
_Avoid_: due date, deadline (trong văn bản nghiệp vụ)

**Nhật ký hoạt động**:
Danh sách các thay đổi của một task mà người dùng đọc được, ví dụ "Dời sang Thứ Hai", "Đổi thời lượng 1 giờ → 2 giờ". Chỉ thêm, không sửa, và không dùng cho đồng bộ.
_Avoid_: lịch sử thay đổi, audit log, event log

**Ngày dự định**:
Ngày làm việc mà task đang được xếp vào. Không tự đổi khi người dùng đổi timezone.
_Avoid_: ngày bắt đầu, due date

**Drift**:
Danh sách chờ duy nhất cho những task chưa xếp vào ngày nào: việc người dùng không "bắt" hôm nay, việc ghi nhanh, và việc chưa xong bị hoãn liên tục 4 ngày tự trôi vào (cách đếm do #7 chốt). Không có nhãn đếm ngày bị hoãn. Trên giao diện gọi là "Lưu trữ" (chốt 02/12/2026).
_Avoid_: backlog, inbox, someday

**Lưu trữ**:
(Nghĩa cũ, #7 sẽ viết lại hoặc gỡ.) Trạng thái của task đã rời board ngày nhưng chưa bị xoá; luôn kèm lý do: bị hoãn quá lâu (stale) hoặc bị bỏ qua (instance lặp). Từ 02/12/2026, "Lưu trữ" là tên hiển thị của Drift trên giao diện.
_Avoid_: Archive (trong văn bản nghiệp vụ), bị bỏ qua (như một trạng thái riêng)

**Rollover**:
Việc hệ thống tự chuyển task chưa xong của ngày làm việc đã qua sang ngày làm việc hiện tại.
_Avoid_: chuyển ngày tự động, carry-over

**Số ngày bị hoãn**:
Số ngày làm việc tính từ ngày dự định đầu tiên của task tới hôm nay, khi task liên tục bị đẩy sang ngày sau mà không được lên lịch lại có chủ đích. Chỉ dùng nội bộ để task tự trôi vào Drift; không hiện thành nhãn "Dời n ngày" (chốt 02/12/2026).
_Avoid_: rolloverCount, số lần rollover

**Series**:
Quy tắc lặp của một task lặp lại, sinh ra các instance theo lịch.
_Avoid_: task gốc, mẫu lặp

**Instance**:
Một task cụ thể do series sinh ra cho một ngày làm việc. Ngày mà quy tắc lặp sinh ra nó gọi là **ngày gốc**; ngày gốc không đổi khi instance bị dời. Trên giao diện tiếng Việt gọi là **lần** ("lần kế tiếp", "Mở lần cuối", "Cập nhật mọi lần chưa xong theo task này"); "series" giữ nguyên trên giao diện (chốt 10/11/2026, O-17 brief G03).
_Avoid_: bản sao, occurrence, "instance" (trên giao diện)

**Ngày ngoại lệ**:
Ngày gốc mà người dùng đã bỏ khỏi series (bằng cách xoá instance của ngày đó); series không bao giờ sinh lại instance cho ngày ngoại lệ.
_Avoid_: bia mộ, skip date

## Lịch

**Timebox**:
Khoảng giờ người dùng dành cho một task trên lịch; được lưu như một thời điểm tuyệt đối và có thể đồng bộ thành sự kiện trên lịch ngoài.
_Avoid_: block (trong văn bản nghiệp vụ), lịch hẹn

**Lập lịch cứng**:
Chế độ tự tạo timebox cho instance của series tại giờ cố định.
_Avoid_: hard schedule

**Timebox liên kết sự kiện**:
Timebox gắn với một sự kiện có sẵn trên lịch ngoài (ví dụ cuộc họp được kéo vào thành task); đi theo sự kiện gốc và không bao giờ tạo sự kiện mới.

## Hồ sơ & cài đặt

**Hồ sơ**:
Người dùng của Snow Rise trên một máy, chủ của toàn bộ dữ liệu trong app. Bản 1.0 mỗi máy có đúng một hồ sơ, chưa gắn với tài khoản nào (chốt 02/12/2026).
_Avoid_: tài khoản, user, workspace (khi nói về bản 1.0)

**Cài đặt của hồ sơ**:
Lựa chọn đi theo người dùng và sẽ được đồng bộ khi có cloud, ví dụ timezone, mốc đầu ngày, sức chứa, mốc đời sống.
_Avoid_: preferences, tuỳ chọn chung

**Cài đặt của máy**:
Lựa chọn chỉ thuộc một thiết bị và không bao giờ đồng bộ, ví dụ phím tắt toàn cục, tự khởi động, Mica, vị trí cửa sổ và widget.
_Avoid_: cài đặt local, cài đặt hệ thống

## AI

**Trợ lý AI**:
Agent chạy trên máy người dùng mà app kết nối tới (bản 1.0 chỉ hỗ trợ Claude Code). Agent đọc dữ liệu và tạo task qua MCP local. Với kế hoạch ngày, agent chỉ đề xuất; người dùng duyệt rồi app mới áp dụng (chốt 02/12/2026).
_Avoid_: Sunny (tên hiển thị, không dùng trong quy tắc), LLM của app, Planning Agent

**MCP local**:
Bộ công cụ app mở trên chính máy người dùng để agent đọc dữ liệu và thao tác trong app.
_Avoid_: API AI, plugin
