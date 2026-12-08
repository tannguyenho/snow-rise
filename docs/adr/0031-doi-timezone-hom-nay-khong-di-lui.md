# Đổi timezone: hôm nay không đi lùi, sang ngày lúc 00:00 theo timezone mới

Timezone đi theo Windows. Khi Windows đổi timezone, "hôm nay" là ngày lớn hơn trong hai ngày: ngày app đang giữ, và ngày lịch theo timezone mới. Ngày mới bắt đầu lúc 00:00 theo timezone mới. Mọi giờ (giờ làm, lời nhắc, timebox, hạn chót có giờ) hiện theo timezone mới ngay lúc đổi. Không có thông báo, và Cài đặt không hiện timezone.

Tình huống chính là đi công tác hay bay sang múi giờ khác. Người dùng cần ba điều: ngày đang làm dở không mất và không lùi về hôm qua; đồng hồ trong app khớp đồng hồ nơi họ đang đứng; sang ngày mới đúng lúc nửa đêm ở nơi đó.

Ví dụ:

- **Bay sang đông**, từ Hà Nội lúc 10:00 08/12 sang Tokyo: hôm nay vẫn là 08/12, kết thúc lúc 00:00 Tokyo. Đổi lúc 23:00 Hà Nội, khi Tokyo đã là 01:00 09/12, thì sang 09/12 ngay lúc đổi; các quy tắc sang ngày (trôi vào Drift, sinh lần) chạy luôn.
- **Bay sang tây**, từ Tokyo lúc 05:00 09/12 sang Los Angeles, khi đó là 12:00 08/12: hôm nay giữ 09/12 tới 00:00 ngày 10/12 giờ Los Angeles. Ngày 09/12 dài khoảng 43 giờ.
- **Nửa đêm không tồn tại** vì đổi giờ mùa hè: ngày mới bắt đầu ở thời điểm đầu tiên có thật của ngày đó, ví dụ 01:00.

## Các phương án đã cân nhắc

- **Ngày đang dở kết thúc lúc 00:00 theo timezone cũ:** bị loại. Bay sang tây thì app đã sang 10/12 trong khi lịch nơi người dùng đứng mới 09/12, lệch suốt một ngày.
- **Giữ timezone cũ tới hết ngày đang dở** (cách hiểu câu "có hiệu lực từ ngày làm việc kế tiếp" của CLD-03): bị loại. Giờ trong app lệch đồng hồ thật suốt phần còn lại của ngày. Câu đó còn dễ hiểu sai, vì "ngày làm việc kế tiếp" trong glossary bỏ qua ngày không nằm trong lịch làm việc.
- **Cho chọn timezone khác Windows, báo khi timezone đổi:** để sau 1.0 (SRS mục 2, "Cố ý không làm").

## Hệ quả

- CLD-03 thay câu "có hiệu lực từ ngày làm việc kế tiếp" bằng quy tắc này. TC-XN-11, 12, 13 bỏ "chờ #22".
- Một ngày có thể ngắn hơn hay dài hơn 24 giờ. Mỗi lời nhắc của một ngày vẫn chỉ chạy một lần (CLD-09).
- Quyết định của [ADR-0011](0011-doi-timezone-timebox-giu-thoi-diem-han-chot-giu-ngay.md) vẫn giữ: timebox đã sinh giữ thời điểm, hạn chót chỉ có ngày giữ ngày.

Chốt 08/12/2026 (nguồn: issue #74, Q4, Q13).

Ghi chú 08/12/2026 (#79): ví dụ bay sang tây tính nhầm độ dài ngày 09/12. Ngày bắt đầu lúc 00:00 09/12 giờ Tokyo (15:00 08/12 UTC) và kết thúc lúc 00:00 10/12 giờ Los Angeles (08:00 10/12 UTC), nên dài khoảng 41 giờ, không phải 43. Quyết định không đổi.
