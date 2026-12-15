# Test case nhóm Windows

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#68), sửa theo #22 (#76); tên hiển thị theo #100 (#103); thêm cửa sổ hẹp theo #110, điểm suy ra đã duyệt (#148)

Test case cho [`features/windows.md`](../features/windows.md) và cho WIN-01 đến WIN-12 của [SRS mục 4](../SRS.md#4-yêu-cầu-riêng-cho-windows), theo khuôn [`khuon.md`](khuon.md). Môi trường và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #20, [ADR-0014](../../adr/0014-mot-popup-them-viec-toi-gian-cho-moi-diem-vao.md), [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md).

Bước nào kiểm một điểm suy ra của `windows.md` mục 7 thì Ghi chú nêu số của điểm đó.

Phần lớn test ở đây là **Thủ công**: khay, focus giữa các app, phím tắt toàn cục, Task Manager, khởi động lại Windows, nhiều màn hình và lớp cửa sổ trên app toàn màn hình cần Windows thật. Ghi chú của từng test nêu phần cần Windows thật. Test chỉ chạm giao diện trong app (ô phím ở Cài đặt › Windows) hay chỉ cần đo vị trí chuột chính xác là **Giao diện**.

**Mặc định riêng của file này** (khác khuôn mục 6): MAU-TUAN; onboarding đã xong; một màn hình 1920×1080, tỉ lệ 100%, taskbar ở mép dưới cao 48 px, nên vùng làm việc là 1920×1032; app đang chạy, cửa sổ app đang hiện ở màn Hôm nay và có focus; phím Thêm việc nhanh Ctrl+Alt+N, phím bấm giờ Ctrl+Alt+Space; tự khởi động bật; không có timer chạy. Test Thủ công dùng đồng hồ thật. Test case ghi khác thì theo test case.

**App thử chiếm phím:** một chương trình nhỏ đăng ký một tổ hợp phím toàn cục với Windows và giữ nó tới khi tắt, để giả "phím đang được phần mềm khác dùng". Test ghi "App thử chiếm Ctrl+Alt+K" là chạy nó với tổ hợp đó.

---

## 1. Mở app

#### TC-WIN-01 · Windows tự chạy app thì chỉ có icon khay

| | |
|---|---|
| Truy về | FR-WIN-01, FR-WIN-33, WIN-04 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | App đang chạy, cửa sổ đang hiện ở màn Bảng |
| Ghi chú | Thủ công vì cần khởi động lại Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khởi động lại Windows, đăng nhập | Icon Snow Rise có ở khay. Không có cửa sổ app, widget hay cửa sổ Thêm việc nhanh nào hiện. Task Manager có đúng một tiến trình Snow Rise |
| 2 | Bấm trái icon khay | Cửa sổ app hiện ở màn Hôm nay, có focus |

#### TC-WIN-02 · Mở bằng tay thì cửa sổ lên trước ở Hôm nay

| | |
|---|---|
| Truy về | FR-WIN-02, WIN-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Dữ liệu | Việc A "Viết báo cáo" xếp hôm nay, chưa xong |
| Ghi chú | Thủ công vì cần menu Start và mở lần hai. Bước 3, 4: điểm 3 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch. Đóng cửa sổ bằng ×. Mở Snow Rise từ menu Start | Cửa sổ app hiện ở màn Hôm nay, có focus. Task Manager vẫn một tiến trình |
| 2 | Mở màn Bảng, thu nhỏ cửa sổ. Mở Snow Rise bằng shortcut ngoài desktop | Cửa sổ khôi phục về kích thước trước khi thu nhỏ, ở màn Hôm nay |
| 3 | Mở màn Lưu trữ, mở Chi tiết việc của một việc. Bấm vào một app khác cho nó che cửa sổ app. Mở Snow Rise từ menu Start | Cửa sổ app lên trước, ở màn Hôm nay; popup Chi tiết việc đã đóng |
| 4 | Bấm ▶ trên A (màn Tập trung mở, timer chạy). Đóng cửa sổ bằng ×. Mở Snow Rise từ menu Start | Cửa sổ ở màn Hôm nay; dòng A có ⏸ và Thực tế đang chạy; vẫn chỉ một timer |

#### TC-WIN-03 · Installer chạy app ở bước cuối

| | |
|---|---|
| Truy về | FR-WIN-03, UPD-01 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Máy chưa từng cài Snow Rise. Có file installer của bản đang thử |
| Ghi chú | Thủ công vì cần installer. Bước 3: điểm 4 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy installer tới bước cuối | Bước cuối có ô "Chạy Snow Rise", đang được chọn |
| 2 | Bấm Xong | Installer đóng, cửa sổ app mở ở onboarding |
| 3 | Đi hết onboarding. Thoát hẳn từ khay. Chạy lại installer (cài đè), giữ ô được chọn, bấm Xong | Cửa sổ app mở ở màn Hôm nay, không vào onboarding |
| 4 | Thoát hẳn. Chạy lại installer, bỏ chọn ô "Chạy Snow Rise", bấm Xong | Installer đóng. Không có tiến trình Snow Rise, không có icon khay |

## 2. Đóng, thu nhỏ, thoát hẳn

#### TC-WIN-04 · × và Alt+F4 đưa app chạy nền, không báo gì

| | |
|---|---|
| Truy về | FR-WIN-04, WIN-02 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Hồ sơ vừa xong onboarding (MAU-TRONG), chưa từng đóng cửa sổ lần nào. Thêm việc A "Viết báo cáo" xếp hôm nay |
| Ghi chú | Thủ công vì cần taskbar, khay và Task Manager. Bước 4: điểm 5 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm × ở khối nút góc phải trên | Cửa sổ ẩn. Không có toast, không có thông báo Windows, không có dòng báo nào. Taskbar không còn nút Snow Rise. Icon khay còn; Task Manager còn tiến trình |
| 2 | Bấm trái icon khay. Nhấn Alt+F4 | Như bước 1 |
| 3 | Mở lại từ khay. Bấm ▶ trên A rồi nhấn Alt+F4. Chờ 2 phút, mở lại từ khay | Trong lúc ẩn, widget hiện với A, `0:01:..` nhảy giây. Mở lại thì Thực tế của A khoảng 2 phút, timer vẫn chạy |
| 4 | Bấm chuột phải vùng trống của header, chọn Đóng ở menu hệ thống | Như bước 1 |

#### TC-WIN-05 · – thu nhỏ, vẫn có nút trên taskbar

| | |
|---|---|
| Truy về | FR-WIN-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần taskbar thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm – ở khối nút | Cửa sổ thu nhỏ. Taskbar vẫn có nút Snow Rise |
| 2 | Bấm nút Snow Rise trên taskbar | Cửa sổ khôi phục ở màn và kích thước như trước khi thu nhỏ |

#### TC-WIN-06 · Thoát hẳn chỉ từ menu khay, không hỏi

| | |
|---|---|
| Truy về | FR-WIN-06, FR-WIN-07, FR-WIN-31, FR-TT-18, WIN-02, WIN-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Dữ liệu | Việc A "Viết báo cáo" xếp hôm nay, Kế hoạch 1 giờ, chưa có timebox |
| Ghi chú | Thủ công vì cần khay, phím toàn cục và tiến trình thật. Lượt agent bị ngắt khi thoát: TC-AG-54 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở cửa sổ app, nhấn Ctrl+Q, rồi Alt+F4 | Ctrl+Q không có tác dụng. Alt+F4 chỉ đưa app chạy nền (TC-WIN-04); tiến trình còn |
| 2 | Bấm ▶ trên A. Bấm ra một app khác (widget hiện). Bấm Ctrl+Alt+N, gõ "Mua sữa", bấm ra desktop | Cửa sổ Thêm việc nhanh đóng, chưa có việc "Mua sữa" |
| 3 | Sau khoảng 12 phút từ lúc ▶, bấm chuột phải icon khay, chọn Thoát | Không có câu hỏi nào. Widget, cửa sổ app, icon khay biến mất. Task Manager không còn tiến trình Snow Rise hay WebView2 con của nó |
| 4 | Bấm Ctrl+Alt+N | Không có gì xảy ra |
| 5 | Mở Snow Rise từ menu Start | Không có timer chạy. A có một bản ghi bắt đầu lúc ▶, kết thúc lúc thoát (khoảng 12 phút). Timebox của A bị cắt ở lúc thoát, cuối làm tròn lên bậc 5 phút (FR-TT-18) |
| 6 | Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh mở, ô tiêu đề trống: "Mua sữa" đã mất |

## 3. Khay

#### TC-WIN-07 · Bấm trái icon khay mở, không ẩn

| | |
|---|---|
| Truy về | FR-WIN-09, WIN-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần khay thật. Bước 2, 3: điểm 3. Bước 4: điểm 6 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Bảng. Đóng bằng ×. Bấm trái icon khay | Cửa sổ hiện ở màn Hôm nay, lên trước, có focus |
| 2 | Mở màn Lịch. Bấm vào một app khác cho nó che cửa sổ app. Bấm trái icon khay | Cửa sổ app lên trước, vẫn ở màn Lịch |
| 3 | Bấm trái icon khay lần nữa | Cửa sổ vẫn hiện, không ẩn, vẫn ở màn Lịch |
| 4 | Bấm đúp icon khay | Cửa sổ vẫn hiện, không ẩn rồi hiện lại |
| 5 | Thu nhỏ cửa sổ. Bấm trái icon khay | Cửa sổ khôi phục, vẫn ở màn Lịch, có focus |

#### TC-WIN-08 · Menu chuột phải và tooltip của icon khay

| | |
|---|---|
| Truy về | FR-WIN-08, FR-WIN-10, WIN-03 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Dữ liệu | Việc A xếp hôm nay, chưa xong |
| Ghi chú | Thủ công vì cần khay thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Rê chuột lên icon khay | Tooltip "Snow Rise" |
| 2 | Bấm chuột phải icon khay | Menu theo thứ tự: `Mở Snow Rise`, `Thêm việc nhanh`, một đường kẻ, `Thoát`. Không có mục nào khác |
| 3 | Đóng cửa sổ bằng ×. Bấm phải, chọn `Mở Snow Rise` | Cửa sổ hiện ở màn Hôm nay, có focus |
| 4 | Bấm phải, chọn `Thêm việc nhanh` | Cửa sổ Thêm việc nhanh mở như TC-WIN-14 bước 1 |
| 5 | Esc. Bấm ▶ trên A, bấm ra một app khác. So icon khay với lúc chưa chạy timer | Icon và tooltip không đổi |

## 4. Cửa sổ app

#### TC-WIN-09 · Lần đầu phóng to, khôi phục lần đầu 1280×800

| | |
|---|---|
| Truy về | FR-WIN-11 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Máy chưa từng cài Snow Rise (chưa có vị trí cửa sổ lưu) |
| Ghi chú | Thủ công vì cần bản cài mới. Bước 3: điểm 7 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cài và mở app | Cửa sổ app (đang ở onboarding) phóng to: chiếm 1920×1032, taskbar vẫn thấy được ở mép dưới. □ là biểu tượng khôi phục |
| 2 | Bấm □ | Cửa sổ thành 1280×800, mép trái cách mép trái màn hình 320 px, mép trên cách mép trên 116 px (giữa vùng làm việc 1920×1032). □ là biểu tượng phóng to |
| 3 | Trên một máy khác chưa từng cài Snow Rise, màn hình 1366×768 ở tỉ lệ 100% (vùng làm việc 1366×720). Cài, mở app, bấm □ | Cửa sổ 1280×720: chiều rộng giữ 1280, chiều cao bằng vùng làm việc. Mép trái cách mép trái màn hình 43 px, mép trên ở 0 |

#### TC-WIN-10 · Nhớ vị trí, kích thước, phóng to

| | |
|---|---|
| Truy về | FR-WIN-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Có thêm màn hình phụ 1920×1080 bên phải màn hình chính |
| Ghi chú | Thủ công vì cần nhiều màn hình thật. Bước 4, 5: điểm 8 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khôi phục cửa sổ, kéo cho cửa sổ thành 1400×900 với góc trái trên ở (100, 50). Thoát hẳn, mở lại từ menu Start | Cửa sổ 1400×900 ở (100, 50), không phóng to |
| 2 | Phóng to. Thoát hẳn, mở lại | Cửa sổ phóng to. Bấm □: về 1400×900 ở (100, 50) |
| 3 | Khôi phục, kéo cửa sổ sang màn hình phụ. Thoát hẳn. Rút màn hình phụ. Mở lại | Cửa sổ 1400×900 ở giữa vùng làm việc của màn hình chính |
| 4 | Thu nhỏ cửa sổ. Thoát hẳn từ khay, mở lại | Cửa sổ không thu nhỏ, ở vị trí và kích thước trước khi thu nhỏ |
| 5 | Kéo cửa sổ (1400×900) về góc trái trên ở (100, 50). Thoát hẳn. Đổi độ phân giải màn hình chính sang 1280×720 (vùng làm việc 1280×672). Mở lại | Cửa sổ 1280×672, nằm trọn trong vùng làm việc, góc trái trên ở (0, 0) |

#### TC-WIN-11 · Kích thước nhỏ nhất 960×600

| | |
|---|---|
| Truy về | FR-WIN-13, FR-WIN-42, FR-WIN-45, A11Y-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần đổi tỉ lệ hiển thị của Windows. Bước 4: điểm 1. Quy tắc cửa sổ hẹp kiểm kỹ ở TC-WIN-33 đến 37, TC-HN-39, TC-BL-61, TC-BL-62 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khôi phục cửa sổ. Kéo góc phải dưới vào trong hết cỡ | Cửa sổ dừng ở 960×600, không nhỏ hơn |
| 2 | Ở 960×600, mở lần lượt Hôm nay, Bảng, Lịch, Tập trung, Lưu trữ, Cài đặt (mọi mục, kể cả Thùng rác), popup Chi tiết việc | Thanh trái và thanh bên đã tự thu thành dải (FR-WIN-42). Không thành phần nào chồng nhau; không chữ nào bị cắt, trừ chỗ quy tắc cho cắt bằng "…" (tiêu đề timebox ở Lịch, FR-BL-16). Phần ngày của Hôm nay rộng 664 (FR-HN-02); Bảng có đúng 3 cột (FR-BL-03); Lịch kiểu Tuần vẫn 7 cột. Khối – □ × và vùng trống của header vẫn có ở mọi màn, không đè lên nút hay nhãn (FR-WIN-45) |
| 3 | Đổi tỉ lệ hiển thị sang 150%. Kéo góc vào trong hết cỡ | Cửa sổ dừng ở 1440×900 pixel thật (960×600 đơn vị logic). Như bước 2 |
| 4 | Đổi tỉ lệ hiển thị sang 200% (vùng làm việc 960×492 đơn vị logic). Khôi phục cửa sổ, kéo góc vào trong hết cỡ | Cửa sổ dừng ở 960×492 đơn vị logic (1920×984 pixel thật), không tràn ra ngoài vùng làm việc. Như bước 2 |

#### TC-WIN-12 · Khối nút tự vẽ và vùng kéo ở mọi màn

| | |
|---|---|
| Truy về | FR-WIN-14, FR-WIN-15, WIN-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Cửa sổ app khôi phục, 1280×800 |
| Ghi chú | Thủ công vì cần cửa sổ thật của Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lần lượt mở Hôm nay, Bảng, Lịch, Tập trung, Lưu trữ, Cài đặt | Ở mọi màn: không có thanh tiêu đề của Windows; ba nút – □ × nằm trong một khối ở góc phải trên, cùng tông với app; header có vùng trống |
| 2 | Ở từng màn, kéo vùng trống của header | Cửa sổ đi theo chuột |
| 3 | Bấm đúp vùng trống của header | Cửa sổ phóng to; □ thành biểu tượng khôi phục. Bấm đúp lần nữa: cửa sổ về 1280×800 |
| 4 | Bấm □, rồi bấm □ lần nữa | Phóng to, rồi khôi phục |
| 5 | Kéo mép phải và góc phải dưới của cửa sổ | Cửa sổ đổi kích thước theo chuột |

#### TC-WIN-13 · Kéo lên mép, Snap Layouts, menu hệ thống

| | |
|---|---|
| Truy về | FR-WIN-15, WIN-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Cửa sổ app khôi phục, 1280×800. Windows bật Snap (mặc định) |
| Ghi chú | Thủ công vì Snap Layouts và menu hệ thống là của Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo vùng trống của header lên chạm mép trên màn hình, nhả | Cửa sổ phóng to |
| 2 | Kéo vùng trống của header xuống | Cửa sổ khôi phục về 1280×800 và đi theo chuột |
| 3 | Rê chuột lên □, chờ | Snap Layouts của Windows hiện dưới □ |
| 4 | Chọn ô nửa trái | Cửa sổ chiếm nửa trái vùng làm việc |
| 5 | Nhấn Win+→ | Cửa sổ chuyển sang nửa phải |
| 6 | Bấm chuột phải vùng trống của header | Menu hệ thống của Windows hiện: Khôi phục, Di chuyển, Kích thước, Thu nhỏ, Phóng to, Đóng |
| 7 | Chọn Phóng to | Cửa sổ phóng to |

## 5. Cửa sổ Thêm việc nhanh

#### TC-WIN-14 · Mở cửa sổ Thêm việc nhanh: vị trí, lớp, focus

| | |
|---|---|
| Truy về | FR-WIN-16, FR-WIN-17, FR-WIN-18, FR-WIN-31, PERF-04 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Có thêm màn hình phụ bên phải màn hình chính. Cửa sổ app khôi phục, nằm ở màn hình phụ |
| Ghi chú | Thủ công vì cần phím toàn cục, nhiều màn hình và focus giữa các app. Bước 3: điểm 10. Đo 300 ms theo cách đo ở [`chung.md`](chung.md) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cửa sổ app có focus. Bấm Ctrl+Alt+N | Một cửa sổ riêng hiện dưới 300 ms, ở giữa màn hình chính (không phải màn hình phụ đang có cửa sổ app). Cửa sổ app không đổi màn, không mở popup nào trong nó. Chỉ thấy popup Thêm việc, không có viền hay khung ngoài popup. Con trỏ ở ô tiêu đề: gõ "abc" thì chữ vào ô tiêu đề |
| 2 | Xem taskbar | Không có nút mới cho cửa sổ Thêm việc nhanh |
| 3 | Giữ Alt, bấm Tab, xem danh sách | Không có cửa sổ Thêm việc nhanh trong danh sách. Thả Alt: cửa sổ Thêm việc nhanh đóng (mất focus) |
| 4 | Bấm Ctrl+Alt+N. Kéo popup ở vùng trống của nó | Cửa sổ không di chuyển |
| 5 | Esc (đồng ý bỏ nếu được hỏi). Đóng cửa sổ app bằng ×. Mở một app khác ở chế độ phóng to. Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh hiện trên app đó, có focus. Cửa sổ app vẫn ẩn |
| 6 | Esc. Thu nhỏ một app bất kỳ, mở Snow Rise rồi thu nhỏ cửa sổ app. Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh hiện; cửa sổ app vẫn thu nhỏ |

#### TC-WIN-15 · Bấm phím khi cửa sổ Thêm việc nhanh đang mở

| | |
|---|---|
| Truy về | FR-WIN-19 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần phím toàn cục. Bước 3: điểm 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Ctrl+Alt+N, gõ "Gọi thợ", bấm chip Ưu tiên, chọn Cao | Chip Ưu tiên là Cao |
| 2 | Bấm Ctrl+Alt+N | Không có cửa sổ thứ hai. Con trỏ ở cuối ô tiêu đề, ô vẫn "Gọi thợ", chip Ưu tiên vẫn Cao |
| 3 | Esc (hiện "Bỏ việc đang viết?"). Bấm Ctrl+Alt+N | Câu hỏi đóng. Nội dung vẫn "Gọi thợ", Cao. Con trỏ ở ô tiêu đề |

#### TC-WIN-16 · Bấm ra ngoài thì đóng mà giữ nội dung

| | |
|---|---|
| Truy về | FR-WIN-20, FR-WIN-21 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần focus giữa các cửa sổ thật. Bước 1, 7: điểm 12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Ctrl+Alt+N, gõ "Gửi hợp đồng", chọn Ưu tiên Cao, Kế hoạch 1g. Bấm vào desktop | Cửa sổ đóng. Không có việc "Gửi hợp đồng" ở đâu |
| 2 | Bấm Ctrl+Alt+N | Ô tiêu đề "Gửi hợp đồng", Ưu tiên Cao, Kế hoạch 1g, Ngày "Lưu trữ · Nháp" |
| 3 | Esc (hiện "Bỏ việc đang viết?"). Bấm vào taskbar | Cửa sổ đóng |
| 4 | Chọn `Thêm việc nhanh` ở menu khay | Nội dung vẫn như bước 2 |
| 5 | Enter | Cửa sổ đóng. Việc "Gửi hợp đồng" ở cuối ngăn Nháp, Ưu tiên Cao, Kế hoạch 1g |
| 6 | Bấm Ctrl+Alt+N | Popup trống, chip về mặc định |
| 7 | Gõ "Mua mực in", Ctrl+Enter | Việc "Mua mực in" được lưu. Cửa sổ ở lại, popup trống, chip Ngày vẫn "Lưu trữ · Nháp" |
| 8 | Esc (chưa gõ gì) | Cửa sổ đóng, không hỏi |
| 9 | Bấm Ctrl+Alt+N, gõ "Đặt vé", Esc, đồng ý bỏ. Bấm Ctrl+Alt+N | Popup trống |

#### TC-WIN-17 · Dropdown và ô chọn ngày không làm cửa sổ đóng, không bị cắt

| | |
|---|---|
| Truy về | FR-WIN-22 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần cửa sổ Thêm việc nhanh thật trên Windows. Làm ở cả 100% và 150% |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Ctrl+Alt+N, gõ "Gọi thợ". Bấm chip Channel | Dropdown hiện đủ mọi channel và mục "Quản lý channel", không bị mép cửa sổ cắt. Cửa sổ không đóng |
| 2 | Chọn một channel. Bấm chip Kế hoạch | Dropdown hiện đủ 16 mức. Cửa sổ không đóng |
| 3 | Bấm chip Mục tiêu, rồi chip Ưu tiên | Mỗi dropdown hiện đủ, cửa sổ không đóng |
| 4 | Bấm chip Ngày | Ô chọn ngày hiện đủ cả tháng. Cửa sổ không đóng |
| 5 | Chọn ngày kia. Enter | Việc "Gọi thợ" ở ngày kia với channel đã chọn |

#### TC-WIN-18 · Chưa xong onboarding thì phím và khay mở onboarding

| | |
|---|---|
| Truy về | FR-WIN-24 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Vừa cài mới, cửa sổ app đang ở bước giữa của onboarding |
| Ghi chú | Thủ công vì cần phím toàn cục và khay. Cửa sổ hiện ở đúng màn onboarding đang làm (FR-OB-26); TC-OB-21 kiểm thêm phần lựa chọn còn nguyên |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đóng cửa sổ bằng ×. Bấm Ctrl+Alt+N | Cửa sổ app hiện ở onboarding. Không có cửa sổ Thêm việc nhanh |
| 2 | Đóng bằng ×. Chọn `Thêm việc nhanh` ở menu khay | Như bước 1 |
| 3 | Đóng bằng ×. Bấm Ctrl+Alt+Space | Cửa sổ app hiện ở onboarding. Không có timer chạy, không có widget |
| 4 | Đóng bằng ×. Bấm trái icon khay | Cửa sổ app hiện ở onboarding |

## 6. Phím tắt toàn cục và Cài đặt › Windows

#### TC-WIN-19 · Cài đặt › Windows có ba dòng

| | |
|---|---|
| Truy về | FR-WIN-25, FR-WIN-29 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt, mục Windows | Ba dòng theo thứ tự: Tự khởi động (công tắc bật), Phím Thêm việc nhanh (ô "Ctrl+Alt+N"), Phím bấm giờ (ô "Ctrl+Alt+Space"). Không có nút tắt, xoá hay về mặc định cạnh ô phím nào. Không có dòng đỏ |

#### TC-WIN-20 · Ô phím nhận tổ hợp hợp lệ, bỏ qua tổ hợp không hợp lệ

| | |
|---|---|
| Truy về | FR-WIN-26, FR-WIN-27 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Cài đặt › Windows đang mở |
| Ghi chú | Bước 3, 7: điểm 14. Bước 2, các tổ hợp từ Alt+F4 trở đi: điểm 2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm vào ô Phím Thêm việc nhanh | Ô ghi "Nhấn tổ hợp phím…" |
| 2 | Lần lượt nhấn: J; Shift+J; Shift+F9; Ctrl; Ctrl+Alt; Ctrl+Enter; Ctrl+Alt+↑; Ctrl+Alt+Home; Alt+F4; Alt+Space; Ctrl+Z; Ctrl+F; Ctrl+D; Ctrl+3 | Ô không nhận tổ hợp nào, vẫn "Nhấn tổ hợp phím…", không có dòng đỏ |
| 3 | Nhấn Ctrl+Alt+N | Ô về "Ctrl+Alt+N", không có dòng đỏ. Không có cửa sổ Thêm việc nhanh nào mở |
| 4 | Bấm vào ô, nhấn Esc | Ô về "Ctrl+Alt+N" |
| 5 | Bấm vào ô, nhấn Ctrl+Shift+F5 | Ô thành "Ctrl+Shift+F5" ngay, không có nút Lưu |
| 6 | Bấm vào ô, nhấn Ctrl+Alt+Shift+F9 | Ô thành "Ctrl+Alt+Shift+F9" |
| 7 | Bấm vào ô, rồi bấm vào chữ "Tự khởi động" | Ô về "Ctrl+Alt+Shift+F9", thôi chờ |
| 8 | Bấm vào ô, nhấn Ctrl+Alt+N | Ô thành "Ctrl+Alt+N" |

#### TC-WIN-21 · Phím bị app khác chiếm khi đổi

| | |
|---|---|
| Truy về | FR-WIN-28, WIN-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | App thử chiếm Ctrl+Alt+K. Cài đặt › Windows đang mở |
| Ghi chú | Thủ công vì cần một app khác đăng ký phím với Windows. Bước 4: điểm 15 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm vào ô Phím Thêm việc nhanh, nhấn Ctrl+Alt+K | Ô về "Ctrl+Alt+N". Dưới ô có dòng đỏ "Ctrl+Alt+K đang được phần mềm khác dùng". Không có dialog hay toast |
| 2 | Đóng cửa sổ app bằng ×, bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh mở: phím cũ vẫn chạy |
| 3 | Esc. Mở lại Cài đặt › Windows, bấm vào ô, nhấn Ctrl+Alt+J | Ô thành "Ctrl+Alt+J". Không còn dòng đỏ |
| 4 | Bấm vào ô, nhấn Ctrl+Alt+K (dòng đỏ hiện). Mở màn Hôm nay, rồi mở lại Cài đặt › Windows | Không còn dòng đỏ; ô "Ctrl+Alt+J" |

#### TC-WIN-22 · Hai phím không trùng nhau

| | |
|---|---|
| Truy về | FR-WIN-28 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Cài đặt › Windows đang mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm vào ô Phím Thêm việc nhanh, nhấn Ctrl+Alt+Space | Ô về "Ctrl+Alt+N". Dòng đỏ dưới ô "Đang dùng cho bấm giờ" |
| 2 | Bấm vào ô Phím bấm giờ, nhấn Ctrl+Alt+N | Ô về "Ctrl+Alt+Space". Dòng đỏ dưới ô "Đang dùng cho Thêm việc nhanh" |

#### TC-WIN-23 · Phím bị chiếm lúc khởi động

| | |
|---|---|
| Truy về | FR-WIN-30, WIN-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | App đã thoát hẳn. App thử chiếm Ctrl+Alt+N |
| Ghi chú | Thủ công vì cần một app khác đăng ký phím trước Snow Rise |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Snow Rise từ menu Start | App mở ở Hôm nay. Không có toast, dialog hay thông báo Windows |
| 2 | Bấm Ctrl+Alt+N | Không có cửa sổ Thêm việc nhanh |
| 3 | Chọn `Thêm việc nhanh` ở menu khay | Cửa sổ Thêm việc nhanh mở bình thường |
| 4 | Esc. Mở Cài đặt › Windows | Dưới ô Phím Thêm việc nhanh có dòng đỏ "Ctrl+Alt+N đang được phần mềm khác dùng"; ô vẫn "Ctrl+Alt+N" |
| 5 | Mở màn Hôm nay. Tắt app thử. Mở lại Cài đặt › Windows | Không còn dòng đỏ |
| 6 | Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh mở |
| 7 | Esc. Thoát hẳn. Chạy lại app thử chiếm Ctrl+Alt+N. Mở Snow Rise, mở Cài đặt › Windows (dòng đỏ hiện). Tắt app thử. Thoát hẳn, mở lại Snow Rise, bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh mở: lần khởi động sau đã đăng ký lại được |

#### TC-WIN-24 · Phím bấm giờ

| | |
|---|---|
| Truy về | FR-WIN-32 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TRONG, thêm dữ liệu bên dưới. Chưa có lần chạy timer nào. Cửa sổ app đóng xuống khay |
| Dữ liệu | Việc A "Viết báo cáo" xếp hôm nay. Việc B "Soạn slide" xếp hôm nay, có subtask S "Vẽ sơ đồ". Việc C "Đọc tài liệu" xếp hôm nay |
| Ghi chú | Thủ công vì cần phím toàn cục khi cửa sổ app ẩn. Nên có: bị cắt khi lập milestone code thì test này "(tạm hoãn)". Bước 7, 8: điểm 17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Ctrl+Alt+Space | Không có gì xảy ra: không timer, không widget, cửa sổ app vẫn ẩn, không âm thanh |
| 2 | Mở app từ khay, bấm ▶ trên A (màn Tập trung mở), bấm ⏸. Đóng cửa sổ bằng ×. Bấm Ctrl+Alt+Space | Timer chạy cho A. Cửa sổ app vẫn ẩn. Widget hiện: "Viết báo cáo", ⏸ |
| 3 | Bấm Ctrl+Alt+Space | Timer dừng. Widget còn, ở trạng thái dừng với ▶ |
| 4 | Bấm Ctrl+Alt+Space. Hover ⏸ của widget, bấm Nghỉ 5 phút. Bấm Ctrl+Alt+Space | Nghỉ kết thúc, timer chạy lại cho A (Tiếp tục công việc) |
| 5 | Mở app từ khay, mở màn Bảng. Bấm Ctrl+Alt+Space | Timer dừng. Cửa sổ app vẫn ở màn Bảng; màn Tập trung không mở |
| 6 | Mở Chi tiết việc của B, bấm ▶ trên S (màn Tập trung mở với B), bấm ⏸ trên S. Bấm Ctrl+Alt+Space | Timer chạy cho subtask S. Cửa sổ app vẫn ở màn Tập trung |
| 7 | Bấm Ctrl+Alt+Space (dừng). Mở màn Hôm nay, đánh dấu xong B. Bấm Ctrl+Alt+Space | Không có gì xảy ra: S chưa xong nhưng việc B đã xong |
| 8 | Bấm ▶ trên C (màn Tập trung mở), bấm ⏸. Mở màn Hôm nay, chọn C, nhấn D (C vào Drift). Bấm Ctrl+Alt+Space | Không có gì xảy ra |

## 7. Tự khởi động

#### TC-WIN-25 · Mặc định bật, đăng ký ngay lần chạy đầu

| | |
|---|---|
| Truy về | FR-WIN-33, WIN-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Máy chưa từng cài Snow Rise |
| Ghi chú | Thủ công vì cần Task Manager, installer và khởi động lại Windows. Bước 4, 5: điểm 18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cài và mở app; dừng ở bước đầu của onboarding. Mở Task Manager, tab Ứng dụng khởi động | Có Snow Rise, trạng thái Đã bật |
| 2 | Thoát hẳn từ khay. Khởi động lại Windows, đăng nhập | App tự chạy, chỉ có icon khay (FR-WIN-01) |
| 3 | Mở app từ khay, đi hết onboarding, mở Cài đặt › Windows | Công tắc Tự khởi động bật |
| 4 | Tắt công tắc. Thoát hẳn. Cài đè bản đang thử bằng installer, mở app, mở Cài đặt › Windows | Công tắc vẫn tắt. Task Manager không có Snow Rise ở trạng thái Đã bật |
| 5 | Bật công tắc. Gỡ app | Task Manager, tab Ứng dụng khởi động không còn Snow Rise |

#### TC-WIN-26 · Công tắc đọc trạng thái thật; bật lại xoá cờ tắt

| | |
|---|---|
| Truy về | FR-WIN-34, WIN-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Ghi chú | Thủ công vì cần Task Manager, Windows Settings và khởi động lại Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Windows | Công tắc Tự khởi động bật |
| 2 | Ở Task Manager, tab Ứng dụng khởi động, tắt Snow Rise. Ở app, mở màn Hôm nay rồi mở lại Cài đặt › Windows | Công tắc hiện tắt |
| 3 | Bật công tắc | Task Manager hiện Snow Rise Đã bật (làm mới tab nếu cần) |
| 4 | Khởi động lại Windows, đăng nhập | App tự chạy ở khay |
| 5 | Ở Windows Settings › Ứng dụng › Khởi động, tắt Snow Rise. Ở app, mở lại Cài đặt › Windows | Công tắc hiện tắt |
| 6 | Bật công tắc. Khởi động lại Windows | App tự chạy ở khay |
| 7 | Tắt công tắc trong app. Khởi động lại Windows | App không tự chạy |

## 8. Cửa sổ widget

#### TC-WIN-27 · Widget hiện khi cửa sổ app mất focus, kể cả vì Thêm việc nhanh

| | |
|---|---|
| Truy về | FR-WIN-35, FR-TT-27, WIN-08 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Dữ liệu | Việc A "Viết báo cáo" xếp hôm nay |
| Ghi chú | Thủ công vì cần focus giữa các app thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Mở màn Bảng | Cửa sổ app có focus, không có widget |
| 2 | Bấm vào một app khác | Widget hiện với A |
| 3 | Bấm vào cửa sổ app | Widget ẩn |
| 4 | Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh có focus; widget hiện |
| 5 | Bấm vào cửa sổ app | Cửa sổ Thêm việc nhanh đóng; widget ẩn |

#### TC-WIN-28 · Dáng và vị trí lần đầu của widget

| | |
|---|---|
| Truy về | FR-WIN-36, FR-WIN-37, WIN-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Chưa có vị trí widget lưu (hồ sơ máy mới) |
| Dữ liệu | Việc A "Viết báo cáo" và việc L có tiêu đề dài 200 ký tự, cùng xếp hôm nay |
| Ghi chú | Thủ công vì cần đo trên màn hình thật. Bước 4: điểm 19 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A, bấm vào một app khác | Widget hiện ở góc phải trên màn hình chính: mép phải widget ở x = 1880 (cách mép phải 40 px), mép trên ở y = 56. Không viền, không thanh tiêu đề, nền đặc bo góc, không thấy cửa sổ phía sau qua nền |
| 2 | Rê chuột lên mép widget, thử kéo mép | Không có con trỏ đổi kích thước; widget không đổi cỡ |
| 3 | Bấm vào cửa sổ app, bấm ▶ trên L, bấm ra app khác | Tiêu đề L nằm trên một dòng, cắt "…" ở cuối. Kích thước widget bằng lúc hiện A |
| 4 | Trên một máy khác chưa từng cài Snow Rise, đặt tỉ lệ hiển thị 150%. Cài, đi hết onboarding, thêm việc A, lặp bước 1 | Mép phải widget cách mép phải màn hình 60 pixel thật, mép trên cách 84 pixel thật (40 và 56 đơn vị logic) |

#### TC-WIN-29 · Kéo widget: ngưỡng 4 px

| | |
|---|---|
| Truy về | FR-WIN-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Timer đang chạy cho việc A, cửa sổ app mất focus, widget đang hiện ở vị trí lần đầu |
| Ghi chú | Giao diện để rê chuột đúng từng pixel trên cửa sổ widget thật. Bước 2, 4: điểm 20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhấn chuột ở tiêu đề widget, di 3 px sang trái, nhả | Tính là bấm: cửa sổ app lên trước ở màn Tập trung với A (FR-TT-29). Widget ẩn |
| 2 | Bấm ra app khác. Nhấn ở tiêu đề, di đúng 4 px sang trái, nhả | Tính là bấm, như bước 1 |
| 3 | Bấm ra app khác. Nhấn ở tiêu đề, di 5 px sang trái, nhả | Widget dời 5 px sang trái. Cửa sổ app không lên trước |
| 4 | Hover ⏸ cho các nút hiện. Nhấn ở nút Xong, rê 50 px ra ngoài widget, nhả | Widget không di chuyển. A vẫn chưa xong, timer vẫn chạy |
| 5 | Nhấn ở số giờ, kéo 200 px xuống dưới, nhả | Widget dời 200 px xuống |

#### TC-WIN-30 · Nhớ vị trí theo màn hình, không ra ngoài vùng làm việc

| | |
|---|---|
| Truy về | FR-WIN-39 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Có thêm màn hình phụ 1920×1080 bên phải màn hình chính. Timer đang chạy cho việc A |
| Ghi chú | Thủ công vì cần nhiều màn hình thật. Bước 5, 6, 7: điểm 21 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ra app khác (widget hiện). Kéo widget về góc trái dưới màn hình chính, thả | Widget nằm ở đó |
| 2 | Bấm vào cửa sổ app (widget ẩn), rồi bấm ra app khác | Widget hiện lại đúng chỗ ở bước 1 |
| 3 | Thoát hẳn, mở lại, bấm ▶ trên A, bấm ra app khác | Widget hiện đúng chỗ ở bước 1 |
| 4 | Kéo widget sang giữa màn hình phụ, thả. Bấm vào cửa sổ app, rồi ra app khác | Widget hiện ở giữa màn hình phụ |
| 5 | Kéo widget cho một nửa ra ngoài mép phải màn hình phụ, thả | Widget được đẩy vào trong, nằm trọn trong vùng làm việc của màn hình phụ |
| 6 | Kéo widget xuống chồng lên taskbar của màn hình chính, thả | Widget được đẩy lên trên taskbar, nằm trọn trong vùng làm việc |
| 7 | Kéo widget về giữa màn hình phụ. Rút màn hình phụ. Bấm vào cửa sổ app, rồi ra app khác | Widget hiện ở vị trí lần đầu trên màn hình chính (cách mép phải 40 px, mép trên 56 px) |
| 8 | Cắm lại màn hình phụ. Bấm vào cửa sổ app, rồi ra app khác | Widget hiện ở giữa màn hình phụ như bước 7 |

#### TC-WIN-31 · Widget không giành focus, không có trong Alt+Tab và taskbar

| | |
|---|---|
| Truy về | FR-WIN-40, WIN-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Dữ liệu | Việc A "Viết báo cáo" xếp hôm nay |
| Ghi chú | Thủ công vì cần focus giữa các app thật. Bước 4, 5: điểm 22 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Mở Notepad, bấm vào vùng soạn thảo | Widget hiện. Notepad có focus |
| 2 | Gõ "xin chào" | Chữ vào Notepad |
| 3 | Xem taskbar; giữ Alt và bấm Tab | Không có nút hay mục nào của widget |
| 4 | Hover ⏸ của widget, bấm ⏸. Gõ tiếp " bạn" | Timer dừng. Chữ " bạn" vào Notepad, ngay sau "xin chào" |
| 5 | Bấm Ctrl+Alt+N, gõ "Gọi thợ". Bấm ▶ trên widget | Timer chạy lại. Cửa sổ Thêm việc nhanh vẫn mở, vẫn "Gọi thợ", con trỏ vẫn ở ô tiêu đề |

#### TC-WIN-32 · Widget luôn nằm trên, kể cả toàn màn hình và Win+D

| | |
|---|---|
| Truy về | FR-WIN-41, FR-WIN-18, WIN-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Timer đang chạy cho việc A |
| Ghi chú | Thủ công vì cần app toàn màn hình thật và Win+D |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở một video trong trình duyệt, chuyển sang toàn màn hình | Widget vẫn nằm trên video |
| 2 | Thoát toàn màn hình. Nhấn Win+D | Desktop hiện, các cửa sổ khác thu xuống; widget vẫn hiện |
| 3 | Kéo widget vào giữa màn hình chính, thả. Bấm Ctrl+Alt+N | Cửa sổ Thêm việc nhanh hiện dưới widget: phần chồng nhau thấy widget |
| 4 | Bấm vào cửa sổ app, rồi mở một app khác ở chế độ phóng to | Widget nằm trên app đó |

Ghi chú: thuộc tính cửa sổ cũng được kiểm ở TC-SRS-16.

---

## 9. Cửa sổ hẹp

#### TC-WIN-33 · Kéo cửa sổ qua 1304 và 1168: thanh tự thu rồi mở lại

| | |
|---|---|
| Truy về | FR-WIN-42, FR-WIN-43, FR-HN-01 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện (bước 1–7), Thủ công (bước 8–9) |
| Tiền điều kiện | Cửa sổ app khôi phục, rộng 1440, cao 900. Cài đặt của máy: hai thanh mở |
| Ghi chú | Bước 8–9 Thủ công vì cần thoát hẳn từ khay. Bước 3: điểm 28 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, kéo mép phải cho cửa sổ rộng 1310 | Hai thanh vẫn mở |
| 2 | Kéo cho cửa sổ rộng 1300 | Thanh trái thu thành dải icon; thanh bên vẫn mở. Không có toast, dòng báo hay thông báo nào |
| 3 | Kéo cho cửa sổ rộng đúng 1304, rồi về 1300 | Ở 1304 thanh trái mở; ở 1300 thanh trái thu |
| 4 | Kéo cho cửa sổ rộng 1160 | Thanh bên cũng thu thành dải icon. Không có báo nào |
| 5 | Lần lượt sang Bảng, Lịch, Lưu trữ | Ở cả ba màn, hai thanh đều là dải; khung không nhảy khi đổi màn |
| 6 | Sang Cài đặt ở rộng 1160, rồi kéo cho rộng 1310 | Ở 1160 thanh trái là dải, không có thanh bên; ở 1310 thanh trái mở |
| 7 | Về Hôm nay, kéo cửa sổ rộng 1440 | Hai thanh mở lại, như cài đặt đã lưu |
| 8 | Kéo cửa sổ rộng 1100 (hai thanh tự thu). Thoát hẳn từ menu khay. Mở lại app, kéo cửa sổ rộng 1440 | Hai thanh mở: tự thu không ghi gì vào cài đặt của máy |
| 9 | Phóng to cửa sổ trên màn hình 1920×1080 | Hai thanh mở |

#### TC-WIN-34 · Thanh mở dạng phủ ở 960: kéo việc từ Lưu trữ, thanh trái đổi màn

| | |
|---|---|
| Truy về | FR-WIN-44 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Cửa sổ app rộng 960, cao 700, ở Hôm nay; hai thanh đã tự thu. Cài đặt của máy: hai thanh mở |
| Dữ liệu | Thêm: L "Đọc tài liệu thiết kế" ở Lưu trữ › Nháp |
| Ghi chú | Bước 6: điểm 31. Bước 7: điểm 30. Bước 8–10: điểm 25 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm icon tab Lưu trữ trên dải thanh bên | Thanh bên mở dạng phủ đè lên vùng chính, ở tab Lưu trữ; nằm dưới khối – □ ×, tách vùng chính bằng viền, không bóng. Vùng chính không co lại |
| 2 | Kéo L từ tab Lưu trữ vào danh sách hôm nay, giữ chuột trên danh sách | Thanh phủ vẫn mở suốt lúc kéo |
| 3 | Thả L vào danh sách | L nằm trong danh sách hôm nay theo chỗ thả. Thanh phủ vẫn mở |
| 4 | Nhấn Esc | Thanh phủ thu lại thành dải |
| 5 | Bấm icon tab Lưu trữ lần nữa, rồi bấm vào một chỗ trống của phần ngày | Thanh phủ mở rồi thu lại; không việc nào được chọn hay mở |
| 6 | Bấm icon tab Lưu trữ, mở menu của một việc trên thanh phủ, nhấn Esc | Menu đóng, thanh phủ vẫn mở. Nhấn Esc lần nữa thì thanh phủ thu |
| 7 | Bấm icon tab Lưu trữ, rồi kéo cửa sổ rộng 1440 | Lớp phủ hết; thanh bên mở bình thường, vùng chính co lại để nhường chỗ |
| 8 | Kéo cửa sổ về rộng 960. Bấm icon Bảng trên dải thanh trái | Sang màn Bảng; thanh trái vẫn là dải, không mở dạng phủ |
| 9 | Bấm nút mở rộng của thanh trái | Thanh trái mở dạng phủ đè lên vùng chính, dưới khối – □ ×; vùng chính không co lại |
| 10 | Bấm mục Hôm nay trên thanh trái phủ | Sang màn Hôm nay; thanh trái thu lại thành dải. Cài đặt của máy không đổi |

#### TC-WIN-35 · Thanh người dùng đã thu không bao giờ tự mở

| | |
|---|---|
| Truy về | FR-WIN-43 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Cửa sổ app rộng 1440, ở Hôm nay. Cài đặt của máy: hai thanh mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm nút thu trên thanh bên | Thanh bên thu thành dải; cài đặt của máy ghi thanh bên thu |
| 2 | Kéo cửa sổ rộng 1100, rồi kéo về 1440 | Thanh trái thu ở 1100 rồi mở lại ở 1440. Thanh bên vẫn là dải ở cả hai bề rộng |
| 3 | Bấm nút thu trên thanh trái. Kéo cửa sổ rộng 1100, rồi về 1440 | Thanh trái vẫn là dải ở cả hai bề rộng |

#### TC-WIN-36 · Header chừa chỗ khối – □ × khi thanh bên là dải

| | |
|---|---|
| Truy về | FR-WIN-45, FR-WIN-15 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Cửa sổ app rộng 1100, khôi phục (không phóng to). Hai thanh đã tự thu |
| Ghi chú | Bước 3: điểm 33 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay, Bảng, Lịch, Lưu trữ, xem góc phải trên của header vùng chính | Khối – □ × không đè lên nút hay nhãn nào của header; phần header dưới khối để trống |
| 2 | Kéo cửa sổ bằng phần trống của header, ngay bên trái khối – □ × | Cửa sổ di chuyển theo chuột |
| 3 | Kéo cửa sổ rộng 1440, bấm nút thu thanh bên | Header vẫn chừa trống phần khối – □ × đè lên, như bước 1 |

#### TC-WIN-37 · Popup, dialog, menu ở cửa sổ thấp

| | |
|---|---|
| Truy về | FR-WIN-46, FR-WIN-47 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Cửa sổ app rộng 960, cao 600, ở Hôm nay |
| Dữ liệu | Thêm vào A "Viết báo cáo tuần": 12 bước và một ghi chú dài 40 dòng |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Chi tiết việc của A | Popup rộng như ở cửa sổ 1440; cao 552 (600 − 48), cách mép trên và dưới cửa sổ 24. Nội dung cuộn bên trong popup; header của popup luôn thấy |
| 2 | Mở dialog "Bỏ việc đang viết?" (gõ tiêu đề trong popup Thêm việc rồi nhấn Esc) | Dialog rộng như ở cửa sổ 1440, nằm trọn trong cửa sổ, hàng nút thấy đủ |
| 3 | Đóng hết popup. Cuộn danh sách hôm nay | Header của body và phần thứ, ngày giữ nguyên chỗ; danh sách cuộn |
| 4 | Kéo cửa sổ cao 1000. Mở lại Chi tiết việc của A | Popup cao theo nội dung, tối đa 952 |
| 5 | Làm lại onboarding trên một hồ sơ mới ở cửa sổ 960×600, tới màn Chọn giờ làm việc | Cột giữa giữ bề rộng; nội dung cuộn bên trong cột; nút ở cuối cột luôn thấy |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-WIN-01 | TC-WIN-01 |
| FR-WIN-02 | TC-WIN-02 |
| FR-WIN-03 | TC-WIN-03 |
| FR-WIN-04 | TC-WIN-04 |
| FR-WIN-05 | TC-WIN-05 |
| FR-WIN-06 | TC-WIN-06 |
| FR-WIN-07 | TC-WIN-06 |
| FR-WIN-08 | TC-WIN-08 |
| FR-WIN-09 | TC-WIN-07 |
| FR-WIN-10 | TC-WIN-08 |
| FR-WIN-11 | TC-WIN-09 |
| FR-WIN-12 | TC-WIN-10 |
| FR-WIN-13 | TC-WIN-11 |
| FR-WIN-14 | TC-WIN-12 |
| FR-WIN-15 | TC-WIN-12, TC-WIN-13, TC-WIN-36 |
| FR-WIN-16 | TC-WIN-14 |
| FR-WIN-17 | TC-WIN-14 |
| FR-WIN-18 | TC-WIN-14, TC-WIN-32 |
| FR-WIN-19 | TC-WIN-15 |
| FR-WIN-20 | TC-WIN-16 |
| FR-WIN-21 | TC-WIN-16 |
| FR-WIN-22 | TC-WIN-17 |
| FR-WIN-23 | TC-SRS-17 |
| FR-WIN-24 | TC-WIN-18 |
| FR-WIN-25 | TC-WIN-19 |
| FR-WIN-26 | TC-WIN-20 |
| FR-WIN-27 | TC-WIN-20 |
| FR-WIN-28 | TC-WIN-21, TC-WIN-22 |
| FR-WIN-29 | TC-WIN-19 |
| FR-WIN-30 | TC-WIN-23 |
| FR-WIN-31 | TC-WIN-14, TC-WIN-06 |
| FR-WIN-32 | TC-WIN-24 |
| FR-WIN-33 | TC-WIN-25, TC-WIN-01 |
| FR-WIN-34 | TC-WIN-26 |
| FR-WIN-35 | TC-WIN-27 |
| FR-WIN-36 | TC-WIN-28 |
| FR-WIN-37 | TC-WIN-28 |
| FR-WIN-38 | TC-WIN-29 |
| FR-WIN-39 | TC-WIN-30 |
| FR-WIN-40 | TC-WIN-31 |
| FR-WIN-41 | TC-WIN-32 |
| FR-WIN-42 | TC-WIN-33, TC-WIN-11 |
| FR-WIN-43 | TC-WIN-33, TC-WIN-35 |
| FR-WIN-44 | TC-WIN-34 |
| FR-WIN-45 | TC-WIN-36, TC-WIN-11 |
| FR-WIN-46 | TC-WIN-37 |
| FR-WIN-47 | TC-WIN-37 |
| FR-TT-18 | TC-WIN-06 |
| FR-TT-27 | TC-WIN-27 |
| FR-HN-01 | TC-WIN-33 |
| WIN-01 | TC-WIN-02 |
| WIN-02 | TC-WIN-04, TC-WIN-06 |
| WIN-03 | TC-WIN-07, TC-WIN-08 |
| WIN-04 | TC-WIN-01, TC-WIN-25, TC-WIN-26 |
| WIN-05 | TC-WIN-06, TC-WIN-21, TC-WIN-23 |
| WIN-08 | TC-WIN-27, TC-WIN-28, TC-WIN-31, TC-WIN-32 |
| WIN-12 | TC-WIN-12, TC-WIN-13 |
| PERF-04 | TC-WIN-14 |
| A11Y-04 | TC-WIN-11 |
| UPD-01 | TC-WIN-03 |

Dòng FR-WIN-23 trỏ tới TC-SRS-17 ở [`chung.md`](chung.md) (renderer của cửa sổ phụ). Dòng FR-TT-18, FR-TT-27 chỉ ghi test case của file này; test case chính của chúng ở [`tap-trung.md`](tap-trung.md). Dòng FR-HN-01 cũng vậy; test case chính ở [`hom-nay.md`](hom-nay.md). Các test case ở file khác cũng truy về FR của nhóm này: TC-VIEC-07 ([`viec.md`](viec.md)), TC-AG-54 ([`agent.md`](agent.md)), TC-XN-01, TC-XN-03, TC-XN-09, TC-XN-14 ([`xuyen-nhom.md`](xuyen-nhom.md)), TC-SRS-11, TC-SRS-16, TC-SRS-17 ([`chung.md`](chung.md)).
