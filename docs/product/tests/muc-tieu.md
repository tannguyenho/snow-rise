# Test case nhóm Mục tiêu

Cập nhật: 11/12/2026 · Trạng thái: bản nháp, chờ duyệt (#39), sửa theo #15, sửa theo #16 (#51), sửa theo #17 (#58), sửa theo #18 (#62); sửa theo #24 (#95); sửa câu chữ theo #25 (#99)

Test case cho [`features/muc-tieu.md`](../features/muc-tieu.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Test case không ghi đồng hồ thì dùng "Đồng hồ: T3 08/12/2026 09:00". Lịch làm việc mặc định T2–T6. Ngày làm việc là ngày lịch, sang ngày mới lúc 00:00 ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)).

Lịch để tra nhanh: T2 30/11, T3 01/12, T5 03/12, T6 04/12, T2 07/12, T3 08/12, T4 09/12, T5 10/12, T6 11/12, CN 13/12, T2 14/12, T4 16/12, T2 21/12, T2 28/12, T5 31/12, T2 04/01/2027 (Thứ Hai đầu tiên của tháng 1/2027), T2 11/01/2027, T2 01/02/2027. Tuần hiện tại mặc định là 07/12–13/12 (2026-W50).

"+ Mục tiêu", "+ Thêm việc" là nhãn làm việc của hai nút theo PRD; câu chữ cuối viết vào file ngôn ngữ lúc code, theo `design/.rules/UX-WRITING.md` (#25; khuôn mục 7).

Dữ liệu ghi "M bắt đầu 07/12" nghĩa là tuần bắt đầu của mục tiêu M là tuần có Thứ Hai 07/12. "Gắn M theo thứ tự A, B, C" nghĩa là thứ tự trong mục tiêu là A, B, C. Kế hoạch ghi "KH", Thực tế ghi "TT".

---

## 1. Tạo mục tiêu

Tạo mục tiêu nhanh, đúng channel và tuần bắt đầu.

#### TC-MT-01 · Tạo mục tiêu từ cột Hôm nay

| | |
|---|---|
| Truy về | FR-MT-01, FR-MT-02, FR-MT-04, FR-MT-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Hôm nay, xem cột mục tiêu | Cột chỉ có nút "+ Mục tiêu" |
| 2 | Bấm "+ Mục tiêu" | Popup Thêm mục tiêu mở, con trỏ ở ô tiêu đề. Có chip Channel; không có chip Bắt đầu, hạn chót hay ngày |
| 3 | Gõ "Ra mắt bản thử", Enter | Popup đóng, popup chi tiết không mở. Cột có "Ra mắt bản thử" với vòng xám, nằm trên nút "+ Mục tiêu" |
| 4 | Bấm "Ra mắt bản thử" ở cột | Popup chi tiết: trạng thái Mới tạo, chip "Bắt đầu · tuần 07/12", không có hạn chót |

#### TC-MT-02 · Tiêu đề rỗng, Ctrl+Enter và Esc

| | |
|---|---|
| Truy về | FR-MT-02 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "+ Mục tiêu", Enter ngay | Không lưu, popup vẫn mở |
| 2 | Gõ ba dấu cách, Enter | Không lưu, popup vẫn mở |
| 3 | Xoá, gõ "A", Ctrl+Enter | A được lưu; popup trống, con trỏ ở ô tiêu đề |
| 4 | Gõ "B", Esc | Có dialog hỏi có bỏ mục tiêu đang viết không. Đồng ý thì popup đóng, B không được lưu |
| 5 | Bấm "+ Mục tiêu", Esc ngay | Popup đóng, không hỏi |
| 6 | Ctrl+Z | A bị gỡ khỏi cột, không để lại gì ở tab Mục tiêu |

#### TC-MT-03 · Channel tự chọn theo tiêu đề

| | |
|---|---|
| Truy về | FR-MT-03 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Gia đình" cuối danh sách |
| Dữ liệu | Mục tiêu "Chuyển nhà" channel Gia đình, tạo 01/12. Mục tiêu "Ra mắt" channel Công việc, tạo 02/12 bằng popup Thêm mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "+ Mục tiêu", gõ "chuyen nha" | Chip Channel là Gia đình |
| 2 | Xoá, gõ "Học Rust" | Chip Channel là Công việc (mục tiêu tạo gần nhất) |
| 3 | Tự chọn Cá nhân, rồi gõ thêm thành "Chuyển nhà" | Chip vẫn là Cá nhân |
| 4 | Mở dropdown Channel | Có các channel theo thứ tự, mỗi channel có chấm màu; cuối dropdown là "Quản lý channel". Không có mục tạo channel nhanh |
| 5 | Chọn "Quản lý channel" | Không hỏi gì. Popup Thêm mục tiêu đóng, không có mục tiêu mới. Cài đặt mở ở mục Channel |
| 6 | Bấm Alt+← (hoặc nút lùi của chuột) | Về màn Hôm nay; popup Thêm mục tiêu mở lại, trống: không còn "Chuyển nhà", chip Channel về mặc định |
| 7 | Esc. Bấm "Chuyển nhà" ở cột; trong popup chi tiết, mở dropdown Channel, chọn "Quản lý channel" | Không hỏi gì; popup chi tiết mục tiêu đóng; Cài đặt mở ở mục Channel |

Ghi chú: hồ sơ chưa có mục tiêu nào thì channel là channel đầu danh sách (FR-MT-03, nhánh thứ ba); TC-MT-01 đi qua nhánh này. Bước 5–7: "Quản lý channel" không hỏi gì, nội dung đang viết bị xoá (#15).

#### TC-MT-04 · Thêm từ tab khi đang xem tuần tương lai

| | |
|---|---|
| Truy về | FR-MT-04, FR-MT-18 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, mở tab Mục tiêu, bấm › | Tab ở tuần 14/12–20/12, có "+ Mục tiêu" |
| 2 | Bấm "+ Mục tiêu", gõ "Học Rust", Enter | Card "Học Rust" ở tuần 14/12. Tuần bắt đầu là tuần 14/12. Card chỉ có phần đầu: không có dòng việc, không có câu gợi ý, không có nút thêm việc |
| 3 | Bấm ‹ về tuần 07/12; xem cột mục tiêu | Tab không có card "Học Rust"; cột không có "Học Rust" |
| 4 | Bấm ‹ tới tuần 30/11 | Không có nút "+ Mục tiêu" |

## 2. Trạng thái

Mục tiêu chỉ hoàn thành khi người dùng tự bấm.

#### TC-MT-05 · Có việc đầu tiên thì Đang thực hiện

| | |
|---|---|
| Truy về | FR-MT-05, FR-MT-10 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, Mới tạo. Việc A xếp 08/12, không có mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem cột mục tiêu | M có vòng xám |
| 2 | Mở A, ⋯ › Đặt mục tiêu, chọn M | M ở trạng thái Đang thực hiện, vòng tím ở cột, card và popup |
| 3 | Mở A, ⋯ › Bỏ mục tiêu | M vẫn Đang thực hiện, vòng tím |

#### TC-MT-06 · Xong mọi việc không tự hoàn thành mục tiêu

| | |
|---|---|
| Truy về | FR-MT-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn theo thứ tự A, B; A và B xếp 08/12, chưa xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xong A ở Hôm nay | M Đang thực hiện |
| 2 | Xong B | M vẫn Đang thực hiện, vòng tím. Không có toast hay thông báo nào, cả về việc lẫn về mục tiêu |

Ghi chú: [ADR-0004](../../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md); thay quy tắc "tự hoàn thành khi mọi việc xong" của #6.

#### TC-MT-07 · Hoàn thành khi còn việc chưa xong

| | |
|---|---|
| Truy về | FR-MT-06, FR-MT-09 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn A (xếp 08/12, chưa xong) và B (ngăn Nháp) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, bấm icon trạng thái | Không có dialog. M Hoàn thành, check xanh, có thời điểm hoàn thành. Không có toast |
| 2 | Xem A, B | A vẫn chưa xong ở 08/12, B vẫn ở Nháp; cả hai vẫn gắn M |
| 3 | Xem popup M | Không có nút "+ Thêm việc", không có icon lịch |
| 4 | Ctrl+Z | M về Đang thực hiện, thời điểm hoàn thành trống; popup có lại "+ Thêm việc" và icon lịch |

#### TC-MT-08 · Mở lại bằng tay

| | |
|---|---|
| Truy về | FR-MT-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | M1 Hoàn thành lúc 08/12 08:00, từng có việc A (đã bỏ liên kết). M2 Hoàn thành lúc 08/12 08:00, chưa từng có việc. Cả hai bắt đầu 07/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M1, bấm icon trạng thái | M1 Đang thực hiện, vòng tím; thời điểm hoàn thành trống. Không có toast |
| 2 | Mở popup M2, bấm icon trạng thái | M2 Mới tạo, vòng xám |

#### TC-MT-09 · Gắn việc làm mục tiêu đã hoàn thành mở lại

| | |
|---|---|
| Truy về | FR-MT-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, Hoàn thành; gắn A (đã xong 07/12). Mục tiêu N Đang thực hiện. Việc B xếp 08/12, không có mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm thêm việc ở Hôm nay, mở dropdown Mục tiêu | Nhóm Đang thực hiện có N; nhóm Đã hoàn thành có M, ở dưới cùng; cuối là bỏ chọn |
| 2 | Gõ "C", chọn M, Enter | M về Đang thực hiện. C ở cuối nhóm chưa xong của M |
| 3 | Hoàn thành lại M. Mở B, ⋯ › Đặt mục tiêu, chọn M | M về Đang thực hiện |
| 4 | Hoàn thành lại M. Mở A, Ctrl+D | Bản sao của A gắn M; M về Đang thực hiện |

#### TC-MT-10 · Series sinh lần mới, khôi phục, bỏ xong không mở lại

| | |
|---|---|
| Truy về | FR-MT-08 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. App mở |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, Hoàn thành. Series hằng ngày S, mẫu gắn M, đã sinh tới 22/12. Việc D gắn M, đã xong 07/12. Việc E gắn M, ở thùng rác, trước khi xoá là Đã xếp 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T4 09/12/2026 00:00 | S sinh lần 23/12, gắn M. M vẫn Hoàn thành |
| 2 | Bỏ hoàn thành D | D về Đã xếp 07/12 (việc dở). M vẫn Hoàn thành |
| 3 | Khôi phục E từ thùng rác | E về 09/12, gắn M. M vẫn Hoàn thành |
| 4 | Mở lần 10/12 của S, đổi tiêu đề, ⋯ › Cập nhật mọi lần chưa xong theo việc này | Các lần của S đổi tiêu đề, vẫn gắn M (vốn đã gắn). M vẫn Hoàn thành |

## 3. Cột mục tiêu ở Hôm nay

Cột chỉ hiện mục tiêu đang theo đuổi, mỗi dòng gọn.

#### TC-MT-11 · Cột hiện đúng mục tiêu

| | |
|---|---|
| Truy về | FR-MT-11, FR-MT-10, FR-MT-04 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Thứ tự mục tiêu: M4 (Mới tạo, bắt đầu 30/11), M1 (Đang thực hiện, bắt đầu 07/12, có việc), M2 (Mới tạo, bắt đầu 14/12), M3 (Hoàn thành lúc T2 07/12 15:00, bắt đầu 30/11) |
| Ghi chú | Xem ngày D: cột hiện mục tiêu bắt đầu không muộn hơn tuần chứa D, chưa hoàn thành hoặc hoàn thành vào hay sau ngày D; icon là trạng thái hiện tại (#15) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem cột mục tiêu ở Hôm nay | M4 (vòng xám), M1 (vòng tím), rồi "+ Mục tiêu". Không có M2 (chưa tới tuần bắt đầu), không có M3 (hoàn thành hôm qua) |
| 2 | Xem từng dòng | Chỉ có icon trạng thái và tiêu đề: không có thời gian, số đếm, channel hay vạch màu |
| 3 | Xem bố cục màn Hôm nay, thu hẹp cửa sổ | Cột nằm bên trái body, cạnh phần ngày; rộng không đổi, không có nút thu gọn |
| 4 | Bấm nhãn ngày ở header, chọn T2 14/12 | Cột: M4, M1, M2, rồi "+ Mục tiêu". Không có M3 |
| 5 | Bấm "+ Mục tiêu", gõ "M5", Enter. Bấm M5 ở cột | M5 ở cuối cột, vòng xám. Popup chi tiết M5 có chip "Bắt đầu · tuần 14/12" (tuần chứa ngày đang xem) |
| 6 | Esc. Bấm nhãn ngày, chọn T2 07/12 | Cột: M4, M1, M3 (check xanh: hoàn thành vào ngày đang xem). Không có M2, M5. Không có "+ Mục tiêu" (ngày đã qua) |
| 7 | Bấm nhãn ngày, chọn T6 04/12 | Cột: M4, M3. M3 có check xanh, là trạng thái hiện tại dù ngày 04/12 M3 chưa hoàn thành. Không có M1 (bắt đầu 07/12). Không có "+ Mục tiêu" |
| 8 | Bấm "Quay lại hôm nay" | Cột như bước 1; không có M5 (bắt đầu 14/12) |

#### TC-MT-12 · Sang ngày mới lúc 00:00

| | |
|---|---|
| Truy về | FR-MT-13, FR-MT-11 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: CN 13/12/2026 20:00. App mở |
| Dữ liệu | M1 Đang thực hiện, bắt đầu 07/12. M2 Mới tạo, bắt đầu 14/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M1, bấm icon trạng thái, đóng popup | M1 vẫn ở cột, icon check xanh |
| 2 | Đồng hồ tới CN 13/12/2026 23:59 | M1 vẫn ở cột; chưa có M2 |
| 3 | Đồng hồ tới T2 14/12/2026 00:00 | M1 rời cột; M2 xuất hiện, vòng xám |

#### TC-MT-13 · Bấm ở cột chỉ mở popup

| | |
|---|---|
| Truy về | FR-MT-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, Đang thực hiện |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm icon trạng thái của M ở cột | Popup chi tiết M mở. M vẫn Đang thực hiện |
| 2 | Esc. Bấm tiêu đề M ở cột | Popup chi tiết M mở |

## 4. Tab Mục tiêu theo tuần

Mỗi tuần hiện những mục tiêu đang theo đuổi trong tuần đó.

#### TC-MT-14 · Đi giữa các tuần và quy tắc hiện

| | |
|---|---|
| Truy về | FR-MT-14, FR-MT-15 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | M1 Đang thực hiện, bắt đầu 30/11. M2 Hoàn thành lúc T6 04/12 10:00, bắt đầu 30/11. M3 Hoàn thành lúc T3 08/12 08:30, bắt đầu 30/11. M4 Mới tạo, bắt đầu 14/12. Thứ tự M1, M2, M3, M4 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, mở tab Mục tiêu | Đầu tab "‹ Tuần 07/12 – 13/12 ›". Card M1, M3 (check xanh). Không có M2, M4 |
| 2 | Bấm › | Tuần 14/12–20/12: card M1, M4. Không có M3 |
| 3 | Bấm ‹ hai lần | Tuần 30/11–06/12: card M1, M2, M3. M3 hiện check xanh (trạng thái hiện tại) |
| 4 | Chuyển sang màn Lịch, mở tab Mục tiêu | Tab về tuần 07/12–13/12 |
| 5 | Mở màn Lưu trữ và Hôm nay | Thanh bên của cả hai màn có tab Mục tiêu |

#### TC-MT-15 · Hoàn thành sát nửa đêm: tuần tính theo ngày lịch

| | |
|---|---|
| Truy về | FR-MT-15, FR-MT-11, FR-MT-13 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: CN 13/12/2026 23:58. App mở |
| Dữ liệu | Mục tiêu M và N Đang thực hiện, cùng bắt đầu 07/12 |
| Ghi chú | Sửa theo #16 (ADR-0017): bỏ mốc đầu ngày, nên 02:00 sáng Thứ Hai không còn thuộc tuần trước |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, bấm icon trạng thái, đóng | M Hoàn thành, thời điểm hoàn thành CN 13/12 23:58. Cột vẫn có M (ngày làm việc CN 13/12) |
| 2 | Mở tab Mục tiêu | Tab ở tuần 07/12–13/12, có card M |
| 3 | Bấm › | Tuần 14/12–20/12 không có card M |
| 4 | Đồng hồ tới T2 14/12/2026 00:00. Rời màn rồi mở lại tab Mục tiêu | Cột không còn M, vẫn có N. Tab ở tuần 14/12–20/12, có N, không có M |
| 5 | Đồng hồ tới T2 14/12/2026 02:00. Mở popup N, bấm icon trạng thái, đóng | N Hoàn thành, thời điểm hoàn thành T2 14/12 02:00. Cột vẫn có N (ngày làm việc T2 14/12). Tab tuần 14/12–20/12 vẫn có card N |

#### TC-MT-16 · Card: việc, thời gian và check

| | |
|---|---|
| Truy về | FR-MT-16, FR-MT-06, FR-MT-29 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M channel Công việc, bắt đầu 07/12, gắn theo thứ tự: A chưa xong xếp 09/12, KH 30p, chưa có bản ghi; B xong T2 07/12, KH 1g, bản ghi 1g20; C xong T5 03/12, KH 1g, chưa có bản ghi; D ngăn Nháp, KH 2g, bản ghi cũ 45p |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Mục tiêu ở tuần 07/12, xem card M | Vạch màu theo màu của channel Công việc, vòng tím, tiêu đề, tên channel Công việc, "04:30 · 03:05". Thân card: A, D; dưới là B mờ. Không có C (xong tuần trước). Không có nút thêm việc, không có số đếm hay thanh tiến độ |
| 2 | Bấm ô xong của A | A xong, mờ, ở trên B; dòng A có Thực tế `--:--`. Không có toast. Tổng thành "04:30 · 03:35" (A được tính Kế hoạch 30p) |
| 3 | Bấm icon trạng thái của M trên card | M Hoàn thành, check xanh; card vẫn ở tuần 07/12 |
| 4 | Bấm tiêu đề M | Popup chi tiết M mở |

#### TC-MT-17 · Tuần trống và tuần đã qua

| | |
|---|---|
| Truy về | FR-MT-18 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Mục tiêu | Tuần 07/12: một câu trạng thái và "+ Mục tiêu" |
| 2 | Bấm ‹ | Tuần 30/11: câu trạng thái, không có "+ Mục tiêu" |

#### TC-MT-18 · Danh sách dài tải dần

| | |
|---|---|
| Truy về | FR-MT-17 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn 200 việc chưa xong ở Nháp |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Mục tiêu, xem card M | Card hiện một phần danh sách (ngưỡng: chờ design) |
| 2 | Cuộn tới cuối card | Việc được tải thêm cho tới đủ 200; giao diện không đứng, xong một việc trong card vẫn phản hồi như PERF-03 |
| 3 | Mở popup M, cuộn danh sách | Như bước 1–2 |

## 5. Dòng việc trong mục tiêu

Dòng việc gọn, bấm vào từng phần đều có tác dụng.

#### TC-MT-19 · Nội dung dòng việc

| | |
|---|---|
| Truy về | FR-MT-19, FR-MT-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn theo thứ tự: A xếp T4 09/12, KH 30p; B xếp T4 16/12, KH 1g; C ở Tháng tới, KH 2g, bản ghi cũ 45p; D việc dở xếp T5 03/12, KH 45p; E channel Cá nhân, xong T2 07/12, KH 30p, bản ghi 1g20, Ưu tiên Gấp; G xong T5 03/12, KH 1g, chưa có bản ghi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M | A: "T4", "00:30", "--:--". B: "16/12", "01:00", "--:--". C: "Tháng tới" (không có chữ "Lưu trữ"), "02:00", "00:45". D: "03/12", "00:45", "--:--". Nhóm đã xong, mờ, ở dưới: E "T2", "00:30", "01:20"; G "03/12", "01:00", "--:--". Mỗi việc trên một dòng; không dòng nào hiện channel, priority, hạn chót hay subtask |
| 2 | Mở tab Mục tiêu, xem card M | Giống bước 1, trừ G: card không hiện việc xong ở tuần trước |

#### TC-MT-20 · Bấm ô xong, ngày và tiêu đề trên dòng việc

| | |
|---|---|
| Truy về | FR-MT-20 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn: A xếp 09/12; C ở Tháng tới; E xong 07/12; F một lần của series hằng tuần, xếp 14/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, bấm "T4" của A | Mở menu chip Ngày như Chi tiết việc: ngày đã qua mờ, có Lưu trữ kèm sáu ngăn |
| 2 | Chọn T6 11/12 | A xếp 11/12, dòng hiện "T6"; A vẫn gắn M |
| 3 | Bấm "Tháng tới" của C, chọn hôm nay | C rời Drift, xếp 08/12; dòng hiện "T3" |
| 4 | Bấm "T2" của E | Không có menu nào mở |
| 5 | Bấm "14/12" của F | Menu không có lựa chọn Lưu trữ |
| 6 | Esc. Bấm ô xong của A | A xong, không có toast. Bấm ra ngoài ô nhập, Ctrl+Z thì A về chưa xong |
| 7 | Bấm tiêu đề A | Chi tiết việc của A mở, thay chỗ popup M (TC-MT-28) |

#### TC-MT-21 · Thứ tự việc trong mục tiêu

| | |
|---|---|
| Truy về | FR-MT-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn theo thứ tự A, B, C (chưa xong, xếp 08/12) và D (xong 07/12 10:00). Việc E xếp 08/12, không có mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M | Chưa xong: A, B, C. Đã xong: D |
| 2 | Kéo C lên đầu nhóm chưa xong | C, A, B. Card M ở tab cũng là C, A, B. Thứ tự A, B, C ở danh sách Hôm nay không đổi |
| 3 | Xong A | Chưa xong: C, B. Đã xong: A, rồi D |
| 4 | Bỏ xong A | Chưa xong: C, B, A |
| 5 | Mở E, ⋯ › Đặt mục tiêu, chọn M | Chưa xong: C, B, A, E |
| 6 | Thử kéo D | Không kéo được |
| 7 | Xem nhật ký của C | Không có dòng nào về thứ tự |

#### TC-MT-22 · Mỗi series chỉ hiện lần gần nhất và lần dở

| | |
|---|---|
| Truy về | FR-MT-22, FR-MT-29 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Series bật lúc T2 07/12/2026, app mở mỗi ngày |
| Dữ liệu | Mục tiêu M bắt đầu 07/12. Series hằng ngày S1 "Tập Rust", KH 30p, mẫu gắn M: đã sinh 07/12–22/12 (16 lần), chưa lần nào xong. Series hằng tuần S2 "Họp tuần" vào Thứ Hai, KH 1g, mẫu gắn M: đã sinh 07/12, 14/12, 21/12, chưa lần nào xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M | Chỉ có ba dòng: S2 lần 07/12 ("T2", lần dở), S2 lần 14/12 ("14/12"), S1 lần 08/12 ("T3"). Không có S1 lần 07/12 (lần bỏ lỡ) và các lần xa hơn. Tổng KH "11:00" |
| 2 | Xong S1 lần 08/12 | S1 lần 08/12 mờ ở nhóm đã xong; S1 lần 09/12 ("T4") hiện ở nhóm chưa xong |

Ghi chú: thứ tự giữa các dòng của series không kiểm ở đây.

## 6. Popup chi tiết mục tiêu

Xem và sửa một mục tiêu.

#### TC-MT-23 · Bố cục và tự lưu

| | |
|---|---|
| Truy về | FR-MT-23, FR-MT-24, FR-MT-36 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M "Ra mắt" channel Công việc, bắt đầu 07/12, Đang thực hiện, ghi chú trống, gắn A (xếp 08/12, channel Công việc) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm M ở cột | Header: vạch màu theo màu của channel Công việc, chip Công việc, chip "Bắt đầu · tuần 07/12", icon lịch, ⋯, nút đóng; không có hạn chót. Body: vòng tím, tiêu đề, tổng KH, tổng TT, dòng A, "+ Thêm việc", ghi chú. Footer bảy ô T2–CN. Không có nút Lưu, không có nhật ký |
| 2 | Mở ⋯ | Chỉ có Xoá mục tiêu |
| 3 | Sửa tiêu đề thành "Ra mắt bản thử", bấm ra ngoài | Lưu ngay; cột hiện "Ra mắt bản thử" |
| 4 | Xoá hết tiêu đề, bấm ra ngoài | Tiêu đề về "Ra mắt bản thử" |
| 5 | Gõ ghi chú "Bản thử nội bộ", chờ 1 giây, Esc, mở lại M | Ghi chú còn |
| 6 | Đổi chip Channel sang Cá nhân | Vạch màu của M theo màu của channel Cá nhân. A vẫn ở channel Công việc |
| 7 | Bấm ra ngoài ô nhập, Ctrl+Z | M về channel Công việc |

#### TC-MT-24 · Chip Bắt đầu

| | |
|---|---|
| Truy về | FR-MT-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, Đang thực hiện, gắn A xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, bấm chip Bắt đầu | Menu có Tuần này, Tuần sau, Tháng sau |
| 2 | Chọn Tuần sau | Chip "Bắt đầu · tuần 14/12". M rời cột Hôm nay. M vẫn Đang thực hiện; A không đổi |
| 3 | Chọn Tháng sau | Chip "Bắt đầu · tuần 04/01" |
| 4 | Chọn Tuần này | Chip "Bắt đầu · tuần 07/12". M về cột Hôm nay |

#### TC-MT-25 · Tính tuần cho Tuần này, Tuần sau, Tháng sau

| | |
|---|---|
| Truy về | FR-MT-25 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ giả theo từng dòng |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ T5 31/12/2026 10:00; tính ba lựa chọn | Tuần này 28/12/2026; Tuần sau 04/01/2027; Tháng sau 04/01/2027 |
| 2 | Đồng hồ T2 11/01/2027 10:00 | Tháng sau 01/02/2027 (ngày 1 là Thứ Hai) |
| 3 | Đồng hồ CN 03/01/2027 23:59 | Tuần này 28/12/2026; Tuần sau 04/01/2027 |
| 4 | Đồng hồ T2 04/01/2027 00:00 | Tuần này 04/01/2027; Tuần sau 11/01/2027; Tháng sau 01/02/2027 |

#### TC-MT-26 · Thêm việc từ popup mục tiêu

| | |
|---|---|
| Truy về | FR-MT-26, FR-MT-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M channel Công việc, bắt đầu 07/12, Mới tạo, chưa có việc. Việc cũ "Viết spec" channel Cá nhân |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M | Danh sách chỉ có "+ Thêm việc", không có câu gợi ý |
| 2 | Bấm "+ Thêm việc" | Popup Thêm việc chồng lên trên popup M. Chip Ngày "Lưu trữ · Nháp", chip Mục tiêu M, chip Channel Công việc |
| 3 | Gõ "Viết spec", Enter | Về popup M. Chip Channel vẫn là Công việc lúc lưu (không tự chọn theo việc cũ). Dòng "Viết spec", "Nháp", cuối nhóm chưa xong. M Đang thực hiện |
| 4 | Bấm "+ Thêm việc", gõ "X", Ctrl+Enter, gõ "Y", Enter | X, Y gắn M, theo thứ tự "Viết spec", X, Y |

#### TC-MT-27 · Footer Thực tế theo ngày

| | |
|---|---|
| Truy về | FR-MT-27, FR-MT-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T4 09/12/2026 10:00 |
| Dữ liệu | Mục tiêu M bắt đầu 30/11, gắn: A có bản ghi 45p ngày 07/12 và 30p ngày 09/12; B xong T3 08/12, KH 1g, chưa có bản ghi; C chưa xong xếp 08/12, KH 2g, chưa có bản ghi; D có bản ghi 1g20 ngày T3 01/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, xem footer | T2 "00:45", T3 "01:00", T4 "00:30", T5–CN "--:--". Ô T4 khác các ô khác (màu theo token, chờ design). C không được tính |
| 2 | Không hover footer | Không có nút ‹ › |
| 3 | Hover footer, bấm ‹ | Tuần 30/11–06/12, hiện khoảng ngày; T3 "01:20", các ô khác "--:--" |
| 4 | Bấm › hai lần | Tuần 14/12–20/12, mọi ô "--:--" |
| 5 | Đóng popup, mở lại | Footer ở tuần 07/12–13/12 |

## 7. Đi giữa việc và mục tiêu

Popup thay chỗ nhau, quay lại bằng nút lùi ([ADR-0005](../../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md)).

#### TC-MT-28 · Việc và mục tiêu thay chỗ nhau

| | |
|---|---|
| Truy về | FR-MT-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn A xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm M ở cột | Popup M mở |
| 2 | Bấm tiêu đề A | Chi tiết việc của A thay chỗ popup M: chỉ một popup đang mở. Chi tiết việc không có nút quay lại |
| 3 | Bấm dòng mục tiêu M trong A | Popup M thay chỗ A |
| 4 | Bấm nút lùi của chuột | Về Chi tiết việc của A |
| 5 | Alt+← | Về popup M |
| 6 | Alt+← | Popup đóng |
| 7 | Mở M, bấm A, Esc | Đóng hẳn, không còn popup nào |
| 8 | Xem nhật ký của A | Không có dòng nào về mở hay đóng popup |

#### TC-MT-29 · Popup chồng lên trong chuỗi

| | |
|---|---|
| Truy về | FR-MT-28 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn A |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, bấm "+ Thêm việc" | Popup Thêm việc chồng lên, popup M vẫn ở dưới |
| 2 | Gõ "Z", Esc, đồng ý bỏ | Chỉ popup Thêm việc đóng; popup M vẫn mở |
| 3 | Bấm A. Trong A, mở dropdown Channel | Dropdown mở trên A; cuối dropdown là "Quản lý channel". Không có popup Quản lý channel |
| 4 | Esc | Chỉ dropdown đóng; về A |

## 8. Thời gian của mục tiêu

Tổng thời gian luôn khớp với việc.

#### TC-MT-30 · Tính tổng Kế hoạch và Thực tế

| | |
|---|---|
| Truy về | FR-MT-29 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M gắn: A xong, KH 1g, bản ghi 1g20; B xong, KH 30p, chưa có bản ghi; C chưa xong, KH 2g, chưa có bản ghi; D chưa xong ở Nháp, KH 45p, bản ghi 15p; E ở thùng rác, KH 3g, bản ghi 1g; F chưa xong, KH 30p, bản ghi 10p. Mục tiêu M2 chưa có việc |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính tổng của M | KH "04:45" (A, B, C, D, F). TT "02:15" (A 1:20, B lấy KH 0:30, C 0, D 0:15, F 0:10). E không được tính |
| 2 | Chuyển A vào thùng rác, tính lại | KH "03:45", TT "00:55" |
| 3 | Thêm bốn việc chưa xong gắn M, mỗi việc KH 8g, tính lại | KH "35:45" |
| 4 | Tính tổng của M2 | KH "--:--", TT "--:--" |

Ghi chú: "không lưu tổng" (CLD-10) kiểm ở `tests/chung.md` (#29), không kiểm bằng test Unit này.

## 9. Kéo thả

Gắn việc và sắp thứ tự bằng kéo thả.

#### TC-MT-31 · Kéo việc vào mục tiêu ở cột và card

| | |
|---|---|
| Truy về | FR-MT-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | M1, M2 Đang thực hiện, bắt đầu 07/12. A xếp 08/12, không có mục tiêu. B gắn M1. C xong 07/12, không có mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo A từ danh sách Hôm nay thả lên M1 ở cột | A gắn M1, cuối nhóm chưa xong của M1. Không có toast. Nhật ký của A: mục tiêu (trống → M1) |
| 2 | Mở tab Mục tiêu, kéo B từ card M1 thả lên card M2 | B gắn M2. Nhật ký của B: mục tiêu (M1 → M2) |
| 3 | Ctrl+Z | B về M1 |
| 4 | Kéo A thả lên M1 ở cột | Không đổi gì; nhật ký của A không có dòng mới |
| 5 | Ở Bảng, kéo C thả lên card M2 | C gắn M2, nằm trong nhóm đã xong |

#### TC-MT-32 · Không thả việc vào mục tiêu Hoàn thành

| | |
|---|---|
| Truy về | FR-MT-09, FR-MT-31 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | M3 Hoàn thành lúc 08/12 08:00, bắt đầu 07/12 (vẫn hiện ở cột). A xếp 08/12, không có mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo A lên M3 ở cột | Con trỏ hiện dấu cấm. Thả ra: A không gắn mục tiêu; M3 vẫn Hoàn thành |
| 2 | Mở tab Mục tiêu, kéo A lên card M3 | Như bước 1 |

#### TC-MT-33 · Kéo việc từ card ra ngoài

| | |
|---|---|
| Truy về | FR-MT-32, FR-BL-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M bắt đầu 07/12, gắn A (ngăn Nháp), B (xếp 10/12) và C (ngăn Nháp). Không gắn M: X xếp 08/12 chưa xong, H xong 08/12 |
| Ghi chú | Bước 3–4 sửa theo #16 ([ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)): ngày đã qua nhận việc thả vào, việc thành Hoàn thành |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, mở tab Mục tiêu, kéo A từ card M thả lên trên X trong danh sách Hôm nay | A xếp 08/12, đứng ngay trên X trong nhóm chưa xong, vẫn gắn M; dòng của A trong card hiện "T3" |
| 2 | Kéo C từ card M thả lên H (nhóm đã xong) | C xếp 08/12, chưa xong, nằm cuối nhóm chưa xong (sau X) |
| 3 | Bấm nhãn ngày ở header, chọn T2 07/12. Kéo B từ card M vào danh sách | B Hoàn thành ở 07/12, thời điểm hoàn thành T2 07/12 23:59, nằm trong nhóm đã xong; vẫn gắn M. Trong card, B ở nhóm đã xong, mờ, hiện "T2". Có toast Hoàn tác |
| 4 | Bấm Hoàn tác trên toast | B về xếp 10/12, chưa xong, đúng vị trí cũ trong card |
| 5 | Mở màn Lưu trữ, mở tab Mục tiêu, kéo B từ card M vào ngăn Tháng tới | B ở Drift, ngăn Tháng tới, vẫn gắn M; dòng của B hiện "Tháng tới" |

#### TC-MT-34 · Đổi thứ tự mục tiêu khi có mục tiêu ẩn

| | |
|---|---|
| Truy về | FR-MT-33 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Thứ tự mục tiêu M1, M4, M2, M3. M1, M2, M3 bắt đầu 07/12; M4 bắt đầu 14/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem cột Hôm nay | M1, M2, M3 |
| 2 | Kéo M3 thả giữa M1 và M2 ở cột | Cột: M1, M3, M2. Thứ tự đầy đủ: M1, M3, M4, M2 |
| 3 | Mở tab Mục tiêu, tuần 14/12 | M1, M3, M4, M2 |
| 4 | Ctrl+Z | Thứ tự đầy đủ về M1, M4, M2, M3 |

#### TC-MT-35 · Đường bàn phím, tìm kiếm và phím tắt

| | |
|---|---|
| Truy về | FR-MT-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu "Ra mắt" bắt đầu 07/12. Việc A "Viết đề xuất" xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chỉ dùng bàn phím: chọn A bằng ↑ ↓, Enter, mở ⋯, chọn Đặt mục tiêu, chọn "Ra mắt" | A gắn "Ra mắt" |
| 2 | Ctrl+F, gõ "Ra mắt" | Không có kết quả nào là mục tiêu; bộ lọc không có mục Mục tiêu |
| 3 | Bấm ? | Bảng phím tắt không có nhóm phím cho mục tiêu; có Alt+← cho popup |

## 10. Việc nhắc lên kế hoạch

Tạo nhanh một việc để không quên lên kế hoạch cho mục tiêu.

#### TC-MT-36 · Tạo việc nhắc từ card và popup

| | |
|---|---|
| Truy về | FR-MT-34 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M "Ra mắt" channel Công việc, bắt đầu 07/12, Đang thực hiện. Việc X xếp 10/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Mục tiêu, hover card M | Hiện icon lịch. Rời chuột thì icon ẩn |
| 2 | Bấm icon lịch | Lịch tháng 12/2026; 01/12–07/12 mờ, không chọn được; không có chọn giờ |
| 3 | Chọn T5 10/12 | Có một việc mới nhắc lên kế hoạch cho «Ra mắt» (tiêu đề chứa tiêu đề mục tiêu): xếp 10/12, sau X; gắn M; channel Công việc; KH 15p; Ưu tiên Trung bình; không có timebox. Toast nói ngày đã thêm, có Hoàn tác. Popup Thêm việc không mở. Card M có dòng mới "T5", "00:15" ở cuối nhóm chưa xong. Nhật ký của việc: tạo việc, nguồn nhắc lên kế hoạch |
| 4 | Bấm Hoàn tác trên toast | Việc vừa tạo không còn |
| 5 | Mở popup M, bấm icon lịch ở header | Lịch tháng mở như bước 2 |

#### TC-MT-37 · Mục tiêu Hoàn thành không có icon lịch

| | |
|---|---|
| Truy về | FR-MT-34, FR-MT-09 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Mục tiêu M Hoàn thành lúc 08/12 08:00, bắt đầu 07/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Mục tiêu, hover card M | Không có icon lịch |
| 2 | Mở popup M | Header không có icon lịch |

## 11. Xoá mục tiêu

Xoá không mất việc.

#### TC-MT-38 · Xoá giữ việc, hoàn tác được

| | |
|---|---|
| Truy về | FR-MT-35 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Thứ tự mục tiêu N, M, P; cả ba bắt đầu 07/12. M Đang thực hiện, gắn: A chưa xong xếp 09/12; B xong 07/12; C ở thùng rác; mẫu của series hằng tuần S |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup M, ⋯ › Xoá mục tiêu | Dialog xác nhận nói các việc được giữ lại, chỉ bỏ liên kết |
| 2 | Đồng ý | Popup đóng, có toast Hoàn tác. M không còn ở cột, ở tab (mọi tuần), ở dropdown Mục tiêu, và không có trong Thùng rác. A, B ở chỗ cũ, không gắn mục tiêu; nhật ký A và B có "Bỏ mục tiêu «M»". Mẫu S không có mục tiêu |
| 3 | Bấm Hoàn tác trên toast | M về cột, giữa N và P, Đang thực hiện. A, B, C và mẫu S gắn lại M |
| 4 | Xoá M lần nữa. Đồng hồ tới T2 11/01/2027 05:00 (app mở) | Bản ghi của M không còn trong dữ liệu (purge sau 30 ngày) |

## 12. Channel

Mục tiêu và việc có channel riêng.

#### TC-MT-39 · Đổi màu, xoá channel của mục tiêu

| | |
|---|---|
| Truy về | FR-MT-36 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Gia đình" |
| Dữ liệu | Mục tiêu M channel Gia đình, bắt đầu 07/12, gắn A (channel Công việc) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Channel, đổi màu của Gia đình sang một màu khác trong bảng | Vạch màu của M ở card và popup đổi theo màu mới |
| 2 | Xoá channel Gia đình, chọn channel nhận là Cá nhân | M ở channel Cá nhân. A vẫn ở Công việc |
| 3 | Mở popup M, đổi channel sang Công việc | A không đổi |

## 13. Agent

Agent làm việc với mục tiêu trong ranh giới.

#### TC-MT-40 · Agent tạo mục tiêu, gắn việc, hoàn thành khi được nhờ, ghi thẳng

| | |
|---|---|
| Truy về | FR-MT-37, FR-MT-05, FR-MT-06 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả, đã kết nối |
| Dữ liệu | Việc A xếp 08/12. Lượt 1 của agent giả: `list_goals`, `save_goals` tạo mục tiêu N "Học tiếng Nhật", `update_tasks` gắn A vào N. Lượt 2 (người dùng nhắn "đánh dấu N xong"): `save_goals` với N `status: done` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn cho agent ở tab Agent, lượt 1 xong | Không có thẻ duyệt. Có N, Đang thực hiện (có A). Nhật ký của A: mục tiêu (trống → N), tác nhân agent. Khối Đã thay đổi có hai dòng N, A |
| 2 | Bấm Hoàn tác cả lượt | A không gắn mục tiêu; N gắn `deleted_at`, không còn hiện ở đâu |
| 3 | Nhắn lại, lượt 1 chạy lại. Nhắn "đánh dấu N xong" | N Hoàn thành, có thời điểm hoàn thành. Khối của lượt 2 có dòng N |
| 4 | Ctrl+Z (con trỏ ngoài ô nhập) | N vẫn Hoàn thành |
| 5 | Hoàn tác dòng N ở khối lượt 2 | N về Đang thực hiện, không còn thời điểm hoàn thành |

Ghi chú: agent chỉ hoàn thành mục tiêu khi người dùng yêu cầu hay đã dặn là hướng dẫn của harness (#18, [ADR-0025](../../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)), không kiểm được bằng agent giả (khuôn mục 10); app không chặn `save_goals` hoàn thành. MCP local không có tool xoá mục tiêu ([`mcp-local.md`](../mcp-local.md) mục 3.2).

## 14. Quy tắc ngày giờ

Quy tắc ngày giờ của nhóm có test Unit riêng (khuôn mục 5), ngoài các test Giao diện ở trên.

#### TC-MT-41 · Mục tiêu hiện ở cột và tab theo ngày làm việc

| | |
|---|---|
| Truy về | FR-MT-11, FR-MT-13, FR-MT-15 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ giả theo từng bước |
| Dữ liệu | M1 bắt đầu 07/12, Hoàn thành lúc CN 13/12/2026 23:30. M2 bắt đầu 14/12, Mới tạo. M3 bắt đầu 07/12, Hoàn thành lúc T3 08/12/2026 10:00. M4 bắt đầu 07/12, Hoàn thành lúc T2 14/12/2026 00:30 |
| Ghi chú | Sửa theo #16 (ADR-0017): ngày làm việc là ngày lịch, không còn mốc đầu ngày 04:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ T2 14/12/2026 01:00; tính cột Hôm nay | Ngày làm việc là T2 14/12, tuần hiện tại 14/12. Cột có M2, M4 (M4 hoàn thành trong ngày làm việc hôm nay). Không có M1 (hoàn thành CN 13/12), M3 |
| 2 | Tính tab cho tuần 07/12 | M1, M3, M4 (M1, M3 hoàn thành trong tuần 07/12; M4 hoàn thành sau tuần đó) |
| 3 | Tính tab cho tuần 14/12 | M2, M4. Không có M1 |
| 4 | Đồng hồ T3 15/12/2026 00:00; tính cột | Chỉ M2 |

#### TC-MT-42 · Nhãn ngày của dòng việc và lần lặp được hiện

| | |
|---|---|
| Truy về | FR-MT-19, FR-MT-22 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ giả theo từng bước |
| Dữ liệu | Series hằng ngày S1 và series hằng tuần S2 (Thứ Hai), cả hai gắn M, chưa lần nào xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ T3 08/12/2026 09:00; tính nhãn cho ngày dự định 07/12, 13/12, 06/12, 14/12 và một việc ở ngăn Quý tới | "T2", "CN", "06/12", "14/12", "Quý tới" |
| 2 | Đồng hồ CN 13/12/2026 23:59; tính nhãn cho 14/12 | "14/12" (tuần hiện tại vẫn là 07/12) |
| 3 | Đồng hồ T2 14/12/2026 00:00; tính nhãn cho 14/12 | "T2" |
| 4 | Đồng hồ T3 08/12/2026 09:00; tính các lần được hiện | S1: chỉ lần 08/12. S2: lần 07/12 (lần dở) và lần 14/12 |
| 5 | Đồng hồ T2 14/12/2026 00:00; tính các lần được hiện | S1: chỉ lần 14/12. S2: chỉ lần 14/12 (lần 07/12 đã thành lần bỏ lỡ) |

#### TC-MT-43 · Thực tế theo ngày tính theo ngày làm việc của bản ghi

| | |
|---|---|
| Truy về | FR-MT-30 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T4 09/12/2026 12:00 |
| Dữ liệu | Mục tiêu M gắn: A có hai bản ghi từ một lần chạy qua 00:00, T3 08/12 23:30–00:00 và T4 09/12 00:00–00:30; B có bản ghi T4 09/12 02:00–02:30; C xong lúc T4 09/12 10:00, KH 45p, chưa có bản ghi |
| Ghi chú | Sửa theo #16 (ADR-0017): B không còn thuộc 08/12. Sửa theo #17 ([ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md)): lần chạy qua 00:00 tách làm hai bản ghi, thay "bản ghi thuộc ngày lịch lúc bắt đầu". Bước 2 đổi timezone thay cho đổi mốc đầu ngày (đã bỏ) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tính Thực tế theo ngày của tuần 07/12 | T3 "00:30" (phần của A trước 00:00). T4 "01:45" (A 30p, B 30p, C 45p). Các ngày khác "--:--" |
| 2 | Đổi timezone của hồ sơ sang `Asia/Tokyo` (UTC+9), tính lại | Không đổi, dù bản ghi đầu của A bắt đầu lúc 01:30 ngày 09/12 giờ Tokyo: ngày làm việc của bản ghi đã lưu lúc tạo (SRS mục 2.3) |

## Truy vết

| FR | Test case |
|---|---|
| FR-MT-01 | TC-MT-01 |
| FR-MT-02 | TC-MT-01, TC-MT-02 |
| FR-MT-03 | TC-MT-03 |
| FR-MT-04 | TC-MT-01, TC-MT-04, TC-MT-11 |
| FR-MT-05 | TC-MT-05, TC-MT-26, TC-MT-40 |
| FR-MT-06 | TC-MT-06, TC-MT-07, TC-MT-16, TC-MT-40 |
| FR-MT-07 | TC-MT-08 |
| FR-MT-08 | TC-MT-09, TC-MT-10 |
| FR-MT-09 | TC-MT-07, TC-MT-32, TC-MT-37 |
| FR-MT-10 | TC-MT-05, TC-MT-11 |
| FR-MT-11 | TC-MT-01, TC-MT-11, TC-MT-12, TC-MT-15, TC-MT-41 |
| FR-MT-12 | TC-MT-13 |
| FR-MT-13 | TC-MT-12, TC-MT-15, TC-MT-41 |
| FR-MT-14 | TC-MT-14 |
| FR-MT-15 | TC-MT-14, TC-MT-15, TC-MT-41 |
| FR-MT-16 | TC-MT-16 |
| FR-MT-17 | TC-MT-18 |
| FR-MT-18 | TC-MT-04, TC-MT-17 |
| FR-MT-19 | TC-MT-19, TC-MT-42 |
| FR-MT-20 | TC-MT-20 |
| FR-MT-21 | TC-MT-21 |
| FR-MT-22 | TC-MT-22, TC-MT-42 |
| FR-MT-23 | TC-MT-19, TC-MT-23 |
| FR-MT-24 | TC-MT-23 |
| FR-MT-25 | TC-MT-24, TC-MT-25 |
| FR-MT-26 | TC-MT-26 |
| FR-MT-27 | TC-MT-27 |
| FR-MT-28 | TC-MT-28, TC-MT-29 |
| FR-MT-29 | TC-MT-16, TC-MT-22, TC-MT-30 |
| FR-MT-30 | TC-MT-27, TC-MT-43 |
| FR-MT-31 | TC-MT-31, TC-MT-32 |
| FR-MT-32 | TC-MT-33 |
| FR-MT-33 | TC-MT-34 |
| FR-MT-34 | TC-MT-36, TC-MT-37 |
| FR-MT-35 | TC-MT-38 |
| FR-MT-36 | TC-MT-23, TC-MT-39 |
| FR-MT-37 | TC-MT-40 |
| FR-MT-38 | TC-MT-35 |
| FR-BL-12 | TC-MT-33 |
