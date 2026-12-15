# Bản 1.0 build thật theo lát dọc; prototype chỉ để trả lời một câu hỏi

Sau khi PRD, SRS và test case xong, Snow Rise đi tới 1.0 bằng app build thật, theo **lát dọc**: lát đầu là Onboarding → Hôm nay chạy với dữ liệu lưu trên máy, rồi mở rộng ra các nhóm khác. Mỗi lát là một phiên bản `0.x` cài và dùng hằng ngày được. Trong một lát, mỗi màn đi theo chuỗi **vẽ trên Subframe** (đủ mọi trạng thái, người dùng duyệt) rồi **build** (giao diện React, logic Rust, SQLite).

Prototype chỉ làm khi cần trả lời một câu hỏi, và bỏ sau khi có câu trả lời, đúng tinh thần "prototype kỹ thuật" của PRD. Có hai loại:

- **Prototype logic trạng thái**, cho chỗ dễ sai: dời việc, bấm giờ, kéo việc giữa ngày và Lưu trữ. Mỗi cái là một file HTML tự chứa có đồng hồ giả; người dùng bấm thử rồi chốt trước khi build phần logic đó.
- **Spike kỹ thuật làm ngay trong Tauri**, cho chỗ chưa chắc làm được: OAuth Google, khay và chạy nền, dò Claude Code, widget nổi. Spike nằm trên nhánh `spike/<tên>`, không merge; kết quả là "làm được hay vướng gì" cùng các sự kiện mà ticket build cần.

Ban đầu người dùng muốn bấm thử cả app "giống y hệt app thật" trước khi build, rồi cân nhắc lại vì tốn công và thời gian. Làm giả quy tắc nghiệp vụ bằng TypeScript là viết logic hai lần, vì Rust là nguồn đúng duy nhất (ADR app 0008); làm giả khay, widget, thông báo Windows còn tốn công hơn làm thật. Tiêu chí xong của 1.0 (dùng làm app chính 2 tuần) cũng chỉ bản build thật đáp ứng được.

## Các phương án đã cân nhắc

- **Prototype cả app bằng tab Prototype của Subframe, nối page bằng click:** bị loại. Không có state, không có hiệu ứng, phải sinh lại mỗi lần design đổi, không dùng lại được.
- **Frontend thật chạy trong trình duyệt với `ipc/` giả, chưa có Rust:** bị loại. Logic nghiệp vụ viết bằng TypeScript rồi bỏ; tính năng của Windows phải làm bảng giả lập.
- **Build theo tầng (xong mọi màn của một nhóm rồi mới tới nhóm sau, onboarding để cuối):** bị loại. Lát dọc cho một app dùng được từ lần cài đầu, kể cả lần mở đầu tiên.
- **Vẽ xong mọi màn rồi mới build:** bị loại. Nền design chốt trước; mỗi lát vẽ màn của nó; vẽ lát sau song song với build lát trước.

## Hệ quả

- **Số phiên bản ba phần**, vì Tauri và bản cài Windows chỉ nhận `MAJOR.MINOR.PATCH`: mỗi lát là một bản `0.MINOR.0`; mỗi ticket build merge xong ra một bản `0.MINOR.PATCH`; `1.0.0` là bản ra mắt. Git tag theo cùng số. Thứ tự các lát: [`planning/phien-ban.md`](../../planning/phien-ban.md).
- **Dữ liệu sống qua mọi phiên bản** từ `0.1.0`: mỗi bản nâng DB bằng migration (ADR app 0005), không bao giờ bắt xoá DB. Tự sao lưu có ngay từ `0.1.0`.
- **Bản cài** là NSIS build trên máy, đính vào GitHub Release dạng pre-release, cài đè. Updater tự động có ở 1.0, khi đã có khoá ký.
- **Design chỉ vẽ giao diện sáng**; giao diện tối có được nhờ token có giá trị tối, không vẽ page riêng.
- **Một ticket vẽ** xong khi mọi trạng thái của màn trong danh mục màn hình (PRD mục 6), cùng dialog, menu, toast trong flow của nhóm, đều có page đúng `TEMPLATE-RULE`, và người dùng đã duyệt. **Một ticket build** xong khi test qua, đã review code, agent đã chạy các test case Giao diện / Thủ công của màn trên app và gửi kịch bản từng bước kèm ảnh, và người dùng tự test được bằng lệnh chạy local.
- Design cũ theo quyết định đã bỏ chuyển vào canvas và folder **Draft** trên Subframe, không xoá.

Chốt 15/12/2026.
