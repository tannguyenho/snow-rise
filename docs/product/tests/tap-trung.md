# Test case nhóm Chế độ tập trung

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#58); sửa TC-TT-13, 29, 30 theo #74 (#79); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa theo kết quả prototype #115, #116 và #123

Test case cho [`features/tap-trung.md`](../features/tap-trung.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Test case không ghi đồng hồ thì dùng "Đồng hồ: T3 08/12/2026 09:00". Nguồn quyết định: #17, [ADR-0021](../../adr/0021-subtask-co-ke-hoach-va-timer.md), [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md).

Bước nào kiểm một điểm suy ra của `tap-trung.md` mục 7 thì Ghi chú nêu số của điểm đó. Các điểm này đã duyệt ở #58.

Âm thanh, khoá màn hình, ngủ máy và thoát từ khay cần Windows thật, nên các test case đó chạy Thủ công với đồng hồ thật; giờ trong bước là giờ gần đúng.

---

## 1. Vào và ra màn Tập trung

#### TC-TT-01 · ▶ trên dòng việc chạy timer và mở màn trong cửa sổ app

| | |
|---|---|
| Truy về | FR-TT-01, FR-TT-03, FR-TT-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Thanh điều hướng trái đang thu gọn (cài đặt của máy) |
| Dữ liệu | Việc A "Viết báo cáo tuần" xếp 08/12, channel Công việc, Ưu tiên Cao, Kế hoạch 1g, subtask S1 "Gom số liệu" (Kế hoạch 30p) và S2 "Viết phần kết luận", ghi chú "Gửi trước 17:00". Chưa có bản ghi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm ▶ trên dòng A | Timer của A chạy từ 09:00. Màn Tập trung mở **trong cửa sổ app**: cửa sổ giữ kích thước, taskbar vẫn thấy. Thanh trái thu gọn, không có thanh bên phải, không có nút thoát, header không có nút bên phải |
| 2 | Xem hàng việc | Theo thứ tự: ô xong, "Viết báo cáo tuần", Thực tế `0:00:00` đang nhảy giây, Kế hoạch 1g, ⏸, Nghỉ. Không có channel, ưu tiên, mục tiêu, hạn chót. Thời gian là chữ trung tính, không đổ nền màu |
| 3 | Xem phần dưới | Hai dòng subtask: S1 (Thực tế `--:--`, Kế hoạch 30p), S2 (Thực tế `--:--`, Kế hoạch `--:--`); rồi "+ Thêm bước"; rồi ghi chú "Gửi trước 17:00" |
| 4 | Đồng hồ tới 09:42:10 | Thực tế ở hàng việc là `0:42:10` |
| 5 | Bấm nút mở rộng ở hàng trên cùng của dải thanh trái | Thanh trái mở rộng. Header không có nút mở rộng riêng |
| 6 | Esc | Về màn Hôm nay; thanh trái **thu gọn** như cài đặt đã lưu. Dòng A có ⏸ kèm Thực tế, chữ trung tính, không đổ nền màu |
| 7 | Mở rộng thanh trái ở màn Hôm nay. Ctrl+4 | Màn Tập trung hiện A; thanh trái thu gọn |
| 8 | Esc | Màn Hôm nay, thanh trái mở |

Ghi chú: bước 5–8 theo điểm 10.

#### TC-TT-02 · ▶ trên subtask và Bắt đầu trong Chi tiết việc

| | |
|---|---|
| Truy về | FR-TT-01, FR-TT-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, Kế hoạch 30p, chưa có timebox, subtask S1, S2. Việc B "Gọi khách hàng" xếp T2 07/12, Kế hoạch 30p, chưa xong (việc dở) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Bảng, bấm A để mở Chi tiết việc, hover S1, bấm ▶ | Popup đóng. Timer chạy cho A, gắn S1, từ 09:00. Màn Tập trung mở với A, con trỏ ở S1; S1 có ⏸, thời gian chữ trung tính. A có timebox đã đặt 09:00–09:30 |
| 2 | Esc | Về màn Bảng như lúc rời; popup Chi tiết việc không mở lại |
| 3 | Đồng hồ tới 09:10. Mở Chi tiết việc B ở cột hôm nay, bấm Bắt đầu | B được xếp vào 08/12. Timer của A dừng: A có bản ghi 09:00–09:10 gắn S1; timebox của A kết thúc 09:10. Timer chạy cho B; B có timebox đã đặt 09:10–09:40; màn Tập trung mở với B |

Ghi chú: bước 1 theo điểm 37; bước 2 theo điểm 11.

#### TC-TT-03 · Vào từ thanh trái: việc đang chạy, việc chưa xong đầu tiên, hết việc

| | |
|---|---|
| Truy về | FR-TT-02, FR-TT-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | G "Gia hạn tên miền" ở Drift, ngăn Nháp, hạn chót T7 05/12 (hiện ké, đứng đầu vì cũ nhất). C "Gọi khách hàng" xếp 07/12, Kế hoạch 30p, chưa xong (hiện ké). A, B xếp 08/12, chưa xong, theo thứ tự đó. D xếp 08/12, đã xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm mục Tập trung ở thanh trái | Màn hiện C (G ở Drift, dù đứng đầu, bị bỏ qua). Timer không chạy; hàng việc có ▶; không có bản ghi nào mới |
| 2 | Đổi Kế hoạch của C thành 45p | C được xếp vào 08/12, không có toast; nhật ký của C có "Xếp vào hôm nay" |
| 3 | Esc. Bấm ▶ trên B. Esc. Ctrl+4 | Màn hiện B, timer của B đang chạy |
| 4 | Esc. Ở màn Hôm nay, bấm ⏸ trên B rồi xong C, A, B bằng ô xong | G vẫn hiện ké, chưa xong |
| 5 | Ctrl+4 | Màn chỉ có hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn"; không có hàng việc, không có lịch mép phải |

Ghi chú: bước 1 và 5 theo điểm 9; bước 2 theo điểm 38; bước 5 theo điểm 45.

#### TC-TT-04 · Danh sách hôm nay trống; bộ lọc channel không áp

| | |
|---|---|
| Truy về | FR-TT-02 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Bước 1: chưa có việc nào. Bước 2: thêm việc A (channel Cá nhân), B (channel Công việc) xếp 08/12, theo thứ tự đó |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4 | Hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn" |
| 2 | Thêm A, B. Ở màn Hôm nay lọc channel "Công việc" (chỉ còn B). Ctrl+4 | Màn hiện A, không phải B |

#### TC-TT-05 · Esc về màn trước như lúc rời, đóng lớp trên cùng trước

| | |
|---|---|
| Truy về | FR-TT-04 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A (channel Công việc) xếp T5 10/12. Việc B (channel Cá nhân) xếp 10/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay xem 10/12, lọc channel "Công việc". Hover A, bấm ▶ | A được xếp vào 08/12; timer của A chạy; màn Tập trung mở với A |
| 2 | Bấm vào ghi chú, gõ "x", Esc | Con trỏ rời ô ghi chú; vẫn ở màn Tập trung; ghi chú "x" được lưu |
| 3 | Bấm Kế hoạch, Esc | Dropdown đóng; vẫn ở màn Tập trung |
| 4 | Esc | Về màn Hôm nay đang xem 10/12, bộ lọc "Công việc" còn nguyên. Timer vẫn chạy |
| 5 | Ctrl+4, rồi Ctrl+2 | Màn Bảng; timer vẫn chạy, cột 08/12 có A với ⏸ |

Ghi chú: bước 2, 3 theo điểm 12.

## 2. Hàng việc, subtask, ghi chú

#### TC-TT-06 · Sửa Kế hoạch, tiêu đề, ghi chú tại chỗ

| | |
|---|---|
| Truy về | FR-TT-05, FR-TT-06, FR-TT-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Theo thứ tự danh sách 08/12: A Kế hoạch 30p, một bản ghi 07:00:00–07:45:40, chưa có timebox; B Kế hoạch 30p, chưa có timebox; C có timebox đã đặt 11:00–11:30; D có đúng một timebox đã đặt 14:00–14:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4 | Màn hiện A, chưa chạy. Thực tế hiện 45 phút (làm tròn xuống, không phải 46). Lịch: A tạm 09:00–09:30, B tạm 09:30–10:00 |
| 2 | Đổi Kế hoạch của A thành 1g | A tạm 09:00–10:00, B tạm 10:00–10:30. C giữ 11:00–11:30 |
| 3 | Bấm tiêu đề, sửa thành "Viết báo cáo tuần v2", bấm ra ngoài | Tiêu đề lưu; nhật ký của A có dòng đổi tiêu đề |
| 4 | Gõ vào ghi chú "Gửi chị Lan", chờ 1 giây | Ghi chú lưu; nhật ký có "Sửa ghi chú" |
| 5 | Rê chuột vào mép phải, bấm block của D. Đổi Kế hoạch của D thành 1g | Màn hiện D. Timebox của D thành 14:00–15:00 (FR-VIEC-71) |

Ghi chú: bước 3 theo điểm 13.

#### TC-TT-07 · Subtask ở màn Tập trung

| | |
|---|---|
| Truy về | FR-TT-07 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, Kế hoạch 1g, subtask S1, S2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4 | Màn hiện A. S1, S2 có Kế hoạch `--:--`, Thực tế `--:--`; không có ▶ khi chưa hover |
| 2 | Bấm Kế hoạch của S1 | Dropdown 5p–8g, kèm "Bỏ" |
| 3 | Chọn 20p | S1 có Kế hoạch 20p; Kế hoạch của A vẫn 1g |
| 4 | Bấm "+ Thêm bước", gõ "S3", Enter, gõ "S4", Enter, Esc | Có S3, S4 ở cuối; sau mỗi Enter có dòng nhập mới |
| 5 | Kéo S4 lên trên S1 | Thứ tự S4, S1, S2, S3 |
| 6 | Hover S2, bấm ▶ | Timer chạy cho A gắn S2; S2 có ⏸, thời gian chữ trung tính; hàng việc có ▶ |
| 7 | Xong S1 bằng ô xong | S1 mờ, giữ chỗ giữa S4 và S2 |
| 8 | Hover S3, bấm nút xoá | S3 biến mất, không hỏi |
| 9 | Bấm Kế hoạch của S1, chọn "Bỏ" | S1 về `--:--` |

Ghi chú: bước 8 theo điểm 13.

## 3. Xong và dòng kế tiếp

#### TC-TT-08 · Xong subtask, xong việc đưa sẵn dòng kế tiếp

| | |
|---|---|
| Truy về | FR-TT-09, FR-TT-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B, C xếp 08/12, chưa xong, theo thứ tự đó. A có subtask S1, S2 (đã xong), S3 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4. Hover S1, bấm ▶ | Timer chạy cho A gắn S1 từ 09:00 |
| 2 | Đồng hồ tới 09:20. Xong S1 | Timer dừng; bản ghi 09:00–09:20 gắn S1. Con trỏ ở S3 (bỏ qua S2 đã xong), S3 có ▶ sẵn; timer không chạy |
| 3 | Xong S3 | Con trỏ về hàng việc |
| 4 | Đồng hồ tới 09:30. Bấm ▶ ở hàng việc. Đồng hồ tới 09:33. Ctrl+Enter | A Hoàn thành. Bản ghi 09:30–09:33 ở mức việc được lưu dù ngắn hơn 5 phút. Không có toast. Màn hiện B, timer không chạy |
| 5 | Ctrl+Z | A chưa xong lại; màn vẫn hiện B |

Ghi chú: bước 2 theo điểm 40, 42; bước 4: điểm 36 (không toast, đã quyết ở #58). Bước 5: điểm 16.

#### TC-TT-09 · Xong việc cuối danh sách thì về đầu; hết việc thì một dòng

| | |
|---|---|
| Truy về | FR-TT-09 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B, C xếp 08/12, chưa xong, theo thứ tự đó |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên C. Bấm ⏸. Xong C ở màn Tập trung | Màn hiện A (không còn việc chưa xong đứng sau C) |
| 2 | Xong A | Màn hiện B |
| 3 | Xong B | Hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn" |

Ghi chú: điểm 15.

## 4. Timer

#### TC-TT-10 · Một timer; đổi giữa việc, subtask và việc khác

| | |
|---|---|
| Truy về | FR-TT-10, FR-TT-12, FR-BL-32 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, timebox đã đặt 09:00–10:00, subtask S1, S2. B xếp 08/12, Kế hoạch 30p, chưa có timebox |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A | Timer của A chạy từ 09:00; timebox giữ 09:00–10:00 |
| 2 | Đồng hồ tới 09:10. Bấm ▶ ở S1 | Bản ghi 09:00–09:10 ở mức việc. Timer chạy cho A gắn S1. Timebox vẫn 09:00–10:00. Không có toast |
| 3 | Đồng hồ tới 09:20. Bấm ▶ ở S2 | Bản ghi 09:10–09:20 gắn S1. Timer gắn S2. Timebox không đổi |
| 4 | Đồng hồ tới 09:30. Esc, bấm ▶ trên B | Bản ghi 09:20–09:30 gắn S2. Timebox của A kết thúc 09:30; B có timebox đã đặt 09:30–10:00. Chỉ timer của B chạy |
| 5 | Mở Chi tiết việc A | Thực tế của A "30p"; S1 "10p"; S2 "10p" |

#### TC-TT-11 · ⏸ không cắt timebox; ▶ lại là bản ghi mới; xoá subtask đang chạy

| | |
|---|---|
| Truy về | FR-TT-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, timebox đã đặt 09:00–10:00, subtask S1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Đồng hồ tới 09:20. Bấm ⏸ | Bản ghi 09:00–09:20. Timebox giữ 09:00–10:00. Không có trạng thái tạm dừng: hàng việc có ▶ |
| 2 | Đồng hồ tới 09:30. Bấm ▶ | Lần chạy mới từ 09:30; bản ghi 09:00–09:20 không đổi |
| 3 | Đồng hồ tới 09:40. Bấm ▶ ở S1. Đồng hồ tới 09:50. Hover S1, bấm xoá | Bản ghi 09:30–09:40 ở mức việc. Timer dừng; bản ghi 09:40–09:50 được lưu rồi thành bản ghi ở mức việc. Thực tế của A "40p"; không còn timer nào chạy |

Ghi chú: bước 3 theo điểm 18.

#### TC-TT-12 · Thực tế là tổng ở mọi chỗ, cộng phần đang chạy

| | |
|---|---|
| Truy về | FR-TT-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M |
| Dữ liệu | A xếp 08/12, gắn M, Kế hoạch 1g, timebox đã đặt 09:00–10:00, subtask S1. Bản ghi hôm nay: 07:00–07:20 ở mức việc, 07:20–07:30 gắn S1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4. Hover S1, bấm ▶. Đồng hồ tới 09:15 | Hàng việc: Thực tế `0:45:00`. S1: Thực tế `0:25:00`, chữ trung tính |
| 2 | Esc về Hôm nay | Dòng A có ⏸ kèm "45p", chữ trung tính, không đổ nền màu. Cạnh thứ và ngày không có chip việc đang chạy. Tổng Thực tế cuối thanh thêm việc là 00:45 |
| 3 | Mở tab Mục tiêu | Card M có tổng Thực tế 00:45 |
| 4 | Mở màn Lịch | Block của A vẫn 09:00–10:00, vẽ như mọi timebox đã đặt |

Ghi chú: bước 1 theo điểm 41 (Thực tế của S1 nhảy giây); bước 2, 3 theo điểm 17.

#### TC-TT-13 · Chuông khi chạm Kế hoạch

| | |
|---|---|
| Truy về | FR-TT-13, FR-TT-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Đồng hồ thật, loa bật, âm lượng Windows khác 0 |
| Dữ liệu | A Kế hoạch 30p, đã có một bản ghi 20 phút. B Kế hoạch 1g, chưa có bản ghi, subtask S1 Kế hoạch 5p |
| Ghi chú | Thủ công vì cần nghe âm thanh thật. Bước 5, 6 theo điểm 19. Bước 7 theo điểm 7 của #17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A, chờ 10 phút | Đúng lúc Thực tế chạm 30 phút: một tiếng chuông. Không toast, không hộp thoại; đồng hồ vẫn đếm lên |
| 2 | Chờ thêm 5 phút | Không kêu lần nào nữa |
| 3 | Bấm ⏸, rồi ▶ | Không kêu |
| 4 | Bấm ▶ ở S1 của B, chờ 6 phút | S1 vượt Kế hoạch 5p; không kêu |
| 5 | Bấm ▶ trên A (Thực tế 35 phút). Đổi Kế hoạch của A thành 45p, chờ 10 phút | Kêu một lần khi Thực tế chạm 45 phút |
| 6 | Đổi Kế hoạch của B thành 10p. Bấm ▶ ở S1 của B (Thực tế của B 6 phút), chờ 4 phút | Kêu một lần khi tổng Thực tế của B chạm 10 phút |
| 7 | Tắt âm lượng Windows; lặp lại như bước 5 với Kế hoạch 1g | Không nghe thấy chuông |
| 8 | Bật lại âm lượng. Tắt "Tiếng chuông" trong Cài đặt › Tập trung; lặp lại như bước 5 với Kế hoạch 1g30 | Không có chuông |

## 5. Bản ghi thời gian

#### TC-TT-14 · Ngưỡng 5 phút và ngoại lệ xong

| | |
|---|---|
| Truy về | FR-TT-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, subtask S1, S2. Chưa có bản ghi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Đồng hồ tới 09:04:59. Bấm ⏸ | Không có bản ghi. Thực tế `--:--` |
| 2 | Bấm ▶ lúc 09:10. Đồng hồ tới 09:15. Bấm ⏸ | Bản ghi 09:10–09:15 (đúng 5 phút được lưu) |
| 3 | Bấm ▶ lúc 09:20. Đồng hồ tới 09:23. Bấm ▶ ở S1 | Không có bản ghi cho 09:20–09:23. Timer gắn S1 |
| 4 | Đồng hồ tới 09:25. Xong S1 | Bản ghi 09:23–09:25 gắn S1 (kết thúc bằng xong subtask) |
| 5 | Bấm ▶ ở S2 lúc 09:30. Đồng hồ tới 09:32. Xong A | Bản ghi 09:30–09:32 gắn S2; A Hoàn thành |

Ghi chú: bước 3–5 theo điểm 4 của #17.

#### TC-TT-15 · Lần chạy qua 00:00 tách thành hai bản ghi

| | |
|---|---|
| Truy về | FR-TT-15 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Timezone `Asia/Ho_Chi_Minh` |
| Dữ liệu | A xếp 08/12, subtask S1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lần chạy của A từ 23:30 ngày 08/12 tới 00:30 ngày 09/12 | Hai bản ghi của A: 23:30–00:00 ngày làm việc 08/12, 00:00–00:30 ngày làm việc 09/12. Không có việc mới |
| 2 | Lần chạy gắn S1 từ 23:58 tới 00:03 | Hai bản ghi gắn S1: 23:58–00:00 (08/12), 00:00–00:03 (09/12) |
| 3 | Lần chạy từ 23:57 tới 00:01 | Không có bản ghi (cả lần chạy 4 phút) |
| 4 | Đổi timezone hồ sơ sang `Asia/Tokyo` | Hai bản ghi ở bước 1 vẫn thuộc 08/12 và 09/12 |

Ghi chú: bước 2, 3 theo điểm 20. Phần app chạy qua 00:00 trên giao diện: TC-XN-10.

#### TC-TT-16 · Gộp bản ghi chồng giờ

| | |
|---|---|
| Truy về | FR-TT-16 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 17:00 |
| Dữ liệu | A xếp 08/12, subtask S1. Bản ghi: R1 09:00–09:30 và R2 10:00–10:30 ở mức việc; R3 11:00–11:30 gắn S1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Sửa bắt đầu của R2 thành 09:20 | R1 và R2 gộp thành một bản ghi 09:00–10:30 ở mức việc |
| 2 | Sửa bắt đầu của R3 thành 10:15 | R3 thành 10:15–11:30 gắn S1. Bản ghi ở mức việc bị cắt còn 09:00–10:15 |
| 3 | Sửa bắt đầu của R3 thành 08:30 | R3 thành 08:30–11:30. Bản ghi ở mức việc bị cắt hết nên bị xoá. Thực tế của A "3g" |

Ghi chú: bước 2, 3 theo điểm 21.

#### TC-TT-17 · Nhật ký của bản ghi thời gian

| | |
|---|---|
| Truy về | FR-TT-17 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, chưa có bản ghi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Đồng hồ tới 09:20. Bấm ⏸ | Nhật ký của A có dòng thêm bản ghi 09:00–09:20, tác nhân người dùng |
| 2 | Mở dropdown Thực tế, chọn 30p | Dòng thêm bản ghi nhập tay 10 phút |
| 3 | "Sửa bản ghi…", sửa thời lượng bản ghi 09:00–09:20 thành 15p, rồi xoá bản ghi nhập tay | Hai dòng: sửa bản ghi (09:00–09:20 → 09:00–09:15), xoá bản ghi |
| 4 | Xem Chi tiết việc A | Không có mục Bản ghi riêng; các dòng trên nằm trong lịch sử chỉnh sửa |

Tự dừng ghi với tác nhân hệ thống: TC-TT-18.

## 6. Tự dừng

#### TC-TT-18 · Khoá màn hình làm timer tự dừng và cắt timebox

| | |
|---|---|
| Truy về | FR-TT-18, FR-TT-17, FR-TT-27 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Đồng hồ thật, bắt đầu khoảng 09:00 |
| Dữ liệu | A xếp hôm nay, Kế hoạch 1g, timebox đã đặt 09:00–10:00 và 15:00–15:30 |
| Ghi chú | Thủ công vì cần khoá màn hình thật. Bước 3 theo điểm 8 của #17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Chuyển sang app khác | Timer chạy; widget hiện |
| 2 | Khoảng 09:22, bấm Win+L | Timer dừng: bản ghi 09:00–09:22. Timebox thành 09:00–09:25 (cuối làm tròn lên); 15:00–15:30 giữ nguyên; Kế hoạch vẫn 1g |
| 3 | Mở khoá lúc 09:40 | Không có timer chạy, không có toast hay câu hỏi; widget không hiện. Nhật ký của A: bản ghi kết thúc do tự dừng, tác nhân hệ thống |
| 4 | Bấm ▶ trên A, để máy tự khoá theo cài đặt của Windows | Timer dừng lúc Windows khoá |

#### TC-TT-19 · Ngủ, thoát app, đóng xuống khay; nghỉ bị tự dừng

| | |
|---|---|
| Truy về | FR-TT-18, FR-TT-26 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Đồng hồ thật |
| Dữ liệu | A xếp hôm nay, Kế hoạch 2g, chưa có timebox |
| Ghi chú | Thủ công vì cần ngủ máy và thoát từ khay. Bước 5 theo điểm 5 của #17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A lúc t0. Đóng cửa sổ app bằng × | Cửa sổ xuống khay; widget hiện; timer vẫn chạy |
| 2 | 12 phút sau, Thoát ở menu khay. Mở lại app | Không có timer; bản ghi t0 tới lúc thoát; timebox đang diễn ra kết thúc lúc thoát, cuối làm tròn lên |
| 3 | Đợi ít nhất 5 phút. Bấm ▶, 3 phút sau bấm Win+L, mở khoá | Không có bản ghi mới (3 phút). Timebox mới của lần này kết thúc ở bậc 5 phút ngay sau lúc khoá, dài ít nhất 5 phút |
| 4 | Bấm ▶, 10 phút sau cho máy ngủ (Sleep), đánh thức | Bản ghi 10 phút; không có timer; timer không tự chạy lại |
| 5 | Bấm ▶, 6 phút sau bấm Nghỉ, 2 phút sau bấm Win+L, mở khoá sau 5 phút | Bản ghi 6 phút. Nghỉ đã kết thúc, không có chuông lúc khoá hay lúc mở; A ở trạng thái dừng |

#### TC-TT-20 · App tắt đột ngột: timer dừng ở mốc cuối

| | |
|---|---|
| Truy về | FR-TT-19 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, timebox đã đặt 09:00–10:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A lúc 09:00. Cho đồng hồ chạy tới 09:20:30 | Mốc "còn chạy" gần nhất là 09:20 |
| 2 | Giết tiến trình. Đồng hồ: 09:40. Mở lại app | Không có timer chạy. Bản ghi 09:00–09:20. Timebox thành 09:00–09:20. Không có toast |
| 3 | Bấm ▶ lúc 09:45. Đồng hồ tới 09:48:30. Giết tiến trình, mở lại | Không có bản ghi mới (mốc cuối 09:48, lần chạy 3 phút) |

Phần an toàn dữ liệu của cùng tình huống: TC-XN-17.

## 7. Sửa Thực tế

#### TC-TT-21 · Dropdown Thực tế của việc và của subtask

| | |
|---|---|
| Truy về | FR-TT-20, FR-TT-21 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 10:00 |
| Dữ liệu | A xếp 08/12, subtask S1. Bản ghi: R1 08:00–08:30 ở mức việc, R2 08:30–08:40 gắn S1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4 (màn hiện A), bấm Thực tế ở hàng việc | Các mức 5p–30p mờ, từ 45p chọn được. Dưới là R2 rồi R1 (gần nhất trên), rồi "Sửa bản ghi…". Không có Clear |
| 2 | Chọn 1g | Thực tế của A "1g". Có thêm bản ghi nhập tay 09:40–10:00 ở mức việc |
| 3 | Bấm Thực tế của S1 | Các mức 5p, 10p mờ. Dưới là R2 và "Sửa bản ghi…" |
| 4 | Chọn 30p | Thực tế của S1 "30p"; bản ghi nhập tay 20 phút gắn S1, lùi thành 09:20–09:40 để không chồng bản ghi 09:40–10:00. Thực tế của A "1g20" |
| 5 | Bấm Thực tế của A, bấm dòng R1 | Popup Thời gian thực tế mở; lịch bên phải ở 08/12 |

Ghi chú: bước 4 theo điểm 22; bước 5 theo điểm 24.

#### TC-TT-22 · Popup Thời gian thực tế: sửa, đổi ngày, xoá, thêm

| | |
|---|---|
| Truy về | FR-TT-22, FR-TT-24 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 17:00 |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, subtask S1, S2. Bản ghi: R1 08/12 09:00–09:45 và R2 07/12 14:00–14:30 ở mức việc; R3 08/12 10:00–10:20 gắn S1. B có bản ghi 08/12 11:00–11:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Chi tiết việc A, bấm Thực tế, bấm "Sửa bản ghi…" | Popup header "Viết báo cáo tuần". Bên trái: nhóm mức việc (tổng 1:15) với R1 rồi R2; nhóm S1 (0:20) với R3; nhóm S2 chỉ có tên và "+ Thêm khoảng thời gian". Lịch bên phải ở 08/12 |
| 2 | Sửa thời lượng R1 thành 30p | R1 thành 09:00–09:30. Thực tế của A "1g20" |
| 3 | Sửa bắt đầu R1 thành 08:50 | R1 thành 08:50–09:30, thời lượng 40p |
| 4 | Đổi ngày R2 thành 05/12 | R2 thành 05/12 14:00–14:30 |
| 5 | Bấm xoá ở R3 | Không hỏi; R3 biến mất; có toast Hoàn tác; nhóm S1 tổng `--:--` |
| 6 | Bấm Hoàn tác | R3 trở lại |
| 7 | Bấm "+ Thêm khoảng thời gian" ở nhóm S2 | Bản ghi nhập tay 08/12 16:30–17:00 gắn S2 |
| 8 | Đóng popup, mở dropdown Thực tế của S2, bấm "Sửa bản ghi…" | Popup cuộn tới nhóm S2 |

Ghi chú: bước 4 theo điểm 2 của #17; bước 7 theo điểm 1 của #17; bước 1 theo điểm 25.

#### TC-TT-23 · Lịch trong popup Thời gian thực tế

| | |
|---|---|
| Truy về | FR-TT-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 17:00 |
| Dữ liệu | A: R1 08/12 09:00–09:45, R2 07/12 14:00–14:30, timebox đã đặt 08/12 13:00–14:00. B: bản ghi 08/12 11:00–11:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup Thời gian thực tế của A | Lịch ở 08/12. R1 vẽ đậm, có icon xoá. Bản ghi của B mờ. Không vẽ timebox 13:00–14:00 |
| 2 | Kéo thân R1 xuống 10:30 | R1 thành 10:30–11:15; dòng R1 bên trái cập nhật |
| 3 | Co mép trên R1 lên 10:15 | R1 thành 10:15–11:15 |
| 4 | Kéo bản ghi của B | Không di chuyển được |
| 5 | Bấm ‹ | Lịch ở 07/12, hiện R2 |
| 6 | Kéo R2 qua mép trên của lịch về phía 06/12 | R2 dừng ở trong 07/12 |

Ghi chú: bước 6 theo điểm 2 của #17.

#### TC-TT-24 · Giới hạn của bản ghi sửa tay

| | |
|---|---|
| Truy về | FR-TT-24 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 17:00 |
| Dữ liệu | A: R1 08/12 09:00–09:45. Timer của A đang chạy từ 16:40 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Sửa kết thúc R1 thành 17:30 | Không nhận; R1 giữ 09:00–09:45 |
| 2 | Sửa kết thúc R1 thành 00:30 ngày 09/12 | Không nhận |
| 3 | Sửa thời lượng R1 thành 0 | Không nhận |
| 4 | Đổi ngày R1 thành 09/12 | Không chọn được ngày tương lai |
| 5 | Sửa thời lượng R1 thành 3 phút | Nhận: R1 thành 09:00–09:03 |
| 6 | Xem popup | Lần chạy từ 16:40 không có trong danh sách |

Ghi chú: điểm 26, 27.

#### TC-TT-25 · Dropdown Thực tế khi timer đang chạy, việc ở ngày đã qua, việc ở Drift

| | |
|---|---|
| Truy về | FR-TT-20, FR-TT-21 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, chưa có bản ghi. E xếp T2 07/12, đã xong ngày 07/12, chưa có bản ghi. G ở Drift, subtask S1 Kế hoạch 15p |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Đồng hồ tới 09:20. Bấm Thực tế, chọn 1g | Timer dừng trước: bản ghi timer 09:00–09:20. Rồi bản ghi nhập tay 40 phút lùi thành 08:20–09:00. Thực tế "1g"; không có timer chạy |
| 2 | Mở Chi tiết việc E, bấm Thực tế, chọn 30p | Bản ghi nhập tay 07/12 23:29–23:59 |
| 3 | Mở Chi tiết việc G | Không có ô Thực tế; S1 có Kế hoạch 15p, không có Thực tế và ▶ |

Ghi chú: bước 1 theo điểm 22, 23; bước 3 theo điểm 35.

## 8. Nghỉ

#### TC-TT-26 · Nghỉ 5 phút, hết giờ thì chuông kêu và về dòng cũ

| | |
|---|---|
| Truy về | FR-TT-25, FR-TT-26 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, subtask S1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4 (màn hiện A, chưa chạy) | Nút Nghỉ bị disable |
| 2 | Bấm ▶ ở S1. Đồng hồ tới 09:20. Bấm Nghỉ | Bản ghi 09:00–09:20 gắn S1. Nút Nghỉ thành `5:00` đang đếm ngược kèm "Tiếp tục công việc". Hàng việc và subtask vẫn hiện; không có timer chạy |
| 3 | Đồng hồ tới 09:25 | Chuông kêu. Màn về S1 ở trạng thái dừng, ▶ sẵn; timer không tự chạy. Không có bản ghi nào cho 09:20–09:25 |

Ghi chú: bước 1 theo điểm 14; bước 2 theo điểm 28; bước 3 theo điểm 6 của #17. Chuông chỉ kiểm được bằng tai; ở test Giao diện, kiểm lệnh phát chuông qua bản build test.

#### TC-TT-27 · Tiếp tục công việc; ▶ trong lúc nghỉ

| | |
|---|---|
| Truy về | FR-TT-26, FR-TT-27 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, subtask S1. B xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ ở S1 của A. Đồng hồ tới 09:10. Chuyển sang app khác; hover ⏸ của widget, bấm Nghỉ 5 phút | Bản ghi 09:00–09:10 gắn S1. Widget: tiêu đề "Nghỉ 5 phút", số đếm ngược |
| 2 | Đồng hồ tới 09:12. Hover widget, bấm "Tiếp tục công việc" | Nghỉ kết thúc, không kêu. Timer chạy lại cho A gắn S1 từ 09:12; widget hiện S1 |
| 3 | Quay lại app. Đồng hồ tới 09:20. Bấm Nghỉ. Đồng hồ tới 09:21 | Bản ghi 09:12–09:20 gắn S1. Đang đếm ngược |
| 4 | Chuyển sang app khác | Widget hiện "Nghỉ 5 phút" và số đếm ngược |
| 5 | Quay lại app. Rê chuột vào mép phải, bấm block tạm của B, bấm ▶ ở hàng việc | Nghỉ kết thúc, không kêu. Timer chạy cho B |

Ghi chú: bước 4 theo điểm 30; bước 5 theo điểm 29.

## 9. Widget nổi

#### TC-TT-28 · Widget tự hiện, ẩn và nội dung

| | |
|---|---|
| Truy về | FR-TT-27, FR-TT-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, Kế hoạch 1g, subtask S1 "Gom số liệu" (Kế hoạch 30p), S2 (không có Kế hoạch). B xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay (cửa sổ có focus), bấm ▶ trên A | Widget không hiện |
| 2 | Đồng hồ tới 09:10. Thu nhỏ cửa sổ app | Widget hiện: "Viết báo cáo tuần", `0:10:00 / 1:00` nhảy giây, ⏸ |
| 3 | Mở lại cửa sổ app | Widget ẩn |
| 4 | Ở màn Bảng, đóng cửa sổ xuống khay | Widget hiện; timer vẫn chạy |
| 5 | Bấm ⏸ trên widget | Bản ghi 09:00–09:10. Widget vẫn hiện, có ▶ |
| 6 | Bấm ▶ trên widget | Lần chạy mới cho A; widget có ⏸ |
| 7 | Hover ⏸, bấm 👁 | Widget ẩn |
| 8 | Mở cửa sổ app rồi thu nhỏ lại | Widget không hiện (cùng lần chạy) |
| 9 | Mở cửa sổ app, Ctrl+4, hover S1, bấm ▶. Thu nhỏ cửa sổ | Widget hiện lại: tiêu đề "Gom số liệu" (không kèm tên việc), `0:00:00 / 0:30` |
| 10 | Mở cửa sổ app, bấm ▶ ở S2. Thu nhỏ | Widget: tiêu đề S2, `0:00:00 / --:--` |

#### TC-TT-29 · Nút của widget: Xong, cài đặt, bấm mở app

| | |
|---|---|
| Truy về | FR-TT-29, FR-TT-09 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, subtask S1, S2. B xếp 08/12, sau A. Không có việc chưa xong nào khác |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ ở S1. Đồng hồ tới 09:10. Thu nhỏ cửa sổ. Hover ⏸ của widget | Hiện ✓ Xong, Nghỉ 5 phút, ⚙, 👁. Không có nút chuyển việc |
| 2 | Bấm ✓ Xong | S1 xong; bản ghi 09:00–09:10 gắn S1. Widget sang S2, trạng thái dừng, có ▶ |
| 3 | Bấm ▶ trên widget. Đồng hồ tới 09:13. Hover ⏸, bấm ✓ Xong | S2 xong; bản ghi 09:10–09:13 gắn S2 (kết thúc bằng xong). Widget sang A (hàng việc), trạng thái dừng |
| 4 | Hover ▶, bấm ✓ Xong | A Hoàn thành. Widget sang B, trạng thái dừng |
| 5 | Bấm vào tiêu đề trên widget | Cửa sổ app lên trước, ở màn Tập trung với B; widget ẩn |
| 6 | Bấm ▶ ở hàng việc của B. Thu nhỏ cửa sổ. Hover ⏸ của widget, bấm ⚙ | Cửa sổ app lên trước, ở Cài đặt › Tập trung; timer của B vẫn chạy |
| 7 | Thu nhỏ cửa sổ. Hover ⏸ của widget, bấm ✓ Xong | B Hoàn thành. Widget hiện một dòng "Xong hết việc hôm nay" |

Ghi chú: bước 7 theo điểm 32.

#### TC-TT-30 · Cài đặt › Tập trung: hiện việc đang bấm giờ khi rời Snow Rise, tiếng chuông

| | |
|---|---|
| Truy về | FR-TT-30, FR-TT-27 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Cài đặt của máy về mặc định |
| Dữ liệu | A xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Tập trung | "Hiện việc đang bấm giờ khi rời Snow Rise" và "Tiếng chuông" đều bật |
| 2 | Tắt "Hiện việc đang bấm giờ khi rời Snow Rise". Bấm ▶ trên A, thu nhỏ cửa sổ | Widget không hiện; timer vẫn chạy |
| 3 | Xuất dữ liệu ra file JSON | File không có hai cài đặt này (cài đặt của máy) |

Ghi chú: bước 2 theo điểm 31. "Tiếng chuông": TC-TT-13.

## 10. Lịch của hôm nay ở mép phải

#### TC-TT-31 · Lịch mép phải: hiện, ẩn, chọn việc mà timer cũ vẫn chạy

| | |
|---|---|
| Truy về | FR-TT-31, FR-TT-32, FR-TT-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Theo thứ tự danh sách 08/12: A timebox đã đặt 09:00–10:00; C Kế hoạch 30p, chưa có timebox (tạm 10:00–10:30); B timebox đã đặt 11:00–11:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Đồng hồ tới 09:10. Rê chuột vào mép phải | Lịch của hôm nay trượt ra: không có tiêu đề ngày, không có ‹ ›. Có block A, C (tạm), B |
| 2 | Rời chuột khỏi lịch | Lịch ẩn |
| 3 | Bấm H, rồi H | Lịch hiện, rồi ẩn |
| 4 | Bấm H, rồi Esc | Lịch ẩn; vẫn ở màn Tập trung với A |
| 5 | Rê chuột vào mép phải, bấm block B | Màn hiện B, hàng việc có ▶. Timer của A vẫn chạy; không có chip báo |
| 6 | Thu nhỏ cửa sổ | Widget hiện A, không phải B |
| 7 | Mở cửa sổ, rê chuột vào mép phải, bấm block C | Màn hiện C |
| 8 | Đồng hồ tới 09:12. Bấm ▶ ở hàng việc của C | Timer của A dừng: bản ghi 09:00–09:12. Timebox A kết thúc 09:10; C có timebox đã đặt từ 09:10. Timer chạy cho C |
| 9 | Đồng hồ tới 09:20. Bấm ⏸. Rê chuột vào mép phải, bấm block B | Màn hiện B; không có timer nào chạy |

Ghi chú: bước 4 theo điểm 33; bước 7 theo điểm 3 của #17.

#### TC-TT-32 · Việc không có block không chọn được; lịch mép phải chỉ để xem

| | |
|---|---|
| Truy về | FR-TT-31, FR-TT-32 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: Google Calendar đã kết nối, lịch được chọn có sự kiện "Họp nhóm" 08/12 13:00–14:00. Giờ làm 09:00–12:00 |
| Dữ liệu | A xếp 08/12, timebox đã đặt 09:00–10:00. D xếp 07/12, chưa xong (hiện ké). E, F xếp 08/12, mỗi việc Kế hoạch 2g, chưa có timebox |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4, rê chuột vào mép phải | Có block A, sự kiện "Họp nhóm", block tạm E 10:00–12:00. Không có block cho D và F (F không còn chỗ trong giờ làm) |
| 2 | Bấm sự kiện "Họp nhóm" | Popover của sự kiện mở; màn không đổi việc |
| 3 | Kéo block A xuống 10:00 | Không di chuyển; timebox A giữ 09:00–10:00 |
| 4 | Co mép dưới block tạm E | Không đổi; Kế hoạch E vẫn 2g |

Ghi chú: bước 2 theo điểm 3 của #17; bước 3, 4 theo điểm 34.

## 11. Phím

#### TC-TT-33 · Phím ở màn Tập trung

| | |
|---|---|
| Truy về | FR-TT-33 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, subtask S1, S2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4 | Màn hiện A, con trỏ ở hàng việc |
| 2 | ↓ | Con trỏ ở S1 |
| 3 | Space | Timer chạy cho A gắn S1 |
| 4 | Đồng hồ tới 09:10. Space | Timer dừng; bản ghi 09:00–09:10 gắn S1 |
| 5 | Ctrl+Enter | S1 xong; con trỏ ở S2 |
| 6 | D, rồi T, rồi Delete | Không có tác dụng: A vẫn xếp 08/12, không vào Drift, không vào thùng rác |
| 7 | S, gõ "S3", Enter, Esc | Có subtask S3 ở cuối |
| 8 | Bấm vào ghi chú, gõ "h" | Ghi chú có "h"; lịch mép phải không mở |
| 9 | Esc. H | Lịch mép phải hiện |
| 10 | H. N | Popup Thêm việc mở, chip Ngày là hôm nay |
| 11 | Esc. Esc | Popup đóng; rồi về màn trước |

Ghi chú: bước 6 theo điểm 44.

## 12. Biên của dropdown Thực tế

#### TC-TT-34 · Bản ghi phần chênh không đủ chỗ trong ngày

| | |
|---|---|
| Truy về | FR-TT-21 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 00:10 |
| Dữ liệu | A xếp 08/12, có bản ghi 00:00–00:10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đặt Thực tế của A thành 30p | Không có tác dụng: không thêm bản ghi, Thực tế vẫn "10p". Không có bản ghi nào trước 00:00 ngày 08/12 |

Ghi chú: điểm 22.

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-TT-01 | TC-TT-01, TC-TT-02 |
| FR-TT-02 | TC-TT-03, TC-TT-04 |
| FR-TT-03 | TC-TT-01 |
| FR-TT-04 | TC-TT-05, TC-TT-02 |
| FR-TT-05 | TC-TT-01, TC-TT-06 |
| FR-TT-06 | TC-TT-06, TC-TT-03 |
| FR-TT-07 | TC-TT-07 |
| FR-TT-08 | TC-TT-06 |
| FR-TT-09 | TC-TT-08, TC-TT-09, TC-TT-29 |
| FR-TT-10 | TC-TT-10 |
| FR-TT-11 | TC-TT-11 |
| FR-TT-12 | TC-TT-12, TC-TT-10 |
| FR-TT-13 | TC-TT-13 |
| FR-TT-14 | TC-TT-14, TC-TT-08 |
| FR-TT-15 | TC-TT-15 |
| FR-TT-16 | TC-TT-16 |
| FR-TT-17 | TC-TT-17, TC-TT-18 |
| FR-TT-18 | TC-TT-18, TC-TT-19 |
| FR-TT-19 | TC-TT-20 |
| FR-TT-20 | TC-TT-21, TC-TT-25 |
| FR-TT-21 | TC-TT-21, TC-TT-25, TC-TT-34 |
| FR-TT-22 | TC-TT-22 |
| FR-TT-23 | TC-TT-23 |
| FR-TT-24 | TC-TT-22, TC-TT-24 |
| FR-TT-25 | TC-TT-26 |
| FR-TT-26 | TC-TT-26, TC-TT-27, TC-TT-19 |
| FR-TT-27 | TC-TT-28, TC-TT-27, TC-TT-30, TC-TT-18 |
| FR-TT-28 | TC-TT-28, TC-TT-31 |
| FR-TT-29 | TC-TT-29 |
| FR-TT-30 | TC-TT-30, TC-TT-13 |
| FR-TT-31 | TC-TT-31, TC-TT-32 |
| FR-TT-32 | TC-TT-31, TC-TT-32 |
| FR-TT-33 | TC-TT-33 |
| FR-BL-32 | TC-TT-10 |

Dòng FR-BL-32 chỉ ghi test case của file này; test case chính của nó ở [`tests/bang-va-lich.md`](bang-va-lich.md). TC-XN-03, TC-XN-10, TC-XN-17 và TC-SRS-16 cũng truy về FR của nhóm này.
