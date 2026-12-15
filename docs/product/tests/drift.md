# Test case nhóm Drift

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, chờ duyệt (#35), sửa theo #15, #46, sửa theo #16 (#51), sửa theo #17 (#58), sửa theo #18 (#62); sửa theo #24 (#95); sửa theo kết quả prototype #115, #116 và #123

Test case cho [`features/drift.md`](../features/drift.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Test case không ghi đồng hồ thì dùng "Đồng hồ: T3 08/12/2026 09:00". Lịch làm việc mặc định T2–T6. Ngày làm việc là ngày lịch, sang ngày mới lúc 00:00 ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)).

Lịch để tra nhanh: T2 30/11, T2 07/12, T3 08/12, T4 09/12, T5 10/12, T6 11/12, T7 12/12, CN 13/12, T2 14/12, T3 15/12, T4 16/12, T5 17/12, T6 18/12. Tuần ISO: 07/12–13/12 là 2026-W50; 2026 có 53 tuần, 28/12/2026–03/01/2027 là 2026-W53, 04/01–10/01/2027 là 2027-W01.

"Màn Lưu trữ" và "tab Lưu trữ" là Drift trên giao diện. Dữ liệu ghi "ở Tháng tới từ 01/12" nghĩa là việc ở Drift, ngăn Tháng tới, thời điểm vào ngăn T3 01/12/2026 10:00.

---

## 1. Ngăn và vào Drift

Việc vào Nháp, trừ khi người dùng tự chọn ngăn.

#### TC-DRIFT-01 · Các đường thường vào cuối Nháp

| | |
|---|---|
| Truy về | FR-DRIFT-01, FR-DRIFT-02 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | "Gọi thợ sửa máy lạnh" ở Nháp từ 01/12. Việc A "Viết báo cáo tuần" và B "Đọc tài liệu Tauri" xếp T3 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lưu trữ | Sáu ngăn theo thứ tự Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó. Nháp có "Gọi thợ sửa máy lạnh" |
| 2 | Ở Hôm nay, chọn A, bấm D | A ở Drift, ngăn Nháp, cuối ngăn (sau "Gọi thợ sửa máy lạnh"). Có toast Hoàn tác |
| 3 | Mở Chi tiết việc của B, ở chip Ngày chọn "Lưu trữ" mà không chọn ngăn | B ở cuối Nháp, sau A |
| 4 | Bấm phím tắt toàn cục, nhập "Gửi hợp đồng", Enter | "Gửi hợp đồng" ở cuối Nháp, sau B |
| 5 | Xem dữ liệu của A | Thời điểm vào ngăn là lúc bấm D ở bước 2; thời điểm Keep trống |

#### TC-DRIFT-02 · Tự chọn ngăn bằng nút + của ngăn và chip Ngày

| | |
|---|---|
| Truy về | FR-DRIFT-02, FR-DRIFT-04, FR-DRIFT-13, FR-DRIFT-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | "Đi khám mắt" ở Tháng tới từ 01/12. Việc C "Sửa xe đạp" xếp T4 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, bấm nút + của ngăn Tháng tới | Popup Thêm việc mở, chip Ngày là "Lưu trữ · Tháng tới" |
| 2 | Nhập "Mua quà sinh nhật", Enter | Việc ở Tháng tới, sau "Đi khám mắt". Nháp không có việc này |
| 3 | Mở Chi tiết việc của C, mở menu chip Ngày | Menu có lựa chọn Lưu trữ kèm sáu ngăn |
| 4 | Chọn Quý tới | C ở Drift, ngăn Quý tới, thời điểm vào ngăn là lúc chọn. Chip Ngày hiện "Lưu trữ · Quý tới" |

#### TC-DRIFT-03 · Kéo thả vào ngăn đang mở và ngăn đang thu gọn

| | |
|---|---|
| Truy về | FR-DRIFT-02, FR-DRIFT-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Ngăn Năm tới đang thu gọn |
| Dữ liệu | X1, X2 ở 1–2 tuần tới từ 01/12 (theo thứ tự đó). Y ở Năm tới từ 01/12. Việc D, E xếp T3 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, mở tab Lưu trữ, kéo D thả giữa X1 và X2 | D ở 1–2 tuần tới, thứ tự X1, D, X2. Không vào Nháp |
| 2 | Kéo E thả lên tiêu đề ngăn Năm tới (đang thu gọn) | E ở Năm tới, sau Y. Ngăn Năm tới vẫn thu gọn |

#### TC-DRIFT-04 · Rời Drift rồi quay lại thì vào Nháp như lần mới

| | |
|---|---|
| Truy về | FR-DRIFT-02, FR-DRIFT-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | P "Đi khám mắt" ở Tháng tới từ 01/11, thời điểm Keep CN 22/11/2026 20:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, chọn P, bấm T | P xếp 08/12. Dữ liệu của P không còn ngăn, thời điểm vào ngăn, thời điểm Keep |
| 2 | Ở Hôm nay, chọn P, bấm D | P ở cuối Nháp, không về Tháng tới. Thời điểm vào ngăn là lúc bấm D; thời điểm Keep trống |

#### TC-DRIFT-05 · Khôi phục từ thùng rác về ngăn cũ

| | |
|---|---|
| Truy về | FR-DRIFT-03 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Q1, Q ở Quý tới từ 01/12 (theo thứ tự đó), Q2 ở Quý tới từ 02/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, chọn Q1, bấm Delete | Q1 ở thùng rác. Quý tới còn Q, Q2 |
| 2 | Mở Cài đặt › Thùng rác, khôi phục Q1 | Q1 ở Quý tới, cuối ngăn: Q, Q2, Q1. Không vào Nháp |

#### TC-DRIFT-06 · Ngăn không tự chuyển theo thời gian

| | |
|---|---|
| Truy về | FR-DRIFT-01 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | Y "Học vẽ" ở Năm tới từ 01/01/2026. W "Sửa vòi nước" ở 1–2 tuần tới từ 01/11/2026 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy bước trôi và mọi bước tự chạy lúc sang ngày mới, cho đồng hồ chạy tới T2 01/03/2027 00:00 | Y vẫn ở Năm tới, W vẫn ở 1–2 tuần tới. Thời điểm vào ngăn không đổi. Không có thông báo hay dòng nhật ký nào mới |

#### TC-DRIFT-07 · Lưu trữ không nhận lần lặp và việc Hoàn thành

| | |
|---|---|
| Truy về | FR-DRIFT-16 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series hằng ngày "Tập thể dục" có lần 08/12. Việc G "Gửi email" xếp 08/12, đã Hoàn thành |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, kéo lần 08/12 vào tab Lưu trữ | Con trỏ hiện dấu cấm trên tab; thả ra không có gì đổi. Lần 08/12 vẫn xếp 08/12 |
| 2 | Kéo G vào tab Lưu trữ | Con trỏ hiện dấu cấm; G vẫn Hoàn thành ở 08/12 |

## 2. Màn Lưu trữ và tab Lưu trữ

#### TC-DRIFT-08 · Mở màn Lưu trữ

| | |
|---|---|
| Truy về | FR-DRIFT-05, FR-DRIFT-06, FR-DRIFT-09, FR-DRIFT-19 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Claude Code đã kết nối |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem thanh điều hướng trái | Thứ tự Hôm nay, Bảng, Lịch, Tập trung, Lưu trữ |
| 2 | Bấm Ctrl+5 | Màn Lưu trữ mở. Đầu màn có hai nút bộ lọc, ghi `Channel` và `Ưu tiên`, và nút thêm việc. Không có dòng "Đang lọc". Sáu ngăn hiện đủ, ngăn trống cũng có tiêu đề; mỗi ngăn có nút + |
| 3 | Tìm mọi con số đếm | Tab, đầu màn và tiêu đề ngăn không có số việc. Dòng việc không có nhãn ngăn, ngày dự định hay thời gian đã ở Drift |
| 4 | Xem thanh bên phải | Có các tab Hôm nay, Lịch, Mục tiêu, Tìm kiếm, Agent; không có tab Lưu trữ |

#### TC-DRIFT-09 · Ngăn thu gọn giữ qua lần mở app

| | |
|---|---|
| Truy về | FR-DRIFT-07, FR-DRIFT-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN, lần đầu mở màn Lưu trữ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lưu trữ | Mọi ngăn đều mở |
| 2 | Bấm tiêu đề Năm tới và Một ngày nào đó | Hai ngăn đó thu gọn, chỉ còn tiêu đề |
| 3 | Sang Bảng, mở tab Lưu trữ | Năm tới và Một ngày nào đó cũng đang thu gọn |
| 4 | Thoát hẳn app, mở lại, vào màn Lưu trữ | Hai ngăn vẫn thu gọn |

#### TC-DRIFT-10 · Drift trống và ngăn trống

| | |
|---|---|
| Truy về | FR-DRIFT-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lưu trữ | Đầu màn có câu trạng thái trống. Sáu ngăn vẫn hiện, mỗi ngăn có vùng thả |
| 2 | Bấm nút + của 1–2 tuần tới, thêm "Gọi điện cho mẹ" | Câu trạng thái trống biến mất. Việc ở 1–2 tuần tới; năm ngăn còn lại vẫn có vùng thả |

#### TC-DRIFT-11 · Tab Lưu trữ ở Hôm nay, Bảng, Lịch

| | |
|---|---|
| Truy về | FR-DRIFT-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN |
| Dữ liệu | X1, X2 ở 1–2 tuần tới (theo thứ tự đó) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, Bảng, rồi Lịch, mở thanh bên | Cả ba màn có tab Lưu trữ |
| 2 | Ở Lịch, mở tab Lưu trữ | Tab có sáu ngăn, bộ lọc, nút thêm việc, nút + của từng ngăn |
| 3 | Trong tab, kéo X2 lên trên X1 | Thứ tự X2, X1. Mở màn Lưu trữ thấy cùng thứ tự |

## 3. Thêm việc ở Lưu trữ

#### TC-DRIFT-12 · Nút thêm việc, phím N và Ctrl+Enter

| | |
|---|---|
| Truy về | FR-DRIFT-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, bấm nút "+ Thêm việc" ở đầu màn | Popup Thêm việc, chip Ngày "Lưu trữ · Nháp" |
| 2 | Nhập "Việc 1", Enter. Bấm N | Việc 1 ở cuối Nháp. Popup mở lại với chip "Lưu trữ · Nháp" |
| 3 | Esc. Bấm nút + của Một ngày nào đó, nhập "Việc 2", Ctrl+Enter | Việc 2 ở Một ngày nào đó. Popup để trống, chip Ngày vẫn "Lưu trữ · Một ngày nào đó" |
| 4 | Nhập "Việc 3", Enter | Việc 3 ở Một ngày nào đó, sau Việc 2 |

## 4. Đổi ngăn và đổi thứ tự

#### TC-DRIFT-13 · Kéo đổi thứ tự trong ngăn

| | |
|---|---|
| Truy về | FR-DRIFT-14, FR-DRIFT-15, FR-DRIFT-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | N1, N2, N3 ở Nháp từ 01/12 (theo thứ tự đó) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo N3 lên đầu Nháp | Thứ tự N3, N1, N2 |
| 2 | Xem Chi tiết việc của N3 | Nhật ký không có dòng mới. Thời điểm vào ngăn vẫn là 01/12 |

#### TC-DRIFT-14 · Đổi ngăn: không toast, Ctrl+Z, nhật ký

| | |
|---|---|
| Truy về | FR-DRIFT-14, FR-DRIFT-15 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | N1 ở Nháp từ 01/12. M1 ở Tháng tới từ 01/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo N1 thả dưới M1 | N1 ở Tháng tới, sau M1. Không có toast. Thời điểm vào ngăn của N1 là lúc thả |
| 2 | Xem nhật ký của N1 | Có dòng "Chuyển sang ngăn Tháng tới", tác nhân người dùng |
| 3 | Bấm Ctrl+Z | N1 về Nháp, đúng vị trí cũ; thời điểm vào ngăn về 01/12 |
| 4 | Mở Chi tiết việc của M1, ở chip Ngày chọn Năm tới | M1 ở cuối Năm tới. Chip hiện "Lưu trữ · Năm tới". Không có toast |

## 5. Lấy việc ra khỏi Drift

#### TC-DRIFT-15 · Thả vào tab Hôm nay ở một ngày khác

| | |
|---|---|
| Truy về | FR-DRIFT-10, FR-DRIFT-11, FR-DRIFT-17 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | "Đọc tài liệu Tauri" ở 1–2 tuần tới. Việc K1, K2 xếp T5 10/12 chưa xong, K3 xếp T5 10/12 đã xong. Việc H xếp 08/12 chưa xong. Việc dở V0 xếp T2 07/12, chưa xong |
| Ghi chú | Xem hôm nay thì tab Hôm nay hiện đúng danh sách hôm nay, kể cả việc hiện ké (#15, [ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, mở tab Hôm nay | Tab hiện ngày 08/12, đúng danh sách hôm nay như màn Hôm nay: V0 hiện ké ở đầu nhóm chưa xong, rồi H |
| 2 | Bấm › hai lần | Tab hiện 10/12 với K1, K2, rồi K3 trong nhóm đã xong. Không có V0 |
| 3 | Kéo "Đọc tài liệu Tauri" thả giữa K1 và K2 | Việc xếp 10/12, thứ tự K1, "Đọc tài liệu Tauri", K2, K3. Việc không còn ở Lưu trữ. Có toast Hoàn tác |
| 4 | Xem nhật ký của việc | Có dòng ra khỏi Drift, sang 10/12 |
| 5 | Bấm Hoàn tác trên toast | Việc về 1–2 tuần tới, đúng vị trí cũ |

#### TC-DRIFT-16 · Thả vào một giờ trên tab Lịch tạo timebox

| | |
|---|---|
| Truy về | FR-DRIFT-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | R "Viết đề xuất" ở Nháp, Kế hoạch 1g30. S "Gọi ngân hàng" ở Nháp, Kế hoạch mặc định 30p |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, mở tab Lịch, bấm › | Tab Lịch hiện 09/12 |
| 2 | Kéo R thả vào 14:00 | R xếp 09/12, có timebox đã đặt 14:00–15:30 (block nền đặc). Kế hoạch vẫn 1g30. Có toast Hoàn tác |
| 3 | Kéo S thả vào 16:00 | S xếp 09/12, timebox đã đặt 16:00–16:30. Kế hoạch vẫn 30p |
| 4 | Mở tab Hôm nay | Tab cũng đang hiện 09/12, có R và S |

#### TC-DRIFT-17 · Ngày đã qua hiện mờ; quay lại màn thì về hôm nay

| | |
|---|---|
| Truy về | FR-DRIFT-10 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc W xếp T2 07/12, đã xong |
| Ghi chú | Sửa theo #16 ([ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)): ngày đã qua nhận việc thả vào; phần thả kiểm ở TC-DRIFT-43 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, mở tab Hôm nay, bấm ‹ | Tab hiện 07/12, mờ một bậc: chữ, thứ và ngày, thanh tiến độ. Layout như khi xem hôm nay; W ở nhóm đã xong |
| 2 | Mở tab Lịch | Tab Lịch cũng hiện 07/12, mờ một bậc. Không có vạch bây giờ |
| 3 | Dùng ô chọn ngày chọn 18/12 | Cả hai tab hiện 18/12, không mờ |
| 4 | Sang Hôm nay, rồi quay lại màn Lưu trữ | Hai tab hiện 08/12 |

#### TC-DRIFT-18 · Phím T, chip Ngày và ô xong

| | |
|---|---|
| Truy về | FR-DRIFT-17, FR-DRIFT-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | U1, U2, U3 ở Nháp. Việc H xếp 08/12 chưa xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, chọn U1, bấm T | U1 xếp 08/12, cuối nhóm chưa xong (sau H). Có toast Hoàn tác |
| 2 | Mở Chi tiết việc của U2, ở chip Ngày chọn 11/12 | U2 xếp 11/12; chip hiện ngày. Không còn ở Lưu trữ |
| 3 | Bấm ô xong của U3 | U3 Hoàn thành, ngày dự định 08/12. Không có toast (#14) |
| 4 | Bấm ra ngoài ô nhập, Ctrl+Z | U3 về Nháp, chưa xong |

#### TC-DRIFT-19 · Kéo từ tab Lưu trữ vào một cột Bảng

| | |
|---|---|
| Truy về | FR-DRIFT-12, FR-DRIFT-17 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | V "Chuẩn bị họp quý" ở Quý tới |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, mở tab Lưu trữ, kéo V vào cột T6 11/12 | V xếp 11/12, không còn ở Quý tới. Có toast Hoàn tác |

## 6. Lọc

#### TC-DRIFT-20 · Lọc theo channel và Ưu tiên

| | |
|---|---|
| Truy về | FR-DRIFT-18, FR-DRIFT-19 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Dự án cá nhân" |
| Dữ liệu | Ở Nháp: L1 (Công việc, Gấp), L2 (Cá nhân, Cao), L3 (Công việc, Thấp). Ở Tháng tới: L4 (Dự án cá nhân, Gấp). Ở Năm tới: L5 (Cá nhân, Trung bình) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, bấm nút bộ lọc Channel, chọn Công việc và Dự án cá nhân | Hiện L1, L3, L4. Nút Channel ghi `#Công việc +1 ×`, kèm chấm màu của Công việc. Nút Ưu tiên vẫn ghi `Ưu tiên`. Không có dòng "Đang lọc · Bỏ lọc". Năm tới vẫn hiện tiêu đề, không có việc |
| 2 | Bấm nút bộ lọc Ưu tiên, chọn Gấp | Hiện L1, L4. Nút Ưu tiên ghi `Gấp ×` |
| 3 | Bấm × trên nút Ưu tiên | Hiện L1, L3, L4. Nút Ưu tiên về `Ưu tiên`; nút Channel vẫn `#Công việc +1 ×` |
| 4 | Bấm phần tên `#Công việc` trên nút Channel | Danh sách chọn mở lại, Công việc và Dự án cá nhân đang được chọn |
| 5 | Esc. Bấm × trên nút Channel | Hiện đủ L1–L5; hai nút ghi `Channel` và `Ưu tiên` |

#### TC-DRIFT-21 · Lọc không ra việc nào

| | |
|---|---|
| Truy về | FR-DRIFT-19 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Như TC-DRIFT-20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lọc Channel Cá nhân, Ưu tiên Gấp | Không việc nào khớp. Có câu trạng thái kèm nút bỏ lọc; sáu tiêu đề ngăn vẫn hiện. Hai nút ghi `#Cá nhân ×` và `Gấp ×` |
| 2 | Bấm nút bỏ lọc trong câu trạng thái | Hiện đủ L1–L5; hai nút bộ lọc ghi `Channel` và `Ưu tiên` |

#### TC-DRIFT-22 · Bộ lọc dùng chung, giữ khi ẩn, mất khi thoát

| | |
|---|---|
| Truy về | FR-DRIFT-18, FR-DRIFT-20 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Như TC-DRIFT-20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, lọc Ưu tiên Gấp | Hiện L1, L4 |
| 2 | Sang Hôm nay, mở tab Lưu trữ | Tab cũng đang lọc Gấp: L1, L4; nút Ưu tiên ghi `Gấp ×` |
| 3 | Bấm nút + của Nháp, thêm "L6" (Cá nhân, Trung bình) | L6 hiện trong Nháp dù không khớp bộ lọc |
| 4 | Sang Bảng rồi quay lại Hôm nay | Tab Lưu trữ lọc Gấp, không còn hiện L6 |
| 5 | Đóng cửa sổ xuống khay, mở lại | Vẫn lọc Gấp |
| 6 | Thoát hẳn app, mở lại, vào màn Lưu trữ | Không lọc; hiện đủ L1–L6 |

#### TC-DRIFT-23 · Kéo đổi chỗ khi đang lọc

| | |
|---|---|
| Truy về | FR-DRIFT-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Ở Nháp theo thứ tự: A1 (Gấp), B1 (Thấp), A2 (Gấp), B2 (Thấp), A3 (Gấp) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lọc Ưu tiên Gấp | Hiện A1, A2, A3 |
| 2 | Kéo A3 thả giữa A1 và A2 | Hiện A1, A3, A2 |
| 3 | Bấm × trên nút Ưu tiên | Thứ tự đầy đủ: A1, A3, B1, A2, B2. B1, B2 giữ vị trí tương đối |
| 4 | Lọc lại Gấp, kéo A2 lên trên A1 | Hiện A2, A1, A3 |
| 5 | Bấm × trên nút Ưu tiên | A2 ở đầu Nháp: A2, A1, A3, B1, B2 |

## 7. Việc trong Drift

#### TC-DRIFT-24 · Chi tiết việc không có Bắt đầu và Thực tế

| | |
|---|---|
| Truy về | FR-DRIFT-22 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc J "Viết blog" xếp T2 07/12, Kế hoạch 1g, có bản ghi thời gian 45 phút ngày 07/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cho J vào Drift bằng phím D, mở Chi tiết việc | Không có nút Bắt đầu, không có ô Thực tế. Có Kế hoạch 1g, đổi được. Chip Ngày "Lưu trữ · Nháp" |
| 2 | Bấm T, mở lại Chi tiết việc | Có nút Bắt đầu. Ô Thực tế hiện 45p |

#### TC-DRIFT-25 · Phím ở màn Lưu trữ

| | |
|---|---|
| Truy về | FR-DRIFT-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Ngăn Tháng tới đang thu gọn |
| Dữ liệu | N1 ở Nháp. M1 ở Tháng tới. Q1 ở Quý tới |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, chọn N1, bấm ↓ | Q1 được chọn; M1 bị bỏ qua vì Tháng tới thu gọn |
| 2 | Bấm Space | Không có gì đổi; Q1 chưa xong |
| 3 | Bấm F | Không mở màn Tập trung |
| 4 | Bấm D | Không có gì đổi; Q1 vẫn ở Quý tới |
| 5 | Bấm Ctrl+D | Bản sao của Q1 nằm ngay dưới Q1, ở Quý tới |
| 6 | Mở tab Tìm kiếm, tìm "Q1", chọn kết quả là việc gốc, bấm F | Không mở màn Tập trung |

#### TC-DRIFT-26 · Màn Tập trung không chọn được việc ở Drift

| | |
|---|---|
| Truy về | FR-DRIFT-24 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | N1 ở Nháp, hạn chót 08/12 (hiện ké, đứng đầu danh sách hôm nay). H xếp 08/12 |
| Ghi chú | Màn Tập trung không có danh sách đổi việc; chỉ đổi việc qua lịch của hôm nay ở mép phải (FR-TT-02, 32; #17) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+4. Rê chuột vào mép phải | Màn hiện H, không phải N1. Lịch mép phải không có block của N1 |
| 2 | Esc. Mở tab Tìm kiếm, tìm "N1"; rồi mở màn Lưu trữ | Dòng việc của N1 ở cả hai chỗ không có ▶, kể cả khi hover. Hover dòng việc của H ở Hôm nay thì có ▶ |

#### TC-DRIFT-27 · Hạn chót của việc trong Drift

| | |
|---|---|
| Truy về | FR-DRIFT-17, FR-DRIFT-25, FR-HN-13, FR-HN-14, FR-HN-15, FR-HN-16 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Z1 ở Tháng tới, hạn chót T3 08/12 (chỉ có ngày). Z2 ở Năm tới, hạn chót T2 07/12 17:00. Z3 ở Nháp, hạn chót T6 18/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Hôm nay | Z1 và Z2 hiện ké ở đầu nhóm chưa xong, không có Z3. Z1 có "Hạn hôm nay", không có màu nhấn; Z2 có tag "Quá hạn". Cả hai có nhãn "Lưu trữ · <ngăn>" và không có ▶, kể cả khi hover |
| 2 | Mở màn Lưu trữ | Z1 vẫn ở Tháng tới, Z2 ở Năm tới, đúng vị trí. Z2 có tag "Quá hạn". Z3 ở Nháp có `Hạn 18/12`, không có màu nhấn |
| 3 | Đồng hồ tới T4 09/12/2026 00:00 | Z1 quá hạn, vẫn ở Tháng tới, vẫn hiện ké ở Hôm nay, có tag "Quá hạn". Không có thay đổi nào khác của Z1, Z2, Z3 |
| 4 | Ở Hôm nay, kéo Z2 sang một chỗ khác trong nhóm chưa xong | Z2 xếp vào hôm nay: ngày dự định 09/12, không còn ở Năm tới, vẫn có tag "Quá hạn". Không có toast. Z1 vẫn ở Tháng tới |
| 5 | Mở chi tiết Z2, xem nhật ký | Có dòng "Xếp vào hôm nay" |
| 6 | Esc. Ctrl+Z | Z2 về Năm tới, đúng vị trí cũ, lại hiện ké ở đầu nhóm chưa xong |
| 7 | Hover dòng Z1 | Không có ▶, không có ô Thực tế |
| 8 | Bấm Kế hoạch trên dòng Z1, chọn 1g | Z1 có Kế hoạch 1g, xếp vào hôm nay: ngày dự định 09/12, không còn ở Tháng tới. Không có toast |
| 9 | Chọn Z2, bấm T | Z2 xếp 09/12, không còn ở Năm tới; có toast Hoàn tác; Z2 rời khối hiện ké, nằm ngay dưới khối (đầu các việc của hôm nay) |

## 8. Trôi vào Drift

Logic nghiệp vụ Rust thuần, đồng hồ giả. Một test case Giao diện kiểm phần hiện ra.

#### TC-DRIFT-28 · Việc dở trôi vào Nháp khi hết ngày thứ 4

| | |
|---|---|
| Truy về | FR-DRIFT-26, FR-DRIFT-27, FR-DRIFT-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T2 07/12/2026 09:00. App chạy liên tục |
| Dữ liệu | A "Chuẩn bị slide" xếp T2 07/12. "Gọi thợ" ở Nháp từ 01/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T5 10/12/2026 23:59 | A là việc dở, ngày dự định 07/12, chưa trôi |
| 2 | Đồng hồ tới T6 11/12/2026 00:00 | A ở Nháp, sau "Gọi thợ". Ngày dự định trống. Nhật ký của A có một dòng "Trôi vào Lưu trữ" lúc 11/12 00:00, tác nhân hệ thống |
| 3 | Chạy lại bước trôi | Không có gì đổi, không có dòng nhật ký mới |

#### TC-DRIFT-29 · Đếm theo lịch làm việc

| | |
|---|---|
| Truy về | FR-DRIFT-26 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T5 10/12/2026 09:00 |
| Dữ liệu | B1 xếp T5 10/12. B2 xếp T7 12/12 (ngoài lịch làm việc) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T3 15/12/2026 00:00 | B1 chưa trôi (đã đếm T5, T6, T2) |
| 2 | Đồng hồ tới T4 16/12/2026 00:00 | B1 trôi, nhật ký lúc 16/12 00:00. B2 chưa trôi (đã đếm T2, T3) |
| 3 | Đồng hồ tới T6 18/12/2026 00:00 | B2 trôi, nhật ký lúc 18/12 00:00 |
| 4 | Làm lại từ đầu với lịch làm việc cả tuần. Đồng hồ tới T2 14/12/2026 00:00 | B1 trôi (T5, T6, T7, CN), nhật ký lúc 14/12 00:00 |

#### TC-DRIFT-30 · (bỏ) Đổi lịch làm việc giữa chừng

Bỏ ở #79: bản 1.0 không đổi được lịch làm việc, ngày làm việc cố định Thứ Hai–Thứ Sáu (#74). Kiểm lại khi có đổi lịch làm việc (sau 1.0).

#### TC-DRIFT-31 · Không miễn vì có hoạt động; đổi ngày thì đếm lại

| | |
|---|---|
| Truy về | FR-DRIFT-26 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T2 07/12/2026 09:00 |
| Dữ liệu | A xếp T2 07/12, có hai subtask. B xếp T2 07/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T4 09/12 10:00. Đặt Thực tế của A thành 30p; đổi ngày dự định của B thành 09/12 | A vẫn xếp 07/12, có bản ghi nhập tay 23:29–23:59 ngày 07/12 (FR-TT-21). B xếp 09/12 |
| 2 | Đồng hồ tới T5 10/12 10:00. Xong một subtask của A | A vẫn là việc dở xếp 07/12, một subtask đã xong |
| 3 | Đồng hồ tới T6 11/12/2026 00:00 | A trôi. B chưa trôi (đếm lại từ T4: T4, T5) |
| 4 | Đồng hồ tới T3 15/12/2026 00:00 | B trôi (T4, T5, T6, T2) |

#### TC-DRIFT-32 · Việc quá hạn và instance không trôi

| | |
|---|---|
| Truy về | FR-DRIFT-26 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T2 07/12/2026 09:00 |
| Dữ liệu | B xếp T2 07/12, hạn chót T3 08/12 17:00. E xếp T2 07/12, hạn chót T6 18/12. Series hằng ngày C từ 07/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T6 11/12/2026 00:00 | B không trôi, vẫn là việc dở quá hạn. E trôi vào Nháp. Không instance nào của C vào Drift |
| 2 | Đồng hồ tới T7 19/12/2026 00:00 | E vẫn ở Nháp, đã quá hạn. B vẫn là việc dở |

#### TC-DRIFT-33 · Mở app sau nhiều ngày: nhiều việc trôi một lần

| | |
|---|---|
| Truy về | FR-DRIFT-27, FR-DRIFT-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T2 07/12/2026 18:00. Thoát hẳn app |
| Dữ liệu | "Gọi thợ" ở Nháp. A2 rồi A xếp T2 07/12 (A2 trên A). C xếp T4 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T5 17/12/2026 09:00. Mở app | Nháp: "Gọi thợ", A2, A, C. Nhật ký: A2 và A lúc 11/12 00:00; C lúc 15/12 00:00 |
| 2 | Thoát hẳn, mở lại app | Không có gì đổi, không có dòng nhật ký mới |

#### TC-DRIFT-34 · Bỏ hạn chót đã qua thì trôi lúc 00:00 kế tiếp

| | |
|---|---|
| Truy về | FR-DRIFT-26, FR-DRIFT-27, FR-DRIFT-28 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T2 07/12/2026 09:00. App chạy liên tục, trừ bước 2 |
| Dữ liệu | B xếp T2 07/12, hạn chót T3 08/12 17:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T2 14/12/2026 10:00. Bỏ hạn chót của B | B là việc dở, chưa trôi |
| 2 | Đồng hồ tới 15:00. Thoát hẳn app, mở lại | Bước trôi chạy khi mở app, nhưng B chưa trôi: thời điểm trôi của B là 15/12 00:00, còn ở phía trước |
| 3 | Đồng hồ tới T3 15/12/2026 00:00 | B trôi vào Nháp. Nhật ký lúc 15/12 00:00, không phải 11/12 00:00 hay 14/12 15:00 |

#### TC-DRIFT-35 · Trôi lặng lẽ: không thông báo, không hoàn tác, timer dừng

| | |
|---|---|
| Truy về | FR-DRIFT-28 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T2 07/12/2026 23:00 |
| Dữ liệu | A xếp T2 07/12. Việc K xếp T5 10/12 |
| Ghi chú | Timer phải bắt đầu khi A còn là việc của hôm nay: ▶ hay Bắt đầu trên một việc dở thì xếp nó vào hôm nay (FR-VIEC-72), và nó sẽ không trôi. Vì vậy timer chạy qua nhiều ngày; đây là kịch bản biên, chỉ để kiểm timer dừng khi trôi. Sửa theo #51 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A lúc 23:30 | Timer của A chạy. A vẫn xếp 07/12 |
| 2 | Đồng hồ tới T5 10/12/2026 23:50, timer vẫn chạy. Đổi Priority của K thành Cao | K có Priority Cao. A là việc dở, ngày dự định vẫn 07/12 |
| 3 | Đồng hồ tới T6 11/12/2026 00:00 | A ở Nháp. Timer dừng; A có bốn bản ghi thời gian, mỗi ngày một bản: 07/12 23:30–00:00, rồi trọn ngày 08/12, 09/12, 10/12 (FR-TT-15; #17 thay "một bản ghi thuộc ngày bắt đầu"). Timebox đã đặt mà ▶ tạo cho A (từ 23:30, dài theo timer) kết thúc lúc 11/12 00:00 (FR-DRIFT-28, FR-BL-32). Không có thông báo Windows, không có toast |
| 4 | Bấm Ctrl+Z | Priority của K về Trung bình. A vẫn ở Nháp |

## 9. Agent dọn Drift

Agent giả (khuôn mục 10). Agent ghi thẳng, không có thẻ duyệt (#18); test case ở đây kiểm việc nào đến lượt hỏi và tác dụng. Khối Đã thay đổi kiểm ở [`tests/agent.md`](agent.md).

#### TC-DRIFT-36 · (bỏ) Ứng viên của Morning Rise

Bỏ cùng FR-DRIFT-29 ở #18 ([ADR-0023](../../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)): không còn thẻ kế hoạch ngày.

#### TC-DRIFT-37 · Keep / Let go chỉ hỏi đúng việc

| | |
|---|---|
| Truy về | FR-DRIFT-30, FR-DRIFT-31, FR-DRIFT-04 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả, đã kết nối. Đồng hồ: CN 13/12/2026 20:00 |
| Dữ liệu | N1 ở Nháp từ 01/12. P "Đi khám mắt" ở Tháng tới từ 01/12. Q "Học vẽ" ở Năm tới từ T4 09/12. R "Sửa xe đạp" ở 1–2 tuần tới từ 20/11, Keep CN 29/11 (W48). S "Đọc sách X" ở Một ngày nào đó từ 01/11, Keep CN 08/11 (W45). Agent giả: `get_drift_review`; rồi `review_drift` Keep P, Let go S |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn agent "Dọn Drift" | `review` của `get_drift_review` có P rồi S; N1 (Nháp) chỉ có trong `draft`. Không có Q (vào ngăn trong tuần này), R (Keep ở W48) |
| 2 | Lượt xong | Không có thẻ duyệt. S ở thùng rác. P vẫn ở Tháng tới, đúng vị trí, thời điểm Keep là lúc `review_drift` chạy. N1, Q, R không đổi. Khối Đã thay đổi có hai dòng P, S |

Ghi chú: tuần hiện tại là 2026-W50 (07/12–13/12); Keep ở W45 thì hỏi lại từ W49.

#### TC-DRIFT-38 · Keep thì không hỏi lại trong 4 tuần, kể cả qua năm

| | |
|---|---|
| Truy về | FR-DRIFT-30 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Không có |
| Dữ liệu | P ở Tháng tới từ 01/12/2026, Keep CN 13/12/2026 20:00 (2026-W50) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách việc đến lượt hỏi Keep / Let go với tuần hiện tại là 2026-W51, 2026-W52, 2026-W53 | Không có P |
| 2 | Tính với tuần hiện tại 2027-W01 | Có P |

#### TC-DRIFT-39 · Hoàn tác Keep / Let go; việc không được trả lời thì không đổi

| | |
|---|---|
| Truy về | FR-DRIFT-31 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Như TC-DRIFT-37 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Làm như TC-DRIFT-37 bước 1–2. Bấm Hoàn tác cả lượt ở khối | S về Một ngày nào đó, đúng vị trí cũ, thời điểm Keep vẫn là 08/11. Thời điểm Keep của P trống như trước |
| 2 | Nhắn "Dọn Drift"; agent giả chỉ đọc rồi hỏi bằng `ask_user`; không trả lời | P và S không đổi; thời điểm Keep không đổi; không có khối Đã thay đổi |

#### TC-DRIFT-40 · Agent xếp Nháp vào ngăn, ghi thẳng

| | |
|---|---|
| Truy về | FR-DRIFT-32 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả, đã kết nối. Đồng hồ: CN 13/12/2026 20:00 |
| Dữ liệu | N1, N2, N3, N4 ở Nháp theo thứ tự đó. M1 ở Tháng tới. Agent giả, một lượt: `update_tasks` chuyển N1 sang 1–2 tuần tới, N3 sang Tháng tới, N4 sang Quý tới (`bin`); `review_drift` Let go N2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn agent "Xếp Nháp giúp tôi", lượt xong | Không có thẻ duyệt. N1 ở 1–2 tuần tới; N3 ở Tháng tới sau M1; N4 ở Quý tới; N2 ở thùng rác. Nhật ký của N1, N3, N4 ghi chuyển ngăn, tác nhân agent; thời điểm vào ngăn của chúng là lúc chuyển |
| 2 | Bấm Hoàn tác cả lượt ở khối | N1–N4 về Nháp, đúng thứ tự cũ |

#### TC-DRIFT-41 · Agent tạo hay chuyển việc vào ngăn nó chọn

| | |
|---|---|
| Truy về | FR-DRIFT-33 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả, đã kết nối |
| Dữ liệu | Việc A "Gia hạn hộ chiếu" xếp 08/12. Series hằng ngày S có lần 08/12. Agent giả, một lượt: tạo "Đổi nhà mạng" ngăn Tháng tới; tạo "Học tiếng Nhật" không chọn ngăn; chuyển A vào Drift ngăn Năm tới; chuyển lần 08/12 của S vào Drift ngăn Tháng tới |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn agent, lượt xong | Không có thẻ duyệt. "Đổi nhà mạng" ở cuối Tháng tới; "Học tiếng Nhật" ở cuối Nháp; A ở cuối Năm tới, không còn ngày dự định. Tool chuyển lần của S trả lỗi; lần vẫn ở 08/12. Nhật ký của ba việc ghi tác nhân agent |

#### TC-DRIFT-42 · Lần chạy đầu tiên của bước trôi

| | |
|---|---|
| Truy về | FR-DRIFT-27, FR-DRIFT-28 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Hồ sơ chưa có lần chạy nào của bước trôi. Đồng hồ: T5 17/12/2026 09:00 |
| Dữ liệu | Nhập thay thế toàn bộ một file có việc A xếp T2 07/12, chưa xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập file, rồi chạy bước trôi | A ở Nháp. Nhật ký lúc 11/12 00:00 (chỉ dùng 00:00 ngay sau ngày thứ 4, vì chưa có lần chạy trước) |
| 2 | Chạy lại bước trôi | Không có gì đổi |

## 10. Thả vào ngày đã qua

#### TC-DRIFT-43 · Thả từ Drift vào ngày đã qua để ghi lại việc đã làm

| | |
|---|---|
| Truy về | FR-DRIFT-11, FR-DRIFT-17, FR-BL-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Ở Nháp theo thứ tự: "Gọi thợ", R "Gọi ngân hàng" (Kế hoạch 30p), R2 "Viết đề xuất" (Kế hoạch 1g30). Việc W xếp T2 07/12, Hoàn thành lúc 07/12 17:00 |
| Ghi chú | #16, ADR-0019: thay "ngày đã qua không nhận việc thả vào" của TC-DRIFT-17 cũ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, mở tab Hôm nay, bấm ‹ | Tab hiện 07/12, mờ một bậc; W ở nhóm đã xong |
| 2 | Kéo R thả vào tab | R rời Nháp, Hoàn thành ở 07/12, thời điểm hoàn thành T2 07/12 23:59. R nằm trong nhóm đã xong, trên W. Không có bản ghi thời gian mới. Có toast Hoàn tác |
| 3 | Bấm Hoàn tác trên toast | R về Nháp, giữa "Gọi thợ" và R2, chưa xong. Tab 07/12 chỉ còn W |
| 4 | Kéo R thả vào tab lần nữa, rồi mở Chi tiết việc của R, xem nhật ký | R Hoàn thành ở 07/12 như bước 2. Nhật ký có dòng ra khỏi Drift sang 07/12 và dòng hoàn thành |
| 5 | Esc. Mở tab Lịch, kéo R2 thả vào 10:00 | Tab Lịch hiện 07/12. R2 rời Nháp, Hoàn thành ở 07/12, có timebox đã đặt 10:00–11:30; thời điểm hoàn thành T2 07/12 11:30. Kế hoạch vẫn 1g30. Có toast Hoàn tác |
| 6 | Mở tab Hôm nay | Nhóm đã xong của 07/12, mới ở trên: R (23:59), W (17:00), R2 (11:30). Nhóm chưa xong trống. Nháp chỉ còn "Gọi thợ" |

## 11. Kết quả prototype dời và kéo việc

Việc tới hạn hôm nay không trôi (#115); thả lên tiêu đề ngăn (#116).

#### TC-DRIFT-44 · Việc tới hạn hôm nay không trôi

| | |
|---|---|
| Truy về | FR-DRIFT-26 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T2 07/12/2026 09:00 |
| Dữ liệu | D1 xếp T2 07/12, hạn chót T6 11/12 17:00. D2 xếp T2 07/12, hạn chót T6 11/12 (chỉ có ngày). E xếp T2 07/12, không có hạn chót |
| Ghi chú | Kết quả prototype #115 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T6 11/12/2026 00:00 | E trôi vào Nháp. D1, D2 không trôi (hạn chót là hôm nay): vẫn là việc dở, hiện ké có `Hạn 17:00` và `Hạn hôm nay`, có ▶ |
| 2 | Đồng hồ tới T7 12/12/2026 00:00 | D1, D2 quá hạn, vẫn không trôi, có tag "Quá hạn" |

#### TC-DRIFT-45 · Thả lên tiêu đề ngăn đang mở thì vào cuối ngăn

| | |
|---|---|
| Truy về | FR-DRIFT-14 |
| Dạng | Biên |
| Ưu tiên | P3 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Mọi ngăn đang mở |
| Dữ liệu | Ngăn Tháng tới có T1, T2. Ngăn Nháp có N1 |
| Ghi chú | Kết quả prototype #116 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lưu trữ, kéo N1 thả lên tiêu đề ngăn Tháng tới | N1 vào cuối Tháng tới: T1, T2, N1 |
| 2 | Thu gọn Tháng tới, kéo T1 thả lên tiêu đề ngăn Nháp | T1 vào cuối Nháp, như khi thả lên tiêu đề một ngăn đang thu gọn |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-DRIFT-01 | TC-DRIFT-01, TC-DRIFT-06 |
| FR-DRIFT-02 | TC-DRIFT-01, TC-DRIFT-02, TC-DRIFT-03, TC-DRIFT-04 |
| FR-DRIFT-03 | TC-DRIFT-05 |
| FR-DRIFT-04 | TC-DRIFT-02, TC-DRIFT-04, TC-DRIFT-13, TC-DRIFT-37 |
| FR-DRIFT-05 | TC-DRIFT-08 |
| FR-DRIFT-06 | TC-DRIFT-08 |
| FR-DRIFT-07 | TC-DRIFT-09 |
| FR-DRIFT-08 | TC-DRIFT-10 |
| FR-DRIFT-09 | TC-DRIFT-08 |
| FR-DRIFT-10 | TC-DRIFT-15, TC-DRIFT-17 |
| FR-DRIFT-11 | TC-DRIFT-15, TC-DRIFT-16, TC-DRIFT-43 |
| FR-DRIFT-12 | TC-DRIFT-03, TC-DRIFT-09, TC-DRIFT-11, TC-DRIFT-19 |
| FR-DRIFT-13 | TC-DRIFT-02, TC-DRIFT-12 |
| FR-DRIFT-14 | TC-DRIFT-02, TC-DRIFT-13, TC-DRIFT-14, TC-DRIFT-45 |
| FR-DRIFT-15 | TC-DRIFT-13, TC-DRIFT-14 |
| FR-DRIFT-16 | TC-DRIFT-07 |
| FR-DRIFT-17 | TC-DRIFT-15, TC-DRIFT-18, TC-DRIFT-19, TC-DRIFT-27, TC-DRIFT-43 |
| FR-DRIFT-18 | TC-DRIFT-20, TC-DRIFT-22 |
| FR-DRIFT-19 | TC-DRIFT-08, TC-DRIFT-20, TC-DRIFT-21 |
| FR-DRIFT-20 | TC-DRIFT-22 |
| FR-DRIFT-21 | TC-DRIFT-23 |
| FR-DRIFT-22 | TC-DRIFT-24 |
| FR-DRIFT-23 | TC-DRIFT-18, TC-DRIFT-25 |
| FR-DRIFT-24 | TC-DRIFT-26 |
| FR-DRIFT-25 | TC-DRIFT-27 |
| FR-DRIFT-26 | TC-DRIFT-28, TC-DRIFT-29, TC-DRIFT-31, TC-DRIFT-32, TC-DRIFT-34, TC-DRIFT-44 |
| FR-DRIFT-27 | TC-DRIFT-28, TC-DRIFT-33, TC-DRIFT-34, TC-DRIFT-42 |
| FR-DRIFT-28 | TC-DRIFT-28, TC-DRIFT-33, TC-DRIFT-34, TC-DRIFT-35, TC-DRIFT-42 |
| FR-DRIFT-30 | TC-DRIFT-37, TC-DRIFT-38 |
| FR-DRIFT-31 | TC-DRIFT-37, TC-DRIFT-39 |
| FR-DRIFT-32 | TC-DRIFT-40 |
| FR-DRIFT-33 | TC-DRIFT-41 |
| FR-BL-12 | TC-DRIFT-43 |
| FR-HN-13 | TC-DRIFT-27 |
| FR-HN-14 | TC-DRIFT-27 |
| FR-HN-15 | TC-DRIFT-27 |
| FR-HN-16 | TC-DRIFT-27 |
