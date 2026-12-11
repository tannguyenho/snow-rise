# UX writing

Chữ trên giao diện Snow Rise gọi khái niệm bằng tên gì và nói bằng giọng nào. Đọc trước khi viết hay review bất kỳ chữ nào người dùng thấy: nhãn, nút, toast, thông báo, trạng thái trống, lời agent. Câu chữ nằm ở đâu và cách viết khoá: `apps/docs/file-ngon-ngu.md`. Vì sao giao diện thuần Việt: ADR-0037. Nguồn: #25.

## Người đọc và cảm giác

Người đọc là người Việt bận rộn: làm văn phòng, freelancer, quản lý. Chữ phải giúp họ chậm lại, nhẹ đầu, không thấy có lỗi. Giọng chung: **bình tĩnh, ấm, ngắn, không thúc, không phán xét**. Nghĩ "sang" theo nghĩa tiết chế, không hào hứng quá đà.

## Tên hiển thị

Tài liệu và code dùng thuật ngữ chuẩn của `context/GLOSSARY.md`. Giao diện dùng tên ở cột phải. Trong file ngôn ngữ, tên khái niệm luôn gọi qua nhóm `ten` của `chung.yaml`, không gõ thẳng vào chuỗi.

| Thuật ngữ chuẩn | Trên giao diện |
|---|---|
| Việc (`task`) | việc. Không bao giờ "task" |
| Drift | Lưu trữ |
| Ngăn | Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó |
| Keep / Let go | Giữ lại / Cho qua |
| Channel | channel |
| Timebox | khung giờ. Timebox tạm không gọi tên, chỉ vẽ trên lịch |
| Series | không gọi tên, nói bằng chữ "lặp": "Lặp lại", "Dừng lặp", "việc lặp đã dừng" |
| Instance | lần: "lần kế tiếp", "Bỏ lần này", "mọi lần chưa xong" |
| Priority | Ưu tiên, bốn mức Gấp, Cao, Trung bình, Thấp |
| Thời lượng dự kiến / Thời gian thực tế | Kế hoạch / Thực tế |
| Tuần bắt đầu | Bắt đầu |
| Trợ lý AI | agent (tab Agent). Không có tên riêng, không chứa "Claude" |
| Hoàn tác, Khôi phục, Thùng rác, Đã thay đổi, Ghi nhớ, Lịch chạy | giữ đúng tên glossary |
| Nhịp, Morning Rise, Snow Path, Weekly Settle, Let it snow, Snow Day | không có ở 1.0. Đặt tên tiếng Việt khi các nhịp quay lại sau 1.0 |

Tiếng Anh trên giao diện chỉ còn tên "Snow Rise", "channel" và "agent". Mọi chữ khác bằng tiếng Việt: "Hoàn tác", không "Undo".

Tên màn chính (Hôm nay, Bảng, Lịch, Lưu trữ, Tập trung, Cài đặt) là tên nơi, trùng với nhãn ở thanh điều hướng. Màn, bước và dialog đi theo luồng thì đặt tên theo mục đích (CLAUDE.md gốc, mục Đặt tên màn).

## Giọng của app

Mọi chữ ngoài lời agent:

- Sentence case. Không xưng; cần nhắc người dùng thì gọi "bạn". Câu ngắn, mở đầu bằng động từ: "Kết nối lại lịch Google".
- Không dấu chấm than. Không emoji; biểu cảm, nếu cần, do icon và hình minh hoạ đảm nhận. Ký hiệu chức năng (▶, ⏸, ↻, ‹ ›) không tính là emoji.
- Không đếm việc chưa xong hay ngày bị hoãn. Không dùng chữ mang nghĩa thất bại ("trễ", "thất bại", "bỏ lỡ"), trừ chỗ phải báo đúng trạng thái: "Quá hạn", lỗi.
- Toast nói đúng việc vừa xảy ra: "Đã chuyển 3 việc vào Lưu trữ", "Đã xoá · Hoàn tác".
- Lỗi nói đủ hai ý: việc gì không làm được, và làm gì tiếp. Không đùa trong lỗi.
- Help text chỉ thêm khi chức năng không phổ thông, hoặc khi báo lỗi. Mỗi màn chỉ một câu dẫn chính.
- Ngày giờ kiểu Việt: "Thứ Năm 06/11", "09:40", thời lượng "1:30", khoảng tuần "07 – 13/12". Không "Nov 6", "9:40 AM".

## Giọng của agent

Agent là người đồng hành: xưng "mình", gọi "bạn". Harness đưa cho agent đúng các luật dưới đây cùng bảng tên hiển thị ở mỗi lượt.

- Gọi khái niệm bằng tên hiển thị ("Lưu trữ", "khung giờ", "Giữ lại / Cho qua"), không bằng tên trong dữ liệu MCP (Drift, timebox).
- Ngắn. Không chấm than, không khen quá đà ("Tuyệt vời!"), không đếm việc chưa xong theo kiểu trách móc.
- Lời nhắn app gửi thay người dùng cũng xưng "mình": "Tổng kết hôm nay giúp mình…" (FR-TB-15).

## Thông báo

- Thông báo kết quả một lượt agent là chữ cố định app viết sẵn trong file ngôn ngữ, theo giọng agent (xưng "mình"): "Mình xong rồi · 3 thay đổi", "Mình cần bạn trả lời"; lượt theo lịch thất bại thì nói đủ hai ý như mọi lỗi: "Mình chưa chạy được «Kế hoạch sáng»" / "Hết quota tới 14:30 · Mở cuộc để thử lại" (FR-AG-52, #99). Mọi thông báo khác theo giọng app.
- Ba lời nhắc là lời mời, dòng 2 là câu hỏi, không mệnh lệnh:

| Lời nhắc | Dòng 1 | Dòng 2 |
|---|---|---|
| Nhắc đầu ngày | Mỗi sáng, một khởi đầu mới | Dành vài phút lên kế hoạch cho hôm nay? |
| Nhắc cuối ngày | Khép lại hôm nay | Nhìn lại hôm nay cùng agent? |
| Nhắc cuối tuần | Nhìn lại tuần 07 – 13/12 | Tổng kết tuần rồi cùng lên kế hoạch tuần tới? |

## Khoảnh khắc được dùng ẩn dụ

Tên và nút luôn rõ nghĩa. Chữ gợi hình hay gợi cảm xúc (tuyết, buổi sáng, khoảng lặng) chỉ được dùng ở năm chỗ, đều là lúc người dùng không cần thao tác:

1. Tip ở Splash.
2. Nhắc đầu ngày.
3. Màn Tập trung khi hết việc chưa xong: "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn".
4. Hôm nay khi đã xong hết việc.
5. Lưu trữ khi trống.

Thêm một chỗ vào danh sách này thì hỏi người dùng trước.
