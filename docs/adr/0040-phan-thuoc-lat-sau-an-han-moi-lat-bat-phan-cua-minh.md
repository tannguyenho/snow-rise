# Phần thuộc lát sau ẩn hẳn; mỗi lát bật phần của mình

Mỗi bản `0.x` build trọn màn của lát mình, nhưng phần nào thuộc lát sau thì **ẩn hẳn**: không disable, không ghi "sắp có", không có chữ giải thích. Lát tới thì bật phần của lát đó. Design vẫn vẽ trọn màn kể cả phần thuộc lát sau ([ADR-0038](0038-build-that-theo-lat-doc-prototype-chi-tra-loi-mot-cau-hoi.md)); chỉ bản build mới ẩn.

Người dùng bản `0.x` chỉ có người dùng, dùng thật hằng ngày. Thứ cần nhất là màn gọn, không có chỗ nào bấm vào mà không làm gì. Nút disable thấy mỗi ngày là nhiễu, muốn hiểu thì phải thêm chữ giải thích.

**Ở bản 0.1** (Onboarding → Hôm nay), các phần sau ẩn:

- cột mục tiêu, chip Mục tiêu, ⋯ › Đặt mục tiêu (0.2);
- Lặp lại: chip, menu, dòng lặp trong Chi tiết việc (0.2);
- lựa chọn "Lưu trữ" ở chip Ngày (0.2);
- ▶ / ⏸, Thực tế (ở thanh thêm việc, dòng việc, Chi tiết việc), nút Bắt đầu (0.4);
- cả thanh bên phải cùng nút thu / mở của nó, vì 0.1 chưa có tab nào; tab Agent (0.5).

**Quy tắc trôi vào Drift tắt ở 0.1.** Chưa có màn Lưu trữ thì việc đã trôi biến khỏi tầm mắt, tức là mất việc với người dùng. Ở 0.1 bước trôi (FR-DRIFT-26 đến 28) không chạy; việc dở cứ hiện ké. Bản 0.2 bật bước trôi cùng màn Lưu trữ, và số ngày bị hoãn đếm từ ngày bản 0.2 chạy lần đầu, không đếm lùi về trước, để không có cả loạt việc trôi một lúc khi cài đè.

**Màn Kết nối agent ở onboarding** vẫn dò Claude Code thật và lưu kết quả dò (FR-OB-20, FR-AG-01), giữ nguyên như design, không thêm chữ "dùng được từ 0.5".

## Các phương án đã cân nhắc

- **Hiện mà disable, kèm tooltip "Sắp có ở bản sau":** bị loại. Nhiễu mỗi ngày, cần chữ giải thích, và phải vẽ thêm trạng thái disable cho mọi chỗ.
- **Build tối thiểu phần thuộc lát sau** (vd. cột mục tiêu chỉ đọc): bị loại. Làm hai lần, và bản tối thiểu dễ thành hành vi người dùng quen rồi bị đổi.
- **Chạy quy tắc trôi ngay từ 0.1:** bị loại. Việc vào Nháp mà không có chỗ xem, người dùng tưởng mất việc.
- **Bật bước trôi ở 0.2 với số ngày bị hoãn đếm từ ngày dự định như FR-DRIFT-26:** bị loại. Việc dở tích từ 0.1 sẽ trôi cả loạt ở lần mở đầu của 0.2.

## Hệ quả

- Mỗi lát là một công tắc trong code, không phải cài đặt người dùng thấy. Ticket build của lát sau bật phần của mình và có test cho trạng thái trước / sau khi bật.
- Bố cục phải đứng được khi thiếu các phần đã ẩn: dòng việc thiếu cột Thực tế, ▶; Hôm nay thiếu cột mục tiêu; vùng chính không có thanh bên. Ticket build chụp kiểm bố cục đó ở 960 / 1280 / 1440 (quy tắc cửa sổ hẹp, #110).
- Ở 0.1, bấm Xong ở màn Kết nối agent khi dò đạt thì vào Hôm nay như "Tiếp tục" (FR-OB-22), không mở tab Agent như FR-OB-21; FR-OB-21 và FR-AG-02 (tab Agent luôn hiện) áp từ 0.5.
- Không có thanh bên thì ngưỡng 1168 của thanh bên ở cửa sổ hẹp chưa có tác dụng ở 0.1.
- Phím tắt của phần đã ẩn cũng chưa có tác dụng.
- `docs/product/features/` vẫn mô tả bản 1.0, không sửa theo từng lát. Phạm vi từng lát ghi ở [`planning/phien-ban.md`](../../planning/phien-ban.md).

Chốt 15/12/2026 (#112).
