# Test case nhóm Hôm nay

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#46), sửa theo #16 (#51); sửa theo #24 (#95); thêm TC-HN-39 theo #110 (#148); sửa theo kết quả prototype #115, #116 và #123

Test case cho [`features/hom-nay.md`](../features/hom-nay.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Test case không ghi đồng hồ thì dùng "Đồng hồ: T3 08/12/2026 09:00".

Lịch tuần tham chiếu để tra nhanh: T2 07/12, T3 08/12, T4 09/12, T5 10/12, T6 11/12, T7 12/12, CN 13/12. Với hôm nay là 08/12: "Hôm qua" là 07/12, "Ngày mai" là 09/12.

Bước nào kiểm một điểm suy ra (đã duyệt ở #46) của `hom-nay.md` mục 7 thì Ghi chú nêu số của điểm đó. Điểm suy ra của [`features/bang-va-lich.md`](../features/bang-va-lich.md) mục 7 thì ghi kèm tên file.

Sửa theo #16: ngày mới bắt đầu lúc 00:00, không còn mốc đầu ngày ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)); ngày đã qua nhận việc thả vào ([ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)); bộ lọc là một nút (FR-BL-14); cột hôm nay của Bảng là danh sách hôm nay ([ADR-0020](../../adr/0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md)).

---

## 1. Khung cửa sổ

#### TC-HN-01 · Thu gọn hai thanh, cửa sổ nhớ trạng thái

| | |
|---|---|
| Truy về | FR-HN-01, FR-HN-02 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Cài đặt của máy về mặc định |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Màn Hôm nay. Thanh điều hướng trái và thanh bên phải đều mở. Body có header ở trên, cột mục tiêu bên trái, phần ngày bên phải; phần ngày từ trên xuống là thứ và ngày, thanh tiến độ, thanh thêm việc, danh sách |
| 2 | Thu gọn thanh điều hướng trái | Thanh trái thành một dải icon |
| 3 | Thu gọn thanh bên phải | Thanh bên thành một dải icon. Cột mục tiêu vẫn rộng như trước, không thu gọn |
| 4 | Sang màn Bảng | Hai thanh vẫn thu gọn |
| 5 | Thoát hẳn app từ khay, mở lại | Hai thanh vẫn thu gọn |
| 6 | Mở lại thanh trái, thoát hẳn, mở lại | Thanh trái mở, thanh bên vẫn thu gọn |

## 2. Danh sách hôm nay

Danh sách gồm việc của hôm nay và các việc hiện ké; dữ liệu của việc hiện ké giữ nguyên ([ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)).

#### TC-HN-02 · Danh sách gồm việc của hôm nay, việc dở và việc tới hạn

| | |
|---|---|
| Truy về | FR-HN-12, FR-HN-14, FR-HN-17 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12, chưa xong. B "Đọc email" xếp 08/12, đã xong. C "Gọi khách hàng" xếp T2 07/12, chưa xong. D "Sửa máy in" xếp T6 04/12, chưa xong. E "Nộp hồ sơ" ở Drift, ngăn Tháng tới, hạn chót 08/12 17:00. G "Gia hạn tên miền" ở Drift, ngăn Nháp, hạn chót T7 05/12 (chỉ có ngày). H "Trả lời thầu" xếp 08/12, hạn chót T2 07/12 12:00. I "Họp nhóm" xếp T5 10/12, không hạn chót. J "Học Rust" ở Nháp, không hạn chót. Series hằng ngày K "Đọc sách": lần 07/12 chưa xong, lần 08/12 chưa xong. Thứ tự của 08/12: A, H, K |
| Ghi chú | D chưa trôi vào Drift: số ngày bị hoãn mới là 2 (04/12, 07/12; đếm tới hôm qua, drift.md mục 3.10). Thứ tự giữa các việc hiện ké: điểm 5 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Nhóm chưa xong: D, G, C, E (hiện ké, cũ nhất ở trên), rồi A, H, lần 08/12 của K. Nhóm đã xong: B. Không có I, J và lần 07/12 của K. Mỗi việc đúng một dòng |
| 2 | Xem dấu hiệu trên các dòng | C và D không có dấu gì riêng, không có nhãn đếm ngày. G có tag "Quá hạn" và nhãn "Lưu trữ · Nháp". E có `Hạn 17:00` không có màu nhấn và nhãn "Lưu trữ · Tháng tới". H có tag "Quá hạn" và chỉ xuất hiện một lần |
| 3 | Hover dòng G, rồi dòng E | Không có ▶, không có ô Thực tế ở cả hai dòng |
| 4 | Mở Chi tiết việc của C, rồi của E | C: chip Ngày là 07/12. E: chip Ngày là "Lưu trữ · Tháng tới". Không dòng nhật ký nào mới |
| 5 | Xem toàn màn | Không có khu riêng cho việc dở; không có nút đưa tất cả vào hôm nay hay vào Drift |

#### TC-HN-03 · Việc tới hạn rời danh sách khi bị dời sang ngày sau hay đổi hạn chót; vào Drift thì vẫn hiện ké

| | |
|---|---|
| Truy về | FR-HN-13, FR-BL-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | F "Báo giá" ở ngăn Tháng tới, hạn chót 08/12 (chỉ có ngày). L "Dọn hộp thư" xếp 07/12, không hạn chót. M "Đóng tiền điện" xếp 07/12, hạn chót 07/12 17:00. L được tạo trước M |
| Ghi chú | Bước 2: mỗi việc chỉ có một dòng trên Bảng (ADR-0020, #16). Bước 4: điểm 54 của `bang-va-lich.md` (#51; thay "vẫn hiện ké khi bị dời" của #15) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | L, M, F hiện ké ở đầu nhóm chưa xong. F có `Hạn hôm nay` không có màu nhấn và nhãn "Lưu trữ · Tháng tới"; M có tag "Quá hạn"; L không có dấu gì |
| 2 | Mở màn Bảng. Mở Chi tiết việc của F từ cột hôm nay, Esc | Cột hôm nay có L, M, F hiện ké, cùng thứ tự như ở Hôm nay. Cột 07/12 không có L, M. Chip Ngày của F vẫn là "Lưu trữ · Tháng tới" |
| 3 | Về Hôm nay. Hover L, bấm icon lịch, chọn 10/12 | L xếp 10/12, rời danh sách hôm nay. Có toast Hoàn tác |
| 4 | Hover M, bấm icon lịch, chọn 10/12 | M xếp 10/12, rời danh sách hôm nay. Có toast Hoàn tác |
| 5 | Bấm Hoàn tác trên toast. Chọn M, bấm D | Sau Hoàn tác, M về 07/12 và hiện ké lại. Sau D, M vào cuối Nháp, vẫn hiện ké với nhãn "Lưu trữ · Nháp" và tag "Quá hạn" |
| 6 | Mở Chi tiết việc của F, đổi hạn chót sang 11/12 | F rời danh sách hôm nay; F vẫn ở Tháng tới |
| 7 | Mở Chi tiết việc của M, bỏ hạn chót | M rời danh sách hôm nay, vẫn ở Nháp |

#### TC-HN-04 · Việc dở trôi vào Drift thì lặng lẽ rời danh sách

| | |
|---|---|
| Truy về | FR-HN-13, FR-HN-07 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:50. Màn Hôm nay đang mở |
| Dữ liệu | N "Viết tài liệu API" xếp T5 03/12, chưa xong. O "Gửi hợp đồng" xếp T5 03/12, hạn chót T6 04/12 |
| Ghi chú | Số ngày bị hoãn của N hết ngày thứ 4 vào cuối 08/12 (03, 04, 07, 08/12). Quy tắc trôi: FR-DRIFT-26 đến 28. Ngày mới bắt đầu lúc 00:00 (FR-BL-01) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem danh sách | N và O hiện ké; O có tag "Quá hạn" |
| 2 | Đồng hồ tới T4 09/12/2026 00:00 | Hôm nay là 09/12. N không còn trong danh sách: N ở cuối Nháp, nhật ký có dòng "Trôi vào Lưu trữ" lúc 09/12 00:00. Không có thông báo, không có toast. O vẫn hiện ké, có tag "Quá hạn", ngày dự định vẫn 03/12 |

#### TC-HN-05 · Lần bỏ lỡ không hiện ké

| | |
|---|---|
| Truy về | FR-HN-12 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series hằng ngày S "Tập thể dục": lần 07/12 chưa xong, có hạn chót 07/12 (đặt riêng cho lần này); lần 08/12 chưa xong. Series hằng tuần W "Báo cáo tuần" vào Thứ Hai: lần 07/12 chưa xong |
| Ghi chú | Lần 07/12 của S là lần bỏ lỡ vì lần 08/12 đã tới ngày gốc. Lần 07/12 của W là việc dở cho tới 14/12 (glossary **Instance**). Lần bỏ lỡ có hạn chót đã qua: điểm 12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Lần 07/12 của W hiện ké. Lần 08/12 của S nằm trong danh sách như việc của hôm nay. Lần 07/12 của S không hiện, dù có hạn chót đã qua |
| 2 | Bấm ‹ để xem 07/12 | Danh sách 07/12 có lần 07/12 của S và lần 07/12 của W |

#### TC-HN-06 · Danh sách trống

| | |
|---|---|
| Truy về | FR-HN-18, FR-BL-11 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Danh sách trống, không có câu gợi ý. Thanh tiến độ ẩn. Nút `+ Thêm việc` hiện |
| 2 | Bấm ‹ để xem 07/12 | Danh sách trống, không có câu gợi ý, thanh tiến độ ẩn. Nút `+ Thêm việc` vẫn hiện nhưng bị disable, mờ một bậc như thứ và ngày (FR-BL-11) |

## 3. Xếp vào hôm nay

#### TC-HN-07 · Xếp ngầm việc hiện ké vào hôm nay

| | |
|---|---|
| Truy về | FR-HN-15, FR-HN-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, chưa xong. Việc P, Q, R, S, U xếp T2 07/12, chưa xong (việc dở, hiện ké). Việc V trong Drift, ngăn Nháp, hạn chót 07/12 (quá hạn, hiện ké) |
| Ghi chú | Chuyển từ TC-VIEC-79 (#46). ▶ trên một việc hiện ké: TC-VIEC-21 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, kéo P xuống ngay dưới A | P xếp 08/12, nằm ngay dưới A. Không có toast |
| 2 | Mở chi tiết P, xem nhật ký | Có dòng "Xếp vào hôm nay" |
| 3 | Esc. Ctrl+Z | P về 07/12, lại hiện ké |
| 4 | Chọn Q, bấm Alt+↓ | Q xếp 08/12. Không có toast |
| 5 | Ghi nhớ vị trí của R. Bấm Kế hoạch trên dòng R, chọn 1g | R có Kế hoạch 1g, xếp 08/12, rời khối hiện ké và nằm ngay dưới khối. Không có toast |
| 6 | Mở chi tiết U, bấm Thực tế, chọn 15p | U có Thực tế 15p, xếp 08/12. Không có toast |
| 7 | Esc. Mở chi tiết S, bấm Bắt đầu | Màn Tập trung mở với S; S xếp 08/12. Esc: S nằm ngay dưới khối hiện ké |
| 8 | Esc. Chọn P, bấm T | P xếp 08/12; có toast Hoàn tác; P rời khối hiện ké và nằm ngay dưới khối |
| 9 | Xem dòng V, rồi hover | Nhãn "Lưu trữ · Nháp", tag "Quá hạn". Không có ▶, không có ô Thực tế, kể cả khi hover |
| 10 | Bấm Kế hoạch trên dòng V, chọn 45p | V có Kế hoạch 45p, ra khỏi Drift, xếp 08/12. Không có toast |

#### TC-HN-08 · Chỉ sửa từ danh sách hôm nay mới xếp ngầm; một lần Ctrl+Z hoàn tác cả hai

| | |
|---|---|
| Truy về | FR-HN-15, FR-BL-07, FR-BL-20 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, chưa xong. P "Chuẩn bị slide" xếp 07/12, chưa xong, Kế hoạch 30p. Q "Đặt phòng họp" xếp 07/12, chưa xong. R "Gọi nhà cung cấp" xếp 07/12, chưa xong, Kế hoạch 30p |
| Ghi chú | Bước 1–3: điểm 7. Bước 5: điểm 8. Bước 7–9: điểm 12 của `bang-va-lich.md` (#16; trước đây sửa từ Bảng không xếp ngầm) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Tìm kiếm, tìm "Chuẩn bị", mở chi tiết P, bấm Kế hoạch, chọn 1g | P có Kế hoạch 1g, vẫn xếp 07/12. Ở Hôm nay, P vẫn hiện ké |
| 2 | Trong chi tiết P đang mở, bấm Thực tế, chọn 15p | P có Thực tế 15p, vẫn xếp 07/12 |
| 3 | Esc. Ở màn Hôm nay, hover P, bấm icon cờ, chọn Cao | P có Ưu tiên Cao, vẫn xếp 07/12, vẫn hiện ké |
| 4 | Ghi nhớ vị trí của P. Bấm Kế hoạch trên dòng P, chọn 45p | P có Kế hoạch 45p, xếp 08/12, đúng vị trí cũ. Không có toast |
| 5 | Bấm ra ngoài ô nhập, Ctrl+Z | P về 07/12, Kế hoạch 1g, lại hiện ké, đúng vị trí cũ |
| 6 | Mở màn Lưu trữ, tab Hôm nay. Kéo Q xuống ngay dưới A | Q xếp 08/12, nằm ngay dưới A. Không có toast. Nhật ký của Q có dòng "Xếp vào hôm nay" |
| 7 | Mở màn Bảng | Cột hôm nay có P, R hiện ké. Cột 07/12 không có P, R |
| 8 | Ghi nhớ vị trí của R ở cột hôm nay. Bấm Kế hoạch trên dòng R, chọn 1g | R có Kế hoạch 1g, xếp 08/12, đúng vị trí cũ. Không có toast. Nhật ký của R có dòng "Xếp vào hôm nay" |
| 9 | Mở màn Lịch, mở tab Hôm nay ở thanh bên. Mở chi tiết P từ danh sách của tab, bấm Thực tế, chọn 30p | P có Thực tế 30p, xếp 08/12. Không có toast |

## 4. Thứ tự và hai nhóm

#### TC-HN-09 · Xong, bỏ xong và hai nhóm

| | |
|---|---|
| Truy về | FR-HN-19, FR-HN-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B, C xếp 08/12, chưa xong, theo thứ tự đó. V xếp 07/12, chưa xong (hiện ké). Đ "Gọi điện" xếp 08/12, xong lúc 08:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Nhóm chưa xong: V, A, B, C. Nhóm đã xong: Đ, mờ. Nhóm đã xong không có nút thu gọn |
| 2 | Xong B | B lên đầu nhóm đã xong, trên Đ. Không có toast |
| 3 | Xong A | Nhóm đã xong: A, B, Đ |
| 4 | Bỏ xong B | B về cuối nhóm chưa xong: V, C, B. Nhóm đã xong: A, Đ |
| 5 | Xong V | V Hoàn thành, ngày dự định 08/12, lên đầu nhóm đã xong. Không có toast |
| 6 | Bỏ xong V | V xếp 08/12, chưa xong, nằm cuối nhóm chưa xong; V là việc của hôm nay, không còn hiện ké |

#### TC-HN-10 · Kéo và Alt+↑ ↓ trong nhóm

| | |
|---|---|
| Truy về | FR-HN-20 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B, C, X xếp 08/12, chưa xong, theo thứ tự đó; X có timebox 08:00–08:30. Đ1, Đ2 xếp 08/12, đã xong (Đ2 xong sau). K1, K2 xếp T5 10/12, theo thứ tự đó |
| Ghi chú | Bước 8: điểm 10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Chưa xong: A, B, C, X (X không tự nhảy theo giờ). Đã xong: Đ2, Đ1. Không có nút sắp xếp |
| 2 | Kéo A xuống dưới C | Chưa xong: B, C, A, X. Không có toast |
| 3 | Kéo B thả vào nhóm đã xong | Không có gì đổi |
| 4 | Chọn X, bấm Alt+↑ | Chưa xong: B, C, X, A |
| 5 | Chọn B, bấm Alt+↑ | Không có gì đổi (B ở đầu nhóm) |
| 6 | Chọn Đ1, bấm Alt+↓, rồi Alt+↑ | Cả hai không có tác dụng: nhóm đã xong xếp theo thời điểm hoàn thành, vẫn Đ2, Đ1 (#116) |
| 7 | Kéo Đ1 lên trên Đ2 | Không có gì đổi: đã xong vẫn Đ2, Đ1 (#116) |
| 8 | Chọn 10/12 ở header, kéo K2 lên trên K1 | Danh sách 10/12: K2, K1 |

#### TC-HN-11 · Việc mới hiện ké vào đầu nhóm; việc của hôm nay kéo lên trên nó

| | |
|---|---|
| Truy về | FR-HN-20, FR-HN-14 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B xếp 08/12, chưa xong. C xếp 07/12, chưa xong (hiện ké). R "Nộp thuế" ở Nháp, không hạn chót |
| Ghi chú | Điểm 5 và 6 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | C, A, B |
| 2 | Mở tab Lưu trữ, mở chi tiết R, đặt hạn chót 08/12 | R hiện ké, vào đầu nhóm chưa xong sau C (C cũ hơn): C, R, A, B. R có `Hạn hôm nay` |
| 3 | Esc. Kéo A lên trên C | A, C, R, B. C và R vẫn hiện ké, ngày dự định và ngăn không đổi |

## 5. Tiến độ và tổng

#### TC-HN-12 · Thanh tiến độ đầy dần theo việc xong

| | |
|---|---|
| Truy về | FR-HN-10 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B, C xếp 08/12, chưa xong. Đ xếp 08/12, đã xong. V xếp 07/12, chưa xong (hiện ké) |
| Ghi chú | Thanh đếm theo số việc: điểm 16 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Thanh hiện ngay ở mức 1/5, không chạy từ 0. Không có chữ số. Phần đầy xanh lá, phần còn lại xám |
| 2 | Xong A | Thanh đầy lên 2/5, có hiệu ứng |
| 3 | Bỏ xong A | Thanh rút lại 1/5 |
| 4 | Xong V | Thanh 2/5; mẫu số vẫn 5 |
| 5 | Bấm ‹ để xem 07/12 | Danh sách 07/12 trống, thanh ẩn |
| 6 | Bấm "Quay lại hôm nay" | Thanh hiện ngay ở 2/5, không chạy từ 0 |

#### TC-HN-13 · Thanh tiến độ khi Windows tắt hiệu ứng động

| | |
|---|---|
| Truy về | FR-HN-10, A11Y-03 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG, thêm: A, B xếp hôm nay, chưa xong. Windows Settings › Accessibility › Visual effects › Animation effects đang tắt |
| Ghi chú | Thủ công vì cần cài đặt thật của Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, xong A | Thanh đổi ngay sang 1/2, không có hiệu ứng đầy dần |
| 2 | Bật lại Animation effects, xong B | Thanh đầy lên 2/2 có hiệu ứng |

#### TC-HN-14 · Tổng Kế hoạch / Thực tế của ngày

| | |
|---|---|
| Truy về | FR-HN-11, FR-HN-05, FR-BL-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, Kế hoạch 1g, bản ghi timer 08/12 08:00–08:40, chưa xong. B xếp 08/12, Kế hoạch 30p, xong lúc 08:50, không có bản ghi. C (channel Cá nhân) xếp 07/12, chưa xong (hiện ké), Kế hoạch 2g, bản ghi 07/12 14:00–15:00. D xếp 08/12, Kế hoạch 45p, chưa xong, không có bản ghi. K xếp T5 10/12, Kế hoạch 30p. Các việc khác thuộc "Công việc" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Cuối thanh thêm việc: `04:15 / 01:10` (Kế hoạch 1g + 30p + 2g + 45p; Thực tế 40p của A + 30p Kế hoạch của B; bản ghi 07/12 của C không tính) |
| 2 | Lọc channel chỉ "Cá nhân" | Chỉ có C. Tổng `02:00`, không có phần Thực tế |
| 3 | Bấm × trên nút bộ lọc. Bấm ‹ để xem 07/12 | Danh sách có C. Tổng `02:00 / 01:00`. Nút `+ Thêm việc` vẫn hiện nhưng bị disable, tổng vẫn hiện |
| 4 | Bấm nhãn ngày, chọn 10/12 | Tổng `00:30` |
| 5 | Bấm "Quay lại hôm nay". Bấm ▶ trên D, Esc. Đồng hồ tới 09:20. Bấm ⏸ trên D | D có bản ghi 09:00–09:20. Tổng `04:15 / 01:30` |

## 6. Thêm việc

#### TC-HN-15 · Thêm việc vào ngày đang xem

| | |
|---|---|
| Truy về | FR-HN-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | V xếp 07/12, chưa xong (hiện ké). A xếp 08/12, chưa xong. Đ xếp 08/12, đã xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm `+ Thêm việc` | Popup Thêm việc mở, không gõ tại chỗ trên danh sách. Chip Ngày là hôm nay |
| 2 | Gõ "Gửi báo giá", Enter | Chưa xong: V, A, "Gửi báo giá". Đã xong: Đ |
| 3 | Bấm ra ngoài ô nhập, bấm N | Popup Thêm việc mở, chip Ngày là hôm nay. Esc |
| 4 | Bấm nhãn ngày, chọn 10/12. Bấm N, gõ "Đặt xe", Enter | Chip Ngày là 10/12. "Đặt xe" xếp 10/12, hiện trong danh sách 10/12 |

## 7. Xem ngày khác

#### TC-HN-16 · Đi giữa các ngày bằng header

| | |
|---|---|
| Truy về | FR-HN-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | Header `‹ Hôm nay ›`, không có "Quay lại hôm nay", không có số đếm việc hay tổng thời gian. Phần ngày: "Thứ Ba", "08/12" |
| 2 | Bấm ‹ | Nhãn "Hôm qua", có "Quay lại hôm nay". Phần ngày: "Thứ Hai", "07/12" |
| 3 | Bấm ‹ | Nhãn "06/12". Phần ngày: "Chủ Nhật", "06/12" |
| 4 | Bấm "Quay lại hôm nay" | Nhãn "Hôm nay", phần ngày "Thứ Ba", "08/12" |
| 5 | Bấm › hai lần | Lần đầu: "Ngày mai", "Thứ Tư", "09/12". Lần hai: "10/12" |
| 6 | Bấm nhãn | Lịch chọn ngày mở |
| 7 | Chọn 24/12 | Nhãn "24/12". Phần ngày: "Thứ Năm", "24/12" |

#### TC-HN-17 · Xem và sửa một ngày đã qua

| | |
|---|---|
| Truy về | FR-HN-05, FR-HN-21, FR-BL-11, FR-BL-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | C, G xếp 07/12, chưa xong. Đ xếp 07/12, xong lúc 07/12 18:00. Series hằng ngày S: lần 07/12 chưa xong (lần bỏ lỡ), lần 08/12. E xếp 08/12. R1, R2 ở Nháp. Mục tiêu M1, bắt đầu tuần 07/12, Đang thực hiện |
| Ghi chú | Bước 2: điểm 9. Bước 4: điểm 3. Bước 3: ADR-0019 (#16; thay "không nhận việc thả vào"); chi tiết ở TC-HN-38 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ‹ để xem 07/12 | Chưa xong: C, G, lần 07/12 của S. Đã xong: Đ. Không có E, không có việc hiện ké. Chữ, card, thứ và ngày, thanh tiến độ mờ một bậc. `+ Thêm việc` vẫn hiện nhưng bị disable, tổng vẫn hiện. Cột mục tiêu có M1, không có "+ Mục tiêu" |
| 2 | Bấm ra ngoài ô nhập, bấm N. Bấm `+ Thêm việc` | Không có popup nào mở |
| 3 | Mở tab Lưu trữ, kéo R1 vào nhóm chưa xong | R1 Hoàn thành ở 07/12, rời Nháp. Đã xong: R1, Đ (R1 xong lúc 23:59, mới hơn Đ). Có toast Hoàn tác |
| 4 | Chọn Đ, bấm Space. Rồi bấm ô xong của Đ | Space không có tác dụng: Đ vẫn Hoàn thành. Bấm ô xong thì Đ bỏ xong, xếp 07/12, nằm cuối nhóm chưa xong |
| 5 | Hover G, bấm icon lịch, chọn 09/12 | G xếp 09/12, rời danh sách 07/12. Có toast Hoàn tác |
| 6 | Bấm ô xong của C | C Hoàn thành, ngày dự định 08/12; rời danh sách 07/12 |
| 7 | Bấm "Quay lại hôm nay" | Đ hiện ké trong danh sách hôm nay (việc dở). C nằm trong nhóm đã xong |

#### TC-HN-18 · Xem một ngày tương lai

| | |
|---|---|
| Truy về | FR-HN-06, FR-HN-22, FR-BL-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | K1, K2 xếp T5 10/12, chưa xong. V xếp 07/12, chưa xong. R ở Nháp. X "Gọi thợ" xếp T5 03/12, Hoàn thành 03/12 |
| Ghi chú | Bước 4: FR-BL-13 (#16; thay "việc Hoàn thành không được nhận") |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm nhãn ngày, chọn 10/12 | Danh sách: K1, K2. Không có V. Không hover thì không dòng nào có ▶; hover K1 thì ▶ hiện |
| 2 | Bấm `+ Thêm việc`, gõ "Đặt vé", Enter | Chip Ngày là 10/12. "Đặt vé" xếp 10/12, cuối nhóm chưa xong |
| 3 | Mở tab Lưu trữ, kéo R thả giữa K1 và K2 | R xếp 10/12: K1, R, K2, "Đặt vé". Có toast Hoàn tác |
| 4 | Mở tab Tìm kiếm, tìm "Gọi thợ" (không ẩn việc đã xong), kéo X thả ngay dưới K2 | X thành chưa xong (Đã xếp), xếp 10/12: K1, R, K2, X, "Đặt vé". Có toast Hoàn tác |

#### TC-HN-19 · Rời màn thì về hôm nay; thoát Tập trung thì giữ nguyên

| | |
|---|---|
| Truy về | FR-HN-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | K1, K2 (Công việc) xếp T5 10/12, chưa xong |
| Ghi chú | Bước 4: thoát Tập trung là quay lại màn trước, không phải rời màn (FR-HN-04, chốt khi review PR #50) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm nhãn ngày, chọn 10/12. Mở Chi tiết việc của K1, Esc | Vẫn xem 10/12 |
| 2 | Sang màn Bảng, rồi về Hôm nay | Header `‹ Hôm nay ›`, đang xem 08/12 |
| 3 | Chọn 10/12. Lọc chỉ "Công việc". Hover K1, bấm ▶ | K1 xếp 08/12; màn Tập trung mở với K1 |
| 4 | Esc | Về Hôm nay, vẫn xem 10/12, vẫn đang lọc "Công việc"; danh sách chỉ còn K2 |

## 8. Sang ngày mới (00:00)

Ngày mới bắt đầu lúc 00:00 (FR-BL-01, ADR-0017; thay mốc đầu ngày 04:00).

#### TC-HN-20 · Đang xem hôm nay thì màn tự sang ngày mới

| | |
|---|---|
| Truy về | FR-HN-07, FR-BL-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:58. Màn Hôm nay đang mở, đang xem hôm nay |
| Dữ liệu | A xếp 08/12, chưa xong. Đ xếp 08/12, đã xong. Series hằng ngày S: lần 08/12 chưa xong, lần 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem danh sách | Chưa xong: A, lần 08/12 của S. Đã xong: Đ |
| 2 | Mở Chi tiết việc của A. Đồng hồ tới T4 09/12/2026 00:00 | Popup vẫn mở, nội dung không đổi |
| 3 | Esc | Header `‹ Hôm nay ›`, phần ngày "Thứ Tư", "09/12". A hiện ké ở đầu nhóm chưa xong, ngày dự định vẫn 08/12; lần 09/12 của S nằm trong danh sách; lần 08/12 của S và Đ không còn. Không có thông báo. Thanh tiến độ hiện ngay ở mức 0/2, không chạy hiệu ứng |

#### TC-HN-21 · Đang xem ngày khác hoặc đang kéo dở khi sang ngày mới

| | |
|---|---|
| Truy về | FR-HN-07, FR-BL-01 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:58. Màn Hôm nay đang mở |
| Dữ liệu | A, B xếp 08/12, chưa xong. K xếp 09/12, chưa xong. L xếp T5 10/12, chưa xong |
| Ghi chú | Bước 2: điểm 15 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm › | Nhãn "Ngày mai", danh sách chỉ có K |
| 2 | Đồng hồ tới T4 09/12/2026 00:00 | Vẫn xem 09/12. Nhãn thành "Hôm nay", không còn "Quay lại hôm nay". Danh sách: A, B hiện ké ở đầu nhóm chưa xong, rồi K |
| 3 | Đồng hồ tới T4 09/12/2026 23:59. Bắt đầu kéo K, giữ chuột | Đang kéo K |
| 4 | Đồng hồ tới T5 10/12/2026 00:00, vẫn giữ chuột | Danh sách chưa đổi |
| 5 | Thả K lên header của body (chỗ không nhận việc) | K không đổi. Danh sách cập nhật sang 10/12: A, B, K hiện ké, rồi L |

## 9. Bộ lọc channel

#### TC-HN-22 · Lọc danh sách theo channel

| | |
|---|---|
| Truy về | FR-HN-08, FR-BL-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Gia đình" (đứng sau Công việc, Cá nhân theo thứ tự channel) |
| Dữ liệu | A (Công việc) xếp 08/12, Kế hoạch 1g. B (Cá nhân) xếp 08/12, Kế hoạch 30p. Đ (Gia đình) xếp 08/12, Kế hoạch 30p, đã xong, không có bản ghi. V (Cá nhân) xếp 07/12, chưa xong (hiện ké), Kế hoạch 1g. Mục tiêu M1 (Công việc), Đang thực hiện |
| Ghi chú | Nút bộ lọc theo FR-BL-14 (#16; thay "Đang lọc · Bỏ lọc"). Tên trên nút là channel đứng đầu theo thứ tự channel: điểm 13 của `bang-va-lich.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem header, rồi bấm nút `Bộ lọc` | Nút ghi `Bộ lọc`. Danh sách chọn mở: ba channel Công việc, Cá nhân, Gia đình, mỗi channel kèm chấm màu của nó |
| 2 | Chọn Cá nhân và Gia đình | Danh sách: V, B; nhóm đã xong: Đ. Không có A. Nút thành `#Cá nhân +1 ×`, kèm chấm màu của Cá nhân. Không có dòng "Đang lọc · Bỏ lọc". Cột mục tiêu vẫn có M1. Thanh tiến độ 1/3. Tổng `02:00 / 00:30` |
| 3 | Bỏ chọn Gia đình | Danh sách: V, B. Nút thành `#Cá nhân ×`. Thanh tiến độ 0/2. Tổng `01:30` |
| 4 | Đóng danh sách chọn. Bấm phần tên `#Cá nhân` trên nút | Danh sách chọn mở lại, Cá nhân đang được chọn. Esc |
| 5 | Bấm × trên nút | Đủ A, V, B, Đ. Nút về `Bộ lọc` |

#### TC-HN-23 · Bộ lọc không lưu

| | |
|---|---|
| Truy về | FR-HN-09, FR-HN-20, FR-BL-14 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Gia đình" |
| Dữ liệu | B1 (Cá nhân), A (Công việc), B2 (Cá nhân) xếp 08/12, chưa xong, theo thứ tự đó. K2 (Cá nhân) xếp T5 10/12 |
| Ghi chú | Điểm 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lọc chỉ "Cá nhân" | Danh sách: B1, B2 |
| 2 | Kéo B1 thả xuống dưới B2 | Đang hiện: B2, B1. Bấm × trên nút bộ lọc thì thứ tự là A, B2, B1 (A bị ẩn giữ nguyên vị trí). Lọc lại "Cá nhân" |
| 3 | Bấm nhãn ngày, chọn 10/12 | Vẫn đang lọc; danh sách: K2 |
| 4 | Bấm "Quay lại hôm nay". Thêm việc "Viết blog" channel Công việc | "Viết blog" vẫn hiện dù không khớp bộ lọc |
| 5 | Đóng cửa sổ (ẩn xuống khay), mở lại từ khay | Vẫn đang lọc "Cá nhân"; "Viết blog" vẫn hiện |
| 6 | Sang màn Bảng, rồi về Hôm nay | Không còn lọc; nút ghi `Bộ lọc` |
| 7 | Lọc chỉ "Gia đình" | Danh sách trống, thanh tiến độ ẩn. Nút ghi `#Gia đình ×` |
| 8 | Thoát hẳn app, mở lại | Không còn lọc; nút ghi `Bộ lọc` |

## 10. Kéo thả với thanh bên

#### TC-HN-24 · Thả việc từ thanh bên vào danh sách

| | |
|---|---|
| Truy về | FR-HN-22, FR-BL-12, FR-BL-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A, B xếp 08/12, chưa xong. Đ xếp 08/12, đã xong. R1, R2 ở Nháp. T1 "Viết đề xuất" xếp 15/12. Mục tiêu M1 có việc U xếp T6 11/12. X "Gọi thợ" xếp T5 03/12, đã xong |
| Ghi chú | Bước 4, 5: ADR-0019 (#16; thay "việc Hoàn thành không được nhận" và "ngày đã qua không nhận việc thả vào") |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lưu trữ, kéo R1 thả giữa A và B | R1 xếp 08/12: A, R1, B. Có toast Hoàn tác |
| 2 | Mở tab Tìm kiếm, tìm "Viết đề xuất", kéo T1 thả lên nhóm đã xong | T1 xếp 08/12, nằm cuối nhóm chưa xong. Có toast Hoàn tác |
| 3 | Mở tab Mục tiêu, kéo U từ card M1 thả lên đầu danh sách | U xếp 08/12, đầu nhóm chưa xong. Có toast Hoàn tác |
| 4 | Ở tab Tìm kiếm, tìm "Gọi thợ" (không ẩn việc đã xong), kéo X thả ngay dưới U | X thành chưa xong (Đã xếp), xếp 08/12: U, X, A, R1, B, T1. Có toast Hoàn tác |
| 5 | Bấm ‹ để xem 07/12. Mở tab Lưu trữ, kéo R2 vào danh sách | R2 Hoàn thành ở 07/12, rời Nháp, nằm trong nhóm đã xong. Có toast Hoàn tác |

#### TC-HN-25 · Kéo việc từ danh sách ra thanh bên

| | |
|---|---|
| Truy về | FR-HN-23, FR-BL-24 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A xếp 08/12, Kế hoạch 1g. B xếp 08/12. Đ xếp 08/12, Kế hoạch 30p, xong lúc 08:30. Series hằng ngày S: lần 08/12. Mục tiêu M1, Đang thực hiện |
| Ghi chú | Bước 6: việc đã xong thả vào giờ của chính ngày nó xong, điểm 8 của `bang-va-lich.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lịch, kéo A thả vào 14:00 | A có timebox đã đặt 08/12 14:00–15:00; A vẫn trong danh sách |
| 2 | Mở tab Lưu trữ, kéo B thả vào ngăn Tháng tới | B ở Tháng tới, rời danh sách. Có toast Hoàn tác |
| 3 | Kéo lần 08/12 của S vào tab Lưu trữ | Con trỏ hiện dấu cấm; S vẫn trong danh sách |
| 4 | Kéo Đ vào tab Lưu trữ | Không nhận; Đ vẫn Hoàn thành ở 08/12 |
| 5 | Kéo A thả lên M1 ở cột mục tiêu | A gắn với M1; dòng A hiện mục tiêu M1 |
| 6 | Mở tab Lịch, kéo Đ thả vào 07:30 | Đ có timebox đã đặt 08/12 07:30–08:00, hiện mờ. Đ vẫn Hoàn thành, thời điểm hoàn thành vẫn 08:30 |

## 11. Tab Lịch

#### TC-HN-26 · Tab Lịch đi theo ngày đang xem

| | |
|---|---|
| Truy về | FR-HN-24, FR-BL-12, FR-BL-22 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | V xếp 07/12, chưa xong (hiện ké), Kế hoạch 30p. G xếp 07/12, chưa xong, Kế hoạch 30p. K xếp T5 10/12, Kế hoạch 30p |
| Ghi chú | Bước 4: điểm 13, đã thay bởi ADR-0019 (#16): tab Lịch ở ngày đã qua nhận việc thả vào. Cách vẽ chi tiết (giờ làm, timebox tạm, khối chồng) kiểm ở [`tests/bang-va-lich.md`](bang-va-lich.md) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lịch | Tab hiện lịch 08/12 như kiểu xem Ngày của màn Lịch: trục 00:00–24:00, vạch bây giờ ở 09:00. Không có ‹ › riêng |
| 2 | Bấm nhãn ngày, chọn 10/12. Kéo K sang tab Lịch, thả vào 09:00 | Tab hiện lịch 10/12. K có timebox đã đặt 10/12 09:00–09:30, vẫn xếp 10/12 |
| 3 | Bấm "Quay lại hôm nay". Kéo V sang tab Lịch, thả vào 15:00 | Tab hiện 08/12. V xếp 08/12, có timebox đã đặt 15:00–15:30 |
| 4 | Bấm ‹ để xem 07/12. Kéo G sang tab Lịch, thả vào 10:00 | Tab hiện 07/12, mờ một bậc. G có timebox đã đặt 07/12 10:00–10:30; G Hoàn thành ở 07/12, thời điểm hoàn thành 10:30; G rời nhóm chưa xong, vào nhóm đã xong. Có toast Hoàn tác |

#### TC-HN-27 · Menu Hiện lịch khi chưa kết nối Google

| | |
|---|---|
| Truy về | FR-HN-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Cài đặt của máy về mặc định |
| Dữ liệu | A xếp 08/12, chưa xong, timebox 10:00–11:00. Đ xếp 08/12, đã xong, timebox 07:00–07:30 |
| Ghi chú | Bước 2: điểm 14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lịch | Có timebox của A; timebox của Đ hiện mờ |
| 2 | Mở menu `Hiện lịch` | Có Snow Rise và `Việc đã hoàn thành`, cả hai đang bật; không có lịch Google nào; cuối menu là `Kết nối Google Calendar…` |
| 3 | Tắt `Việc đã hoàn thành` | Timebox của Đ ẩn; timebox của A vẫn hiện |
| 4 | Tắt Snow Rise | Tab Lịch không còn timebox nào |
| 5 | Mở màn Lịch | Không có timebox nào (lựa chọn dùng chung) |
| 6 | Thoát hẳn app, mở lại, mở menu `Hiện lịch` ở tab Lịch | Hai mục vẫn tắt |
| 7 | Bấm `Kết nối Google Calendar…` | Mở Cài đặt ở mục Lịch, cuộn tới phần kết nối Google (FR-GC-02) |

#### TC-HN-28 · Ẩn một lịch Google chỉ đổi chỗ xem

| | |
|---|---|
| Truy về | FR-HN-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Google Calendar đã kết nối, chọn đồng bộ hai lịch "Cá nhân" và "Công ty", mỗi lịch có một sự kiện hôm nay. Đồng hồ thật |
| Ghi chú | Thủ công vì cần tài khoản Google thật. Agent vẫn tránh giờ bận (GC-09, FR-AG-28) kể cả của lịch bị ẩn: TC-AG-28, TC-AG-57 và TC-GC-13 kiểm với sự kiện Google |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, mở tab Lịch, mở menu `Hiện lịch` | Snow Rise, Cá nhân, Công ty, `Việc đã hoàn thành`, đều bật; cuối menu là `Quản lý lịch…` |
| 2 | Tắt Công ty | Sự kiện của lịch Công ty ẩn ở tab Lịch; sự kiện của Cá nhân vẫn hiện |
| 3 | Mở màn Bảng, mở tab Lịch; rồi mở màn Lịch | Sự kiện của Công ty cũng ẩn ở cả hai chỗ |
| 4 | Về Hôm nay, mở menu, bấm `Quản lý lịch…` | Mở Cài đặt ở mục Lịch, cuộn tới phần kết nối Google; lịch Công ty vẫn đang được chọn để đồng bộ |

## 12. Phím

#### TC-HN-29 · Phím ở màn Hôm nay

| | |
|---|---|
| Truy về | FR-HN-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Z ở Nháp, hạn chót T7 05/12 (quá hạn, hiện ké). V xếp 07/12, chưa xong. Series hằng tuần W vào Thứ Hai: lần 07/12 chưa xong. V được tạo trước W. A, B xếp 08/12, chưa xong. Đ xếp 08/12, đã xong |
| Ghi chú | Bước 1: điểm 1. Bước 2–4: điểm 2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm ↓ liên tục từ đầu danh sách | Lần lượt chọn Z, V, W, A, B, rồi Đ ở nhóm đã xong. Bấm ↑ từ Đ thì về B |
| 2 | Chọn V, bấm D | V vào cuối Nháp, rời danh sách hôm nay. Có toast Hoàn tác |
| 3 | Chọn W, bấm D | Lần 07/12 của W bị bỏ: vào thùng rác, 07/12 thành ngày ngoại lệ của W. Có toast Hoàn tác |
| 4 | Chọn Z, bấm D; rồi bấm F | Cả hai phím không có tác dụng; Z vẫn ở Nháp, không có timer nào chạy |
| 5 | Chọn A, bấm T | Không có tác dụng |
| 6 | Chọn Đ, bấm Space | Đ bỏ xong, nằm cuối nhóm chưa xong |
| 7 | Chọn A, bấm F | Timer của A chạy; màn Tập trung mở với A |

## 13. Quy tắc dữ liệu

Kiểm các quy tắc ngày giờ và dữ liệu tự sinh của nhóm ở tầng logic và tầng repository, không qua giao diện (khuôn mục 5). "Tính danh sách" là gọi phép tính danh sách của một ngày, trả về hai nhóm theo thứ tự.

#### TC-HN-30 · Thành phần danh sách hôm nay

| | |
|---|---|
| Truy về | FR-HN-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | A1 xếp 08/12, chưa xong, hạn chót 07/12. A2 xếp T2 07/12, chưa xong. A3 xếp 07/12, Hoàn thành 07/12. A4 ở Năm tới, hạn chót 08/12 17:00. A5 xếp 10/12, hạn chót 08/12 (chỉ có ngày). A6 xếp 10/12, hạn chót 09/12. A7 ở Tháng tới, hạn chót T7 05/12. A8 ở Nháp, không hạn chót. A9 ở Nháp, hạn chót 08/12 08:00. A10 xếp 07/12, Hoàn thành 07/12, hạn chót 07/12. A11 xếp T6 04/12, chưa xong. A12 xếp 07/12, hạn chót 07/12, trong thùng rác. Series hằng ngày S: lần 07/12 chưa xong, có hạn chót 07/12; lần 08/12 chưa xong. Series hằng tuần W vào Thứ Hai: lần 07/12 chưa xong |
| Ghi chú | Lần 07/12 của S là lần bỏ lỡ: điểm 12. A5: điểm 54 của `bang-va-lich.md` (#51) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách 08/12 | Có: A1, lần 08/12 của S (việc của hôm nay); A2, A11, lần 07/12 của W (việc dở); A4, A7, A9 (việc tới hạn ở Drift). Không có: A3, A5 (ngày dự định 10/12, sau hôm nay), A6, A8, A10, A12, lần 07/12 của S. A1 có đúng một mục |
| 2 | Đọc lại các việc hiện ké | Ngày dự định, ngăn và vị trí trong ngăn không đổi. Không có dòng nhật ký nào mới |
| 3 | Đồng hồ tới 17:01. Tính lại | A4 vẫn trong danh sách; hạn chót của A4 thành đã qua |

#### TC-HN-31 · Khi nào việc thôi hiện ké

| | |
|---|---|
| Truy về | FR-HN-13 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | B1, B5, B6, B7 xếp T2 07/12, chưa xong, không hạn chót. B2 xếp 07/12, chưa xong, hạn chót 07/12. B3 ở Tháng tới, hạn chót 08/12. B4 ở Nháp, hạn chót 07/12 |
| Ghi chú | Bước 2, 9: điểm 54 của `bang-va-lich.md` (#51; thay "vẫn hiện ké khi bị dời" của #15) |

Mỗi bước tính lại danh sách 08/12 sau thao tác.

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dời B1 sang 10/12 | B1 không còn trong danh sách |
| 2 | Dời B2 sang 10/12 | B2 không còn trong danh sách; ngày dự định 10/12 |
| 3 | Cho B2 vào Drift | B2 hiện ké lại; B2 ở cuối Nháp |
| 4 | Đổi hạn chót của B3 thành 11/12 | B3 không còn trong danh sách; vẫn ở Tháng tới |
| 5 | Bỏ hạn chót của B4 | B4 không còn trong danh sách; vẫn ở Nháp |
| 6 | Xong B5 | B5 Hoàn thành, ngày dự định 08/12; nằm trong nhóm đã xong như việc của hôm nay, không còn là việc hiện ké |
| 7 | Xoá B6 | B6 không còn trong danh sách; B6 ở thùng rác |
| 8 | Đổi ngày dự định của B7 thành 08/12 | B7 là việc của hôm nay, có đúng một mục, không còn là việc hiện ké |
| 9 | Đặt hạn chót của B1 là 08/12 | B1 không hiện ké, vì ngày dự định 10/12 sau hôm nay |
| 10 | Cho B1 vào Drift | B1 hiện ké; B1 ở cuối Nháp |

#### TC-HN-32 · Thứ tự các việc hiện ké

| | |
|---|---|
| Truy về | FR-HN-14, FR-HN-20 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | C1 xếp T6 04/12, chưa xong, tạo 01/12 10:00. C2 xếp T2 07/12, chưa xong, tạo 01/12 09:00. C3 ở Nháp, hạn chót T7 05/12, tạo 02/12. C4 ở Tháng tới, hạn chót 07/12 12:00, tạo 03/12. C5 xếp 07/12, chưa xong, tạo 30/11. C6 xếp 07/12, chưa xong, hạn chót 08/12, tạo 04/12. C7 ở Nháp, không hạn chót, tạo 05/12. A, B xếp 08/12, chưa xong, theo thứ tự đó |
| Ghi chú | "Cũ" theo ngày dự định với việc dở (C1, C2, C5, C6), theo ngày của hạn chót với việc tới hạn không phải việc dở (C3, C4); bằng nhau thì việc tạo trước ở trên. Điểm 5 và 6 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách 08/12 | Nhóm chưa xong: C1, C3, C5, C2, C4, C6, A, B |
| 2 | Đặt hạn chót của C7 là CN 06/12. Tính lại | C1, C3, C7, C5, C2, C4, C6, A, B |
| 3 | Đặt A lên đầu nhóm chưa xong (thao tác kéo). Tính lại | A, C1, C3, C7, C5, C2, C4, C6, B. Ngày dự định và ngăn của các việc C không đổi |

#### TC-HN-33 · Xếp ngầm và phím T ghi đúng dữ liệu

| | |
|---|---|
| Truy về | FR-HN-15, FR-HN-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | D1 xếp T6 04/12, chưa xong, Kế hoạch 30p. D2 ở Tháng tới từ 01/12, hạn chót T2 07/12, Kế hoạch 30p. D3 xếp T2 07/12, chưa xong, Kế hoạch 30p |
| Ghi chú | Không xếp ngầm thì D1 trôi vào Drift lúc 10/12 00:00 (đếm 04, 07, 08, 09/12). Bước 2: điểm 8. Bước 5: điểm 7 (sửa theo #16: Bảng không còn là ví dụ, vì cột hôm nay của Bảng xếp ngầm) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Sửa Kế hoạch của D1 thành 1g, từ danh sách hôm nay | D1: ngày dự định 08/12, Kế hoạch 1g, số ngày bị hoãn 0. Nhật ký có dòng "Xếp vào hôm nay", tác nhân người dùng. Vị trí của D1 trong danh sách không đổi |
| 2 | Hoàn tác một lần | D1: ngày dự định 04/12, Kế hoạch 30p, số ngày bị hoãn 2, vị trí như trước bước 1 |
| 3 | Làm lại bước 1 | Như kết quả bước 1 |
| 4 | Sửa Kế hoạch của D2 thành 45p, từ danh sách hôm nay | D2 rời Drift: không còn ngăn, thời điểm vào ngăn trống; ngày dự định 08/12, Kế hoạch 45p. Nhật ký có dòng "Xếp vào hôm nay" |
| 5 | Sửa Kế hoạch của D3 thành 15p, từ Tìm kiếm | D3 Kế hoạch 15p, ngày dự định vẫn 07/12. Không có dòng "Xếp vào hôm nay" |
| 6 | Phím T trên D3, từ danh sách hôm nay | D3 ngày dự định 08/12; vị trí trong danh sách không đổi |
| 7 | Đồng hồ tới T5 10/12/2026 00:00, chạy các bước của sang ngày mới | Không việc nào trôi vào Drift (D1, D3 mới đếm 08, 09/12) |
| 8 | Đồng hồ tới T7 12/12/2026 00:00 | D1, D3 ở Nháp, nhật ký "Trôi vào Lưu trữ" lúc 12/12 00:00 (đếm 08, 09, 10, 11/12). D2 không trôi vì có hạn chót đã qua; vẫn xếp 08/12 |

#### TC-HN-34 · Sang ngày mới thì danh sách tính lại

| | |
|---|---|
| Truy về | FR-HN-07, FR-HN-10, FR-HN-12, FR-HN-14, FR-BL-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 22:00 |
| Dữ liệu | E1 xếp 08/12, chưa xong, tạo 01/12. E2 xếp 08/12, Hoàn thành 08/12 10:00. E3 xếp T4 09/12, chưa xong. E4 xếp T5 03/12, chưa xong, không hạn chót. E5 xếp T5 10/12, hạn chót 09/12 17:00. E6 ở Nháp, hạn chót 08/12 (chỉ có ngày), tạo 02/12. Series hằng ngày S: lần 08/12 chưa xong, lần 09/12 |
| Ghi chú | Bước 2: E1 và E6 cùng "cũ" là 08/12, E1 tạo trước nên ở trên (điểm 5) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách 08/12 | Có E1, E2, lần 08/12 của S, E4 (việc dở, đếm 03, 04, 07/12), E6 (hạn chót hôm nay). Không có E3, E5. Thanh tiến độ 1/5 |
| 2 | Đồng hồ tới T4 09/12/2026 00:00, chạy các bước của sang ngày mới. Tính danh sách 09/12 | Nhóm chưa xong: E1 (việc dở), E6 (hạn chót đã qua), E5 (hạn chót hôm nay), rồi E3 và lần 09/12 của S. Không có E2, không có lần 08/12 của S (lần bỏ lỡ), không có E4 (trôi vào Nháp lúc 09/12 00:00). Thanh tiến độ 0/5 |

#### TC-HN-35 · Tổng Kế hoạch / Thực tế và thanh tiến độ

| | |
|---|---|
| Truy về | FR-HN-08, FR-HN-10, FR-HN-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 18:00 |
| Dữ liệu | F1 (Công việc) xếp 08/12, chưa xong, Kế hoạch 1g; bản ghi 07/12 15:00–15:20 và 08/12 09:00–09:45. F2 (Công việc) xếp 08/12, Kế hoạch 30p, Hoàn thành 08/12 11:00, không có bản ghi. F3 (Cá nhân) xếp 08/12, Kế hoạch 20p, Hoàn thành 08/12 10:30; bản ghi 08/12 10:00–10:10. F4 (Cá nhân) xếp 07/12, chưa xong, Kế hoạch 2g; bản ghi 07/12 14:00–15:00 và 08/12 16:00–16:30. F5 (Công việc) ở Nháp, hạn chót 07/12, Kế hoạch 30p, không có bản ghi. F6 (Cá nhân) xếp T4 09/12, Kế hoạch 15p |
| Ghi chú | Thanh đếm theo số việc: điểm 16 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính tổng và tiến độ của 08/12, không lọc | Danh sách F1, F2, F3, F4, F5. Kế hoạch 04:20 (60 + 30 + 20 + 120 + 30 phút). Thực tế 01:55: 45 phút của F1 (không tính bản ghi 07/12), 30 phút Kế hoạch của F2 (xong, không có bản ghi), 10 phút của F3 (có bản ghi nên không lấy Kế hoạch), 30 phút của F4 (chỉ bản ghi 08/12). Tiến độ 2/5 |
| 2 | Lọc chỉ Cá nhân | F3, F4. Kế hoạch 02:20, Thực tế 00:40, tiến độ 1/2 |
| 3 | Lọc chỉ Công việc | F1, F2, F5. Kế hoạch 02:00, Thực tế 01:15, tiến độ 1/3 |
| 4 | Bấm × trên nút bộ lọc. Tính cho 07/12 | Chỉ F4. Kế hoạch 02:00, Thực tế 01:00, tiến độ 0/1 |
| 5 | Tính cho 09/12 | Chỉ F6. Kế hoạch 00:15, Thực tế 0, tiến độ 0/1 |
| 6 | Tính cho 10/12 | Danh sách trống; mẫu số 0, thanh tiến độ ẩn |

#### TC-HN-36 · Danh sách của ngày đã qua và ngày tương lai

| | |
|---|---|
| Truy về | FR-HN-05, FR-HN-06, FR-HN-12, FR-BL-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | G1 xếp T2 07/12, chưa xong. G2 xếp 07/12, Hoàn thành 07/12 18:00. Series hằng ngày S: lần 07/12 chưa xong, lần 08/12, lần 09/12. G3 ở Nháp, hạn chót 07/12. G4 xếp T5 10/12, hạn chót 07/12. G5 xếp T4 09/12. G6 xếp 07/12, trong thùng rác. G7 xếp CN 06/12, chưa xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách 07/12 | G1, lần 07/12 của S (nhóm chưa xong); G2 (nhóm đã xong). Không có G3, G4 (không có hiện ké ở ngày khác hôm nay), G6, G7 |
| 2 | Tính danh sách 09/12 | G5, lần 09/12 của S. Không có G1, G3, G4 |
| 3 | Tính danh sách 10/12 | G4 |
| 4 | Tính danh sách 08/12 | Lần 08/12 của S; G1, G7 (việc dở); G3 (việc tới hạn). Không có lần 07/12 của S (lần bỏ lỡ), G4 (ngày dự định 10/12, sau hôm nay; điểm 54 của `bang-va-lich.md`) |
| 5 | Thả G3 vào danh sách 07/12 (thao tác thả). Tính danh sách 07/12, rồi 08/12 | G3 Hoàn thành, ngày dự định 07/12, thời điểm hoàn thành 07/12 23:59, không còn ở Nháp. Danh sách 07/12: G1, lần 07/12 của S (nhóm chưa xong); G3, G2 (nhóm đã xong, mới xong ở trên). Danh sách 08/12 không còn G3 |

#### TC-HN-37 · Thứ tự danh sách được lưu

| | |
|---|---|
| Truy về | FR-HN-15, FR-HN-19, FR-HN-20, FR-HN-22 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | A, B xếp 08/12, chưa xong, theo thứ tự đó. C xếp T2 07/12, chưa xong. R ở Nháp |
| Ghi chú | Bước 2: điểm 6 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách 08/12 | Nhóm chưa xong: C, A, B |
| 2 | Kéo A lên trên C | A, C, B. C vẫn xếp 07/12 |
| 3 | Đóng rồi mở lại cơ sở dữ liệu. Tính lại | A, C, B |
| 4 | Kéo C xuống dưới B | C xếp ngầm vào 08/12. A, B, C |
| 5 | Thả R từ Drift vào giữa A và B | R xếp 08/12, rời Nháp. A, R, B, C |
| 6 | Xong A, rồi bỏ xong A | Sau khi xong: chưa xong R, B, C; đã xong A. Sau khi bỏ xong: R, B, C, A |
| 7 | Đóng rồi mở lại cơ sở dữ liệu. Tính lại | R, B, C, A |

## 14. Ghi lại việc đã làm vào ngày đã qua

Ngày đã qua nhận việc thả vào, việc thả vào thành Hoàn thành ở ngày đó (ADR-0019, #16).

#### TC-HN-38 · Thả việc vào danh sách khi xem ngày đã qua

| | |
|---|---|
| Truy về | FR-HN-05, FR-HN-11, FR-HN-22, FR-BL-12, FR-BL-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | C xếp T2 07/12, chưa xong, Kế hoạch 1g, không có bản ghi. Đ xếp 07/12, Kế hoạch 30p, xong lúc 07/12 18:00, không có bản ghi. R0, R "Viết thư cảm ơn" ở Nháp, theo thứ tự đó; R có Kế hoạch 30p, không có bản ghi. Series hằng tuần W "Báo cáo tuần" vào Thứ Năm: lần 10/12. X "Gọi thợ" xếp T5 03/12, Hoàn thành 03/12 10:00 |
| Ghi chú | Thời điểm hoàn thành 23:59: điểm 3 của `bang-va-lich.md`. Nhóm đã xong theo thời điểm hoàn thành, không tạo bản ghi: điểm 6 của `bang-va-lich.md`. Cùng 23:59 thì việc thả sau ở trên: điểm 49 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ‹ để xem 07/12 | Chưa xong: C. Đã xong: Đ. Thanh tiến độ 1/2. Tổng `01:30 / 00:30` |
| 2 | Mở tab Lưu trữ, kéo R thả ngay dưới C | R Hoàn thành ở 07/12, thời điểm hoàn thành 07/12 23:59, rời Nháp. Chưa xong: C. Đã xong: R, Đ. Có toast Hoàn tác. Thanh tiến độ 2/3. Tổng `02:00 / 01:00` (R chưa có bản ghi nên Kế hoạch 30p tính vào Thực tế của 07/12) |
| 3 | Bấm Hoàn tác trên toast | R về Nháp, sau R0, chưa xong, không có ngày dự định. Danh sách 07/12 như bước 1 |
| 4 | Kéo R vào danh sách lần nữa. Mở Chi tiết việc của R, Esc | Như kết quả bước 2. Nhật ký của R có dòng ra khỏi Lưu trữ (nhận ngày 07/12) và dòng hoàn thành, như TC-DRIFT-43. R không có bản ghi thời gian nào |
| 5 | Mở tab Tìm kiếm, tìm "Báo cáo tuần", kéo lần 10/12 của W vào danh sách | Lần đó Hoàn thành ở 07/12, thời điểm hoàn thành 07/12 23:59. Nhóm đã xong: lần của W, R, Đ (cùng 23:59 thì việc thả sau ở trên). Có toast Hoàn tác |
| 6 | Ở tab Tìm kiếm, tìm "Gọi thợ" (không ẩn việc đã xong), kéo X vào danh sách | X vẫn Hoàn thành, ngày dự định 07/12, thời điểm hoàn thành tính lại thành 07/12 23:59. Nhóm đã xong: X, lần của W, R, Đ. Có toast Hoàn tác |
| 7 | Bấm "Quay lại hôm nay" | C hiện ké (việc dở). R, X và lần của W không có trong danh sách hôm nay |

## 15. Cửa sổ hẹp

#### TC-HN-39 · Cửa sổ 960: phần ngày rộng 664, hàng việc đủ cột

| | |
|---|---|
| Truy về | FR-HN-02 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Cửa sổ app khôi phục, rộng 1440. Cài đặt của máy: hai thanh mở |
| Ghi chú | Số đo theo bố cục đang vẽ (thanh trái 192, cột mục tiêu 192, thanh bên 320, dải 56 và 48); đo lại khi vẽ component (`windows.md` điểm 26) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo cửa sổ rộng 960 | Hai thanh tự thu thành dải. Cột mục tiêu rộng như ở 1440. Phần ngày rộng 664 |
| 2 | Xem một việc có tiêu đề dài, có Ưu tiên, Mục tiêu, Channel, Kế hoạch, Thực tế | Hàng việc đủ mọi cột; tiêu đề rộng ít nhất 136 |
| 3 | Kéo cửa sổ rộng 1300 | Thanh trái là dải, thanh bên mở; phần ngày rộng ít nhất 600 |

## 16. Khối hiện ké và lần bỏ lỡ

Kết quả prototype dời việc (#115) và kéo việc (#116).

#### TC-HN-40 · Khối hiện ké là một mốc; kéo đổi chỗ hoàn tác được

| | |
|---|---|
| Truy về | FR-HN-14, FR-HN-15, FR-HN-16, FR-HN-20, FR-VIEC-54 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T4 09/12/2026 09:00 |
| Dữ liệu | C1 xếp T6 04/12, C2 xếp T3 08/12, chưa xong (việc dở). A, B xếp 09/12, chưa xong, theo thứ tự đó. H ở Drift, ngăn Nháp, không có hạn chót |
| Ghi chú | Kết quả prototype #115, #116 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính danh sách 09/12 | Nhóm chưa xong: C1, C2, A, B |
| 2 | Kéo B lên trên C1 | B, C1, C2, A. C1, C2 vẫn hiện ké, ngày dự định không đổi |
| 3 | Ctrl+Z | C1, C2, A, B |
| 4 | Kéo A thả vào giữa C1 và C2 | A nằm ngay dưới khối: C1, C2, A, B |
| 5 | Kéo C2 thả xuống dưới B | C2 xếp ngầm vào 09/12, nằm theo chỗ thả: C1, A, B, C2 |
| 6 | Ctrl+Z, rồi chọn C2, bấm T | C2 về 08/12, hiện ké lại: C1, C2, A, B. Bấm T: C2 xếp 09/12, có toast Hoàn tác, rời khối và nằm ngay dưới khối: C1, C2, A, B |
| 7 | Đồng hồ tới 14:00. Đặt hạn chót của H là CN 06/12 | H bắt đầu hiện ké giữa ngày, chen vào khối theo tuổi (ngày của hạn chót 06/12, giữa C1 04/12 và C2 08/12): C1, H, C2, A, B. H có tag "Quá hạn" và nhãn "Lưu trữ · Nháp" |
| 8 | Chọn A, bấm Alt+↓, rồi Ctrl+Z | Sau Alt+↓: C1, H, C2, B, A. Sau Ctrl+Z: C1, H, C2, A, B |

#### TC-HN-41 · Lần bỏ lỡ tính theo ngày của quy tắc lặp

| | |
|---|---|
| Truy về | FR-HN-12 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T2 07/12/2026 09:00 |
| Dữ liệu | Series hằng tuần L, mỗi Thứ Hai, từ 07/12. Lần 07/12 chưa xong |
| Ghi chú | Kết quả prototype #115 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bỏ lần 14/12 ("Bỏ lần này") | Lần 07/12 vẫn chưa xong |
| 2 | Đồng hồ tới T3 08/12 00:00 | Lần 07/12 là việc dở, hiện ké ở 08/12 |
| 3 | Đồng hồ tới T2 14/12 00:00 | Lần 07/12 là lần bỏ lỡ từ 14/12 (ngày của quy tắc, dù lần 14/12 đã bỏ): không hiện ké, nằm lại ở 07/12, không vào Drift |
| 4 | Đồng hồ tới T2 21/12 00:00 | Lần 21/12 hiện ở 21/12. Lần 07/12 vẫn là lần bỏ lỡ |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-HN-01 | TC-HN-01, TC-WIN-33 |
| FR-HN-02 | TC-HN-01, TC-HN-39 |
| FR-HN-03 | TC-HN-16 |
| FR-HN-04 | TC-HN-19 |
| FR-HN-05 | TC-HN-17, TC-HN-14, TC-HN-36, TC-HN-38 |
| FR-HN-06 | TC-HN-18, TC-HN-36 |
| FR-HN-07 | TC-HN-20, TC-HN-21, TC-HN-04, TC-HN-34 |
| FR-HN-08 | TC-HN-22, TC-HN-35 |
| FR-HN-09 | TC-HN-23 |
| FR-HN-10 | TC-HN-12, TC-HN-13, TC-HN-34, TC-HN-35 |
| FR-HN-11 | TC-HN-14, TC-HN-15, TC-HN-35, TC-HN-38 |
| FR-HN-12 | TC-HN-02, TC-HN-05, TC-HN-30, TC-HN-34, TC-HN-36, TC-HN-41 |
| FR-HN-13 | TC-HN-03, TC-HN-04, TC-HN-31, TC-DRIFT-27 |
| FR-HN-14 | TC-HN-02, TC-HN-11, TC-HN-32, TC-HN-34, TC-DRIFT-27, TC-HN-40 |
| FR-HN-15 | TC-HN-07, TC-HN-08, TC-HN-33, TC-HN-37, TC-VIEC-21, TC-DRIFT-27, TC-HN-40 |
| FR-HN-16 | TC-HN-07, TC-HN-09, TC-HN-33, TC-DRIFT-27, TC-HN-40 |
| FR-HN-17 | TC-HN-02 |
| FR-HN-18 | TC-HN-06 |
| FR-HN-19 | TC-HN-09, TC-HN-37 |
| FR-HN-20 | TC-HN-10, TC-HN-11, TC-HN-23, TC-HN-32, TC-HN-37, TC-HN-40 |
| FR-HN-21 | TC-HN-29, TC-HN-17 |
| FR-HN-22 | TC-HN-24, TC-HN-18, TC-HN-37, TC-HN-38 |
| FR-HN-23 | TC-HN-25 |
| FR-HN-24 | TC-HN-26 |
| FR-HN-25 | TC-HN-27, TC-HN-28 |
| FR-BL-01 | TC-HN-20, TC-HN-21, TC-HN-34 |
| FR-BL-07 | TC-HN-03, TC-HN-08 |
| FR-BL-11 | TC-HN-06, TC-HN-14, TC-HN-17 |
| FR-BL-12 | TC-HN-17, TC-HN-24, TC-HN-26, TC-HN-36, TC-HN-38 |
| FR-BL-13 | TC-HN-18, TC-HN-24, TC-HN-38 |
| FR-BL-14 | TC-HN-22, TC-HN-23 |
| FR-BL-20 | TC-HN-08 |
| FR-BL-22 | TC-HN-26 |
| FR-BL-24 | TC-HN-25 |
| A11Y-03 | TC-HN-13 |
| FR-VIEC-54 | TC-HN-40 |

Các dòng FR-BL, FR-VIEC chỉ ghi test case của file này; test case chính của chúng ở [`tests/bang-va-lich.md`](bang-va-lich.md), [`tests/viec.md`](viec.md).
