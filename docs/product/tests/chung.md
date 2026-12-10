# Test case cho yêu cầu chung của SRS

Cập nhật: 10/12/2026 · Trạng thái: bản nháp, chờ duyệt (#29), sửa theo #15, #16 (#51), #17 (#58), #18 (#62), #20 (#68), #22 (#76), #74 (#79), #82, #23 (#83); sửa theo #24 (#95)

Test case cho các yêu cầu chung trong [SRS](../SRS.md) mục 3–5 mà [`xuyen-nhom.md`](xuyen-nhom.md) và test của các nhóm chưa phủ. Viết theo [khuôn test case](khuon.md); môi trường và bộ dữ liệu mẫu theo khuôn mục 6 và 11.

Không nằm ở file này:

- **GC-01 đến GC-17** (SRS mục 6): viết ở [`lich-google.md`](lich-google.md) cùng [`features/lich-google.md`](../features/lich-google.md) (#65), vì kết quả mong đợi phụ thuộc flow và trạng thái lỗi của nhóm đó.
- **CLD-06, TEST-01**: là ràng buộc về cấu trúc code, không có hành vi quan sát được. Kiểm khi review code theo trục Standards, không viết test case.
- **SAFE-03** (DB không mã hoá): mô tả một điều app không làm, không có hành vi cần kiểm.

---

## Cách đo hiệu năng

Áp dụng cho mọi test case truy về PERF, kể cả TC-XN-08 (PERF-02) và TC-XN-14 (PERF-04).

- **Máy:** máy của người làm sản phẩm (SRS mục 5.1), cắm sạc, chế độ nguồn mặc định của Windows. Cấu hình máy (CPU, RAM, ổ đĩa) ghi vào issue "Chạy test <phiên bản>".
- **Bản:** bản phát hành cài bằng installer. Riêng độ mượt khi cuộn đo trên bản build test, vì cần bộ đếm khung hình.
- **Số đo:** đọc từ log thời gian mà app tự ghi (TEST-04), tính từ lúc nhận thao tác tới khung hình đầu tiên hiện kết quả. Mỗi đợt chạy, kiểm chéo một lần bằng quay màn hình 60 khung/giây.
- **Lặp:** mỗi phép đo làm 10 lần. **Đạt** khi ít nhất 9 trên 10 lần dưới ngưỡng.
- **Khởi động lạnh:** thoát hẳn app từ khay rồi mở lại. Lần mở đầu tiên sau khi khởi động lại Windows được ghi lại nhưng không tính vào 10 lần.
- **RAM:** tổng cột "Bộ nhớ (bộ làm việc riêng)" trong Task Manager của tiến trình app và mọi tiến trình WebView2 con của nó.
- **Cuộn mượt:** cuộn hết danh sách bằng bánh xe chuột, không khung hình nào mất quá 50 ms.

---

## 1. Hiệu năng

#### TC-SRS-01 · Mở lại cửa sổ từ khay

| | |
|---|---|
| Truy về | PERF-01, TEST-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. App đã mở màn Hôm nay ít nhất một lần rồi đóng cửa sổ xuống khay |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm icon khay để mở app. Đóng cửa sổ. Lặp 10 lần | Ít nhất 9 trên 10 lần, cửa sổ hiện đầy đủ màn Hôm nay dưới 0,5 giây |
| 2 | Để app ở khay 1 giờ, mở lại | Vẫn dưới 0,5 giây. Không thấy màn trắng hay màn tải |

Ghi chú: Thủ công vì cần khay thật. Đóng cửa sổ chỉ ẩn, không huỷ WebView (PERF-01).

#### TC-SRS-02 · Khởi động lạnh tới khi dùng được Hôm nay

| | |
|---|---|
| Truy về | PERF-02, TEST-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. App đã thoát hẳn |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app từ menu Start. Thoát hẳn từ khay. Lặp 10 lần | Ít nhất 9 trên 10 lần, màn Hôm nay hiện đủ dữ liệu và nhận thao tác dưới 2 giây |

#### TC-SRS-03 · Phản hồi khi thêm, sửa, kéo, xong một việc

| | |
|---|---|
| Truy về | PERF-03, TEST-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Màn Hôm nay đang mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm một việc vào hôm nay bằng popup Thêm việc, Enter. Lặp 10 lần | Ít nhất 9 trên 10 lần, việc hiện trong danh sách dưới 100 ms sau Enter |
| 2 | Sửa tiêu đề một việc tại chỗ, Enter. Lặp 10 lần | Như trên |
| 3 | Ở màn Bảng, kéo một việc sang ngày khác rồi thả. Lặp 10 lần | Như trên, tính từ lúc thả |
| 4 | Đánh dấu xong một việc. Lặp 10 lần | Như trên |

#### TC-SRS-04 · RAM khi chạy nền ở khay

| | |
|---|---|
| Truy về | PERF-05, WIN-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. App vừa khởi động lạnh |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dùng app 30 phút: mở mọi màn ở thanh trái, mở và đóng popup việc, bấm ▶ trên một việc để chạy timer, chuyển sang app khác cho widget nổi hiện, mở cửa sổ Thêm việc nhanh | |
| 2 | Bấm ⏸ trên widget, rồi 👁 để ẩn widget. Đóng cửa sổ chính xuống khay, chờ 10 phút, đo RAM | Dưới 250 MB |
| 3 | Để app ở khay 8 giờ, đo lại | Vẫn dưới 250 MB |

Ghi chú: bước 3 bắt rò rỉ bộ nhớ khi app chạy nền lâu.

#### TC-SRS-05 · Hiệu năng với dữ liệu 5 năm

| | |
|---|---|
| Truy về | PERF-06, PERF-02, PERF-03, TEST-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-5NAM. Đồng hồ thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Làm TC-SRS-02 | Đạt ngưỡng 2 giây |
| 2 | Làm TC-SRS-03 | Đạt ngưỡng 100 ms |
| 3 | Mở màn Lịch kiểu xem Tháng, bấm › qua 12 tháng | Mỗi lần chuyển, tháng mới hiện đủ việc và sự kiện dưới 100 ms (PERF-03; #16 không đặt ngưỡng riêng cho kiểu xem Tháng) |
| 4 | Mở màn Bảng, cuộn ngang liên tục về sau 60 ngày rồi về trước 60 ngày | Cột mới tải kịp khi cuộn, không có cột trống chờ tải quá 100 ms; cuộn không giật ([ADR-0020](../../adr/0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md)) |

#### TC-SRS-06 · Màn Lưu trữ với 1.000 việc trong Drift

| | |
|---|---|
| Truy về | PERF-08, TEST-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-5NAM (có 1.000 việc ở Drift, rải đủ sáu ngăn) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Từ Hôm nay, mở màn Lưu trữ. Quay về Hôm nay. Lặp 10 lần | Ít nhất 9 trên 10 lần, màn Lưu trữ hiện đủ các ngăn dưới 300 ms |
| 2 | Trên bản build test, mở mọi ngăn, cuộn từ đầu tới cuối danh sách | Không khung hình nào mất quá 50 ms |

## 2. Khả năng tiếp cận

#### TC-SRS-07 · Trọn một ngày chỉ bằng bàn phím

| | |
|---|---|
| Truy về | A11Y-01 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Như TC-XN-04. Không dùng chuột |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Làm lại toàn bộ TC-XN-04 chỉ bằng bàn phím. Thao tác kéo thì thay bằng cách tương đương có trên bàn phím (ví dụ đổi ngày bằng chip Ngày) | Mọi bước làm được. Kết quả như TC-XN-04 |
| 2 | Trong suốt bước 1, quan sát ô đang được chọn | Luôn thấy rõ ô đang được chọn, kể cả trong popup, thanh bên, menu |
| 3 | Dùng Tab đi qua màn Hôm nay, thanh bên, popup Thêm việc | Không có chỗ nào giữ ô được chọn lại mà không thoát ra được bằng bàn phím |

Ghi chú: Thủ công vì "thấy rõ" cần mắt người. Phím tắt trong app là Nên có của nhóm Việc, không bắt buộc cho test này. Sửa ở #79: bỏ bước đề xuất "Esc trả ô được chọn về chỗ mở popup" (#74: không thêm yêu cầu trợ năng ngoài A11Y-01 đến 05).

#### TC-SRS-08 · Quét tự động tương phản và nhãn

| | |
|---|---|
| Truy về | A11Y-02, A11Y-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Chạy hai lượt: giao diện sáng và giao diện tối |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở lần lượt mọi mục trong danh mục màn hình (PRD mục 6): màn, tab thanh bên, popup, thẻ, cửa sổ ngoài app. Chạy công cụ quét khả năng tiếp cận trên từng mục | Không có lỗi tương phản dưới WCAG 2.2 AA: chữ thường 4,5:1, chữ lớn 3:1, thành phần giao diện và ô được chọn 3:1 |
| 2 | Xem kết quả quét về nhãn | Mọi nút, ô nhập, công tắc đều có tên đọc được. Nút chỉ có icon cũng có tên |

#### TC-SRS-09 · Kiểm tương phản bằng mắt ở các trạng thái

| | |
|---|---|
| Truy về | A11Y-02 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN, thêm channel cho đủ 12 màu của bảng, mỗi channel có một timebox hôm nay. Làm ở cả giao diện sáng và tối |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đo bằng công cụ đo tương phản: chữ gợi ý trong ô nhập, ô được chọn, trạng thái hover, dấu `#` và chấm màu của từng màu channel, chữ trên nền block timebox của từng màu channel ([ADR-0016](../../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)), màu Priority, chữ trên widget nổi | Đạt mức AA như TC-SRS-08. Nút bị vô hiệu hoá được miễn theo WCAG |
| 2 | (bỏ) Lặp bước 1 với nền Mica | Bỏ: Mica sang sau 1.0 (WIN-07, #20) |

Ghi chú: công cụ quét tự động không đo được chữ trên nền trong suốt và các trạng thái chỉ hiện khi rê chuột.

#### TC-SRS-10 · Giảm hiệu ứng động

| | |
|---|---|
| Truy về | A11Y-03 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Windows: Cài đặt › Trợ năng › Hiệu ứng hình ảnh › Hiệu ứng hoạt ảnh đang tắt |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở và đóng popup việc, chuyển giữa các màn, mở và thu thanh bên | Thay đổi hiện ngay, không có chuyển động trượt, phóng hay mờ dần |
| 2 | Kéo thả một việc, xong một việc, gọi Hoàn tác | Như trên. Thanh tiến độ ngày ở Hôm nay đổi ngay tới mức mới, không chạy hiệu ứng (#15) |
| 3 | Bật lại Hiệu ứng hoạt ảnh trong Windows, không khởi động lại app | App có chuyển động trở lại |

#### TC-SRS-11 · Phóng to 100–200%

| | |
|---|---|
| Truy về | A11Y-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Màn hình 1920×1080 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đặt tỉ lệ hiển thị của Windows lần lượt 100%, 125%, 150%, 175%, 200%. Ở mỗi mức, cửa sổ phóng to (vẫn thấy taskbar, FR-WIN-11), mở mọi màn và popup | Không chữ nào bị cắt, không thành phần nào chồng lên nhau, mọi nút bấm được. Màn chính không có thanh cuộn ngang |
| 2 | Ở 150%, thu cửa sổ về kích thước nhỏ nhất 960×600 đơn vị logic (FR-WIN-13) | Như bước 1 |
| 3 | Nếu có hai màn hình khác tỉ lệ, kéo cửa sổ chính và widget từ màn này sang màn kia | Giao diện vẽ lại đúng tỉ lệ của màn mới, không mờ |

#### TC-SRS-12 · Narrator đọc được màn chính

| | |
|---|---|
| Truy về | A11Y-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Narrator đang bật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dùng Tab đi qua thanh trái, màn Hôm nay, popup Thêm việc | Narrator đọc tên và vai trò của từng thành phần. Không có nút nào chỉ đọc là "nút" |

Ghi chú: chỉ kiểm sơ bộ. Bản 1.0 chưa kiểm trọn flow với Narrator (A11Y-05). Sửa ở #79: bỏ bước đề xuất "Narrator đọc trạng thái mới khi xong việc" (#74).

## 3. Windows

#### TC-SRS-13 · Mở app lần hai

| | |
|---|---|
| Truy về | WIN-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cửa sổ app đang mở và bị che sau app khác. Mở Snow Rise từ menu Start | Cửa sổ đang có lên trước. Task Manager chỉ có một tiến trình Snow Rise |
| 2 | Đóng cửa sổ xuống khay. Mở Snow Rise từ menu Start | Cửa sổ hiện lại, vẫn một tiến trình |
| 3 | Cửa sổ đang thu nhỏ xuống taskbar. Mở Snow Rise từ menu Start | Cửa sổ hiện lại ở kích thước trước đó |

#### TC-SRS-14 · Giới hạn của toast

| | |
|---|---|
| Truy về | WIN-06, FR-TB-05, FR-TB-06, FR-TB-20 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Việc tới giờ đặt Đúng giờ. Đồng hồ thật. Gọi H là giờ lúc bắt đầu test |
| Dữ liệu | Ba việc xếp hôm nay, Kế hoạch 30 phút, timebox đặt lúc H: A bắt đầu H+3 phút, B bắt đầu H+6 phút, C bắt đầu H+9 phút |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đóng cửa sổ xuống khay, chờ tới giờ của A | Thông báo Windows của A, có nút Bắt đầu |
| 2 | Bấm Bắt đầu khi thông báo còn trên màn hình | Timer chạy cho A; cửa sổ app không hiện; widget hiện (FR-TB-20) |
| 3 | Bấm ⏸ trên widget. Tới giờ của B, để thông báo tự trôi vào Trung tâm thông báo rồi bấm Bắt đầu ở đó | Không có tác dụng: không có timer chạy, cửa sổ app không hiện, app không báo lỗi (FR-TB-06) |
| 4 | Thoát hẳn app trước giờ của C. Mở lại app sau giờ đó | Tới giờ của C không có thông báo; mở lại cũng không có (FR-TB-05) |

#### TC-SRS-15 · (bỏ) Mica ở các trạng thái của Windows

Bỏ ở #20: hiệu ứng Mica sang sau 1.0 (WIN-07), không có FR, không có công tắc.

#### TC-SRS-16 · Thuộc tính cửa sổ widget nổi

| | |
|---|---|
| Truy về | WIN-08, FR-TT-27, FR-WIN-36, FR-WIN-40, FR-WIN-41 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Timer đang chạy cho một việc, cửa sổ app đang có focus |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thu nhỏ cửa sổ app | Widget tự hiện, không có viền và thanh tiêu đề của Windows, không có nút trên taskbar |
| 2 | Bấm vào app khác, phóng to app đó | Widget vẫn nằm trên |
| 3 | Bấm Win+D | Desktop hiện; widget vẫn hiện, không ẩn |
| 4 | Xem nền widget | Nền đặc bo góc, không trong suốt; kích thước cố định |

Ghi chú: test chi tiết của hành vi cửa sổ widget ở TC-WIN-27 đến TC-WIN-32 ([`windows.md`](windows.md)).

#### TC-SRS-17 · Cửa sổ phụ chỉ tạo khi cần

| | |
|---|---|
| Truy về | WIN-09, PERF-04, FR-WIN-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Windows vừa khởi động, app tự chạy ở khay |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đếm tiến trình WebView2 con của app trong Task Manager | Chưa có renderer cho widget hay cửa sổ Thêm việc nhanh |
| 2 | Mở cửa sổ Thêm việc nhanh bằng phím tắt toàn cục | Thêm một renderer. Cửa sổ vẫn hiện dưới 300 ms (PERF-04) |
| 3 | Đóng cửa sổ Thêm việc nhanh (Esc) | Cửa sổ ẩn; số renderer không đổi: renderer được giữ |
| 4 | Bấm lại phím tắt toàn cục | Cửa sổ hiện dưới 300 ms; không thêm renderer |
| 5 | Esc. Mở cửa sổ app, chạy timer cho một việc, bấm sang app khác | Widget hiện; thêm một renderer |
| 6 | Bấm vào cửa sổ app (widget ẩn), rồi bấm sang app khác | Widget hiện lại; số renderer không đổi |

#### TC-SRS-18 · Token chỉ nằm trong Credential Manager

| | |
|---|---|
| Truy về | WIN-10, CLD-11, FR-GC-04, FR-GC-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Có tài khoản Google để thử |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kết nối Google Calendar | Credential Manager của Windows có một mục của Snow Rise |
| 2 | Lấy chuỗi token trong mục đó, tìm chuỗi này trong file DB, thư mục dữ liệu, thư mục log và một file xuất JSON | Không tìm thấy ở đâu |
| 3 | Xem bản ghi sự kiện Google trong DB | Mỗi sự kiện có UUID riêng; nguồn và ID của Google nằm ở trường riêng, không làm khoá |
| 4 | Ngắt kết nối Google | Mục trong Credential Manager bị xoá |

## 4. Dữ liệu và quyền riêng tư

#### TC-SRS-19 · UUID ổn định qua mọi thao tác

| | |
|---|---|
| Truy về | CLD-01 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo một channel, một mục tiêu, một việc có subtask, một series | Mỗi bản ghi có UUID phiên bản 7. UUID tạo sau lớn hơn UUID tạo trước |
| 2 | Sửa, dời ngày, cho vào Drift, xong, bỏ xong, xoá rồi khôi phục việc | UUID của việc không đổi |
| 3 | Xem tham chiếu giữa các bản ghi (việc với channel, mục tiêu, series; subtask với việc) | Đều tham chiếu bằng UUID, không bảng nào dùng số tự tăng làm khoá |
| 4 | Xuất JSON rồi nhập lại | Mọi UUID giữ nguyên |
| 5 | Purge một việc khỏi thùng rác, tạo 1.000 việc mới | Không việc mới nào mang UUID của việc đã purge |

#### TC-SRS-20 · Cài đặt của hồ sơ đi theo dữ liệu, cài đặt của máy ở lại

| | |
|---|---|
| Truy về | CLD-08, CLD-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Máy A và máy B (hoặc hai thư mục dữ liệu riêng), cả hai từ MAU-TRONG |
| Dữ liệu | Máy A: giờ làm 08:00–17:00, kiểu xem Lịch là Tháng, giao diện tối, màn mở app là Bảng, tự khởi động tắt, thư mục sao lưu `D:\SaoLuu`. Máy B: giao diện sáng, tự khởi động bật, thư mục sao lưu `E:\Backup` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở máy A, xuất JSON | File có giờ làm. File không có giao diện, màn mở app, kiểu xem Lịch, tự khởi động, thư mục sao lưu, phím tắt toàn cục, vị trí cửa sổ |
| 2 | Nhập file vào máy B | Máy B có giờ làm 08:00–17:00. Máy B giữ kiểu xem Lịch của nó, giao diện sáng, màn mở app Hôm nay, tự khởi động bật, thư mục `E:\Backup` |

#### TC-SRS-21 · Log không chứa nội dung việc và có xoay vòng

| | |
|---|---|
| Truy về | SAFE-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TRONG |
| Dữ liệu | Việc tiêu đề "ZQX-BIMAT-7731", ghi chú "ghichu-bimat-5520", subtask "subtask-bimat-1188" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo, sửa, dời, xong, xoá việc trên. Nhập một file JSON hỏng để app ghi lỗi | |
| 2 | Tìm ba chuỗi dữ liệu trong thư mục log | Không tìm thấy |
| 3 | Ghi log tới khi vượt giới hạn dung lượng (giới hạn ghi ở `apps/docs/` khi lập milestone code) | File log cũ nhất bị xoá. Tổng dung lượng thư mục log không vượt giới hạn |

#### TC-SRS-22 · MCP local không mở cổng mạng, chỉ nhận lượt đang chạy

| | |
|---|---|
| Truy về | SAFE-05, CLD-07, FR-AG-55 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Claude Code thật đã kết nối |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn agent "Lập kế hoạch hôm nay". Trong lúc agent chạy, liệt kê các cổng đang lắng nghe của tiến trình app và tiến trình MCP local | Không có cổng nào lắng nghe, kể cả trên `127.0.0.1` hay `::1`. Tiến trình MCP nối tới tiến trình chính qua một named pipe; ACL của pipe chỉ cho user Windows hiện tại |
| 2 | Agent tạo một việc | Việc được ghi qua tiến trình chính, hiện trong app ngay mà không cần tải lại |
| 3 | Trong lúc lượt chạy, chép tham số `--mcp-config` (có token) từ dòng lệnh của `claude`. Chờ lượt xong, chạy `claude` với cấu hình đó và bảo nó tạo một việc | Tiến trình chính từ chối vì token thuộc lượt đã kết thúc; không có dữ liệu nào bị ghi |
| 4 | Thoát hẳn app, làm lại bước 3 | Mọi tool trả `app_unavailable`, không có dữ liệu nào bị ghi |

Ghi chú: cổng loopback ngẫu nhiên lúc đăng nhập Google (GC-02) chỉ mở trong lúc đăng nhập, không thuộc MCP local.

#### TC-SRS-23 · Không gửi dữ liệu sử dụng ra khỏi máy

| | |
|---|---|
| Truy về | PRIV-01, PRIV-02, FR-AG-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Chưa kết nối Google, chưa kết nối Claude Code. Bật theo dõi kết nối mạng theo tiến trình (Resource Monitor hoặc log của tường lửa Windows) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dùng app 30 phút ở mọi màn, rồi để ở khay 1 giờ | Tiến trình app và các tiến trình WebView2 con không mở kết nối nào ra ngoài máy |
| 2 | Kết nối Google Calendar, dùng thêm 30 phút | Chỉ có kết nối tới máy chủ của Google |
| 3 | Kết nối Claude Code, nhắn agent "Lập kế hoạch hôm nay" | Kết nối ra ngoài chỉ đến từ tiến trình `claude`, không từ tiến trình app |
| 4 | Không có lịch chạy nào. Để app ở khay 1 giờ, không nhắn gì | Không có tiến trình `claude` nào chạy, không có kết nối mới tới Anthropic |
| 5 | Nhờ agent đặt một lịch chạy 10 phút sau. Để app ở khay qua giờ đó, không nhắn gì | Có tiến trình `claude` cho lượt chat đặt lịch, rồi đúng giờ của lịch có một tiến trình `claude` nữa; ngoài hai lần đó thì không |
| 6 | Bật công tắc tắt mọi lịch chạy, đợi qua giờ của lịch ở ngày hôm sau (đổi giờ Windows) | Không có tiến trình `claude` nào |

Ghi chú: bước 4–6 theo PRIV-02 sửa ở #18 ([ADR-0026](../../adr/0026-lich-chay-va-ghi-nho-cua-agent.md)): dữ liệu rời máy khi người dùng chat với agent, hoặc khi một lịch chạy đang bật tới giờ.

## 5. Bản phát hành

#### TC-SRS-24 · Bản phát hành không có cửa của bản build test

| | |
|---|---|
| Truy về | TEST-02, TEST-03, TEST-05, TEST-06 |
| Dạng | Lỗi |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản cài từ installer phát hành. Danh sách các cửa của bản build test (tham số dòng lệnh, biến môi trường, file cấu hình…) đã ghi ở `apps/docs/` khi lập milestone code |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thử từng cửa để đặt đồng hồ giả và timezone giả | Không có tác dụng. App dùng giờ và timezone của Windows |
| 2 | Thử cửa nạp bộ dữ liệu mẫu | Không có tác dụng. Dữ liệu không đổi |
| 3 | Thử cửa đổi đường dẫn lệnh `claude` | Không có tác dụng. App vẫn dò Claude Code theo cách thường |
| 4 | Thử cửa đổi địa chỉ OAuth và Calendar API của Google | Không có tác dụng. Bấm "Kết nối Google Calendar" vẫn mở trang đăng nhập thật của Google |
| 5 | Thử cửa bật bộ đếm khung hình | Không có tác dụng |
| 6 | Thử cửa đổi địa chỉ GitHub Releases. Mở Cài đặt › Cập nhật, bấm "Kiểm tra" | Không có tác dụng. App vẫn kiểm GitHub Releases thật của `tannguyenho/snow-rise` |

Ghi chú: chạy với mỗi bản cài thử. Khi có CI thì tự động hoá.

## 6. Nội dung từ bên ngoài và bí mật phát hành

#### TC-SRS-25 · Chữ từ bên ngoài không chạy mã, không tải tài nguyên

| | |
|---|---|
| Truy về | SAFE-06, FR-AG-16 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Đã kết nối Google giả. Bật theo dõi kết nối mạng theo tiến trình |
| Dữ liệu | Agent giả trả về chữ gồm `<script>window.__x=1</script>`, `<img src="x" onerror="window.__x=2">`, `<iframe src="https://example.com">`, `[mở](javascript:window.__x=3)`, `![ảnh](https://example.com/a.png?d=snowrise)`, `[trang](https://example.com)`; rồi gọi `create_tasks` tạo việc tiêu đề `<img src="x" onerror="window.__x=4">`. Google giả có một sự kiện hôm nay tiêu đề `<b onmouseover="window.__x=5">Họp</b>` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn agent một câu bất kỳ | Các thẻ HTML hiện thành chữ. `window.__x` vẫn chưa có. Không có request nào tới `example.com` |
| 2 | Bấm link "mở" | Không có gì xảy ra. `window.__x` vẫn chưa có |
| 3 | Bấm link "trang" | `https://example.com` mở trong trình duyệt mặc định. Cửa sổ app vẫn ở tab Agent |
| 4 | Mở Hôm nay, rê chuột lên việc vừa tạo và lên sự kiện "Họp" ở tab Lịch | Tiêu đề hiện đúng nguyên chữ có thẻ. `window.__x` vẫn chưa có |

#### TC-SRS-26 · Không có bí mật trong repo, khoá ký có bản sao lưu dùng được

| | |
|---|---|
| Truy về | SAFE-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản clone đủ lịch sử của `tannguyenho/snow-rise`. Bản sao lưu khoá riêng ký updater |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy công cụ quét bí mật trên toàn bộ lịch sử git | Không thấy khoá riêng hay mật khẩu khoá |
| 2 | Tìm client secret của OAuth client Google trong toàn bộ lịch sử git | Không tìm thấy |
| 3 | Ký thử một file bằng bản sao lưu của khoá riêng, xác minh bằng khoá công khai nằm trong `tauri.conf.json` | Chữ ký hợp lệ |

Ghi chú: chạy trước mỗi lần phát hành.

---

## Bảng truy vết

Yêu cầu chung của SRS mục 3–5 và test case phủ nó, gồm cả test case ở file khác.

| Yêu cầu | Test case |
|---|---|
| CLD-01 | TC-SRS-19 |
| CLD-02, CLD-03 | TC-XN-10 đến TC-XN-13, TC-CD-23, TC-CD-24 |
| CLD-04 | TC-XN-08 |
| CLD-05 | TC-XN-01, TC-DL-30 |
| CLD-06 | Không có test case, kiểm khi review code |
| CLD-07 | TC-XN-14, TC-SRS-22 |
| CLD-08 | TC-SRS-20 |
| CLD-09 | TC-XN-06 đến TC-XN-09, TC-XN-11 |
| CLD-10 | TC-XN-03, TC-XN-06, TC-XN-08 |
| CLD-11 | TC-SRS-18 |
| CLD-12 | TC-XN-15, TC-XN-16, TC-DL-19 |
| CLD-13 | TC-XN-15, TC-SRS-20, TC-DL-08 |
| WIN-01 | TC-SRS-13, TC-WIN-02 |
| WIN-02 | TC-XN-01, TC-XN-09, TC-WIN-04, TC-WIN-06 |
| WIN-03 | TC-XN-14, TC-WIN-07, TC-WIN-08 |
| WIN-04 | TC-XN-01, TC-WIN-01, TC-WIN-25, TC-WIN-26 |
| WIN-05 | TC-XN-14, TC-WIN-06, TC-WIN-21, TC-WIN-23 |
| WIN-06 | TC-SRS-14 |
| WIN-07 | Bỏ khỏi 1.0, sang sau 1.0 (#20); không có test case |
| WIN-08 | TC-SRS-16, TC-WIN-27, TC-WIN-28, TC-WIN-31, TC-WIN-32 |
| WIN-09 | TC-SRS-04, TC-SRS-17 |
| WIN-10 | TC-SRS-18 |
| WIN-11 | TC-XN-01 (Windows 11 x64). Windows 10 không kiểm thử |
| WIN-12 | TC-WIN-12, TC-WIN-13 |
| PERF-01 | TC-SRS-01 |
| PERF-02 | TC-SRS-02, TC-SRS-05, TC-XN-08 |
| PERF-03 | TC-SRS-03, TC-SRS-05 |
| PERF-04 | TC-XN-14, TC-SRS-17, TC-WIN-14 |
| PERF-05 | TC-SRS-04 |
| PERF-06 | TC-SRS-05 |
| PERF-07 | TC-XN-05 |
| PERF-08 | TC-SRS-06 |
| A11Y-01 | TC-SRS-07, TC-CD-26 |
| A11Y-02 | TC-SRS-08, TC-SRS-09 |
| A11Y-03 | TC-SRS-10 |
| A11Y-04 | TC-SRS-11, TC-WIN-11 |
| A11Y-05 | TC-SRS-08, TC-SRS-12 |
| UPD-01, UPD-02 | TC-XN-01 |
| UPD-03, UPD-04 | TC-XN-16, TC-CD-18, TC-CD-21 |
| SAFE-01 | TC-XN-17 |
| SAFE-02 | TC-XN-15, TC-XN-17, TC-DL-26 |
| SAFE-03 | Không có test case, không có hành vi cần kiểm |
| SAFE-04 | TC-SRS-21 |
| SAFE-05 | TC-SRS-22 |
| SAFE-06 | TC-SRS-25 |
| SAFE-07 | TC-SRS-26 |
| PRIV-01 | TC-SRS-23 |
| PRIV-02 | TC-XN-05, TC-SRS-23, TC-CD-18 |
| TEST-01 | Không có test case, kiểm khi review code |
| TEST-02, TEST-03, TEST-05, TEST-06 | TC-SRS-24 |
| TEST-04 | TC-SRS-01, TC-SRS-02, TC-SRS-03, TC-SRS-05, TC-SRS-06 (dùng log thời gian để đo; bài đo RAM không đọc log) |
