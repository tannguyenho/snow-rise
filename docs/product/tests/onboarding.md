# Test case nhóm Onboarding

Cập nhật: 11/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#76); sửa TC-OB-10, 17, 18, 19 theo #74 (#79); sửa TC-OB-07 theo #23 (#83); sửa câu chữ theo #25 (#99)

Test case cho [`features/onboarding.md`](../features/onboarding.md), theo khuôn [`khuon.md`](khuon.md). Môi trường và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #22, [ADR-0029](../../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md). Khởi động lạnh (PERF-02) đo ở TC-SRS-02 ([`chung.md`](chung.md)); phím tắt toàn cục và khay khi chưa xong onboarding kiểm thêm ở TC-WIN-18 ([`windows.md`](windows.md)).

Bước nào kiểm một điểm suy ra của `onboarding.md` mục 7 thì Ghi chú nêu số của điểm đó. Câu chữ trích trong kết quả mong đợi là bản tạm của FR; câu chữ đổi trên design thì sửa theo file ngôn ngữ, không đổi bước.

**Mặc định riêng của file này** (khác khuôn mục 6): bản build test; **chưa có hồ sơ** (thư mục dữ liệu trống, chưa có cài đặt của máy), app đã thoát; "Đồng hồ: T3 08/12/2026 09:00". Agent giả (khuôn mục 10, TEST-03) trả lời lần dò: **đạt**. Google giả (TEST-05, [`lich-google.md`](lich-google.md)) có tài khoản `tk-a@example.com` với ba lịch: lịch chính `tk-a@example.com` (`selected` có), "Công ty" (`selected` có), "Sinh nhật" (`selected` không); app **chưa kết nối**. "Mở app" là chạy app như mở từ menu Start. Test case ghi khác thì theo test case.

**Thủ công** dùng bản đã cài bằng installer, Claude Code thật và tài khoản Google thật dùng để test, ghi trạng thái ở Tiền điều kiện.

---

## 1. Splash

#### TC-OB-01 · Mở app lần đầu: Splash rồi màn Giới thiệu

| | |
|---|---|
| Truy về | FR-OB-01, FR-OB-05, FR-OB-06, FR-OB-07, FR-OB-08 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Cửa sổ app phóng to, có Splash: logo bông tuyết sáu mũi tên đang chạy, chữ "Snow Rise" (không có "xin chào"), ở đáy đúng một tip thuộc bộ 6 của FR-OB-06. Không có chấm tiến trình, không có nút nào ngoài – □ × |
| 2 | Chờ app tải xong, không bấm gì | Splash tự chuyển sang màn Giới thiệu ngay khi tải xong. Có bốn chấm, chấm 1 đậm. Không có thanh điều hướng trái, không có thanh bên |
| 3 | Đọc DB | Không có hồ sơ, channel hay cài đặt của hồ sơ nào |

#### TC-OB-02 · Tip lấy từ bảng tip trong DB, chọn ngẫu nhiên

| | |
|---|---|
| Truy về | FR-OB-06 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | DB mới tạo, chưa có hồ sơ |
| Ghi chú | Điểm 2 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đọc bảng tip | Đúng sáu tip, chữ đúng sáu câu của FR-OB-06 |
| 2 | Gọi bộ chọn tip 600 lần | Mỗi kết quả là một trong sáu tip; cả sáu đều xuất hiện, mỗi tip từ 50 tới 150 lần |
| 3 | Thêm vào bảng tip "Tip thử", xoá tip "Đặt mục tiêu tuần để biết việc nào quan trọng nhất.". Gọi bộ chọn 600 lần | Chỉ ra các tip đang có trong bảng: có "Tip thử", không có tip đã xoá. Không cần build lại app |
| 4 | Tạo hồ sơ, xuất JSON (CLD-13) | File xuất không có bảng tip |

#### TC-OB-03 · Splash chỉ có khi app khởi động có mở cửa sổ

| | |
|---|---|
| Truy về | FR-OB-07, FR-OB-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, đã có hồ sơ (MAU-TRONG), tự khởi động đang bật. App đã thoát |
| Ghi chú | Thủ công vì cần menu Start, khay, phím tắt toàn cục và khởi động lại Windows. Bước 3, 4: điểm 1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app từ menu Start | Splash hiện, tip ở đáy; tải xong thì vào Hôm nay, không chờ thêm. Thời gian khởi động lạnh đo ở TC-SRS-02 |
| 2 | Thoát hẳn từ menu khay, mở lại từ menu Start | Splash hiện lại, rồi Hôm nay |
| 3 | Đóng cửa sổ bằng ×. Bấm trái icon khay | Cửa sổ hiện ở Hôm nay, không có Splash |
| 4 | Mở app từ menu Start lần nữa khi cửa sổ đang hiện | Cửa sổ đưa lên trước, không có Splash |
| 5 | Khởi động lại Windows, đăng nhập | App tự chạy, chỉ có icon khay; không có cửa sổ, không có Splash |
| 6 | Bấm trái icon khay | Cửa sổ hiện ở Hôm nay, không có Splash |

#### TC-OB-04 · Sáng, tối và giảm hiệu ứng động theo Windows

| | |
|---|---|
| Truy về | FR-OB-02, FR-OB-05, FR-OB-10, A11Y-03 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, chưa có hồ sơ, app đã thoát. Windows: chế độ tối, "Hiệu ứng hoạt ảnh" tắt |
| Ghi chú | Thủ công vì cần đổi cài đặt của Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Splash nền tối; logo bông tuyết đứng yên |
| 2 | Ở màn Giới thiệu, rê chuột lên từng card | Nền tối. Card đang hover đổi màu ngay, không chuyển động |
| 3 | Thoát hẳn từ menu khay. Bật lại "Hiệu ứng hoạt ảnh", đổi Windows sang chế độ sáng. Mở app, rê chuột lên card 2 ở màn Giới thiệu | Splash nền sáng, logo chạy. Card 2 chuyển động và đổi từ gray sang màu |

## 2. Khung và đi qua các màn

#### TC-OB-05 · Đi tới, quay lại giữa bốn màn, lựa chọn còn nguyên

| | |
|---|---|
| Truy về | FR-OB-02, FR-OB-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả trả lời lần dò: chưa cài |
| Ghi chú | Bước 1: điểm 3. Bước 2: điểm 13. Bước 5, 6: điểm 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, chờ tới màn Giới thiệu | Cửa sổ phóng to, không phải toàn màn hình (thấy vùng taskbar), có – □ × ở góc phải trên. Không có "‹ Quay lại", không có nút bỏ qua cả onboarding |
| 2 | Bấm chấm thứ 3 | Không có gì đổi; vẫn ở Giới thiệu |
| 3 | Bấm "Bắt đầu nào" | Màn Chọn giờ làm việc, chấm 2 đậm, có "‹ Quay lại" |
| 4 | Kéo hai đầu thanh thành 09:00–17:30, chọn giờ lập kế hoạch 08:00. Bấm "Tiếp tục" | Màn Kết nối lịch, chấm 3 đậm, có "‹ Quay lại" |
| 5 | Bấm "‹ Quay lại" | Màn Chọn giờ làm việc, số lớn "09:00 – 17:30", dropdown 08:00 |
| 6 | Bấm "‹ Quay lại", rồi "Bắt đầu nào" | Màn Giới thiệu, rồi màn Chọn giờ làm việc vẫn 09:00–17:30 và 08:00 |
| 7 | Bấm "Tiếp tục" hai lần | Màn Kết nối agent, chấm 4 đậm, có "‹ Quay lại" |

#### TC-OB-06 · Phím tắt trong app không chạy ở onboarding

| | |
|---|---|
| Truy về | FR-OB-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Ghi chú | Điểm 12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app; trong lúc Splash hiện, nhấn Ctrl+1 | Không có gì đổi; Splash xong vẫn vào Giới thiệu |
| 2 | Ở Giới thiệu, lần lượt nhấn Ctrl+1, Ctrl+2, Ctrl+3, Ctrl+4, Ctrl+5, N, F, ?, Ctrl+F | Vẫn ở Giới thiệu; không mở màn, popup Thêm việc, Bảng phím tắt hay tab Tìm kiếm nào |
| 3 | Sang màn Chọn giờ làm việc, nhấn N | Vẫn ở màn Chọn giờ làm việc; khoảng giờ làm không đổi |

## 3. Màn Giới thiệu

#### TC-OB-07 · Nội dung màn Giới thiệu và hover card

| | |
|---|---|
| Truy về | FR-OB-09, FR-OB-10 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Ghi chú | Bước 2 đến 4: điểm 13. Câu dẫn, mô tả card: điểm 10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, chờ tới màn Giới thiệu | Tiêu đề "Snow Rise xin chào", câu dẫn của FR-OB-09; ba card theo thứ tự "Xây dựng thói quen lập kế hoạch mỗi ngày", "Tập trung mục tiêu và đánh giá hiệu quả", "Agent đồng hành hỗ trợ triển khai", mỗi card một icon và một câu mô tả; nút "Bắt đầu nào", dưới nút là link "Khôi phục từ bản sao lưu" (link kiểm ở TC-DL-30, 31) |
| 2 | Xem ba card, rồi rê chuột lên card 2 | Ban đầu cả ba card màu gray. Card 2 chuyển động và đổi sang màu; card 1 và 3 giữ gray |
| 3 | Đưa chuột ra khỏi card 2 | Card 2 về gray |
| 4 | Bấm card 2 | Không có gì đổi |
| 5 | Bấm "Bắt đầu nào" | Màn Chọn giờ làm việc |

## 4. Màn Chọn giờ làm việc

#### TC-OB-08 · Chọn giờ làm và giờ lập kế hoạch bằng chuột

| | |
|---|---|
| Truy về | FR-OB-11, FR-OB-12, FR-OB-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Chọn giờ làm việc |
| Ghi chú | Bước 3: điểm 14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem màn | Tiêu đề "Thời gian tập trung cho công việc?"; số lớn "08:00 – 18:00"; thanh hai đầu ở 08:00 và 18:00, thang đo 00–24 dưới thanh, vạch và nhãn trong khoảng 08:00–18:00 sáng lên. Không có dòng chữ dưới thanh. Dưới thang đo có card "Thời gian lập kế hoạch mỗi ngày", dropdown hiện 07:00. Có "‹ Quay lại" và "Tiếp tục" |
| 2 | Kéo đầu trái tới chỗ ứng với 08:37 rồi thả | Đầu trái ở 08:30; số lớn "08:30 – 18:00" đổi ngay trong lúc kéo; vạch và nhãn trong khoảng 08:30–18:00 sáng lên, vạch 08:00 thôi sáng |
| 3 | Bấm vào thanh ở chỗ ứng với 20:00 | Đầu phải (gần hơn) nhảy tới 20:00; số lớn "08:30 – 20:00" |
| 4 | Kéo đầu trái qua bên phải đầu phải | Đầu trái dừng ở 19:45; số lớn "19:45 – 20:00" |
| 5 | Bấm dropdown của card | 24 giá trị từ 00:00 tới 23:00, bước 1 giờ; 07:00 đang chọn |
| 6 | Chọn 06:00 | Dropdown hiện 06:00; thanh vẫn 19:45–20:00 |
| 7 | Nhấn Tab tới dropdown, Enter, ↓ hai lần, Enter | Dropdown hiện 08:00 |

#### TC-OB-09 · Bàn phím và giới hạn của thanh

| | |
|---|---|
| Truy về | FR-OB-12, A11Y-01 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Chọn giờ làm việc, khoảng 08:00–18:00 |
| Ghi chú | Điểm 4 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhấn Tab tới đầu trái | Đầu trái có viền focus rõ |
| 2 | Nhấn ← 32 lần | Đầu trái ở 00:00, số lớn "00:00 – 18:00" |
| 3 | Nhấn ← thêm một lần | Vẫn 00:00 |
| 4 | Nhấn Tab tới đầu phải, nhấn → 24 lần, rồi → thêm một lần | Đầu phải ở 24:00 rồi đứng yên; số lớn "00:00 – 24:00" |
| 5 | Nhấn ← 95 lần | Đầu phải ở 00:15 |
| 6 | Nhấn ← thêm một lần | Vẫn 00:15. Khoảng là 15 phút |
| 7 | Nhấn Shift+Tab về đầu trái, nhấn → | Đầu trái vẫn 00:00, không vượt đầu phải |

#### TC-OB-10 · Giờ làm và giờ lập kế hoạch lưu vào hồ sơ khi xong

| | |
|---|---|
| Truy về | FR-OB-13, FR-OB-23, FR-OB-31, FR-TB-38 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng "Đồng hồ: T3 08/12/2026 07:00". Agent giả: chưa cài |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, tới màn Chọn giờ làm việc, chọn 08:30–17:30 và giờ lập kế hoạch 08:00. Bấm "Tiếp tục" ba lần | Vào Hôm nay. Không có câu hỏi nào về ngày làm việc hay giờ nhắc khác |
| 2 | Đọc cài đặt của hồ sơ | Giờ làm 08:30–17:30, áp cho mọi ngày; lịch làm việc Thứ Hai–Thứ Sáu; giờ Nhắc đầu ngày 08:00 |
| 3 | Mở màn Lịch, kiểu xem Tuần | Ngoài 08:30–17:30 tô nhạt ở mọi ngày, kể cả T7, CN |
| 4 | Về Hôm nay. Đồng hồ tới 08:05 | Toast Nhắc đầu ngày lúc 08:00 |

## 5. Màn Kết nối lịch

#### TC-OB-11 · Kết nối Google ở màn Kết nối lịch, phần của hồ sơ ghi khi xong

| | |
|---|---|
| Truy về | FR-OB-14, FR-OB-15, FR-OB-16, FR-OB-17, FR-OB-24 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Kết nối lịch |
| Ghi chú | Bước 3: điểm 15, 16. Bước 3, 6: điểm 6 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem màn | Tiêu đề "Kết nối với lịch của bạn", câu dẫn của FR-OB-14. Khung có icon lịch, "Google Calendar" và nút "Kết nối Google Calendar". Dưới khung "‹ Quay lại", "Tiếp tục"; không có "Bỏ qua" |
| 2 | Bấm "Kết nối Google Calendar" | Trang đồng ý của Google giả mở trong trình duyệt mặc định, có bước chọn tài khoản, xin đúng ba scope. Khung ghi "Đang chờ trình duyệt…" kèm Huỷ; dưới khung vẫn "‹ Quay lại", "Tiếp tục" |
| 3 | Chọn `tk-a@example.com`, đồng ý đủ scope | Khung: ✓ và `tk-a@example.com`, không có dòng chữ nào khác, không có danh sách lịch, "Đồng bộ ngay" hay "Ngắt kết nối". Dưới khung vẫn "‹ Quay lại", "Tiếp tục". Credential Manager có token. Google giả: không có lịch "Snow Rise" mới, không có request đọc sự kiện |
| 4 | Bấm "Tiếp tục", rồi "‹ Quay lại" ở màn Kết nối agent | Màn Kết nối agent, rồi màn Kết nối lịch vẫn ✓ `tk-a@example.com` và "Tiếp tục" |
| 5 | Bấm "Tiếp tục", rồi "Xong" | Vào Hôm nay |
| 6 | Xem Google giả và cài đặt của hồ sơ | Google giả có một lịch "Snow Rise" mới; ID của nó lưu trong cài đặt của hồ sơ. Lịch được chọn: `tk-a@example.com`, "Công ty"; "Sinh nhật" không. Có request đọc sự kiện của hai lịch được chọn |
| 7 | Mở menu `Hiện lịch` ở header tab Lịch (thanh bên của Hôm nay) | Có dòng Snow Rise, `tk-a@example.com`, "Công ty", `Việc đã hoàn thành`; dòng cuối `Quản lý lịch…` |

#### TC-OB-12 · Huỷ, từ chối, rời màn khi đang chờ trình duyệt

| | |
|---|---|
| Truy về | FR-OB-15, FR-OB-16 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Kết nối lịch |
| Ghi chú | Bước 2: điểm 5. Bước 3 đến 5: điểm 17 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Kết nối Google Calendar", rồi Huỷ | Khung về nút "Kết nối Google Calendar", không kèm chữ nào |
| 2 | Bấm kết nối; trên trang đồng ý của Google giả chọn từ chối | Khung về nút kết nối, không kèm chữ nào; dưới khung "‹ Quay lại", "Tiếp tục" |
| 3 | Bấm kết nối; trong lúc chờ bấm "‹ Quay lại", rồi "Tiếp tục" ở màn Chọn giờ làm việc | Màn Chọn giờ làm việc, rồi màn Kết nối lịch với nút kết nối |
| 4 | Trên trang đồng ý vừa mở ở bước 3, chọn tài khoản và đồng ý | App không nhận; khung vẫn chưa kết nối |
| 5 | Bấm kết nối; trong lúc chờ bấm "Tiếp tục", rồi "‹ Quay lại" ở màn Kết nối agent | Màn Kết nối agent, rồi màn Kết nối lịch với nút kết nối |
| 6 | Xem Credential Manager và Google giả | Không có token của Snow Rise; Google giả không có lịch "Snow Rise" mới |

#### TC-OB-13 · Thiếu quyền rồi Thử lại

| | |
|---|---|
| Truy về | FR-OB-14, FR-OB-15 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Kết nối lịch |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm kết nối; trên trang đồng ý bỏ tick `calendar.events.readonly`, đồng ý | Khung: "Thiếu quyền truy cập lịch" kèm "Thử lại", không có dòng giải thích. Dưới khung "‹ Quay lại", "Tiếp tục". Google giả: không có lịch "Snow Rise" mới, không có request đọc sự kiện |
| 2 | Bấm "Thử lại" | Trang đồng ý mở lại, xin đủ ba scope; khung "Đang chờ trình duyệt…" kèm Huỷ |
| 3 | Đồng ý đủ scope | Khung: ✓ `tk-a@example.com`; dưới khung vẫn "‹ Quay lại", "Tiếp tục" |

#### TC-OB-14 · Đi tiếp khi thiếu quyền thì không tạo lịch Snow Rise

| | |
|---|---|
| Truy về | FR-OB-24 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; màn Kết nối lịch đang thiếu quyền như TC-OB-13 bước 1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Tiếp tục", rồi "Xong" ở màn Kết nối agent | Vào Hôm nay; hồ sơ đã tạo |
| 2 | Xem Google giả | Không có lịch "Snow Rise" mới, không có request đọc hay ghi sự kiện |
| 3 | Mở mục Lịch trong Cài đặt | Phần kết nối ở trạng thái lỗi kết nối "Thiếu quyền truy cập lịch" kèm "Kết nối lại" (FR-GC-05) |

## 6. Màn Kết nối agent

#### TC-OB-15 · Dò đạt, bấm Xong thì tab Agent mở cuộc mới có câu gợi ý

| | |
|---|---|
| Truy về | FR-OB-18, FR-OB-19, FR-OB-20, FR-OB-21 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Kết nối lịch. Agent giả chờ 2 giây ở lần dò của màn Kết nối agent |
| Dữ liệu | Kịch bản agent giả cho lượt đầu: chữ "Mình xem hôm nay của bạn nhé." |
| Ghi chú | Bước 1: điểm 22. Bước 3, 5: điểm 18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Tiếp tục" | Màn Kết nối agent: tiêu đề "Kết nối với agent của bạn", câu dẫn của FR-OB-18; khung "Đang tìm Claude Code…"; dưới khung "‹ Quay lại", "Tiếp tục". Không có nút "Kết nối" |
| 2 | Chờ lần dò xong | Khung ✓ "Đã tìm thấy Claude Code"; dưới khung "‹ Quay lại", "Xong"; không có "Tiếp tục" |
| 3 | Bấm "Xong" | Vào Hôm nay; thanh bên mở ở tab Agent, cuộc trống có các câu gợi ý "Lập kế hoạch hôm nay cùng mình" và "Dọn Lưu trữ"; không có câu "Lập kế hoạch hôm nay". Ô chat trống |
| 4 | Đọc nhật ký agent giả; mở ☰ › Cuộc trò chuyện | Chỉ có các lệnh dò, không có lần chạy `claude -p` nào. Danh sách cuộc trống |
| 5 | Bấm ‹ về cuộc trống, bấm câu "Lập kế hoạch hôm nay cùng mình" | Tin "Lập kế hoạch hôm nay cùng mình" hiện như người dùng gửi; lượt chạy, có chữ của agent giả. Cuộc vào danh sách |
| 6 | Bấm + ở header tab Agent | Cuộc trống mới có các câu gợi ý của FR-AG-10 ("Lập kế hoạch hôm nay", "Dọn Lưu trữ") |

#### TC-OB-16 · Ba lý do không đạt, "Cách cài" và "Kiểm tra lại"

| | |
|---|---|
| Truy về | FR-OB-19 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; đang ở màn Kết nối lịch. Ba lần chạy, mỗi lần agent giả trả lời lần dò của màn Kết nối agent một kiểu: (a) không tìm thấy lệnh `claude`; (b) đã cài, chưa đăng nhập; (c) đã đăng nhập, phiên bản cũ hơn tối thiểu một bản |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Tiếp tục", chờ lần dò xong | (a) "Chưa cài Claude Code" kèm link "Cách cài"; (b) "Chưa đăng nhập Claude Code", không có link; (c) "Cần cập nhật Claude Code" kèm link "Cách cài". Cả ba: trong khung có "Kiểm tra lại"; dưới khung "‹ Quay lại", "Tiếp tục"; không có "Xong", không có dòng giải thích |
| 2 | Với (a), (c): bấm "Cách cài" | Trình duyệt mặc định mở trang hướng dẫn cài Claude Code; cửa sổ app vẫn ở màn Kết nối agent, khung không đổi |
| 3 | Đổi agent giả sang đạt, bấm "Kiểm tra lại" | Khung "Đang tìm Claude Code…", rồi ✓ "Đã tìm thấy Claude Code" và nút "Xong" |

#### TC-OB-17 · Tiếp tục ở màn Kết nối agent: tab Agent theo lần dò gần nhất

| | |
|---|---|
| Truy về | FR-OB-20, FR-OB-22 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Ba lần chạy: (a) agent giả trả lời mọi lần dò: chưa cài; (b) lần dò lúc mở app: đạt; trước khi vào màn Kết nối agent đổi agent giả sang chưa đăng nhập; (c) lần dò lúc mở app: chưa cài; lần dò ở màn Kết nối agent: chờ 5 giây rồi đạt |
| Ghi chú | Lần chạy (c): điểm 22 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, đi tới màn Kết nối agent. Với (a), (b) chờ lần dò xong; với (c) không chờ | (a) "Chưa cài Claude Code"; (b) "Chưa đăng nhập Claude Code"; (c) "Đang tìm Claude Code…" |
| 2 | Bấm "Tiếp tục" | Vào Hôm nay; hồ sơ đã tạo; thanh bên không mở tab Agent |
| 3 | Xem thanh bên của Hôm nay; với (c) chờ thêm 5 giây rồi mới mở tab Agent | Cả ba có tab Agent. (a) Tab là khối hướng dẫn kết nối "Chưa cài Claude Code". (b) Tab là khối hướng dẫn "Chưa đăng nhập Claude Code": lần dò gần nhất (ở màn Kết nối agent) chưa đạt, dù lần dò lúc mở app đạt (FR-AG-02). (c) Tab là khung trò chuyện khi lần dò xong, không tự mở |

#### TC-OB-18 · Vào lại màn Kết nối agent thì dò lại; dò đạt ở đây thì tab Agent là khung trò chuyện

| | |
|---|---|
| Truy về | FR-OB-18, FR-OB-20 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả trả lời mọi lần dò: chưa cài, tới khi bước 2 đổi |
| Ghi chú | Bước 3: điểm 8 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, đi tới màn Kết nối agent | "Chưa cài Claude Code". Nhật ký agent giả có hai lần dò (mở app, vào màn) |
| 2 | Đổi agent giả sang đạt (không bấm "Kiểm tra lại"). Bấm "‹ Quay lại" | Màn Kết nối lịch; không có lần dò mới |
| 3 | Bấm "Tiếp tục" | Màn Kết nối agent: "Đang tìm Claude Code…", rồi ✓ và "Xong". Nhật ký agent giả có lần dò thứ ba |
| 4 | Bấm "Xong" | Vào Hôm nay; tab Agent đang mở, là khung trò chuyện |

## 7. Tạo hồ sơ

#### TC-OB-19 · Hồ sơ, hai channel và cài đặt chỉ tạo khi bấm Xong hay Tiếp tục

| | |
|---|---|
| Truy về | FR-OB-23, CLD-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Ghi chú | Bước 4: điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, đi qua màn Giới thiệu, Chọn giờ làm việc, Kết nối lịch (không kết nối) tới màn Kết nối agent. Ở mỗi màn đọc DB | Không có hồ sơ, channel hay cài đặt của hồ sơ nào |
| 2 | Bấm "Xong" | Vào Hôm nay |
| 3 | Đọc DB | Đúng một hồ sơ, có UUID. Cài đặt của hồ sơ: timezone `Asia/Ho_Chi_Minh`, lịch làm việc Thứ Hai–Thứ Sáu, giờ làm 08:00–18:00, Cài đặt › Thông báo theo mặc định FR-TB-32 đến 36 |
| 4 | Mở popup Thêm việc, mở dropdown channel | Đúng hai channel theo thứ tự "Công việc" (chấm orange), "Cá nhân" (chấm gray) |
| 5 | Tạo channel mới "Học" ở Cài đặt › Channel | "Học" nhận màu blue (màu đầu tiên chưa dùng, FR-VIEC-74) |

#### TC-OB-20 · Không nhắc khi chưa có hồ sơ, không nhắc bù sau khi tạo

| | |
|---|---|
| Truy về | FR-OB-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng "Đồng hồ: T3 08/12/2026 06:30". Agent giả: chưa cài |
| Ghi chú | Điểm 19 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, ở lại màn Giới thiệu. Đồng hồ tới 10:00 | Không có toast hay thông báo Windows nào (giờ Nhắc đầu ngày mặc định 07:00 đã qua) |
| 2 | Đi hết onboarding, giờ làm 08:00–18:00, giờ lập kế hoạch 07:00, bấm "Tiếp tục" ở màn Kết nối agent | Vào Hôm nay. Không có toast Nhắc đầu ngày |
| 3 | Tạo một việc xếp hôm nay. Đồng hồ tới 17:50 | Toast Nhắc cuối ngày lúc 17:45 |

## 8. Đóng, thoát giữa chừng

#### TC-OB-21 · Đóng cửa sổ giữa chừng rồi mở lại đúng màn

| | |
|---|---|
| Truy về | FR-OB-26 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, chưa có hồ sơ, chưa cài Claude Code |
| Ghi chú | Thủ công vì cần khay, Alt+F4, menu Start và phím tắt toàn cục. Bước 4: điểm 20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, tới màn Chọn giờ làm việc, chọn 09:00–17:00. Bấm × | Cửa sổ ẩn, không có nút trên taskbar; icon khay còn |
| 2 | Bấm trái icon khay | Cửa sổ hiện ở màn Chọn giờ làm việc, "09:00 – 17:00", không có Splash |
| 3 | Bấm "Tiếp tục" hai lần tới màn Kết nối agent, chờ lần dò | "Chưa cài Claude Code" |
| 4 | Nhấn Alt+F4. Mở app từ menu Start | Cửa sổ hiện ở màn Kết nối agent, vẫn "Chưa cài Claude Code", không có "Đang tìm Claude Code…" |
| 5 | Bấm ×. Nhấn Ctrl+Alt+N | Cửa sổ app hiện ở màn Kết nối agent; không có cửa sổ Thêm việc nhanh |
| 6 | Bấm "‹ Quay lại" hai lần | Màn Kết nối lịch, rồi màn Chọn giờ làm việc vẫn "09:00 – 17:00" |

#### TC-OB-22 · Thoát hẳn giữa chừng thì làm lại từ đầu, kết nối Google còn

| | |
|---|---|
| Truy về | FR-OB-17, FR-OB-27 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài lần đầu, chưa có hồ sơ. Tài khoản Google thật dùng để test, chưa từng cấp quyền cho Snow Rise |
| Ghi chú | Thủ công vì cần khay, Credential Manager, Google thật và khởi động lại Windows. Bước 4: điểm 7. Bước 5, 6: điểm 21 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app. Mở Cài đặt › Ứng dụng › Khởi động của Windows | Snow Rise có trong danh sách, đang bật |
| 2 | Tới màn Chọn giờ làm việc, chọn 09:00–17:00. Tới màn Kết nối lịch, kết nối Google đủ scope. Thoát hẳn từ menu khay | Trước khi thoát: ✓ và tên tài khoản. Sau khi thoát: không còn tiến trình Snow Rise. Credential Manager có token của Snow Rise. Trên Google không có lịch "Snow Rise" |
| 3 | Mở app từ menu Start | Splash, rồi màn Giới thiệu, chấm 1 đậm |
| 4 | Bấm "Bắt đầu nào", "Tiếp tục" | Màn Chọn giờ làm việc "08:00 – 18:00", rồi màn Kết nối lịch đã ✓ với tên tài khoản và "Tiếp tục" |
| 5 | Khởi động lại Windows, đăng nhập | App tự chạy, chỉ có icon khay |
| 6 | Bấm trái icon khay | Cửa sổ hiện ở màn Giới thiệu, không có Splash |

#### TC-OB-23 · Cài đè, cài lại khi đã có hồ sơ thì vào thẳng màn mở app

| | |
|---|---|
| Truy về | FR-OB-01, UPD-03, UPD-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản trước đã cài, có hồ sơ với dữ liệu MAU-TUAN. Có installer của bản mới. App đã thoát |
| Ghi chú | Thủ công vì cần installer. TC-XN-16 kiểm phần dữ liệu và migration |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cài bản mới đè lên, để ô "Chạy Snow Rise" được chọn, bấm Xong | Splash, rồi màn mở app (mặc định Hôm nay) với dữ liệu cũ. Không có onboarding |
| 2 | Gỡ app, cài lại, bấm Xong với ô "Chạy Snow Rise" | Splash, rồi màn mở app (mặc định Hôm nay) với dữ liệu cũ. Không có onboarding |

## 9. File ngôn ngữ

#### TC-OB-24 · Script báo lỗi khi hai thư mục ngôn ngữ lệch khoá hay tham chiếu hỏng

| | |
|---|---|
| Truy về | FR-OB-29, FR-OB-28 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Bản sao của `apps/locales/vi/` và `apps/locales/en/` trong repo, cùng bộ khoá. Mỗi bước 5, 6, 7 bắt đầu lại từ bản sao này |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy script kiểm trên hai thư mục | Không báo lỗi |
| 2 | Đổi giá trị một khoá của `en` thành chữ tiếng Việt, chạy lại | Không báo lỗi |
| 3 | Thêm khoá `chi_co_vi` vào `vi/chung.yaml`, chạy lại | Báo lỗi, ghi `chung.chi_co_vi` thiếu ở `en` |
| 4 | Thêm khoá `chi_co_en` vào `en/chung.yaml` (giữ khoá ở bước 3), chạy lại | Báo lỗi, liệt kê cả hai khoá, mỗi khoá kèm thư mục thiếu nó |
| 5 | Thêm khoá `thu: "Vào $t(ten.khong_co)"` vào `chung.yaml` của cả `vi` và `en`, chạy lại | Báo lỗi tham chiếu tới khoá không có, ghi `ten.khong_co` và khoá chứa nó ở cả hai thư mục |
| 6 | Trong nhóm `ten` của `chung.yaml` ở cả hai thư mục, thêm `a: "$t(ten.b)"` và `b: "$t(ten.a)"`, chạy lại | Báo lỗi tham chiếu vòng, ghi hai khoá `a`, `b` của nhóm `ten` trong `chung.yaml` |
| 7 | Thêm khoá `thu: "Vào $t(ten.drift)"` vào `chung.yaml` của cả `vi` và `en`, chạy script build | Có `vi.json`, `en.json` phẳng; không chuỗi nào còn `$t(`; giá trị của `chung.thu` trong `vi.json` là "Vào " nối với chữ của `ten.drift` ("Lưu trữ") |

#### TC-OB-25 · Mọi chữ trên giao diện lấy từ file ngôn ngữ

| | |
|---|---|
| Truy về | FR-OB-28, FR-OB-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản build test dựng với file `vi` mà mọi giá trị có thêm "⟦" ở đầu. Chưa có hồ sơ. Agent giả: đạt. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | Việc "Gọi khách" xếp hôm nay, timebox 09:30–10:00, tạo sau bước 2 |
| Ghi chú | Thủ công vì cần đọc menu khay và thông báo Windows bằng mắt. Chữ do người dùng nhập, chữ agent viết và số do app tính (giờ, ngày) không có "⟦"; chuỗi ghép từ khoá và số thì phần chữ của khoá có "⟦" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, đi qua Splash và bốn màn onboarding | Mọi chữ của app (tiêu đề, câu dẫn, card, nút, trạng thái khung) bắt đầu bằng "⟦". Tip của Splash lấy từ bảng tip nên không có "⟦" |
| 2 | Bấm "Xong" khi dò đạt | Câu gợi ý ở tab Agent bắt đầu bằng "⟦" |
| 3 | Đi qua thanh trái, Hôm nay, Bảng, Lịch, Lưu trữ, Tập trung, mọi mục của Cài đặt; mở popup Thêm việc, Chi tiết việc | Mọi nhãn, nút, tên thứ, chữ trống bắt đầu bằng "⟦"; không có chữ tiếng Anh viết cứng nào |
| 4 | Mở menu khay; nhấn Ctrl+Alt+N | Ba mục khay và chữ của cửa sổ Thêm việc nhanh bắt đầu bằng "⟦" |
| 5 | Thu nhỏ cửa sổ. Đồng hồ tới 09:15 | Thông báo Việc tới giờ: dòng 1 "Gọi khách" (chữ của người dùng); ở dòng 2 phần chữ "· sau 15 phút" có "⟦"; nút Bắt đầu có "⟦" |
| 6 | Mở Cài đặt | Không có ô chọn ngôn ngữ |

#### TC-OB-26 · Windows tiếng Anh, app vẫn tiếng Việt

| | |
|---|---|
| Truy về | FR-OB-30 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, MAU-TUAN. Windows: ngôn ngữ hiển thị English (United States), định dạng vùng English (United States) |
| Ghi chú | Thủ công vì cần đổi ngôn ngữ của Windows |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Splash, tip và mọi chữ của app bằng tiếng Việt |
| 2 | Xem header Hôm nay, cột ngày ở Bảng, trục giờ của Lịch | Tên thứ tiếng Việt, ngày đứng trước tháng (08/12), giờ 24h; không có AM/PM |

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-OB-01 | TC-OB-01, TC-OB-23 |
| FR-OB-02 | TC-OB-05, TC-OB-04 |
| FR-OB-03 | TC-OB-05 |
| FR-OB-04 | TC-OB-06 |
| FR-OB-05 | TC-OB-01, TC-OB-04 |
| FR-OB-06 | TC-OB-01, TC-OB-02 |
| FR-OB-07 | TC-OB-01, TC-OB-03 |
| FR-OB-08 | TC-OB-01, TC-OB-03 |
| FR-OB-09 | TC-OB-07 |
| FR-OB-10 | TC-OB-07, TC-OB-04 |
| FR-OB-11 | TC-OB-08 |
| FR-OB-12 | TC-OB-08, TC-OB-09 |
| FR-OB-13 | TC-OB-10 |
| FR-OB-14 | TC-OB-11, TC-OB-13 |
| FR-OB-15 | TC-OB-11, TC-OB-12, TC-OB-13 |
| FR-OB-16 | TC-OB-11, TC-OB-12 |
| FR-OB-17 | TC-OB-11, TC-OB-22 |
| FR-OB-18 | TC-OB-15, TC-OB-18 |
| FR-OB-19 | TC-OB-15, TC-OB-16 |
| FR-OB-20 | TC-OB-15, TC-OB-17, TC-OB-18 |
| FR-OB-21 | TC-OB-15 |
| FR-OB-22 | TC-OB-17 |
| FR-OB-23 | TC-OB-19, TC-OB-10 |
| FR-OB-24 | TC-OB-11, TC-OB-14 |
| FR-OB-25 | TC-OB-20 |
| FR-OB-26 | TC-OB-21 |
| FR-OB-27 | TC-OB-22 |
| FR-OB-28 | TC-OB-25, TC-OB-24 |
| FR-OB-29 | TC-OB-24 |
| FR-OB-30 | TC-OB-26, TC-OB-25 |
| FR-OB-31 | TC-OB-08, TC-OB-10 |
| FR-TB-38 | TC-OB-10, TC-TB-35 |
| A11Y-01 | TC-OB-09 |
| A11Y-03 | TC-OB-04 |
| CLD-05 | TC-OB-19 |
| UPD-03 | TC-OB-23 |
| UPD-04 | TC-OB-23 |
