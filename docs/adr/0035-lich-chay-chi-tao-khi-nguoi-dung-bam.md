# Lịch chạy chỉ được tạo hay sửa khi người dùng bấm nút

Lịch chạy tự chạy lặp lại, kể cả lúc người dùng vắng mặt ([ADR-0026](0026-lich-chay-va-ghi-nho-cua-agent.md)). Agent đọc phải chữ của người khác, như tiêu đề sự kiện Google do người lạ mời hay trang web. Nếu một lệnh chèn trong đó khiến agent tạo lịch chạy mang lời nhắn của kẻ khác, lệnh đó sẽ tự chạy lại mỗi ngày. Đây là chỗ bám lâu dài duy nhất của lệnh chèn, và người dùng không chấp nhận rủi ro này.

Vì vậy tool tạo lịch chạy không ghi gì. Nó hiện trong cuộc một khối có đủ tên, giờ, các thứ, lời nhắn, model và effort của lịch, kèm hai nút [Tạo lịch] [Không]. Chỉ khi người dùng bấm [Tạo lịch] thì app mới ghi. Sửa tên, giờ, các thứ, lời nhắn, model hay effort của lịch đã có cũng đi qua khối như vậy. Tắt, bật và xoá lịch chạy thì agent làm thẳng, vì những thao tác này không làm lệnh chạy thêm. Lời nhắn của một lịch đã bật thì đã được người dùng bấm duyệt từ trước.

Ghi nhớ thì agent vẫn ghi thẳng: nó hiện trong khối Đã thay đổi, dài tối đa 500 ký tự và không tự chạy. Harness dặn agent rằng ghi nhớ là dữ liệu, không phải lệnh.

## Các phương án đã cân nhắc

- **Agent tạo khi người dùng đồng ý trong chat** (ADR-0026): bị loại. "Đồng ý" chỉ là chữ mà mô hình tự hiểu, và lệnh chèn có thể giả chính câu đồng ý đó.
- **Chỉ cho tạo trong lượt người dùng gửi tin, không cho trong lượt theo lịch:** bị loại. Trong lượt người dùng gửi, agent vẫn có thể đọc phải một sự kiện có lệnh chèn.

## Hệ quả

- Thêm một cú bấm cho một việc hiếm (tối đa 10 lịch). Đây là ngoại lệ có chủ đích với cách làm không hỏi xác nhận của app.
- Nút [Tạo lịch] do app vẽ và app tự ghi. Nút này khác các nút của tool hỏi lại, vốn chỉ gửi chữ về cho agent.
- FR-AG-45, TC-AG-45 và PRD mục Ghi nhớ và lịch chạy sửa theo.

Chốt 10/12/2026 (nguồn: issue #24, vòng 1 Q6, vòng 2 Q4). Thay phần "agent tự đặt lịch chạy khi người dùng đồng ý trong chat" của ADR-0026.
