# Mỗi channel một màu riêng từ bảng 12 màu, bỏ loại channel

Mỗi channel có một màu riêng. Người dùng chọn màu từ một bảng 12 màu cố định ở mục Channel trong Cài đặt. Màu hiện ở dấu `#` đứng trước tên channel; chữ tên channel vẫn màu xám thường. Màu cũng hiện ở block và badge timebox trên lịch, và ở vạch màu của card và popup mục tiêu. Dòng việc không còn vạch màu. Channel không còn loại: bỏ hẳn hai loại việc làm / việc đời sống. Quyết định này thay quy tắc "màu của việc theo loại channel, channel không có màu riêng" của #12 và PR #44.

Chọn vậy vì người dùng muốn phân biệt các channel ngay bằng màu trên dòng việc. Hai loại chỉ cho hai màu, nên hai channel cùng loại không phân biệt được bằng màu. Bỏ loại thì lúc tạo channel bớt được một lựa chọn.

## Các phương án đã cân nhắc

- **Màu theo loại** (#12, PR #44): bị loại vì lý do trên.
- **Giữ loại channel chỉ để tính cân bằng work/life:** bị loại. Thanh cân bằng là việc sau 1.0, và người dùng không muốn phải chọn loại khi tạo channel.
- **Ô chọn màu tự do:** bị loại vì không bảo đảm được tương phản WCAG AA ở cả giao diện sáng lẫn tối. Bảng cố định cho phép design kiểm từng màu.

## Hệ quả

- Channel có thêm trường màu, là dữ liệu của hồ sơ và có trong file xuất. Trường loại bị bỏ.
- Design phải dựng bảng 12 màu, mỗi màu có một bậc cho dấu `#` và chấm màu và một bậc nền nhạt cho block timebox, đạt AA ở cả hai giao diện; sửa `DESIGN-TOKEN.md` (bỏ `channel-{loại}`) và `DESIGN-GUIDELINE.md`.
- **Khó đảo ngược:** sau này muốn có lại cân bằng work/life thì phải thêm lại loại channel, và dữ liệu cũ không có loại. Phải hỏi người dùng gán loại cho từng channel đang có.
- PRD mục 7 (thanh cân bằng work/life sau 1.0) phải ghi rằng tính năng này cần thêm lại loại channel.

Chốt 04/12/2026 (nguồn: issue #15, Q37, Q44, Q48–Q53).
