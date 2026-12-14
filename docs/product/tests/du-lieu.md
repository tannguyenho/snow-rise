# Test case nhóm Dữ liệu

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Test case cho [`features/du-lieu.md`](../features/du-lieu.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #23, [ADR-0032](../../adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md) (bản sao lưu là file xuất do app tự làm), ghi chú 08/12/2026 cuối [ADR-0029](../../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md) (khôi phục ở màn Giới thiệu). Google Calendar sau khi nhập kiểm ở TC-GC-35, 36 ([`lich-google.md`](lich-google.md)); sao lưu, DB hỏng và khôi phục xuyên nhóm ở TC-XN-15 ([`xuyen-nhom.md`](xuyen-nhom.md)); cài đặt của hồ sơ và của máy qua xuất, nhập ở TC-SRS-20 ([`chung.md`](chung.md)).

Bước nào kiểm một điểm suy ra của `du-lieu.md` mục 7 thì Ghi chú nêu số của điểm đó. Câu chữ trích trong kết quả mong đợi là nhãn làm việc, đã soát theo `design/.rules/UX-WRITING.md` (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

**Mặc định riêng của file này** (khác khuôn mục 6): MAU-TUAN; "Đồng hồ: T3 08/12/2026 09:00"; app đang mở ở Hôm nay. Bộ dữ liệu mẫu nạp vào app chưa có hồ sơ (khuôn mục 11), nên lúc nạp không có bản trước khi nhập. Thư mục sao lưu là thư mục mặc định `Documents\Snow Rise\Sao lưu`, có bảy bản `Snow Rise 2026-12-02 09-00.json` tới `Snow Rise 2026-12-08 09-00.json`, mỗi ngày một bản lúc 09:00; bản 08/12 là bản tự động của hôm nay, app vừa làm lúc mở.

**File thử** (nằm ở `Documents`, trừ khi ghi khác):

| File | Nội dung |
|---|---|
| `may-a.json` | File xuất từ một máy khác: hồ sơ UUID `U-A` (khác MAU-TUAN), giờ làm 08:00–17:00, việc "Việc của máy A" |
| `khac.json` | JSON hợp lệ nhưng không phải file Snow Rise |
| `hong.json` | Một file xuất bị cắt mất nửa sau |
| `moi-hon.json` | File xuất có phiên bản schema lớn hơn của app |
| `cu-hon.json` | File xuất từ bản app có schema cũ hơn một bậc, có việc "Việc từ bản cũ" |

Đọc file hay thư mục bằng File Explorer hay bằng script của test đều được; "thư mục dữ liệu của app" là thư mục chứa file DB.

---

## 1. Sao lưu tự động

#### TC-DL-01 · Mở app lần đầu trong ngày thì có một bản; mở lại trong ngày không thêm

| | |
|---|---|
| Truy về | FR-DL-03, FR-DL-04, FR-DL-05, FR-DL-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Thư mục `Documents\Snow Rise\Sao lưu` chưa có. App đã thoát. Đồng hồ: T3 08/12/2026 08:58 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Thư mục `Documents\Snow Rise\Sao lưu` được tạo, có đúng một file `Snow Rise 2026-12-08 08-58.json`. Không có toast hay thông báo nào |
| 2 | Lúc 10:00 đóng cửa sổ xuống khay, rồi bấm icon khay | Không có file mới |
| 3 | Lúc 10:05 thoát hẳn từ menu khay; mở lại lúc 10:10 | Không có file mới: hôm nay đã có bản tự động |
| 4 | Mở Cài đặt › Dữ liệu | Đường dẫn là thư mục ở bước 1. Danh sách một dòng `08/12/2026 08:58` có nút Khôi phục. Không có công tắc sao lưu, không có "Sao lưu ngay" |

#### TC-DL-02 · Qua 00:00 khi app đang chạy ở khay thì có bản mới, giữ 7 bản

| | |
|---|---|
| Truy về | FR-DL-04, FR-DL-07 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Cửa sổ app đã đóng xuống khay |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T4 09/12/2026 00:00 | Có `Snow Rise 2026-12-09 00-00.json`. Bản `2026-12-02 09-00` bị xoá. Thư mục còn 7 bản, 03/12 tới 09/12 |
| 2 | Đồng hồ tới 23:59 | Không có bản nào khác của ngày 09/12 |
| 3 | Đồng hồ tới T5 10/12/2026 00:00 | Có `Snow Rise 2026-12-10 00-00.json`; bản 03/12 bị xoá; còn 7 bản |

#### TC-DL-03 · Máy ngủ qua 00:00 thì sao lưu lúc máy thức

| | |
|---|---|
| Truy về | FR-DL-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Mặc định, bản đã cài. Không có đồng hồ giả: đổi giờ Windows. Lúc T3 08/12 23:50 app đang chạy ở khay |
| Ghi chú | Thủ công vì cần máy ngủ thật. Điểm 3 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 23:50 cho máy ngủ | Không có bản mới |
| 2 | Đánh thức máy lúc T4 09/12 07:30 | Có bản của ngày 09/12, tên theo giờ lúc làm: `Snow Rise 2026-12-09 07-30.json` hay `07-31` nếu app làm sau khi qua phút. Bản 02/12 bị xoá |

#### TC-DL-04 · Bỏ app 10 ngày: không làm bù, 7 bản cũ còn nguyên

| | |
|---|---|
| Truy về | FR-DL-04, FR-DL-07 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. App đã thoát lúc T3 08/12 18:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T6 18/12/2026 08:30, mở app | Có đúng một bản mới `Snow Rise 2026-12-18 08-30.json`; không có bản nào của 09/12 tới 17/12. Bản 02/12 bị xoá; còn 03/12 tới 08/12 và 18/12 |

#### TC-DL-05 · Chỉ xoá file đúng mẫu tên

| | |
|---|---|
| Truy về | FR-DL-06, FR-DL-07, FR-DL-12 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định. Thư mục sao lưu có thêm: `Snow Rise 2026-12-01.json` (file xuất), `ghi-chu.txt`, `Snow Rise 2026-11-20 09-00.json`, `Snow Rise 2026-12-05 09-00 (2).json` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Dữ liệu | Chín dòng, mới ở trên: 08/12, 07/12, 06/12, hai dòng `05/12/2026 09:00` (dòng của bản `(2)` ở trên), 04/12, 03/12, 02/12, 20/11. Không có dòng cho `Snow Rise 2026-12-01.json` và `ghi-chu.txt` |
| 2 | Đồng hồ tới T4 09/12 00:00 | Có `Snow Rise 2026-12-09 00-00.json`. Bản 03/12, 02/12, 20/11 bị xoá; còn 7 bản: 09/12, 08/12, 07/12, 06/12, hai bản 05/12, 04/12. `Snow Rise 2026-12-01.json` và `ghi-chu.txt` còn nguyên |

#### TC-DL-06 · Chưa có hồ sơ thì không sao lưu

| | |
|---|---|
| Truy về | FR-DL-03, FR-DL-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Máy chưa có dữ liệu (chưa có hồ sơ). Thư mục `Documents\Snow Rise\Sao lưu` chưa có. App đã thoát. Đồng hồ: T3 08/12/2026 23:40 |
| Ghi chú | Bước 3: điểm 8 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, đi tới màn Chọn giờ làm việc | Không có bản sao lưu nào |
| 2 | Đồng hồ tới T4 09/12 00:00, cửa sổ vẫn ở onboarding | Không có bản sao lưu nào |
| 3 | Đi tiếp tới màn Kết nối agent, bấm Tiếp tục lúc 00:10 | Vào Hôm nay. Thư mục `Documents\Snow Rise\Sao lưu` được tạo, có `Snow Rise 2026-12-09 00-10.json` |
| 4 | Thoát hẳn; mở lại lúc 08:00 | Không có bản mới: bản lúc tạo hồ sơ là bản tự động của hôm nay |

#### TC-DL-07 · Sao lưu chạy nền không làm chậm thao tác

| | |
|---|---|
| Truy về | FR-DL-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-5NAM, bản đã cài. Thư mục `D:\SaoLuu` có sẵn, trống. Đo theo [`chung.md`](chung.md) (TEST-04) |
| Ghi chú | Thủ công vì là phép đo hiệu năng trên bản cài. Bước 2: điểm 12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Cài đặt › Dữ liệu đổi thư mục sang `D:\SaoLuu`; ngay sau đó, về Hôm nay thêm việc, kéo một việc, xong một việc | Mỗi thao tác phản hồi dưới 100 ms theo log (PERF-03). Không có toast hay dấu hiệu nào khi sao lưu xong |
| 2 | Xem `D:\SaoLuu` trong lúc app đang ghi | Chưa có file đúng mẫu tên mới cho tới khi ghi xong; xong thì có đúng một bản |
| 3 | Mở thư mục dữ liệu của app | Bản sao file DB trước migration (nếu có) nằm ở đây, không ở `D:\SaoLuu`, không hiện trong danh sách |

#### TC-DL-08 · File xuất và bản sao lưu gồm gì

| | |
|---|---|
| Truy về | FR-DL-01, FR-DL-02, CLD-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TUAN, thêm: một subtask đã xoá; một cuộc trò chuyện với agent có khối Đã thay đổi và một tin trong hàng chờ đang tạm ngưng; hai ghi nhớ; một lịch chạy. Google đã kết nối (Google giả, TEST-05), có sự kiện ngoài. Đã kiểm cập nhật hôm nay. Nhắc đầu ngày 07:00 đã tới giờ |
| Ghi chú | Bước 3: điểm 7 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xuất ra `Documents\Snow Rise 2026-12-08.json` | File JSON có ghi phiên bản schema |
| 2 | Đọc file | Có: hồ sơ và UUID của nó; việc ở cả bốn trạng thái, kể cả việc trong thùng rác; subtask (cả subtask đã xoá), series, timebox, nhật ký hoạt động; mục tiêu, channel, bản ghi thời gian; cuộc trò chuyện kèm khối Đã thay đổi và tin trong hàng chờ; hai ghi nhớ; lịch chạy; cài đặt của hồ sơ (timezone, lịch làm việc, giờ làm, Cài đặt › Thông báo, ID lịch Snow Rise, lịch Google được chọn) |
| 3 | Tìm trong file | Không có: token, tài khoản Google, sự kiện ngoài, bảng tip; giao diện, màn mở app, thư mục sao lưu, phím tắt toàn cục, tự khởi động, vị trí cửa sổ, công tắc tắt mọi lịch chạy, model và effort gần nhất; lần kiểm cập nhật, lời nhắc đã tới giờ, ngày của bản sao lưu gần nhất |
| 4 | Đọc bản `Snow Rise 2026-12-08 09-00.json` trong thư mục sao lưu | Cùng định dạng, cùng các phần có và không có như bước 2, 3 |

## 2. Cài đặt › Dữ liệu

#### TC-DL-09 · Bố cục mục Dữ liệu và danh sách bản sao lưu

| | |
|---|---|
| Truy về | FR-DL-09, FR-DL-12, FR-CD-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Thư mục sao lưu có thêm `Snow Rise 2026-12-08 09-00 (2).json`. Đồng hồ: T3 08/12/2026 23:50 |
| Ghi chú | Bước 4: điểm 2. Bước 5: điểm 15 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Dữ liệu | Theo thứ tự: nhãn Thư mục sao lưu, đường dẫn đầy đủ tới `Documents\Snow Rise\Sao lưu`, "Đổi…", "Mở thư mục"; danh sách; "Xuất…" và "Nhập…" ở cuối. Không có công tắc, "Sao lưu ngay", chữ giải thích hay dòng đỏ |
| 2 | Xem danh sách | Tám dòng, mới ở trên: hai dòng `08/12/2026 09:00` (dòng của bản `(2)` ở trên), rồi `07/12/2026 09:00` tới `02/12/2026 09:00`; mỗi dòng một nút Khôi phục |
| 3 | Để mục Dữ liệu mở, đồng hồ tới T4 09/12 00:00 | Dòng `09/12/2026 00:00` hiện ngay ở đầu. Danh sách còn 7 dòng: 09/12, hai dòng 08/12, 07/12, 06/12, 05/12, 04/12 |
| 4 | Ghi rác vào giữa `Snow Rise 2026-12-05 09-00.json`. Bấm mục Chung rồi mục Dữ liệu | Dòng `05/12/2026 09:00` vẫn hiện như các dòng khác |
| 5 | Xoá mọi file trong thư mục sao lưu. Bấm mục Chung rồi mục Dữ liệu | Danh sách trống, không có chữ nào ở chỗ danh sách |

#### TC-DL-10 · Đổi thư mục sao lưu

| | |
|---|---|
| Truy về | FR-DL-10, FR-DL-07, FR-DL-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Thư mục `D:\SaoLuu` có sẵn, trống. Mục Cài đặt › Dữ liệu đang mở |
| Ghi chú | Bước 1 đến 3: điểm 13 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 10:00 bấm "Đổi…" | Hộp chọn thư mục của Windows mở ở `Documents\Snow Rise\Sao lưu` |
| 2 | Huỷ hộp | Đường dẫn không đổi. Không có bản sao lưu mới ở đâu |
| 3 | Bấm "Đổi…", chọn lại `Documents\Snow Rise\Sao lưu` | Không đổi gì, không có bản mới |
| 4 | Lúc 10:20 bấm "Đổi…", chọn `D:\SaoLuu` | Đường dẫn thành `D:\SaoLuu`, không có nút Lưu. `D:\SaoLuu` có `Snow Rise 2026-12-08 10-20.json`. Danh sách chỉ một dòng `08/12/2026 10:20`. `Documents\Snow Rise\Sao lưu` còn nguyên 7 bản |
| 5 | Đồng hồ tới T4 09/12 00:00 | Bản mới vào `D:\SaoLuu`, thư mục này có 2 bản. Thư mục cũ vẫn 7 bản, không bản nào bị xoá |
| 6 | Thoát hẳn; mở lại lúc 08:00 cùng ngày 09/12 | Không có bản mới: hôm nay đã có bản 00:00 |

#### TC-DL-11 · Mở thư mục

| | |
|---|---|
| Truy về | FR-DL-11 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Mặc định, bản đã cài. Thư mục sao lưu là `D:\SaoLuu`, có một bản |
| Ghi chú | Thủ công vì File Explorer là cửa sổ của Windows. Bước 2: điểm 14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Cài đặt › Dữ liệu bấm "Mở thư mục" | File Explorer mở ở `D:\SaoLuu` |
| 2 | Xoá `D:\SaoLuu` trong File Explorer. Về app, bấm "Mở thư mục" | Toast lỗi "Không tìm thấy thư mục"; File Explorer không mở cửa sổ mới. Danh sách trống |

#### TC-DL-12 · Hai máy dùng chung một thư mục sao lưu

| | |
|---|---|
| Truy về | FR-DL-04, FR-DL-07, FR-DL-12 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Máy A và máy B (hoặc hai thư mục dữ liệu riêng), cùng chọn thư mục sao lưu `E:\OneDrive\SaoLuu`. Thư mục có bảy bản của máy A, 02/12 tới 08/12 lúc 09:00. Máy B chưa sao lưu hôm nay |
| Ghi chú | Điểm 1, điểm 7 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 09:30 mở app ở máy B | Máy B vẫn làm bản `Snow Rise 2026-12-08 09-30.json`: máy A đã có bản hôm nay không làm máy B bỏ qua. Bản 02/12 của máy A bị xoá; còn 7 bản |
| 2 | Mở Cài đặt › Dữ liệu ở máy A | Danh sách 7 dòng, gồm cả `08/12/2026 09:30` của máy B ở đầu |

## 3. Xuất

#### TC-DL-13 · Xuất ra một file

| | |
|---|---|
| Truy về | FR-DL-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện (bước 1–3, 5), Thủ công (bước 4) |
| Tiền điều kiện | Mặc định. Mục Cài đặt › Dữ liệu đang mở |
| Ghi chú | Bước 4 thủ công vì File Explorer là cửa sổ của Windows. Bước 4, 5: điểm 16 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Xuất…" | Hộp lưu file của Windows mở ở `Documents`, tên sẵn `Snow Rise 2026-12-08.json`, loại file `.json` |
| 2 | Huỷ hộp | Không có file mới, không có toast |
| 3 | Bấm "Xuất…", bấm Lưu | Có `Documents\Snow Rise 2026-12-08.json` với nội dung theo TC-DL-08. Toast "Đã xuất" kèm nút "Mở thư mục" |
| 4 | Bấm "Mở thư mục" trên toast | File Explorer mở ở `Documents`, file `Snow Rise 2026-12-08.json` được chọn sẵn |
| 5 | Bấm "Xuất…", bấm Lưu với cùng tên | Hộp của Windows hỏi ghi đè; đồng ý thì file được thay, toast "Đã xuất" |

#### TC-DL-14 · File xuất trong thư mục sao lưu không bị tính; xuất lỗi

| | |
|---|---|
| Truy về | FR-DL-13, FR-DL-07 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện (bước 1–2), Thủ công (bước 3) |
| Tiền điều kiện | Mặc định. Đồng hồ: T3 08/12/2026 23:50. Ổ ảo `F:` 10 MB đã đầy |
| Ghi chú | Bước 3 thủ công vì cần ổ đầy thật. Bước 3: điểm 16 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xuất vào `Documents\Snow Rise\Sao lưu` với tên sẵn | `Snow Rise 2026-12-08.json` có trong thư mục. Danh sách ở mục Dữ liệu không có dòng mới |
| 2 | Đồng hồ tới T4 09/12 00:00 | Bản 02/12 bị xoá; `Snow Rise 2026-12-08.json` còn nguyên |
| 3 | Xuất vào `F:\` | Toast lỗi "Không xuất được". `F:\` không có file `Snow Rise 2026-12-09.json` nào, kể cả file dở |

## 4. Nhập và khôi phục

#### TC-DL-15 · Khôi phục một bản từ danh sách, rồi quay lại dữ liệu ngay trước đó

| | |
|---|---|
| Truy về | FR-DL-14, FR-DL-17, FR-DL-07 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Lúc 09:30 đã tạo việc "Gọi thợ sửa máy lạnh" xếp hôm nay. Đồng hồ: 10:15. Mục Cài đặt › Dữ liệu đang mở |
| Ghi chú | Bước 1: điểm 21. Bước 4, 5: điểm 28 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Khôi phục" ở dòng `07/12/2026 09:00` | Không có dialog. App về Hôm nay (màn mở app). Không có việc "Gọi thợ sửa máy lạnh"; dữ liệu như bản 07/12. Không có toast "Đã nhập" |
| 2 | Mở Cài đặt › Dữ liệu | Dòng mới `08/12/2026 10:15` ở đầu danh sách. Dòng 02/12 không còn; 7 dòng |
| 3 | Lúc 10:20 bấm "Khôi phục" ở dòng `08/12/2026 10:15` | Về Hôm nay; có lại "Gọi thợ sửa máy lạnh". Danh sách có thêm `08/12/2026 10:20`; dòng 03/12 không còn |
| 4 | Lúc 10:25 bấm "Khôi phục" ở dòng cũ nhất, `04/12/2026 09:00` | Về Hôm nay, dữ liệu như bản 04/12. Danh sách 8 dòng: `08/12/2026 10:25` ở đầu, dòng 04/12 vẫn còn ở cuối |
| 5 | Đồng hồ tới T4 09/12 00:00 | Có bản `2026-12-09 00-00`. Bản 05/12 và 04/12 bị xoá; còn 7 dòng |

#### TC-DL-16 · Nhập file của máy khác

| | |
|---|---|
| Truy về | FR-DL-14, FR-DL-17 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Máy này: giao diện Tối, màn mở app Bảng, thư mục sao lưu `D:\SaoLuu`. Mục Cài đặt › Dữ liệu đang mở |
| Ghi chú | Bước 1: điểm 17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Nhập…" | Hộp mở file của Windows mở ở `Documents`, chỉ hiện file `.json` |
| 2 | Huỷ hộp | Không có gì đổi, không có bản sao lưu mới |
| 3 | Bấm "Nhập…", chọn `may-a.json` | Không có dialog. App về Bảng. UUID hồ sơ là `U-A`; có "Việc của máy A"; giờ làm 08:00–17:00. Giao diện vẫn Tối; thư mục sao lưu vẫn `D:\SaoLuu` |
| 4 | Đọc bản mới nhất trong `D:\SaoLuu` | Là bản trước khi nhập: UUID hồ sơ của MAU-TUAN, dữ liệu MAU-TUAN |

#### TC-DL-17 · Nhập khi timer và lượt agent đang chạy

| | |
|---|---|
| Truy về | FR-DL-17, FR-AG-17, FR-TT-18 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả, lần dò đạt. Việc A "Viết báo cáo tuần" xếp 08/12. Kịch bản agent giả: lượt ở cuộc C1 chạy 300 giây, giây thứ 5 tạo việc "Đặt lịch họp". Đồng hồ: 10:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Lúc 10:10 gửi một tin ở C1; mở cuộc C2, gửi một tin | Lượt C1 đang chạy, đã tạo "Đặt lịch họp". Tin ở C2 nằm trong hàng chờ của C2 |
| 2 | Lúc 10:12, ở Cài đặt › Dữ liệu bấm "Khôi phục" ở dòng `07/12/2026 09:00` | App về Hôm nay, dữ liệu như bản 07/12. Không có timer chạy, không có lượt agent nào chạy |
| 3 | Lúc 10:15 bấm "Khôi phục" ở dòng `08/12/2026 10:12` (bản trước khi nhập ở bước 2) | A có bản ghi thời gian 10:00–10:12. Có "Đặt lịch họp". C1 có chữ đã hiện kèm dấu "Đã dừng" và khối Đã thay đổi. Hàng chờ của C2 trống: hàng chờ bị bỏ trước khi sao lưu |

#### TC-DL-18 · File hỏng hay không phải của Snow Rise

| | |
|---|---|
| Truy về | FR-DL-15, FR-DL-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Timer của việc A đang chạy từ 09:00. Mục Cài đặt › Dữ liệu đang mở |
| Ghi chú | Bước 3: điểm 2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Nhập…", chọn `khac.json` | Toast lỗi "Không mở được bản sao lưu này", không có dialog. Vẫn ở Cài đặt › Dữ liệu. Dữ liệu không đổi; timer của A vẫn chạy; không có bản sao lưu mới |
| 2 | Bấm "Nhập…", chọn `hong.json` | Như bước 1 |
| 3 | Ghi rác vào giữa `Snow Rise 2026-12-07 09-00.json`. Bấm "Khôi phục" ở dòng `07/12/2026 09:00` | Như bước 1. Dòng 07/12 vẫn ở danh sách |

#### TC-DL-19 · File của schema mới hơn và cũ hơn

| | |
|---|---|
| Truy về | FR-DL-15, FR-DL-16, CLD-12 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Mục Cài đặt › Dữ liệu đang mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Nhập…", chọn `moi-hon.json` | Toast lỗi "Cần bản Snow Rise mới hơn để mở bản sao lưu này" kèm nút "Cập nhật". Dữ liệu không đổi, không có bản sao lưu mới |
| 2 | Bấm "Cập nhật" trên toast | Cài đặt › Cập nhật |
| 3 | Về mục Dữ liệu, bấm "Nhập…", chọn `cu-hon.json` | Nhập được: app về Hôm nay, có "Việc từ bản cũ". Có bản trước khi nhập |
| 4 | Xuất ra một file, đọc phiên bản schema | Là phiên bản schema của app, không phải của `cu-hon.json` |

#### TC-DL-20 · Sau khi nhập: Hoàn tác, nhắc, lịch chạy, hàng chờ

| | |
|---|---|
| Truy về | FR-DL-18 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định (Nhắc đầu ngày 07:00 hôm nay đã tới giờ). Agent giả, lần dò đạt |
| Dữ liệu | `nhap.json`: xuất từ MAU-TUAN, thêm: Nhắc đầu ngày lúc 10:00; cuộc C3 có một tin trong hàng chờ; lịch chạy L1 lúc 09:00 và L2 lúc 11:00, hằng ngày, đang bật |
| Ghi chú | Bước 3: điểm 6. Bước 4: điểm 19 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 09:05 xoá việc B, đổi tiêu đề việc A | Toast Hoàn tác của lần xoá |
| 2 | Lúc 09:10 nhập `nhap.json` | Về Hôm nay |
| 3 | Nhấn Ctrl+Z | Không có gì được hoàn tác: lịch sử Hoàn tác trống |
| 4 | Mở tab Agent, mở cuộc C3 | Hàng chờ của C3 có một tin, đang tạm ngưng (có nút ▶), không tự chạy |
| 5 | Đồng hồ tới 10:05 | Không báo Nhắc đầu ngày lúc 10:00: hôm nay lời nhắc này đã tới giờ lúc 07:00 |
| 6 | Đồng hồ tới 11:05 | L1 không chạy bù. L2 chạy lúc 11:00, tạo một cuộc mới mang dấu lịch chạy |

#### TC-DL-21 · Bản sao lưu trước khi nhập không ghi được thì không nhập

| | |
|---|---|
| Truy về | FR-DL-17, FR-DL-19, FR-DL-20 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng thư mục sao lưu là `D:\SaoLuu` và đã bị gỡ quyền ghi sau lần sao lưu lúc mở app. Timer của việc A chạy từ 09:00. Mục Cài đặt › Dữ liệu đang mở |
| Ghi chú | Điểm 18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 09:20 bấm "Nhập…", chọn `may-a.json` | Timer của A dừng, A có bản ghi 09:00–09:20. Toast lỗi "Không sao lưu được dữ liệu hiện có nên chưa nhập". Dữ liệu vẫn là MAU-TUAN, UUID hồ sơ không đổi. Vẫn ở Cài đặt › Dữ liệu, có dòng đỏ "Không ghi được vào thư mục này" dưới đường dẫn. Không có thông báo "Không sao lưu được dữ liệu" |

#### TC-DL-22 · Khôi phục bản cũ: trôi, purge, timezone

| | |
|---|---|
| Truy về | FR-DL-18 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định |
| Dữ liệu | `cu.json`: bản sao lưu làm lúc T2 02/11/2026 09:00; việc X trong thùng rác, xoá lúc T7 31/10/2026 10:00; việc Y xếp T3 03/11, chưa xong; timezone `Asia/Tokyo` |
| Ghi chú | Bước 3: điểm 4. Bước 2: điểm 20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `cu.json` | Y trôi vào cuối Nháp ngay; nhật ký ghi "Trôi vào Lưu trữ" lúc T7 07/11/2026 00:00 (hết ngày thứ 4 bị hoãn là T6 06/11; bước trôi coi như chưa có lần chạy trước) |
| 2 | Đọc timezone của hồ sơ | `Asia/Ho_Chi_Minh` (theo Windows), không phải `Asia/Tokyo` |
| 3 | Đồng hồ tới T4 09/12/2026 00:00 | X bị purge (quá 30 ngày sau lúc xoá): không còn ở Cài đặt › Thùng rác, không còn trong DB |

#### TC-DL-23 · Hai bản trong cùng một phút

| | |
|---|---|
| Truy về | FR-DL-06, FR-DL-12 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Đồng hồ: T3 08/12/2026 09:00:20, bản `Snow Rise 2026-12-08 09-00.json` vừa được làm lúc mở app |
| Ghi chú | Điểm 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 09:00:40 bấm "Khôi phục" ở dòng `08/12/2026 09:00` | Bản trước khi nhập tên `Snow Rise 2026-12-08 09-00 (2).json`. `Snow Rise 2026-12-08 09-00.json` không bị ghi đè, nội dung như trước. Nhập xong, về Hôm nay |
| 2 | Mở Cài đặt › Dữ liệu | Hai dòng `08/12/2026 09:00` ở đầu; dòng của bản `(2)` ở trên. Còn 7 dòng: bản 02/12 bị xoá |

## 5. Sao lưu lỗi

#### TC-DL-24 · Thư mục không ghi được: thông báo một lần mỗi ngày, dòng đỏ, thử lại

| | |
|---|---|
| Truy về | FR-DL-19, FR-DL-20, FR-DL-21 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN, bản đã cài, tự khởi động bật. Không có đồng hồ giả: đổi giờ Windows. Thư mục sao lưu `D:\SaoLuu`, đã gỡ quyền ghi; chưa có bản của 08/12. App đã thoát |
| Ghi chú | Thủ công vì thông báo Windows cần Windows thật (WIN-06). Bước 1: điểm 22. Bước 3: điểm 23 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khởi động lại Windows lúc T3 08/12 09:00 (app tự chạy, chỉ icon khay) | Thông báo Windows "Không sao lưu được dữ liệu", dòng 2 `D:\SaoLuu`, âm mặc định của Windows. `D:\SaoLuu` không có file mới |
| 2 | Bấm thông báo | Cửa sổ app hiện ở Cài đặt › Dữ liệu. Dòng đỏ "Không ghi được vào thư mục này" dưới đường dẫn |
| 3 | Thoát hẳn; lúc 10:00 mở lại bằng menu Start, mở Cài đặt › Dữ liệu | Không có thông báo hay toast: hôm nay đã báo. Không có file mới. Dòng đỏ vẫn hiện |
| 4 | Thoát hẳn. Trả quyền ghi cho `D:\SaoLuu`. Lúc 10:30 mở lại, mở Cài đặt › Dữ liệu | Có `Snow Rise 2026-12-08 10-30.json`. Dòng đỏ không còn |
| 5 | Gỡ quyền ghi lần nữa. Đóng cửa sổ xuống khay; đổi giờ Windows tới T4 09/12 00:00 | Thông báo Windows "Không sao lưu được dữ liệu" của ngày 09/12 |

#### TC-DL-25 · Ổ đầy, thư mục mất; cửa sổ có focus thì là toast; đổi thư mục để sửa

| | |
|---|---|
| Truy về | FR-DL-19, FR-DL-20, FR-DL-21, FR-DL-04, FR-DL-05, FR-DL-10 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN, bản đã cài. Không có đồng hồ giả: đổi giờ Windows. Thư mục sao lưu `F:\SaoLuu` trên ổ ảo 10 MB đã đầy. Hôm nay T3 08/12 đã có bản. Thư mục `D:\SaoLuu2` có sẵn. Lúc 23:50 cửa sổ app có focus, ở Hôm nay |
| Ghi chú | Thủ công vì cần ổ đầy thật. Bước 1: điểm C. Bước 4: điểm 10. Bước 5: điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi giờ Windows tới T4 09/12 00:00, cửa sổ app vẫn có focus | Toast 6 giây "Không sao lưu được dữ liệu" / `F:\SaoLuu`, không có thông báo Windows. `F:\SaoLuu` không có file đúng mẫu tên mới, kể cả file dở |
| 2 | Bấm toast | Cài đặt › Dữ liệu, có dòng đỏ dưới đường dẫn |
| 3 | Bấm "Đổi…", chọn `D:\SaoLuu2` | `D:\SaoLuu2` có một bản mới. Dòng đỏ mất |
| 4 | Thoát hẳn; mở lại lúc 08:00 cùng ngày | Không có bản mới: bản lúc đổi thư mục là bản của hôm nay. Không có thông báo |
| 5 | Thoát hẳn. Xoá `D:\SaoLuu2`. Đổi giờ Windows tới T5 10/12 08:00, mở app | Toast "Không sao lưu được dữ liệu" / `D:\SaoLuu2`. `D:\SaoLuu2` không được tạo lại. Cài đặt › Dữ liệu có dòng đỏ, danh sách trống |

## 6. DB hỏng: màn Khôi phục dữ liệu

#### TC-DL-26 · DB hỏng thì khôi phục từ bản mới nhất

| | |
|---|---|
| Truy về | FR-DL-22, FR-DL-23, FR-DL-25, SAFE-02 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Lúc 09:30 đã tạo việc "Gọi thợ sửa máy lạnh" |
| Ghi chú | Bước 3: điểm 24 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lúc 09:40 thoát hẳn. Ghi rác vào giữa file DB. Lúc 09:45 mở app | Splash, rồi màn Khôi phục dữ liệu: không có thanh điều hướng trái, không có thanh bên phải. Dòng tiêu đề "Không mở được dữ liệu", `08/12/2026 09:00`, nút "Khôi phục", link "Chọn bản khác…". Không có đoạn giải thích, không có "Bắt đầu mới" |
| 2 | Xem thư mục dữ liệu của app | File DB hỏng đã được đổi tên kèm ngày giờ, còn nguyên nội dung |
| 3 | Bấm "Khôi phục" | Nút thành "Đang khôi phục…", disable; rồi vào Hôm nay. Dữ liệu như bản 09:00: không có "Gọi thợ sửa máy lạnh". Thư mục sao lưu không có bản mới |
| 4 | Xem thư mục dữ liệu của app | File DB hỏng đã đổi tên ở bước 2 vẫn còn |

#### TC-DL-27 · Bản mới nhất hỏng: dòng đỏ, "Bắt đầu mới" hiện, chọn bản khác

| | |
|---|---|
| Truy về | FR-DL-23, FR-DL-25, FR-DL-16 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Bản `Snow Rise 2026-12-08 09-00.json` bị ghi rác. App đã thoát; file DB bị ghi rác |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Màn Khôi phục dữ liệu với `08/12/2026 09:00`, không có "Bắt đầu mới" |
| 2 | Bấm "Khôi phục" | Dòng đỏ "Không mở được bản sao lưu này" dưới nút, không có nút kèm. Link "Bắt đầu mới" hiện dưới dòng đỏ |
| 3 | Bấm "Chọn bản khác…" | Hộp chọn file mở ở `Documents\Snow Rise\Sao lưu` |
| 4 | Chọn `Documents\moi-hon.json` | Dòng đỏ "Cần bản Snow Rise mới hơn để mở bản sao lưu này", không có nút "Cập nhật". "Bắt đầu mới" vẫn hiện |
| 5 | Bấm "Chọn bản khác…", chọn `Snow Rise 2026-12-07 09-00.json` | Vào Hôm nay, dữ liệu như bản 07/12 |

#### TC-DL-28 · Không có bản sao lưu: "Chọn bản sao lưu…" và "Bắt đầu mới"

| | |
|---|---|
| Truy về | FR-DL-24, FR-DL-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng thư mục sao lưu trống và hôm nay chưa có bản tự động. Google đã kết nối `tk-a@example.com` (Google giả, TEST-05). App đã thoát; file DB bị ghi rác |
| Ghi chú | Bước 4: điểm 5 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Màn Khôi phục dữ liệu chỉ có dòng tiêu đề, nút "Chọn bản sao lưu…" và link "Bắt đầu mới" |
| 2 | Bấm "Chọn bản sao lưu…" rồi huỷ hộp | Hộp mở ở `Documents\Snow Rise\Sao lưu`. Huỷ thì ở lại màn |
| 3 | Bấm "Bắt đầu mới" | Màn Giới thiệu, không có Splash |
| 4 | Đi tới màn Kết nối lịch | Hiện đã kết nối `tk-a@example.com` |
| 5 | Đi tiếp, bấm Tiếp tục ở màn Kết nối agent | Vào Hôm nay, trống; có hai channel "Công việc", "Cá nhân". Thư mục sao lưu vẫn `Documents\Snow Rise\Sao lưu`, có một bản mới mang giờ lúc bấm Tiếp tục. File DB hỏng đã đổi tên vẫn còn |

#### TC-DL-29 · Màn Khôi phục dữ liệu khi app tự chạy cùng Windows

| | |
|---|---|
| Truy về | FR-DL-22 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Mặc định, bản đã cài, tự khởi động bật. Không có đồng hồ giả: đổi giờ Windows. Lúc T3 08/12 06:40 thoát hẳn app và ghi rác vào file DB |
| Ghi chú | Thủ công vì cần Windows khởi động thật và phím tắt toàn cục. Điểm 25 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khởi động lại Windows lúc 06:50. Chờ tới 07:05 | Chỉ có icon khay, không có cửa sổ. Không có Nhắc đầu ngày lúc 07:00. Không có bản sao lưu mới |
| 2 | Nhấn Ctrl+Alt+N | Cửa sổ app mở ở màn Khôi phục dữ liệu, không có Splash; không có cửa sổ Thêm việc nhanh |
| 3 | Đóng cửa sổ (×); bấm icon khay | Cửa sổ ẩn xuống khay; bấm icon thì hiện lại ở màn Khôi phục dữ liệu |

## 7. Máy mới: khôi phục ở onboarding

#### TC-DL-30 · Khôi phục từ màn Giới thiệu

| | |
|---|---|
| Truy về | FR-DL-26, FR-DL-27, CLD-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Máy chưa có dữ liệu, chưa kết nối Google. Agent giả, lần dò đạt. `Documents\Snow Rise\Sao lưu` có `Snow Rise 2026-12-07 22-10.json`, chép từ máy cũ: MAU-TUAN, hồ sơ UUID `U-CU`, giờ làm 08:00–17:00 |
| Ghi chú | Bước 1: điểm 26 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Splash, rồi màn Giới thiệu, có link "Khôi phục từ bản sao lưu" dưới nút "Bắt đầu nào" |
| 2 | Bấm link, rồi huỷ hộp | Hộp chọn file mở ở `Documents\Snow Rise\Sao lưu`. Huỷ thì ở lại màn Giới thiệu |
| 3 | Bấm link, chọn `Snow Rise 2026-12-07 22-10.json` | Vào Hôm nay, không qua màn Chọn giờ làm việc, Kết nối lịch, Kết nối agent; thanh bên không tự mở tab Agent |
| 4 | Đọc DB | Đúng một hồ sơ, UUID `U-CU`. Channel, việc, cài đặt của hồ sơ như trong file, giờ làm 08:00–17:00; không có channel hay cài đặt mặc định nào của FR-OB-23 ngoài những gì có trong file |
| 5 | Xem thư mục sao lưu | Có đúng một bản mới, mang giờ lúc chọn file, chứa dữ liệu vừa khôi phục (UUID `U-CU`): bản tự động của hôm nay. Không có bản trước khi nhập |
| 6 | Mở tab Agent | Khung trò chuyện (lần dò lúc khởi động đạt) |

#### TC-DL-31 · File lỗi ở màn Giới thiệu

| | |
|---|---|
| Truy về | FR-DL-26, FR-DL-27, FR-DL-16 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Máy chưa có dữ liệu. Thư mục `Documents\Snow Rise\Sao lưu` chưa có |
| Ghi chú | Bước 1: điểm 26 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app; ở màn Giới thiệu bấm "Khôi phục từ bản sao lưu" | Hộp chọn file mở ở `Documents` |
| 2 | Chọn `khac.json` | Dòng đỏ "Không mở được bản sao lưu này" dưới link. Ở lại màn Giới thiệu; DB không có hồ sơ |
| 3 | Bấm link, chọn `moi-hon.json` | Dòng đỏ "Cần bản Snow Rise mới hơn để mở bản sao lưu này", không có nút |
| 4 | Bấm "Bắt đầu nào" | Màn Chọn giờ làm việc như thường |

## 8. Agent

#### TC-DL-32 · Agent không xuất, nhập, khôi phục được

| | |
|---|---|
| Truy về | FR-DL-28 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định. Agent giả |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Liệt kê tool của MCP local | Không có tool nào để xuất, nhập, khôi phục, đọc bản sao lưu hay đổi thư mục sao lưu |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-DL-01 | TC-DL-08 |
| FR-DL-02 | TC-DL-08 |
| FR-DL-03 | TC-DL-01, TC-DL-06 |
| FR-DL-04 | TC-DL-01, TC-DL-02, TC-DL-06, TC-DL-03, TC-DL-04, TC-DL-12, TC-DL-25 |
| FR-DL-05 | TC-DL-01, TC-DL-25 |
| FR-DL-06 | TC-DL-01, TC-DL-05, TC-DL-23 |
| FR-DL-07 | TC-DL-02, TC-DL-04, TC-DL-05, TC-DL-10, TC-DL-12, TC-DL-14, TC-DL-15 |
| FR-DL-08 | TC-DL-07 |
| FR-DL-09 | TC-DL-09 |
| FR-DL-10 | TC-DL-10, TC-DL-25 |
| FR-DL-11 | TC-DL-11 |
| FR-DL-12 | TC-DL-05, TC-DL-09, TC-DL-10, TC-DL-12, TC-DL-23 |
| FR-DL-13 | TC-DL-13, TC-DL-14 |
| FR-DL-14 | TC-DL-15, TC-DL-16 |
| FR-DL-15 | TC-DL-18, TC-DL-19 |
| FR-DL-16 | TC-DL-18, TC-DL-19, TC-DL-27, TC-DL-31 |
| FR-DL-17 | TC-DL-15, TC-DL-16, TC-DL-17, TC-DL-21 |
| FR-DL-18 | TC-DL-20, TC-DL-22 |
| FR-DL-19 | TC-DL-21, TC-DL-24, TC-DL-25 |
| FR-DL-20 | TC-DL-21, TC-DL-24, TC-DL-25 |
| FR-DL-21 | TC-DL-24, TC-DL-25 |
| FR-DL-22 | TC-DL-26, TC-DL-29 |
| FR-DL-23 | TC-DL-26, TC-DL-27 |
| FR-DL-24 | TC-DL-28 |
| FR-DL-25 | TC-DL-26, TC-DL-27, TC-DL-28 |
| FR-DL-26 | TC-DL-30, TC-DL-31 |
| FR-DL-27 | TC-DL-30, TC-DL-31 |
| FR-DL-28 | TC-DL-32 |
| FR-CD-13 | TC-DL-09 |
| FR-AG-17, FR-TT-18 | TC-DL-17 |
| CLD-05 | TC-DL-30 |
| CLD-12 | TC-DL-19 |
| CLD-13 | TC-DL-08 |
| SAFE-02 | TC-DL-26 |
