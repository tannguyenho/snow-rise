# Subtask là thực thể riêng một cấp, không phải việc con

Subtask chỉ có tiêu đề, trạng thái đã xong và thứ tự. Nó không có ngày, thời lượng, channel, priority, timebox, timer hay chế độ tập trung. Mỗi việc có tối đa 100 subtask, chỉ một cấp. Việc và subtask không kéo trạng thái của nhau: xong hết subtask không tự xong việc, và xong việc không tự xong subtask.

Chọn vậy để **việc là thứ duy nhất được xếp vào ngày**. Mọi số tổng kết, Drift, Cần xử lý, timebox và nhật ký chỉ phải xử lý một loại đối tượng. Subtask chỉ là danh sách kiểm trong một việc.

## Các phương án đã cân nhắc

- **Subtask là một Việc có việc cha** (cây việc): bị loại. Mỗi việc con sẽ có ngày, Drift, timebox và timer riêng, nên phải trả lời những câu như việc con trôi vào Drift thì việc cha ra sao, hay thời gian thực tế cộng dồn thế nào. Bản 1.0 không cần độ phức tạp đó.
- **Nhiều cấp subtask:** bị loại vì cùng lý do.
- **Xong hết subtask thì tự xong việc:** bị loại. Việc xong là do người dùng bấm; subtask chỉ là danh sách kiểm.

## Hệ quả

- Subtask bị xoá vẫn gắn `deleted_at` và được dọn sau 30 ngày (CLD-04), nhưng không hiện ở thùng rác. Nhật ký hoạt động không ghi subtask.
- Mẫu của series, bản nhân bản và "Cập nhật mọi lần chưa xong" đều chép subtask ở trạng thái chưa xong.
- Đổi subtask thành việc để sau 1.0. Khi làm thì cần một bước chuyển dữ liệu, vì subtask không có các trường của việc.

Chốt 02/12/2026 (nguồn: issue #12, Q6, Q31).

Ghi chú 04/12/2026: khu Cần xử lý đã được thay bằng danh sách hôm nay ([ADR-0015](0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)); lý do của ADR này không đổi.

Ghi chú 04/12/2026: subtask nay có Kế hoạch, thời gian thực tế và timer ([ADR-0021](0021-subtask-co-ke-hoach-va-timer.md)); phần "không có thời lượng, timer hay chế độ tập trung" ở trên không còn đúng. Subtask vẫn không có ngày, channel, timebox hay Drift.
