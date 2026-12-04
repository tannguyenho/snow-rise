# Subtask có Kế hoạch và timer, nhưng Kế hoạch của việc vẫn đứng riêng

Người dùng muốn đo từng bước nhỏ khi tập trung, nên subtask có thêm **Kế hoạch** (tuỳ chọn, 5 phút–8 giờ, mặc định trống) và **thời gian thực tế**, kèm nút ▶ ở màn Tập trung và trong Chi tiết việc. Subtask vẫn không có ngày, channel, timebox, Drift hay nhật ký riêng; việc vẫn là thứ duy nhất được xếp vào ngày.

**Quy tắc:**
- Vẫn chỉ có một timer. ▶ trên subtask là timer của chính việc đó; bản ghi thời gian gắn thêm subtask. Đổi từ việc sang subtask của nó, hay giữa hai subtask, thì bản ghi đang chạy dừng và bản ghi mới bắt đầu; timebox không đổi vì vẫn là cùng một việc.
- Thực tế của subtask là tổng bản ghi gắn nó. Thực tế của việc là tổng mọi bản ghi của việc, gắn subtask hay không.
- Kế hoạch của subtask **không cộng** vào Kế hoạch của việc. Kế hoạch của việc vẫn là con số duy nhất dùng cho timebox, timebox tạm, tổng của ngày và tổng của mục tiêu.
- Xong một subtask đang chạy thì timer dừng; người dùng tự bấm ▶ ở subtask hay việc khác để chạy tiếp.
- Xoá subtask thì bản ghi của nó giữ lại, thành bản ghi không gắn subtask.

## Các phương án đã cân nhắc

- **Giữ subtask chỉ là danh sách kiểm** (ADR-0012): bị loại vì người dùng cần biết mỗi bước tốn bao lâu.
- **Kế hoạch của việc bằng tổng Kế hoạch các subtask:** bị loại. Việc có subtask chưa đặt Kế hoạch sẽ có tổng sai, và mỗi lần sửa một subtask lại làm xô lệch timebox và hàng tạm của cả ngày.
- **Subtask có timer riêng, chạy song song với timer của việc:** bị loại; giữ quy tắc mỗi lúc một timer.

## Hệ quả

- Bảng Bản ghi thời gian có thêm cột subtask (có thể trống). Subtask có thêm trường Kế hoạch.
- Mẫu của series, bản nhân bản và "Cập nhật mọi lần chưa xong" chép Kế hoạch của subtask, không chép bản ghi.

Chốt 04/12/2026 (nguồn: issue #17, Q11). Thay một phần [ADR-0012](0012-subtask-la-thuc-the-rieng-mot-cap.md).
