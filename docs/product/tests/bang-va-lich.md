# Test case nhóm Bảng và Lịch

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#51), sửa theo #17 (#58), sửa theo #22 (#76), sửa TC-BL-01 đến 04, 53, 54 và bước 1 của TC-BL-29 theo #74 (#79); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); thêm TC-BL-61, 62 theo #110 (#148); sửa theo kết quả prototype #115, #116 và #123

Test case cho [`features/bang-va-lich.md`](../features/bang-va-lich.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Hai mặc định của khuôn hay dùng ở đây:

- ngày làm việc là ngày lịch 00:00–24:00, không có mốc đầu ngày ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md));
- giờ làm 09:00–18:00, áp cho mọi ngày.

Test case không ghi đồng hồ thì dùng "Đồng hồ: T3 08/12/2026 09:00". Google Calendar chưa kết nối, trừ test case ghi khác; khi đó không có gì được ghi lên Google.

Lịch tuần tham chiếu để tra nhanh: T2 07/12, T3 08/12, T4 09/12, T5 10/12, T6 11/12, T7 12/12, CN 13/12/2026. Với hôm nay là 08/12: "Hôm qua" là 07/12, "Ngày mai" là 09/12, "Tuần này" là 07–13/12. Các mốc khác: T2 30/11, T5 03/12, T6 04/12, CN 06/12, T2 14/12, T3 22/12, T4 23/12, T2 28/12/2026; CN 01/11/2026; T6 01/01/2027; T2 01/02/2027.

Quy ước: giờ của timebox ghi `bắt đầu–kết thúc`. "Khối tạm" là block của timebox tạm (nền chấm chấm); "block" không nói gì thêm là block của timebox đã đặt (nền đặc). Lần lặp sinh tới hết 22/12 (14 ngày sau hôm nay); từ 23/12 là lần dự kiến.

Bước nào kiểm một điểm suy ra của `bang-va-lich.md` mục 7 thì Ghi chú nêu số của điểm đó.

---

## 1. Ngày làm việc và giờ làm

#### TC-BL-01 · Sang ngày mới lúc 00:00, không có mốc đầu ngày

| | |
|---|---|
| Truy về | FR-BL-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:50. Màn Hôm nay đang mở |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, chưa xong, Kế hoạch 30p. B "Gửi hợp đồng" xếp T4 09/12, hạn chót 08/12 (chỉ có ngày) |
| Ghi chú | Bước 4 theo [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md) (#17, thay "bản ghi qua đêm thuộc ngày bắt đầu" của ADR-0017). Trôi vào Drift, sinh lần, purge lúc 00:00: TC-BL-50 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A, rồi Esc | Timer của A chạy từ 23:50. Danh sách 08/12 có A; không có B (ngày dự định 09/12, sau hôm nay; điểm 54) |
| 2 | Đồng hồ tới 23:59 | Màn vẫn ở 08/12 |
| 3 | Đồng hồ tới T4 09/12/2026 00:00 | Màn sang 09/12, nhãn "Hôm nay". A hiện ké (việc dở), ngày dự định vẫn 08/12. B là việc của hôm nay, có tag "Quá hạn" |
| 4 | Đồng hồ tới 00:10. Bấm ⏸ trên A | Hai bản ghi của A: 23:50–00:00 thuộc 08/12 và 00:00–00:10 thuộc 09/12. Tổng Thực tế của 09/12 có 00:10 của A (A hiện ké). Bấm ‹ xem 08/12: Thực tế có 00:10 |
| 5 | Mở Cài đặt, xem mục Lịch và các mục khác | Mục Lịch có một thanh trượt giờ làm; không có chỗ chọn ngày làm việc hay giờ làm từng thứ. Không có cài đặt mốc đầu ngày ở bất kỳ mục nào |

#### TC-BL-02 · Onboarding chọn giờ làm, giờ làm áp cho mọi ngày

| | |
|---|---|
| Truy về | FR-BL-02 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa có hồ sơ, đang ở màn Chọn giờ làm việc của onboarding |
| Ghi chú | Màn Chọn giờ làm việc đứng sau màn Giới thiệu, chọn sẵn 08:00–18:00 (#22, FR-OB-11, điểm 35); thanh trượt kiểm ở TC-OB-08, 09 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn khoảng 08:30–17:30, đi tiếp tới hết onboarding | Vào màn Hôm nay |
| 2 | Mở Cài đặt › Lịch | Thanh trượt giờ làm ở 08:30–17:30. Không có chỗ chọn ngày làm việc hay giờ làm từng thứ |
| 3 | Mở màn Lịch, kiểu xem Tuần | Cả bảy cột, kể cả T7 12/12 và CN 13/12, tô nhạt 00:00–08:30 và 17:30–24:00 |

#### TC-BL-03 · Đổi giờ làm ở Cài đặt thì mọi ngày theo ngay

| | |
|---|---|
| Truy về | FR-BL-02, FR-BL-18, FR-BL-28, FR-CD-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Dọn kho" xếp T4 09/12, Kế hoạch 30p, chưa có timebox |
| Ghi chú | Sửa ở #79: thay "giờ làm riêng của một thứ, bỏ giờ riêng", vì #74 bỏ giờ làm riêng từng thứ. Bước 4: điểm 35 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Lịch, kéo đầu trái thanh trượt tới 10:00, đầu phải tới 19:00 | Giờ làm 10:00–19:00, lưu ngay khi thả tay |
| 2 | Mở màn Lịch, kiểu xem Tuần | Cả bảy cột, kể cả T7 và CN, tô nhạt 00:00–10:00 và 19:00–24:00. A có khối tạm 09/12 10:00–10:30 |
| 3 | Mở lại Cài đặt › Lịch, đưa giờ làm về 09:00–18:00. Mở lại màn Lịch | Mọi cột tô nhạt 00:00–09:00 và 18:00–24:00. Khối tạm của A là 09:00–09:30 |
| 4 | Kéo khối tạm của A thả vào T4 20:00 | A có timebox đã đặt 09/12 20:00–20:30, ngày dự định vẫn 09/12. Không có cảnh báo, thao tác không bị chặn |

#### TC-BL-04 · Giờ làm không hợp lệ thì không lưu (bỏ)

Bỏ ở #79: Cài đặt › Lịch chỉnh giờ làm bằng thanh trượt hai đầu, không có ô chọn giờ nên không có giá trị sai (#74). Giới hạn của thanh (tối thiểu 15 phút, 00:00–24:00) kiểm ở TC-OB-08, 09 và TC-CD-09.

## 2. Bảng: cuộn và header

#### TC-BL-05 · Mở Bảng thì hôm nay ở cột đầu; đi giữa các ngày bằng header

| | |
|---|---|
| Truy về | FR-BL-03, FR-BL-04 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN |
| Dữ liệu | Thêm: K "Gọi nhà cung cấp" (channel Công việc) xếp T5 10/12, chưa xong |
| Ghi chú | Bước 5: điểm 9; cuộn bằng touchpad ở TC-BL-06. Bước 9: thoát Tập trung là quay lại màn trước, như FR-HN-04 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Bảng từ thanh điều hướng | Cột đầu là T3 08/12, nhãn "Hôm nay". Không có "Quay lại hôm nay". Các cột tiếp theo là 09/12, 10/12…; T7 12/12 và CN 13/12 là cột như mọi ngày |
| 2 | Bấm › | Cột đầu 09/12, nhãn "Ngày mai". Có "Quay lại hôm nay" |
| 3 | Bấm ‹ hai lần | Cột đầu 07/12, nhãn "Hôm qua" |
| 4 | Bấm ‹ | Cột đầu CN 06/12, nhãn `06/12` |
| 5 | Cuộn ngang về trước bằng bánh xe chuột tới khi cột đầu thuộc tháng 11/2026, rồi dừng | Cột cũ tải dần, liền mạch, không có chỗ trống hay ngắt trang. Khi dừng, mép trái khung khớp mép trái một cột; nhãn là ngày của cột đó |
| 6 | Bấm "Quay lại hôm nay" | Cột đầu 08/12, nhãn "Hôm nay"; "Quay lại hôm nay" ẩn |
| 7 | Bấm nhãn, chọn 25/12/2026 | Cột đầu 25/12, nhãn `25/12` |
| 8 | Sang màn Hôm nay, rồi quay lại Bảng từ thanh điều hướng | Cột đầu 08/12 |
| 9 | Bấm › hai lần (cột đầu 10/12). Lọc channel "Công việc". Chọn K, bấm F; rồi Esc | Màn Tập trung mở với K; K xếp 08/12. Thoát Tập trung thì Bảng hiện lại như lúc rời: cột đầu 10/12, vẫn đang lọc "Công việc" |

#### TC-BL-06 · Cuộn bằng touchpad dừng khớp mép cột

| | |
|---|---|
| Truy về | FR-BL-03 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Máy có touchpad. Đồng hồ thật |
| Ghi chú | Thủ công vì cần cử chỉ touchpad thật. Điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, vuốt ngang hai ngón một đoạn ngắn rồi thả | Bảng trôi rồi dừng với mép trái khung khớp mép trái một cột; nhãn đúng ngày của cột đó |
| 2 | Vuốt nhanh, dài về phía sau | Cột tải dần, không giật, không có chỗ trống; khi dừng vẫn khớp mép trái một cột |
| 3 | Vuốt rồi dừng tay khi một cột đang lộ quá nửa ở mép trái | Bảng không dừng giữa cột: dừng khớp mép trái của một cột |

#### TC-BL-07 · Sang ngày mới khi Bảng đang mở

| | |
|---|---|
| Truy về | FR-BL-05, FR-BL-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:58. Màn Bảng đang mở, cột đầu 08/12 |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, chưa xong. B "Họp nhóm" xếp T5 10/12, chưa xong |
| Ghi chú | Điểm 10. Bước 9: popup đang mở giữ nguyên, kể cả ngày trong popup (FR-BL-05) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T4 09/12/2026 00:00 | Bảng dời: cột đầu 09/12, nhãn "Hôm nay". A hiện ké ở đầu cột 09/12 |
| 2 | Bấm ‹ | Cột đầu 08/12, nhãn "Hôm qua", cột mờ (ngày đã qua). A không có ở cột 08/12 |
| 3 | Bấm › ba lần | Cột đầu T6 11/12, nhãn `11/12` |
| 4 | Đồng hồ tới T5 10/12/2026 00:00 | Cột đầu vẫn 11/12; nhãn thành "Ngày mai" |
| 5 | Bấm "Quay lại hôm nay" (cột đầu 10/12). Đồng hồ tới 10/12 23:59. Bắt đầu kéo B, giữ chuột | B đang được kéo |
| 6 | Đồng hồ tới T6 11/12/2026 00:00, vẫn giữ chuột | Bảng chưa dời: cột đầu vẫn 10/12 |
| 7 | Thả B vào cột T7 12/12 | B xếp 12/12, có toast Hoàn tác. Sau khi thả, Bảng dời: cột đầu 11/12, nhãn "Hôm nay" |
| 8 | Đồng hồ tới 11/12 23:59. Bấm ra chỗ trống để bỏ chọn, rồi bấm N, gõ tiêu đề "Mua quà" | Không còn việc hay cột nào đang chọn. Popup Thêm việc mở, chip Ngày 11/12 (hôm nay) |
| 9 | Đồng hồ tới T7 12/12/2026 00:00 | Popup vẫn mở, tiêu đề "Mua quà" còn nguyên, chip Ngày vẫn 11/12. Sau khi đóng popup, cột đầu là 12/12 |

## 3. Bảng: cột

#### TC-BL-08 · Một cột: thứ và ngày, tiến độ, tổng, hai nhóm

| | |
|---|---|
| Truy về | FR-BL-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 08/12: C "Viết báo cáo" Kế hoạch 1g30, chưa xong. D "Đọc email" Kế hoạch 30p, Hoàn thành 08/12 08:30, không có bản ghi. E "Gửi hoá đơn" Kế hoạch 15p, Hoàn thành 08/12 08:50, bản ghi 08:40–08:50. 09/12: A "Họp nhóm" Kế hoạch 1g, B "Đọc tài liệu" Kế hoạch 30p, chưa xong. 10/12: không có việc |
| Ghi chú | Tổng 08/12: Kế hoạch 90 + 30 + 15 = 135 phút; Thực tế 30 (D xong, không có bản ghi) + 10 (bản ghi của E) = 40 phút. Bước 3: điểm 48. Bước 4–5: điểm 57 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, xem cột 08/12 | Từ trên xuống: "Thứ Ba", `08/12`; thanh tiến độ đầy 2/3; `+ Thêm việc` kèm `02:15 / 00:40`; nhóm chưa xong: C; nhóm đã xong (mờ): E rồi D |
| 2 | Xem cột 09/12 | Thanh tiến độ hiện, chưa đầy (0/2). Tổng chỉ có Kế hoạch `01:30` |
| 3 | Xem cột 10/12 | Không có thanh tiến độ. `+ Thêm việc` hiện, tổng vẫn hiện (Kế hoạch `00:00`). Không có việc |
| 4 | Không hover, xem dòng C ở cột 08/12 | C là việc chưa xong đầu tiên của cột hôm nay nhưng không có ▶ |
| 5 | Hover dòng C, rồi dòng A, rồi đưa chuột ra | Khi hover, dòng đang hover có ▶; đưa chuột ra thì ▶ ẩn ở cả hai dòng |
| 6 | Bấm `+ Thêm việc` ở cột 10/12 | Popup Thêm việc mở, ngày 10/12 |
| 7 | Nhập "Gọi nhà cung cấp", lưu | Việc nằm cuối nhóm chưa xong của cột 10/12. Thanh tiến độ hiện (0/1). Tổng `00:30` |
| 8 | Bấm ô xong của C | C lên đầu nhóm đã xong: C, E, D. Thanh 3/3. Tổng `02:15 / 02:10` |

#### TC-BL-09 · Cột hôm nay là danh sách hôm nay; mỗi việc một dòng trên Bảng

| | |
|---|---|
| Truy về | FR-BL-07 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, chưa xong. P "Gọi khách hàng" xếp T2 07/12, chưa xong (việc dở). Q "Nộp thuế" xếp 07/12, Hoàn thành 07/12. F "Báo giá" xếp T5 10/12, hạn chót 08/12, Kế hoạch 30p. G "Gia hạn tên miền" ở Nháp, hạn chót 07/12. I "Họp nhóm" xếp 10/12. Series hằng ngày S "Đọc sách" bắt đầu 07/12: lần 07/12 chưa xong, các lần 08/12 tới 22/12 chưa xong. Việc tạo theo thứ tự ghi ở đây; mỗi lần của S đứng cuối danh sách ngày gốc của nó |
| Ghi chú | Lần 07/12 của S là lần bỏ lỡ, không hiện ké nên vẫn ở cột 07/12. Bước 1: thứ tự hiện ké theo FR-HN-14 (P và G cùng mốc 07/12, P tạo trước); F có ngày dự định sau hôm nay nên không hiện ké (điểm 54). Bước 3, 4: cột 07/12 và 10/12 có thể nằm ngoài khung nên cuộn tới. Bước 6: điểm 12. Bước 7: điểm 54 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay, ghi lại hai nhóm và thứ tự | Nhóm chưa xong: P, G (hiện ké), rồi A, lần 08/12 của S. Không có F |
| 2 | Mở Bảng, xem cột 08/12 | Cùng các việc, cùng thứ tự, cùng hai nhóm như bước 1. G có nhãn "Lưu trữ · Nháp" |
| 3 | Bấm ‹ (cột đầu 07/12), xem cột 07/12 | Nhóm chưa xong: lần 07/12 của S. Nhóm đã xong: Q. Không có P |
| 4 | Bấm "Quay lại hôm nay" (cột đầu 08/12), xem cột 10/12 | F, I và lần 10/12 của S |
| 5 | Kéo P xuống ngay dưới A trong cột 08/12 | P xếp 08/12, nằm ngay dưới A. Không có toast. Nhật ký của P có dòng "Xếp vào hôm nay" |
| 6 | Bấm Kế hoạch trên dòng G ở cột 08/12, chọn 45p | G có Kế hoạch 45p, xếp 08/12, rời Nháp, giữ vị trí, không còn nhãn "Lưu trữ · Nháp". Không có toast |
| 7 | Kéo G từ cột 08/12 thả vào cuối nhóm chưa xong của cột 10/12 | G xếp 10/12, có toast Hoàn tác. G rời cột 08/12. Cột 10/12: F, I, lần 10/12 của S, G; G có tag "Quá hạn"; tổng của cột 10/12 tính G |
| 8 | Mở màn Hôm nay | Thứ tự giống hệt cột 08/12 của Bảng sau bước 7: A, P, lần 08/12 của S. Không có G, F |

## 4. Bảng: kéo thả

#### TC-BL-10 · Kéo trong cột, sang cột khác và sang tuần sau

| | |
|---|---|
| Truy về | FR-BL-08, FR-BL-23 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 09/12: A "Soạn đề xuất" (Kế hoạch 30p, timebox đã đặt 09/12 14:00–14:30), B "Đọc tài liệu", C "Gọi đối tác", theo thứ tự đó, chưa xong. 08/12: E "Trả lời email" chưa xong; Đ "Đọc tin" đã xong. 10/12: F "Họp nhóm", G "Viết tài liệu", theo thứ tự đó |
| Ghi chú | Số ngày bị hoãn đếm lại: TC-BL-57 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo C lên trên A trong cột 09/12 | Cột 09/12: C, A, B. Ngày dự định không đổi. Không có toast |
| 2 | Kéo A sang cột 10/12, thả giữa F và G | A xếp 10/12; cột 10/12: F, A, G. Timebox 09/12 14:00–14:30 bị gỡ. Có toast Hoàn tác. Nhật ký của A có dòng dời sang 10/12 |
| 3 | Bấm Hoàn tác trên toast | A về 09/12; cột 09/12: C, A, B. A lại có timebox 09/12 14:00–14:30 |
| 4 | Kéo B sang cột 08/12, thả lên nhóm đã xong (trên Đ) | B xếp 08/12, nằm cuối nhóm chưa xong: E, B. Nhóm đã xong vẫn chỉ có Đ. Có toast Hoàn tác |
| 5 | Kéo C sang phải, giữ ở mép phải của Bảng | Bảng tự cuộn sang các ngày sau |
| 6 | Khi cột T3 15/12 hiện, thả C vào cột đó | C xếp 15/12. Có toast Hoàn tác |

#### TC-BL-11 · Kéo từ Bảng ra thanh bên

| | |
|---|---|
| Truy về | FR-BL-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Soạn hợp đồng" xếp T5 10/12, Kế hoạch 45p. B "Đọc tài liệu" xếp T4 09/12. C "Thiết kế logo" xếp 09/12. Series hằng tuần W "Báo cáo tuần" vào Thứ Tư: lần 09/12. Mục tiêu M "Ra mắt bản thử" của tuần này, Đang thực hiện |
| Ghi chú | Bước 2: tab Lịch ở Bảng luôn là hôm nay (FR-BL-22) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lịch ở thanh bên | Tab hiện lịch 08/12 |
| 2 | Kéo A từ cột 10/12 thả vào 14:00 của tab Lịch | A xếp 08/12, có timebox đã đặt 08/12 14:00–14:45; Kế hoạch vẫn 45p. Có toast Hoàn tác. A rời cột 10/12, nằm trong cột 08/12 |
| 3 | Mở tab Lưu trữ, kéo B thả vào ngăn Nháp đang mở | B ở Nháp, đúng chỗ thả; B rời cột 09/12 |
| 4 | Kéo lần 09/12 của W vào tab Lưu trữ | Không nhận: lần vẫn ở cột 09/12, không vào Drift |
| 5 | Mở tab Mục tiêu, kéo C lên card M | C gắn mục tiêu M. C vẫn xếp 09/12, giữ vị trí trong cột. Không có toast |

#### TC-BL-12 · Thả từ thanh bên vào một cột

| | |
|---|---|
| Truy về | FR-BL-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 10/12: E "Họp nhóm", F "Viết tài liệu", theo thứ tự đó. R "Học Rust" ở ngăn Tháng tới, vị trí thứ hai. S "Báo giá khách A" xếp T3 15/12. T "Viết thông cáo" ở Nháp, gắn mục tiêu M (Đang thực hiện) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lưu trữ, kéo R vào cột 10/12, thả giữa E và F | R xếp 10/12; cột 10/12: E, R, F. R rời Drift. Có toast Hoàn tác |
| 2 | Bấm Hoàn tác | R về ngăn Tháng tới, vị trí thứ hai. Cột 10/12: E, F |
| 3 | Mở tab Tìm kiếm, tìm "Báo giá", kéo S vào đầu cột 09/12 | S xếp 09/12, đầu nhóm chưa xong. Có toast Hoàn tác |
| 4 | Mở tab Mục tiêu, kéo T từ M vào cột 11/12 | T xếp 11/12, rời Nháp, vẫn gắn M. Có toast Hoàn tác |

## 5. Bảng: phím

#### TC-BL-13 · Đi giữa việc và cột bằng phím mũi tên

| | |
|---|---|
| Truy về | FR-BL-10, A11Y-01 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 07/12: Q "Nộp thuế" đã xong. 08/12: A, B, C chưa xong theo thứ tự đó; Đ đã xong. 09/12: E1, E2, E3 chưa xong theo thứ tự đó. 10/12: không có việc |
| Ghi chú | Bước 6: điểm 11. Cột 07/12 nhận chọn bằng phím vì ngày đã qua vẫn thao tác được (FR-BL-11) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, chưa chọn gì, bấm N | Popup Thêm việc mở, ngày 08/12. Esc |
| 2 | Bấm vào B. Bấm ↓ hai lần, rồi ↑ | B được chọn, viền chọn thấy rõ. ↓ lần lượt chọn C, rồi Đ ở nhóm đã xong. ↑ về C |
| 3 | Bấm → | E3 được chọn (cùng vị trí thứ ba) |
| 4 | Bấm ←, rồi ← | ← đầu về C. ← thứ hai sang cột 07/12: Q được chọn (cột ngắn hơn nên chọn việc cuối) |
| 5 | Bấm → hai lần | Lần lượt A (cùng vị trí đầu với Q), rồi E1 |
| 6 | Bấm → | Cột 10/12 trống: chính cột 10/12 được chọn, thấy rõ. Bấm N thì popup Thêm việc mở với ngày 10/12. Esc |
| 7 | Bấm → liên tục tới cột cuối đang thấy, rồi → thêm một lần | Bảng tự cuộn để cột kế tiếp hiện; cột đó (hay việc của nó) được chọn |
| 8 | Bấm Alt+→, rồi Alt+← | Không có tác dụng: chọn, vị trí và ngày của mọi việc giữ nguyên |

#### TC-BL-14 · Phím Alt, N, Space, T, D, F trên Bảng

| | |
|---|---|
| Truy về | FR-BL-10 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | P "Gọi khách hàng" xếp T2 07/12, chưa xong (hiện ké ở cột 08/12). Q "Nộp thuế" xếp 07/12, Hoàn thành 07/12. A, B xếp 08/12, chưa xong, theo thứ tự đó. H "Họp nhóm" và K "Sửa slide" xếp T5 10/12 |
| Ghi chú | Bước 3: Alt+↑ trên việc thường chỉ đổi chỗ. Bước 4–6: điểm 5, 7. Bước 7: việc bỏ xong ở ngày đã qua thành việc dở nên hiện ké (FR-BL-07, FR-VIEC-18) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn P ở cột 08/12, bấm Alt+↓ | Cột 08/12: A, P, B. P xếp 08/12. Không có toast |
| 2 | Bấm Ctrl+Z | P về 07/12, lại hiện ké: P, A, B |
| 3 | Chọn B, bấm Alt+↑ | Cột 08/12: P, B, A. A, B vẫn xếp 08/12; P vẫn xếp 07/12, hiện ké, không có dòng "Xếp vào hôm nay". Không có toast |
| 4 | Bấm ‹ (cột đầu 07/12). Chọn Q ở cột 07/12, bấm N | Không có tác dụng: không có popup |
| 5 | Bấm Space | Không có tác dụng: Q vẫn Hoàn thành |
| 6 | Bấm T, rồi D | Không có tác dụng: Q vẫn Hoàn thành ở 07/12 |
| 7 | Bấm ô xong của Q | Q bỏ xong, Đã xếp 07/12. Q rời cột 07/12 và hiện ké ở cột 08/12 |
| 8 | Bấm "Quay lại hôm nay". Chọn H ở cột 10/12, bấm T | H xếp 08/12, rời cột 10/12, nằm trong cột 08/12. Có toast Hoàn tác |
| 9 | Chọn K, bấm D | K ở cuối Nháp, rời cột 10/12. Có toast Hoàn tác |
| 10 | Chọn B, bấm Space | B Hoàn thành, đầu nhóm đã xong của cột 08/12 |
| 11 | Chọn A, bấm F | Timer của A chạy; màn Tập trung mở với A |

## 6. Ngày đã qua

Ngày đã qua hiện mờ, giữ layout, và nhận việc thả vào để log ([ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)).

#### TC-BL-15 · Ngày đã qua hiện mờ, giữ layout, không mở Thêm việc

| | |
|---|---|
| Truy về | FR-BL-11, FR-BL-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Q "Nộp thuế" xếp T2 07/12, Kế hoạch 30p, Hoàn thành 07/12 16:00, không có bản ghi, timebox đã đặt 07/12 15:00–15:30 |
| Ghi chú | Bước 2, 5–8: điểm 5. Bước 4: block timebox của ngày đã qua cũng mờ (điểm 55). Thay quy tắc ẩn `+ Thêm việc` của #15 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, bấm ‹ | Cột 07/12 mờ một bậc: thứ, ngày, thanh tiến độ, dòng Q. `+ Thêm việc` vẫn hiện nhưng bị disable; tổng `00:30 / 00:30` vẫn hiện. Cột 08/12 trở đi không mờ |
| 2 | Bấm `+ Thêm việc` của cột 07/12 | Không có popup |
| 3 | Mở màn Hôm nay, bấm ‹ | Danh sách 07/12 mờ. `+ Thêm việc` hiện nhưng bị disable; bấm hay bấm N đều không mở popup |
| 4 | Mở màn Lịch, kiểu xem Tuần | Cột T2 07/12 mờ, block của Q mờ. Cột 08/12 không mờ |
| 5 | Ở cột 07/12, kéo một khoảng 10:00–11:00 | Không có popup, không có việc mới |
| 6 | Bấm vào giờ trống 13:00 của cột 07/12 | Không có popup |
| 7 | Đổi sang kiểu xem Ngày, bấm ‹ (ngày neo 07/12), bấm N | Không có tác dụng |
| 8 | Đổi sang kiểu xem Tháng. Hover ô 07/12, rồi ô 08/12 | Ô 07/12 mờ, không có nút `+`. Ô 08/12 có nút `+` |
| 9 | Mở tab Hôm nay ở thanh bên, bấm ‹ | Tab hiện 07/12, mờ một bậc |

#### TC-BL-16 · Việc và timebox ở ngày đã qua vẫn thao tác được

| | |
|---|---|
| Truy về | FR-BL-11, FR-BL-12, FR-BL-13, FR-BL-27 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T5 10/12/2026 09:00 (07, 08, 09/12 là ngày đã qua) |
| Dữ liệu | Q "Nộp thuế" xếp T2 07/12, Kế hoạch 30p, Hoàn thành 07/12 16:00, timebox đã đặt 07/12 15:00–15:30. U "Gửi báo cáo" xếp 07/12, Kế hoạch 30p, Hoàn thành 07/12 11:00. V "Họp khách" xếp T4 09/12, Kế hoạch 1g, Hoàn thành 09/12 11:00, timebox đã đặt 09/12 10:00–11:00. Series hằng ngày S "Đọc sách": lần 07/12 chưa xong (lần bỏ lỡ), các lần 08, 09, 10/12 |
| Ghi chú | Bước 5: FR-VIEC-18. Bước 8: thả vào một giờ của ngày đã qua thì thời điểm hoàn thành là cuối timebox (FR-BL-12); kéo một timebox sang thì timebox giữ độ dài (điểm 51). Bước 6, 7: kéo hay co timebox của việc đã xong trong cùng ngày thì thời điểm hoàn thành không đổi (điểm 43). Bước 10: điểm 56 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, cuộn để cột đầu là 07/12 | Cột 07/12 mờ. Nhóm chưa xong: lần 07/12 của S. Nhóm đã xong: Q, U |
| 2 | Kéo U lên trên Q | Nhóm đã xong: U, Q. Ngày dự định và trạng thái không đổi |
| 3 | Mở Chi tiết việc của U, đổi tiêu đề thành "Gửi báo cáo tháng", Esc | Tiêu đề được lưu; U vẫn Hoàn thành ở 07/12 |
| 4 | Bấm ô xong của U | U bỏ xong, Đã xếp 07/12, là việc dở: rời cột 07/12, hiện ké ở cột 10/12 |
| 5 | Bấm ô xong của lần 07/12 của S | Lần đó Hoàn thành, ngày dự định 10/12, ngày gốc vẫn 07/12. Nó rời cột 07/12, vào nhóm đã xong của cột 10/12 |
| 6 | Mở màn Lịch, kiểu xem Tuần (07–13/12). Kéo thân block của Q từ 15:00 tới 10:00 | Q có timebox 07/12 10:00–10:30. Q vẫn Hoàn thành ở 07/12, thời điểm hoàn thành vẫn 16:00 |
| 7 | Co mép dưới block của Q tới 10:45 | Timebox 07/12 10:00–10:45. Kế hoạch của Q là 45p. Thời điểm hoàn thành vẫn 16:00 |
| 8 | Kéo thân block của Q sang T3 08/12, thả vào 14:00 | Q vẫn Hoàn thành, ngày dự định 08/12, thời điểm hoàn thành 08/12 14:45. Timebox 08/12 14:00–14:45. Có toast Hoàn tác |
| 9 | Kéo thân block của Q sang T6 11/12, thả vào 09:00 | Q thành Đã xếp, chưa xong, ở 11/12; timebox 11/12 09:00–09:45, nền đặc, không mờ. Có toast Hoàn tác |
| 10 | Bấm block của V, bấm Delete | Timebox của V bị gỡ. Có toast Hoàn tác. V vẫn Hoàn thành ở 09/12, không vào thùng rác |

#### TC-BL-17 · Thả việc vào ngày đã qua thì việc Hoàn thành ở ngày đó

| | |
|---|---|
| Truy về | FR-BL-12, FR-BL-21, FR-BL-24, FR-BL-30 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Gọi ngân hàng" xếp T5 10/12, Kế hoạch 30p, chưa có timebox đã đặt. Q "Nộp thuế" xếp T2 07/12, Kế hoạch 30p, Hoàn thành 07/12 16:00, không có bản ghi. Series hằng tuần W "Báo cáo tuần" vào Thứ Tư, Kế hoạch 30p: lần 09/12. X "Soạn đề xuất" xếp T4 09/12, Kế hoạch 1g, timebox đã đặt 09/12 13:00–14:00. Y "Viết tổng kết" xếp 08/12, Kế hoạch 2g, chưa có timebox đã đặt |
| Ghi chú | Bước 1: điểm 3, 6. Bước 4, 6: cùng 23:59 thì việc thả sau ở trên (điểm 49). Bước 4: điểm 53. Bước 6: điểm 50. Thả vào giờ từ tab Lưu trữ: TC-VIEC-80. Thả vào danh sách màn Hôm nay khi xem ngày đã qua: TC-HN-17. Ô Tháng: TC-BL-47 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng. Kéo A từ cột 10/12 tới mép trái, giữ cho tới khi Bảng tự cuộn và cột 07/12 hiện; thả vào nhóm chưa xong của cột 07/12 | A Hoàn thành, ngày dự định 07/12, thời điểm hoàn thành 07/12 23:59. A nằm trong nhóm đã xong, trên Q. A không có bản ghi thời gian. Tổng cột 07/12 từ `00:30 / 00:30` thành `01:00 / 01:00`. Có toast Hoàn tác. Nhật ký của A có dòng đổi ngày (10/12 → 07/12) và dòng xong. A không có trong danh sách hôm nay |
| 2 | Bấm Hoàn tác | A chưa xong, xếp 10/12, đúng chỗ cũ. Tổng cột 07/12 về `00:30 / 00:30` |
| 3 | Kéo lần 09/12 của W sang cột 07/12 | Lần đó Hoàn thành ở 07/12, thời điểm hoàn thành 23:59; vẫn thuộc W, ngày gốc 09/12. Có toast Hoàn tác |
| 4 | Mở màn Lịch, kiểu xem Tuần. Mở tab Hôm nay, bấm ‹ (tab hiện 07/12). Kéo block của X thả vào danh sách của tab | X Hoàn thành ở 07/12, thời điểm hoàn thành 23:59. Timebox 09/12 13:00–14:00 bị gỡ. Trong nhóm đã xong của 07/12, X nằm trên W (cùng 23:59, X thả sau). Có toast Hoàn tác |
| 5 | Kéo khối tạm của A (10/12 09:00–09:30) sang cột T2 07/12, thả vào 11:00 | A có timebox đã đặt 07/12 11:00–11:30. A Hoàn thành ở 07/12, thời điểm hoàn thành 11:30. Trong nhóm đã xong của 07/12, A nằm dưới Q (16:00). Có toast Hoàn tác |
| 6 | Ở tab Hôm nay, bấm › (tab hiện 08/12). Kéo Y thả vào cột T2 07/12, 23:30 | Y có timebox đã đặt 07/12 23:30–08/12 01:30 (dài bằng Kế hoạch 2g; phần sau 00:00 vẽ ở đầu cột 08/12). Y Hoàn thành ở 07/12, thời điểm hoàn thành 07/12 23:59, không phải 01:30. Nhóm đã xong của 07/12: Y, X, W, Q, A. Có toast Hoàn tác |

#### TC-BL-18 · Kéo một việc đã xong sang ngày khác

| | |
|---|---|
| Truy về | FR-BL-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Q "Nộp thuế" xếp T2 07/12, Hoàn thành 07/12 16:00. A, B xếp 08/12, chưa xong, theo thứ tự đó. Đ "Đọc tin" xếp 08/12, Hoàn thành 08/12 08:30 |
| Ghi chú | Bước 4: điểm 2. Bước 5: điểm 7 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, bấm ‹ hai lần (cột đầu 06/12). Kéo Q từ cột 07/12 sang cột CN 06/12 | Q vẫn Hoàn thành, ngày dự định 06/12, thời điểm hoàn thành 06/12 23:59. Có toast Hoàn tác |
| 2 | Kéo Q sang cột 08/12, thả giữa A và B | Q thành Đã xếp, chưa xong, ở 08/12; cột 08/12: A, Q, B. Có toast Hoàn tác |
| 3 | Bấm Hoàn tác | Q về Hoàn thành ở 06/12, thời điểm hoàn thành 23:59 |
| 4 | Kéo Q sang cột T5 10/12 | Q thành Đã xếp, chưa xong, ở 10/12. Có toast Hoàn tác |
| 5 | Mở Chi tiết việc của Đ. Đóng; chọn Đ, bấm T, rồi D | Chip Ngày của Đ bị khoá. T và D không có tác dụng: Đ vẫn Hoàn thành ở 08/12 |

## 7. Bộ lọc channel

#### TC-BL-19 · Nút bộ lọc khi chọn một và nhiều channel

| | |
|---|---|
| Truy về | FR-BL-14 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm hai channel "Học" và "Sức khoẻ". Thứ tự channel: Công việc, Cá nhân, Học, Sức khoẻ |
| Dữ liệu | 08/12: A "Viết báo cáo" (Công việc) 1g, B "Đi chợ" (Cá nhân) 30p, C "Học Rust" (Học) 30p, chưa xong, theo thứ tự đó. D "Chạy bộ" (Sức khoẻ) 30p, Hoàn thành 08/12 08:00, không có bản ghi |
| Ghi chú | Bước 3: điểm 13. Bước 6–7: điểm 37, FR-DRIFT-19 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, xem cột 08/12 | Nút ghi `Bộ lọc`. Chưa xong: A, B, C; đã xong: D. Tổng `02:30 / 00:30`, thanh 1/4 |
| 2 | Bấm nút, chọn Sức khoẻ | Nút thành `#Sức khoẻ ×`, kèm chấm màu của Sức khoẻ. Cột chỉ còn D. Tổng `00:30 / 00:30`, thanh 1/1 |
| 3 | Chọn thêm Cá nhân, rồi Học | Nút thành `#Cá nhân +2 ×`: Cá nhân đứng đầu theo thứ tự channel, dù chọn sau Sức khoẻ. Cột: B, C; D. Tổng `01:30 / 00:30`, thanh 1/3. Không có dòng "Đang lọc · Bỏ lọc" |
| 4 | Bấm phần tên trên nút | Danh sách chọn mở, Cá nhân, Học, Sức khoẻ đang được chọn. Đóng danh sách |
| 5 | Bấm × | Nút về `Bộ lọc`. Cột: A, B, C; D, đúng thứ tự như bước 1 |
| 6 | Mở màn Lưu trữ, xem hai nút lọc trước khi chọn gì | Hai nút ghi `Channel` và `Ưu tiên`; không nút nào ghi `Bộ lọc` |
| 7 | Chọn Channel là Cá nhân, Ưu tiên là một mức bất kỳ. Bấm × ở nút Ưu tiên | Có hai nút riêng, mỗi nút một ×. Sau khi bấm, chỉ bỏ lọc Ưu tiên: nút đó ghi lại `Ưu tiên`; nút Channel vẫn lọc Cá nhân |

#### TC-BL-20 · Bộ lọc không lưu; mỗi màn một bộ lọc

| | |
|---|---|
| Truy về | FR-BL-14 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN |
| Ghi chú | Điểm 14. Bộ lọc dùng chung giữa màn và tab Lưu trữ: test của `drift.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, lọc Cá nhân | Nút dạng `#Cá nhân ×`, tên Cá nhân |
| 2 | Sang màn Lịch | Nút ghi `Bộ lọc`; Lịch không lọc |
| 3 | Lọc Công việc ở Lịch. Sang màn Hôm nay | Màn Hôm nay không lọc |
| 4 | Quay lại Bảng | Nút ghi `Bộ lọc`: bộ lọc mất khi rời màn |
| 5 | Lọc Cá nhân. Đóng cửa sổ (ẩn xuống khay), mở lại từ khay | Bảng vẫn lọc Cá nhân |
| 6 | Thoát hẳn app, mở lại, mở Bảng | Nút ghi `Bộ lọc` |

#### TC-BL-21 · Thêm và kéo việc khi Bảng đang lọc

| | |
|---|---|
| Truy về | FR-BL-14 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 09/12: A "Soạn đề xuất" (Công việc), X "Đi chợ" (Cá nhân), B "Đọc tài liệu" (Công việc), chưa xong, theo thứ tự đó. 10/12: C "Gọi đối tác" (Công việc) |
| Ghi chú | Bước 3–4: kéo khi đang lọc theo FR-DRIFT-21 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, lọc Công việc | Cột 09/12: A, B |
| 2 | Bấm `+ Thêm việc` ở cột 09/12, thêm "Mua quà" với channel Cá nhân | "Mua quà" hiện ở cuối nhóm chưa xong của cột 09/12, dù không khớp bộ lọc |
| 3 | Kéo C từ cột 10/12, thả giữa A và B | Cột 09/12 đang hiện: A, C, B, "Mua quà". Có toast Hoàn tác |
| 4 | Bấm × trên nút bộ lọc | Cột 09/12: A, C, X, B, "Mua quà". C nằm ngay sau A; X giữ vị trí |
| 5 | Lọc lại Công việc | "Mua quà" và X ẩn |

#### TC-BL-22 · Lọc trên Lịch ẩn block, hàng tạm không đổi chỗ

| | |
|---|---|
| Truy về | FR-BL-15 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 09/12: A "Viết báo cáo" (Công việc) Kế hoạch 1g, X "Đi chợ" (Cá nhân) 30p, B "Soạn đề xuất" (Công việc) 45p, chưa có timebox, theo thứ tự đó. D "Khám răng" (Cá nhân) xếp 09/12, timebox đã đặt 15:00–15:30 |
| Ghi chú | Sự kiện Google không bị lọc: TC-BL-44 (điểm 15) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Tuần | Cột 09/12: khối tạm A 09:00–10:00, X 10:00–10:30, B 10:30–11:15; block D 15:00–15:30 |
| 2 | Lọc Công việc | Khối tạm A 09:00–10:00 và B 10:30–11:15 giữ nguyên chỗ (B không dồn lên 10:00). Khối X và block D ẩn |
| 3 | Đổi sang kiểu xem Tháng | Ô 09/12 có dòng A `09:00` và B `10:30`. Không có dòng X, D |
| 4 | Bấm × trên nút bộ lọc, đổi về Tuần | Khối X và block D hiện lại, đúng giờ như bước 1 |

## 8. Lịch: kiểu xem và header

#### TC-BL-23 · Đổi kiểu xem thì giữ ngày neo

| | |
|---|---|
| Truy về | FR-BL-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Cài đặt của máy về mặc định |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, chưa xong |
| Ghi chú | Bước 1: điểm 16. Không có phím đổi kiểu xem (điểm 4), theo bảng phím ở `features/viec.md` mục 3.14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch | Kiểu xem Tuần, T2 07/12–CN 13/12, nhãn "Tuần này" |
| 2 | Đổi sang Ngày | 08/12, nhãn "Hôm nay" |
| 3 | Bấm › | 09/12, nhãn "Ngày mai" |
| 4 | Đổi sang 5 ngày | T2 07/12–T6 11/12, nhãn "Tuần này" |
| 5 | Đổi sang Tháng, rồi về Ngày | Tháng: 12/2026, "Tháng này". Ngày: 09/12 (ngày neo giữ qua các lần đổi) |
| 6 | Bấm nhãn, chọn T7 12/12. Đổi sang 5 ngày | T2 07/12–T6 11/12. Không có cột 12/12 |
| 7 | (bỏ) Mở Cài đặt, thêm Thứ Bảy vào thứ làm việc | Bỏ ở #79: ngày làm việc cố định Thứ Hai–Thứ Sáu, không có chỗ sửa (#74) |
| 8 | Đổi sang Tháng. Thoát hẳn app, mở lại, mở Lịch | Kiểu xem Tháng, 12/2026, "Tháng này" |
| 9 | Bấm › (01/2027). Sang Bảng, quay lại Lịch | Kiểu xem Tháng, 12/2026, "Tháng này": ngày neo về hôm nay, kiểu xem giữ |
| 10 | Đổi sang Tuần, bấm › (14–20/12). Mở tab Hôm nay, chọn A, bấm F; Esc | Thoát Tập trung thì Lịch hiện lại như lúc rời: Tuần, 14–20/12 |

#### TC-BL-24 · Header của Lịch: nhãn, ‹ ›, "Quay lại …", phím N

| | |
|---|---|
| Truy về | FR-BL-17 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Ghi chú | Bước 5–6, 11–12: điểm 17. Bước 9: ngày neo 01/12 vẫn thuộc tháng này. Bước 13–19: điểm 4, 5; N dùng hôm nay nếu hôm nay nằm trong khoảng đang xem, không thì ngày đầu tiên của khoảng (FR-BL-17) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, đổi sang Ngày | Nhãn "Hôm nay". Không có "Quay lại hôm nay" |
| 2 | Bấm ‹, rồi ‹ | "Hôm qua" (07/12), rồi `06/12`. Có "Quay lại hôm nay" |
| 3 | Bấm "Quay lại hôm nay". Đổi sang Tuần | "Tuần này", 07–13/12. Không có "Quay lại tuần này" |
| 4 | Bấm › | "Tuần sau", 14–20/12. Có "Quay lại tuần này" |
| 5 | Bấm › hai lần | Nhãn `28/12–03/01`; cột T2 28/12 tới CN 03/01/2027 |
| 6 | Đổi sang 5 ngày | Nhãn `28/12–01/01` |
| 7 | Bấm "Quay lại tuần này" | "Tuần này", 07–11/12 |
| 8 | Bấm ‹ | "Tuần trước", 30/11–04/12 |
| 9 | Đổi sang Tháng | "Tháng này", 12/2026 |
| 10 | Bấm ‹, rồi ‹ | "Tháng trước" (11/2026), rồi `10/2026` |
| 11 | Bấm nhãn, chọn 31/12/2026. Bấm ›, rồi › | "Tháng này"; rồi "Tháng sau" (01/2027); rồi `02/2027` |
| 12 | Đổi sang Ngày | Nhãn `28/02`: ngày neo đã kẹp vào ngày cuối tháng 02/2027 |
| 13 | Bấm "Quay lại hôm nay". Bấm N | Popup Thêm việc mở, ngày 08/12. Esc |
| 14 | Bấm › hai lần (10/12). Bấm N | Popup Thêm việc mở, ngày 10/12. Esc |
| 15 | Bấm ‹ ba lần (07/12). Bấm N | Không có tác dụng |
| 16 | Đổi sang Tuần (07–13/12, chứa hôm nay). Bấm N | Popup Thêm việc mở, ngày 08/12 (hôm nay), không phải 07/12. Esc |
| 17 | Bấm › (14–20/12). Bấm N | Popup Thêm việc mở, ngày T2 14/12 (ngày đầu của khoảng). Esc |
| 18 | Đổi sang Tháng (12/2026). Bấm N; Esc. Bấm › (01/2027). Bấm N | Ở 12/2026: popup mở với ngày 08/12. Ở 01/2027: popup mở với ngày 01/01/2027. Esc |
| 19 | Bấm ‹ hai lần (11/2026). Bấm N | Không có tác dụng: ngày đầu của khoảng là 01/11, đã qua |

#### TC-BL-25 · Sang ngày mới khi Lịch đang mở

| | |
|---|---|
| Truy về | FR-BL-17, FR-BL-18 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:58. Màn Lịch đang mở, kiểu xem Ngày, ngày neo hôm nay |
| Ghi chú | Điểm 10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T4 09/12/2026 00:00 | Lịch hiện 09/12, nhãn "Hôm nay"; vạch bây giờ ở 00:00 của 09/12 |
| 2 | Đồng hồ tới 09/12 23:58. Bấm › hai lần | Ngày neo 11/12, nhãn `11/12` |
| 3 | Đồng hồ tới T5 10/12/2026 00:00 | Ngày neo vẫn 11/12; nhãn thành "Ngày mai" |
| 4 | Bấm "Quay lại hôm nay". Đổi sang Tuần. Đồng hồ tới CN 13/12/2026 23:58 | "Tuần này", 07–13/12 |
| 5 | Đồng hồ tới T2 14/12/2026 00:00 | Lịch hiện 14–20/12, nhãn "Tuần này"; vạch bây giờ ở cột T2 14/12 |

## 9. Lịch: trục giờ

#### TC-BL-26 · Trục 00:00–24:00, ngoài giờ làm tô nhạt, vạch bây giờ, cuộn khi mở

| | |
|---|---|
| Truy về | FR-BL-18, FR-BL-19 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 15:20. Giờ riêng: Thứ Hai 08:00–17:00, Thứ Tư 10:00–19:00 |
| Dữ liệu | X "Chạy bộ" xếp T4 09/12, timebox đã đặt 09/12 01:00–01:30. Y "Soạn đề xuất" xếp 09/12, chưa có timebox đã đặt |
| Ghi chú | Bước 1, 4, 5: điểm 18. Bước 3, 6, 7: ‹ ›, "Quay lại …" và chọn ngày neo giữ vị trí cuộn (điểm 41) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần, 07–13/12) | Trục 00:00–24:00. T2 tô nhạt 00:00–08:00 và 17:00–24:00; T4 tô nhạt 00:00–10:00 và 19:00–24:00; T3, T5, T6, T7, CN tô nhạt 00:00–09:00 và 18:00–24:00. Vạch bây giờ ở cột T3 lúc 15:20, chỉ ở cột đó. Khung đã cuộn để thấy vạch |
| 2 | Cuộn lên đầu trục | Block X ở cột T4, 01:00–01:30. Không có dải "thuộc ngày hôm trước". Dải trên cùng không có X, Y |
| 3 | Bấm › (14–20/12), rồi ‹ (07–13/12) | Sau mỗi lần bấm, khung vẫn ở đầu trục (00:00): không cuộn tới đầu giờ làm, cũng không cuộn tới vạch bây giờ |
| 4 | Bấm › (14–20/12). Đổi sang 5 ngày | Hiện 14–18/12. Không có vạch bây giờ. Khung cuộn tới 08:00 (đầu giờ làm sớm nhất: Thứ Hai) |
| 5 | Đổi sang Ngày | Hiện T3 15/12. Khung cuộn tới 09:00 |
| 6 | Bấm "Quay lại hôm nay" | 08/12; vạch bây giờ ở 15:20. Khung giữ vị trí cuộn ở 09:00, không cuộn tới vạch |
| 7 | Bấm nhãn, chọn 10/12 | Hiện 10/12. Khung vẫn giữ vị trí cuộn ở 09:00 |

#### TC-BL-27 · Lưới 5 phút, timebox ngắn nhất 5 phút

| | |
|---|---|
| Truy về | FR-BL-18 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Soạn đề xuất" xếp T4 09/12, Kế hoạch 30p, timebox đã đặt 09/12 10:00–10:30 |
| Ghi chú | Điểm 19 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Lịch (Tuần), kéo thân block A xuống từng chút, chưa thả | Block nhảy theo bậc 5 phút; giờ bắt đầu luôn là bội của 5 phút |
| 2 | Thả ở một vị trí nằm giữa hai vạch 5 phút | Giờ bắt đầu là bội của 5 phút; block vẫn dài 30 phút |
| 3 | Co mép dưới của A lên hết cỡ | Block còn 5 phút, không ngắn hơn được. Kế hoạch của A là 5p |
| 4 | Ở cột T5 10/12, kéo một khoảng từ 14:00 tới 14:03, thả | Mép dưới bắt về 14:05. Popup Thêm việc mở với khoảng 14:00–14:05, Kế hoạch 5p. Esc |
| 5 | Kéo một khoảng từ 14:00 tới 15:20 | Popup mở với khoảng 14:00–15:20, Kế hoạch 1g20. Esc |

#### TC-BL-28 · Offline khi xem ngày ngoài phạm vi bản sao sự kiện

| | |
|---|---|
| Truy về | FR-BL-19, GC-08 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Google Calendar đã kết nối, đồng bộ lịch "Cá nhân". Đồng hồ thật. Gọi "tuần xa" là một tuần sau hết phạm vi bản sao (ngày đầu tháng trước tới hết 3 tháng tới), ví dụ tuần bắt đầu sau 5 tháng |
| Dữ liệu | Lịch Cá nhân có sự kiện "Họp khách" trong tuần này và "Hội thảo" trong tuần xa. Y "Chuẩn bị hội thảo" xếp vào một ngày của tuần xa, timebox đã đặt 09:00–10:00 |
| Ghi chú | Thủ công vì cần tài khoản Google thật và cắt mạng thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tắt mạng. Mở Lịch, kiểu xem Tuần, tuần này | "Họp khách" hiện (từ bản sao). Không có dòng báo |
| 2 | Bấm nhãn, chọn một ngày của tuần xa | Block Y hiện 09:00–10:00. Không có "Hội thảo". Đầu lịch có một dòng báo cần kết nối mạng để hiện sự kiện của những ngày này |
| 3 | Đổi sang Tháng | Dòng việc Y vẫn hiện; dòng báo vẫn có |
| 4 | Bật mạng. Bấm ‹ rồi › để xem lại tháng đó | Dòng báo mất; "Hội thảo" hiện |

## 10. Thanh bên của Lịch

#### TC-BL-29 · Tab Hôm nay của màn Lịch có ngày riêng

| | |
|---|---|
| Truy về | FR-BL-20, FR-BL-24, FR-BL-37 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, Kế hoạch 30p. P "Gọi khách hàng" xếp T2 07/12, chưa xong (hiện ké). Q "Nộp thuế" xếp 07/12, Hoàn thành 07/12 |
| Ghi chú | Điểm 20. Bước 8: điểm 45 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch | Thanh bên có tab Hôm nay, Mục tiêu, Lưu trữ, Tìm kiếm, Agent (chưa kết nối Claude Code nên tab Agent là khối hướng dẫn kết nối). Không có tab Lịch |
| 2 | Mở tab Hôm nay | Tab hiện 08/12: P (hiện ké) rồi A, giống danh sách ở màn Hôm nay |
| 3 | Bấm ‹ ở tab | Tab hiện 07/12: P (chưa xong), Q (đã xong). Header Lịch vẫn "Tuần này" |
| 4 | Bấm › ở header Lịch hai lần | Lịch hiện 21–27/12. Tab vẫn 07/12 |
| 5 | Chọn 10/12 ở ô chọn ngày của tab | Tab hiện 10/12. Lịch vẫn 21–27/12 |
| 6 | Sang màn Bảng, quay lại Lịch | Lịch về tuần 07–13/12. Tab Hôm nay về 08/12 |
| 7 | Kéo A từ tab Hôm nay thả vào cột T5 10/12, 11:00 | A xếp 10/12, timebox đã đặt 10/12 11:00–11:30. Có toast Hoàn tác. A rời tab (08/12) |
| 8 | Đổi sang Tháng. Mở tab Tìm kiếm, tìm "Viết báo cáo", kéo A vào ô 11/12 | A xếp 11/12. Timebox 10/12 11:00–11:30 bị gỡ. A không có timebox đã đặt mới. Có toast Hoàn tác |

#### TC-BL-30 · Kéo block ra thanh bên

| | |
|---|---|
| Truy về | FR-BL-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Soạn hợp đồng" xếp T4 09/12, Kế hoạch 1g, timebox đã đặt 09/12 14:00–15:00. B "Đọc tài liệu" xếp 09/12. Thứ tự 09/12: A, B. Mục tiêu M "Ra mắt bản thử", Đang thực hiện. Series hằng tuần W "Họp tuần" vào Thứ Tư, Vào lúc 10:00, Kế hoạch 1g: lần 09/12 có timebox 10:00–11:00 |
| Ghi chú | Điểm 21. Bước 7: điểm 46 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần), tab Hôm nay (08/12). Kéo block A thả vào danh sách của tab | A xếp 08/12, đúng chỗ thả trong danh sách. Timebox 09/12 14:00–15:00 bị gỡ. Có toast Hoàn tác |
| 2 | Bấm Hoàn tác | A về 09/12 với timebox 14:00–15:00 |
| 3 | Bấm › ở tab (09/12). Kéo block A thả xuống dưới B trong tab | Thứ tự 09/12: B, A. A vẫn xếp 09/12; timebox 14:00–15:00 giữ |
| 4 | Mở tab Mục tiêu, kéo block A lên card M | A gắn M. Timebox 14:00–15:00 giữ; A vẫn xếp 09/12 |
| 5 | Mở tab Lưu trữ, kéo block A vào ngăn Nháp | A ở Nháp. Timebox bị gỡ; block A không còn trên lịch. Có toast Hoàn tác |
| 6 | Kéo block lần 09/12 của W vào tab Lưu trữ | Không nhận. Block về chỗ cũ 10:00–11:00; lần vẫn xếp 09/12 |
| 7 | Kéo khối tạm của B (cột 09/12) vào ngăn Nháp | B ở Nháp, rời 09/12. Khối tạm của B không còn trên lịch; không có timebox nào bị gỡ. Có toast Hoàn tác |

#### TC-BL-31 · Tab Lịch ở Hôm nay, Bảng và Lưu trữ vẽ một ngày như kiểu xem Ngày

| | |
|---|---|
| Truy về | FR-BL-22, FR-BL-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Họp nhóm" xếp 08/12, timebox đã đặt 14:00–14:30. B "Trả lời email" xếp 08/12, Kế hoạch 30p, chưa có timebox. C "Soạn đề xuất" xếp T5 10/12, Kế hoạch 30p, chưa có timebox. D "Gọi đối tác" xếp T4 09/12, Kế hoạch 1g |
| Ghi chú | Ngày của tab: FR-HN-24, FR-DRIFT-10. Thả vào tab Lịch ở ngày đã qua: TC-HN-26. Bước 6: điểm 62 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, mở tab Lịch | Tab hiện 08/12: trục 00:00–24:00, tô nhạt 00:00–09:00 và 18:00–24:00, vạch bây giờ ở 09:00. Block A 14:00–14:30 nền đặc; khối tạm B 09:00–09:30 |
| 2 | Bấm › ở header Bảng hai lần (cột đầu 10/12) | Tab Lịch vẫn hiện 08/12 |
| 3 | Mở màn Hôm nay, chọn 10/12. Mở tab Lịch | Tab hiện 10/12: khối tạm C 09:00–09:30; không có vạch bây giờ |
| 4 | Mở màn Lưu trữ. Mở tab Hôm nay, bấm › (09/12). Mở tab Lịch | Tab Lịch hiện 09/12 (chung ngày với tab Hôm nay): khối tạm D 09:00–10:00 |
| 5 | Ở tab Lịch, kéo khối tạm D tới 13:00 | D có timebox đã đặt 09/12 13:00–14:00 |
| 6 | Mở Bảng (cột đầu 08/12), mở tab Lịch. Kéo block A (14:00–14:30) thả vào cột T5 10/12 | Như thả vào tab Hôm nay của 10/12: A xếp 10/12, nằm trong cột 10/12 cùng C. Timebox 08/12 14:00–14:30 (chưa diễn ra) bị gỡ; block A không còn trên tab Lịch. Có toast Hoàn tác |

## 11. Timebox đã đặt

#### TC-BL-32 · Thả việc vào một giờ thì tạo timebox đã đặt

| | |
|---|---|
| Truy về | FR-BL-24, FR-BL-23 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Soạn đề xuất" xếp 08/12, Kế hoạch 45p. B "Gọi đối tác" xếp T5 10/12, Kế hoạch 1g, timebox đã đặt 10/12 09:00–10:00. C "Đọc hợp đồng" và D "Viết blog" xếp 08/12, Kế hoạch 30p. Đ "Đọc tin" xếp 08/12, Kế hoạch 15p, Hoàn thành 08/12 08:30 |
| Ghi chú | Bước 5: giờ làm không chặn thao tác (FR-BL-02). Bước 6: điểm 8 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần), tab Hôm nay. Kéo A thả vào T3 08/12 14:00 | A có timebox đã đặt 08/12 14:00–14:45. Kế hoạch vẫn 45p; ngày dự định 08/12 |
| 2 | Kéo A từ tab Hôm nay một lần nữa, thả vào 16:00 | A có hai timebox: 14:00–14:45 và 16:00–16:45. Kế hoạch vẫn 45p |
| 3 | Mở tab Tìm kiếm, tìm "Gọi đối tác", kéo B thả vào T4 09/12 13:00 | B xếp 09/12, timebox 09/12 13:00–14:00. Timebox 10/12 09:00–10:00 bị gỡ. Có toast Hoàn tác. Kế hoạch vẫn 1g |
| 4 | Ở tab Hôm nay, kéo C thả vào 08/12 07:00 (giờ đã qua) | C có timebox 08/12 07:00–07:30; C vẫn chưa xong |
| 5 | Kéo D thả vào 08/12 20:00 | D có timebox 20:00–20:30. Không có cảnh báo |
| 6 | Kéo Đ thả vào 08/12 07:30 | Đ có timebox 07:30–07:45, hiện mờ. Đ vẫn Hoàn thành, thời điểm hoàn thành vẫn 08:30 |

#### TC-BL-33 · Kéo một khoảng giờ và bấm giờ trống

| | |
|---|---|
| Truy về | FR-BL-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | V "Viết báo cáo tuần" xếp CN 06/12, Hoàn thành, Kế hoạch 1g |
| Ghi chú | Bước 3: điểm 22. Bước 5–6: tiêu đề trùng theo FR-VIEC-70. Ngày đã qua không mở popup: TC-BL-15 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần). Ở cột T4 09/12, kéo từ 10:00 tới 11:30 | Popup Thêm việc mở với ngày 09/12, giờ 10:00–11:30, Kế hoạch 1g30 |
| 2 | Nhập "Phỏng vấn ứng viên", lưu | Việc xếp 09/12, có timebox đã đặt 10:00–11:30, Kế hoạch 1g30 |
| 3 | Bấm vào giờ trống ở cột T5 10/12, vị trí 14:37 | Popup mở với ngày 10/12, giờ bắt đầu 14:35, Kế hoạch 30p |
| 4 | Nhập "Gọi ngân hàng", lưu | Việc xếp 10/12, timebox 14:35–15:05 |
| 5 | Bấm vào giờ trống ở cột 10/12, vị trí 15:12. Nhập "Viết báo cáo tuần", lưu | Chip Kế hoạch là 1g (theo V). Việc mới có timebox 10/12 15:10–16:10 |
| 6 | Ở cột 10/12, kéo từ 16:30 tới 16:50. Nhập "Viết báo cáo tuần", lưu | Kế hoạch 20p (độ dài khoảng kéo, không theo V). Timebox 16:30–16:50 |

#### TC-BL-34 · Block của timebox đã đặt

| | |
|---|---|
| Truy về | FR-BL-26 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Cài đặt của máy về mặc định |
| Dữ liệu | A "Soạn đề xuất" (Công việc) xếp 08/12, Kế hoạch 1g, timebox đã đặt 10:00–11:00. Đ "Đọc tin" (Cá nhân) xếp 08/12, Hoàn thành 08/12 08:30, timebox đã đặt 07:00–07:30 |
| Ghi chú | Cỡ block để ẩn giờ hay tiêu đề do design chốt; test chỉ kiểm thứ tự ẩn |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Ngày | Block A nền đặc màu Công việc, có tiêu đề và `10:00–11:00`. Không có ô xong, không có ▶, kể cả khi hover |
| 2 | Co mép dưới của A dần lên tới 10:05 | Khi block nhỏ dần, giờ ẩn trước, rồi tới tiêu đề. Ở 10:00–10:05 hover block thì tiêu đề hiện |
| 3 | Xem block Đ | Block Đ hiện mờ |
| 4 | Mở menu `Hiện lịch`, tắt `Việc đã hoàn thành` | Block Đ ẩn; block A vẫn hiện |
| 5 | Bật lại | Block Đ hiện mờ |

#### TC-BL-35 · Kéo thân, co mép dưới, chọn và Delete

| | |
|---|---|
| Truy về | FR-BL-27, FR-BL-23 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Soạn đề xuất" xếp T4 09/12, Kế hoạch 1g30, timebox đã đặt 09/12 10:00–11:00 và 16:00–16:30. B "Gọi đối tác" xếp 09/12, Kế hoạch 30p, timebox đã đặt 07/12 15:00–15:20 (đã qua) và 09/12 09:00–09:30 |
| Ghi chú | Kế hoạch tính lại theo FR-VIEC-71: tổng mọi timebox của việc, kể cả timebox đã qua. Bước 7: điểm 23. Bước 8: điểm 56 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần). Co mép dưới block A 10:00 tới 11:30 | Timebox 10:00–11:30. Kế hoạch A thành 2g (90 + 30 phút) |
| 2 | Co mép dưới block đó lên tới 10:20 | Timebox 10:00–10:20. Kế hoạch A thành 50p (20 + 30 phút) |
| 3 | Co mép dưới block B 09:00 tới 09:45 | Timebox 09:00–09:45. Kế hoạch B thành 1g05 (20 + 45 phút) |
| 4 | Kéo mép trên block A 10:00 lên 09:30 | Độ dài block A không đổi (20 phút): mép trên không co được |
| 5 | Kéo thân block A 10:00 tới 13:00 | Timebox 13:00–13:20. Không có toast. Kế hoạch vẫn 50p |
| 6 | Bấm Ctrl+Z | Timebox về 10:00–10:20 |
| 7 | Bấm block A 10:00, rồi Esc | Block thành đang chọn, Chi tiết việc của A mở. Sau khi đóng popup, block vẫn đang chọn |
| 8 | Bấm Delete | Timebox 10:00–10:20 bị gỡ. Có toast Hoàn tác. A không vào thùng rác: vẫn xếp 09/12, Kế hoạch vẫn 50p, timebox 16:00–16:30 giữ |
| 9 | Bấm Hoàn tác | Timebox 10:00–10:20 trở lại |
| 10 | Kéo thân block A 10:00 sang T5 10/12, thả vào 14:00 | A xếp 10/12, timebox 10/12 14:00–14:20. Timebox 09/12 16:00–16:30 bị gỡ. Có toast Hoàn tác. Kế hoạch vẫn 50p |

#### TC-BL-36 · Timebox đã đặt ghi lên Google; timebox tạm thì không

| | |
|---|---|
| Truy về | FR-BL-24, FR-BL-27, FR-BL-28, FR-BL-29, FR-BL-33, FR-BL-34, GC-09, GC-11 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Google Calendar đã kết nối, đồng bộ lịch "Cá nhân"; lịch "Snow Rise" đã được tạo. Đồng hồ thật. "N" là ngày mai của máy test, là ngày trong lịch làm việc |
| Dữ liệu | Lịch Cá nhân: "Họp khách" ngày N 10:00–11:00 (bận); "Đi bơi" ngày N 12:00–13:00, đánh dấu Rảnh. Việc X "Soạn đề xuất" Kế hoạch 1g, Y "Đọc tài liệu" 30p, Z "Gọi đối tác" 1g, cùng xếp N, chưa có timebox, theo thứ tự đó |
| Ghi chú | Thủ công vì cần tài khoản Google thật. Bước 3: điểm 24. Bước 5: điểm 30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, tuần chứa N | Ngày N: khối tạm X 09:00–10:00, Y 11:00–11:30 (né "Họp khách"), Z 11:30–12:30 (không né "Đi bơi" vì Rảnh), Z và "Đi bơi" chia cột |
| 2 | Mở Google Calendar trên web, xem lịch Snow Rise ngày N | Không có sự kiện nào của X, Y, Z |
| 3 | Ở app, mở menu `Hiện lịch`, tắt Cá nhân | "Họp khách", "Đi bơi" ẩn. Khối tạm vẫn như bước 1 (lịch ẩn vẫn là giờ bận) |
| 4 | Bật lại Cá nhân. Kéo khối tạm X thả vào 10:00 | X có timebox đã đặt N 10:00–11:00, chia cột với "Họp khách". Không có cảnh báo. Khối tạm: Y 09:00–09:30, Z 11:00–12:00 |
| 5 | Bấm "Đồng bộ ngay". Xem Google | Lịch Snow Rise có sự kiện "Soạn đề xuất" N 10:00–11:00. Không có sự kiện của Y, Z. Trên lịch của app chỉ có một block X, không có thêm sự kiện "Soạn đề xuất" vẽ kiểu sự kiện Google |
| 6 | Kéo thân block X tới 14:00. Đồng bộ ngay | Sự kiện trên Google thành 14:00–15:00. Khối tạm: Y 09:00–09:30, Z 11:00–12:00 |
| 7 | Bấm block X, Delete. Đồng bộ ngay | Có toast Hoàn tác. Sự kiện "Soạn đề xuất" bị xoá khỏi lịch Snow Rise. X có khối tạm trở lại |

## 12. Timebox tạm

Timebox tạm là hàng suy ra từ danh sách của ngày, không lưu ([ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)).

#### TC-BL-37 · Hàng tạm của hôm nay xếp từ bây giờ và tính lại theo thao tác

| | |
|---|---|
| Truy về | FR-BL-28, FR-BL-29, FR-BL-30 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:02 |
| Dữ liệu | P "Gọi khách hàng" xếp T2 07/12, chưa xong, Kế hoạch 30p (hiện ké, đầu danh sách). Việc của 08/12, theo thứ tự: A "Trả lời email" 30p; B "Soạn đề xuất" 45p; E "Họp nhóm" 30p, timebox đã đặt 10:00–10:30; C "Viết báo cáo" 1g; F "Gọi ngân hàng" 15p; D "Đọc tài liệu" 30p. Đ "Đọc tin" Hoàn thành 08/12 08:30, timebox đã đặt 11:30–11:45 |
| Ghi chú | Bước 1: 09:02 làm tròn lên 09:05; khe 09:35–10:00 và 11:15–11:30 để trống vì F không lấp khe phía trước (điểm 25). Block của việc đã xong vẫn chiếm chỗ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Ngày | Khối tạm: A 09:05–09:35, B 10:30–11:15, C 11:45–12:45, F 12:45–13:00, D 13:00–13:30. Block E 10:00–10:30 nền đặc; block Đ 11:30–11:45 mờ. P không có khối tạm |
| 2 | Mở tab Hôm nay, xem dòng A; mở Chi tiết việc của A | Dòng A không có giờ. Chip Ngày là 08/12, không kèm giờ |
| 3 | Đồng hồ tới 09:13 | A 09:15–09:45, B 10:30–11:15, C 11:45–12:45, F 12:45–13:00, D 13:00–13:30 |
| 4 | Bấm ô xong của A ở tab Hôm nay | A không còn khối. B 09:15–10:00, C 10:30–11:30, F 11:45–12:00, D 12:00–12:30 |
| 5 | Bấm block E, Delete | Có toast Hoàn tác. E thành khối tạm: B 09:15–10:00, E 10:00–10:30, C 10:30–11:30, F 11:45–12:00, D 12:00–12:30 |
| 6 | Ở tab Hôm nay, kéo D lên trên B | D 09:15–09:45, B 09:45–10:30, E 10:30–11:00, C 11:45–12:45, F 12:45–13:00 |
| 7 | Đồng hồ tới 10:02 | D 10:05–10:35, B 10:35–11:20, E 11:45–12:15, C 12:15–13:15, F 13:15–13:30 |

#### TC-BL-38 · Hàng tạm ngày tương lai; việc không vừa thì không có khối, việc sau vẫn được xếp

| | |
|---|---|
| Truy về | FR-BL-28, FR-BL-30 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc của T4 09/12, chưa có timebox, theo thứ tự: A "Soạn đề xuất" 2g, B "Viết tài liệu" 3g, C "Rà hợp đồng" 2g, D "Dọn kho" 2g, E "Gọi đối tác" 30p. K "Họp đối tác" xếp 09/12, timebox đã đặt 12:00–13:00. X "Dọn nhà" xếp T7 12/12, Kế hoạch 1g. Series L "Tập thể dục" mỗi tuần vào Thứ Hai và Thứ Ba, Kế hoạch 30p: lần 07/12 chưa xong (lần bỏ lỡ, vì lần 08/12 đã tới ngày gốc), các lần 08/12, 14/12, 15/12, 21/12, 22/12. L không có lần nào ở 09/12 hay 12/12 |
| Ghi chú | Bước 1: C kết thúc đúng 18:00 vẫn được. Bước 1, 2: điểm 25: việc không vừa thì không có khối nhưng điểm đang xét giữ nguyên; việc sau được xếp tiếp nếu vừa, và không lấp khe nằm trước điểm đang xét |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần) | Cột 09/12: A 09:00–11:00, B 13:00–16:00, C 16:00–18:00. D và E không có khối tạm: sau C điểm đang xét là 18:00; khe 11:00–12:00 vừa E nhưng nằm trước điểm đang xét |
| 2 | Co mép dưới khối tạm C tới 17:30 | Kế hoạch C là 1g30; C vẫn là khối tạm 16:00–17:30. D không vừa (17:30–19:30) nên không có khối; điểm đang xét giữ ở 17:30, nên E có khối tạm 17:30–18:00 |
| 3 | Mở tab Hôm nay, chọn 09/12. Kéo E lên đầu danh sách | E 09:00–09:30, A 09:30–11:30, B 13:00–16:00, C 16:00–17:30. D không có khối |
| 4 | Xem cột T7 12/12 | X 09:00–10:00 (ngày ngoài lịch làm việc, cùng giờ làm của mọi ngày) |
| 5 | Xem cột T2 07/12 | Không có khối tạm nào, kể cả cho lần 07/12 của L |

#### TC-BL-39 · Hàng tạm của hôm nay trước và sau giờ làm

| | |
|---|---|
| Truy về | FR-BL-28 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 07:40. Màn Lịch đang mở, kiểu xem Ngày |
| Dữ liệu | A "Trả lời email" 30p, B "Soạn đề xuất" 45p, xếp 08/12, chưa có timebox, theo thứ tự đó |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem lịch | A 09:00–09:30, B 09:30–10:15 (chưa tới giờ làm nên xếp từ 09:00) |
| 2 | Đồng hồ tới 17:28 | A 17:30–18:00. B không có khối tạm |
| 3 | Đồng hồ tới 17:31 | A và B không có khối tạm (A sẽ là 17:35–18:05, quá hết giờ làm) |
| 4 | Đồng hồ tới 19:00 | Không có khối tạm nào |

#### TC-BL-40 · Thao tác lên khối tạm

| | |
|---|---|
| Truy về | FR-BL-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc của T4 09/12, chưa có timebox, theo thứ tự: A "Trả lời email" 30p, B "Soạn đề xuất" 1g, C "Gọi đối tác" 30p |
| Ghi chú | Bước 6: điểm 26 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch (Tuần) | Cột 09/12: A 09:00–09:30, B 09:30–10:30, C 10:30–11:00 |
| 2 | Co mép dưới khối B tới 10:45 | Kế hoạch B là 1g15; dòng B hiện "1g15". B vẫn là khối tạm 09:30–10:45. C 10:45–11:15. B không có timebox đã đặt |
| 3 | Co mép dưới khối B xuống tới 18:00 | Khối dừng ở 17:30: Kế hoạch B là 8g (tối đa). C 17:30–18:00 |
| 4 | Mở Chi tiết việc của B, đặt Kế hoạch 1g. Esc | B 09:30–10:30, C 10:30–11:00 |
| 5 | Bấm khối A | Chi tiết việc của A mở. Esc |
| 6 | Bấm Delete | Không có tác dụng: A vẫn là khối tạm 09:00–09:30. Không có toast, không có dòng nhật ký |
| 7 | Kéo thân khối C tới 15:00 | C có timebox đã đặt 09/12 15:00–15:30, nền đặc. A 09:00–09:30, B 09:30–10:30 |
| 8 | Kéo thân khối A sang T5 10/12, thả vào 13:00 | A xếp 10/12, timebox đã đặt 10/12 13:00–13:30. Có toast Hoàn tác. Cột 09/12: B 09:00–10:00 |

## 13. Timebox và timer

#### TC-BL-41 · ▶ trên một việc tạo hay dời timebox đã đặt

| | |
|---|---|
| Truy về | FR-BL-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 10:00 |
| Dữ liệu | A "Viết báo cáo" xếp 08/12, Kế hoạch 30p, timebox đã đặt 09:45–10:30. B "Soạn đề xuất" xếp 08/12, Kế hoạch 45p, chưa có timebox đã đặt. H "Gửi hợp đồng" xếp 08/12, Kế hoạch 30p, timebox đã đặt 15:00–15:30 và 16:00–16:20. G "Họp nhóm" xếp 08/12, Kế hoạch 1g, timebox đã đặt 07:00–08:00. D "Gọi đối tác" xếp T5 10/12, Kế hoạch 30p, timebox đã đặt 10/12 14:00–14:30. Thứ tự 08/12: A, B, H, G |
| Ghi chú | Bước 3: ⏸ không cắt timebox (FR-BL-32); đầu timebox đặt theo bây giờ làm tròn xuống bậc 5 phút, 10:12 thành 10:10 (điểm 42). Bước 4: điểm 27. Mỗi bước bấm ▶ rồi Esc để về Lịch; timer vẫn chạy. Cắt timebox khi ▶ việc khác lúc đang chạy: TC-BL-42 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Ngày | Khối tạm B 10:30–11:15 (né A 09:45–10:30). A, H, G không có khối tạm |
| 2 | Ở tab Hôm nay, chọn A, bấm F; Esc | Timer của A chạy. Timebox A giữ 09:45–10:30. Không có timebox mới |
| 3 | Đồng hồ tới 10:12. Bấm ⏸ trên A. Hover B, bấm ▶; Esc | Timebox A vẫn 09:45–10:30. Khối tạm của B mất; B có timebox đã đặt 10:10–10:55 (bắt đầu 10:10, không phải 10:15), nền đặc. Kế hoạch B vẫn 45p |
| 4 | Đồng hồ tới 10:20. Bấm ⏸ trên B. Bấm ▶ trên H; Esc | Timebox B vẫn 10:10–10:55. Timebox H 15:00–15:30 dời về 10:20–10:50; 16:00–16:20 giữ. Kế hoạch H vẫn 30p |
| 5 | Đồng hồ tới 10:30. Bấm ⏸ trên H. Mở tab Tìm kiếm, mở Chi tiết việc của D, bấm Bắt đầu; Esc | D xếp 08/12. Timebox 10/12 14:00–14:30 bị gỡ. D có timebox đã đặt 08/12 10:30–11:00. Không có toast |
| 6 | Đồng hồ tới 10:40. Bấm ⏸ trên D. Chọn G, bấm F; Esc | G có timebox mới 10:40–11:40; timebox 07:00–08:00 giữ. Kế hoạch G vẫn 1g |
| 7 | Mở Chi tiết việc của D, xem nhật ký | Có dòng "Xếp vào hôm nay". Các dòng gỡ timebox 10/12 và tạo timebox 08/12 có tác nhân hệ thống |

#### TC-BL-42 · Timer quá giờ, ⏸, xong việc và ▶ việc khác

| | |
|---|---|
| Truy về | FR-BL-32, FR-BL-31 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 10:00. Màn Lịch đang mở, kiểu xem Ngày |
| Dữ liệu | A "Viết báo cáo" xếp 08/12, Kế hoạch 30p, timebox đã đặt 10:00–10:30 và 15:00–15:30. B "Soạn đề xuất" xếp 08/12, Kế hoạch 30p, chưa có timebox đã đặt. C "Gọi đối tác" xếp 08/12, Kế hoạch 30p, timebox đã đặt 11:00–11:30 và 16:00–16:30. D "Đọc hợp đồng" xếp 08/12, Kế hoạch 1g, timebox đã đặt 11:30–12:00 và 14:00–14:30; không chạy timer trong test |
| Ghi chú | Cuối timebox đặt theo bây giờ làm tròn lên bậc 5 phút, ngắn nhất 5 phút (điểm 42): bước 2, 10:42 thành 10:45; bước 6, 11:16 thành 11:20; bước 8 và 9, 11:38 thành 11:40. Bước 9: xong việc không cần đang chạy timer (điểm 52). Các thay đổi không đổi Kế hoạch, không có toast |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở tab Hôm nay, chọn A, bấm F; Esc | Timebox A giữ 10:00–10:30 |
| 2 | Đồng hồ tới 10:42 | Timebox A dài theo bây giờ: 10:00–10:45. Timebox 15:00–15:30 giữ. Kế hoạch A vẫn 30p |
| 3 | Đồng hồ tới 10:50. Bấm ⏸ trên A | Timer dừng. Timebox A giữ 10:00–10:50; 15:00–15:30 giữ. Có bản ghi thời gian 10:00–10:50 |
| 4 | Đồng hồ tới 11:05. Bấm ▶ trên C; Esc | Timebox C 11:00–11:30 giữ nguyên (đang diễn ra); 16:00–16:30 giữ |
| 5 | Đồng hồ tới 11:15. Bấm ▶ trên B; Esc | Timer C dừng, timer B chạy. Timebox C thành 11:00–11:15; timebox 16:00–16:30 của C bị gỡ. B có timebox đã đặt 11:15–11:45 |
| 6 | Đồng hồ tới 11:16. Bấm ô xong của B | Timer dừng. B Hoàn thành; timebox B thành 11:15–11:20 |
| 7 | Đồng hồ tới 11:20. Bấm ▶ trên A; Esc | Timebox 15:00–15:30 của A dời về 11:20–11:50 |
| 8 | Đồng hồ tới 11:38. Bấm ô xong của A | Timebox đó thành 11:20–11:40. A còn hai timebox: 10:00–10:50 và 11:20–11:40 |
| 9 | Vẫn 11:38. Bấm ô xong của D (D chưa từng chạy timer) | D Hoàn thành. Timebox đang diễn ra 11:30–12:00 thành 11:30–11:40; timebox chưa bắt đầu 14:00–14:30 bị gỡ |
| 10 | Xem Kế hoạch và nhật ký của A, B, C, D | Kế hoạch A, B, C vẫn 30p; D vẫn 1g. Không có toast nào trong test. Nhật ký có các dòng đổi, gỡ, dời timebox với tác nhân hệ thống |

## 14. Khối chồng và sự kiện Google

#### TC-BL-43 · Khối chồng giờ chia cột cạnh nhau

| | |
|---|---|
| Truy về | FR-BL-33 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc xếp T4 09/12 có timebox đã đặt: A "Họp nhóm" 10:00–11:00, B "Gọi đối tác" 10:00–10:30, C "Đọc hợp đồng" 10:15–10:45, D "Viết blog" 13:00–13:30 |
| Ghi chú | Bước 1: điểm 29. Khối tạm chồng với sự kiện Google: TC-BL-36 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Ngày, 09/12 | A, B, C chia ba cột cạnh nhau, không che nhau: A bên trái (bắt đầu 10:00, dài hơn B), B ở giữa, C bên phải. D rộng hết cột. Không có cảnh báo chồng giờ |
| 2 | Kéo thân D thả vào 09:40 | D 09:40–10:10, chồng với A và B; D ở cột trái nhất (bắt đầu sớm nhất). Không có cảnh báo |

#### TC-BL-44 · Sự kiện Google trên lịch: chỉ đọc, popover, không bị lọc

| | |
|---|---|
| Truy về | FR-BL-34, FR-BL-33, FR-BL-15, FR-BL-19, FR-BL-36, GC-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Google Calendar đã kết nối, đồng bộ lịch "Cá nhân". Đồng hồ thật. "N" là ngày mai của máy test, là ngày trong lịch làm việc |
| Dữ liệu | Lịch Cá nhân, ngày N: "Sinh nhật mẹ" cả ngày; "Họp khách" 10:00–11:00, có địa điểm và link họp; "Ăn trưa" 12:00–13:00; "Họp quý" 15:00–16:00, mình đã từ chối. Việc A "Viết báo cáo" (Công việc) xếp N, timebox đã đặt 10:00–10:30. B "Soạn đề xuất" (Công việc) xếp N, Kế hoạch 30p, chưa có timebox. Thứ tự ngày N: A, B |
| Ghi chú | Thủ công vì cần tài khoản Google thật. Bước 1: điểm 29. Bước 5: điểm 15. Bước 6: điểm 1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Tuần chứa N | "Sinh nhật mẹ" ở dải trên cùng của cột N. "Họp khách" và block A chia cột: "Họp khách" bên trái (cùng bắt đầu 10:00, dài hơn). "Họp quý" không hiện. Khối tạm B 09:00–09:30 |
| 2 | Kéo thân "Họp khách" sang 14:00; kéo mép dưới của nó | Không di chuyển, không đổi độ dài |
| 3 | Bấm "Họp khách" | Popover có tiêu đề, giờ 10:00–11:00, tên lịch "Cá nhân", địa điểm hoặc link họp, và mục mở trong Google Calendar. Bấm Delete: sự kiện vẫn còn, cả trên Google |
| 4 | Bấm mục mở trong Google Calendar | Trình duyệt mở đúng sự kiện đó |
| 5 | Lọc channel Cá nhân | Block A và khối tạm B ẩn. "Sinh nhật mẹ", "Họp khách", "Ăn trưa" vẫn hiện |
| 6 | Bỏ lọc. Đổi sang Tháng, xem ô N | Từ trên xuống: "Sinh nhật mẹ" (không có giờ), "Họp khách" `10:00`, "Ăn trưa" `12:00`; rồi A `10:00`, B `09:00`. Dot của sự kiện màu lịch Cá nhân |
| 7 | Bấm dòng "Ăn trưa" | Popover của "Ăn trưa" mở |

## 15. Kiểu xem Tháng

#### TC-BL-45 · Lưới tháng: 5 hàng, 6 hàng, thêm tuần kế tiếp

| | |
|---|---|
| Truy về | FR-BL-35 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | K "Nộp báo cáo tháng" xếp T3 01/12, Hoàn thành 01/12 17:00. L "Họp đầu năm" xếp T7 02/01/2027 |
| Ghi chú | 01/11/2026 là Chủ Nhật nên tháng 11 trải trên 6 tuần. 02/2027 bắt đầu Thứ Hai, có 28 ngày: chỉ 4 tuần (điểm 31) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, đổi sang Tháng | Nhãn "Tháng này". Hàng đầu: Thứ Hai … Chủ Nhật. 5 hàng tuần: 30/11–06/12, 07–13/12, 14–20/12, 21–27/12, 28/12–03/01. Số ngày 30/11 và 01–03/01 nhạt. Ô 02/01 có dòng L như thường |
| 2 | Bấm ‹ | Nhãn "Tháng trước". 6 hàng: 26/10–01/11, 02–08/11, 09–15/11, 16–22/11, 23–29/11, 30/11–06/12. Số ngày 26–31/10 và 01–06/12 nhạt. Ô 01/12 có dòng K |
| 3 | Bấm nhãn, chọn 15/02/2027 | Nhãn `02/2027`. 5 hàng: 01–07/02, 08–14/02, 15–21/02, 22–28/02, 01–07/03. Số ngày của hàng cuối nhạt |
| 4 | Bấm › | Nhãn `03/2027`. 5 hàng: 01–07/03, 08–14/03, 15–21/03, 22–28/03, 29/03–04/04 |

#### TC-BL-46 · Ô Tháng là một danh sách

| | |
|---|---|
| Truy về | FR-BL-36 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Cài đặt của máy về mặc định |
| Dữ liệu | Việc của T5 10/12, theo thứ tự: B "Soạn đề xuất" 30p; A "Họp đối tác" 1g, timebox đã đặt 14:00–15:00 và 16:00–16:30; C "Viết tài liệu" 1g; D "Dọn kho" 8g. Hôm nay: P "Gọi khách hàng" xếp T2 07/12, chưa xong (hiện ké); E "Trả lời email" xếp 08/12, 30p; Đ "Đọc tin" xếp 08/12, Hoàn thành 08:30. 11/12: 12 việc "Việc 1" … "Việc 12" |
| Ghi chú | Khối tạm 10/12: B 09:00–09:30, C 09:30–10:30; D không vừa trước 18:00. Bước 2: điểm 32. Bước 3: điểm 58. Bước 10–11: điểm 33. Sự kiện Google trong ô: TC-BL-44 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kiểu xem Tháng, xem ô 10/12 | Dòng theo thứ tự danh sách: B `09:00`, A `14:00`, C `09:30`, D không có giờ. Mỗi dòng có dot màu channel |
| 2 | Xem ô 08/12 và ô 07/12 | Ô 08/12: P (không có giờ), E `09:00`, rồi Đ mờ. Ô 07/12 không có P |
| 3 | Kéo dòng P xuống dưới dòng E trong ô 08/12 | P được xếp ngầm vào hôm nay: P xếp 08/12, ô 08/12: E, P, rồi Đ. Không có toast. Nhật ký của P có dòng "Xếp vào hôm nay" |
| 4 | Xem ô 11/12 | Một số dòng đầu theo thứ tự, rồi `+n` với n bằng 12 trừ số dòng đang hiện |
| 5 | Bấm `+n` | Sang kiểu xem Ngày, ngày neo 11/12 |
| 6 | Đổi về Tháng. Bấm số ngày của ô 09/12 | Sang kiểu xem Ngày, ngày neo 09/12, nhãn "Ngày mai" |
| 7 | Đổi về Tháng. Bấm dot của dòng B | Không có tác dụng: B vẫn chưa xong, không popup nào mở |
| 8 | Bấm dòng B | Chi tiết việc của B mở. Esc |
| 9 | Hover ô 10/12, bấm nút `+` | Popup Thêm việc mở, ngày 10/12. Esc |
| 10 | Mở menu `Hiện lịch`, tắt `Việc đã hoàn thành` | Dòng Đ ẩn khỏi ô 08/12; các dòng khác giữ |
| 11 | Tắt Snow Rise | Mọi dòng việc ẩn khỏi mọi ô |

#### TC-BL-47 · Kéo dòng việc trong kiểu xem Tháng

| | |
|---|---|
| Truy về | FR-BL-37, FR-BL-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc của T5 10/12, theo thứ tự: B "Soạn đề xuất" 30p, C "Viết tài liệu" 1g, A "Họp đối tác" 1g (timebox đã đặt 14:00–15:00). Q "Nộp thuế" xếp 08/12, Hoàn thành 08/12 08:30. R "Học Rust" ở Nháp, Kế hoạch 30p |
| Ghi chú | Bước 5: điểm 45 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, Tháng. Kéo dòng C lên trên B trong ô 10/12 | Ô 10/12: C `09:00`, B `10:00`, A `14:00` |
| 2 | Kéo dòng A sang ô T6 11/12 | A xếp 11/12; timebox 10/12 14:00–15:00 bị gỡ. Có toast Hoàn tác. Dòng A ở ô 11/12 có giờ `09:00` (khối tạm) |
| 3 | Kéo dòng B sang ô T2 07/12 | B Hoàn thành ở 07/12, thời điểm hoàn thành 23:59; dòng B mờ, nằm trong nhóm đã xong của ô 07/12. Có toast Hoàn tác |
| 4 | Kéo dòng Q sang ô T2 14/12 | Q thành Đã xếp, chưa xong, ở 14/12. Có toast Hoàn tác |
| 5 | Mở tab Lưu trữ, kéo R vào ô T3 15/12 | R xếp 15/12, rời Nháp. R không có timebox đã đặt; dòng R có giờ `09:00` (khối tạm). Có toast Hoàn tác |

## 16. Lần dự kiến

#### TC-BL-48 · Lần dự kiến hiện giống hệt lần đã sinh

| | |
|---|---|
| Truy về | FR-BL-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series hằng ngày S "Đọc sách", lần đầu 08/12, Kế hoạch 1g30. Series hằng tuần V "Họp tuần" vào Thứ Tư, lần đầu 09/12, Vào lúc 10:00, Kế hoạch 1g. S tạo trước V |
| Ghi chú | Lần đã sinh tới hết 22/12; 23/12 trở đi là lần dự kiến. Lần dự kiến đứng cuối nhóm chưa xong, series tạo trước ở trên (điểm 47). Bước 3: khối tạm của S né block của V như né timebox đã đặt |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Bảng, bấm nhãn, chọn 22/12 | Cột 22/12 (lần đã sinh): S, tổng `01:30`, thanh tiến độ hiện. Cột 23/12 (lần dự kiến): S và V, không mờ, tổng `02:30`, thanh tiến độ hiện (0/2); hover có ▶ |
| 2 | Mở Lịch, bấm nhãn, chọn 16/12 (Tuần 14–20/12) | Cột T4 16/12: block V 10:00–11:00 nền đặc; khối tạm S 11:00–12:30 |
| 3 | Bấm › (Tuần 21–27/12) | Cột T3 22/12: khối tạm S 09:00–10:30. Cột T4 23/12: block V 10:00–11:00 nền đặc, khối tạm S 11:00–12:30, giống hệt cột 16/12 |
| 4 | Đổi sang Tháng | Ô 23/12, theo thứ tự danh sách: dòng S `11:00`, rồi dòng V `10:00`; cùng kiểu với ô 16/12 |

#### TC-BL-49 · Thao tác lên lần dự kiến thì sinh lần đó

| | |
|---|---|
| Truy về | FR-BL-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Như TC-BL-48 |
| Ghi chú | Bước 1: mở Chi tiết việc cũng là thao tác nên sinh lần (FR-BL-38; điểm 34 đã bỏ). Bước 3, 7: điểm 47. Sửa trường và xong lần dự kiến: TC-VIEC-35. Kiểm dữ liệu: TC-BL-59 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, bấm nhãn, chọn 24/12. Mở Chi tiết việc của lần 24/12 của S, không sửa gì, Esc | Lần 24/12 được sinh: thuộc S, ngày gốc 24/12, xếp 24/12, vẫn ở cuối nhóm chưa xong của cột 24/12. Không có toast |
| 2 | Kéo lần 26/12 của S sang cột T2 28/12 | Lần 26/12 được sinh: thuộc S, ngày gốc 26/12, xếp 28/12. Có toast Hoàn tác. Cột 26/12 không còn S |
| 3 | Bấm Hoàn tác | Lần 26/12 về cột 26/12, xếp 26/12. Lần đó vẫn là việc thật đã sinh (ngày gốc 26/12), không trở lại thành lần dự kiến |
| 4 | Mở Lịch, chọn ngày 30/12 (Tuần 28/12–03/01). Kéo thân block V của 30/12 tới 14:00 | Lần 30/12 của V được sinh, ngày gốc 30/12, timebox đã đặt 30/12 14:00–15:00. Không có toast |
| 5 | Mở Bảng, chọn cột 25/12. Hover lần 25/12 của S, bấm ▶; Esc | Lần 25/12 được sinh, ngày gốc 25/12, xếp 08/12. Timer chạy; timebox đã đặt 08/12 09:00–10:30 |
| 6 | Bấm ⏸. Mở Lịch, Tháng, chọn tháng 12/2026. Kéo dòng S của ô 27/12 sang ô 29/12 | Lần 27/12 được sinh, ngày gốc 27/12, xếp 29/12. Có toast Hoàn tác |
| 7 | Mở tab Lưu trữ, kéo dòng S của ô 31/12 vào ngăn Nháp | Không nhận: dòng S về ô 31/12, không vào Drift, không có toast. Không có lần nào được sinh cho ngày gốc 31/12 |

## 17. Quy tắc dữ liệu

Kiểm các quy tắc ngày giờ và dữ liệu suy ra của nhóm ở tầng logic và tầng repository, không qua giao diện (khuôn mục 5). "Tính hàng tạm" là gọi phép tính hàng timebox tạm của một ngày với giờ làm, danh sách, timebox đã đặt, giờ bận và bây giờ cho trước. "Tính cột" là gọi phép tính danh sách việc của một cột Bảng.

#### TC-BL-50 · Các bước sang ngày chạy lúc 00:00

| | |
|---|---|
| Truy về | FR-BL-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00. Lịch làm việc T2–T6 |
| Dữ liệu | N "Viết tài liệu API" xếp T5 03/12, chưa xong. O "Gửi hợp đồng" xếp 03/12, chưa xong, hạn chót T6 04/12. H "Gia hạn tên miền" xếp T5 10/12, hạn chót 08/12 (chỉ có ngày). Series hằng ngày S, lần đầu 08/12, đã sinh tới 22/12. T "Nháp cũ" trong thùng rác, xoá lúc 08/11/2026 15:00 |
| Ghi chú | Số ngày bị hoãn của N: 03, 04, 07, 08/12; hết ngày thứ 4 vào cuối 08/12. T đủ 30 ngày lúc 08/12 15:00; lượt dọn kế tiếp là 09/12 00:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính ngày làm việc của các thời điểm 08/12 00:00, 08/12 03:59, 08/12 23:59, 09/12 00:00, 09/12 01:00 | 08/12, 08/12, 08/12, 09/12, 09/12 |
| 2 | Lưu lần chạy timer 08/12 23:50–09/12 00:10; tính ngày của timebox 09/12 01:00–01:30 | Hai bản ghi: 23:50–00:00 thuộc 08/12, 00:00–00:10 thuộc 09/12 (FR-TT-15). Timebox thuộc 09/12 |
| 3 | Tính thời điểm của lượt sang ngày kế tiếp sau 08/12 09:00 | 09/12 00:00 |
| 4 | Tính trạng thái hạn chót của H lúc 08/12 23:59, rồi lúc 09/12 00:00 | Lúc 23:59: hạn hôm nay, chưa quá hạn. Lúc 00:00: quá hạn |
| 5 | Chạy lượt sang ngày lúc 09/12 00:00 | N ở cuối Nháp, nhật ký "Trôi vào Lưu trữ" lúc 09/12 00:00. O vẫn xếp 03/12 (có hạn chót đã qua). S có lần ngày gốc 23/12; không có lần 24/12. T bị xoá hẳn |
| 6 | Chạy lại lượt đó | Không thay đổi gì thêm: không có lần thứ hai cho 23/12, N không có dòng nhật ký thứ hai |

#### TC-BL-51 · Cột của Bảng: mỗi việc đúng một cột

| | |
|---|---|
| Truy về | FR-BL-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | A xếp 08/12, chưa xong. P xếp T2 07/12, chưa xong. J xếp T6 04/12, chưa xong. Q xếp 07/12, Hoàn thành 07/12. F xếp T5 10/12, hạn chót 08/12. I xếp 10/12. G ở Nháp, hạn chót 07/12. Series hằng ngày S bắt đầu 07/12: lần 07/12 chưa xong, các lần 08/12 tới 22/12. Series hằng tuần W vào Thứ Hai: lần 07/12 chưa xong. Thứ tự tạo: J, A, P, lần 07/12 của W, Q, F, I, G, rồi các lần của S; mỗi lần của S đứng cuối danh sách ngày gốc của nó |
| Ghi chú | Lần 07/12 của S là lần bỏ lỡ; lần 07/12 của W là việc dở. J đếm 04, 07, 08/12 nên chưa trôi. Thứ tự theo FR-HN-14: việc hiện ké đứng đầu, cũ nhất ở trên (ngày dự định với việc dở, ngày của hạn chót với việc tới hạn); bằng nhau thì việc tạo trước ở trên; rồi tới việc của hôm nay. F có ngày dự định sau hôm nay nên không hiện ké (điểm 54) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính cột 08/12 | Giống hệt danh sách hôm nay, cùng thứ tự: J (mốc 04/12); P, lần 07/12 của W, G (cùng mốc 07/12, theo thứ tự tạo); rồi việc của hôm nay A, lần 08/12 của S. Không có F |
| 2 | Tính cột 07/12 | Nhóm chưa xong: lần 07/12 của S. Nhóm đã xong: Q. Không có P, lần 07/12 của W |
| 3 | Tính cột 04/12 và 10/12 | 04/12: trống. 10/12: F, I và lần 10/12 của S |
| 4 | Tính mọi cột từ 01/12 tới 15/12, đếm số lần mỗi việc xuất hiện | Mỗi việc trên và mỗi lần của S, W xuất hiện đúng một lần; G chỉ ở cột 08/12; F chỉ ở cột 10/12; lần 07/12 tới 15/12 của S mỗi lần ở cột ngày gốc của nó |
| 5 | Đồng hồ tới T4 09/12/2026 00:00. Tính cột 08/12 và 09/12 | 08/12: lần 08/12 của S (thành lần bỏ lỡ); không có A. 09/12: J; P, lần 07/12 của W, G; A (mốc 08/12); rồi lần 09/12 của S. Không có F: F quá hạn nhưng vẫn xếp 10/12, sau hôm nay. J đếm 04, 07, 08/12 nên chưa trôi |

#### TC-BL-52 · Khoảng ngày, nhãn, ngày neo và lưới 5 phút của Lịch

| | |
|---|---|
| Truy về | FR-BL-16, FR-BL-17, FR-BL-18, FR-BL-25, FR-BL-35 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Ghi chú | Bước 3: điểm 31. Bước 4: điểm 17. Bước 7: bấm giờ trống làm tròn xuống (điểm 22). Bước 8: kéo thả, kéo khoảng giờ và co bắt tới bậc 5 phút gần nhất (điểm 41). Bước 9: điểm 10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính khoảng của 5 ngày với ngày neo T3 08/12, T7 12/12, CN 13/12, T2 14/12 | 07–11/12, 07–11/12, 07–11/12, 14–18/12. Kết quả không đổi khi lịch làm việc là T2–T7 |
| 2 | Tính khoảng của Tuần với ngày neo CN 13/12 và T2 28/12 | 07–13/12; 28/12/2026–03/01/2027 |
| 3 | Tính các hàng của Tháng 11/2026, 12/2026, 02/2027, 03/2027 | 6 hàng, 26/10–06/12; 5 hàng, 30/11–03/01; 5 hàng, 01/02–07/03; 5 hàng, 01/03–04/04 |
| 4 | Dời ngày neo bằng › ở Tháng: từ 31/12/2026, rồi tiếp; dời bằng ‹ từ 31/03/2027 | 31/01/2027, rồi 28/02/2027, rồi 28/03/2027. Từ 31/03/2027 lùi về 28/02/2027 |
| 5 | Tính nhãn: Ngày với 07/12, 09/12, 10/12; Tuần với 01/12, 08/12, 15/12, 22/12, 28/12; 5 ngày với 31/12; Tháng với 08/11, 08/01/2027, 08/10/2026 | "Hôm qua", "Ngày mai", `10/12`; "Tuần trước", "Tuần này", "Tuần sau", `21–27/12`, `28/12–03/01`; `28/12–01/01`; "Tháng trước", "Tháng sau", `10/2026` |
| 6 | "Quay lại …" từ ngày neo bất kỳ | Ngày neo thành 08/12 |
| 7 | Tính giờ bắt đầu khi bấm vào giờ trống ở 14:30, 14:33, 14:37, 14:39 | 14:30, 14:30, 14:35, 14:35 |
| 8 | Tính chỗ bắt khi kéo thả, kéo một khoảng giờ hay co mép dưới tới 14:02, 14:03, 14:37, 14:38 | 14:00, 14:05, 14:35, 14:40 |
| 9 | Với ngày neo 08/12, rồi với ngày neo 10/12 ở kiểu xem Ngày: đồng hồ tới T4 09/12/2026 00:00, tính lại ngày neo và nhãn | Ngày neo 08/12 (đang là hôm nay) đi theo thành 09/12, nhãn "Hôm nay". Ngày neo 10/12 giữ nguyên, nhãn thành "Ngày mai" |

#### TC-BL-53 · Hàng tạm của một ngày

| | |
|---|---|
| Truy về | FR-BL-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Giờ làm 09:00–18:00. Lịch làm việc T2–T6 |
| Dữ liệu | Danh sách 08/12 theo thứ tự: P (xếp 07/12, việc dở), F (ở Nháp, hạn chót 08/12), A 30p, B 45p, E 30p (timebox đã đặt 10:00–10:30), C 1g. Đ Hoàn thành 08/12, timebox đã đặt 11:30–11:45. I xếp 10/12, Kế hoạch 1g. X xếp T7 12/12, Kế hoạch 1g. Series hằng ngày S bắt đầu 07/12, Kế hoạch 30p, không có "Vào lúc": lần 07/12 chưa xong (lần bỏ lỡ); các lần 08/12 tới 22/12 chưa xong, chưa có timebox; mỗi lần đứng cuối danh sách ngày gốc của nó, nên danh sách 08/12 kết thúc bằng lần 08/12 của S, danh sách 10/12 là I rồi lần 10/12 của S, danh sách 12/12 là X rồi lần 12/12 của S |
| Ghi chú | F ở Drift, hiện ké ở 08/12, nên không có khối |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính hàng tạm 08/12, bây giờ 08/12 09:02 | A 09:05–09:35, B 10:30–11:15, C 11:45–12:45, lần 08/12 của S 12:45–13:15. P, F, E, Đ không có khối |
| 2 | Như bước 1, bây giờ 07:40 | A 09:00–09:30, B 10:30–11:15, C 11:45–12:45, S 12:45–13:15 |
| 3 | Như bước 1, đặt B lên trên A | B 09:05–09:50, A 10:30–11:00, C 11:45–12:45, S 12:45–13:15 |
| 4 | Tính hàng tạm 10/12, bây giờ 08/12 09:02 | I 09:00–10:00, lần 10/12 của S 10:00–10:30 |
| 5 | Đổi giờ làm thành 10:00–19:00. Tính lại hàng 10/12 | I 10:00–11:00, S 11:00–11:30. Đổi giờ làm về 09:00–18:00 trước bước 6 |
| 6 | Tính hàng tạm 12/12 (ngoài lịch làm việc) | X 09:00–10:00, lần 12/12 của S 10:00–10:30 |
| 7 | Tính hàng tạm 07/12 | Rỗng, kể cả lần 07/12 của S |
| 8 | Tính hàng tạm 24/12 (S có lần dự kiến) | Lần dự kiến 24/12 của S 09:00–09:30 |

#### TC-BL-54 · Hàng tạm ở rìa: không vừa, không lấp khe, không chia đôi

| | |
|---|---|
| Truy về | FR-BL-28, GC-09 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Giờ làm 09:00–18:00. Bây giờ 08/12 09:00, trừ bước ghi khác |
| Dữ liệu | Danh sách 09/12 theo thứ tự: A 2g, B 3g, C 2g, D 2g, E 30p. K có timebox đã đặt 09/12 12:00–13:00 |
| Ghi chú | Bước 2: lịch đang ẩn vẫn là giờ bận (điểm 24). Bước 1, 2, 4, 7: điểm 25: việc không vừa thì không có khối, điểm đang xét giữ nguyên, việc sau vẫn được xếp nếu vừa, nhưng không lấp khe nằm trước điểm đang xét |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính hàng 09/12 | A 09:00–11:00, B 13:00–16:00, C 16:00–18:00. D, E không có khối: điểm đang xét là 18:00, khe 11:00–12:00 vừa E nhưng nằm trước điểm đang xét |
| 2 | Thêm giờ bận Google 09/12 16:30–17:00 của một lịch đang ẩn. Tính lại | A, B như bước 1. C (16:00–18:00 chồng giờ bận; 17:00–19:00 quá hết giờ làm) và D không có khối; điểm đang xét giữ ở 16:00, nên E 16:00–16:30 |
| 3 | Đổi sự kiện đó thành Rảnh; thêm một sự kiện cả ngày 09/12. Tính lại | Như bước 1 |
| 4 | Tính hàng 11/12 với X 1g và timebox đã đặt 09:30–10:00 của việc khác | X 10:00–11:00 (không chia thành 09:00–09:30 và 10:00–10:30) |
| 5 | Tính hàng 08/12 chỉ với Y 30p, bây giờ lần lượt 17:28, 17:31, 18:00, 23:30 | 17:30–18:00; không có khối; không có khối; không có khối |
| 6 | Tính hàng 08/12 chỉ với Y 30p, bây giờ 09:05:00 rồi 09:05:01 | 09:05–09:35; 09:10–09:40 |
| 7 | Tính hàng 09/12 với danh sách A 2g, D 8g, E 30p (K giữ) | A 09:00–11:00. D không có khối (8g không vừa từ 11:00 trước 18:00). E 11:00–11:30: điểm đang xét giữ ở 11:00 sau D |

#### TC-BL-55 · Timebox tạm không phải dữ liệu

| | |
|---|---|
| Truy về | FR-BL-29, FR-BL-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | A 30p, B 1g xếp 08/12, chưa có timebox, theo thứ tự đó. C xếp 08/12, Kế hoạch 30p, timebox đã đặt 14:00–14:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính hàng tạm 08/12 | A 09:00–09:30, B 09:30–10:30 |
| 2 | Đọc bảng Timebox | Đúng một bản ghi: C 14:00–14:30 |
| 3 | Xuất file | File chỉ có timebox của C; không có gì cho A, B lúc 09:00–10:30 |
| 4 | Đồng hồ tới 11:00. Đặt B lên trên A. Tính lại | B 11:00–12:00, A 12:00–12:30. Bảng Timebox vẫn một bản ghi. Nhật ký của A, B không có dòng nào về timebox |
| 5 | Co mép dưới khối tạm của A thành 45 phút | Kế hoạch A là 45p; nhật ký A có dòng đổi Kế hoạch 30p → 45p. Bảng Timebox vẫn một bản ghi; không có timebox nào mang cờ cần đẩy lên Google |
| 6 | Tính giờ bận của 08/12 (phép tính agent dùng) | Chỉ có 14:00–14:30 |

#### TC-BL-56 · Thả vào ngày đã qua ghi đúng dữ liệu

| | |
|---|---|
| Truy về | FR-BL-12, FR-BL-13, FR-BL-24, FR-BL-27 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | A xếp T5 10/12, Kế hoạch 30p, chưa xong, timebox đã đặt 10/12 14:00–14:30. B ở ngăn Tháng tới, vị trí thứ hai, Kế hoạch 45p. Series hằng tuần W vào Thứ Tư: lần 09/12 chưa xong. Q xếp T2 07/12, Kế hoạch 30p, Hoàn thành 07/12 16:00, timebox đã đặt 07/12 15:00–15:30. C xếp 08/12, Kế hoạch 2g, chưa xong, chưa có timebox |
| Ghi chú | Thực tế của ngày: việc xong không có bản ghi thì lấy Kế hoạch (glossary **Thời gian thực tế**). Bước 9–10: kéo hay co timebox của việc đã xong trong cùng ngày thì thời điểm hoàn thành không đổi (điểm 43); Kế hoạch tính lại theo FR-VIEC-71, gồm cả timebox 07/12 đã qua. Bước 11: việc đã xong thả vào một giờ của chính ngày nó xong (điểm 8). Bước 12: điểm 50 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thả A vào danh sách 07/12 | A: Hoàn thành, ngày dự định 07/12, thời điểm hoàn thành 07/12 23:59. Timebox 10/12 14:00–14:30 bị gỡ. Không có bản ghi thời gian mới. Nhật ký có dòng đổi ngày (10/12 → 07/12) và dòng xong. Thực tế của 07/12 tăng 30 phút |
| 2 | Hoàn tác một lần | A chưa xong, xếp 10/12, vị trí cũ, timebox 10/12 14:00–14:30, không có thời điểm hoàn thành |
| 3 | Thả B vào giờ 07/12 14:00 | B rời Drift (không còn ngăn). Hoàn thành ở 07/12, thời điểm hoàn thành 07/12 14:45. Một timebox 07/12 14:00–14:45. Kế hoạch 45p. Không có bản ghi thời gian |
| 4 | Hoàn tác một lần | B ở Tháng tới, vị trí thứ hai, chưa xong, không có timebox |
| 5 | Thả lần 09/12 của W vào danh sách 07/12 | Lần đó Hoàn thành ở 07/12, 23:59; vẫn thuộc W, ngày gốc 09/12 |
| 6 | Kéo Q sang danh sách CN 06/12 | Q Hoàn thành, ngày dự định 06/12, thời điểm hoàn thành 06/12 23:59. Timebox 07/12 15:00–15:30 (đã qua) giữ |
| 7 | Kéo Q sang danh sách T5 10/12 | Q Đã xếp, chưa xong, ở 10/12; không có thời điểm hoàn thành. Timebox 07/12 giữ |
| 8 | Thả Q vào giờ T7 05/12 10:00 | Q Hoàn thành ở 05/12, thời điểm hoàn thành 05/12 10:30; có timebox 05/12 10:00–10:30 |
| 9 | Dời timebox 05/12 10:00–10:30 của Q tới 05/12 13:00 | Timebox 05/12 13:00–13:30. Q vẫn Hoàn thành ở 05/12, thời điểm hoàn thành vẫn 10:30. Kế hoạch vẫn 30p |
| 10 | Co mép dưới timebox đó tới 13:45 | Timebox 05/12 13:00–13:45. Kế hoạch Q thành 1g15 (30 phút của timebox 07/12 cộng 45 phút). Thời điểm hoàn thành vẫn 05/12 10:30 |
| 11 | Thả Q vào giờ 05/12 08:00 | Q có thêm timebox 05/12 08:00–09:15 (dài bằng Kế hoạch 1g15); timebox 13:00–13:45 và timebox 07/12 giữ. Q vẫn Hoàn thành ở 05/12, thời điểm hoàn thành vẫn 10:30. Kế hoạch vẫn 1g15 |
| 12 | Thả C vào giờ CN 06/12 23:30 | C Hoàn thành ở 06/12. Một timebox 06/12 23:30–07/12 01:30, thuộc ngày 06/12. Thời điểm hoàn thành 06/12 23:59, không phải 07/12 01:30. Không có bản ghi thời gian |

#### TC-BL-57 · Timebox chưa diễn ra luôn nằm trong ngày dự định

| | |
|---|---|
| Truy về | FR-BL-23, FR-BL-08, FR-BL-37 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00. Lịch làm việc T2–T6 |
| Dữ liệu | A xếp T4 09/12, Kế hoạch 30p, timebox 07/12 10:00–10:30 (đã qua), 09/12 14:00–14:30, 09/12 16:00–16:30. P xếp T5 03/12, chưa xong, Kế hoạch 30p |
| Ghi chú | Không dời thì P trôi vào Drift lúc 09/12 00:00 (03, 04, 07, 08/12). Sau khi dời sang 08/12, đếm 08, 09, 10, 11/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thả A vào giờ T5 10/12 11:00 | A xếp 10/12. Timebox 07/12 10:00–10:30 giữ; hai timebox 09/12 bị gỡ; có timebox mới 10/12 11:00–11:30. Nhật ký có dòng dời |
| 2 | Thả A vào giờ 10/12 15:00 | Thêm timebox 10/12 15:00–15:30; timebox 11:00 giữ |
| 3 | Dời block 10/12 15:00 sang T6 11/12 09:00 | A xếp 11/12, timebox 11/12 09:00–09:30. Timebox 10/12 11:00 bị gỡ. Timebox 07/12 giữ |
| 4 | Dời A sang 14/12 bằng kéo trong Tháng | A xếp 14/12. Timebox 11/12 bị gỡ; không có timebox mới. Timebox 07/12 giữ |
| 5 | Thả P vào giờ 08/12 15:00 | P xếp 08/12, timebox 15:00–15:30, số ngày bị hoãn đếm lại từ 08/12 |
| 6 | Đồng hồ tới T4 09/12/2026 00:00, chạy lượt sang ngày | P không trôi; P là việc dở |
| 7 | Đồng hồ tới T6 11/12/2026 23:59; rồi T7 12/12/2026 00:00, chạy lượt sang ngày | Lúc 23:59 P chưa trôi. Lúc 12/12 00:00 P ở cuối Nháp; timebox 08/12 15:00–15:30 (đã qua) giữ |

#### TC-BL-58 · Timebox theo timer: dời, tạo, kéo dài, cắt, gỡ

| | |
|---|---|
| Truy về | FR-BL-31, FR-BL-32 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 10:00 |
| Dữ liệu | A xếp 08/12, Kế hoạch 30p, timebox 10:00–10:30 và 15:00–15:30. B xếp 08/12, Kế hoạch 45p, không có timebox. C xếp T5 10/12, Kế hoạch 30p, timebox 10/12 09:00–09:30. D xếp 08/12, Kế hoạch 30p, timebox 07:00–07:30. E xếp 08/12, Kế hoạch 1g, timebox 09:30–10:30 và 14:00–15:00 |
| Ghi chú | Bước 1–5 và 10 mỗi bước chạy từ dữ liệu ban đầu, chưa có timer nào chạy. Bước 6 tiếp từ bước 5; bước 7 tiếp từ bước 6. Đầu timebox đặt theo bây giờ làm tròn xuống, cuối timebox làm tròn lên bậc 5 phút, ngắn nhất 5 phút (điểm 42). Bước 10: xong việc không cần đang chạy timer (điểm 52). Mọi bước: Kế hoạch không đổi, không có toast, nhật ký ghi tác nhân hệ thống |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bắt đầu E lúc 10:00 | E giữ 09:30–10:30 và 14:00–15:00 |
| 2 | Bắt đầu B lúc 10:03 | B có timebox 10:00–10:45 (10:03 làm tròn xuống 10:00) |
| 3 | Bắt đầu C lúc 10:00 | C xếp 08/12; timebox 10/12 bị gỡ; C có timebox 08/12 10:00–10:30 |
| 4 | Bắt đầu D lúc 10:00 | D có timebox mới 10:00–10:30; 07:00–07:30 giữ |
| 5 | Bắt đầu A lúc 10:00; tính timebox đang diễn ra lúc 10:42 khi timer chạy | 10:00–10:45 (10:42 làm tròn lên 10:45) |
| 6 | Dừng timer A (⏸) lúc 10:45 | A giữ 10:00–10:45 và 15:00–15:30 |
| 7 | Với A bắt đầu lại lúc 11:00 | Timebox 15:00–15:30 dời về 11:00–11:30 |
| 8 | Xong A lần lượt lúc 11:02, 11:12, 11:13, 11:23 (mỗi lần từ trạng thái bước 7) | Timebox thành 11:00–11:05, 11:00–11:15, 11:00–11:15, 11:00–11:25. Mỗi lần A không còn timebox chưa bắt đầu |
| 9 | Từ trạng thái bước 7, bắt đầu B lúc 11:23 | B có timebox 11:20–12:05 (11:23 làm tròn xuống 11:20). Timer A dừng; timebox A thành 11:00–11:20, kết thúc đúng ở đầu timebox của B, không chồng nhau (điểm 42) |
| 10 | Xong E lúc 10:12, không chạy timer | Timebox đang diễn ra 09:30–10:30 thành 09:30–10:15; timebox chưa bắt đầu 14:00–15:00 bị gỡ |

#### TC-BL-59 · Lần dự kiến không lưu cho tới khi bị thao tác

| | |
|---|---|
| Truy về | FR-BL-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | Series hằng ngày S, lần đầu 08/12, Kế hoạch 1g30 |
| Ghi chú | Bước 4: điểm 47. Bước 5: mở Chi tiết việc cũng sinh lần (FR-BL-38; điểm 34 đã bỏ). Bước 7: Hoàn tác không xoá lần đã sinh (điểm 47) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đếm lần của S trong dữ liệu | 15 lần, ngày gốc 08/12 tới 22/12 |
| 2 | Tính danh sách và tổng của 24/12 | Có lần dự kiến của S; tổng Kế hoạch 01:30. Dữ liệu không có lần ngày gốc 24/12 |
| 3 | Xuất file | Không có lần nào có ngày gốc từ 23/12 |
| 4 | Thả lần dự kiến 24/12 vào một ngăn Drift (thao tác kéo vào tab Lưu trữ) | Bị từ chối (FR-DRIFT-16). Dữ liệu không có lần ngày gốc 24/12; Drift không đổi |
| 5 | Mở Chi tiết việc của lần 24/12, không sửa gì, rồi đóng | Có một lần ngày gốc 24/12, xếp 24/12, Kế hoạch 1g30 |
| 6 | Đổi Kế hoạch của lần 24/12 thành 1g | Vẫn đúng một lần ngày gốc 24/12, Kế hoạch 1g. Không có lần 23/12 hay 25/12 |
| 7 | Dời lần dự kiến 25/12 sang 27/12, rồi Hoàn tác một lần | Sau khi dời: có một lần ngày gốc 25/12, xếp 27/12. Sau Hoàn tác: lần đó xếp 25/12 và vẫn còn trong dữ liệu |
| 8 | Chạy bước sinh lần lại | Không có lần thứ hai cho 24/12 hay 25/12 |
| 9 | Đồng hồ tới T4 09/12/2026 00:00, chạy lượt sang ngày | Có lần 23/12. Vẫn đúng một lần 24/12 (Kế hoạch 1g) và một lần 25/12 |
| 10 | Xuất file | Có lần 23/12, 24/12 và 25/12; không có lần từ 26/12 |

#### TC-BL-60 · Timebox qua 00:00 thuộc ngày của giờ bắt đầu

| | |
|---|---|
| Truy về | FR-BL-23, FR-BL-27, FR-BL-31 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit (bước 1–3), Giao diện (bước 4–5) |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:50 |
| Dữ liệu | A "Sửa lỗi đăng nhập" xếp 08/12, Kế hoạch 30p, chưa có timebox. B "Viết nhật ký" xếp 08/12, Kế hoạch 30p, timebox đã đặt 08/12 23:40–00:10. C "Đọc sách" xếp 08/12, Kế hoạch 1g, timebox đã đặt 08/12 21:00–22:00 |
| Ghi chú | Điểm 36. Bước 1: đầu timebox làm tròn xuống (điểm 42). Bước 5: điểm 60 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A lúc 23:52 | A có timebox đã đặt 23:50–00:20 (23:52 làm tròn xuống 23:50). Timebox thuộc ngày 08/12; A vẫn xếp 08/12 |
| 2 | Tính timebox của ngày 08/12 và 09/12 | 08/12: C 21:00–22:00, A 23:50–00:20, B 23:40–00:10. 09/12: không có timebox nào thuộc ngày này |
| 3 | Co mép dưới block của B tới 00:30 | B 23:40–00:30, Kế hoạch 50p. B vẫn xếp 08/12 |
| 4 | Mở màn Lịch, kiểu xem Tuần | Cột 08/12: block A từ 23:50 và block B từ 23:40, kéo tới 24:00, chia cột. Cột 09/12: phần sau 00:00 của A (tới 00:20) và của B (tới 00:30) vẽ tiếp ở đầu cột. Cả hai phần cùng một block: bấm phần nào cũng mở Chi tiết việc của việc đó |
| 5 | Đổi sang kiểu xem Ngày (08/12). Co mép dưới block C, kéo xuống quá cuối trục | Mép dưới dừng ở 24:00: C 21:00–24:00, Kế hoạch 3g. C không có phần nào ở 09/12 |

## 18. Cửa sổ hẹp

#### TC-BL-61 · Số cột của Bảng theo bề rộng, không có nửa cột

| | |
|---|---|
| Truy về | FR-BL-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Cài đặt của máy: hai thanh mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cửa sổ rộng 1440. Mở Bảng | Đúng 3 cột ngày, giãn đều kín vùng chính, mỗi cột rộng ít nhất 280; không có nửa cột thò ra ở mép phải |
| 2 | Kéo cửa sổ rộng 960 | Hai thanh tự thu. Đúng 3 cột, giãn đều kín vùng chính, không có nửa cột |
| 3 | Phóng to trên màn hình 1920×1080 | Đúng 5 cột, không có nửa cột |
| 4 | Ở 960, cuộn ngang một đoạn rồi dừng | Mép trái khung khớp mép trái một cột; vẫn đúng 3 cột |

#### TC-BL-62 · Lịch ở 960 giữ kiểu xem Tuần 7 cột

| | |
|---|---|
| Truy về | FR-BL-16 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Cửa sổ app rộng 1440. Kiểu xem Lịch: Tuần |
| Dữ liệu | A "Viết báo cáo tuần cho nhóm thiết kế" xếp 08/12, timebox đã đặt 08/12 10:00–11:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch, kéo cửa sổ rộng 960 | Kiểu xem vẫn Tuần, đủ 7 cột T2 07/12–CN 13/12; nút chọn kiểu xem vẫn ghi Tuần |
| 2 | Xem block A | Tiêu đề cắt bằng "…" trong block |
| 3 | Rê chuột lên block A | Thấy đủ tiêu đề "Viết báo cáo tuần cho nhóm thiết kế" |
| 4 | Kéo cửa sổ rộng 1440 | Kiểu xem vẫn Tuần |

## 19. Kéo việc dở về ngày cũ

Kết quả prototype kéo việc (#116).

#### TC-BL-63 · Kéo việc dở về cột ngày dự định cũ thì thành Hoàn thành

| | |
|---|---|
| Truy về | FR-BL-12 |
| Dạng | Biên |
| Ưu tiên | P3 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | P xếp T2 07/12, chưa xong (việc dở, hiện ở cột hôm nay của Bảng) |
| Ghi chú | Kết quả prototype #116 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, kéo P từ cột 08/12 thả vào danh sách của cột 07/12 | P Hoàn thành ở 07/12, thời điểm hoàn thành 07/12 23:59, nằm trong nhóm đã xong của cột 07/12. Có toast Hoàn tác |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-BL-01 | TC-BL-01, TC-BL-50 |
| FR-BL-02 | TC-BL-02, TC-BL-03 |
| FR-BL-03 | TC-BL-05, TC-BL-06, TC-BL-61 |
| FR-BL-04 | TC-BL-05 |
| FR-BL-05 | TC-BL-07 |
| FR-BL-06 | TC-BL-08 |
| FR-BL-07 | TC-BL-09, TC-BL-07, TC-BL-51 |
| FR-BL-08 | TC-BL-10, TC-BL-57 |
| FR-BL-09 | TC-BL-11, TC-BL-12 |
| FR-BL-10 | TC-BL-13, TC-BL-14 |
| FR-BL-11 | TC-BL-15, TC-BL-16 |
| FR-BL-12 | TC-BL-17, TC-BL-56, TC-BL-16, TC-BL-47, TC-BL-63 |
| FR-BL-13 | TC-BL-18, TC-BL-16, TC-BL-56 |
| FR-BL-14 | TC-BL-19, TC-BL-20, TC-BL-21 |
| FR-BL-15 | TC-BL-22, TC-BL-44 |
| FR-BL-16 | TC-BL-23, TC-BL-52, TC-BL-62 |
| FR-BL-17 | TC-BL-24, TC-BL-25, TC-BL-52 |
| FR-BL-18 | TC-BL-26, TC-BL-27, TC-BL-03, TC-BL-25, TC-BL-52 |
| FR-BL-19 | TC-BL-26, TC-BL-28, TC-BL-44 |
| FR-BL-20 | TC-BL-29 |
| FR-BL-21 | TC-BL-30, TC-BL-17, TC-BL-31 |
| FR-BL-22 | TC-BL-31 |
| FR-BL-23 | TC-BL-32, TC-BL-35, TC-BL-10, TC-BL-57, TC-BL-60 |
| FR-BL-24 | TC-BL-32, TC-BL-36, TC-BL-17, TC-BL-29, TC-BL-56 |
| FR-BL-25 | TC-BL-33, TC-BL-15, TC-BL-52 |
| FR-BL-26 | TC-BL-34 |
| FR-BL-27 | TC-BL-35, TC-BL-36, TC-BL-16, TC-BL-56, TC-BL-60 |
| FR-BL-28 | TC-BL-37, TC-BL-38, TC-BL-39, TC-BL-03, TC-BL-36, TC-BL-53, TC-BL-54 |
| FR-BL-29 | TC-BL-37, TC-BL-36, TC-BL-55 |
| FR-BL-30 | TC-BL-40, TC-BL-37, TC-BL-38, TC-BL-55, TC-BL-17 |
| FR-BL-31 | TC-BL-41, TC-BL-42, TC-BL-58, TC-BL-60 |
| FR-BL-32 | TC-BL-42, TC-BL-58 |
| FR-BL-33 | TC-BL-43, TC-BL-44, TC-BL-36 |
| FR-BL-34 | TC-BL-44, TC-BL-36 |
| FR-BL-35 | TC-BL-45, TC-BL-52 |
| FR-BL-36 | TC-BL-46, TC-BL-44 |
| FR-BL-37 | TC-BL-47, TC-BL-29, TC-BL-57 |
| FR-BL-38 | TC-BL-48, TC-BL-49, TC-BL-59 |
| FR-CD-12 | TC-BL-03 |
| GC-08 | TC-BL-28 |
| GC-09 | TC-BL-36, TC-BL-44, TC-BL-54 |
| GC-11 | TC-BL-36 |
| A11Y-01 | TC-BL-13 |
