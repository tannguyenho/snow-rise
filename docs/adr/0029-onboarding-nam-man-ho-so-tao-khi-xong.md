# Onboarding gồm năm màn: splash, giới thiệu, giờ làm, lịch, agent; hồ sơ chỉ tạo khi xong

Onboarding chạy ở lần mở app đầu tiên trên máy, trong cửa sổ app không có thanh điều hướng trái và thanh bên phải. Có năm màn theo thứ tự:

1. **Splash:** logo bông tuyết chạy lặp, chữ "Snow Rise", một tip ngẫu nhiên.
2. **Giới thiệu:** "Snow Rise xin chào!" kèm ba card tính năng: thói quen lập kế hoạch mỗi ngày, tập trung mục tiêu và đánh giá hiệu quả, agent đồng hành.
3. **Giờ làm:** một thanh trượt hai đầu, chọn sẵn 08:00–18:00. Khoảng này thành giờ làm mặc định.
4. **Lịch:** kết nối Google Calendar, bỏ qua được.
5. **Agent:** app tự dò Claude Code, bỏ qua được.

Ngày làm việc không hỏi, mặc định Thứ Hai–Thứ Sáu, sửa ở Cài đặt. Hồ sơ, hai channel "Công việc" và "Cá nhân" cùng cài đặt của hồ sơ chỉ được tạo khi người dùng bấm Xong hoặc Bỏ qua ở màn Agent.

Người dùng muốn onboarding giúp người mới hiểu nhanh app làm gì, và có sẵn những kết nối chính, chứ không chỉ lấy đủ dữ liệu để app chạy đúng.

## Các phương án đã cân nhắc

- **Chỉ hai bước, Giờ làm và Agent, theo luật "chỉ hỏi thứ mặc định dễ sai mà sai thì không ai thấy":** bị loại. Luật này lấy đủ dữ liệu, nhưng không giới thiệu app; người mới vào Hôm nay trống mà không biết app khác gì app khác. Luật bị bỏ cùng phương án này.
- **Hỏi ngày làm việc ở màn Giờ làm (hàng 7 nút T2…CN):** bị loại để onboarding gọn; ngày làm việc sửa ở Cài đặt › Lịch (#74).
- **Để Google ra ngoài onboarding, chỉ kết nối ở Cài đặt › Lịch hay menu `Hiện lịch`:** bị loại. Lịch Google là một kết nối chính, đặt sẵn ở onboarding thì ngày đầu đã thấy lịch họp cạnh việc.
- **Tạo hồ sơ ngay khi app chạy lần đầu (như TC-XN-01 ghi trước đây):** bị loại. Người dùng thoát giữa chừng thì lần mở sau bỏ qua onboarding, và không bao giờ được hỏi giờ làm.
- **Splash chỉ ở lần mở đầu, cố định khoảng 3 giây để kịp đọc tip:** bị loại. Splash hiện ở mọi lần khởi động có mở cửa sổ và chỉ kéo dài đúng lúc app tải, để không làm chậm PERF-02.

## Hệ quả

- Đóng cửa sổ giữa onboarding thì chỉ ẩn xuống khay; mở lại vẫn ở đúng màn, còn nguyên lựa chọn. Thoát hẳn giữa chừng thì lần sau làm lại từ màn Giới thiệu; kết nối Google đã làm (cài đặt của máy) vẫn còn. Gỡ rồi cài lại mà dữ liệu cũ còn thì vào thẳng Hôm nay.
- Kết nối Google có thể xong trước khi có hồ sơ. Phần thuộc hồ sơ (lịch Snow Rise, lựa chọn lịch) chỉ được ghi khi hồ sơ được tạo.
- Màn Agent không có nút "Kết nối", vì app không lưu kết nối nào với Claude Code. Bấm Xong khi dò đạt thì Hôm nay mở tab Agent ở một cuộc mới, có sẵn câu gợi ý "Lập kế hoạch hôm nay cùng mình"; chỉ khi người dùng bấm thì câu mới được gửi (PRIV-02).
- Splash có ở mọi lần mở cửa sổ khi khởi động, không riêng onboarding; tự chạy cùng Windows thì không có cửa sổ nên không có splash.
- Chữ của onboarding nằm trong file ngôn ngữ. Câu chữ hiện có là bản tạm; câu chữ cuối chốt trên design.

Chốt 08/12/2026 (nguồn: issue #22, vòng 2–4; prototype ở nhánh `prototype/onboarding`).

Ghi chú 08/12/2026: duyệt điểm suy ra ở #76. Bốn màn sau Splash đổi tên theo mục đích: Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent. Bước không bắt buộc đi tiếp bằng "Tiếp tục", không có nút "Bỏ qua": hồ sơ được tạo khi bấm Xong hoặc Tiếp tục ở màn Kết nối agent. Channel "Công việc" màu cam, "Cá nhân" màu xám. Tip của Splash nằm trong một bảng ở DB. Chi tiết: [`features/onboarding.md`](../product/features/onboarding.md).

Ghi chú 08/12/2026: ngày làm việc cố định Thứ Hai–Thứ Sáu ở bản 1.0, không sửa ở Cài đặt; giờ làm là một khoảng cho mọi ngày, chỉnh ở Cài đặt › Lịch ([ADR-0017](0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md), #74). Bấm Tiếp tục ở màn Kết nối agent khi dò chưa đạt thì tab Agent vẫn hiện, với khối hướng dẫn kết nối (ghi chú ở [ADR-0002](0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)).

Ghi chú 08/12/2026: màn Giới thiệu có thêm link "Khôi phục từ bản sao lưu", mở hộp chọn file ở thư mục sao lưu mặc định. Chọn file hợp lệ thì hồ sơ lấy theo file, kể cả UUID, và app bỏ qua các màn còn lại, vào thẳng màn mở app. Đây là đường tạo hồ sơ thứ hai, bên cạnh bấm Xong hay Tiếp tục ở màn Kết nối agent ([ADR-0032](0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md), #23).
