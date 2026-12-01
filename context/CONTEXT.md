# Snow Rise — Mô tả dự án

> **Every morning, a fresh start.**
> Ứng dụng lập kế hoạch ngày và tuần giúp người bận rộn chậm lại, lên kế hoạch bình tĩnh và giữ cân bằng giữa công việc với cuộc sống.

Cập nhật: 01/12/2026 · Trạng thái: concept và prototype, chưa phát triển

---

## 1. Tổng quan

| Hạng mục | Nội dung |
|---|---|
| Tên sản phẩm | **Snow Rise** |
| Tagline | Every morning, a fresh start. |
| Màu brand | Cam |
| Biểu tượng | Sáu mũi tên hướng vào tâm, ghép thành hình bông tuyết |
| Thị trường | Quốc tế, ngôn ngữ chính là tiếng Anh |
| Người dùng mục tiêu | Người có quá nhiều việc và khó cân bằng công việc với cuộc sống |
| Giá trị cốt lõi | Mỗi ngày dành thời gian chậm lại để bình tĩnh lập kế hoạch cho ngày và cho tuần |

## 2. Vấn đề và cơ hội

**Vấn đề**
- Danh sách việc lúc nào cũng dài hơn thời gian có trong ngày.
- Phần lớn app năng suất thúc người dùng làm *nhiều hơn*, nên công việc lấn dần sang buổi tối và cuối tuần.
- Việc chưa xong bị coi là thất bại, khiến người dùng thấy tội lỗi và căng thẳng.
- Thời gian cho cuộc sống (gia đình, sức khoẻ, nghỉ ngơi) không được lên kế hoạch như công việc, nên luôn bị hy sinh trước.

**Cơ hội và định vị**
- Sunsama đã chiếm hình ảnh "calm productivity". Sunsama có planning, shutdown, weekly planning và review, nên Snow Rise **không khác biệt nhờ luồng màn hình**.
- Snow Rise khác biệt ở ba điểm:
  1. **Nghi thức chậm lại chính là sản phẩm**, không phải một tính năng phụ.
  2. **Cuộc sống ngang hàng với công việc**: việc đời sống được giữ chỗ trước, có màu riêng và được đo cân bằng.
  3. **Không có cảm giác tội lỗi**: cuối ngày "tuyết phủ" lên những gì đã qua, việc chưa xong trôi sang hôm khác một cách nhẹ nhàng.
- Ẩn dụ tuyết và mặt trời mọc tạo một thế giới hình ảnh riêng, dễ nhớ và chưa thấy app nào dùng.

## 3. Tên và thương hiệu

**Vì sao chọn Snow Rise**
- Dễ đọc, dễ nhớ, gần với "sunrise".
- Gợi một buổi sáng tuyết yên tĩnh, đúng với nghi thức lập kế hoạch đầu ngày.
- Chưa tìm thấy app hay thương hiệu nào trùng tên trên web và App Store. Kiểm tra pháp lý vẫn chưa làm.

**Cần tránh**
- Tên "Snow" đơn lẻ, vì trùng với app camera SNOW (hơn 200 triệu người dùng).
- Lưu ý đã có Snowpal, một app quản lý dự án.
- Các tên đã loại vì trùng: Margin, Evenday, Keel, Daywell, Harmony, Lento, Pausa, Calma, Mellow, Mora, Slowday, CalmPlan, Pause, Unwind, Snowday, Snowfall.

## 4. Concept: "Fresh snow, fresh start"

Mỗi ngày là một cánh đồng tuyết mới. Người dùng chỉ bước những bước vừa sức trong hôm đó. Cuối ngày, tuyết mới phủ lên con đường đã đi, nên ngày mai lại bắt đầu từ đầu, không mang theo cảm giác nợ nần.

Concept chạy qua 4 nghi thức:

### 4.1 Morning Rise — "Catch the snow" (đầu ngày)
- Thở chậm cùng một vòng tròn trước khi bắt đầu.
- Đổ hết mọi việc trong đầu ra: mỗi ý nghĩ rơi xuống thành một bông tuyết.
- Người dùng chỉ "bắt" những việc vừa với hôm nay. Thanh sức chứa mặc định là **6 giờ** và có nhắc nhẹ khi vượt mức.
- Việc không bắt sẽ trôi vào **Drift**, một danh sách chờ, không bị mất và không bị phạt.
- Màu: việc làm là hồng (Alpenglow), việc đời sống là vàng (Gold).

### 4.2 Today — "Sun Arc" (trong ngày)
- Cả ngày được vẽ thành đường đi của mặt trời, từ 6:00 đến 22:00.
- Các khối việc nằm trên cung, việc đời sống nằm phía hoàng hôn.
- Mặt trời di chuyển theo giờ thật.
- Khi tổng giờ làm vượt ngưỡng (prototype dùng 7 giờ), app hỏi một câu duy nhất: **"Việc nào có thể chờ?"**. Người dùng có thể cho một việc trôi sang Drift.
- Có thanh cân bằng giữa work và life.

### 4.3 All Done — "Snow Path" (cuối ngày)
- Một bức tranh toàn cảnh: dấu chân đi qua những việc đã làm, các ngôi nhà ấm là phần đời sống.
- Việc chưa xong không bị gạch đỏ mà được dời sang lịch khác, ví dụ "Weekly report → Monday 9:00 AM".
- Tóm tắt ngày: số việc đã làm, giờ làm và giờ sống.
- Nút **Let it snow** phủ tuyết lên con đường để khép lại ngày.

### 4.4 Weekly Settle — "Seven Hills" (cuối tuần)
- Cả tuần hiện thành 7 ngọn đồi. Chiều cao đồi là độ đầy của ngày, kèm vạch giờ làm và giờ sống.
- Ngày quá tải được tô đậm. Ngày nghỉ hoàn toàn là **Snow Day**.
- Phần suy ngẫm: chấm mức cân bằng của tuần từ 1 đến 5, và trả lời "Điều gì cho bạn năng lượng?".
- Dọn Drift bằng hai nút **Keep** hoặc **Let go**.
- Các mốc đời sống của tuần sau được giữ chỗ trước tiên: gym, bữa tối gia đình, Snow Day.

## 5. Nguyên tắc thiết kế

1. **Chậm có chủ đích:** chuyển động mềm, ít lựa chọn trên mỗi màn hình.
2. **Đủ là đủ, không cần nhiều hơn:** có giới hạn sức chứa, khuyến khích làm ít hơn.
3. **Đời sống ngang hàng công việc:** có màu riêng, được giữ chỗ trước, được đo cân bằng.
4. **Không phạt, không tội lỗi:** không có màu đỏ báo lỗi và không có chuỗi ngày (streak) bị gãy.
5. **Ít chữ:** mỗi màn hình chỉ một câu dẫn chính.

## 6. Tính năng riêng cho Windows

- Cửa sổ có hiệu ứng Mica, và Morning Rise có tuỳ chọn mở toàn màn hình.
- **Widget nổi trên desktop:** hiển thị mặt trời đang ở đâu, việc đang làm, giờ kết thúc công việc hôm nay.
- Icon ở khay hệ thống (tray), cộng một phím tắt để ghi nhanh ý nghĩ vào Drift mà không cần mở app.

## 9. Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| Morning Rise | Nghi thức lập kế hoạch đầu ngày |
| Drift | Danh sách chờ cho những việc không làm hôm nay |
| Sun Arc | Màn hình ngày hôm nay, vẽ thành đường đi của mặt trời |
| Snow Path | Màn tổng kết cuối ngày |
| Let it snow | Thao tác khép lại một ngày |
| Seven Hills / Weekly Settle | Màn tổng kết và lên kế hoạch tuần |
| Snow Day | Một ngày nghỉ trọn vẹn, không có việc làm |
