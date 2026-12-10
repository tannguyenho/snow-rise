# Drift chia thành sáu ngăn theo ý định, việc vào Nháp trước

Drift vẫn là danh sách chờ duy nhất, nhưng chia thành sáu ngăn, xếp từ trên xuống: Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó. Ngăn chỉ ghi ý định: không gắn với ngày nào, việc không tự chuyển ngăn theo thời gian, ngăn không có nhắc. Việc vào Drift thì vào **Nháp**, trừ khi người dùng tự chọn ngăn. Drift không hiện số đếm ở đâu cả. Chọn cách chia này vì người dùng lập kế hoạch theo tuần: họ cần thấy ngay việc nào sắp làm, việc nào còn xa, mà không phải gắn cho việc một ngày giả.

## Các phương án đã cân nhắc

- **Một danh sách phẳng, kéo để đổi chỗ** (đề xuất đầu tiên ở #13): bị loại. Danh sách dài thì việc sắp làm lẫn với việc "một ngày nào đó", và Morning Rise không có cách chỉ đề xuất những việc gần.
- **Nhóm theo channel hoặc mục tiêu:** bị loại. Channel và Priority là bộ lọc của màn Lưu trữ, không phải cách chia.
- **Ngăn tự chuyển theo thời gian** (việc ở Năm tới tự sang Quý tới): bị loại. Ngăn sẽ thành ngày dự định trá hình và lại sinh cảm giác đếm ngược.
- **Số đếm ở tab, đầu màn hay tiêu đề ngăn:** bị loại. Một con số tăng dần dễ thành cảm giác nợ, trái nguyên tắc không có cảm giác tội lỗi.

## Hệ quả

- Việc ở Drift lưu thêm ba giá trị: ngăn, thời điểm vào ngăn, thời điểm Keep gần nhất (SRS mục 2). Bỏ ngăn sau này thì phải migrate dữ liệu, viết lại flow, test và design của cả nhóm Drift.
- Ngăn quyết định các nhịp:
  - Morning Rise chỉ lấy ứng viên từ việc dở, Nháp và 1–2 tuần tới.
  - Weekly Settle chỉ hỏi Keep / Let go những việc ở ngăn khác Nháp. Keep ở tuần W thì hỏi lại từ tuần W+4 (tuần ISO).
  - Vì mọi đường vào đều đổ vào Nháp, Weekly Settle có thêm bước xếp Nháp vào ngăn để Nháp không phình mãi. Bước này bỏ qua được.
- Agent tạo việc vào Drift thì đề xuất luôn một ngăn. Người dùng không duyệt thì việc ở lại Nháp.

Chốt 03/12/2026 (nguồn: issue #13; FR ở #35).

Ghi chú 10/12/2026: câu "người dùng không duyệt thì việc ở lại Nháp" đã thay từ #18: agent ghi thẳng việc vào ngăn nó chọn, không có duyệt ([ADR-0025](0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), FR-DRIFT-33).
