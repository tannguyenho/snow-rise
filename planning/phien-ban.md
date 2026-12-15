# Phiên bản tới 1.0

Các lát dọc của Snow Rise tới 1.0, chốt ở [ADR-0038](../docs/adr/0038-build-that-theo-lat-doc-prototype-chi-tra-loi-mot-cau-hoi.md). Mỗi lát là một phiên bản `0.x`, cài và dùng hằng ngày được ngay. Việc cụ thể của từng lát là ticket con của bản đồ "Wayfinder: Design và build Snow Rise 1.0" trên GitHub Issues.

Cập nhật: 15/12/2026.

## Đánh số

- `0.MINOR.0`: một lát, đóng bằng ticket "Phát hành 0.MINOR.0" (chạy lại test case P1, build bản cài, ghi CHANGELOG).
- `0.MINOR.PATCH`: mỗi ticket build merge xong ra một bản patch để cài và test ngay.
- `1.0.0`: bản ra mắt.

## Các lát

| Bản | Gồm | Vì sao ở đây |
|---|---|---|
| 0.1 | Khung app (Tauri, SQLite, IPC, token sáng tối, khung cửa sổ, khay, chạy nền) · Splash · Onboarding đủ năm màn · Hôm nay · Thêm việc, Chi tiết việc, bước · Hoàn tác · Thùng rác · Cài đặt › Channel · tự sao lưu | Lát dọc từ lần mở đầu tới dùng Hôm nay với dữ liệu thật; dữ liệu là thật từ bản này nên sao lưu vào ngay. Màn Kết nối agent dò Claude Code thật; màn Kết nối lịch chỉ có "Tiếp tục", nút kết nối Google vào bản 0.3 |
| 0.2 | Lưu trữ (Drift) · Mục tiêu · Tìm kiếm · phím tắt · lặp lại | Đủ vòng đời của việc |
| 0.3 | Bảng · Lịch · timebox · Google Calendar, cả nút kết nối ở Onboarding | Xếp việc theo tuần và theo giờ |
| 0.4 | Tập trung · bấm giờ · widget nổi · Thêm việc nhanh · tự khởi động | Theo dõi thời gian thực tế |
| 0.5 | Thông báo · Agent (MCP local, tab Agent) | Agent cần dữ liệu và màn của các bản trước |
| 0.6 | Phần còn lại của Cài đặt · xuất và nhập | Phần chỉnh sửa ít dùng |
| 1.0 | Test chung (PERF, A11Y, SAFE) · updater · bí mật phát hành · dùng liên tục 2 tuần | Tiêu chí xong của PRD mục 3 |

## Phần thuộc lát sau

Mỗi lát build trọn màn của mình; phần thuộc lát sau ẩn hẳn, không disable, không có chữ "sắp có", lát tới thì bật ([ADR-0040](../docs/adr/0040-phan-thuoc-lat-sau-an-han-moi-lat-bat-phan-cua-minh.md), #112). Ở 0.1:

| Phần ẩn | Bật ở |
|---|---|
| Cột mục tiêu, chip Mục tiêu, ⋯ › Đặt mục tiêu | 0.2 |
| Lặp lại (chip, menu, dòng lặp trong Chi tiết việc) | 0.2 |
| Lựa chọn "Lưu trữ" ở chip Ngày; bước trôi vào Drift (số ngày bị hoãn đếm từ ngày 0.2 chạy lần đầu) | 0.2 |
| ▶ / ⏸, Thực tế, nút Bắt đầu | 0.4 |
| Thanh bên phải và nút thu / mở của nó | lát đầu tiên có tab ở thanh bên |
| Tab Agent; Xong ở màn Kết nối agent mở tab Agent | 0.5 |

Màn Kết nối agent ở onboarding vẫn dò Claude Code thật và lưu kết quả từ 0.1.

## Prototype và spike

Chỉ để trả lời một câu hỏi, dùng xong bỏ.

| Loại | Câu hỏi | Chặn |
|---|---|---|
| Prototype logic | Dời việc: hiện ké, hoãn, trôi vào Drift sau ngày thứ 4, quá hạn, instance, qua 00:00 | Build Hôm nay (0.1) |
| Prototype logic | Kéo việc giữa ngày và Lưu trữ: ngày dự định và ngăn, thả vào ngày đã qua, việc đã xong kéo sang ngày sau, xếp ngầm việc hiện ké | Build kéo thả ở Hôm nay (0.1), Lưu trữ (0.2) |
| Prototype logic | Bấm giờ: một việc một lúc, dưới 5 phút không lưu, qua 00:00 tách bản ghi, tự dừng khi khoá máy, chạm Kế hoạch | Build bấm giờ (0.4) |
| Spike Tauri | OAuth Google: loopback, PKCE, token trong Credential Manager | Google Calendar (0.3) |
| Spike Tauri | Khay, single instance, đóng cửa sổ thì chạy nền | Khung cửa sổ (0.1) |
| Spike Tauri | Dò Claude Code (cài, đăng nhập, phiên bản), chạy `claude -p` chỉ nạp MCP của app | Kết nối agent (0.1), Agent (0.5) |
| Spike Tauri | Widget nổi: cửa sổ trên cùng, không giành focus, nhớ vị trí | Widget nổi (0.4) |
