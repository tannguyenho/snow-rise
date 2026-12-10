# Test case nhóm Google Calendar

Cập nhật: 10/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#65), sửa ghi chú TC-GC-35 theo #23 (#83); sửa theo #24 (#95)

Test case cho [`features/lich-google.md`](../features/lich-google.md) và cho GC-01 đến GC-17 của [SRS mục 6](../SRS.md#6-tích-hợp-google-calendar), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #11, #19, [ADR-0003](../../adr/0003-ket-noi-google-calendar-tren-may-lich-rieng.md), [ADR-0027](../../adr/0027-vong-doi-lich-snow-rise.md).

Bước nào kiểm một điểm suy ra của `lich-google.md` mục 7 thì Ghi chú nêu số của điểm đó.

**Google giả.** Test Giao diện, Unit và Tích hợp dùng một Google giả chạy trên máy thay cho OAuth và Calendar API của Google (TEST-05, điểm 29). Google giả:

- có trang đồng ý giả: chọn tài khoản, bỏ tick từng scope, từ chối, đóng trang;
- giữ danh sách lịch (cờ `primary`, `selected`, màu) và sự kiện của từng tài khoản; test sửa được sự kiện như người dùng sửa bên Google, kèm `updated`;
- trả được lỗi theo kịch bản: `invalid_grant`, 403 do quyền bị thu hồi, 404 hay 410 cho một lịch, 5xx, 429;
- giả được **mất mạng** và **có mạng lại**;
- ghi lại mọi request app gửi, để test đếm và đọc lại.

Ba test Thủ công (TC-GC-05, TC-GC-31, và bước điện thoại của TC-GC-14) luôn dùng tài khoản thật.

**Mặc định riêng của file này** (khác khuôn mục 6): MAU-TRONG; "Đồng hồ: T3 08/12/2026 09:00"; Google Calendar **đã kết nối** với tài khoản Google giả `tk-a@example.com`, có ba lịch:

| Lịch | `selected` bên Google | Được chọn trong app |
|---|---|---|
| `tk-a@example.com` (lịch chính) | có | có |
| Công ty | có | có |
| Sinh nhật | không | không |

cùng lịch Snow Rise do app tạo (gọi là SR1). Mạng có. Test case ghi "chưa kết nối" thì phần kết nối ở trạng thái chưa kết nối, chưa có lịch Snow Rise.

Lịch tuần tham chiếu: T2 07/12, T3 08/12 (hôm nay), T4 09/12, T5 10/12, T6 11/12, T7 12/12, CN 13/12/2026. Giờ của timebox và sự kiện ghi `bắt đầu–kết thúc`. "Mục Lịch" là mục Lịch trong Cài đặt; "phần kết nối" là phần kết nối Google của mục đó.

---

## 1. Kết nối

#### TC-GC-01 · Kết nối lần đầu từ mục Lịch

| | |
|---|---|
| Truy về | FR-GC-01, FR-GC-03, FR-GC-04, FR-GC-06, FR-GC-12, GC-01, GC-02, GC-10 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa kết nối |
| Dữ liệu | Việc A "Viết báo cáo" xếp 08/12, timebox đã đặt 10:00–11:00. Việc B "Đọc tài liệu" xếp T4 09/12, Kế hoạch 30p, chưa có timebox. Việc C "Họp sáng" xếp 08/12, timebox đã đặt 08:00–08:30. Lịch Công ty có sự kiện "Họp khách" 09/12 14:00–15:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt, mục Lịch | Phần lịch làm việc ở trên, phần kết nối ở dưới, chỉ có nút "Kết nối Google Calendar". Không có mục "Google Calendar" riêng |
| 2 | Bấm "Kết nối Google Calendar" | Trang đồng ý của Google giả mở trong trình duyệt mặc định, không mở trong cửa sổ app, có bước chọn tài khoản. Phần kết nối ghi "Đang chờ trình duyệt…" kèm Huỷ. Request có `prompt=select_account`, `code_challenge_method=S256`, redirect tới `http://127.0.0.1:<cổng>`, đúng ba scope của GC-03 |
| 3 | Đồng hồ chạy thêm 10 phút | Phần kết nối vẫn "Đang chờ trình duyệt…" |
| 4 | Chọn `tk-a@example.com`, đồng ý đủ ba scope | Phần kết nối ngay lập tức: tên `tk-a@example.com`, "Ngắt kết nối", "Đồng bộ ngay" đang xoay, danh sách `tk-a@example.com` (chọn), Công ty (chọn), Sinh nhật (không chọn); không có dòng Snow Rise, không có "Đồng bộ lúc…" |
| 5 | Chờ nút thôi xoay | Trên Google giả có lịch "Snow Rise" mới; trong đó một sự kiện "Viết báo cáo" 08/12 10:00–11:00, không có ghi chú. Không có sự kiện cho C (đã qua) hay B (không có timebox đã đặt) |
| 6 | Mở màn Lịch, kiểu xem Tuần | "Họp khách" hiện ở 09/12 14:00–15:00. Block A không bị vẽ thêm lần nữa thành sự kiện Google |

Ghi chú: bước 5 theo GC-11 ("không ghi bù") và FR-BL-29 (timebox tạm không ghi).

#### TC-GC-02 · Menu `Hiện lịch` mở phần kết nối

| | |
|---|---|
| Truy về | FR-GC-02 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa kết nối. Màn Hôm nay đang mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lịch, mở menu `Hiện lịch` | Snow Rise, `Việc đã hoàn thành`; dòng cuối `Kết nối Google Calendar…` |
| 2 | Bấm `Kết nối Google Calendar…` | Cài đặt mở ở mục Lịch, cuộn tới phần kết nối; nút "Kết nối Google Calendar" thấy được không cần cuộn |
| 3 | Kết nối như TC-GC-01 bước 2–4. Mở màn Lịch, mở menu `Hiện lịch` ở header | Snow Rise, `tk-a@example.com`, Công ty, `Việc đã hoàn thành`; dòng cuối `Quản lý lịch…`. Không có Sinh nhật |
| 4 | Bấm `Quản lý lịch…` | Cài đặt mở ở mục Lịch, cuộn tới phần kết nối |

#### TC-GC-03 · Huỷ, thoát app, từ chối và đổi mã thất bại

| | |
|---|---|
| Truy về | FR-GC-03, GC-02 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa kết nối |
| Ghi chú | Bước 3: điểm 4. Bước 5: điểm 22 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Kết nối Google Calendar", rồi Huỷ | Phần kết nối về nút "Kết nối Google Calendar", không có chữ nào khác |
| 2 | Đi tiếp trên trang đồng ý đã mở, đồng ý | App không nhận; vẫn chưa kết nối; không có lịch Snow Rise trên Google giả |
| 3 | Bấm kết nối lại, khi đang chờ thì thoát hẳn app từ khay; mở lại app, mở mục Lịch | Chưa kết nối, nút "Kết nối Google Calendar" |
| 4 | Bấm kết nối, bấm Từ chối trên trang đồng ý | Phần kết nối về nút kết nối, không có chữ nào |
| 5 | Bấm kết nối; Google giả đặt mất mạng ngay sau khi người dùng đồng ý | Phần kết nối về nút kết nối, không có chữ nào. Credential Manager không có mục của Snow Rise |
| 6 | Vẫn mất mạng, bấm "Kết nối Google Calendar" | Nút bấm được; trình duyệt mở, phần kết nối thành "Đang chờ trình duyệt…" |

#### TC-GC-04 · Bỏ tick một scope thì lỗi kết nối, kết nối lại cấp đủ thì chạy

| | |
|---|---|
| Truy về | FR-GC-05, FR-GC-22, FR-GC-23, GC-02 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa kết nối |
| Dữ liệu | Việc A xếp 08/12, timebox đã đặt 10:00–11:00 |
| Ghi chú | Bước 2: điểm 2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm kết nối, chọn `tk-a@example.com`, bỏ tick `calendar.app.created`, đồng ý | Phần kết nối: `tk-a@example.com`, "Ngắt kết nối", "Lỗi kết nối", "Kết nối lại"; không có danh sách lịch, không có "Đồng bộ ngay" |
| 2 | Xem Google giả và Credential Manager | Không có lịch Snow Rise, không có sự kiện nào được tạo, không có request đọc sự kiện. Không có request thu hồi token; Credential Manager vẫn có token |
| 3 | Mở màn Lịch | Dòng báo đầu lịch "Thiếu quyền truy cập lịch" kèm "Kết nối lại". Không có toast, không có thông báo Windows |
| 4 | Bấm "Kết nối lại" ở dòng báo | Trang đồng ý xin lại đủ ba scope |
| 5 | Đồng ý đủ ba scope | Dòng báo biến mất. Phần kết nối thành đã kết nối, có danh sách lịch: `tk-a@example.com` và Công ty được chọn theo cờ `selected` (điểm 33). Lịch Snow Rise được tạo, có sự kiện của A |
| 6 | Ngắt kết nối. Bấm kết nối, chọn `tk-a@example.com`, bỏ tick `calendar.calendarlist.readonly`, đồng ý | Lỗi kết nối, câu "Thiếu quyền truy cập lịch"; phần kết nối không có tên tài khoản (điểm 31) |

#### TC-GC-05 · Kết nối với tài khoản Google thật

| | |
|---|---|
| Truy về | FR-GC-03, FR-GC-04, GC-02, GC-03, GC-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài. Chưa kết nối. Trình duyệt mặc định đang đăng nhập sẵn một tài khoản Google; có thêm một tài khoản test thứ hai |
| Ghi chú | Thủ công vì cần màn chọn tài khoản và màn "chưa xác minh" thật của Google. Token chỉ nằm trong Credential Manager: TC-SRS-18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Kết nối Google Calendar" | Trình duyệt mặc định mở trang của Google và hiện màn chọn tài khoản, dù đã đăng nhập sẵn |
| 2 | Chọn tài khoản test thứ hai | Có màn "Google chưa xác minh ứng dụng này". App không có dòng nhắc nào trước đó |
| 3 | Đi tiếp tới màn đồng ý | Màn liệt kê đúng ba quyền: xem danh sách lịch, xem sự kiện, tạo lịch phụ và quản lý sự kiện trên lịch đó; không có quyền sửa lịch khác |
| 4 | Đồng ý | Tên tài khoản là tên lịch chính của tài khoản test thứ hai (email). Trang Google Calendar trên web của tài khoản đó có lịch "Snow Rise" |

#### TC-GC-06 · Tài khoản có sẵn một lịch "Snow Rise" cũ

| | |
|---|---|
| Truy về | FR-GC-06, FR-GC-07 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa kết nối. Tài khoản `tk-a@example.com` trên Google giả có thêm lịch "Snow Rise" (gọi là SR0) với hai sự kiện cũ, `selected` có |
| Ghi chú | Bước 1: điểm 30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kết nối với `tk-a@example.com` | App tạo lịch Snow Rise mới (SR1), không dùng SR0. Danh sách lịch có một dòng "Snow Rise" (là SR0), không được chọn dù `selected` bên Google là có |
| 2 | Mở màn Lịch | Hai sự kiện của SR0 không hiện |
| 3 | Chọn dòng "Snow Rise" trong danh sách | Hai sự kiện của SR0 hiện như sự kiện Google; menu `Hiện lịch` có thêm một dòng "Snow Rise" ngoài mục Snow Rise của timebox |

## 2. Chọn lịch

#### TC-GC-07 · Bật và tắt một lịch

| | |
|---|---|
| Truy về | FR-GC-07, GC-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Dữ liệu | Lịch Sinh nhật có "Sinh nhật mẹ" 08/12 cả ngày. Lịch Công ty có "Họp khách" 08/12 14:00–15:00. Việc B "Đọc tài liệu" xếp 08/12, Kế hoạch 30p, chưa có timebox; việc khác của 08/12 không có |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lịch ở Hôm nay | "Họp khách" 14:00–15:00; khối tạm B 09:00–09:30 |
| 2 | Mở mục Lịch, chọn Sinh nhật | App gửi request đọc sự kiện của Sinh nhật ngay, không đợi 5 phút. "Sinh nhật mẹ" hiện ở dải trên cùng; menu `Hiện lịch` có dòng Sinh nhật, đang bật |
| 3 | Bỏ chọn Công ty | Bản sao sự kiện của Công ty bị xoá khỏi DB; "Họp khách" không còn trên lịch; menu `Hiện lịch` không còn dòng Công ty |
| 4 | Đồng hồ tới 14:00 | Khối tạm B 14:00–14:30: 14:00 không còn là giờ bận |

#### TC-GC-08 · Lịch mới và lịch biến mất bên Google

| | |
|---|---|
| Truy về | FR-GC-08, GC-06 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Lịch Công ty có "Họp khách" 08/12 14:00–15:00, màu riêng của sự kiện là đỏ; màu lịch Công ty là xanh. Lịch Công ty có "Ăn trưa" 12:00–13:00, không có màu riêng |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, kiểu xem Ngày | "Họp khách" màu đỏ, "Ăn trưa" màu xanh |
| 2 | Trên Google giả, thêm lịch "Thể thao" `selected` có, có một sự kiện 08/12. Bấm "Đồng bộ ngay" | Mục Lịch có dòng Thể thao, không được chọn. Sự kiện của Thể thao không hiện; menu `Hiện lịch` không có Thể thao |
| 3 | Trên Google giả, huỷ theo dõi lịch Công ty. Bấm "Đồng bộ ngay" | Công ty không còn trong danh sách lịch hay menu `Hiện lịch`; "Họp khách", "Ăn trưa" không còn; bản sao của Công ty bị xoá khỏi DB. Không có toast, dòng báo hay thông báo nào |
| 4 | Theo dõi lại Công ty trên Google giả. Bấm "Đồng bộ ngay" | Công ty có lại trong danh sách, không được chọn |

#### TC-GC-09 · Đổi lựa chọn lịch khi offline

| | |
|---|---|
| Truy về | FR-GC-07 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Như TC-GC-07. Google giả mất mạng |
| Ghi chú | Điểm 23 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở mục Lịch, chọn Sinh nhật | Ô chọn đổi được. Không có sự kiện nào của Sinh nhật, không có báo lỗi |
| 2 | Bỏ chọn Công ty | "Họp khách" biến mất ngay; bản sao của Công ty bị xoá |
| 3 | Google giả có mạng lại | App chạy một lượt; "Sinh nhật mẹ" hiện. Công ty vẫn không được chọn |

## 3. Lượt kéo và sự kiện ngoài

#### TC-GC-10 · Khi nào app kéo về

| | |
|---|---|
| Truy về | FR-GC-09, GC-07 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | App đã thoát |
| Ghi chú | Bước 7: điểm 13 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm "Họp A" 08/12 15:00–16:00 vào lịch Công ty trên Google giả. Mở app | Một lượt chạy khi mở; "Họp A" hiện ở tab Lịch |
| 2 | Thêm "Họp B" 16:00–16:30. Đồng hồ chạy thêm 4 phút | "Họp B" chưa hiện |
| 3 | Đồng hồ chạy tới phút thứ 5 kể từ lượt trước | Có lượt mới; "Họp B" hiện |
| 4 | Đóng cửa sổ xuống khay, thêm "Họp C". Đồng hồ chạy thêm 5 phút | Google giả nhận request đọc sự kiện trong lúc app ở khay |
| 5 | Thêm "Họp D". Mở lại cửa sổ từ khay | Có lượt ngay khi cửa sổ hiện; "Họp D" hiện |
| 6 | Google giả mất mạng, thêm "Họp E", rồi có mạng lại | Có lượt ngay khi có mạng lại; "Họp E" hiện |
| 7 | Google giả trả chậm 10 giây. Bấm "Đồng bộ ngay", rồi bấm thêm hai lần trong lúc nút đang xoay | Icon nút xoay, không có chữ. Google giả chỉ nhận một lượt: một request đọc danh sách lịch |

#### TC-GC-11 · Offline, 5xx, 429 và mạng đứt giữa lượt không phải lỗi kết nối

| | |
|---|---|
| Truy về | FR-GC-09, FR-GC-14, FR-GC-21, GC-05, GC-07 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp 08/12, timebox đã đặt 10:00–11:00 đã có sự kiện trên SR1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Google giả mất mạng. Mở mục Lịch | "Đồng bộ ngay" bị disable. Không có chữ báo offline |
| 2 | Đồng hồ chạy thêm 5 phút | Không có lượt nào; không có toast, dòng báo hay thông báo |
| 3 | Có mạng lại. Google giả trả 503 cho mọi request. Kéo A sang 10:30 | Không có lỗi kết nối: mục Lịch vẫn có "Đồng bộ ngay", lịch không có dòng báo. Block A có ↻ |
| 4 | Google giả trả 429. Bấm "Đồng bộ ngay" | Lượt dừng, không báo; ↻ vẫn trên A |
| 5 | Google giả trả bình thường, nhưng mất mạng sau request đầu của lượt. Bấm "Đồng bộ ngay" | Lượt dừng, không báo; ↻ vẫn trên A |
| 6 | Mạng bình thường. Bấm "Đồng bộ ngay" | Sự kiện của A trên SR1 thành 10:30–11:30; ↻ biến mất |

#### TC-GC-12 · Bản sao sự kiện: phạm vi, sự kiện lặp, dữ liệu dẫn xuất

| | |
|---|---|
| Truy về | FR-GC-10, GC-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Lịch Công ty: "Họp tuần" lặp mỗi Thứ Hai từ 05/10/2026, không kết thúc; "Họp cũ" 30/10/2026 09:00–10:00; "Họp xa" 02/04/2027 09:00–10:00 |
| Ghi chú | Ngày ngoài phạm vi khi offline: TC-BL-28 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy một lượt | Bản sao có "Họp tuần" bung thành từng lần, từ T2 02/11/2026 tới T2 29/03/2027; không có lần trước 01/11/2026 hay sau 31/03/2027. Không có "Họp cũ", "Họp xa" |
| 2 | Đọc bản ghi của một lần "Họp tuần" trong DB | Có UUID riêng; nguồn Google và ID ngoài ở trường riêng, không làm khoá |
| 3 | Xuất dữ liệu ra file JSON | File không có sự kiện ngoài nào |
| 4 | Google giả mất mạng. Mở app lại, mở màn Lịch tuần 07–13/12 | Lần "Họp tuần" T2 07/12 vẫn hiện |
| 5 | Có mạng. Xem tháng 04/2027 | App tải sự kiện của tháng đó; "Họp xa" hiện |

#### TC-GC-13 · Giờ bận

| | |
|---|---|
| Truy về | FR-GC-11, GC-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Agent giả (khuôn mục 10) |
| Dữ liệu | Ngày T4 09/12, lịch `tk-a@example.com`: "Nghỉ phép" cả ngày; "Họp đã từ chối" 09:00–10:00 (mình từ chối); "Giờ rảnh" 10:00–11:00 (`transparent`); "Làm ở nhà" 11:00–12:00 (`workingLocation`); "Vắng mặt" 13:00–14:00 (`outOfOffice`). Lịch Công ty: "Họp khách" 14:00–15:00. Việc B "Đọc tài liệu" xếp 09/12, Kế hoạch 60p; việc C "Soạn đề xuất" xếp 09/12, Kế hoạch 60p; thứ tự B, C. Series S "Tập thể dục" hằng ngày, "Vào lúc" 14:00, 30p |
| Ghi chú | Thay ghi chú "test của #19" ở TC-HN-28 và TC-VIEC-36 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, kiểu xem Ngày, 09/12 | Không có "Họp đã từ chối". Khối tạm B 09:00–10:00, C 10:00–11:00: "Nghỉ phép", "Giờ rảnh", "Làm ở nhà" không chặn giờ |
| 2 | Ở màn Bảng, cột 09/12: kéo B ra sau C, thêm việc D Kế hoạch 150p cuối cột. Về màn Lịch, kiểu xem Ngày, 09/12 | Khối tạm C 09:00–10:00, B 10:00–11:00, D 15:00–17:30 (11:00–13:00 chỉ 120p; 13:00–14:00 "Vắng mặt" và 14:00–15:00 "Họp khách" là bận) |
| 3 | Tắt Công ty trong menu `Hiện lịch` | "Họp khách" ẩn; khối tạm D vẫn 15:00–17:30 |
| 4 | Agent giả `update_tasks` đặt timebox cho D vào 14:00–16:30 | Trả `overlaps_busy` (FR-AG-28); D không có timebox đã đặt |
| 5 | Xem lần 09/12 của S | Timebox đã đặt 14:00–14:30, chồng "Họp khách". Trên SR1 có sự kiện "Tập thể dục" 09/12 14:00–14:30 |

## 4. Ghi timebox

#### TC-GC-14 · Timebox đã đặt lên lịch Snow Rise ngay sau khi đặt

| | |
|---|---|
| Truy về | FR-GC-12, FR-GC-14, GC-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A "Viết báo cáo" xếp T4 09/12, Kế hoạch 60p, ghi chú "nháp v2", channel Công việc, hai subtask. Việc B xếp 09/12, Kế hoạch 30p, chưa có timebox. Series S "Họp tuần" lặp mỗi Thứ Ba, "Vào lúc" 08:00, 30p; lần 22/12 đã sinh, lần 29/12 là lần dự kiến |
| Ghi chú | Bước 6 chạy tay một lần với tài khoản thật, xem trên điện thoại. Bước 5: điểm 12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, Tuần. Kéo A vào 09/12 10:00 | Khoảng 2 giây sau khi thả, SR1 có sự kiện "Viết báo cáo" 09/12 10:00–11:00; sự kiện không có mô tả, màu hay trường nào khác ngoài tiêu đề và giờ. Không có lượt nào chạy (Google giả không nhận request đọc danh sách lịch). Block A không có ↻ |
| 2 | Kéo thân A sang 13:00; co mép dưới tới 14:30 | Sự kiện thành 13:00–14:30 |
| 3 | Xem SR1 | Không có sự kiện cho khối tạm B |
| 4 | Xem tuần 21–27/12 và 28/12–03/01 | Lần 22/12 và lần dự kiến 29/12 của S đều vẽ block đặc 08:00–08:30. SR1 có sự kiện "Họp tuần" 22/12 08:00–08:30, không có sự kiện nào ngày 29/12 |
| 5 | Mở Chi tiết A, đổi tiêu đề thành "Báo cáo quý" | Sự kiện trên SR1 đổi tiêu đề thành "Báo cáo quý" |
| 6 | (Thủ công) Mở Google Calendar trên điện thoại của tài khoản test | Lịch "Snow Rise" có "Báo cáo quý" 09/12 13:00–14:30 |

#### TC-GC-15 · Timebox đang diễn ra, đã qua, và ngày đã qua

| | |
|---|---|
| Truy về | FR-GC-12, GC-11 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Chưa kết nối. Đồng hồ: T3 08/12/2026 10:15 |
| Dữ liệu | Việc A xếp 08/12, Kế hoạch 30p, timebox đã đặt 10:00–10:30. Việc B xếp 08/12, timebox đã đặt 14:00–15:00. Việc C xếp 08/12, Kế hoạch 30p, chưa có timebox. Việc G xếp 08/12, timebox đã đặt 08:00–09:00 |
| Ghi chú | Điểm 10, 11. Bước 4: timebox đã qua chưa có sự kiện, kéo thành chưa diễn ra thì được ghi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kết nối với `tk-a@example.com` | Lịch Snow Rise mới (SR1) có sự kiện của A 10:00–10:30 (đang diễn ra là chưa diễn ra) và của B 14:00–15:00; không có của G (đã qua) |
| 2 | Bấm ▶ trên A. Đồng hồ tới 10:42 | Timebox A dài tới 10:45 (FR-BL-32); sự kiện của A thành 10:00–10:45 |
| 3 | Bấm ⏸. Mở màn Lịch, Tuần; kéo khối tạm của C ở 08/12 thả vào 07/12 09:00 | C thành Hoàn thành ở 07/12, timebox 09:00–09:30. SR1 không có sự kiện nào cho C |
| 4 | Kéo timebox 07/12 09:00–09:30 của C sang T4 09/12 09:00 | C thành chưa xong ở 09/12 (FR-BL-13); SR1 có sự kiện của C 09/12 09:00–09:30 |
| 5 | Kéo thân timebox B sang 07/12 15:00 | B thành Hoàn thành ở 07/12, timebox 15:00–16:00. Sự kiện của B trên SR1 thành 07/12 15:00–16:00, không bị xoá |

#### TC-GC-16 · Gỡ, xoá, khôi phục và hoàn tác kéo theo sự kiện

| | |
|---|---|
| Truy về | FR-GC-13, GC-11 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Agent giả (khuôn mục 10) |
| Dữ liệu | Mọi việc xếp T4 09/12, mỗi việc một timebox đã có sự kiện trên SR1: A 09:00–10:00, B 10:00–11:00, C 11:00–12:00, D 13:00–14:00. Việc E xếp 08/12, timebox đã qua 07:00–08:00 có sự kiện. Việc F "Gửi email" xếp 08/12, Kế hoạch 30p, chưa có timebox |
| Ghi chú | Thay ghi chú "kiểm ở test của nhóm Google Calendar (#19)" của TC-AG-30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn block A, bấm Delete | Sự kiện của A bị xoá khỏi SR1 |
| 2 | Bấm Hoàn tác trên toast | Timebox A trở lại; SR1 có lại sự kiện 09:00–10:00 |
| 3 | Kéo B sang T5 10/12 ở Bảng | Timebox B bị gỡ; sự kiện của B bị xoá |
| 4 | Chuyển C vào thùng rác | Sự kiện của C bị xoá; timebox C vẫn có trong dữ liệu của C |
| 5 | Khôi phục C | SR1 có lại sự kiện 11:00–12:00 |
| 6 | Agent giả, một lượt: dời D sang 10/12 | Sự kiện của D bị xoá |
| 7 | Hoàn tác dòng D ở khối Đã thay đổi | D về 09/12 với timebox 13:00–14:00; SR1 có lại sự kiện |
| 8 | Đánh dấu xong E | Sự kiện của E 07:00–08:00 vẫn còn trên SR1 |
| 9 | Đánh dấu xong F; ở tab Lịch của Hôm nay, kéo F từ nhóm đã xong thả vào 16:00 | F vẫn xong, thời điểm hoàn thành không đổi, có timebox 08/12 16:00–16:30; SR1 có sự kiện "Gửi email" 16:00–16:30 |

Ghi chú: bước 9 theo điểm 7 và FR-BL-24. Bước 8: timebox đã qua giữ lại thì sự kiện giữ (GC-11).

#### TC-GC-17 · Gộp các thay đổi trong 2 giây

| | |
|---|---|
| Truy về | FR-GC-14 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp T4 09/12, timebox đã đặt 10:00–11:00 có sự kiện trên SR1 |
| Ghi chú | Điểm 1, 14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trong 1 giây, kéo thân A sang 10:30, rồi 11:00, rồi 11:30 | Trong 1 giây đó Google giả chưa nhận request ghi nào; block A không có ↻ |
| 2 | Chờ 2 giây sau thao tác cuối | Google giả nhận đúng một request sửa sự kiện của A, giờ 11:30–12:30, và không nhận request đọc danh sách lịch nào: lần đẩy ngay không phải một lượt |

## 5. Timebox chưa đồng bộ

#### TC-GC-18 · Đổi khi offline thì có ↻, có mạng lại thì tự đẩy

| | |
|---|---|
| Truy về | FR-GC-14, FR-GC-15, GC-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp 08/12, timebox đã đặt 14:00–15:00 có sự kiện trên SR1. Việc B "Đọc tài liệu" xếp 08/12, Kế hoạch 30p, chưa có timebox. Google giả mất mạng |
| Ghi chú | Bước 4: điểm 17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, kiểu xem Ngày; kéo thân A sang 15:00 | Kéo được, không có báo lỗi. Block A có ↻ ở góc trên phải |
| 2 | Đổi kiểu xem sang 5 ngày, Tuần; mở tab Lịch ở màn Hôm nay | Block A có ↻ ở mọi chỗ |
| 3 | Đổi kiểu xem sang Tháng | Dòng của A trong ô 08/12 không có ↻ |
| 4 | Bấm Bắt đầu trên B (mở màn Tập trung), rê chuột vào mép phải | Lịch mép phải có block A, không có ↻ |
| 5 | Thoát màn Tập trung; dừng timer. Google giả có mạng lại | App chạy một lượt; sự kiện của A trên SR1 thành 15:00–16:00; ↻ biến mất |

#### TC-GC-19 · Bấm ↻

| | |
|---|---|
| Truy về | FR-GC-16, GC-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A, B xếp T4 09/12, timebox đã đặt A 10:00–11:00, B 14:00–15:00, cả hai chưa đồng bộ (đổi lúc offline). Mạng có, Google giả trả chậm 5 giây |
| Ghi chú | Bước 1, 2, 3: điểm 16. Bước 6: điểm 14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, Tuần. Bấm ↻ trên A | Một lượt chạy: Google giả nhận request đọc danh sách lịch. ↻ trên A và trên B cùng xoay. Chi tiết việc không mở; block A không thành đang chọn |
| 2 | Bấm Delete | Không có gì xảy ra: không block nào đang chọn |
| 3 | Nhấn chuột ở ↻ của B, rê xuống 2 giờ rồi thả | Block B không di chuyển; timebox B vẫn 14:00–15:00 |
| 4 | Chờ lượt xong | SR1 có sự kiện đúng giờ của A và B; cả hai ↻ biến mất |
| 5 | Google giả mất mạng; kéo A sang 10:30; bấm ↻ trên A | Lượt bị bỏ qua; ↻ nằm lại trên A, không xoay. Không có báo lỗi |
| 6 | Có mạng lại | Lượt chạy, ↻ trên A xoay rồi biến mất khi đẩy xong; không có lúc nào ↻ bị ẩn trong khi A còn chưa đẩy được |

#### TC-GC-20 · ↻ trên block nhỏ, nhãn trình đọc màn hình, khi chưa kết nối

| | |
|---|---|
| Truy về | FR-GC-15, A11Y-05 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp T4 09/12, timebox đã đặt 10:00–10:05, chưa đồng bộ. Việc B, C xếp 09/12, timebox 14:00–15:00 cả hai, B chưa đồng bộ |
| Ghi chú | Bước 1: điểm 15 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, kiểu xem Tuần, 100% | Block A không hiện giờ, không hiện tiêu đề; ↻ vẫn hiện |
| 2 | Xem B và C | Hai block chia cột; ↻ ở góc trên phải của B, C không có ↻ |
| 3 | Đọc cây trợ năng của ↻ trên B | Là nút, nhãn "Đồng bộ lại". Không có tooltip khi hover |
| 4 | Ngắt kết nối. Kéo B sang 15:00 | Không có ↻ nào trên lịch |

#### TC-GC-21 · Gỡ timebox khi offline thì sự kiện được xoá sau

| | |
|---|---|
| Truy về | FR-GC-14 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Dữ liệu | Việc A xếp T4 09/12, timebox đã đặt 10:00–11:00 có sự kiện. Việc B xếp 09/12, timebox 14:00–15:00 có sự kiện. Google giả mất mạng |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gỡ timebox A; chuyển B vào thùng rác | Hai thao tác xong ngay, không báo lỗi. SR1 vẫn còn hai sự kiện |
| 2 | Có mạng lại | Lượt kế tiếp xoá cả hai sự kiện khỏi SR1. Trong DB không còn cờ "cần đẩy" nào |

## 6. Sửa bên Google

#### TC-GC-22 · Đổi giờ và đổi ngày bên Google

| | |
|---|---|
| Truy về | FR-GC-17, FR-GC-20, GC-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 11:00 |
| Dữ liệu | Việc A "Viết báo cáo" xếp T4 09/12, Kế hoạch 60p, timebox đã đặt 09/12 10:00–11:00 và 15:00–16:00, cả hai có sự kiện. Việc B xếp 08/12, Kế hoạch 30p, timebox 14:00–14:30 có sự kiện |
| Ghi chú | Thay ghi chú "kiểm ở test của #19" của TC-VIEC-74. Bước 3: điểm 18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trên Google giả, đổi sự kiện 10:00–11:00 của A thành 09/12 08:00–09:30. Bấm "Đồng bộ ngay" | Timebox A thành 08:00–09:30. Kế hoạch A vẫn 60p. Nhật ký A có dòng đổi timebox, tác nhân hệ thống, nguồn Google Calendar. Không có toast |
| 2 | Bấm Ctrl+Z | Không hoàn tác thay đổi từ Google |
| 3 | Trên Google giả, chuyển sự kiện 08:00–09:30 của A sang T6 11/12 09:00–10:30. Bấm "Đồng bộ ngay" | A có ngày dự định 11/12, timebox 11/12 09:00–10:30. Timebox 09/12 15:00–16:00 bị gỡ và sự kiện của nó bị xoá khỏi SR1. Nhật ký ghi dời việc, tác nhân hệ thống. Không có toast |
| 4 | Trên Google giả, chuyển sự kiện của B sang 08/12 10:00–10:30 (đã qua trong hôm nay). Bấm "Đồng bộ ngay" | Timebox B thành 10:00–10:30; B vẫn chưa xong |

#### TC-GC-23 · Xoá sự kiện và đổi tiêu đề bên Google

| | |
|---|---|
| Truy về | FR-GC-18, GC-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A "Viết báo cáo" xếp T4 09/12, timebox 10:00–11:00 có sự kiện. Việc B "Đọc tài liệu" xếp 09/12, timebox 14:00–15:00 có sự kiện |
| Ghi chú | Bước 2: điểm 20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trên Google giả, xoá sự kiện của A. Bấm "Đồng bộ ngay" | Timebox A bị gỡ; A vẫn xếp 09/12; A có khối tạm. Nhật ký A ghi gỡ timebox, tác nhân hệ thống |
| 2 | Trên Google giả, đổi tiêu đề sự kiện của B thành "Đọc sách" và thêm mô tả. Bấm "Đồng bộ ngay" | Tiêu đề B trong app vẫn "Đọc tài liệu". Khi lượt xong, sự kiện trên SR1 có lại tiêu đề "Đọc tài liệu", không còn mô tả. Block B không có ↻ lúc nào |

#### TC-GC-24 · Sửa bên Google dính tới ngày đã qua

| | |
|---|---|
| Truy về | FR-GC-19, GC-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 11:00 |
| Dữ liệu | Việc A xếp T4 09/12, timebox 10:00–11:00 có sự kiện. Việc B xếp 08/12, timebox đã qua 08:00–09:00 có sự kiện. Việc C xếp 08/12, timebox đã qua 09:00–10:00 có sự kiện |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trên Google giả, chuyển sự kiện của A sang T2 07/12 10:00–11:00. Bấm "Đồng bộ ngay" | A vẫn xếp 09/12, chưa xong, timebox 09/12 10:00–11:00. Khi lượt xong, sự kiện trên SR1 về lại 09/12 10:00–11:00. Không có toast |
| 2 | Trên Google giả, đổi sự kiện của B sang 08/12 16:00–17:00. Bấm "Đồng bộ ngay" | Timebox B vẫn 08:00–09:00; sự kiện về lại 08:00–09:00 |
| 3 | Trên Google giả, xoá sự kiện của C. Bấm "Đồng bộ ngay" | Timebox C vẫn 09:00–10:00, chỉ mất liên kết (không còn ID sự kiện). SR1 không có sự kiện mới cho C |
| 4 | Bấm "Đồng bộ ngay" thêm một lần | SR1 vẫn không có sự kiện cho C |

#### TC-GC-25 · Hai bên cùng sửa: lần sửa sau cùng thắng

| | |
|---|---|
| Truy về | FR-GC-20, FR-GC-19, GC-12 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Dữ liệu | Timebox A 09/12 10:00–11:00, có sự kiện; lượt trước chạy lúc 09:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Google giả mất mạng. 09:01 người dùng kéo A sang 13:00 (`updated_at` 09:01). 09:02 sự kiện bên Google đổi sang 15:00 (`updated` 09:02). Có mạng, chạy lượt | Timebox A thành 15:00–16:00; sự kiện giữ 15:00–16:00; không còn cờ "cần đẩy" |
| 2 | Làm lại với thứ tự ngược: 09:01 bên Google sang 15:00, 09:02 người dùng kéo sang 13:00 | Timebox A giữ 13:00–14:00; sự kiện thành 13:00–14:00 |
| 3 | Timebox B 08/12 07:00–08:00 (đã qua), có sự kiện. 09:01 người dùng sửa ghi chú việc B (không đổi timebox); 09:02 sự kiện của B bên Google đổi sang 16:00. Chạy lượt | Timebox B giữ 07:00–08:00; sự kiện về lại 07:00–08:00, dù sửa bên Google là sau cùng (luật FR-GC-19 đứng trước) |

#### TC-GC-26 · Sự kiện của việc đã xong chuyển sang ngày khác

| | |
|---|---|
| Truy về | FR-GC-17 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 11:00 |
| Dữ liệu | Việc A xếp 08/12, đã xong lúc 10:00, có thêm timebox 08/12 16:00–17:00 (thả vào sau khi xong) có sự kiện |
| Ghi chú | Điểm 19 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trên Google giả, đổi sự kiện của A sang 08/12 17:00–18:00. Bấm "Đồng bộ ngay" | Timebox A thành 17:00–18:00; A vẫn xong, thời điểm hoàn thành 10:00 |
| 2 | Trên Google giả, chuyển sự kiện sang T4 09/12 09:00–10:00. Bấm "Đồng bộ ngay" | A thành chưa xong (Đã xếp) ở 09/12, timebox 09/12 09:00–10:00 |

## 7. Lỗi kết nối và kết nối lại

#### TC-GC-27 · Token chết: dòng báo, app vẫn dùng được, kết nối lại

| | |
|---|---|
| Truy về | FR-GC-21, FR-GC-22, FR-GC-16, FR-GC-23, GC-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Agent giả (khuôn mục 10) |
| Dữ liệu | Lịch Công ty có "Họp khách" 08/12 14:00–15:00. Việc A xếp 08/12, timebox 10:00–11:00 có sự kiện. Việc D xếp 08/12, Kế hoạch 60p, chưa có timebox |
| Ghi chú | Bước 2: điểm 21. Bước 4: điểm 28 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Google giả trả `invalid_grant`. Bấm "Đồng bộ ngay" | Mục Lịch: `tk-a@example.com`, "Ngắt kết nối", "Lỗi kết nối", "Kết nối lại"; không còn "Đồng bộ ngay" và danh sách lịch. Không có toast, không có thông báo Windows |
| 2 | Mở màn Lịch ở từng kiểu xem Ngày, 5 ngày, Tuần, Tháng; mở tab Lịch ở Hôm nay, Bảng, Lưu trữ | Mỗi chỗ có dòng báo đầu lịch "Lỗi kết nối Google Calendar" kèm "Kết nối lại", không có nút đóng |
| 3 | Xem lịch 08/12 | "Họp khách" 14:00–15:00 vẫn hiện, màu lịch Công ty |
| 4 | Mở menu `Hiện lịch` | Vẫn có `tk-a@example.com`, Công ty; dòng cuối `Quản lý lịch…` |
| 5 | Agent giả `update_tasks` đặt timebox cho D vào 14:00–15:00 | Trả `overlaps_busy` (FR-AG-28); D không có timebox đã đặt |
| 6 | Kéo A sang 11:00 | Kéo được. Block A có ↻. Google giả không nhận request nào |
| 7 | Đồng hồ chạy thêm 5 phút | Không có lượt nào |
| 8 | Bấm ↻ trên A | Trang đồng ý mở như kết nối; dòng báo vẫn nằm trên lịch |
| 9 | Chọn `tk-a@example.com`, đồng ý đủ ba scope | Dòng báo biến mất. App dùng tiếp SR1 (không tạo lịch mới); sự kiện của A thành 11:00–12:00; ↻ biến mất. Lựa chọn lịch giữ nguyên |

#### TC-GC-28 · Quyền bị thu hồi, kết nối lại mà lịch cũ không còn truy cập được

| | |
|---|---|
| Truy về | FR-GC-21, FR-GC-23, GC-05, GC-16 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp T4 09/12, timebox 10:00–11:00 có sự kiện. Việc B xếp 08/12, timebox đã qua 07:00–08:00 có sự kiện |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Google giả trả 403 do quyền bị thu hồi. Bấm "Đồng bộ ngay" | Lỗi kết nối như TC-GC-27 bước 1 |
| 2 | Google giả đặt: tài khoản không còn truy cập SR1 (404). Bấm "Kết nối lại", chọn `tk-a@example.com`, đồng ý | App tạo lịch Snow Rise mới (SR2), ghi sự kiện của A 09/12 10:00–11:00 vào SR2. Không ghi sự kiện cho B. Không có báo gì |
| 3 | Mở mục Lịch | Danh sách không có SR2. SR1 không có trong danh sách (không còn truy cập được) |

#### TC-GC-29 · Kết nối lại bị huỷ hay từ chối; hai dòng báo cùng hiện

| | |
|---|---|
| Truy về | FR-GC-22, FR-GC-23 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Kết nối đang lỗi kết nối (`invalid_grant`) |
| Ghi chú | Bước 1: điểm 27. Bước 4, 5: điểm 21 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Kết nối lại" ở mục Lịch | Phần kết nối thành "Đang chờ trình duyệt…" kèm Huỷ. Màn Lịch vẫn có dòng báo |
| 2 | Bấm Huỷ | Phần kết nối về lại "Lỗi kết nối", "Kết nối lại" |
| 3 | Bấm "Kết nối lại", từ chối trên trang đồng ý | Vẫn lỗi kết nối; dòng báo vẫn nằm |
| 4 | Mở màn Lịch, Tháng, tháng 06/2027 (ngoài phạm vi bản sao), mạng có | Chỉ một dòng báo: lỗi kết nối. Không có dòng cần mạng |
| 5 | Google giả mất mạng | Hai dòng báo ở đầu lịch: dòng lỗi kết nối ở trên, dòng cần mạng (FR-BL-19) ở dưới |

#### TC-GC-30 · Kết nối lại bằng một tài khoản khác

| | |
|---|---|
| Truy về | FR-GC-24, GC-01, GC-16 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Kết nối đang lỗi kết nối. Google giả có tài khoản thứ hai `tk-b@example.com` với lịch chính (`selected` có) và lịch "Gia đình" (`selected` không) |
| Dữ liệu | Việc A xếp T4 09/12, timebox 10:00–11:00 có sự kiện trên SR1. Việc B xếp 08/12, timebox đã qua 07:00–08:00 có sự kiện trên SR1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Kết nối lại", chọn `tk-b@example.com`, đồng ý | Phần kết nối: `tk-b@example.com`; danh sách lịch chính của `tk-b` (chọn), Gia đình (không chọn). Bản sao sự kiện của `tk-a` bị xoá khỏi DB |
| 2 | Xem Google giả | `tk-b` có lịch Snow Rise mới với sự kiện của A 09/12 10:00–11:00; không có sự kiện của B. SR1 trên `tk-a` vẫn còn nguyên hai sự kiện cũ |
| 3 | Xem timebox A, B trong DB | A mang ID sự kiện mới trên lịch của `tk-b`; B không còn ID sự kiện |
| 4 | Mở menu `Hiện lịch` | Snow Rise, lịch chính của `tk-b`, `Việc đã hoàn thành`; không còn lịch của `tk-a` |

#### TC-GC-31 · Thu hồi quyền ở trang tài khoản Google

| | |
|---|---|
| Truy về | FR-GC-21, GC-05 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, đã kết nối một tài khoản Google thật, có ít nhất một timebox chưa diễn ra |
| Ghi chú | Thủ công vì cần Google thật trả `invalid_grant` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở trang quản lý tài khoản Google, gỡ quyền truy cập của Snow Rise | |
| 2 | Bấm "Đồng bộ ngay" | Mục Lịch hiện lỗi kết nối; màn Lịch có dòng báo kèm "Kết nối lại". Không có toast, không có thông báo Windows |
| 3 | Bấm "Kết nối lại", chọn cùng tài khoản, đồng ý | Hết lỗi kết nối. Lịch Snow Rise trên Google có timebox chưa diễn ra (lịch cũ được dùng tiếp hay lịch mới, ghi vào issue chạy test) |

## 8. Ngắt kết nối

#### TC-GC-32 · Ngắt kết nối

| | |
|---|---|
| Truy về | FR-GC-25, GC-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp T4 09/12, timebox 10:00–11:00 có sự kiện trên SR1. Việc B xếp 09/12, timebox 14:00–15:00 chưa đồng bộ. Việc C xếp 08/12, timebox đã qua 07:00–08:00 có sự kiện |
| Ghi chú | Credential Manager khi ngắt kết nối: TC-SRS-18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở mục Lịch, bấm "Ngắt kết nối" | Không có hộp hỏi, không có dòng mô tả. Phần kết nối về nút "Kết nối Google Calendar" |
| 2 | Xem Google giả | SR1 đã bị xoá. Google giả nhận request thu hồi token |
| 3 | Xem DB và Credential Manager | Không còn bản sao sự kiện ngoài, ID sự kiện, cờ "cần đẩy", lựa chọn lịch, ID lịch Snow Rise. Timebox A, B, C còn nguyên giờ. Credential Manager không còn mục của Snow Rise |
| 4 | Mở màn Lịch, menu `Hiện lịch` | Không có sự kiện Google; block B không có ↻. Menu chỉ có Snow Rise và `Việc đã hoàn thành`, dòng cuối `Kết nối Google Calendar…` |
| 5 | Kết nối lại với `tk-a@example.com` | Lịch Snow Rise mới (SR2), có sự kiện của A và B; không có của C. Lựa chọn lịch theo cờ `selected` |

#### TC-GC-33 · Ngắt kết nối khi offline, khi lỗi kết nối, giữa lượt

| | |
|---|---|
| Truy về | FR-GC-26, GC-14 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp T4 09/12, timebox 10:00–11:00 có sự kiện trên SR1 |
| Ghi chú | Bước 3: điểm 5. Bước 4: điểm 24. Bước 5, 6: điểm 32 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Google giả mất mạng. Mở mục Lịch | "Ngắt kết nối" bị disable |
| 2 | Có mạng. Google giả trả `invalid_grant`, bấm "Đồng bộ ngay"; rồi bấm "Ngắt kết nối" | Phần kết nối về nút kết nối. Google giả không nhận request xoá lịch hay thu hồi token; SR1 còn nguyên. DB và Credential Manager đã dọn như TC-GC-32 bước 3 |
| 3 | Kết nối lại. Google giả trả chậm 10 giây; bấm "Đồng bộ ngay", trong lúc xoay bấm "Ngắt kết nối" | Lượt dừng; lịch Snow Rise bị xoá; phần kết nối về nút kết nối |
| 4 | Kết nối lại. Google giả mất mạng ngay khi nhận request xoá lịch; bấm "Ngắt kết nối" | Phần kết nối về nút kết nối; DB và Credential Manager đã dọn; lịch Snow Rise vẫn nằm trên Google giả |
| 5 | Kết nối với `tk-a@example.com`, đủ ba scope (lịch Snow Rise mới, gọi là SR2). Google giả trả `invalid_grant`, bấm "Đồng bộ ngay". Bấm "Kết nối lại", bỏ tick `calendar.events.readonly`, đồng ý | Lỗi kết nối, câu "Thiếu quyền truy cập lịch" |
| 6 | Bấm "Ngắt kết nối" | Google giả nhận request thu hồi token và request xoá SR2; SR2 không còn. Phần kết nối về nút kết nối; DB và Credential Manager đã dọn như TC-GC-32 bước 3 |

## 9. Vòng đời lịch Snow Rise

#### TC-GC-34 · Lịch Snow Rise bị xoá bên Google thì app tạo lại

| | |
|---|---|
| Truy về | FR-GC-27, GC-15 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Dữ liệu | Việc A xếp T4 09/12, timebox 10:00–11:00 có sự kiện trên SR1. Việc B xếp 08/12, timebox đã qua 07:00–08:00 có sự kiện |
| Ghi chú | Bước 1: điểm 6. Bước 4: điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trên Google giả, xoá SR1. Bấm "Đồng bộ ngay" | Timebox A, B còn nguyên. Google giả có lịch Snow Rise mới (SR2) với sự kiện của A; không có của B; B không còn ID sự kiện. Không có báo gì; nhật ký của A, B không có dòng mới |
| 2 | Trên Google giả, xoá SR2; đặt Google giả trả 503 cho request tạo lịch. Bấm "Đồng bộ ngay" | Trong lượt này app gửi đúng một request tạo lịch, không thử lại. Timebox A, B còn nguyên; không có báo gì |
| 3 | Google giả trả bình thường. Bấm "Đồng bộ ngay" | Lượt mới tạo một lịch Snow Rise mới với sự kiện của A |
| 4 | Trên Google giả, đổi tên lịch Snow Rise thành "Kế hoạch"; ẩn nó. Bấm "Đồng bộ ngay" | App không đổi tên lại, không tạo lịch mới; sự kiện của A vẫn ghi vào lịch "Kế hoạch". Mục Lịch không có dòng "Kế hoạch" |

#### TC-GC-35 · Nhập dữ liệu khi đã kết nối

| | |
|---|---|
| Truy về | FR-GC-28, GC-17 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Đang dùng lịch Snow Rise SR2 trên `tk-a`. `tk-a` còn lịch SR1 (cũ) |
| Dữ liệu | File nhập: ID lịch Snow Rise là SR1; lịch được chọn `tk-a@example.com` và "Dự án X" (`tk-a` không có lịch này); việc A xếp T4 09/12, timebox 10:00–11:00 mang ID sự kiện E1 (E1 không còn trên SR1); việc B xếp 09/12, timebox 14:00–15:00 mang ID sự kiện E2 (còn trên SR1). SR1 có thêm sự kiện E3 không khớp timebox nào |
| Ghi chú | Flow nhập (chọn file, thay thế toàn bộ) ở [`du-lieu.md`](../features/du-lieu.md) mục 3.6, test case TC-DL-15 đến 17 ([`du-lieu.md`](du-lieu.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập file | Kết nối vẫn là `tk-a`. App dùng SR1, xoá SR2 trên Google giả |
| 2 | Xem SR1 | E3 bị xoá. Có sự kiện mới cho A 10:00–11:00 (A không bị gỡ timebox). E2 còn |
| 3 | Xem lựa chọn lịch | Chỉ còn `tk-a@example.com`; "Dự án X" bị bỏ. Không có báo gì |

#### TC-GC-36 · Nhập dữ liệu: lịch trong file không có, lúc nhập chưa kết nối

| | |
|---|---|
| Truy về | FR-GC-28, GC-17 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Dữ liệu | File F1: ID lịch Snow Rise là SR9 (không có trên `tk-a`); lịch được chọn chỉ có "Dự án X"; việc A xếp T4 09/12, timebox 10:00–11:00. File F2: không có ID lịch Snow Rise, không có lịch được chọn; việc B xếp 09/12, timebox 14:00–15:00 |
| Ghi chú | Bước 3, 4: điểm 25 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đang dùng SR1. Nhập F1 | App tạo lịch Snow Rise mới, xoá SR1, ghi sự kiện của A. Lựa chọn lịch theo cờ `selected`: `tk-a@example.com`, Công ty |
| 2 | Ngắt kết nối. Nhập F2 | Không có request nào tới Google giả |
| 3 | Kết nối với `tk-a@example.com` | App tạo lịch Snow Rise mới, ghi sự kiện của B. Lựa chọn theo cờ `selected` |
| 4 | Nhập F2 lần nữa khi đã kết nối | App tạo lịch Snow Rise mới và xoá lịch đang dùng (file không có ID là "không có"); sự kiện của B có trên lịch mới |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-GC-01 | TC-GC-01 |
| FR-GC-02 | TC-GC-02 |
| FR-GC-03 | TC-GC-01, TC-GC-03, TC-GC-05 |
| FR-GC-04 | TC-GC-01, TC-GC-05 |
| FR-GC-05 | TC-GC-04 |
| FR-GC-06 | TC-GC-01, TC-GC-06 |
| FR-GC-07 | TC-GC-07, TC-GC-06, TC-GC-09 |
| FR-GC-08 | TC-GC-08 |
| FR-GC-09 | TC-GC-10, TC-GC-11 |
| FR-GC-10 | TC-GC-12 |
| FR-GC-11 | TC-GC-13 |
| FR-GC-12 | TC-GC-14, TC-GC-01, TC-GC-15 |
| FR-GC-13 | TC-GC-16 |
| FR-GC-14 | TC-GC-14, TC-GC-18, TC-GC-11, TC-GC-17, TC-GC-21 |
| FR-GC-15 | TC-GC-18, TC-GC-20 |
| FR-GC-16 | TC-GC-19, TC-GC-27 |
| FR-GC-17 | TC-GC-22, TC-GC-26 |
| FR-GC-18 | TC-GC-23 |
| FR-GC-19 | TC-GC-24, TC-GC-25 |
| FR-GC-20 | TC-GC-22, TC-GC-25 |
| FR-GC-21 | TC-GC-27, TC-GC-11, TC-GC-28, TC-GC-31 |
| FR-GC-22 | TC-GC-27, TC-GC-04, TC-GC-29 |
| FR-GC-23 | TC-GC-27, TC-GC-04, TC-GC-28, TC-GC-29 |
| FR-GC-24 | TC-GC-30 |
| FR-GC-25 | TC-GC-32 |
| FR-GC-26 | TC-GC-33 |
| FR-GC-27 | TC-GC-34 |
| FR-GC-28 | TC-GC-35, TC-GC-36 |
| GC-01 | TC-GC-01, TC-GC-30 |
| GC-02 | TC-GC-01, TC-GC-03, TC-GC-04, TC-GC-05 |
| GC-03 | TC-GC-05 |
| GC-04 | TC-GC-05 |
| GC-05 | TC-GC-11, TC-GC-27, TC-GC-28, TC-GC-31 |
| GC-06 | TC-GC-07, TC-GC-08 |
| GC-07 | TC-GC-10, TC-GC-11 |
| GC-08 | TC-GC-12 |
| GC-09 | TC-GC-13 |
| GC-10 | TC-GC-01 |
| GC-11 | TC-GC-14, TC-GC-15, TC-GC-16 |
| GC-12 | TC-GC-22, TC-GC-23, TC-GC-24, TC-GC-25 |
| GC-13 | TC-GC-18, TC-GC-19 |
| GC-14 | TC-GC-32, TC-GC-33 |
| GC-15 | TC-GC-34 |
| GC-16 | TC-GC-28, TC-GC-30 |
| GC-17 | TC-GC-35, TC-GC-36 |
| A11Y-05 | TC-GC-20 |
