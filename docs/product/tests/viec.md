# Test case nhóm Việc

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, chờ duyệt (#31; sửa theo #15, #46; sửa theo #16 (#51); sửa theo #17 (#58); sửa theo #20 (#68); sửa theo #22 (#76); sửa TC-VIEC-11 theo #74 (#79)); sửa theo #24 (#95); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa theo kết quả prototype #115, #116 và #123

Test case cho [`features/viec.md`](../features/viec.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Test case không ghi đồng hồ thì dùng "Đồng hồ: T3 08/12/2026 09:00".

Lịch tuần tham chiếu để tra nhanh: T2 07/12, T3 08/12, T4 09/12, T5 10/12, T6 11/12, T7 12/12, CN 13/12. Với hôm nay là 08/12, cửa sổ sinh lần lặp chạy tới hết T3 22/12.

---

## 1. Thêm việc bằng popup

Popup Thêm việc giống nhau ở mọi chỗ, chỉ giá trị mặc định đổi theo chỗ bấm.

#### TC-VIEC-01 · Thêm việc ở Hôm nay chỉ với tiêu đề

| | |
|---|---|
| Truy về | FR-VIEC-01, FR-VIEC-02, FR-VIEC-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc "Đọc email" xếp T3 08/12 chưa xong; việc "Gọi điện" xếp T3 08/12 đã xong |
| Dữ liệu | Tiêu đề "  Viết báo cáo tuần  " (hai dấu cách ở mỗi đầu) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm nút thêm việc | Popup Thêm việc mở, con trỏ ở ô tiêu đề. Có đúng năm chip Ngày, Kế hoạch, Channel, Mục tiêu, Ưu tiên; không có hạn chót, ghi chú, subtask, lặp lại, menu ⋯. Ngày là hôm nay, Ưu tiên là Trung bình, Kế hoạch là 30p, Mục tiêu trống |
| 2 | Gõ tiêu đề, Enter | Popup đóng. Việc "Viết báo cáo tuần" (không còn khoảng trắng hai đầu) xếp 08/12, nằm ngay sau "Đọc email" và trước "Gọi điện" |
| 3 | Mở tab Lưu trữ, bấm nút "+ Thêm việc" | Popup giống hệt bước 1, chỉ khác chip Ngày là "Lưu trữ · Nháp" |

#### TC-VIEC-02 · Ngày và mục tiêu mặc định theo chỗ bấm

| | |
|---|---|
| Truy về | FR-VIEC-03, FR-VIEC-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M "Ra mắt bản thử" Đang thực hiện; mục tiêu H "Học xong khoá A" Hoàn thành |
| Ghi chú | Bước 2 theo FR-BL-11 (#16, [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md), thay "cột ngày đã qua thì mặc định hôm nay"). Phím N ở cột ngày đã qua: test của `bang-va-lich.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Bảng, bấm thêm việc ở cột T5 10/12 | Chip Ngày là 10/12 |
| 2 | Esc. Ở cột T2 07/12, bấm `+ Thêm việc` | Nút vẫn hiện ở chỗ cũ nhưng bị disable; popup không mở |
| 3 | Mở popup chi tiết mục tiêu M, bấm thêm việc | Chip Ngày là "Lưu trữ · Nháp", chip Mục tiêu là M, chip Channel là channel của M |
| 4 | Mở dropdown Mục tiêu | Nhóm Đang thực hiện có M; nhóm Đã hoàn thành có H, nằm dưới M; cuối cùng là lựa chọn bỏ chọn (#14) |
| 5 | Esc hai lần. Mở màn Tập trung, bấm N | Chip Ngày là hôm nay, Mục tiêu trống |

#### TC-VIEC-03 · Thêm việc từ một khoảng giờ trên Lịch

| | |
|---|---|
| Truy về | FR-VIEC-03, FR-BL-11, FR-BL-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lịch kiểu xem tuần, kéo khoảng 14:00–15:30 ở T4 09/12 | Popup Thêm việc mở. Chip Ngày là 09/12 kèm 14:00–15:30; Kế hoạch là 1g30 |
| 2 | Gõ "Họp với khách", Enter | Việc xếp 09/12, thời lượng dự kiến 1g30, có đúng một timebox đã đặt 09/12 14:00–15:30 (block nền đặc) |
| 3 | Bấm vào giờ trống 16:07 ở T4 09/12 | Popup Thêm việc mở. Chip Ngày là 09/12 kèm giờ bắt đầu 16:05; Kế hoạch là 30p |
| 4 | Gõ "Gọi lại khách", Enter | Việc xếp 09/12, Kế hoạch 30p, có đúng một timebox đã đặt 09/12 16:05–16:35 |
| 5 | Kéo khoảng 14:00–15:00 ở T2 07/12 (ngày đã qua), rồi bấm vào giờ trống 16:00 cùng ngày | Popup Thêm việc không mở cả hai lần; không có việc mới |

#### TC-VIEC-04 · Tiêu đề rỗng, khoảng trắng, quá 200 ký tự

| | |
|---|---|
| Truy về | FR-VIEC-02 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Chuỗi 201 ký tự "a" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup Thêm việc, gõ ba dấu cách, Enter | Popup vẫn mở; không có việc nào được tạo |
| 2 | Xoá ô, dán chuỗi 201 ký tự | Ô tiêu đề chỉ giữ 200 ký tự đầu |
| 3 | Enter | Việc được tạo với tiêu đề 200 ký tự |
| 4 | Mở chi tiết việc đó, xoá hết tiêu đề, bấm ra ngoài ô | Tiêu đề trở lại như trước; nhật ký không có dòng đổi tiêu đề |

#### TC-VIEC-05 · Enter, Ctrl+Enter và Esc trong popup Thêm việc

| | |
|---|---|
| Truy về | FR-VIEC-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, bấm thêm việc ở cột T5 10/12, gõ "Mua quà", chọn Ưu tiên Cao, Kế hoạch 1g, Ctrl+Enter | Việc "Mua quà" xếp 10/12, Cao, 1g được tạo. Popup vẫn mở, ô tiêu đề trống; chip Ngày vẫn 10/12; Ưu tiên về Trung bình; Kế hoạch về 30p |
| 2 | Esc | Popup đóng ngay, không hỏi |
| 3 | Mở lại popup, đổi chip Ưu tiên sang Gấp mà không gõ tiêu đề, Esc | App hỏi có bỏ việc đang viết không |
| 4 | Chọn bỏ | Popup đóng; không có việc mới |

## 2. Thêm việc nhanh

Thêm việc khi app đang ẩn, bằng phím tắt toàn cục hoặc menu khay.

#### TC-VIEC-06 · Thêm việc bằng phím tắt toàn cục và menu khay

| | |
|---|---|
| Truy về | FR-VIEC-07 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. App ở khay, cửa sổ chính đang đóng. Đang làm việc trong một app khác |
| Ghi chú | Phím tắt toàn cục và menu khay cần Windows thật. Bổ sung cho TC-XN-14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh hiện popup Thêm việc, chip Ngày là "Lưu trữ · Nháp". Cửa sổ chính không mở |
| 2 | Gõ "Gửi hợp đồng", Enter | Cửa sổ đóng. Không có toast. Cửa sổ chính vẫn ẩn |
| 3 | Bấm chuột phải icon khay, chọn mục Thêm việc nhanh, gõ "Mua mực in", Enter | Giống bước 1–2 |
| 4 | Mở app, mở màn Lưu trữ | Có cả hai việc trong ngăn Nháp, Ưu tiên Trung bình. Nhật ký của mỗi việc ghi nguồn Thêm việc nhanh |
| 5 | Thu nhỏ cửa sổ app, bấm Ctrl+Alt+N, Esc | Cửa sổ Thêm việc nhanh hiện rồi đóng; cửa sổ app vẫn thu nhỏ; không có việc mới |

#### TC-VIEC-07 · Đổi phím tắt thêm việc nhanh

| | |
|---|---|
| Truy về | FR-VIEC-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. App đang mở |
| Ghi chú | Ô phím, phím bị app khác chiếm, trùng phím bấm giờ: TC-WIN-20 đến TC-WIN-23 ở [`windows.md`](windows.md). Cửa sổ Thêm việc nhanh như một cửa sổ Windows (vị trí, focus, bấm ra ngoài): TC-WIN-14 đến TC-WIN-18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Cài đặt › Windows, đổi phím thêm việc nhanh sang Ctrl+Alt+J | Cài đặt hiện Ctrl+Alt+J |
| 2 | Ẩn app xuống khay, bấm Ctrl+Alt+N | Không có gì xảy ra |
| 3 | Bấm Ctrl+Alt+J | Cửa sổ Thêm việc nhanh hiện |
| 4 | Esc. Thoát hẳn app từ khay, bấm Ctrl+Alt+J | Không có gì xảy ra |

## 3. Thuộc tính

Priority, Kế hoạch, hạn chót và ngày dự định.

#### TC-VIEC-08 · Mọi nguồn tạo đều có Priority Trung bình

| | |
|---|---|
| Truy về | FR-VIEC-08 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A "Chuẩn bị slide" xếp 08/12, Ưu tiên Cao. Agent giả đã kết nối, kịch bản tạo một việc qua MCP local |
| Ghi chú | Việc tạo bằng Thêm việc nhanh: TC-VIEC-06 bước 4 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo việc B bằng popup Thêm việc, không đổi chip Ưu tiên | B có mức Trung bình |
| 2 | Chạy kịch bản agent giả | Việc C do agent tạo có mức Trung bình |
| 3 | Mở dropdown Ưu tiên của B | Có đúng bốn mức Gấp, Cao, Trung bình, Thấp; không có lựa chọn bỏ mức |
| 4 | Nhân bản A | Bản sao có mức Cao, như bản gốc |

#### TC-VIEC-09 · Chọn Kế hoạch, không bỏ trống được

| | |
|---|---|
| Truy về | FR-VIEC-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12, Kế hoạch 30p (mặc định) |
| Ghi chú | Kế hoạch luôn có, bỏ lựa chọn "trống" (#15). Kế hoạch số lẻ: TC-VIEC-74 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, bấm Kế hoạch | Dropdown có đúng 16 mức từ 5p tới 8g; không có lựa chọn bỏ chọn; không có ô nhập tay |
| 2 | Chọn 1g30 | Kế hoạch hiện "1g30"; dòng việc A hiện "1g30" |
| 3 | Chọn 45p | Kế hoạch hiện "45p" |

#### TC-VIEC-10 · Hạn chót chỉ có ngày quá hạn lúc 00:00 hôm sau

| | |
|---|---|
| Truy về | FR-VIEC-10 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T6 11/12/2026 23:00 |
| Dữ liệu | Việc A xếp T5 10/12, hạn chót T6 11/12 không có giờ, chưa xong |
| Ghi chú | T7 không nằm trong lịch làm việc nhưng vẫn được tính: quá hạn không chờ tới T2 14/12. Ranh giới là 00:00, không còn mốc đầu ngày (#16, [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem A | A chưa quá hạn |
| 2 | Đồng hồ tới T6 11/12/2026 23:59 | A chưa quá hạn |
| 3 | Đồng hồ tới T7 12/12/2026 00:00 | A quá hạn |

#### TC-VIEC-11 · Hạn chót chỉ có ngày khi đổi timezone

| | |
|---|---|
| Truy về | FR-VIEC-10, FR-CD-29, FR-CD-30 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T5 10/12/2026 10:00 Hà Nội |
| Dữ liệu | Việc A hạn chót T6 11/12 không có giờ. Việc B hạn chót T6 11/12 17:00 Hà Nội. Cả hai chưa xong |
| Ghi chú | Hạn chót chỉ có ngày quá hạn lúc 00:00 ngày lịch hôm sau theo timezone hiện tại (#16, ADR-0017; bỏ phần đổi mốc đầu ngày). Đổi timezone theo [ADR-0031](../../adr/0031-doi-timezone-hom-nay-khong-di-lui.md) (#74): giờ hiện theo timezone mới ngay, ngày kết thúc lúc 00:00 theo timezone mới, hôm nay không đi lùi. Sửa ở #79: thay "có hiệu lực từ ngày làm việc kế tiếp" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone sang `Asia/Tokyo` (lúc đó 12:00 T5 10/12 Tokyo) | A vẫn hạn 11/12, không có giờ. B hiện 11/12 19:00 ngay. Hôm nay vẫn là 10/12 |
| 2 | Đồng hồ tới T6 11/12 23:59 Tokyo (21:59 Hà Nội) | A chưa quá hạn |
| 3 | Đồng hồ tới T7 12/12 00:00 Tokyo (T6 11/12 22:00 Hà Nội) | A quá hạn |

#### TC-VIEC-12 · Hạn chót đã qua, hạn chót trước ngày dự định, ngày dự định đã qua

| | |
|---|---|
| Truy về | FR-VIEC-10, FR-VIEC-11, FR-VIEC-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp T5 10/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, đặt hạn chót T4 09/12, không giờ | Lưu được; popup hiện cảnh báo nhẹ hạn chót trước ngày dự định |
| 2 | Đặt hạn chót T2 07/12 17:00 | Lưu được; A quá hạn ngay; dòng việc A hiện tag Quá hạn, không gạch đỏ (#15) |
| 3 | Mở ô chọn ngày dự định | Các ngày trước 08/12 không chọn được; có lựa chọn Lưu trữ kèm sáu ngăn |
| 4 | Chọn Drift | A ở Drift, ngày dự định trống |

## 4. Chi tiết việc

Xem và sửa một việc trong popup Chi tiết việc.

#### TC-VIEC-13 · Sửa từng trường và tự lưu

| | |
|---|---|
| Truy về | FR-VIEC-13, FR-VIEC-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M; việc A "Viết đề xuất" xếp 08/12, gắn M, không có subtask, không lặp |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm A ở màn Hôm nay | Popup Chi tiết việc. Header: channel, ưu tiên, ngày dự định 08/12 không kèm giờ (A chưa có timebox đã đặt; giờ tạm chỉ hiện trên lịch, FR-BL-29), hạn chót, nút + Bước, menu ⋯, nút đóng. Body: dòng mục tiêu M, ô xong, tiêu đề, nút Bắt đầu, Kế hoạch, Thực tế `--:--`, ghi chú, dòng lịch sử "Tạo việc". Không có khối subtask, không có dòng lặp, không có nút Lưu |
| 2 | Sửa tiêu đề thành "Viết đề xuất v2", bấm sang ô ghi chú | Dòng việc A ở màn Hôm nay đổi tiêu đề |
| 3 | Gõ ghi chú "Gửi trước thứ Sáu", chờ 1 giây, đóng popup, mở lại | Ghi chú còn nguyên |
| 4 | Đổi Ưu tiên sang Gấp, đóng popup ngay, mở lại | Ưu tiên là Gấp |
| 5 | Mở A từ tab Tìm kiếm | Cùng popup, cùng bố cục như bước 1 |

#### TC-VIEC-14 · Ghi chú dài và link

| | |
|---|---|
| Truy về | FR-VIEC-15 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12 |
| Ghi chú | Bước 2 kiểm app gọi mở trình duyệt mặc định với đúng địa chỉ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, dán ghi chú 30 dòng | Ô ghi chú cao theo nội dung; không có thanh định dạng chữ |
| 2 | Thay bằng "Xem https://example.com", bấm vào link | Trình duyệt mặc định mở `https://example.com`; ghi chú không đổi |
| 3 | Thay bằng chuỗi 10.001 ký tự | Ô ghi chú giữ 10.000 ký tự đầu |

#### TC-VIEC-15 · Menu ⋯, dòng mục tiêu và nút Bắt đầu

| | |
|---|---|
| Truy về | FR-VIEC-16 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M; việc A xếp 08/12, không có mục tiêu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, mở menu ⋯ | Có Lặp lại…, Đặt mục tiêu, Nhân bản, Chuyển vào thùng rác |
| 2 | Chọn Đặt mục tiêu, chọn M | Dòng mục tiêu M hiện ở đầu body. Menu ⋯ giờ có Đổi mục tiêu và Bỏ mục tiêu thay cho Đặt mục tiêu |
| 3 | Bấm dòng mục tiêu M | Popup chi tiết mục tiêu M thay chỗ popup A, không chồng lên trên. Bấm Alt+← (hoặc nút lùi của chuột) thì về popup A; bấm Alt+← lần nữa thì popup đóng ([ADR-0005](../../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md)) |
| 4 | Bấm Bắt đầu | Màn Tập trung mở với A |

#### TC-VIEC-16 · Việc trong thùng rác mở chỉ đọc

| | |
|---|---|
| Truy về | FR-VIEC-17 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12, đã xoá lúc T2 07/12 10:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Thùng rác, bấm A | Popup Chi tiết việc của A; không trường nào sửa được; không có menu ⋯; có nút Khôi phục |
| 2 | Bấm Khôi phục | A về Đã xếp ở 08/12; A không còn ở Thùng rác |

## 5. Vòng đời

Hoàn thành, đổi ngày, cho vào Drift và timer theo #7.

#### TC-VIEC-17 · Xong sớm, xong việc dở, bỏ xong

| | |
|---|---|
| Truy về | FR-VIEC-18 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp T5 10/12; việc B xếp T2 07/12, chưa xong |
| Ghi chú | Xong một việc trong Drift: ví dụ ở `khuon.md` mục 13 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, xong A | A Hoàn thành, ngày dự định 08/12 |
| 2 | Ở màn Hôm nay, xong B (đang hiện ké trong danh sách hôm nay) | B Hoàn thành, ngày dự định 08/12; B nằm ở nhóm đã xong của hôm nay |
| 3 | Bỏ xong A | A Đã xếp ở 08/12, không về 10/12 |
| 4 | Đồng hồ tới T4 09/12 09:00. Mở chi tiết B, bỏ xong | B Đã xếp ở 08/12, là việc dở, hiện ké trong danh sách hôm nay 09/12 |

#### TC-VIEC-18 · Việc đã xong: chip và phím không đổi ngày, kéo thì đổi được

| | |
|---|---|
| Truy về | FR-VIEC-19, FR-BL-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A Hoàn thành ở 08/12 lúc 08:30; việc B, C xếp T5 10/12, chưa xong, theo thứ tự đó |
| Ghi chú | Kéo việc đã xong sang ngày khác theo FR-BL-13 (#16, ADR-0019, thay "kéo sang ngày khác không có tác dụng") |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, bấm chip ngày dự định | Ô chọn ngày không mở |
| 2 | Đổi Ưu tiên sang Thấp, sửa ghi chú | Cả hai được lưu |
| 3 | Đóng popup. Ở Bảng, chọn A, bấm T, rồi bấm D | A không đổi ngày, không vào Drift |
| 4 | Kéo A sang cột T2 07/12 | A vẫn Hoàn thành, ngày dự định 07/12, thời điểm hoàn thành 07/12 23:59; nằm trong nhóm đã xong của cột 07/12. Có toast Hoàn tác |
| 5 | Kéo A sang cột T5 10/12, thả giữa B và C | A thành chưa xong (Đã xếp) ở 10/12, nằm giữa B và C. Có toast Hoàn tác |
| 6 | Bấm Hoàn tác trên toast | A về Hoàn thành ở 07/12, như sau bước 4 |

#### TC-VIEC-19 · Đổi ngày và cho vào Drift gỡ timebox chưa diễn ra

| | |
|---|---|
| Truy về | FR-VIEC-20 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 10:00 |
| Dữ liệu | Việc A xếp 08/12, timebox đã đặt 08/12 08:00–08:30 và 08/12 15:00–16:00. Việc B xếp 08/12, chưa có timebox đã đặt |
| Ghi chú | Sự kiện trên Google tương ứng: TC-VIEC-52. Timebox tạm không phải dữ liệu nên không có gì để gỡ (#16, [ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dời A sang T4 09/12 | Timebox 15:00–16:00 bị gỡ. Timebox 08:00–08:30 (đã qua) còn |
| 2 | Thêm timebox 09/12 10:00–11:00 cho A, rồi cho A vào Drift | Timebox 09/12 bị gỡ; ngày dự định trống; timebox 08:00–08:30 vẫn còn |
| 3 | Dời B sang T4 09/12. Kiểm dữ liệu | B không có bản ghi timebox nào, trước và sau khi dời; nhật ký của B không có dòng timebox |

#### TC-VIEC-20 · Timer dừng khi việc rời hôm nay

| | |
|---|---|
| Truy về | FR-VIEC-21 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A, B, C, D xếp 08/12 |
| Ghi chú | Timer dừng khi xoá việc: TC-VIEC-51; khi bỏ lần này: TC-VIEC-44 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bật timer cho A. Đồng hồ tới 09:20. Dời A sang T4 09/12 | Timer dừng; A có bản ghi thời gian 09:00–09:20 thuộc 08/12 |
| 2 | Bật timer cho B. Đồng hồ tới 09:40. Cho B vào Drift | Timer dừng; B có bản ghi 09:20–09:40 |
| 3 | Bật timer cho C. Đồng hồ tới 10:00. Ở màn Tập trung, chọn D để làm | Timer của C dừng với bản ghi 09:40–10:00; timer của D chạy từ 10:00 |
| 4 | Đồng hồ tới 10:10. Xong D | Timer dừng; D có bản ghi 10:00–10:10 |

#### TC-VIEC-21 · Timer chạy tiếp khi việc dở được xếp vào hôm nay

| | |
|---|---|
| Truy về | FR-VIEC-21, FR-HN-15 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc E xếp T2 07/12, chưa xong (hiện ké đầu danh sách hôm nay) |
| Ghi chú | Bấm ▶ trên một việc hiện ké thì việc được xếp ngầm vào hôm nay, không có toast ([ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md), FR-HN-15) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm ▶ trên dòng E | Timer của E chạy từ 09:00; màn Tập trung mở với E. E được xếp vào hôm nay: ngày dự định 08/12. Chưa có bản ghi thời gian |
| 2 | Đồng hồ tới 09:15. Esc | Về màn Hôm nay; timer vẫn chạy; chưa có bản ghi thời gian |
| 3 | Đổi Ưu tiên của E sang Cao | Timer vẫn chạy |

## 6. Subtask

#### TC-VIEC-22 · Thêm, sửa, sắp xếp và đếm subtask

| | |
|---|---|
| Truy về | FR-VIEC-22 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12, chưa có subtask |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A | Không có khối subtask |
| 2 | Bấm + Bước, gõ "Gom số liệu", Enter, gõ "Vẽ biểu đồ", Enter, gõ "Viết kết luận" | Ba subtask theo đúng thứ tự đó; mỗi Enter thêm một dòng mới ngay dưới |
| 3 | Kéo "Viết kết luận" lên đầu, đóng và mở lại popup | Thứ tự mới được giữ |
| 4 | Đánh dấu xong "Gom số liệu" | Dòng việc A hiện "1/3" |
| 5 | Sửa "Vẽ biểu đồ" thành "Vẽ hai biểu đồ", bấm ra ngoài | Tiêu đề mới được lưu |

#### TC-VIEC-23 · Giới hạn của subtask

| | |
|---|---|
| Truy về | FR-VIEC-22 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG, thêm: việc A có 100 subtask; việc B chưa có subtask |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm subtask thứ 101 vào A | Bị từ chối; A vẫn có 100 subtask |
| 2 | Thêm vào B một subtask tiêu đề rỗng, rồi một subtask tiêu đề 201 ký tự | Cả hai bị từ chối; B vẫn chưa có subtask |

#### TC-VIEC-24 · Việc và subtask không kéo nhau

| | |
|---|---|
| Truy về | FR-VIEC-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12 với hai subtask chưa xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xong cả hai subtask | A vẫn chưa xong; dòng việc hiện "2/2" |
| 2 | Bỏ xong một subtask, rồi xong A | A Hoàn thành; subtask vẫn "1/2" |
| 3 | Bỏ xong A | Subtask vẫn "1/2" |

#### TC-VIEC-25 · Xoá subtask rồi hoàn tác

| | |
|---|---|
| Truy về | FR-VIEC-24 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12 với subtask "S1", "S2"; S2 có một bản ghi thời gian 20 phút, A không có bản ghi nào khác |
| Ghi chú | Bản ghi của subtask bị xoá thành bản ghi ở mức việc ([ADR-0021](../../adr/0021-subtask-co-ke-hoach-va-timer.md), #17) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, xoá S2 | Không có hỏi xác nhận; S2 biến mất; Thùng rác không có S2. Thực tế của A vẫn "20p" |
| 2 | Bấm ra ngoài ô nhập, Ctrl+Z | S2 trở lại, đứng sau S1; Thực tế của S2 là "20p" |
| 3 | Xoá S2 lần nữa; kiểm dữ liệu | S2 có `deleted_at`, chưa bị xoá hẳn. Bản ghi 20 phút không còn gắn subtask, vẫn thuộc A |

## 7. Thời gian thực tế nhập tay

Dropdown Thực tế: chọn một mức là đặt Thực tế thành mức đó bằng một bản ghi nhập tay phần chênh; không có Clear (#17, thay quy tắc của #12). Popup Thời gian thực tế và các trường hợp còn lại: [`tap-trung.md`](tap-trung.md).

#### TC-VIEC-26 · Đặt Thực tế bằng một mức khi chưa có bản ghi

| | |
|---|---|
| Truy về | FR-VIEC-25, FR-VIEC-26 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12, Kế hoạch 1g, chưa có bản ghi thời gian. Đồng hồ: T3 08/12/2026 17:00 |
| Ghi chú | Số tổng kết lấy Kế hoạch khi việc đã xong mà chưa có bản ghi, tính 0 khi chưa xong (#14): kiểm ở TC-MT-30. Clear bị bỏ ở #17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A | Thực tế hiện `--:--`, không kèm chú thích |
| 2 | Bấm Thực tế | Dropdown có các mức 5p–8g và "Sửa bản ghi…"; không có Clear; không có dòng bản ghi nào |
| 3 | Chọn 45p | Thực tế "45p"; A có đúng một bản ghi nhập tay 16:15–17:00 ngày 08/12 |
| 4 | Bấm Thực tế | Các mức 5p–45p mờ; dưới các mức là bản ghi 16:15–17:00 |
| 5 | Chọn 1g30 | Thực tế "1g30"; A có thêm một bản ghi nhập tay 45 phút, kết thúc 16:15 (lùi về trước để không chồng bản ghi 16:15–17:00); bản ghi cũ giữ nguyên |

#### TC-VIEC-27 · Đặt mức khi đã có bản ghi timer

| | |
|---|---|
| Truy về | FR-VIEC-26 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12, có một bản ghi timer 09:00–09:20. Đồng hồ: T3 08/12/2026 17:00 |
| Ghi chú | Muốn giảm Thực tế thì sửa hay xoá bản ghi trong popup Thời gian thực tế (TC-TT-22) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, bấm Thực tế | Các mức 5p, 10p, 15p, 20p mờ; 30p trở lên chọn được |
| 2 | Chọn 45p | Thực tế "45p"; bản ghi timer giữ nguyên; có thêm một bản ghi nhập tay 16:35–17:00 |
| 3 | Bấm Thực tế | Các mức tới 45p mờ; không có mức nào nhỏ hơn để chọn, không có Clear |

#### TC-VIEC-28 · Ngày của bản ghi nhập tay

| | |
|---|---|
| Truy về | FR-VIEC-27 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 17:00 |
| Dữ liệu | Việc A xếp T2 07/12 chưa xong. Việc B xếp T5 10/12. Việc C trong Drift. Chưa việc nào có bản ghi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đặt Thực tế của A thành 30p | Bản ghi 23:29–23:59 ngày 07/12 |
| 2 | Đặt Thực tế của B thành 30p | Bản ghi 16:30–17:00 ngày 08/12, không phải 10/12 |
| 3 | Đặt Thực tế của C thành 30p | Bị từ chối: việc ở Drift không có ô Thực tế; C không có bản ghi |

## 8. Bật lặp và sinh lần

#### TC-VIEC-29 · Bật lặp mỗi tuần

| | |
|---|---|
| Truy về | FR-VIEC-28, FR-VIEC-29, FR-VIEC-30, FR-VIEC-31, FR-VIEC-32, FR-VIEC-34 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M |
| Dữ liệu | Việc A "Họp nhóm" xếp T4 09/12, channel Công việc, mục tiêu M, Kế hoạch 1g, Ưu tiên Cao, hạn chót 09/12 12:00, ghi chú "Phòng 3", subtask "Chuẩn bị agenda" đã xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, chọn ⋯ › Lặp lại… | Phần cài đặt lặp mở ngay trong popup. Loại là Mỗi ngày, mỗi 1 ngày; ô Vào lúc trống |
| 2 | Chọn loại Mỗi tuần | Dropdown thứ chọn sẵn Thứ Tư (theo 09/12); mỗi 1 tuần |
| 3 | Chọn thêm Thứ Hai, Lưu | A thành lần đầu, ngày gốc 09/12. Có thêm đúng ba lần: T2 14/12, T4 16/12, T2 21/12. Không có lần nào khác tới hết 22/12 |
| 4 | Mở lần 14/12 | Tiêu đề, ghi chú, channel, mục tiêu, Kế hoạch 1g, Ưu tiên Cao giống A; subtask "Chuẩn bị agenda" chưa xong; không có hạn chót; dòng quy tắc "Mỗi tuần T2, T4" |
| 5 | Xem Bảng tuần 14–20/12 | Hai lần, mỗi lần có biểu tượng lặp |

#### TC-VIEC-30 · Bật lặp trên việc không khớp quy tắc, việc dở, việc trong Drift, việc đã xong

| | |
|---|---|
| Truy về | FR-VIEC-29 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp T3 08/12. Việc B xếp T5 03/12, chưa xong. Việc C trong Drift. Việc D Hoàn thành ở 08/12 |
| Ghi chú | Bước 2: theo #7, lần chưa xong thành lần bỏ lỡ khi lần kế tiếp tới ngày gốc |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bật lặp cho A: Mỗi tuần vào Thứ Hai | A giữ 08/12, là lần đầu với ngày gốc 08/12. Lần kế tiếp là T2 14/12 |
| 2 | Bật lặp cho B: Mỗi ngày | B giữ 03/12. Có lần từ 08/12 tới 22/12; không có lần nào cho 04–07/12. Vì đã có lần 08/12, B thành lần bỏ lỡ và không còn hiện ké trong danh sách hôm nay |
| 3 | Bật lặp cho C | App hỏi ngày bắt đầu, mặc định 08/12. Chọn T5 10/12: C xếp 10/12, ngày gốc 10/12 |
| 4 | Mở menu ⋯ của D | Lặp lại… bị mờ, kèm gợi ý bỏ xong để bật lặp |

#### TC-VIEC-31 · Ngày gốc cuối tháng và 29/2

| | |
|---|---|
| Truy về | FR-VIEC-31 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Logic tính ngày gốc, không cần dữ liệu mẫu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Quy tắc Mỗi tháng vào ngày 31, lần đầu 31/12/2026. Tính bốn ngày gốc kế tiếp | 31/01/2027, 28/02/2027, 31/03/2027, 30/04/2027 |
| 2 | Quy tắc Mỗi tháng vào ngày 30, lần đầu 30/01/2027. Tính hai ngày gốc kế tiếp | 28/02/2027, 30/03/2027 |
| 3 | Quy tắc Mỗi năm ngày 29/02, lần đầu 29/02/2028. Tính bốn ngày gốc kế tiếp | 28/02/2029, 28/02/2030, 28/02/2031, 29/02/2032 |

#### TC-VIEC-32 · Thứ n trong tháng và lặp cách quãng

| | |
|---|---|
| Truy về | FR-VIEC-31 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Logic tính ngày gốc, không cần dữ liệu mẫu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mỗi tháng vào Thứ Hai đầu tiên, lần đầu 04/01/2027. Tính ba ngày gốc kế tiếp | 01/02/2027, 01/03/2027, 05/04/2027 |
| 2 | Mỗi tháng vào Thứ Sáu cuối cùng, lần đầu 25/12/2026. Tính ba ngày gốc kế tiếp | 29/01/2027, 26/02/2027, 26/03/2027 |
| 3 | Mỗi 2 tuần vào Thứ Ba, lần đầu 08/12/2026. Tính hai ngày gốc kế tiếp | 22/12/2026, 05/01/2027 |
| 4 | Mỗi 3 ngày, lần đầu 08/12/2026. Tính ba ngày gốc kế tiếp | 11/12, 14/12, 17/12/2026 |

#### TC-VIEC-33 · Sinh lần trong cửa sổ 14 ngày, chạy lại không sinh trùng

| | |
|---|---|
| Truy về | FR-VIEC-32 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S Mỗi ngày, bật lúc T3 08/12 09:00 trên việc xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem các lần của S | Đúng một lần cho mỗi ngày gốc 08/12–22/12 (15 lần); không có lần 23/12 |
| 2 | Đồng hồ tới T4 09/12 00:00 | Thêm đúng lần 23/12 |
| 3 | Chạy lại bước sinh lần ba lần; thoát hẳn rồi mở lại app | Vẫn đúng một lần cho mỗi ngày gốc 08/12–23/12 |

#### TC-VIEC-34 · Không sinh bù ngày đã qua

| | |
|---|---|
| Truy về | FR-VIEC-32 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG. Thoát hẳn app sau khi tạo dữ liệu |
| Dữ liệu | Series S Mỗi ngày, bật lúc T3 08/12 09:00 (các lần 08/12–22/12 đã sinh). Lần 10/12 đã xoá, nên 10/12 là ngày ngoại lệ |
| Ghi chú | Cùng quy tắc với TC-XN-08 bước 4 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T2 28/12/2026 09:00. Mở app | Không có lần nào cho 23/12–27/12. Có lần cho 28/12 tới 11/01/2027 |
| 2 | Xem 10/12 | Không có lần nào |
| 3 | Xem các lần chưa xong 09/12–22/12 | Vẫn ở ngày gốc của chúng, là lần bỏ lỡ, không hiện trong danh sách hôm nay |

#### TC-VIEC-35 · Lần dự kiến hiện như lần đã sinh, được sinh khi bị thao tác

| | |
|---|---|
| Truy về | FR-VIEC-33, FR-VIEC-35 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S "Họp tuần" Mỗi tuần vào Thứ Tư, lần đầu T4 09/12, Kế hoạch 1g, không có Vào lúc. Series R "Tập thể dục" Mỗi tuần vào Thứ Năm, lần đầu T5 10/12, Vào lúc 08:00, Kế hoạch 30p |
| Ghi chú | Lần dự kiến hiện giống hệt lần đã sinh (#16, FR-BL-38; thay "mờ, không bấm được, không tính vào tổng"). Cửa sổ sinh lần tới hết 22/12, nên S có lần dự kiến từ 23/12, R từ 24/12. Kéo và ▶ trên lần dự kiến: test của `bang-va-lich.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Lịch kiểu Tháng, xem tháng 12/2026 | Lần 23/12 và 30/12 của S hiện cùng kiểu với lần 09/12 và 16/12: không mờ, cùng dạng dòng `● \| giờ \| tiêu đề`. Lần 24/12 và 31/12 của R có giờ 08:00 như lần 10/12, 17/12 |
| 2 | Đổi sang kiểu xem Tuần, xem tuần 21–27/12 | Lần 23/12 của S có khối timebox tạm (nền chấm chấm) như việc thường. Lần 24/12 của R là block nền đặc 08:00–08:30, như timebox đã đặt |
| 3 | Ở Bảng, chọn ngày 23/12 làm cột đầu | Cột 23/12 có lần của S như việc thường, có ▶ khi hover; tổng Kế hoạch của cột là 1g; thanh tiến độ hiện |
| 4 | Kiểm dữ liệu | Không có bản ghi việc nào cho ngày gốc 23/12, 30/12 của S hay 24/12, 31/12 của R; không có timebox nào lúc 24/12 08:00 |
| 5 | Bấm lần 23/12 của S trên Bảng, xem Chi tiết việc, rồi Esc | Popup Chi tiết việc mở như việc thường. Mở là thao tác, nên app sinh lần 23/12 thành việc thật: thuộc S, ngày gốc 23/12, xếp 23/12 (FR-BL-38, ghi chú [ADR-0010](../../adr/0010-series-sinh-truoc-14-ngay-khong-bu-khong-ket-thuc.md)). Lần 30/12 vẫn không có bản ghi |
| 6 | Mở lại Chi tiết việc lần 23/12, đổi Ưu tiên sang Cao | Lần 23/12 (đã sinh ở bước 5) có Ưu tiên Cao; không sinh thêm lần nào cho ngày gốc 23/12. Lần 30/12 vẫn không có bản ghi |
| 7 | Cuộn Bảng tới cột 30/12, bấm ô xong của lần 30/12 | App sinh lần 30/12 rồi xong nó: Hoàn thành, ngày dự định 08/12, ngày gốc 30/12 (xong sớm, FR-VIEC-46) |

## 9. Lập lịch cứng

#### TC-VIEC-36 · "Vào lúc" tạo timebox cho mỗi lần

| | |
|---|---|
| Truy về | FR-VIEC-35 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 05:00 |
| Dữ liệu | Việc A "Tập thể dục" xếp 08/12, Kế hoạch 30p. Việc B "Đọc sách" xếp 08/12, Kế hoạch 15p |
| Ghi chú | Timebox trùng giờ bận của Google: TC-GC-13 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bật lặp cho A: Mỗi ngày, Vào lúc 06:30, Lưu | A có timebox đã đặt 08/12 06:30–07:00. Mỗi lần 09/12–22/12 có timebox đã đặt 06:30–07:00 ở ngày gốc |
| 2 | Bật lặp cho B: Mỗi ngày, Vào lúc 04:30, Lưu | B không có timebox đã đặt (04:30 hôm nay đã qua). Lần 09/12 có timebox đã đặt 04:30–04:45 (Kế hoạch của mẫu) |
| 3 | Xem Lịch ngày 09/12 | Có block nền đặc "Tập thể dục" 06:30–07:00 và "Đọc sách" 04:30–04:45 |

#### TC-VIEC-37 · Đổi, bỏ "Vào lúc" và đổi timezone

| | |
|---|---|
| Truy về | FR-VIEC-35, FR-VIEC-36 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S Mỗi ngày, Vào lúc 06:30, lần đầu 08/12. Lần có ngày gốc 10/12 đã được dời sang 11/12 nên không còn timebox |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trên lần 09/12, ⋯ › Đổi quy tắc lặp, đổi Vào lúc sang 07:00, Lưu | Lần 08/12 giữ 06:30. Các lần ngày gốc 09/12 và 11/12–22/12 có timebox 07:00–07:30. Lần ngày gốc 10/12 (đang ở 11/12) không có timebox |
| 2 | Đổi quy tắc lần nữa, bỏ trống Vào lúc, Lưu | Timebox của mọi lần ngày gốc từ 09/12 bị gỡ. Lần 08/12 giữ 06:30 |
| 3 | Đổi quy tắc, đặt Vào lúc 07:00, Lưu. Đổi timezone sang `Asia/Tokyo`. Đồng hồ tới T4 09/12 08:00 Tokyo | Timebox của các lần đã sinh (ngày gốc 09/12 và 11/12–22/12) vẫn 07:00 Hà Nội, hiện 09:00 Tokyo. Lần mới ngày gốc 23/12 có timebox 07:00 Tokyo |

## 10. Sửa series

Sửa một lần không đụng series; thao tác series chỉ đổi các lần chưa xong có ngày gốc từ ngày mai.

#### TC-VIEC-38 · Sửa một lần không đổi series

| | |
|---|---|
| Truy về | FR-VIEC-37 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S "Đi bộ" Mỗi ngày, Kế hoạch 30p, lần đầu 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở lần 10/12, đổi tiêu đề thành "Đi bộ công viên", Kế hoạch 1g | App không hỏi phạm vi. Chỉ lần 10/12 đổi; lần đó được đánh dấu đã sửa riêng |
| 2 | Mở lần 11/12 | Vẫn "Đi bộ", 30p |
| 3 | Đồng hồ tới T4 09/12 00:00, mở lần mới 23/12 | "Đi bộ", 30p: mẫu không đổi |

#### TC-VIEC-39 · Cập nhật mọi lần chưa xong theo việc này

| | |
|---|---|
| Truy về | FR-VIEC-38, FR-VIEC-39 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S "Đi bộ" Mỗi ngày, 30p, Trung bình, lần đầu 08/12. Lần 09/12 đã xong. Lần 10/12 đã sửa riêng tiêu đề thành "Đi bộ xa" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở lần 08/12, mở menu ⋯ | Có đúng ba mục series: Đổi quy tắc lặp, Cập nhật mọi lần chưa xong theo việc này, Dừng lặp; cùng Đặt mục tiêu, Nhân bản, Chuyển vào thùng rác |
| 2 | Sửa lần 08/12 thành 45p, Cao. Chọn Cập nhật mọi lần chưa xong theo việc này | Có toast Hoàn tác. Lần 10/12 (dù đã sửa riêng) và các lần 11/12–22/12 thành "Đi bộ", 45p, Cao. Lần 09/12 (đã xong) không đổi |
| 3 | Bấm Hoàn tác trên toast | Các lần về như trước bước 2; lần 10/12 lại là "Đi bộ xa" |
| 4 | Chọn lại Cập nhật mọi lần chưa xong theo việc này. Đồng hồ tới T4 09/12 00:00 | Lần mới 23/12 là 45p, Cao: mẫu đã được cập nhật |

#### TC-VIEC-40 · Đổi quy tắc lặp không sinh lần trùng

| | |
|---|---|
| Truy về | FR-VIEC-40 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S Mỗi ngày, lần đầu T3 08/12. Lần 09/12 (T4) chưa ai đụng. Lần 10/12 (T5) và 11/12 (T6) đã sửa riêng. Lần 12/12 (T7) đã dời sang 14/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi quy tắc S sang Mỗi tuần vào T4 và T5 | Lần 08/12 không đổi. Lần 09/12 và 10/12 (khớp) giữ trong S. Lần 11/12 và lần ngày gốc 12/12 (không khớp) tách thành việc thường; 11/12 và 12/12 thành ngày ngoại lệ; nhật ký của chúng ghi "Tách khỏi việc lặp". Các lần chưa ai đụng không khớp (13–15/12, 18–22/12) bị bỏ, có `deleted_at`, không ở thùng rác. Có lần mới cho 16/12 và 17/12. Mỗi ngày gốc có nhiều nhất một lần chưa bị xoá |
| 2 | Đổi quy tắc S lần nữa sang Mỗi ngày | Không có lần nào cho 11/12 và 12/12. Mỗi ngày gốc khác từ 09/12 tới 22/12 có đúng một lần chưa bị xoá |

#### TC-VIEC-41 · Đổi lịch làm việc (bỏ)

Bỏ ở #79: bản 1.0 không đổi được lịch làm việc, ngày làm việc cố định Thứ Hai–Thứ Sáu (#74, FR-VIEC-41 bỏ).

#### TC-VIEC-42 · Dừng lặp

| | |
|---|---|
| Truy về | FR-VIEC-42 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S Mỗi ngày, lần đầu T2 07/12 (đã xong). Lần 10/12 đã sửa riêng |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở lần 08/12, chọn ⋯ › Dừng lặp | Có toast Hoàn tác. Lần 07/12 và 08/12 giữ nguyên trong S. Lần 10/12 thành việc thường, vẫn xếp 10/12. Lần 09/12, 11/12–22/12 bị bỏ, không ở thùng rác |
| 2 | Mở lại lần 08/12 | Dòng lặp ghi "Đã dừng lặp". Menu ⋯ có Lặp lại…, không còn ba mục series |
| 3 | Đồng hồ tới T4 09/12 00:00 | S không sinh lần mới |

#### TC-VIEC-43 · Bật lặp trên một lần của series đã dừng

| | |
|---|---|
| Truy về | FR-VIEC-42 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Như TC-VIEC-42 sau bước 1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở lần 08/12, chọn ⋯ › Lặp lại…, chọn Mỗi tuần vào T3, Lưu | Một series mới S2 được tạo với lần 08/12 làm lần đầu. Lần 08/12 không còn thuộc S. S2 có lần 15/12 và 22/12 |
| 2 | Mở lần 07/12 | Vẫn thuộc S, dòng lặp ghi "Đã dừng lặp" |
| 3 | Đồng hồ tới T4 09/12 00:00 | S không sinh lần mới; S2 có thêm lần nếu tới ngày gốc |

## 11. Một lần lặp

#### TC-VIEC-44 · Bỏ lần này

| | |
|---|---|
| Truy về | FR-VIEC-43, FR-VIEC-44 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:10 |
| Dữ liệu | Series S Mỗi ngày, lần đầu là lần 08/12. Timer đang chạy cho lần 08/12 từ 09:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Hover dòng lần 10/12, bấm icon lịch | Ô chọn ngày mở; không có lựa chọn Lưu trữ |
| 2 | Chọn lần 10/12, bấm D | Lần 10/12 vào thùng rác, không vào Drift; 10/12 là ngày ngoại lệ; có toast Hoàn tác |
| 3 | Chọn lần 08/12 (lần đầu), bấm D | Timer dừng, lần 08/12 có bản ghi 09:00–09:10. Lần 08/12 vào thùng rác. Series vẫn lặp: lần 09/12 còn |
| 4 | Đồng hồ tới T4 09/12 00:00 | Không có lần nào được sinh lại cho 08/12 hay 10/12 |

#### TC-VIEC-45 · Lần lặp không vào Drift bằng bất kỳ đường nào

| | |
|---|---|
| Truy về | FR-VIEC-44 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả đã kết nối, kịch bản gọi `update_tasks` chuyển lần 07/12 của S vào Drift (`bin: draft`) |
| Dữ liệu | Series S Mỗi tuần vào T2, lần đầu T2 07/12, chưa xong (là việc dở vì lần 14/12 chưa tới ngày gốc). Việc thường B xếp 07/12, chưa xong |
| Ghi chú | Mã lỗi theo [`mcp-local.md`](../mcp-local.md) mục 6. Giao diện không có thao tác đưa hàng loạt vào Drift (#15 bỏ khu Cần xử lý) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, kéo lần 14/12 vào tab Lưu trữ | Tab không nhận, con trỏ hiện dấu cấm; thả ra không có thay đổi |
| 2 | Chạy kịch bản agent giả | `update_tasks` trả `items_rejected`, mục lần 07/12 có mã `instance_not_in_drift`, `rule` FR-VIEC-44. Lần 07/12 không đổi; nhật ký không có dòng mới |
| 3 | Ở màn Hôm nay, kéo lần 07/12 (đang hiện ké) sang tab Lưu trữ | Tab không nhận; lần 07/12 vẫn xếp 07/12 và vẫn hiện ké trong danh sách hôm nay |
| 4 | Kéo B sang tab Lưu trữ | B vào Drift, ngăn Nháp |

#### TC-VIEC-46 · Dời một lần, kể cả vào ngày đã có lần

| | |
|---|---|
| Truy về | FR-VIEC-45 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S "Đi bộ" Mỗi ngày, lần đầu 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dời lần 10/12 sang 15/12 | App cảnh báo 15/12 đã có "Đi bộ" nhưng vẫn dời. Lần đó xếp 15/12, ngày gốc vẫn 10/12 |
| 2 | Xem 15/12 | Có hai lần: ngày gốc 10/12 và ngày gốc 15/12 |
| 3 | Đồng hồ tới T4 09/12 00:00 | Không có lần thứ hai cho ngày gốc 10/12 |

#### TC-VIEC-47 · Xong sớm một lần ở ngày tương lai

| | |
|---|---|
| Truy về | FR-VIEC-46 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S Mỗi tuần vào T6, lần đầu T6 11/12; đã có lần 18/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xong lần 11/12 | Ngày dự định thành 08/12; ngày gốc vẫn 11/12 |
| 2 | Chạy bước sinh lần, rồi đồng hồ tới T7 12/12 00:00 | Không có lần mới cho ngày gốc 11/12; lần 18/12 vẫn còn |

#### TC-VIEC-48 · Khôi phục một lần lặp sau khi series đổi quy tắc

| | |
|---|---|
| Truy về | FR-VIEC-47 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Series S Mỗi ngày, lần đầu 08/12. Lần 10/12 đã chuyển vào thùng rác (10/12 là ngày ngoại lệ) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi quy tắc S sang Mỗi tuần vào T2 | Lần 10/12 trong thùng rác không đổi |
| 2 | Khôi phục lần 10/12 | Lần về Đã xếp 10/12, vẫn thuộc S, ngày gốc 10/12. 10/12 vẫn là ngày ngoại lệ |
| 3 | Đổi quy tắc S sang Mỗi ngày | Ngày gốc 10/12 chỉ có lần vừa khôi phục; không sinh lần thứ hai |

## 12. Nhân bản

#### TC-VIEC-49 · Nhân bản một việc

| | |
|---|---|
| Truy về | FR-VIEC-48 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M |
| Dữ liệu | Việc A "Soạn hợp đồng" xếp T5 10/12, channel Công việc, mục tiêu M, 1g, Cao, hạn chót 11/12 17:00, ghi chú "Bản 2", subtask S1 đã xong và S2 chưa xong, timebox 10/12 09:00–10:00, bản ghi thời gian 20 phút. Việc B xếp 10/12, đứng ngay sau A |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, chọn ⋯ › Nhân bản | Popup của bản sao không mở; có toast Hoàn tác. Bản sao xếp 10/12, chưa xong, nằm giữa A và B |
| 2 | Mở bản sao | Cùng tiêu đề, channel, mục tiêu M, 1g, Cao, hạn chót, ghi chú. S1 và S2 đều chưa xong. Không có timebox; Thực tế `--:--`; không có dòng lặp. Nhật ký có dòng nhân bản từ "Soạn hợp đồng" |
| 3 | Đóng popup, Ctrl+Z | Bản sao biến mất |

#### TC-VIEC-50 · Nhân bản việc đã xong ở ngày cũ, việc trong Drift và một lần lặp

| | |
|---|---|
| Truy về | FR-VIEC-48 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A Hoàn thành ở T2 07/12. Việc C trong Drift. Series S Mỗi ngày, lần đầu 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn A, Ctrl+D | Bản sao xếp hôm nay 08/12, chưa xong |
| 2 | Nhân bản C | Bản sao ở Drift |
| 3 | Nhân bản lần 10/12 của S | Bản sao là việc thường xếp 10/12: không có biểu tượng lặp, không thuộc S |

## 13. Xoá và thùng rác

#### TC-VIEC-51 · Xoá rồi khôi phục

| | |
|---|---|
| Truy về | FR-VIEC-49, FR-VIEC-50, FR-VIEC-51, FR-VIEC-53 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:30 |
| Dữ liệu | Việc A xếp T2 07/12, chưa xong. Việc B xếp T4 09/12, timer đang chạy cho B từ 09:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn B, bấm Delete | Không có hỏi xác nhận; có toast Hoàn tác. Timer dừng, B có bản ghi 09:00–09:30. B không còn trên Bảng |
| 2 | Mở chi tiết A, chọn ⋯ › Chuyển vào thùng rác | A không còn trong danh sách hôm nay |
| 3 | Mở Cài đặt › Thùng rác | A ở trên, B ở dưới. Mỗi dòng có tiêu đề, channel, ngày xoá 08/12, còn 30 ngày, nút Khôi phục. Không có thao tác xoá vĩnh viễn hay dọn sạch |
| 4 | Khôi phục A | A về Đã xếp 07/12, là việc dở, hiện ké trong danh sách hôm nay; có toast Hoàn tác (#127) |
| 5 | Bấm Hoàn tác trên toast | A về lại Thùng rác, ngày xoá 08/12 |
| 6 | Khôi phục A, rồi khôi phục B | A về Đã xếp 07/12; B về Đã xếp 09/12 |

#### TC-VIEC-52 · Xoá và khôi phục việc có timebox trên Google

| | |
|---|---|
| Truy về | FR-VIEC-49, FR-VIEC-51 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG. Google Calendar đã kết nối với tài khoản test |
| Dữ liệu | Việc A xếp T4 09/12, timebox 09/12 10:00–11:00 đã ghi lên lịch Snow Rise |
| Ghi chú | Cần tài khoản Google thật, nên chạy tay |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xoá A, bấm "Đồng bộ ngay" | Sự kiện của A không còn trên lịch Snow Rise trên Google. Timebox vẫn có trong dữ liệu của A |
| 2 | Khôi phục A, bấm "Đồng bộ ngay" | Sự kiện 09/12 10:00–11:00 có lại trên lịch Snow Rise |
| 3 | Xoá A, bấm Hoàn tác trên toast, bấm "Đồng bộ ngay" | Như bước 2 |

#### TC-VIEC-53 · Dọn hẳn sau 30 ngày

| | |
|---|---|
| Truy về | FR-VIEC-52 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Gắn `deleted_at` lúc T2 07/12/2026 10:00 cho: việc A, subtask S của việc B, một lần L bị bỏ khi đổi quy tắc. Việc C có `deleted_at` lúc CN 20/12/2026 10:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ: T3 05/01/2027 09:00. Mở app | A, S, L chưa bị xoá hẳn; A ở thùng rác với còn 1 ngày |
| 2 | Đồng hồ tới T5 07/01/2027 00:00 (sang ngày mới, app vẫn mở) | A, S, L bị xoá hẳn khỏi DB. C vẫn còn |
| 3 | Chạy lại bước dọn; thoát hẳn rồi mở lại app | Không có thay đổi nào thêm |

#### TC-VIEC-54 · Thùng rác trống

| | |
|---|---|
| Truy về | FR-VIEC-50 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Thùng rác | Hiện trạng thái trống |
| 2 | Thêm việc A, xoá A, rồi khôi phục A từ Thùng rác | Thùng rác lại ở trạng thái trống |

## 14. Hoàn tác

#### TC-VIEC-55 · Hoàn tác bằng toast

| | |
|---|---|
| Truy về | FR-VIEC-53, FR-VIEC-54 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, timebox 08/12 14:00–15:00. Việc B xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dời A sang T5 10/12 | Có toast với nút Hoàn tác. Timebox 14:00–15:00 bị gỡ |
| 2 | Trong 6 giây, bấm Hoàn tác | A về 08/12; timebox 14:00–15:00 có lại; nhật ký của A có dòng hoàn tác |
| 3 | Dời B sang T5 10/12, chờ 6 giây | Toast tự ẩn |
| 4 | Đổi Ưu tiên của A sang Gấp | Không có toast |
| 5 | Tạo việc C bằng popup Thêm việc | Không có toast |
| 6 | Xong A, rồi bỏ xong A | Không có toast nào (#14) |
| 7 | Xong A. Bấm ra ngoài ô nhập, Ctrl+Z | A về chưa xong, ngày dự định như trước |

#### TC-VIEC-56 · Ctrl+Z lùi nhiều thao tác, gồm tạo việc

| | |
|---|---|
| Truy về | FR-VIEC-54 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, Trung bình. Việc D xếp 08/12, Trung bình |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo việc C bằng popup; đổi Ưu tiên của A sang Cao; cho A vào Drift | Ba thao tác được lưu |
| 2 | Bấm ra ngoài ô nhập, Ctrl+Z | A về 08/12 |
| 3 | Ctrl+Z | A về Trung bình |
| 4 | Ctrl+Z | C biến mất; C không hiện ở thùng rác; C có `deleted_at` |
| 5 | Ctrl+Z, rồi Ctrl+Y, rồi Ctrl+Shift+Z | Không có thay đổi nào |
| 6 | Mở chi tiết A, gõ "abc" vào ghi chú, Ctrl+Z khi con trỏ còn trong ô | Chỉ chữ trong ô bị hoàn tác; A không đổi gì khác |
| 7 | Đổi Ưu tiên của D 22 lần liên tiếp, rồi Ctrl+Z 22 lần | 20 lần Ctrl+Z đầu mỗi lần lùi một thao tác; hai lần cuối không có tác dụng |

#### TC-VIEC-57 · Lịch sử Hoàn tác khi ẩn xuống khay và khi thoát hẳn

| | |
|---|---|
| Truy về | FR-VIEC-55 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12 |
| Ghi chú | Ẩn xuống khay và thoát hẳn cần Windows thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cho A vào Drift. Đóng cửa sổ (ẩn xuống khay), mở lại từ khay, Ctrl+Z | A về 08/12 |
| 2 | Cho A vào Drift. Thoát hẳn app từ khay, mở lại app, Ctrl+Z | A vẫn ở Drift |

#### TC-VIEC-58 · Hoàn tác khi việc đã bị agent đổi sau đó

| | |
|---|---|
| Truy về | FR-VIEC-56 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả đã kết nối, kịch bản đổi tiêu đề của A qua MCP local |
| Dữ liệu | Việc A và B xếp 08/12, Trung bình |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi Ưu tiên của B sang Cao, rồi của A sang Gấp | Hai thao tác được lưu |
| 2 | Chạy kịch bản agent giả | Tiêu đề A đổi; nhật ký của A ghi tác nhân agent |
| 3 | Bấm ra ngoài ô nhập, Ctrl+Z | Không hoàn tác. Toast báo việc đã thay đổi sau thao tác này. A vẫn Gấp |
| 4 | Ctrl+Z | B về Trung bình |

## 15. Nhật ký hoạt động

#### TC-VIEC-59 · Nhật ký ghi và hiện các thay đổi

| | |
|---|---|
| Truy về | FR-VIEC-57, FR-VIEC-59 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo việc A "Viết đề xuất" bằng popup lúc 09:00, mở chi tiết A | Dưới đường kẻ có một dòng tạo việc lúc "09:00", tác nhân người dùng, nguồn popup Thêm việc |
| 2 | 09:10 đổi tiêu đề thành "Viết đề xuất v2". 09:20 dời sang 10/12. 09:30 đặt mục tiêu M. 09:40 sửa ghi chú. Thêm một subtask. Kéo A lên đầu danh sách 10/12 | Năm dòng, mới nhất ở trên: sửa ghi chú (không có nội dung ghi chú), mục tiêu (trống → M), ngày dự định (08/12 → 10/12), tiêu đề (cũ → mới), tạo việc. Không có dòng về subtask hay thứ tự |
| 3 | Đồng hồ tới T4 09/12 09:00, mở lại A | Thời gian các dòng hiện dạng "08/12 09:10" |
| 4 | Dời A qua lại giữa 10/12 và 11/12 25 lần, mỗi lần cách nhau 3 phút | Hiện 20 dòng mới nhất; bấm xem thêm thì hiện tiếp các dòng cũ hơn |

#### TC-VIEC-60 · Gộp dòng trong 2 phút

| | |
|---|---|
| Truy về | FR-VIEC-58 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A, Kế hoạch 30p, Trung bình |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Người dùng đổi Kế hoạch lúc 09:00:00 (30p → 45p), 09:01:00 (45p → 1g), 09:01:50 (1g → 1g30) | Một dòng: 30p → 1g30 |
| 2 | 09:03:00 người dùng đổi 1g30 → 2g | Thêm một dòng mới: 1g30 → 2g |
| 3 | 09:03:30 agent đổi 2g → 3g | Thêm một dòng riêng, tác nhân agent |
| 4 | 09:03:40 người dùng đổi Ưu tiên sang Cao | Thêm một dòng riêng cho priority |

## 16. Channel

#### TC-VIEC-61 · Channel tự chọn

| | |
|---|---|
| Truy về | FR-VIEC-60 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Gia đình" |
| Dữ liệu | Theo thứ tự tạo: việc "Nộp thuế" channel Công việc (người dùng, popup); việc "Đi chợ" channel Gia đình (người dùng, popup); việc "Tóm tắt email" channel Cá nhân (agent tạo) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup Thêm việc, gõ "Viết code" | Channel tự chọn là Gia đình (việc người dùng tạo gần nhất bằng popup), không phải Cá nhân của việc agent tạo |
| 2 | Xoá tiêu đề, gõ "nop thue" | Channel đổi thành Công việc (trùng tiêu đề "Nộp thuế", không phân biệt dấu) |
| 3 | Tự chọn channel Cá nhân, rồi sửa tiêu đề thành "Đi chợ" | Channel vẫn là Cá nhân |
| 4 | Enter. Mở popup mới, gõ "Đọc sách" | Channel là Cá nhân (việc người dùng vừa tạo) |

#### TC-VIEC-62 · Dropdown channel chỉ để chọn, quản lý channel ở Cài đặt

| | |
|---|---|
| Truy về | FR-VIEC-61, FR-VIEC-62 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12, channel Cá nhân |
| Ghi chú | Bỏ "Tạo channel «X»" và popup Quản lý channel (#15, [ADR-0016](../../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)). Không hỏi gì khi sang Cài đặt, kể cả khi đang viết (#15, thay điểm suy ra hỏi "Bỏ việc đang viết?"). Bước 8–9 theo điểm suy ra đã duyệt ở #46 (`hom-nay.md` mục 7, điểm 4) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, mở popup Thêm việc, gõ "Chạy bộ". Mở dropdown Channel | Có Công việc, Cá nhân theo thứ tự, mỗi channel kèm chấm màu; cuối dropdown là mục quản lý channel. Không có lựa chọn tạo channel, không có lựa chọn loại |
| 2 | Chọn mục quản lý channel | Không hỏi gì. Popup Thêm việc đóng, không có việc mới. Cài đặt mở ở mục Channel, có Công việc, Cá nhân |
| 3 | Bấm Alt+← (hoặc nút lùi của chuột) | Về màn Hôm nay; popup Thêm việc mở lại, trống: không còn "Chạy bộ", các chip về mặc định |
| 4 | Mở dropdown Channel, chọn mục quản lý channel | Cài đặt mở ở mục Channel |
| 5 | Thêm channel "Sức khoẻ", kéo lên đầu. Đổi tên Cá nhân thành "Riêng tư" | Thứ tự Sức khoẻ, Công việc, Riêng tư. Dòng việc A hiện "#Riêng tư" |
| 6 | Mở popup Thêm việc, mở dropdown Channel | Thứ tự Sức khoẻ, Công việc, Riêng tư |
| 7 | Esc. Mở chi tiết A, mở dropdown Channel, chọn mục quản lý channel | Không hỏi gì; popup Chi tiết việc đóng; Cài đặt mở ở mục Channel |
| 8 | Thu nhỏ cửa sổ app. Bấm Ctrl+Alt+N, gõ "Gọi điện", mở dropdown Channel, chọn mục quản lý channel | Không hỏi gì. Cửa sổ Thêm việc nhanh đóng, không có việc mới. Cửa sổ app hiện lên, mở ở Cài đặt › Channel |
| 9 | Bấm Alt+← | Về màn trước đó của cửa sổ app. Cửa sổ Thêm việc nhanh không mở lại; không có việc "Gọi điện" ở Nháp |
| 10 | Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh mở, ô tiêu đề trống: "Gọi điện" không được giữ (ngoại lệ của FR-WIN-20) |

#### TC-VIEC-63 · Xoá channel còn việc

| | |
|---|---|
| Truy về | FR-VIEC-63 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm channel "Dự án X" |
| Dữ liệu | Trong Dự án X: việc A Đã xếp, việc B Hoàn thành, việc C trong thùng rác, series S (mẫu và các lần) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Cài đặt › Channel, xoá Dự án X | Dialog xác nhận, yêu cầu chọn channel nhận |
| 2 | Chọn Công việc, xác nhận | A, B, C, mẫu của S và mọi lần của S đều thuộc Công việc. Dự án X không còn |
| 3 | Thêm channel "Tạm" không có việc nào, rồi xoá | Dialog xác nhận, không hỏi channel nhận |

#### TC-VIEC-64 · Tên channel trùng và channel cuối cùng

| | |
|---|---|
| Truy về | FR-VIEC-62, FR-VIEC-63 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm channel "công việc" | Bị từ chối vì trùng "Công việc" |
| 2 | Thêm channel với tên 41 ký tự | Ô tên chỉ giữ 40 ký tự |
| 3 | Xoá Cá nhân, chọn Công việc làm channel nhận | Xoá được |
| 4 | Xoá Công việc | Không xoá được; app báo cần ít nhất một channel |

## 17. Tìm kiếm

#### TC-VIEC-65 · Tìm theo tiêu đề không phân biệt dấu

| | |
|---|---|
| Truy về | FR-VIEC-64, FR-VIEC-66 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | "Đặt vé máy bay" xếp 10/12. "Dat ve tau" trong Drift. "Đặt vé xem phim" Hoàn thành ngày 05/12. "Họp" có ghi chú "đặt vé". "Đặt vé khách sạn" trong thùng rác |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ctrl+F | Tab Tìm kiếm mở, con trỏ ở ô tìm, tab trống |
| 2 | Gõ "dat ve" | Ba kết quả theo thứ tự: "Đặt vé máy bay", "Dat ve tau", "Đặt vé xem phim". Không có "Họp" và "Đặt vé khách sạn" |
| 3 | Sửa thành "ĐẶT VÉ MÁY" | Chỉ còn "Đặt vé máy bay" |
| 4 | Bấm kết quả | Chi tiết việc "Đặt vé máy bay" mở |

#### TC-VIEC-66 · Lọc khi chưa gõ

| | |
|---|---|
| Truy về | FR-VIEC-65 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | A: Gấp, Công việc, xếp 09/12. B: Gấp, Cá nhân, trong Drift. C: Cao, Công việc, xếp T3 15/12. D: Gấp, Công việc, Hoàn thành ngày 07/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Tìm kiếm | Tab trống |
| 2 | Lọc Ưu tiên Gấp | A, B, D |
| 3 | Thêm lọc channel Công việc | A, D |
| 4 | Bật ẩn việc đã xong | A |
| 5 | Bỏ lọc Ưu tiên, chọn lọc ngày Tuần sau | C |
| 6 | Bỏ lọc channel, chọn lọc ngày Chưa xếp ngày | B |

#### TC-VIEC-67 · Thứ tự kết quả, giới hạn 50 và không có kết quả

| | |
|---|---|
| Truy về | FR-VIEC-66 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | 60 việc có tiêu đề bắt đầu bằng "Báo cáo": 20 việc Đã xếp từ 08/12 tới 27/12 (mỗi ngày một việc), 10 việc trong Drift, 30 việc Hoàn thành |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gõ "bao cao" | Đúng 50 kết quả: 20 việc Đã xếp (08/12 ở trên cùng), rồi 10 việc Drift, rồi 20 việc Hoàn thành mới xong nhất |
| 2 | Gõ "xyz" | Trạng thái không có kết quả |

## 18. Phím tắt

#### TC-VIEC-68 · Thao tác chính bằng phím

| | |
|---|---|
| Truy về | FR-VIEC-67 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A, B xếp 08/12. Việc C xếp 10/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, ↓ chọn A, Space, rồi Space lần nữa | A Hoàn thành, rồi về chưa xong |
| 2 | ↓ chọn B, bấm 1 | B có mức Gấp |
| 3 | Bấm D | B vào Drift |
| 4 | Ctrl+2. Ở Bảng, chọn C, bấm T | Màn Bảng; C xếp 08/12 |
| 5 | Chọn C, Ctrl+D | Bản sao của C nằm ngay dưới C |
| 6 | Chọn bản sao, Delete | Bản sao vào thùng rác |
| 7 | Ctrl+1. Chọn A, Enter, rồi Esc | Màn Hôm nay; chi tiết A mở rồi đóng |
| 8 | Chọn A, F | Timer của A chạy; màn Tập trung mở với A |
| 9 | Ctrl+3, rồi N | Màn Lịch; popup Thêm việc mở với ngày hôm nay |

#### TC-VIEC-69 · Phím một chữ khi đang gõ

| | |
|---|---|
| Truy về | FR-VIEC-67 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: việc A xếp 08/12 |
| Ghi chú | Gõ với bộ gõ Telex hay Unikey bật: kiểm tay khi chạy test Thủ công trước phát hành |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A, bấm vào ô ghi chú, gõ "dtnf1" | Chữ "dtnf1" vào ghi chú. A không vào Drift, không đổi ngày, không đổi priority; không có popup Thêm việc; không vào Tập trung |

#### TC-VIEC-70 · Bảng phím tắt

| | |
|---|---|
| Truy về | FR-VIEC-68 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ? | Popup Bảng phím tắt liệt kê mọi phím ở `features/viec.md` mục 3.14, theo nhóm, kèm ghi chú phím một chữ không chạy khi đang gõ |
| 2 | Esc | Popup đóng |

## 19. Dòng việc

#### TC-VIEC-71 · Dòng việc đủ thông tin

| | |
|---|---|
| Truy về | FR-VIEC-69 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M "Ra mắt" |
| Dữ liệu | Việc A "Chuẩn bị demo": một lần của series, xếp 08/12, channel Công việc, mục tiêu M, 1g30, Gấp, hạn chót 07/12 17:00, subtask 1/3 đã xong, timebox 08/12 14:00–15:30, một bản ghi thời gian 20 phút. Việc B: xếp 08/12, channel Cá nhân, Trung bình, Kế hoạch 30p, không có gì khác. Việc C: xếp 08/12, hạn chót 08/12 17:00. Việc D: xếp 08/12, hạn chót 08/12 không có giờ. Việc E "Sửa xe" trong Drift, ngăn Tháng tới. Việc F: xếp 08/12, hạn chót 16/12 |
| Ghi chú | Dòng việc mới của #15, thay vạch màu theo loại channel và quy tắc "hạn chót quá hạn chỉ đổi màu chữ". Nút ▶, hover và bấm trên dòng: TC-VIEC-78 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem dòng A ở màn Hôm nay | Theo thứ tự: ô xong; tiêu đề kèm "14:00–15:30", biểu tượng lặp, "1/3", tag Quá hạn; Gấp màu nhấn đỏ; "Ra mắt"; "#Công việc" với dấu `#` mang màu của Công việc, chữ tên xám; ▶; "1g30"; "20p". Không có vạch màu, không gạch đỏ, không nhãn đếm ngày bị hoãn |
| 2 | Xem dòng B | Ô xong, tiêu đề, "#Cá nhân", "30p". Không có Ưu tiên, Mục tiêu, Thực tế, tag hạn chót, số subtask, biểu tượng lặp, vạch màu. Không có giờ cạnh tiêu đề: B chưa có timebox đã đặt, giờ tạm chỉ hiện trên lịch (FR-BL-29) |
| 3 | Xem dòng C, D và F | C có `Hạn 17:00`, D có `Hạn hôm nay`, F có `Hạn 16/12` cạnh tiêu đề; cả ba không có màu nhấn, không có tag Quá hạn |
| 4 | Đồng hồ tới 17:00 | C có tag Quá hạn thay cho `Hạn 17:00`. D vẫn `Hạn hôm nay` |
| 5 | Ở tab Tìm kiếm, tìm "demo" rồi "sua xe" | Dòng A cùng nội dung như bước 1, trừ ▶: ở Tìm kiếm ▶ chỉ hiện khi hover dòng A. Dòng E có nhãn "Lưu trữ · Tháng tới", không có ▶. Popup chi tiết mục tiêu dùng dòng việc riêng, test ở #39 |

## 20. Kế hoạch mặc định và timebox

Kế hoạch luôn có, mặc định 30 phút, tự lấy theo việc trùng tiêu đề và đi theo timebox (#15).

#### TC-VIEC-72 · Kế hoạch mặc định 30 phút ở mọi nguồn tạo

| | |
|---|---|
| Truy về | FR-VIEC-70 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Agent giả đã kết nối, kịch bản tạo một việc qua MCP local mà không đặt Kế hoạch |
| Dữ liệu | Series S "Đi bộ" Mỗi ngày, lần đầu 08/12, Kế hoạch 45p |
| Ghi chú | Thêm việc nhanh dùng cùng popup (TC-VIEC-06). Kéo khoảng giờ trên Lịch: TC-VIEC-03. Việc "Lên kế hoạch cho «M»" 15 phút: test của `muc-tieu.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm nút thêm việc | Chip Kế hoạch là 30p |
| 2 | Gõ "Viết báo cáo", Enter | Việc "Viết báo cáo" có Kế hoạch 30p; dòng việc hiện "30p" |
| 3 | Mở tab Lưu trữ, bấm nút "+ Thêm việc", gõ "Gọi thợ", Enter | Việc "Gọi thợ" ở Drift, Kế hoạch 30p |
| 4 | Chạy kịch bản agent giả | Việc do agent tạo có Kế hoạch 30p |
| 5 | Xem lần 10/12 của S | Kế hoạch 45p, theo mẫu |

#### TC-VIEC-73 · Kế hoạch tự lấy theo việc trùng tiêu đề

| | |
|---|---|
| Truy về | FR-VIEC-70 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Theo thứ tự tạo: việc "Nộp thuế" Kế hoạch 1g, Hoàn thành ngày 07/12; việc "Nộp thuế" Kế hoạch 45p, trong Drift. Việc "Đọc sách" Kế hoạch 2g, trong thùng rác |
| Ghi chú | Bước 2 và bước 6 theo điểm suy ra đã duyệt ở #15 (`features/viec.md` mục 7) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở popup Thêm việc, gõ "nop thue" | Chip Kế hoạch là 45p (việc trùng tạo gần nhất; không phân biệt hoa thường và dấu) |
| 2 | Sửa tiêu đề thành "Nộp thuế quý 4" | Chip Kế hoạch về 30p |
| 3 | Xoá tiêu đề, gõ "Đọc sách" | Chip Kế hoạch là 30p: việc trong thùng rác không tính |
| 4 | Xoá tiêu đề, gõ "Nộp thuế". Tự chọn Kế hoạch 15p. Sửa tiêu đề thành "Viết code", rồi lại thành "Nộp thuế" | Chip Kế hoạch vẫn là 15p sau mỗi lần sửa |
| 5 | Enter | Việc "Nộp thuế" mới có Kế hoạch 15p |
| 6 | Ở màn Lịch kiểu xem tuần, kéo khoảng 14:00–15:00 ở T4 09/12, gõ "Nộp thuế" | Chip Kế hoạch giữ 1g, bằng khoảng kéo; không đổi thành 15p |

#### TC-VIEC-74 · Co kéo timebox đổi Kế hoạch

| | |
|---|---|
| Truy về | FR-VIEC-71, FR-VIEC-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | Mọi timebox dưới đây là timebox đã đặt. Việc A xếp 08/12, Kế hoạch 30p, timebox 14:00–14:30. Việc C xếp 08/12, Kế hoạch 1g, timebox 15:00–15:30 và 16:00–16:30. Việc D xếp 08/12, Kế hoạch 30p, timebox 09:30–10:00. Việc G xếp 08/12, Kế hoạch 30p, timebox 08:00–08:30 (đã qua) và 13:00–13:30. Việc H xếp 08/12, Kế hoạch 30p, timebox 08:45–09:15 (đã bắt đầu) |
| Ghi chú | Kế hoạch tính cả timebox đã qua, làm tròn tới bậc 5 phút gần nhất, 5p–8g. Đổi Kế hoạch chỉ chỉnh timebox khi việc có đúng một timebox chưa bắt đầu (#15). Đổi giờ sự kiện bên Google không đổi Kế hoạch: TC-GC-22. Ngoại lệ do timer, xong việc và co timebox tạm: TC-VIEC-81 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Lịch, kéo mép dưới timebox của A tới 14:50 | Timebox 14:00–14:50; Kế hoạch của A là 50p; dòng việc A hiện "50p" |
| 2 | Mở chi tiết A, bấm Kế hoạch | Dropdown hiện "50p" ở đầu, rồi 16 mức 5p–8g |
| 3 | Chọn 1g | Kế hoạch 1g; timebox của A thành 14:00–15:00 |
| 4 | Đổi Kế hoạch của C sang 2g | Kế hoạch C là 2g; hai timebox của C không đổi (C có hai timebox) |
| 5 | Co timebox 16:00–16:30 của C về 16:00–16:15 | Kế hoạch C là 45p (30 + 15 phút) |
| 6 | Kéo dài timebox của D tới 18:30 | Timebox của D giữ 09:30–18:30 (9 giờ); Kế hoạch D là 8g |
| 7 | Kéo dài timebox 13:00–13:30 của G tới 13:45 | Kế hoạch G là 1g15: 30 phút của timebox 08:00–08:30 đã qua cộng 45 phút |
| 8 | Đổi Kế hoạch của H sang 1g | Kế hoạch H là 1g; timebox của H giữ 08:45–09:15 vì đã bắt đầu |

## 21. Màu channel

Mỗi channel một màu từ bảng 12 màu, chọn ở Cài đặt › Channel (#15, ADR-0016).

#### TC-VIEC-75 · Chọn màu channel ở Cài đặt

| | |
|---|---|
| Truy về | FR-VIEC-74, FR-VIEC-62 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M channel Cá nhân; việc A xếp 08/12, channel Cá nhân, timebox 08/12 14:00–15:00 |
| Ghi chú | Thứ tự và mã màu của bảng do design chốt (#47). Màu mặc định của channel mới chốt ở #15 (FR-VIEC-74) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Channel | Công việc màu cam, Cá nhân màu xám (FR-OB-23, dữ liệu mẫu C1, C2; sửa ở #128). Không có lựa chọn loại channel |
| 2 | Bấm màu của Cá nhân | Hiện bảng 12 màu cố định; không có ô chọn màu tự do |
| 3 | Chọn màu thứ năm của bảng | Đổi sang màu thứ năm ở mọi chỗ: dấu `#` của "#Cá nhân" trên dòng A (chữ "Cá nhân" vẫn xám), chấm màu ở dropdown channel và bộ lọc channel của tab Tìm kiếm, block timebox của A trên Lịch, vạch màu của card M ở tab Mục tiêu |
| 4 | Bấm ra ngoài ô nhập, Ctrl+Z | Cá nhân về màu xám ở mọi chỗ |
| 5 | Thêm channel "Sức khoẻ" | Sức khoẻ nhận màu thứ ba (màu đầu tiên chưa channel nào dùng) |
| 6 | Thêm 9 channel nữa, rồi thêm channel thứ 13 | 9 channel nhận lần lượt màu thứ tư tới thứ mười hai. Channel thứ 13 nhận xám (quay vòng) |
| 7 | Đổi màu Sức khoẻ sang xám | Được; Sức khoẻ và Công việc cùng xám |
| 8 | Xuất dữ liệu ra file, mở file | Mỗi channel có trường màu; không có trường loại |

## 22. Timer trên dòng việc

Bắt đầu và dừng timer bằng ▶ và ⏸ trên dòng việc (#15).

#### TC-VIEC-76 · ⏸ dừng timer và lưu bản ghi, ▶ ở việc khác

| | |
|---|---|
| Truy về | FR-VIEC-21, FR-VIEC-72 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A, B xếp 08/12, chưa xong, A đứng trên B, chưa có bản ghi thời gian |
| Ghi chú | Không có trạng thái tạm dừng. Phần còn lại của màn Tập trung: [`tap-trung.md`](tap-trung.md). Timebox khi bấm ▶ và ⏸: TC-VIEC-81 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm ▶ trên dòng A | Timer của A chạy từ 09:00; màn Tập trung mở trong cửa sổ app với A |
| 2 | Đồng hồ tới 09:20. Esc | Về màn Hôm nay; timer vẫn chạy. Chỗ ▶ của A thành ⏸ kèm tổng Thực tế "20p", chữ trung tính, không đổ nền màu. Cạnh thứ và ngày không có chip việc đang chạy. Chưa có bản ghi thời gian |
| 3 | Bấm ⏸ trên dòng A | Timer dừng; A có đúng một bản ghi 09:00–09:20; màn Tập trung không mở. Dòng A hiện Thực tế "20p" và ▶ |
| 4 | Đồng hồ tới 09:30. Bấm ▶ trên dòng A | Timer mới của A chạy từ 09:30; bản ghi 09:00–09:20 không đổi; màn Tập trung mở |
| 5 | Đồng hồ tới 09:40. Esc, hover dòng B, bấm ▶ | Không hỏi xác nhận, không có toast. Timer của A dừng, A có bản ghi thứ hai 09:30–09:40, Thực tế "30p". Timer của B chạy từ 09:40; màn Tập trung mở với B |
| 6 | Đồng hồ tới 09:50. Esc, chọn A, bấm F | Timer của B dừng, B có bản ghi 09:40–09:50. Timer của A chạy từ 09:50; màn Tập trung mở với A |

## 23. Đổi chỗ bằng phím

#### TC-VIEC-77 · Alt+↑ / Alt+↓ đổi chỗ việc trong nhóm

| | |
|---|---|
| Truy về | FR-VIEC-67 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A, B, C xếp 08/12, chưa xong, theo thứ tự đó. Việc D, E xếp 08/12, đã xong; E ở đầu nhóm đã xong |
| Ghi chú | Alt+↑ ↓ trên một việc hiện ké thì xếp việc vào hôm nay: TC-HN-07 ([`hom-nay.md`](hom-nay.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, chọn C, bấm Alt+↑ | Thứ tự A, C, B; C vẫn đang được chọn |
| 2 | Bấm Alt+↑ | Thứ tự C, A, B |
| 3 | Bấm Alt+↑ | Không đổi: C đã ở đầu nhóm |
| 4 | Chọn B, bấm Alt+↓ | Không đổi: B vẫn ở cuối nhóm chưa xong, không sang nhóm đã xong |
| 5 | Chọn E, bấm Alt+↑ | Không đổi: E vẫn ở đầu nhóm đã xong, vẫn Hoàn thành |
| 6 | Mở chi tiết C, xem nhật ký | Không có dòng về thứ tự |

## 24. Thao tác trên dòng việc

#### TC-VIEC-78 · Nút ▶, hover và bấm trên dòng việc

| | |
|---|---|
| Truy về | FR-VIEC-72, FR-VIEC-73 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm: mục tiêu M |
| Dữ liệu | Việc A, B, C xếp 08/12, chưa xong, theo thứ tự đó; A channel Công việc, Kế hoạch 30p, chưa gắn mục tiêu; B gắn M, có một bản ghi thời gian 15 phút; C Trung bình, chưa gắn mục tiêu. Việc D xếp 08/12, đã xong. Việc E xếp T5 10/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem màn Hôm nay, không hover | ▶ hiện ở A (việc chưa xong đầu tiên) và B (đã có Thực tế). C và D không có ▶ |
| 2 | Hover dòng C | Cả dòng đổi nền; ▶ hiện; ở chỗ trống hiện icon lịch, icon cờ, icon mục tiêu |
| 3 | Hover dòng D | Không có ▶ |
| 4 | Hover C, bấm icon cờ, chọn Cao | C có mức Cao; cột Ưu tiên của C hiện Cao |
| 5 | Hover C, bấm icon mục tiêu, chọn M | C gắn M; cột Mục tiêu của C hiện M |
| 6 | Bấm mục tiêu M trên dòng B | Popup chi tiết mục tiêu M mở |
| 7 | Esc. Bấm channel trên dòng A, chọn Cá nhân | Dropdown channel mở; A thuộc Cá nhân |
| 8 | Bấm Kế hoạch trên dòng A, chọn 1g | Dropdown có các mức 5p–8g; A có Kế hoạch 1g |
| 9 | Bấm Thực tế trên dòng B | Dropdown Thực tế mở: các mức 5p, 10p, 15p mờ; có bản ghi 15 phút của B và "Sửa bản ghi…"; không có Clear |
| 10 | Hover C, bấm icon lịch | Ô chọn ngày mở, có lựa chọn Lưu trữ kèm sáu ngăn |
| 11 | Chọn T5 10/12 | C xếp 10/12, không còn trong danh sách hôm nay; có toast Hoàn tác |
| 12 | Bấm vào tiêu đề A | Chi tiết việc A mở |
| 13 | Esc. Mở Bảng, không hover | Không dòng nào có ▶, kể cả A (việc chưa xong đầu tiên của 08/12) và B (đã có Thực tế): quy tắc "luôn hiện" chỉ áp cho danh sách hôm nay |
| 14 | Hover dòng E ở cột 10/12 | ▶ hiện |
| 15 | Bấm ▶ trên E | Timer của E chạy từ 09:00; màn Tập trung mở với E. E được xếp vào hôm nay: ngày dự định 08/12 |
| 16 | Esc | Về Bảng (màn trước đó); timer vẫn chạy; E nằm ở cột 08/12 |
| 17 | Mở màn Hôm nay, chuyển sang xem T5 10/12. Không hover, rồi hover dòng C | Không hover thì không dòng nào có ▶; hover C thì ▶ hiện |

#### TC-VIEC-79 · (bỏ) Xếp ngầm việc hiện ké vào hôm nay

Chuyển sang TC-HN-07 ở [`hom-nay.md`](hom-nay.md), cùng FR-VIEC-75 sang FR-HN-15 và FR-HN-16 (#46).

## 25. Ngày đã qua và timebox

Việc thả vào ngày đã qua thành Hoàn thành; timebox đổi do timer hay xong việc không đổi Kế hoạch (#16, ADR-0018, ADR-0019).

#### TC-VIEC-80 · Thả việc vào ngày đã qua thì việc Hoàn thành ở ngày đó

| | |
|---|---|
| Truy về | FR-VIEC-18 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A "Gọi ngân hàng" xếp T5 10/12, Kế hoạch 30p, chưa xong. Việc B "Sửa máy in" trong Drift, ngăn Nháp, Kế hoạch 45p. Việc E xếp T2 07/12, Hoàn thành lúc 07/12 16:00 |
| Ghi chú | Ngoại lệ của FR-VIEC-18 theo FR-BL-12 (#16, ADR-0019). Các chỗ thả khác (danh sách Hôm nay, tab Hôm nay, ô Tháng) và lần lặp: test của `bang-va-lich.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Bảng, kéo A sang cột T2 07/12 | A Hoàn thành, ngày dự định 07/12 (không phải 08/12), thời điểm hoàn thành 07/12 23:59. A nằm trong nhóm đã xong của cột 07/12, trên E. A không có bản ghi thời gian, Thực tế `--:--`. Có toast Hoàn tác. Nhật ký của A có dòng ngày dự định (10/12 → 07/12) và dòng xong. A không có trong danh sách hôm nay |
| 2 | Bấm Hoàn tác trên toast | A về chưa xong, xếp 10/12, đúng chỗ cũ |
| 3 | Ở màn Lịch kiểu Tuần, tuần 07–13/12, kéo B từ tab Lưu trữ vào T2 07/12 14:00 | B rời Drift, Hoàn thành ở 07/12, có timebox đã đặt 07/12 14:00–14:45; thời điểm hoàn thành 07/12 14:45. B không có bản ghi thời gian |
| 4 | Mở chi tiết B, bỏ xong | B Đã xếp ở 07/12, là việc dở, hiện ké trong danh sách hôm nay. Timebox 14:00–14:45 (đã qua) vẫn còn |

#### TC-VIEC-81 · Timebox đổi do timer và xong việc không đổi Kế hoạch

| | |
|---|---|
| Truy về | FR-VIEC-71, FR-VIEC-72 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, Kế hoạch 1g, chưa có timebox đã đặt. Việc B xếp 08/12, Kế hoạch 30p, timebox đã đặt 11:00–11:30 và 15:00–15:30. Việc C xếp 08/12, Kế hoạch 30p, chưa có timebox đã đặt. Việc D xếp T4 09/12, Kế hoạch 30p, chưa có timebox đã đặt |
| Ghi chú | Ngoại lệ của FR-VIEC-71 theo FR-BL-30, 31, 32 (#16, ADR-0018). Cuối timebox đặt theo bây giờ làm tròn lên bậc 5 phút: 09:22 thành 09:25 (FR-BL-32). Các trường hợp khác của timebox khi chạy timer: test của `bang-va-lich.md` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở màn Hôm nay, bấm ▶ trên dòng A | Timer của A chạy từ 09:00. A có timebox đã đặt 09:00–10:00. Kế hoạch A vẫn 1g |
| 2 | Đồng hồ tới 09:22. Esc, xong A | Timer dừng. Timebox của A thành 09:00–09:25. Kế hoạch A vẫn 1g. Không có toast. Nhật ký của A có dòng đổi timebox, tác nhân hệ thống |
| 3 | Đồng hồ tới 09:25. Bấm ▶ trên dòng B | Timebox 11:00–11:30 của B dời về 09:25–09:55; timebox 15:00–15:30 giữ nguyên. Kế hoạch B vẫn 30p |
| 4 | Đồng hồ tới 10:10 | Timebox đang diễn ra của B dài theo bây giờ: 09:25–10:10. Kế hoạch B vẫn 30p |
| 5 | Esc, bấm ⏸ trên dòng B | Timer dừng. Timebox của B giữ 09:25–10:10. Kế hoạch B vẫn 30p |
| 6 | Đồng hồ tới 10:15. Bấm ▶ trên dòng B | Timebox 15:00–15:30 dời về 10:15–10:45. Kế hoạch B vẫn 30p |
| 7 | Đồng hồ tới 10:30. Esc, hover dòng C, bấm ▶ | Không có toast. Timebox của B thành 10:15–10:30; B không còn timebox đã đặt chưa bắt đầu. C có timebox đã đặt 10:30–11:00. Kế hoạch B và C vẫn 30p |
| 8 | Ở màn Lịch kiểu Ngày, xem T4 09/12. Co mép dưới khối tạm của D ngắn đi 10 phút | Kế hoạch D là 20p; dòng việc D hiện "20p". Khối của D vẫn là tạm (nền chấm chấm), dài 20 phút; D không có timebox đã đặt |

## 26. Kế hoạch và timer của subtask

Subtask có Kế hoạch, Thực tế và ▶ (ADR-0021, #17).

#### TC-VIEC-82 · Kế hoạch, Thực tế và ▶ của subtask trong Chi tiết việc

| | |
|---|---|
| Truy về | FR-VIEC-76, FR-VIEC-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, Kế hoạch 1g, subtask S1, S2, chưa có bản ghi. Việc D ở Drift, Kế hoạch 30p, subtask S3 có Kế hoạch 15p |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết A | Mỗi dòng subtask có ô xong, tiêu đề, Thực tế `--:--`, Kế hoạch `--:--`. Không có mục Bản ghi riêng |
| 2 | Bấm Kế hoạch của S1, chọn 20p | S1 có Kế hoạch 20p; Kế hoạch của A vẫn 1g |
| 3 | Bấm Kế hoạch của S1, chọn "Bỏ" | S1 về `--:--`; Kế hoạch của A vẫn 1g |
| 4 | Hover S2 | ▶ hiện ở S2 |
| 5 | Bấm ▶ ở S2 | Popup đóng; timer chạy cho A, gắn S2; màn Tập trung mở với A, con trỏ ở S2 |
| 6 | Mở chi tiết D | Subtask S3 có Kế hoạch 15p; không có Thực tế, không có ▶ kể cả khi hover |

#### TC-VIEC-83 · Nhân bản và cập nhật series chép Kế hoạch của subtask

| | |
|---|---|
| Truy về | FR-VIEC-48, FR-VIEC-39 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc A xếp 08/12, subtask S1 Kế hoạch 20p (có bản ghi 25 phút), S2 không có Kế hoạch. Series hằng ngày R, lần 08/12 có subtask S4 Kế hoạch 10p (mẫu: S4 không có Kế hoạch) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhân bản A | Bản sao có S1 Kế hoạch 20p, Thực tế `--:--`; S2 không có Kế hoạch. Không có bản ghi nào được chép |
| 2 | Mở lần 08/12 của R, ⋯ › Cập nhật mọi lần chưa xong theo việc này | Mẫu và các lần chưa xong từ 09/12 có S4 với Kế hoạch 10p |

## Truy vết

| FR | Test case |
|---|---|
| FR-VIEC-01 | TC-VIEC-01 |
| FR-VIEC-02 | TC-VIEC-01, TC-VIEC-04 |
| FR-VIEC-03 | TC-VIEC-02, TC-VIEC-03 |
| FR-VIEC-04 | TC-VIEC-02 |
| FR-VIEC-05 | TC-VIEC-05 |
| FR-VIEC-06 | TC-VIEC-01 |
| FR-VIEC-07 | TC-VIEC-06, TC-VIEC-07 |
| FR-VIEC-08 | TC-VIEC-08 |
| FR-VIEC-09 | TC-VIEC-09, TC-VIEC-74 |
| FR-VIEC-10 | TC-VIEC-10, TC-VIEC-11, TC-VIEC-12 |
| FR-VIEC-11 | TC-VIEC-12 |
| FR-VIEC-12 | TC-VIEC-12 |
| FR-VIEC-13 | TC-VIEC-13, TC-VIEC-82 |
| FR-VIEC-14 | TC-VIEC-13 |
| FR-VIEC-15 | TC-VIEC-14 |
| FR-VIEC-16 | TC-VIEC-15 |
| FR-VIEC-17 | TC-VIEC-16 |
| FR-VIEC-18 | TC-VIEC-17, TC-VIEC-80 |
| FR-VIEC-19 | TC-VIEC-18 |
| FR-VIEC-20 | TC-VIEC-19 |
| FR-VIEC-21 | TC-VIEC-20, TC-VIEC-21, TC-VIEC-76 |
| FR-VIEC-22 | TC-VIEC-22, TC-VIEC-23 |
| FR-VIEC-23 | TC-VIEC-24 |
| FR-VIEC-24 | TC-VIEC-25 |
| FR-VIEC-25 | TC-VIEC-26 |
| FR-VIEC-26 | TC-VIEC-26, TC-VIEC-27 |
| FR-VIEC-27 | TC-VIEC-28 |
| FR-VIEC-28 | TC-VIEC-29 |
| FR-VIEC-29 | TC-VIEC-29, TC-VIEC-30 |
| FR-VIEC-30 | TC-VIEC-29 |
| FR-VIEC-31 | TC-VIEC-29, TC-VIEC-31, TC-VIEC-32 |
| FR-VIEC-32 | TC-VIEC-29, TC-VIEC-33, TC-VIEC-34 |
| FR-VIEC-33 | TC-VIEC-35 |
| FR-VIEC-34 | TC-VIEC-29 |
| FR-VIEC-35 | TC-VIEC-35, TC-VIEC-36, TC-VIEC-37 |
| FR-VIEC-36 | TC-VIEC-37 |
| FR-VIEC-37 | TC-VIEC-38 |
| FR-VIEC-38 | TC-VIEC-39 |
| FR-VIEC-39 | TC-VIEC-39, TC-VIEC-83 |
| FR-VIEC-40 | TC-VIEC-40 |
| FR-VIEC-41 | (bỏ ở #79: lịch làm việc cố định) |
| FR-VIEC-42 | TC-VIEC-42, TC-VIEC-43 |
| FR-VIEC-43 | TC-VIEC-44 |
| FR-VIEC-44 | TC-VIEC-44, TC-VIEC-45 |
| FR-VIEC-45 | TC-VIEC-46 |
| FR-VIEC-46 | TC-VIEC-47 |
| FR-VIEC-47 | TC-VIEC-48 |
| FR-VIEC-48 | TC-VIEC-49, TC-VIEC-50, TC-VIEC-83 |
| FR-VIEC-49 | TC-VIEC-51, TC-VIEC-52 |
| FR-VIEC-50 | TC-VIEC-51, TC-VIEC-54 |
| FR-VIEC-51 | TC-VIEC-51, TC-VIEC-52 |
| FR-VIEC-52 | TC-VIEC-53 |
| FR-VIEC-53 | TC-VIEC-51, TC-VIEC-55 |
| FR-VIEC-54 | TC-VIEC-55, TC-VIEC-56, TC-HN-40 |
| FR-VIEC-55 | TC-VIEC-57 |
| FR-VIEC-56 | TC-VIEC-58 |
| FR-VIEC-57 | TC-VIEC-59 |
| FR-VIEC-58 | TC-VIEC-60 |
| FR-VIEC-59 | TC-VIEC-59 |
| FR-VIEC-60 | TC-VIEC-61 |
| FR-VIEC-61 | TC-VIEC-62 |
| FR-VIEC-62 | TC-VIEC-62, TC-VIEC-64, TC-VIEC-75 |
| FR-VIEC-63 | TC-VIEC-63, TC-VIEC-64 |
| FR-VIEC-64 | TC-VIEC-65 |
| FR-VIEC-65 | TC-VIEC-66 |
| FR-VIEC-66 | TC-VIEC-65, TC-VIEC-67 |
| FR-VIEC-67 | TC-VIEC-68, TC-VIEC-69, TC-VIEC-77 |
| FR-VIEC-68 | TC-VIEC-70 |
| FR-VIEC-69 | TC-VIEC-71 |
| FR-VIEC-70 | TC-VIEC-72, TC-VIEC-73 |
| FR-VIEC-71 | TC-VIEC-74, TC-VIEC-81 |
| FR-VIEC-72 | TC-VIEC-76, TC-VIEC-78, TC-VIEC-81 |
| FR-VIEC-73 | TC-VIEC-78 |
| FR-VIEC-74 | TC-VIEC-75 |
| FR-VIEC-75 | (bỏ, chuyển sang FR-HN-15 và FR-HN-16) |
| FR-VIEC-76 | TC-VIEC-82 |
| FR-BL-11 | TC-VIEC-03 |
| FR-BL-13 | TC-VIEC-18 |
| FR-BL-25 | TC-VIEC-03 |
| FR-HN-15 | TC-VIEC-21 |
| FR-CD-29 | TC-VIEC-11 |
| FR-CD-30 | TC-VIEC-11 |
