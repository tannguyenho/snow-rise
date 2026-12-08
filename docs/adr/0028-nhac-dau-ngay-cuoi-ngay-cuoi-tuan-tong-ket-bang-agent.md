# Nhắc đầu ngày, cuối ngày, cuối tuần quay lại, tách khỏi nhịp; tổng kết bằng agent

Bản 1.0 có ba lời nhắc theo nhịp ngày và tuần: **Nhắc đầu ngày**, **Nhắc cuối ngày**, **Nhắc cuối tuần**. Chúng chỉ là thông báo, không phải nhịp: không có bước, không có thẻ, không có nút bắt đầu nhịp ([ADR-0023](0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md) vẫn đúng). Giờ nhắc bám giờ làm của ngày đó (mặc định trước 15 phút), riêng Nhắc cuối tuần đặt vào Thứ Sáu, Thứ Bảy hoặc Chủ Nhật (mặc định Chủ Nhật 20:00). Nhắc cuối ngày và cuối tuần chỉ bật khi ngày hay tuần đó có dữ liệu để tổng kết. Bấm vào Nhắc cuối ngày hay cuối tuần thì app mở tab Agent ở một cuộc mới và tự gửi lời nhắn nhờ agent tổng kết (cuối tuần: tổng kết rồi lên kế hoạch tuần tới); máy không có Claude Code thì mở Hôm nay hoặc màn Lịch ở tuần vừa rồi. Người dùng muốn app chủ động gọi họ bắt đầu và khép ngày, khép tuần, và muốn tổng kết giúp họ retro để làm tốt hơn, không chỉ xem lại dữ liệu.

## Các phương án đã cân nhắc

- **Không nhắc gì, để lịch chạy của agent thay** ([ADR-0026](0026-lich-chay-va-ghi-nho-cua-agent.md), #18): bị loại. Mới cài thì chưa có lịch chạy nào, máy không có Claude Code thì không có gì gọi người dùng; nhắc là phần của app, chạy cả khi không có agent.
- **Bấm vào chỉ mở Hôm nay hoặc màn Lịch, người dùng tự xem:** chỉ giữ làm đường lui khi không có agent. Không có ai giúp retro, và app chưa có chỗ nào tóm tắt ngày, tuần.
- **Thêm màn Tổng kết ngày, tuần ở 1.0:** bị loại vì phạm vi; màn này chưa có design và kéo theo số tổng kết. Màn Tổng kết ngày được ưu tiên cho bản kế tiếp sau 1.0.
- **Gắn lại vào ba nhịp như ADR-0002:** bị loại, lý do như ADR-0023.

## Hệ quả

- Bấm Nhắc cuối ngày hay cuối tuần là một lượt người dùng gửi: tốn quota, dữ liệu rời máy như khi chat (PRIV-02). Bấm lại chính lời nhắc đó thì mở lại cuộc đã tạo, không gửi lần hai.
- Harness thêm phần tổng kết ngày, cạnh tổng kết tuần.
- Nhắc đầu ngày, cuối ngày, cuối tuần bị lùi khi đang có timer chạy, tới lúc timer dừng nếu vẫn trong ngày; tối đa một lần mỗi ngày (cuối tuần: mỗi tuần), lỡ giờ thì bỏ.
- Bật cùng lúc lịch chạy và lời nhắc cùng giờ thì có hai thông báo; app không gộp, người dùng tự tắt một cái.

Chốt 05/12/2026 (nguồn: issue #21, Q1, Q12–Q30). Thay phần "bỏ toast nhắc nhịp" trong hệ quả của ADR-0023 và ADR-0026.

Ghi chú 08/12/2026: Nhắc đầu ngày không còn tính theo giờ làm. Nó báo ở giờ lập kế hoạch người dùng chọn: một giờ chẵn 00:00–23:00, mặc định 07:00, hỏi ở card "Thời gian lập kế hoạch mỗi ngày" của màn Chọn giờ làm việc trong onboarding, sửa ở Cài đặt › Thông báo (#76). Chi tiết: [`features/thong-bao.md`](../product/features/thong-bao.md) FR-TB-08, 33.
