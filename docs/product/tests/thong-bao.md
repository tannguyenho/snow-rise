# Test case nhóm Thông báo

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#72), sửa theo #22 (#76), sửa TC-TB-08, 09, 10, 12, 18, 31 theo #74 (#79), sửa TC-TB-31 theo #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Test case cho [`features/thong-bao.md`](../features/thong-bao.md), theo khuôn [`khuon.md`](khuon.md). Môi trường và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #21, [ADR-0028](../../adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md), WIN-06. Giới hạn thông báo Windows ở Trung tâm thông báo kiểm thêm ở TC-SRS-14 ([`chung.md`](chung.md)).

Bước nào kiểm một điểm suy ra của `thong-bao.md` mục 7 thì Ghi chú nêu số của điểm đó.

**Cách chạy:** luật chọn giờ nhắc và chọn lời nhắc nào được báo là logic nghiệp vụ, kiểm bằng **Unit** với đồng hồ giả: kết quả "báo X lúc Y" nghĩa là bộ nhắc của app phát lời nhắc X lúc Y. Toast trong cửa sổ app kiểm bằng **Giao diện**. Thông báo Windows (hiện ở góc màn hình, âm thanh, Không làm phiền, Trung tâm thông báo, nút trên thông báo) cần Windows thật và bản đã cài (WIN-06), nên là **Thủ công**.

**Mặc định riêng của file này** (khác khuôn mục 6): MAU-TRONG; onboarding đã xong; cửa sổ app đang hiện ở màn Hôm nay và có focus, nên lời nhắc hiện thành toast; không có timer chạy. Cài đặt › Thông báo theo mặc định: mọi loại bật; Nhắc đầu ngày 07:00 và, với giờ làm 09:00–18:00, Nhắc cuối ngày 17:45 ở Thứ Hai–Thứ Sáu; Nhắc cuối tuần Chủ Nhật 20:00; Việc tới giờ và Sự kiện Google trước 15 phút. Test Thủ công đặt giờ của Windows như Tiền điều kiện ghi. Test case ghi khác thì theo test case.

**Google giả** theo TEST-05 ([`lich-google.md`](lich-google.md)): test ghi "Google giả có sự kiện …" là dựng sẵn sự kiện đó trên Google giả rồi chạy một lượt kéo.

---

## 1. Báo ở đâu

#### TC-TB-01 · Trong app thì toast, ngoài app thì thông báo Windows

| | |
|---|---|
| Truy về | FR-TB-02, FR-TB-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Giờ của Windows: T3 08/12/2026 09:50. Việc tới giờ đặt Đúng giờ |
| Dữ liệu | Bốn việc xếp hôm nay, mỗi việc Kế hoạch 30 phút, timebox đã đặt lúc 09:50: A "Gọi khách" 10:00, B "Viết báo cáo" 10:05, C "Đọc hợp đồng" 10:10, D "Trả lời email" 10:15 |
| Ghi chú | Thủ công vì cần focus thật giữa các cửa sổ, khay và thông báo Windows. Bước 4: điểm 27 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để cửa sổ app có focus ở màn Hôm nay tới 10:00 | Toast trong app: "Gọi khách" / "10:00 – 10:30", có nút Bắt đầu, không có âm thanh. Không có thông báo Windows. Toast tự ẩn sau 6 giây |
| 2 | Thu nhỏ cửa sổ app, chờ tới 10:05 | Thông báo Windows ở góc màn hình: "Viết báo cáo" / "10:05 – 10:35", nút Bắt đầu, kèm âm mặc định của Windows. Không có toast khi mở lại app |
| 3 | Đóng cửa sổ bằng ×, chờ tới 10:10 | Thông báo Windows của C, như bước 2 |
| 4 | Mở lại app từ khay. Nhấn Ctrl+Alt+N, để cửa sổ Thêm việc nhanh có focus tới 10:15 | Thông báo Windows của D. Cửa sổ Thêm việc nhanh vẫn mở, giữ focus |

#### TC-TB-02 · Không làm phiền của Windows

| | |
|---|---|
| Truy về | FR-TB-03, FR-TB-32 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Giờ của Windows: T3 08/12/2026 09:55. Không làm phiền của Windows đang bật. Việc tới giờ đặt Đúng giờ |
| Dữ liệu | A "Gọi khách" timebox 10:00–10:30, B "Viết báo cáo" timebox 10:05–10:35, đặt lúc 09:55 |
| Ghi chú | Thủ công vì cần Không làm phiền thật. Bước 2: điểm 8 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thu nhỏ cửa sổ app, chờ tới 10:00 | Không có thông báo hiện ở góc màn hình, không có âm thanh (Windows chặn). Không có hộp thoại nào của app |
| 2 | Mở lại cửa sổ app, để có focus tới 10:05 | Toast của B hiện trong app như thường |
| 3 | Mở Cài đặt › Thông báo | Không có nút hay công tắc tạm tắt thông báo, không có "Tắt tất cả" |

#### TC-TB-03 · Ba lời nhắc trùng phút thì ba toast riêng

| | |
|---|---|
| Truy về | FR-TB-04, FR-TB-11, FR-TB-13, FR-TB-21, FR-TB-01 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Nhắc cuối tuần đặt Thứ Sáu 17:45. Đồng hồ: T6 11/12/2026 17:30 |
| Dữ liệu | Việc "Gửi hoá đơn" xếp 11/12. Việc A "Họp tổng kết" xếp 11/12, Kế hoạch 30 phút, kéo vào 18:00 lúc 17:30 |
| Ghi chú | Bước 2: điểm 7, 10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 17:45 | Ba toast riêng, xếp chồng, không gộp: "Khép lại hôm nay" / "Nhìn lại hôm nay cùng agent?"; "Nhìn lại tuần 07 – 13/12" / "Tổng kết tuần rồi cùng lên kế hoạch tuần tới?"; "Họp tổng kết" / "18:00 – 18:30 · sau 15 phút" kèm Bắt đầu. Hai toast tổng kết không có nút |
| 2 | Đồng hồ tới 17:45:02. Mở màn Bảng, bấm thân toast của A | Màn Hôm nay, popup Chi tiết việc của A mở. Cả ba toast vẫn còn |
| 3 | Đồng hồ tới 17:45:07 | Cả ba toast đã ẩn |
| 4 | Đồng hồ tới 18:30 | Không có lời nhắc nào lúc A bắt đầu (18:00) hay kết thúc (18:30) |

#### TC-TB-04 · Không nhắc bù sau khi thoát hẳn

| | |
|---|---|
| Truy về | FR-TB-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 06:30 |
| Dữ liệu | Việc A "Gọi khách" timebox 09:00–10:00, đặt hôm trước. Google giả có sự kiện E "Họp nhóm" 09:00–10:00, đã kéo về |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thoát hẳn app. Đồng hồ tới 09:10. Mở app | Mở ở Hôm nay. Không có toast Nhắc đầu ngày, không có toast của A hay E, dù A và E đang diễn ra |
| 2 | Đồng hồ tới 18:00 | Không có lời nhắc nào của A, E hay Nhắc đầu ngày. Có Nhắc cuối ngày lúc 17:45 (A có ngày dự định hôm nay) |

Ghi chú: máy ngủ cho cùng kết quả, kiểm bằng giả lập ở TC-TB-27 bước 4. App đã thoát lúc tới giờ kiểm thêm trên Windows thật ở TC-SRS-14 bước 4.

#### TC-TB-05 · Bấm thông báo ở Trung tâm thông báo không có tác dụng

| | |
|---|---|
| Truy về | FR-TB-06, WIN-06 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Claude Code thật đã cài và đăng nhập, lần dò đạt, tab Agent là khung trò chuyện. Giờ của Windows: T3 08/12/2026 06:55 |
| Ghi chú | Thủ công vì cần Trung tâm thông báo. Nút Bắt đầu ở Trung tâm thông báo: TC-SRS-14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đóng cửa sổ xuống khay. Tới 07:00, không bấm thông báo Nhắc đầu ngày, để nó vào Trung tâm thông báo | Thông báo nằm trong Trung tâm thông báo |
| 2 | Mở Trung tâm thông báo, bấm thân thông báo đó | Cửa sổ app không hiện, không có hộp thoại lỗi |
| 3 | Đổi giờ Windows sang 17:40. Tới 17:45, để Nhắc cuối ngày vào Trung tâm thông báo rồi bấm thân nó | Cửa sổ app không hiện. Mở app: danh sách cuộc của tab Agent không có cuộc mới, không lượt nào chạy |
| 4 | Mở app và để nó chạy thêm 10 phút | App không gỡ hai thông báo cũ khỏi Trung tâm thông báo |

#### TC-TB-06 · Giờ nhắc theo timezone hiện tại

| | |
|---|---|
| Truy về | FR-TB-07 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 20:00 Hà Nội |
| Dữ liệu | Việc A timebox T4 09/12 14:00–14:30 Hà Nội |
| Ghi chú | Điểm 5 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone sang `Asia/Tokyo`. Đồng hồ tới T4 09/12 09:00 Tokyo | Nhắc đầu ngày báo lúc 07:00 Tokyo (05:00 Hà Nội) |
| 2 | Đồng hồ tới 17:00 Tokyo | Việc tới giờ của A báo lúc 15:45 Tokyo (13:45 Hà Nội), dòng 2 "16:00 – 16:30 · sau 15 phút" |

## 2. Nhắc đầu ngày

#### TC-TB-07 · Nhắc đầu ngày hiện toast, bấm thì về Hôm nay

| | |
|---|---|
| Truy về | FR-TB-08, FR-TB-09 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 06:55. Danh sách hôm nay trống. Cửa sổ ở màn Lịch, có popup Chi tiết việc của một việc ngày mai đang mở |
| Ghi chú | Bước 2: điểm 6, 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 07:00 | Toast "Mỗi sáng, một khởi đầu mới" / "Dành vài phút lên kế hoạch cho hôm nay?", không có nút, dù danh sách hôm nay trống |
| 2 | Bấm toast | Màn Hôm nay, ngày đang xem là hôm nay; popup đã đóng. Tab Agent không mở |
| 3 | Đồng hồ tới 23:59 | Không có Nhắc đầu ngày lần hai |

#### TC-TB-08 · Ngày nào, giờ nào có Nhắc đầu ngày

| | |
|---|---|
| Truy về | FR-TB-08, FR-TB-33 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Giờ làm 05:00–14:00. Đồng hồ chạy từ T2 07/12/2026 00:00 tới CN 13/12/2026 24:00 ở mỗi bước |
| Ghi chú | Điểm 30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Giờ Nhắc đầu ngày 07:00 | Báo T2, T3, T4, T5, T6 lúc 07:00, dù giờ làm bắt đầu 05:00. T7, CN không báo |
| 2 | Giờ 00:00 | Báo T2–T6 lúc 00:00 |
| 3 | Giờ 23:00 | Báo T2–T6 lúc 23:00 |
| 4 | Giờ 07:00, giờ làm đổi thành 00:30–09:00 trước khi đồng hồ chạy | Báo T2–T6 lúc 07:00, không đổi theo giờ làm. T7, CN không báo |

## 3. Nhắc cuối ngày

#### TC-TB-09 · Bấm thân thông báo Windows mở đúng chỗ

| | |
|---|---|
| Truy về | FR-TB-09, FR-TB-17, FR-TB-20, FR-TB-24 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Không có Claude Code (lần dò chưa đạt, tab Agent là khối hướng dẫn kết nối). Google Calendar thật đã kết nối. Giờ của Windows: T3 08/12/2026 06:55. Trước mỗi bước: cửa sổ app ở màn Bảng, rồi đóng xuống khay; bấm thân thông báo khi nó còn trên màn hình |
| Dữ liệu | Việc A "Gọi khách" timebox 10:00–10:30, đặt từ hôm trước. Trên một lịch được chọn: sự kiện E "Họp nhóm" T3 08/12 11:00–12:00 |
| Ghi chú | Thủ công vì cần thông báo Windows thật. Điểm 9, 17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | 07:00, bấm Nhắc đầu ngày | Cửa sổ app hiện ở màn Hôm nay, lên trước, có focus |
| 2 | 09:45, bấm thân thông báo của A (không bấm Bắt đầu) | Cửa sổ app ở màn Hôm nay, popup Chi tiết việc của A mở. Không có timer chạy |
| 3 | 10:45, bấm thông báo của E | Cửa sổ app ở màn Hôm nay |
| 4 | 17:45, bấm Nhắc cuối ngày | Cửa sổ app ở màn Hôm nay. Không có cuộc nào được tạo |
| 5 | Đổi giờ Windows sang CN 13/12/2026 19:58, đợi 20:00, bấm Nhắc cuối tuần | Cửa sổ app ở màn Lịch, kiểu xem Tuần, tuần 07/12–13/12 |

#### TC-TB-10 · Chỉ nhắc cuối ngày khi hôm nay có dữ liệu

| | |
|---|---|
| Truy về | FR-TB-10, FR-TB-31 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 17:00. Mỗi bước bắt đầu từ MAU-TRONG cộng dữ liệu của bước, rồi đồng hồ tới 18:00; bước 9, 10 đồng hồ tới 24:00 |
| Ghi chú | Bước 7, 9: điểm 13 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Không có dữ liệu | Không báo |
| 2 | Chỉ có việc dở "Viết báo cáo" xếp T2 07/12, đang hiện ké | Không báo |
| 3 | Chỉ có việc "Nộp thuế" ở Drift, hạn chót 08/12, đang hiện ké | Không báo |
| 4 | Chỉ có instance của series hằng ngày, ngày 08/12, chưa xong | Báo lúc 17:45 |
| 5 | Chỉ có việc ở Drift được xong lúc 11:00 hôm nay | Báo lúc 17:45 |
| 6 | Chỉ có bản ghi thời gian 10:00–10:30 ngày 08/12 của việc dở xếp 07/12 | Báo lúc 17:45 |
| 7 | Chỉ có việc xếp 08/12 đã chuyển vào thùng rác | Không báo |
| 8 | Như bước 4 nhưng đồng hồ ở T7 12/12 | Không báo (T7 ngoài lịch làm việc) |
| 9 | Như bước 1; lúc 17:50 tạo việc xếp hôm nay | Không báo, kể cả tới 24:00 |
| 10 | Như bước 9, rồi lúc 17:55 đổi giờ làm thành 09:00–19:00 | Không báo lúc 18:45: lời nhắc của hôm nay đã tới giờ lúc 17:45 (FR-TB-31, điểm 23) |

#### TC-TB-11 · Nhắc cuối ngày khi không có agent

| | |
|---|---|
| Truy về | FR-TB-11, FR-TB-17 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Đồng hồ: T3 08/12/2026 17:40. Cửa sổ ở màn Lịch |
| Ghi chú | Bước 2: điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 17:45 | Toast "Khép lại hôm nay" / "Nhìn lại hôm nay cùng agent?", không có nút |
| 2 | Bấm toast | Màn Hôm nay. Không có cuộc nào được tạo, không có lượt nào chạy |

## 4. Nhắc cuối tuần

#### TC-TB-12 · Ngày, tuần và điều kiện của Nhắc cuối tuần

| | |
|---|---|
| Truy về | FR-TB-12, FR-TB-13, FR-TB-34 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Mỗi bước bắt đầu từ MAU-TRONG cộng dữ liệu và cài đặt của bước |
| Ghi chú | Bước 4: điểm 5 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Việc xếp T3 08/12. Đồng hồ chạy hết CN 13/12 | Báo CN 13/12 20:00, dòng 1 "Nhìn lại tuần 07 – 13/12". Chủ Nhật ngoài lịch làm việc không chặn |
| 2 | Chỉ có việc xếp CN 06/12 và việc xếp T2 14/12. Đồng hồ chạy hết CN 13/12 | Không báo |
| 3 | Đặt Thứ Sáu 17:00. Chỉ có việc xếp T7 12/12. Đồng hồ chạy hết T6 11/12 | Báo T6 11/12 17:00 (tuần tổng kết 07–13/12 có dữ liệu ở ngày sau ngày nhắc) |
| 4 | Việc xếp T3 29/12/2026. Đồng hồ chạy hết CN 03/01/2027 | Báo CN 03/01/2027 20:00, dòng 1 "Nhìn lại tuần 28/12 – 03/01" |
| 5 | Đặt Thứ Bảy 07:15, giờ làm 09:00–18:00. Việc xếp T3 08/12 | Báo T7 12/12 07:15, không theo giờ làm |

#### TC-TB-13 · Nhắc cuối tuần khi không có agent mở màn Lịch, kiểu xem Tuần

| | |
|---|---|
| Truy về | FR-TB-13, FR-TB-17, FR-BL-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Kiểu xem của màn Lịch đang là Ngày. Đồng hồ: CN 13/12/2026 19:55. Cửa sổ ở màn Bảng |
| Ghi chú | Điểm 17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 20:00 | Toast "Nhìn lại tuần 07 – 13/12" / "Tổng kết tuần rồi cùng lên kế hoạch tuần tới?", không có nút |
| 2 | Bấm toast | Màn Lịch, kiểu xem Tuần, khoảng 07/12–13/12 |
| 3 | Thoát hẳn, mở lại app, mở màn Lịch | Kiểu xem vẫn là Tuần |

## 5. Tổng kết bằng agent

#### TC-TB-14 · Bấm Nhắc cuối ngày mở cuộc mới và tự gửi lời nhắn

| | |
|---|---|
| Truy về | FR-TB-14, FR-TB-15, FR-TB-16, FR-AG-06, FR-AG-38 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Agent giả, đã kết nối; lựa chọn gần nhất của máy là model "Sonnet", effort "Cao". Đồng hồ: T3 08/12/2026 17:40. Cửa sổ ở màn Bảng, thanh bên đang mở tab Lịch; tab Agent đang mở cuộc C1 có sẵn |
| Dữ liệu | Lượt của agent giả: chỉ chữ, chờ 10 giây |
| Ghi chú | Bước 2: điểm 14. Bước 3: điểm 7 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 17:45. Bấm toast Nhắc cuối ngày | Thanh bên của màn Bảng chuyển sang tab Agent, mở một cuộc mới. Tin đầu, vai người dùng: "Tổng kết hôm nay giúp mình: đã làm được gì, Kế hoạch so với Thực tế, và mai nên làm khác đi thế nào." Lượt chạy ngay |
| 2 | Xem lần gọi agent giả | Truyền model "Sonnet", effort "Cao"; harness có phần tổng kết ngày (việc đã xong, bản ghi thời gian so với Kế hoạch, việc bị dời, gợi ý) và phần tổng kết tuần. Tiêu đề cuộc là 60 ký tự đầu của lời nhắn |
| 3 | Trong lúc toast còn hiện, bấm toast lần nữa | Tab Agent vẫn ở cuộc vừa tạo; cuộc chỉ có một tin của người dùng. Danh sách cuộc có đúng một cuộc mới; C1 không đổi |
| 4 | Giữ cuộc đó tới khi lượt xong | Không có toast của agent (đang xem đúng cuộc, FR-AG-52) |

#### TC-TB-15 · Nhắc cuối tuần từ màn không có thanh bên, khi đang có lượt khác chạy

| | |
|---|---|
| Truy về | FR-TB-14, FR-TB-15 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Agent giả, đã kết nối. Đồng hồ: CN 13/12/2026 19:59 |
| Dữ liệu | Cuộc C1 có một lượt bắt đầu lúc 19:59, agent giả chờ 5 phút. Lượt tổng kết: chỉ chữ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Ctrl+4 mở màn Tập trung (không chạy timer). Đồng hồ tới 20:00 | Toast Nhắc cuối tuần |
| 2 | Bấm toast | Màn Hôm nay, tab Agent mở một cuộc mới. Lời nhắn "Tổng kết tuần vừa rồi giúp mình, rồi cùng mình lên kế hoạch tuần tới." nằm ở hàng chờ của cuộc mới, chưa chạy. Lượt của C1 vẫn chạy |
| 3 | Đồng hồ tới 20:04, lượt của C1 xong | Lời nhắn của cuộc mới tự chạy |

#### TC-TB-16 · Lỗi của lượt tổng kết báo trong cuộc

| | |
|---|---|
| Truy về | FR-TB-15, FR-AG-03, FR-AG-18 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Agent giả, đã kết nối, lần dò đạt, tab Agent là khung trò chuyện. Đồng hồ: T3 08/12/2026 17:40 |
| Dữ liệu | Lượt tổng kết của agent giả: lỗi hết giới hạn dùng, làm mới lúc 19:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 17:45. Bấm toast Nhắc cuối ngày | Cuộc mới có lời nhắn tổng kết, rồi dòng lỗi "Hết giới hạn dùng tới 19:00" kèm Thử lại. Tab Agent vẫn là khung trò chuyện, không đổi sang khối hướng dẫn kết nối |
| 2 | Đổi kịch bản agent giả thành chỉ chữ, bấm Thử lại | Lời nhắn tổng kết được gửi lại, lượt chạy |

#### TC-TB-17 · Bấm thông báo Windows Nhắc cuối tuần với Claude Code thật

| | |
|---|---|
| Truy về | FR-TB-14, FR-TB-15, PRIV-02 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Claude Code thật đã cài và đăng nhập. Đặt giờ Windows vào Thứ Sáu, Thứ Bảy hay Chủ Nhật, 3 phút trước một mốc 15 phút (vd. 19:57); Nhắc cuối tuần đặt đúng thứ đó và mốc đó (20:00). Cửa sổ app đóng xuống khay |
| Ghi chú | Thủ công vì cần thông báo Windows và agent thật. Không đánh giá chữ của agent |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tới giờ nhắc | Thông báo Windows "Nhìn lại tuần" kèm khoảng của tuần / "Tổng kết tuần rồi cùng lên kế hoạch tuần tới?" |
| 2 | Bấm thông báo | Cửa sổ app hiện ở màn Hôm nay, tab Agent ở một cuộc mới, lời nhắn tổng kết tuần đã gửi, lượt đang chạy |

#### TC-TB-18 · Lần dò gần nhất chưa đạt thì đi đường lui, mất đăng nhập giữa chừng thì vẫn đi đường agent

| | |
|---|---|
| Truy về | FR-TB-17, FR-AG-02, FR-AG-03 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Agent giả báo đã cài nhưng chưa đăng nhập. Đồng hồ: T3 08/12/2026 17:40 |
| Ghi chú | Điểm 1. Sửa ở #79: tab Agent luôn hiện (#74); đường lui theo lần dò gần nhất chưa đạt |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Tab Agent là khối hướng dẫn kết nối "Chưa đăng nhập Claude Code" (FR-AG-02) |
| 2 | Đồng hồ tới 17:45, bấm toast Nhắc cuối ngày | Màn Hôm nay. Không có cuộc nào được tạo |
| 3 | Agent giả báo đã đăng nhập; thoát hẳn, mở lại app | Tab Agent là khung trò chuyện |
| 4 | Agent giả báo mất đăng nhập. Đồng hồ tới T4 09/12 17:45 (thêm một việc xếp 09/12), bấm toast Nhắc cuối ngày | Tab Agent mở một cuộc mới có lời nhắn tổng kết; lượt lỗi mất đăng nhập, dòng lỗi kèm hướng dẫn chạy `claude` |

## 6. Việc tới giờ

#### TC-TB-19 · Nhắc trước timebox đã đặt, Bắt đầu trên toast

| | |
|---|---|
| Truy về | FR-TB-18, FR-TB-19, FR-TB-21, FR-TB-01, FR-BL-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 08:00. Cửa sổ ở màn Hôm nay |
| Dữ liệu | Ba việc xếp hôm nay, Kế hoạch 30 phút: A "Viết báo cáo tuần", B "Trả lời email", C "Đọc hợp đồng". B có hạn chót 08/12 10:00. Lúc 08:00 kéo A vào 10:00, C vào 11:00 ở tab Lịch; B không có timebox đã đặt |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 09:45 | Toast "Viết báo cáo tuần" / "10:00 – 10:30 · sau 15 phút" kèm nút Bắt đầu. Không có nút Báo lại hay Bỏ qua |
| 2 | Bấm Bắt đầu trên toast | Timer chạy cho A từ 09:45, màn Tập trung mở với A. Timebox của A dời về 09:45–10:15 |
| 3 | Đồng hồ tới 10:20, ⏸ | Timer dừng |
| 4 | Đồng hồ tới 10:45 | Toast của C "11:00 – 11:30 · sau 15 phút" |
| 5 | Đồng hồ tới 12:00 | Không có toast lúc 11:00 hay 11:30 của C. Không có lời nhắc nào của B: B chỉ có timebox tạm, và hạn chót 10:00 không được nhắc |

#### TC-TB-20 · Timebox nào được nhắc, mức nhắc và dòng 2

| | |
|---|---|
| Truy về | FR-TB-18, FR-TB-19, FR-TB-35, FR-TB-01 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | Đồng hồ: T2 07/12/2026 08:00, chạy tới hết CN 13/12 ở mỗi bước. Mọi timebox đặt lúc 08:00 T2 |
| Ghi chú | Bước 2: điểm 19. Bước 3: điểm 3 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Việc A có timebox T3 08/12 10:00–10:30 tạo bằng chip Ngày kèm giờ; việc B là instance của series "Vào lúc" 07:00 ngày 09/12; việc C có timebox 10/12 14:00–15:00 do agent đặt | Báo A T3 09:45, B T4 06:45, C T5 13:45 |
| 2 | Việc D có hai timebox T3 08/12 09:00–09:30 và 15:00–15:30 | Báo D hai lần: 08:45 "09:00 – 09:30 · sau 15 phút" và 14:45 "15:00 – 15:30 · sau 15 phút" |
| 3 | Việc E có timebox T7 12/12 10:00–11:00 | Báo T7 09:45, dù T7 ngoài lịch làm việc |
| 4 | Việc F có timebox T3 08/12 16:00–16:30, xong lúc 09:00 T3 | Không báo F |
| 5 | Việc G xếp T3 08/12, hạn chót 08/12 10:00, không có timebox đã đặt | Không báo G lúc nào |
| 6 | Như bước 1, mức Đúng giờ | Báo A T3 10:00, dòng 2 "10:00 – 10:30", không có "· sau" |
| 7 | Như bước 1, mức Trước 1 giờ | Báo A T3 09:00, dòng 2 "10:00 – 10:30 · sau 1 giờ" |
| 8 | Như bước 1, mức Trước 5 phút | Báo A T3 09:55, dòng 2 "10:00 – 10:30 · sau 5 phút" |

#### TC-TB-21 · Bắt đầu trên thông báo Windows không mở cửa sổ app

| | |
|---|---|
| Truy về | FR-TB-20, FR-TT-27 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Giờ của Windows: T3 08/12/2026 09:40. Cửa sổ app ở màn Lịch, rồi đóng xuống khay |
| Dữ liệu | Việc A "Viết báo cáo tuần" Kế hoạch 30 phút, timebox 10:00–10:30 đặt từ hôm trước |
| Ghi chú | Thủ công vì cần nút trên thông báo Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tới 09:45 | Thông báo Windows "Viết báo cáo tuần" / "10:00 – 10:30 · sau 15 phút" kèm nút Bắt đầu |
| 2 | Bấm Bắt đầu | Cửa sổ app vẫn ẩn. Widget hiện với A, `0:00:0x` nhảy giây |
| 3 | Mở app từ khay | Màn Hôm nay; A đang chạy timer từ 09:45, timebox 09:45–10:15. Màn Tập trung không mở |

#### TC-TB-22 · Bắt đầu khi tình hình đã đổi

| | |
|---|---|
| Truy về | FR-TB-22 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 09:40. Mỗi toast còn trên màn hình trong cả bước: đồng hồ dừng trong lúc thao tác |
| Dữ liệu | Bốn việc xếp hôm nay, Kế hoạch 30 phút, timebox đặt từ hôm trước: A 10:00, B 10:30, C 11:00. Việc D không có timebox |
| Ghi chú | Điểm 4, 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 09:45, toast của A hiện. Xong A trên danh sách hôm nay, rồi bấm Bắt đầu trên toast | Không có timer chạy, không có báo gì; A vẫn Hoàn thành |
| 2 | Đồng hồ tới 10:15, toast của B hiện. Bấm Bắt đầu, Esc về Hôm nay, bấm Bắt đầu lần nữa | Lần đầu: timer chạy cho B, màn Tập trung mở. Lần hai: không có gì đổi, vẫn một lần chạy của B |
| 3 | ⏸ B. Đồng hồ tới 10:45, toast của C hiện. Bấm ▶ trên D, rồi bấm Bắt đầu trên toast của C | Timer của D dừng (lần chạy dưới 5 phút, không thành bản ghi); timer chạy cho C, màn Tập trung mở với C |
| 4 | ⏸ C. Chuyển C vào thùng rác, rồi bấm Bắt đầu trên toast của C | Không có timer chạy, không có báo gì; C vẫn ở thùng rác |

## 7. Sự kiện Google

#### TC-TB-23 · Sự kiện nào được nhắc

| | |
|---|---|
| Truy về | FR-TB-23, FR-TB-24 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Google giả đã kết nối, có ba lịch: "Công ty" (được chọn, đang hiện), "Gia đình" (được chọn, đang ẩn ở menu `Hiện lịch`), "Ngày lễ" (không được chọn). Đồng hồ: T2 07/12/2026 07:00, chạy tới hết CN 13/12. Lượt kéo lúc 07:00 |
| Dữ liệu | Trên "Công ty", T3 08/12: E1 "Họp nhóm" 10:00–11:00 bận; E2 "Ăn trưa" 12:00–13:00 Rảnh; E3 cả ngày; E4 nơi làm việc; E5 14:00 đã từ chối; E6 "Nghỉ phép" 16:00–17:00 Vắng mặt; E7 không có tên 16:30–17:00; E8 "Đứng lên" 08:00–08:15 lặp hằng ngày; E9 "Đá bóng" CN 13/12 10:00–11:00. Trên "Gia đình": F1 15:00 T3. Trên "Ngày lễ": H1 15:30 T3. Việc A có timebox T3 11:00–11:30 (ghi lên lịch Snow Rise) |
| Ghi chú | Bước 4: điểm 26. Bước 3: điểm 18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem các lời nhắc Sự kiện Google của T3 08/12 | E1 09:45 "Họp nhóm" / "10:00 – 11:00 · sau 15 phút"; E2 11:45; E6 15:45; E7 16:15; E8 07:45. Không nhắc E3, E4, E5, F1, H1 |
| 2 | Xem lời nhắc lúc 10:45 T3 | Chỉ có Việc tới giờ của A; không có Sự kiện Google cho sự kiện của A trên lịch Snow Rise |
| 3 | Xem lời nhắc của E6 | Có, dù là sự kiện Vắng mặt |
| 4 | Xem dòng 1 của E7 | "(Không có tiêu đề)" |
| 5 | Xem cả tuần | E8 báo mỗi ngày từ T2 07/12 tới CN 13/12 lúc 07:45. E9 báo CN 13/12 09:45, dù CN ngoài lịch làm việc |

#### TC-TB-24 · Nhắc sự kiện khi offline

| | |
|---|---|
| Truy về | FR-TB-23, FR-TB-24 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Google giả đã kết nối. Đồng hồ: T3 08/12/2026 09:30. Cửa sổ ở màn Bảng |
| Dữ liệu | Google giả có E1 "Họp nhóm" 10:00–11:00, đã kéo về lúc 09:30. Rồi ngắt mạng của Google giả |
| Ghi chú | Bước 2: điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 09:45 | Toast "Họp nhóm" / "10:00 – 11:00 · sau 15 phút", không có nút |
| 2 | Bấm toast | Màn Hôm nay |

## 8. Khi đang có timer chạy

#### TC-TB-25 · Đang chạy timer thì không nhắc Việc tới giờ

| | |
|---|---|
| Truy về | FR-TB-25, FR-TB-27 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Agent giả, đã kết nối, có cuộc C1, C2. Google giả đã kết nối. Đồng hồ: T3 08/12/2026 08:58 |
| Dữ liệu | Việc A timebox 09:00–09:30, B timebox 10:00–10:30, C timebox 11:00–11:30, đặt từ hôm trước. Google giả có E "Họp nhóm" 10:00–11:00. Lượt của agent giả: chỉ chữ, chờ 10 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 09:00, bấm ▶ trên A | Timer chạy cho A, timebox giữ 09:00–09:30 |
| 2 | Đồng hồ tới 09:45 (A đã lố timebox) | Không có toast của B. Có toast của E |
| 3 | Esc về Hôm nay (timer vẫn chạy). Ở C1 gửi tin, mở C2 | Lượt xong: toast "Mình xong rồi" |
| 4 | Đồng hồ tới 09:50, ⏸. Đồng hồ tới 10:30 | Không có lời nhắc nào của B |
| 5 | Đồng hồ tới 10:38, ▶ A (màn Tập trung mở). Đồng hồ tới 10:42, bấm Nghỉ | Đang nghỉ tới 10:47 |
| 6 | Đồng hồ tới 10:50 | Không có lời nhắc nào của C lúc 10:45 |

#### TC-TB-26 · Lời nhắc ngày lùi tới lúc dừng timer

| | |
|---|---|
| Truy về | FR-TB-26 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Đồng hồ: T3 08/12/2026 06:30 |
| Dữ liệu | Việc A "Viết báo cáo tuần" xếp hôm nay, Kế hoạch 2 giờ, chưa có timebox |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A | Timer chạy, màn Tập trung mở |
| 2 | Đồng hồ tới 07:00 | Không có toast Nhắc đầu ngày |
| 3 | Đồng hồ tới 10:00, ⏸ | Toast "Mỗi sáng, một khởi đầu mới" / "Dành vài phút lên kế hoạch cho hôm nay?" hiện ngay lúc 10:00 |
| 4 | Đồng hồ tới 17:30, ▶ A. Đồng hồ tới 17:45 | Không có toast Nhắc cuối ngày |
| 5 | Đồng hồ tới 17:50, bấm Nghỉ | Không có toast (đang nghỉ vẫn tính là có timer chạy) |
| 6 | Đồng hồ tới 17:55, hết giờ nghỉ, không chạy tiếp | Toast Nhắc cuối ngày hiện lúc 17:55 |

#### TC-TB-27 · Lùi qua 00:00 thì bỏ, nhiều lời nhắc cùng lùi, timer tự dừng

| | |
|---|---|
| Truy về | FR-TB-26, FR-TB-05 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TUAN (mỗi ngày trong tuần có dữ liệu). Khoá màn hình, máy ngủ và thức dậy là sự kiện giả lập. Mỗi bước bắt đầu lại từ trạng thái này |
| Ghi chú | Bước 2–4: điểm 20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắc cuối tuần đặt Thứ Sáu 18:00. Timer chạy từ T6 11/12 17:30, dừng lúc T7 12/12 00:10 | Không báo Nhắc cuối ngày của 11/12, không báo Nhắc cuối tuần của tuần 07–13/12, kể cả lúc 00:10 |
| 2 | Timer chạy từ T3 08/12 06:30, dừng lúc 18:30 | Lúc 18:30 báo hai lời nhắc riêng: Nhắc đầu ngày trước, rồi Nhắc cuối ngày |
| 3 | Timer chạy từ T4 09/12 06:30; lúc 07:30 khoá màn hình | Timer tự dừng lúc 07:30; Nhắc đầu ngày báo lúc 07:30 |
| 4 | Timer chạy từ T5 10/12 06:30; lúc 07:30 máy ngủ, 08:00 thức dậy | Không báo Nhắc đầu ngày lúc ngủ hay lúc thức dậy; hôm đó không còn Nhắc đầu ngày |

## 9. Đặt và đổi giờ

#### TC-TB-28 · Đặt sát giờ thì không nhắc

| | |
|---|---|
| Truy về | FR-TB-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Google giả đã kết nối. Đồng hồ: T3 08/12/2026 08:40 |
| Dữ liệu | Việc A "Gọi khách", B "Đọc hợp đồng" xếp hôm nay, Kế hoạch 30 phút, chưa có timebox |
| Ghi chú | Bước 3: điểm 22 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kéo A vào 09:00 ở tab Lịch. Đồng hồ tới 08:45 | Toast của A "09:00 – 09:30 · sau 15 phút" |
| 2 | Đồng hồ tới 08:50, kéo B vào 09:00. Đồng hồ tới 09:30 | Không có lời nhắc nào của B, kể cả lúc 09:00 |
| 3 | Lúc 09:50, Google giả thêm E1 "Họp nhóm" 10:00–11:00 và E2 "Gặp đối tác" 11:00–12:00. Lúc 09:52 bấm "Đồng bộ ngay". Đồng hồ tới 11:00 | Không có lời nhắc của E1. Toast của E2 lúc 10:45 |

#### TC-TB-29 · Đổi giờ sau khi đã nhắc

| | |
|---|---|
| Truy về | FR-TB-29 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Google giả đã kết nối. Đồng hồ: T3 08/12/2026 09:40 |
| Dữ liệu | Timebox đặt từ hôm trước: A 10:00–10:30, B 14:00–14:30, C 16:00–16:30, D 17:00–17:30. Google giả có E "Họp nhóm" 13:00–13:30, đã kéo về |
| Ghi chú | Bước 3–5: điểm 21 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 09:45 | Toast của A "10:00 – 10:30 · sau 15 phút" |
| 2 | Đồng hồ tới 09:50, kéo A sang 11:00. Đồng hồ tới 10:45 | Toast của A lần nữa: "11:00 – 11:30 · sau 15 phút" |
| 3 | Đồng hồ tới 10:50, co mép dưới của A tới 11:45. Đồng hồ tới 12:00 | Không có lời nhắc nào nữa của A |
| 4 | Co mép dưới của B tới 15:00. Đồng hồ tới 12:45; lúc 12:50 Google giả đổi E sang 14:00–14:30, lúc 12:52 bấm "Đồng bộ ngay". Đồng hồ tới 13:45 | 12:45: toast của E "13:00 – 13:30 · sau 15 phút". 13:45: toast của B "14:00 – 15:00 · sau 15 phút" và toast của E "14:00 – 14:30 · sau 15 phút" |
| 5 | Đồng hồ tới 15:40, đổi mức Việc tới giờ sang Trước 30 phút. Đồng hồ tới 17:00 | Không có lời nhắc của C (giờ nhắc mới 15:30 đã qua). Toast của D lúc 16:30 "17:00 – 17:30 · sau 30 phút" |

#### TC-TB-30 · Bỏ trước giờ nhắc thì không nhắc

| | |
|---|---|
| Truy về | FR-TB-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Google giả đã kết nối. Mỗi bước: việc X có timebox T3 08/12/2026 10:00–10:30 và sự kiện E 10:00–11:00 trên lịch "Công ty" đang chọn, đặt từ hôm trước; thao tác của bước làm lúc 09:30 (sự kiện bên Google kèm một lượt kéo lúc 09:30); đồng hồ chạy tới 11:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gỡ timebox của X | Không nhắc X |
| 2 | Xong X | Không nhắc X |
| 3 | Cho X vào Drift | Không nhắc X |
| 4 | Chuyển X vào thùng rác | Không nhắc X |
| 5 | X là instance của series; Bỏ lần này | Không nhắc X |
| 6 | Xoá E bên Google | Không nhắc E |
| 7 | Từ chối E bên Google | Không nhắc E |
| 8 | Bỏ chọn lịch "Công ty" ở Cài đặt | Không nhắc E |
| 9 | Ẩn lịch "Công ty" ở menu `Hiện lịch` | Không nhắc E |
| 10 | Ngắt kết nối Google Calendar | Không nhắc E |
| 11 | Ẩn lịch "Công ty" lúc 09:30, hiện lại lúc 09:40 | Nhắc E lúc 09:45 |

## 10. Tối đa một lần

#### TC-TB-31 · Nhắc ngày tối đa một lần khi đổi giờ

| | |
|---|---|
| Truy về | FR-TB-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | MAU-TUAN. Đồng hồ: T3 08/12/2026 06:50 |
| Ghi chú | Bước 3: điểm 2. Lần nhắc đã tới giờ không có trong file xuất (TC-DL-08), nên nhập dữ liệu không làm nhắc lại (TC-DL-20, [`du-lieu.md`](du-lieu.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 07:00 | Báo Nhắc đầu ngày |
| 2 | Lúc 07:10 đổi giờ Nhắc đầu ngày sang 10:00 và đổi giờ làm thành 11:00–19:00. Đồng hồ tới 10:10 | Không báo Nhắc đầu ngày lúc 10:00 |
| 3 | Thoát hẳn lúc 10:10, mở lại lúc 10:15. Đồng hồ tới 18:50 | Không báo Nhắc đầu ngày. Báo Nhắc cuối ngày lúc 18:45 |
| 4 | Lúc 18:50 đổi mức Nhắc cuối ngày sang Lúc kết thúc giờ làm. Đồng hồ tới 19:30 | Không báo lần hai lúc 19:00 |
| 5 | Lúc T4 09/12 08:30 đổi giờ Nhắc đầu ngày sang 08:00. Đồng hồ tới 12:00 | Không báo Nhắc đầu ngày của 09/12 (giờ nhắc mới 08:00 đã qua) |
| 6 | Lúc T5 10/12 07:00 đổi giờ Nhắc đầu ngày sang 09:00. Đồng hồ tới 10:00 | Báo Nhắc đầu ngày lúc 09:00, một lần |

#### TC-TB-32 · Nhắc cuối tuần tối đa một lần mỗi tuần

| | |
|---|---|
| Truy về | FR-TB-31, FR-TB-34 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Mỗi tuần từ 07/12 tới 20/12/2026 có việc xếp T3. Mỗi bước bắt đầu lại từ trạng thái này, Nhắc cuối tuần theo mặc định |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới CN 13/12 20:00. Lúc 20:30 đổi giờ sang 21:00. Đồng hồ tới CN 20/12 23:59 | Báo CN 13/12 20:00, không báo lúc 21:00 cùng ngày. Báo CN 20/12 21:00 |
| 2 | Lúc T6 11/12 18:00 đổi sang Thứ Sáu 17:00. Đồng hồ tới T6 18/12 23:59 | Không báo tuần 07–13/12, kể cả CN 13/12. Báo T6 18/12 17:00 |

## 11. Cài đặt › Thông báo

#### TC-TB-33 · Bố cục và mặc định của Cài đặt › Thông báo

| | |
|---|---|
| Truy về | FR-TB-32, FR-TB-33, FR-TB-34, FR-TB-35, FR-TB-36 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Google Calendar chưa kết nối |
| Ghi chú | Bước 1, 3: điểm 25 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Thông báo | Sáu dòng theo thứ tự Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, đường kẻ, Việc tới giờ, Sự kiện Google, Agent. Không có tiêu đề nhóm, không có chữ giải thích, không có "Tắt tất cả". Mọi công tắc bật. Dòng Sự kiện Google có mặt |
| 2 | Mở dropdown của Nhắc đầu ngày, rồi ô chọn của Nhắc cuối ngày | Nhắc đầu ngày: 24 giá trị từ 00:00 tới 23:00, bước 1 giờ; đang chọn 07:00. Nhắc cuối ngày: Lúc kết thúc giờ làm, Trước 15 phút, Trước 30 phút, Trước 1 giờ; đang chọn Trước 15 phút |
| 3 | Mở dropdown thứ và ô giờ của Nhắc cuối tuần | Thứ: Thứ Sáu, Thứ Bảy, Chủ Nhật; đang chọn Chủ Nhật. Ô giờ có 96 giá trị từ 00:00 tới 23:45, bước 15 phút; đang chọn 20:00 |
| 4 | Mở ô chọn của Việc tới giờ, rồi của Sự kiện Google | Mỗi ô: Đúng giờ, Trước 5 phút, Trước 10 phút, Trước 15 phút, Trước 30 phút, Trước 1 giờ; đang chọn Trước 15 phút |
| 5 | Xem dòng Agent | Chỉ có công tắc, không có ô chọn |
| 6 | Đổi Nhắc cuối tuần sang Thứ Bảy 07:15. Thoát hẳn, mở lại app, mở Cài đặt › Thông báo | Vẫn Thứ Bảy 07:15 |

#### TC-TB-34 · Tắt công tắc giữ giá trị, không nhắc bù khi bật lại

| | |
|---|---|
| Truy về | FR-TB-37, FR-TB-36 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Agent giả, đã kết nối, có cuộc C1, C2. Đồng hồ: T3 08/12/2026 06:30 |
| Dữ liệu | Việc A xếp hôm nay, không có timebox. Timebox đặt từ hôm trước: B 10:00–10:30, C 11:00–11:30. Lượt của agent giả: chỉ chữ |
| Ghi chú | Điểm 24 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên A. Đồng hồ tới 07:10, tắt Nhắc đầu ngày ở Cài đặt › Thông báo | Dropdown của dòng mờ, vẫn hiện 07:00 |
| 2 | Đồng hồ tới 07:20, ⏸ | Không có toast Nhắc đầu ngày |
| 3 | Bật lại Nhắc đầu ngày lúc 07:25. Đồng hồ tới 07:30 | Không có toast Nhắc đầu ngày |
| 4 | Đổi Việc tới giờ sang Trước 30 phút rồi tắt. Đồng hồ tới 09:35 | Ô mờ, vẫn hiện Trước 30 phút. Không có lời nhắc của B lúc 09:30 |
| 5 | Bật lại Việc tới giờ lúc 09:40. Đồng hồ tới 10:35 | Không có lời nhắc của B. Toast của C lúc 10:30 "11:00 – 11:30 · sau 30 phút" |
| 6 | Tắt dòng Agent. Ở C1 gửi tin, mở C2, chờ lượt xong | Không có toast của agent |

#### TC-TB-35 · Giờ Nhắc đầu ngày chọn ở onboarding

| | |
|---|---|
| Truy về | FR-TB-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Hồ sơ chưa có, chưa onboarding. Đồng hồ: T3 08/12/2026 07:00 |
| Ghi chú | Màn Chọn giờ làm việc theo FR-OB-11, 31: chọn sẵn 08:00–18:00 và 07:00. Không nhắc khi chưa có hồ sơ: TC-OB-20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đi hết onboarding, ở màn Chọn giờ làm việc chọn 08:30–17:30 và giờ lập kế hoạch 09:00 | Không có câu hỏi nào khác về giờ nhắc |
| 2 | Mở Cài đặt › Thông báo | Mọi dòng bật. Nhắc đầu ngày 09:00; các dòng khác giá trị mặc định |
| 3 | Về Hôm nay, tạo một việc xếp hôm nay. Đồng hồ tới 17:20 | Toast Nhắc đầu ngày lúc 09:00, toast Nhắc cuối ngày lúc 17:15 |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-TB-01 | TC-TB-19, TC-TB-20, TC-TB-03 |
| FR-TB-02 | TC-TB-01 |
| FR-TB-03 | TC-TB-01, TC-TB-02 |
| FR-TB-04 | TC-TB-03 |
| FR-TB-05 | TC-TB-04, TC-TB-27, TC-SRS-14 |
| FR-TB-06 | TC-TB-05, TC-SRS-14 |
| FR-TB-07 | TC-TB-06 |
| FR-TB-08 | TC-TB-07, TC-TB-08 |
| FR-TB-09 | TC-TB-07, TC-TB-09 |
| FR-TB-10 | TC-TB-10 |
| FR-TB-11 | TC-TB-11, TC-TB-03 |
| FR-TB-12 | TC-TB-12 |
| FR-TB-13 | TC-TB-12, TC-TB-13, TC-TB-03 |
| FR-TB-14 | TC-TB-14, TC-TB-15, TC-TB-17 |
| FR-TB-15 | TC-TB-14, TC-TB-15, TC-TB-16, TC-TB-17, TC-AG-08 |
| FR-TB-16 | TC-TB-14 |
| FR-TB-17 | TC-TB-11, TC-TB-13, TC-TB-18, TC-TB-09 |
| FR-TB-18 | TC-TB-19, TC-TB-20 |
| FR-TB-19 | TC-TB-19, TC-TB-20 |
| FR-TB-20 | TC-TB-21, TC-TB-09, TC-SRS-14 |
| FR-TB-21 | TC-TB-19, TC-TB-03 |
| FR-TB-22 | TC-TB-22 |
| FR-TB-23 | TC-TB-23, TC-TB-24 |
| FR-TB-24 | TC-TB-23, TC-TB-24, TC-TB-09 |
| FR-TB-25 | TC-TB-25 |
| FR-TB-26 | TC-TB-26, TC-TB-27 |
| FR-TB-27 | TC-TB-25 |
| FR-TB-28 | TC-TB-28 |
| FR-TB-29 | TC-TB-29 |
| FR-TB-30 | TC-TB-30 |
| FR-TB-31 | TC-TB-31, TC-TB-32, TC-TB-10 |
| FR-TB-32 | TC-TB-33, TC-TB-02 |
| FR-TB-33 | TC-TB-08, TC-TB-33 |
| FR-TB-34 | TC-TB-12, TC-TB-33, TC-TB-32 |
| FR-TB-35 | TC-TB-20, TC-TB-33 |
| FR-TB-36 | TC-TB-33, TC-TB-34 |
| FR-TB-37 | TC-TB-34 |
| FR-TB-38 | TC-TB-35 |
| FR-AG-02 | TC-TB-18 |
| FR-AG-03 | TC-TB-16, TC-TB-18 |
| FR-AG-06 | TC-TB-14 |
| FR-AG-18 | TC-TB-16 |
| FR-AG-38 | TC-TB-14 |
| FR-BL-16 | TC-TB-13 |
| FR-BL-31 | TC-TB-19 |
| FR-TT-27 | TC-TB-21 |
| WIN-06 | TC-TB-05 |
| PRIV-02 | TC-TB-17 |

Dòng FR-TB-05, FR-TB-06, FR-TB-20 trỏ thêm tới TC-SRS-14 ở [`chung.md`](chung.md) (nút trên thông báo, Trung tâm thông báo, app đã thoát). Dòng FR-TB-15 trỏ thêm tới TC-AG-08 ở [`agent.md`](agent.md) (lời nhắn tổng kết là một lần gọi `claude`). Các dòng FR của nhóm khác chỉ ghi test case của file này; test case chính của chúng ở file của nhóm đó. Các test case ở file khác cũng truy về FR của nhóm này: TC-AG-08, TC-AG-52 ([`agent.md`](agent.md)), TC-SRS-14 ([`chung.md`](chung.md)), TC-XN-03, TC-XN-04, TC-XN-06, TC-XN-08, TC-XN-11 ([`xuyen-nhom.md`](xuyen-nhom.md)).
