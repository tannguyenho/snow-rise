# Cửa sổ hẹp: app tự thu thanh tạm thời theo ngưỡng chung

Cửa sổ hẹp (Snap nửa màn 1920 ở 100% là 960, laptop phóng to ở 125–150% là 1280–1536) là lúc **làm việc** cạnh app khác: nhìn danh sách, tick xong, bấm ▶. Lập kế hoạch tuần là lúc người dùng chủ động mở to cửa sổ. Vì vậy khi thiếu chỗ, **vùng chính luôn đọc được trọn**, còn thanh điều hướng trái và thanh bên phải nhường chỗ.

Với bố cục đang vẽ (thanh trái 192, cột mục tiêu 192, thanh bên 320), cửa sổ 960 mà mở cả hai thanh thì phần ngày của Hôm nay chỉ còn 256 và tiêu đề việc biến mất. Ta quyết định:

- **Phần ngày của Hôm nay rộng tối thiểu 600** (tính cả lề): đủ mọi cột của hàng việc, tiêu đề không dưới 136. Hẹp hơn thì thu thanh, không bóp hàng việc.
- **App tự thu tạm, theo bề rộng cửa sổ, cùng ngưỡng cho mọi màn có thanh bên:** dưới **1304** thu thanh trái thành dải icon; dưới **1168** thu cả thanh bên. Ngưỡng tính theo Hôm nay, màn chật nhất, để đổi màn thì khung không nhảy. Cài đặt chỉ áp ngưỡng của thanh trái. Tập trung giữ luật riêng (FR-TT-03).
- **Tự thu không đổi cài đặt của máy** và không báo gì: nới cửa sổ ra thì thanh về trạng thái đã lưu. App chỉ tự thu, không bao giờ tự mở một thanh mà người dùng đã thu.
- **Bấm icon trên một thanh đang bị tự thu thì thanh mở dạng phủ** đè lên vùng chính (bấm icon tab nào mở đúng tab đó), nằm dưới khối nút – □ ×. Thanh phủ giữ mở suốt lúc kéo và sau khi thả; bấm ra ngoài hay Esc thì thu lại. Cài đặt không đổi.

## Các phương án đã cân nhắc

- **Không tự làm gì, vùng chính co tới vỡ, người dùng tự bấm thu:** bị loại. Giao diện vỡ ở 960, trái FR-WIN-13 và A11Y-04.
- **Thanh bên luôn là lớp phủ khi cửa sổ hẹp:** bị loại làm mặc định, vì che danh sách đúng lúc kéo việc. Chỉ dùng khi người dùng chủ động mở thanh đang bị tự thu.
- **Thanh bên thu trước thanh trái:** bị loại. Thanh trái chỉ có 5 mục cố định, đã có Ctrl+1–5; thanh bên chứa nội dung sống (lịch hôm nay, Lưu trữ để kéo).
- **Mỗi màn có ngưỡng riêng** (Bảng, Lịch, Lưu trữ không có cột mục tiêu nên rộng hơn 192): bị loại. Cùng một cỡ cửa sổ, đổi màn thì thanh trái bật mở rồi lại thu. Cái giá: Bảng ở khoảng 1170–1300 thu thanh trái dù chưa thật cần.
- **Thu cột mục tiêu:** bị loại. Ở 960 khi hai thanh đã thu, phần ngày còn 664, trên mức 600; cột giữ rộng cố định, không thu gọn như FR-MT-11.

## Hệ quả

- **Ba mốc thiết kế:** 960 (nhỏ nhất), 1280 (laptop, cỡ khôi phục mặc định của FR-WIN-11), 1440 (khổ chuẩn). Ticket vẽ chụp kiểm cả ba.
- **Bảng:** cột rộng tối thiểu 280; số cột là số cột vừa vùng chính, các cột giãn đều cho kín, cuộn dừng khớp mép trái một cột (960 hai thanh thu: 3 cột; 1440 đủ hai thanh: 3; 1920: 5).
- **Lịch không tự đổi kiểu xem:** kiểu xem là cài đặt của máy. Ở 960, Tuần vẫn 7 cột (khoảng 114 mỗi ngày), tiêu đề timebox cắt bằng "…".
- **Popup, dialog, menu** giữ bề rộng cố định; chiều cao tối đa bằng cửa sổ trừ 48 lề trên dưới, nội dung cuộn bên trong, hàng nút cuối luôn thấy. Onboarding làm như vậy với cột giữa. Màn chính không có ngưỡng theo chiều cao: header của body giữ nguyên, danh sách cuộn.
- **Khối nút – □ ×** (khoảng 138) đè sang header vùng chính khi thanh bên là dải: header chừa trống phần đó, phần trống còn lại vẫn là vùng kéo cửa sổ.
- Số đo chính xác của hàng việc và dải icon (khoảng 56 cho thanh trái, 48 cho thanh bên) đo lại khi vẽ component; ngưỡng tính lại theo cùng công thức: thanh trái + cột mục tiêu + thanh bên + 600.

Chốt 15/12/2026 (nguồn: issue #110).
