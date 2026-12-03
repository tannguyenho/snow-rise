# Dữ liệu nằm trong một file SQLite, không chia theo tháng

Drift không giới hạn số việc, nên có lo ngại rằng một database chung sẽ nặng dần theo năm. Quyết định: giữ toàn bộ dữ liệu trong **một file SQLite**. Hiệu năng được giữ bằng chỉ tiêu đo được thay vì chia file từ trước: PERF-08 yêu cầu màn Lưu trữ mở dưới 300 ms và cuộn mượt khi Drift có 1.000 việc.

## Các phương án đã cân nhắc

- **Chia database theo tháng**, mỗi tháng một file: bị loại vì bốn lý do.
  - **Dữ liệu nhỏ:** 20 việc mỗi ngày trong 10 năm là khoảng 73.000 việc. SQLite xử lý được hàng triệu dòng trong một file nếu có index.
  - **Drift không gắn với tháng nào:** một việc ở ngăn Năm tới hay Một ngày nào đó không thuộc về file của tháng nào cả.
  - **Tìm kiếm và mục tiêu đi qua nhiều tháng:** mỗi lần tìm hay xem một mục tiêu sẽ phải mở nhiều file.
  - **Các phần khác phức tạp lên:** xuất/nhập (CLD-13), migration (CLD-12) và đồng bộ cloud sau này (ADR-0001) đều phải xử lý nhiều file.

## Hệ quả

- Đo thấy chậm thì mở một ticket kỹ thuật riêng và xử lý trong một file trước (index, phân trang, ảo hoá danh sách). Chỉ tính tới chia file khi những cách đó không đủ.

Chốt 03/12/2026 (nguồn: issue #13).
