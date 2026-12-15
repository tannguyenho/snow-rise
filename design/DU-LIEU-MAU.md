# Dữ liệu mẫu

Cập nhật: 15/12/2026 (#125: thêm mục 9.6 Popup Thêm việc)

Bộ dữ liệu mọi page trên Subframe dùng chung. Đi từ màn này sang màn khác, cùng một việc giữ đúng tiêu đề, channel, Ưu tiên, Kế hoạch, Thực tế, ngày và giờ. Bộ này cụ thể hoá **MAU-TUAN** của [`docs/product/tests/khuon.md`](../docs/product/tests/khuon.md) mục 11, trong tuần tham chiếu T2 07/12 – CN 13/12/2026.

Tiêu đề việc, mục tiêu, channel là chữ người dùng tự gõ. Mọi chữ khác (nhãn, lời agent, nhật ký) theo [`.rules/UX-WRITING.md`](.rules/UX-WRITING.md) và tên hiển thị của glossary. File này gọi khái niệm bằng thuật ngữ của [`context/GLOSSARY.md`](../context/GLOSSARY.md) (Drift, timebox, instance, subtask); trên page vẽ bằng tên hiển thị (Lưu trữ, khung giờ, lần, bước).

## 1. Cách dùng

- Page lấy việc, số và giờ từ file này, không đặt tiêu đề hay con số mới. Mục 9 đã tính sẵn những gì một màn hiện ra (tổng Kế hoạch / Thực tế, thứ tự danh sách, timebox tạm).
- Page của một trạng thái lấy mặc định ở mục 2, rồi chỉ đổi phần trạng thái đó cần. Ví dụ "Hôm nay · Đang bấm giờ" là mặc định cộng dòng "Đang bấm giờ" ở mục 9.1; "Lịch · Chưa kết nối" là mặc định bỏ hết sự kiện Google.
- Trạng thái cần một việc chưa có ở đây (việc có tiêu đề rất dài, hàng chục việc trong một ngày…) thì thêm việc đó vào file này trước, đánh mã tiếp theo, rồi mới vẽ.
- Mã `V01`, `S1`, `MT1`, `E1`… chỉ để tra trong file, không hiện trên giao diện.
- Thời lượng viết `1:30` (giờ:phút). Thực tế `0:00` trong bảng là giá trị; màn vẽ theo quy tắc riêng, ví dụ `--:--` ở Chi tiết việc khi chưa có bản ghi. Tổng ở thanh thêm việc viết như trên giao diện, `08:45 / 01:05` ([`hom-nay.md`](../docs/product/features/hom-nay.md) mục 3.4). Ngày không ghi năm là năm 2026.

## 2. Mặc định

| Mục | Giá trị |
|---|---|
| Bây giờ | **T4 09/12/2026 10:40**. Hôm nay là Thứ Tư 09/12 |
| Timezone, giờ làm, lịch làm việc | `Asia/Ho_Chi_Minh`; giờ làm 09:00–18:00 cho mọi ngày; lịch làm việc Thứ Hai–Thứ Sáu (như khuôn test) |
| Tuần | ISO 2026-W50, hiện "07 – 13/12" |
| Giao diện | Sáng (ticket vẽ chỉ vẽ giao diện sáng) |
| Bấm giờ | Không có việc nào đang bấm giờ. Trạng thái đang bấm giờ: mục 9.1 |
| Google Calendar | **Đã kết nối** (khác mặc định "chưa kết nối" của khuôn test, để page có sự kiện). Page trạng thái chưa kết nối bỏ mọi sự kiện Google và dòng tài khoản |
| Claude Code | **Đã kết nối**, lần dò đạt (khác mặc định của khuôn test, để tab Agent có cuộc trò chuyện). Page khối hướng dẫn kết nối bỏ mục 13 |
| Cài đặt khác | Theo mặc định của khuôn test mục 6 |

**Người dùng mẫu:** trưởng nhóm thiết kế ở một công ty phần mềm, nhận thêm một dự án làm ngoài cho khách hàng tên Hoa Sen. Tuần này vừa bàn giao xong phần giao diện cho Hoa Sen và đang dồn sức cho hồ sơ dự thầu nộp Thứ Sáu 11/12. Tài khoản Google `minhanh.tran@gmail.com`, thư mục người dùng Windows `C:\Users\minhanh`.

## 3. Channel

Thứ tự là thứ tự ở Cài đặt › Channel và trong dropdown channel. Màu theo bảng 12 màu ở [`DESIGN-TOKEN.md`](DESIGN-TOKEN.md) mục channel: hai channel tạo sẵn giữ màu của FR-OB-23, hai channel thêm sau nhận màu đầu tiên còn trống theo FR-VIEC-74.

| Mã | Channel | Màu | Ghi chú |
|---|---|---|---|
| C1 | Công việc | orange (Cam) | Tạo sẵn |
| C2 | Cá nhân | gray (Xám) | Tạo sẵn |
| C3 | Dự án Hoa Sen | blue (Xanh dương) | Thêm 01/10 |
| C4 | Sức khoẻ | grass (Xanh cỏ) | Thêm 20/10 |

## 4. Mục tiêu

Thứ tự là thứ tự người dùng sắp, dùng ở cột mục tiêu của Hôm nay và tab Mục tiêu. Kế hoạch và Thực tế là tổng của các việc gắn với mục tiêu, kể cả các lần đã sinh của series; lần dự kiến không tính.

| Mã | Mục tiêu | Channel | Trạng thái | Bắt đầu | Việc gắn | Kế hoạch / Thực tế |
|---|---|---|---|---|---|---|
| MT1 | Hoàn thiện hồ sơ dự thầu Q1/2027 | Công việc | Đang thực hiện | Tuần 30/11 – 06/12 | V02, V05, V11, V13 | 4:30 / 2:30 |
| MT2 | Chạy được 5 km không nghỉ | Sức khoẻ | Đang thực hiện | Tuần 07 – 13/12 | 8 lần của S2 (07/12 – 23/12) | 4:00 / 0:35 |
| MT3 | Đọc xong 2 cuốn sách trong tháng 12 | Cá nhân | Mới tạo (chưa từng có việc) | Tuần 07 – 13/12 | Không có | 0:00 / 0:00 |
| MT4 | Bàn giao giao diện cho Hoa Sen | Dự án Hoa Sen | Hoàn thành lúc T4 09/12 10:15 | Tuần 23 – 29/11 | V33, V34, V03, V10 | 7:00 / 7:55 |
| MT5 | Lên kế hoạch du lịch Tết | Cá nhân | Mới tạo | Tuần 14 – 20/12 | Không có | 0:00 / 0:00 |

- Cột mục tiêu ở Hôm nay (09/12) hiện MT1, MT2, MT3, MT4 theo thứ tự trên; MT4 vì hoàn thành hôm nay. MT5 chưa tới tuần bắt đầu nên không hiện.
- Ba icon trạng thái đủ trên một màn: MT1, MT2 vòng tím; MT3 vòng xám; MT4 check xanh lá.
- Popup chi tiết mục tiêu ở trạng thái chưa có việc: MT3. Tổng bằng 0 hiện `--:--` (FR-MT-29).

## 5. Series

| Mã | Tiêu đề | Channel · Ưu tiên | Quy tắc lặp (dòng lặp trong Chi tiết việc) | Kế hoạch | Mục tiêu | Bắt đầu |
|---|---|---|---|---|---|---|
| S1 | Xem lại hộp thư | Công việc · Trung bình | Mỗi ngày | 0:30 | | T2 30/11 |
| S2 | Chạy bộ | Sức khoẻ · Trung bình | Mỗi tuần T2, T4, T6 · 18:30 (lập lịch cứng) | 0:30 | MT2 | T2 07/12 |
| S3 | Tổng kết tuần | Công việc · Trung bình | Mỗi tuần T6 · 16:30 (lập lịch cứng) | 0:45 | | T6 20/11 |

Lần thật được sinh tới hết T4 23/12 (14 ngày sau hôm nay); từ T5 24/12 là lần dự kiến. Các lần đáng chú ý:

| Lần | Trạng thái | Ghi chú |
|---|---|---|
| S1 · T2 07/12 | Chưa xong, **lần bỏ lỡ** | Nằm lại ở T2, không hiện ké. Hiện ở page xem ngày đã qua 07/12 |
| S1 · T3 08/12, T4 09/12 | Hoàn thành | Bản ghi ở mục 7 |
| S1 · 30/11 – 06/12 | Hoàn thành | Không có bản ghi |
| S2 · T2 07/12 | Hoàn thành | Lần đầu tiên, việc người dùng bật lặp |
| S2 · T4 09/12 | Chưa xong | Timebox 18:30–19:00, ngoài giờ làm |
| S3 · T6 27/11 | Hoàn thành | |
| S3 · T6 04/12 | Chưa xong, **việc dở** | Lần kế tiếp (11/12) chưa tới ngày gốc nên vẫn hiện ké ở Hôm nay; instance không bao giờ trôi vào Drift. Timebox 16:30–17:15 đã qua, giữ làm dấu vết |
| S3 · T6 11/12 | Chưa xong | Timebox 16:30–17:15 |

## 6. Việc

Thời gian theo mục 7, timebox theo mục 8. "Thực tế" là tổng mọi bản ghi của việc, kể cả bản ghi ở ngày khác.

### 6.1 Việc có ngày dự định trong tuần

| Mã | Tiêu đề | Channel | Ưu tiên | Ngày dự định · trạng thái | Kế hoạch | Thực tế | Hạn chót | Mục tiêu | Khác |
|---|---|---|---|---|---|---|---|---|---|
| V01 | Gửi báo giá cho anh Tuấn | Công việc | Cao | T2 07/12 · chưa xong (**việc dở**) | 0:30 | 0:00 | | | Số ngày bị hoãn tới hôm nay là 3; hết T5 chưa xong thì 00:00 T6 11/12 trôi vào Nháp |
| V02 | Lập dàn ý hồ sơ thầu | Công việc | Trung bình | T2 07/12 · Hoàn thành 10:40 | 1:00 | 1:10 | | MT1 | Timebox 09:30–10:40 |
| V03 | Gửi bản vẽ màn giỏ hàng cho Hoa Sen | Dự án Hoa Sen | Cao | T3 08/12 · Hoàn thành 15:10 | 1:30 | 1:40 | | MT4 | Timebox 13:30–15:10 |
| V04 | Đóng tiền điện tháng 12 | Cá nhân | Trung bình | T3 08/12 · Hoàn thành 20:10 | 0:15 | không có bản ghi | | | Tổng kết tính Kế hoạch thay Thực tế |
| V05 | Viết đề xuất kỹ thuật cho hồ sơ thầu | Công việc | Cao | T4 09/12 · chưa xong | 2:00 | 1:20 | | MT1 | Timebox 10:15–12:15 (agent đặt). 3 bước, có ghi chú, nhật ký ở mục 15. Việc dùng cho màn Tập trung, widget nổi, popup Thời gian thực tế |
| V06 | Sửa luồng đăng ký theo góp ý | Dự án Hoa Sen | Trung bình | T4 09/12 · chưa xong | 1:00 | 0:00 | | | Timebox 13:30–14:30 kéo lúc 10:38, **chưa đồng bộ** (↻), chồng giờ với E3. Ghi chú: "Góp ý của chị Lan gửi qua email ngày 07/12." |
| V07 | Chuẩn bị slide họp quý | Công việc | Trung bình | T4 09/12 · chưa xong | 1:00 | 0:00 | | | 3 bước, một bước không có Kế hoạch |
| V08 | Mua quà sinh nhật mẹ | Cá nhân | Thấp | T4 09/12 · chưa xong | 0:30 | 0:00 | T6 11/12 (chỉ ngày) | | |
| V09 | Gọi điện đặt lịch khám răng | Cá nhân | Trung bình | T4 09/12 · Hoàn thành 08:30 | 0:15 | không có bản ghi | | | |
| V10 | Duyệt bản vẽ màn thanh toán | Dự án Hoa Sen | Trung bình | T4 09/12 · Hoàn thành 10:05 | 0:30 | 0:25 | | MT4 | |
| V11 | Chốt danh sách nhà cung cấp | Công việc | Cao | T5 10/12 · chưa xong | 1:00 | 0:00 | | MT1 | |
| V12 | Sửa lỗi hiển thị trên iPhone SE | Dự án Hoa Sen | Trung bình | T5 10/12 · chưa xong | 1:00 | 0:00 | | | Agent dời từ T4 lúc 07:31 hôm nay (C1) |
| V13 | Nộp hồ sơ dự thầu | Công việc | Gấp | T6 11/12 · chưa xong | 0:30 | 0:00 | T6 11/12 17:00 | MT1 | |
| V14 | Gửi lại hoá đơn cho kế toán | Công việc | Trung bình | T6 11/12 · chưa xong | 0:15 | 0:00 | T3 08/12 (chỉ ngày) | | **Quá hạn** nhưng không hiện ké, vì có ngày dự định sau hôm nay |
| V15 | Dọn tủ quần áo | Cá nhân | Thấp | T7 12/12 · chưa xong | 1:00 | 0:00 | | | Ngày ngoài lịch làm việc |
| V16 | Lên thực đơn tuần sau | Cá nhân | Trung bình | CN 13/12 · chưa xong | 0:30 | 0:00 | | | |

### 6.2 Việc trong Drift (Lưu trữ)

Mỗi ngăn liệt kê theo thứ tự hiện trong ngăn. "Vào ngăn" là thời điểm vào ngăn; "Giữ lại" là lần Keep gần nhất. Với hai giá trị này, không việc nào đang tới lượt được hỏi Giữ lại / Cho qua.

| Ngăn | Mã | Tiêu đề | Channel | Ưu tiên | Kế hoạch | Hạn chót | Vào ngăn · Giữ lại | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Nháp | V19 | Viết bài chia sẻ về hệ thống thiết kế | Công việc | Trung bình | 1:30 | | T7 05/12 00:00 | Xếp T3 01/12, **trôi vào Drift** lúc 00:00 T7 05/12 |
| Nháp | V18 | Gia hạn tên miền hoasen.vn | Dự án Hoa Sen | Cao | 0:15 | T4 09/12 17:00 | T7 05/12 10:30 | **Việc tới hạn** hôm nay, hiện ké ở Hôm nay với `Hạn 17:00` |
| Nháp | V21 | Thay pin điều khiển máy lạnh | Cá nhân | Thấp | 0:15 | | CN 06/12 09:12 | Ghi bằng Thêm việc nhanh |
| Nháp | V20 | Tìm hiểu bảo hiểm sức khoẻ cho bố mẹ | Cá nhân | Trung bình | 0:30 | | T3 08/12 21:05 | Ghi bằng Thêm việc nhanh |
| 1–2 tuần tới | V23 | Đặt lịch bảo dưỡng xe máy | Cá nhân | Trung bình | 0:15 | | T2 07/12 08:15 | |
| 1–2 tuần tới | V22 | Cập nhật hồ sơ năng lực với dự án Hoa Sen | Dự án Hoa Sen | Trung bình | 2:00 | | T2 07/12 20:20 | Agent chuyển từ Nháp (C2), vào cuối ngăn |
| Tháng tới | V24 | Học khoá Figma nâng cao | Công việc | Trung bình | 3:00 | | 02/11 · 16/11 | |
| Tháng tới | V17 | Nộp tờ khai thuế TNCN | Cá nhân | Gấp | 1:00 | T3 08/12 (chỉ ngày) | 20/11 · 23/11 | **Quá hạn**, hiện ké ở Hôm nay với tag Quá hạn |
| Quý tới | V25 | Lên kế hoạch đào tạo nhóm thiết kế | Công việc | Cao | 2:00 | | 30/10 · 23/11 | |
| Năm tới | V26 | Học lấy bằng lái ô tô | Cá nhân | Trung bình | 1:00 | | 03/10 · 07/12 | Giữ lại ở C2 |
| Một ngày nào đó | V27 | Viết sách về nghề thiết kế | Cá nhân | Thấp | 0:30 | | 15/09 · 30/11 | |
| Một ngày nào đó | V28 | Chạy bán marathon | Sức khoẻ | Trung bình | 0:30 | | 01/11 · 30/11 | |

Sáu ngăn đều có việc. Page "Lưu trữ trống" bỏ cả bảng này; page "ngăn trống" bỏ việc của một ngăn, ví dụ Quý tới (chỉ có V25).

### 6.3 Việc trong thùng rác

Mới xoá ở trên. "Còn n ngày" tính tới hôm nay theo FR-VIEC-52: xoá hôm nay là còn 30 ngày.

| Mã | Tiêu đề | Channel | Ngày xoá | Còn | Trước khi xoá | Ai xoá |
|---|---|---|---|---|---|---|
| V30 | In tài liệu họp quý | Công việc | T3 08/12 11:00 | 29 ngày | Đã xếp T3 08/12 (khôi phục thì thành việc dở) | Người dùng |
| V29 | Đăng ký lớp vẽ màu nước | Cá nhân | T2 07/12 20:20 | 28 ngày | Lưu trữ · Tháng tới, vào ngăn 12/10 | Agent, người dùng chọn Cho qua (C2) |
| V31 | Mua cuốn Nhà giả kim | Cá nhân | T6 20/11 | 11 ngày | Lưu trữ · Một ngày nào đó | Người dùng |
| V32 | Đăng ký lớp yoga buổi tối | Sức khoẻ | T5 12/11 | 3 ngày | Lưu trữ · Nháp | Người dùng |

### 6.4 Việc của các tuần trước

Chỉ những việc file này nhắc tới.

| Mã | Tiêu đề | Channel | Ngày · trạng thái | Kế hoạch | Thực tế | Mục tiêu |
|---|---|---|---|---|---|---|
| V33 | Thiết kế màn đăng nhập | Dự án Hoa Sen | T5 26/11 · Hoàn thành | 2:00 | 2:30 | MT4 |
| V34 | Thiết kế màn danh sách sản phẩm | Dự án Hoa Sen | T3 01/12 · Hoàn thành | 3:00 | 3:20 | MT4 |

Cùng S1 (30/11 – 06/12, Hoàn thành), S3 (27/11 Hoàn thành, 04/12 việc dở) và V19 (xếp T3 01/12, đã trôi vào Drift).

### 6.5 Subtask (bước)

| Việc | Bước | Xong | Kế hoạch | Thực tế |
|---|---|---|---|---|
| V05 | Đọc yêu cầu của bên mời thầu | Xong | 0:45 | 0:50 |
| V05 | Viết phần kiến trúc | | 0:45 | 0:00 |
| V05 | Viết phần tiến độ | | 0:30 | 0:00 |
| V07 | Lấy số liệu quý 4 | Xong | không có | 0:00 |
| V07 | Dựng 10 slide chính | | 0:45 | 0:00 |
| V07 | Tập trình bày một lần | | 0:15 | 0:00 |

Ghi chú của V05: "Bản PDF, tối đa 20 trang. Mẫu trình bày ở thư mục Hồ sơ thầu Q1/2027 trên Google Drive của công ty."

## 7. Bản ghi thời gian

| Việc | Bước | Ngày | Giờ | Thời lượng |
|---|---|---|---|---|
| V33 | | T5 26/11 | 09:00–11:30 | 2:30 |
| V34 | | T2 30/11 | 14:00–16:00 | 2:00 |
| V34 | | T3 01/12 | 09:30–10:50 | 1:20 |
| V02 | | T2 07/12 | 09:30–10:40 | 1:10 |
| V05 | | T2 07/12 | 16:00–16:30 | 0:30 |
| S2 · 07/12 | | T2 07/12 | 18:30–19:05 | 0:35 |
| S1 · 08/12 | | T3 08/12 | 09:15–09:40 | 0:25 |
| V03 | | T3 08/12 | 13:30–15:10 | 1:40 |
| V05 | Đọc yêu cầu của bên mời thầu | T3 08/12 | 15:30–16:20 | 0:50 |
| S1 · 09/12 | | T4 09/12 | 09:15–09:40 | 0:25 |
| V10 | | T4 09/12 | 09:40–10:05 | 0:25 |

Popup Thời gian thực tế của V05: nhóm mức việc (T2 07/12 16:00–16:30, tổng 0:30) và nhóm "Đọc yêu cầu của bên mời thầu" (T3 08/12 15:30–16:20, tổng 0:50). Trạng thái chưa có bản ghi: V07.

## 8. Timebox

Timebox đã đặt (trên giao diện là khung giờ). Mọi bản ghi ở mục 7 đến từ bấm giờ, nên mỗi lần bấm ▶ đều tạo hoặc kéo dài một timebox theo FR-BL-31, 32: tạo từ lúc bấm, dài bằng Kế hoạch; chạy quá cuối thì dài theo; xong việc thì kết thúc lúc xong. Mọi timebox đã đặt đã có trên lịch Snow Rise của Google, trừ V06.

| Việc | Ngày | Giờ | Ai đặt | Ghi chú |
|---|---|---|---|---|
| S3 · 04/12 | T6 04/12 | 16:30–17:15 | Lập lịch cứng | Đã qua, việc chưa xong |
| V02 | T2 07/12 | 09:30–10:40 | ▶ lúc 09:30 | Bấm giờ quá cuối khối, xong lúc 10:40 |
| V05 | T2 07/12 | 16:00–18:00 | ▶ lúc 16:00 | Dừng bấm giờ 16:30 không cắt khối. Dời sang T3 lúc 18:05, khối đã qua nên giữ làm dấu vết |
| S2 · 07/12 | T2 07/12 | 18:30–19:05 | Lập lịch cứng | Bấm giờ quá cuối khối, xong lúc 19:05 |
| S1 · 08/12 | T3 08/12 | 09:15–09:40 | ▶ lúc 09:15 | Xong lúc 09:40 |
| V03 | T3 08/12 | 13:30–15:10 | ▶ lúc 13:30 | Bấm giờ quá cuối khối, xong lúc 15:10 |
| V05 | T3 08/12 | 15:30–17:30 | ▶ trên bước lúc 15:30 | Dời sang T4 lúc 17:45, khối đã qua nên giữ |
| S1 · 09/12 | T4 09/12 | 09:15–09:40 | ▶ lúc 09:15 | Xong lúc 09:40 |
| V10 | T4 09/12 | 09:40–10:05 | ▶ lúc 09:40 | Xong lúc 10:05 |
| V05 | T4 09/12 | 10:15–12:15 | Agent (C1) | Bây giờ (10:40) nằm trong khối này. Bấm giờ lúc 10:15 thì giữ nguyên khối |
| V06 | T4 09/12 | 13:30–14:30 | Người dùng kéo lúc 10:38 | **Chưa đồng bộ**: lần đẩy ngay sau khi kéo gặp Google lỗi tạm thời, lượt đồng bộ 5 phút kế tiếp chưa tới. Chồng giờ với E3 |
| S2 · 09/12 | T4 09/12 | 18:30–19:00 | Lập lịch cứng | Ngoài giờ làm |
| S3 · 11/12 | T6 11/12 | 16:30–17:15 | Lập lịch cứng | |
| S2 · 11/12 | T6 11/12 | 18:30–19:00 | Lập lịch cứng | |

S2 và S3 các tuần sau cũng có timebox theo giờ cố định.

**Timebox tạm** tính theo FR-BL-28 từ dữ liệu trên. Chỉ vẽ trên lịch, nền mờ chấm chấm.

| Ngày | Việc · giờ tạm |
|---|---|
| T4 09/12 (từ 10:40) | V07 15:00–16:00, V08 16:00–16:30. Các khe 12:15–13:15 bận (E2), 13:15–13:30 quá ngắn |
| T5 10/12 | S1 09:15–09:45, V11 11:00–12:00 (khe 09:45–10:00 quá ngắn, 10:00–11:00 bận E4), V12 12:00–13:00 |
| T6 11/12 | S1 09:15–09:45, V13 09:45–10:15, V14 10:15–10:30 |
| T7 12/12 | S1 09:00–09:30, V15 09:30–10:30 |
| CN 13/12 | S1 09:00–09:30, V16 09:30–10:00 |

## 9. Từng màn hiện ra gì

### 9.1 Hôm nay, Thứ Tư 09/12

Danh sách hôm nay, theo thứ tự hiện:

| # | Việc | Dấu hiệu trên dòng |
|---|---|---|
| | **Chưa xong** | |
| 1 | Tổng kết tuần (S3 · 04/12) | Hiện ké, việc dở, biểu tượng lặp. Không có nhãn số ngày |
| 2 | V01 Gửi báo giá cho anh Tuấn | Hiện ké, việc dở |
| 3 | V17 Nộp tờ khai thuế TNCN | Hiện ké, tag Quá hạn, nhãn "Lưu trữ · Tháng tới", không có ▶ và Thực tế |
| 4 | V18 Gia hạn tên miền hoasen.vn | Hiện ké, `Hạn 17:00`, nhãn "Lưu trữ · Nháp", không có ▶ và Thực tế |
| 5 | V05 Viết đề xuất kỹ thuật cho hồ sơ thầu | Giờ 10:15 |
| 6 | V06 Sửa luồng đăng ký theo góp ý | Giờ 13:30 |
| 7 | V07 Chuẩn bị slide họp quý | |
| 8 | V08 Mua quà sinh nhật mẹ | |
| 9 | Chạy bộ (S2 · 09/12) | Giờ 18:30, biểu tượng lặp |
| | **Đã xong** (mới xong ở trên) | |
| 10 | V10 Duyệt bản vẽ màn thanh toán | |
| 11 | Xem lại hộp thư (S1 · 09/12) | Biểu tượng lặp |
| 12 | V09 Gọi điện đặt lịch khám răng | |

| Trạng thái | Tổng ở thanh thêm việc | Thanh tiến độ |
|---|---|---|
| Mặc định | `08:45 / 01:05` | 3 trên 12 việc |
| Đang bấm giờ: V05 bấm giờ từ 10:15 ở mức việc, bây giờ 10:40. Dòng V05 có ⏸, Thực tế 1:45 / Kế hoạch 2:00; widget nổi hiện `1:45:00 / 2:00` | `08:45 / 01:30` | 3 trên 12 |
| Vượt kế hoạch: như trên nhưng bây giờ 11:00. V05 Thực tế 2:05 / 2:00 | `08:45 / 01:50` | 3 trên 12 |
| Lọc `#Cá nhân +2 ×` (Cá nhân, Dự án Hoa Sen, Sức khoẻ): còn V17, V18, V06, V08, S2 · 09/12, V09, V10 | `04:00 / 00:40` | 2 trên 7 |
| Ẩn việc đã xong: chỉ còn dòng 1–9 | `08:45 / 01:05` | 3 trên 12 (việc đã ẩn vẫn tính) |

Cách tính mặc định: Kế hoạch là tổng 12 dòng. Thực tế là bản ghi thuộc 09/12 của S1 (0:25) và V10 (0:25), cộng Kế hoạch của V09 (0:15) vì V09 xong mà chưa có bản ghi. Bản ghi T2, T3 của V05 không tính vào hôm nay.

Page "Lọc không có việc": hôm nay channel nào cũng có việc, nên dùng ngày mai (T5 10/12) với `#Sức khoẻ ×`.

### 9.2 Ngày khác ở Hôm nay và cột của Bảng

| Ngày | Danh sách | Tổng | Ghi chú |
|---|---|---|---|
| T2 07/12 (đã qua) | Chưa xong: V01, Xem lại hộp thư (S1, lần bỏ lỡ). Đã xong: Chạy bộ (S2), V02 | `02:30 / 01:45` | Mờ một bậc. Bản ghi T2 của V05 không tính, vì V05 không còn ở ngày này |
| T3 08/12 (hôm qua) | Đã xong: V04, V03, Xem lại hộp thư (S1). Không có việc chưa xong | `02:15 / 02:20` | Thanh tiến độ đầy |
| T4 09/12 (hôm nay) | Mục 9.1 | `08:45 / 01:05` | Cột hôm nay có việc hiện ké |
| T5 10/12 (ngày mai) | Xem lại hộp thư (S1), V11, V12 | `02:30` | Thực tế bằng 0 nên chỉ hiện Kế hoạch |
| T6 11/12 | Xem lại hộp thư (S1), V13, V14 (tag Quá hạn), Tổng kết tuần (S3) 16:30, Chạy bộ (S2) 18:30 | `02:30` | |
| T7 12/12 | Xem lại hộp thư (S1), V15 | `01:30` | Ngày ngoài lịch làm việc |
| CN 13/12 | Xem lại hộp thư (S1), V16 | `01:00` | |

Cột mục tiêu khi xem T2 07/12 vẫn hiện MT1, MT2, MT3, MT4 (MT4 hoàn thành sau ngày đó).

### 9.3 Lịch

Kiểu xem Ngày, T4 09/12: E1 09:00–09:15; S1 09:15–09:40 và V10 09:40–10:05 (việc đã xong, hiện mờ khi bật "Việc đã hoàn thành" ở menu Hiện lịch); V05 10:15–12:15; E2 12:15–13:15; V06 13:30–14:30 (↻) chia cột với E3 14:00–15:00; timebox tạm V07 15:00–16:00, V08 16:00–16:30; S2 18:30–19:00 trong phần tô nhạt ngoài giờ làm; vạch bây giờ ở 10:40.

Kiểu xem Tuần: thêm E6 ở dải cả ngày của T7; T5 có E4, không có E5 (đã từ chối); timebox đã đặt và timebox tạm theo mục 8.

### 9.4 Tab Mục tiêu, tuần 07 – 13/12

| Card | Việc chưa xong | Việc xong trong tuần (mờ, ở dưới) |
|---|---|---|
| MT1 · 4:30 / 2:30 | V05, V11, V13 | V02 |
| MT2 · 4:00 / 0:35 | Chạy bộ 09/12 (chỉ hiện lần gần nhất từ hôm nay, FR-MT-22; các lần sau vẫn tính vào tổng) | Chạy bộ 07/12 |
| MT3 · `--:-- / --:--` | | |
| MT4 (Hoàn thành) · 7:00 / 7:55 | | V03, V10 |

Tuần 14 – 20/12 có MT1, MT2, MT3 (chưa hoàn thành) và MT5. Tuần 30/11 – 06/12 có MT1 và MT4; MT2, MT3 chưa tới tuần bắt đầu. Footer popup MT1 ở tuần này: T2 1:40, T3 0:50, các ngày khác 0:00 (đang bấm giờ: T4 0:25).

### 9.5 Tìm kiếm

| Gõ | Kết quả |
|---|---|
| `ban ve` (không dấu) | V03 Gửi bản vẽ màn giỏ hàng cho Hoa Sen, V10 Duyệt bản vẽ màn thanh toán |
| `hoa sen` | V03, V22 Cập nhật hồ sơ năng lực với dự án Hoa Sen |
| `khách sạn` | Không có kết quả |

### 9.6 Popup Thêm việc

Mở từ màn Hôm nay, T4 09/12. Chip mặc định theo [`viec.md`](../docs/product/features/viec.md) mục 3.1:

| Chip | Mặc định | Vì sao |
|---|---|---|
| Ngày | Hôm nay | Mở từ Hôm nay |
| Kế hoạch | 30p | Tiêu đề không trùng việc nào |
| Channel | Cá nhân | Việc tạo gần nhất bằng popup Thêm việc là V20 (Thêm việc nhanh, T3 08/12 21:05), channel Cá nhân |
| Mục tiêu | trống | |
| Ưu tiên | Trung bình | |

| Trường hợp | Tiêu đề đang gõ | Chip khác mặc định |
|---|---|---|
| Đang gõ, không trùng | Đặt bàn ăn tối thứ Bảy (chưa lưu, không có mã V) | không |
| Trùng tiêu đề | Viết bài chia sẻ về hệ thống thiết kế | Kế hoạch 1g30, Channel Công việc, theo V19 |

Dropdown Mục tiêu: Đang thực hiện MT1, MT2; Mới tạo MT3, MT5; Đã hoàn thành MT4; rồi "Bỏ chọn". Dropdown Ngày: lịch tháng 12/2026, ngày 01–08/12 không chọn được.

## 10. Sự kiện Google

| Lịch trên Google | Màu | Được chọn |
|---|---|---|
| minhanh.tran@gmail.com (lịch chính) | #039BE5 | Có |
| Gia đình | #E67C73 | Có |
| Ngày lễ ở Việt Nam | #0B8043 | Không |

Lịch Snow Rise do app tạo trên tài khoản này, chứa timebox đã đặt.

| Mã | Sự kiện | Khi nào | Lịch | Nơi hoặc link | Ghi chú |
|---|---|---|---|---|---|
| E1 | Họp đầu ngày | T2–T6, 09:00–09:15 | Lịch chính | meet.google.com/xvk-pqrt-mno | Lặp trên Google |
| E2 | Ăn trưa với Hà | T4 09/12, 12:15–13:15 | Lịch chính | Quán Bếp Nhà, 12 Lê Thánh Tôn, Quận 1 | |
| E3 | Phỏng vấn ứng viên thiết kế | T4 09/12, 14:00–15:00 | Lịch chính | meet.google.com/hza-wmbe-rtc | Chồng giờ với timebox V06 |
| E4 | Họp tiến độ với Hoa Sen | T5 10/12, 10:00–11:00 | Lịch chính | meet.google.com/qde-npsl-ufa | |
| E5 | Hội thảo nội bộ | T5 10/12, 15:00–16:00 | Lịch chính | | Đã từ chối: không hiện, không phải giờ bận |
| E6 | Sinh nhật mẹ | T7 12/12, cả ngày | Gia đình | | Dải cả ngày |
| E7 | Khám răng | T2 14/12, 08:00–08:30 | Gia đình | Nha khoa Nụ Cười, 45 Nguyễn Trãi, Quận 5 | |

## 11. Lưu trữ

Mục 6.2. Tab Lưu trữ ở thanh bên dùng cùng dữ liệu. Lọc Ưu tiên Gấp chỉ còn V17; lọc `#Sức khoẻ ×` chỉ còn V28 ở Một ngày nào đó.

## 12. Thùng rác

Mục 6.3. Bấm V30 thì mở popup Chi tiết việc chỉ đọc: `#Công việc`, ngày 08/12, Kế hoạch 0:30, Thực tế `--:--`, không bước, ghi chú "In 12 bộ, đóng gáy lò xo cho buổi họp quý."; lịch sử "Bạn tạo việc · 07/12 09:10", "Bạn đặt ngày 08/12 · 07/12 09:10", "Bạn chuyển vào thùng rác · 08/12 11:00".

Bấm Khôi phục ở V30 thì V30 rời danh sách (về việc dở vì 08/12 đã qua, FR-VIEC-51), còn V29, V31, V32; toast "Đã khôi phục «In tài liệu họp quý»".

## 13. Agent

**Giới hạn dùng và độ đầy** (hover vòng ở ô chat, khi đang mở C1): "Cuộc này đầy 42%"; 5 giờ: 80% · làm mới 14:30; 7 ngày: 35% · làm mới T2 14/12. Dropdown model "Mặc định", effort "Trung bình". Phiên bản Claude Code ở Cài đặt › Agent: 2.1.0 (số mẫu; phiên bản tối thiểu chưa chốt).

### 13.1 Cuộc trò chuyện

Danh sách ☰ › Cuộc trò chuyện, mới ở trên theo tin cuối:

| Mã | Tiêu đề | Tin cuối | Cách tạo |
|---|---|---|---|
| C1 | Kế hoạch sáng · T4 9/12 | T4 09/12 07:31 | Lịch chạy L1 |
| C2 | Dọn Lưu trữ | T3 08/12 21:10 | Người dùng bấm câu gợi ý "Dọn Lưu trữ" lúc T2 07/12 20:15, tối T3 nói tiếp |
| C3 | Tổng kết tuần vừa rồi giúp mình, rồi cùng mình lên kế hoạch | CN 06/12 20:05 | Bấm Nhắc cuối tuần lúc 20:00; tiêu đề là 60 ký tự đầu của lời nhắn |
| C4 | Dọn Lưu trữ · T6 4/12 | T6 04/12 16:00 | Lịch chạy L2, lỗi |

**C1 · Kế hoạch sáng · T4 9/12**

- Tin gửi theo lịch: "Lập kế hoạch hôm nay giúp mình."
- ▸ Đã xem 3 nguồn
- Agent: "Hôm nay khá kín: họp đầu ngày 09:00, ăn trưa với Hà 12:15, phỏng vấn 14:00. Mình đặt khung giờ 10:15–12:15 cho đề xuất kỹ thuật, vì bạn thường tập trung tốt nhất trước trưa. «Sửa lỗi hiển thị trên iPhone SE» mình chuyển sang mai để hôm nay vừa giờ làm."
- Đã thay đổi:
  - «Viết đề xuất kỹ thuật cho hồ sơ thầu» Hôm nay → T4 9/12 · 10:15–12:15
  - «Sửa lỗi hiển thị trên iPhone SE» Hôm nay → T5 10/12

**C2 · Dọn Lưu trữ** (T2 07/12 20:15)

- Người dùng: "Dọn Lưu trữ"
- ▸ Đã xem 1 nguồn
- Agent hỏi: "«Đăng ký lớp vẽ màu nước» nằm ở Tháng tới từ 12/10. Bạn giữ lại hay cho qua?" [Giữ lại] [Cho qua] → người dùng chọn Cho qua.
- Agent hỏi: "«Học lấy bằng lái ô tô» nằm ở Năm tới từ 03/10. Bạn giữ lại hay cho qua?" [Giữ lại] [Cho qua] → người dùng chọn Giữ lại.
- Agent: "Mình chuyển thêm «Cập nhật hồ sơ năng lực với dự án Hoa Sen» sang 1–2 tuần tới, vì phần giao diện cho Hoa Sen sắp bàn giao."
- Đã thay đổi:
  - «Đăng ký lớp vẽ màu nước» Lưu trữ · Tháng tới → Thùng rác
  - «Học lấy bằng lái ô tô» Giữ lại
  - «Cập nhật hồ sơ năng lực với dự án Hoa Sen» Lưu trữ · Nháp → Lưu trữ · 1–2 tuần tới
- T3 08/12 21:05, người dùng nói tiếp: "Mỗi sáng ngày làm việc, lập kế hoạch giúp mình lúc 07:30."
- Agent: "Mình đặt lịch như dưới, bạn xem rồi bấm Tạo lịch nhé." Khối đề xuất lịch chạy: Kế hoạch sáng · T2–T6 · 07:30 · "Lập kế hoạch hôm nay giúp mình." · Mặc định · Trung bình · [Tạo lịch] [Không] → người dùng bấm Tạo lịch lúc 21:10, khối ghi "Đã tạo lịch". Đây là cách L1 ra đời, nên lần chạy đầu của L1 là sáng T4 09/12.

**C3 · Tổng kết tuần** (CN 06/12 20:00)

- Lời nhắn app gửi thay người dùng (FR-TB-15): "Tổng kết tuần vừa rồi giúp mình, rồi cùng mình lên kế hoạch tuần tới."
- ▸ Đã xem 4 nguồn
- Agent: "Tuần 30/11 – 06/12 phần lớn thời gian dành cho Hoa Sen. Màn danh sách sản phẩm mất hơn Kế hoạch 20 phút, đúng nhịp quen của bạn ở dự án này. Hồ sơ thầu nộp Thứ Sáu 11/12, nên mình xếp đề xuất kỹ thuật vào Thứ Hai và việc nộp hồ sơ vào Thứ Sáu."
- Đã thay đổi:
  - «Viết đề xuất kỹ thuật cho hồ sơ thầu» Lưu trữ · Nháp → T2 7/12
  - «Nộp hồ sơ dự thầu» Lưu trữ · Nháp → T6 11/12

**C4 · Dọn Lưu trữ · T6 4/12**

- Tin gửi theo lịch: "Dọn Lưu trữ giúp mình."
- Dòng lỗi: "Hết giới hạn dùng tới 18:00" kèm Thử lại. Không có khối Đã thay đổi.

Chữ trong khối Đã thay đổi theo mẫu của [`agent.md`](../docs/product/features/agent.md) mục 2; dòng Giữ lại là nhãn làm việc.

### 13.2 Lịch chạy

| Mã | Tên | Lặp | Lời nhắn | Model · effort | Công tắc | Lần gần nhất | Lần kế tiếp |
|---|---|---|---|---|---|---|---|
| L1 | Kế hoạch sáng | T2–T6 · 07:30 | Lập kế hoạch hôm nay giúp mình. | Mặc định · Trung bình | Bật | T4 09/12 07:30 · Xong (C1) | T5 10/12 07:30 |
| L2 | Dọn Lưu trữ | T6 · 16:00 | Dọn Lưu trữ giúp mình. | Mặc định · Trung bình | Tắt (người dùng tắt T6 04/12 18:30) | T6 04/12 16:00 · Lỗi (C4) | Không có, đang tắt |

L1 tạo T3 08/12 21:10 trong C2. L2 tạo T5 03/12, nên lần chạy duy nhất là T6 04/12.

### 13.3 Ghi nhớ

Mới sửa ở trên.

| Mã | Ghi nhớ | Tác giả | Sửa lần cuối |
|---|---|---|---|
| G2 | Việc thiết kế của Dự án Hoa Sen thường mất hơn Kế hoạch khoảng 15–20%. | Agent | CN 06/12 |
| G1 | Bạn tập trung tốt nhất trước 12:00; việc cần viết nhiều nên xếp buổi sáng. | Agent | T6 04/12 |
| G3 | Thứ Bảy và Chủ Nhật chỉ xếp việc của Cá nhân và Sức khoẻ. | Người dùng | T2 30/11 |

G2 khớp V33 và V34: Kế hoạch 5:00, Thực tế 5:50.

## 14. Cài đặt

| Mục | Giá trị |
|---|---|
| Chung | Giao diện Sáng; Mở vào màn Hôm nay; Ẩn việc đã xong ở Hôm nay tắt |
| Lịch | Giờ làm 09:00–18:00; đã kết nối `minhanh.tran@gmail.com`; ba lịch như mục 10 |
| Channel | Mục 3 |
| Thông báo | Mặc định của khuôn test mục 6 |
| Agent | Đạt, Claude Code 2.1.0; công tắc tắt mọi lịch chạy chưa bật, nên L1 vẫn chạy |
| Windows | Tự khởi động bật; phím Thêm việc nhanh Ctrl+Alt+N; phím bấm giờ Ctrl+Alt+Space |
| Tập trung | Mặc định: vào màn Tập trung khi bấm ▶; nghỉ 5 phút; hiện việc đang bấm giờ khi rời Snow Rise; tiếng chuông bật |
| Dữ liệu | Thư mục `C:\Users\minhanh\Documents\Snow Rise\Sao lưu`. Bảy bản sao lưu, mới ở trên: T4 09/12 07:02, T3 08/12 07:05, T2 07/12 07:01, CN 06/12 09:40, T7 05/12 10:12, T6 04/12 07:03, T5 03/12 07:04 |
| Thùng rác | Mục 6.3 |
| Cập nhật | Snow Rise 1.0.0; khi có bản mới là 1.0.1 |

## 15. Nhật ký hoạt động

Chữ từng dòng là nhãn làm việc theo ví dụ của glossary (**Nhật ký hoạt động**), chưa chốt.

**V05 Viết đề xuất kỹ thuật cho hồ sơ thầu**

| Khi | Dòng | Tác nhân |
|---|---|---|
| T6 04/12 17:20 | Tạo việc ở Lưu trữ · Nháp | Người dùng |
| CN 06/12 20:04 | Dời sang Thứ Hai | Agent (C3) |
| T2 07/12 18:05 | Dời sang Thứ Ba | Người dùng |
| T3 08/12 17:45 | Dời sang Thứ Tư | Người dùng |
| T4 09/12 07:31 | Đặt khung giờ 10:15–12:15 | Agent (C1) |

Hai khung giờ do bấm giờ tạo ở T2, T3 (mục 8) đã qua lúc dời nên được giữ. V05 có ngày dự định hôm nay nên không phải việc dở.

**V19 Viết bài chia sẻ về hệ thống thiết kế**

| Khi | Dòng | Tác nhân |
|---|---|---|
| T3 01/12 08:50 | Tạo việc ở Thứ Ba | Người dùng |
| T7 05/12 00:00 | Trôi vào Lưu trữ | Hệ thống |

**V12 Sửa lỗi hiển thị trên iPhone SE:** T2 07/12 10:05 tạo việc ở Thứ Tư (người dùng); T4 09/12 07:31 dời sang Thứ Năm (agent, C1).
