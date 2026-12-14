# Test case nhóm Cài đặt

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#79); sửa ghi chú TC-CD-11 theo #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Test case cho [`features/cai-dat.md`](../features/cai-dat.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #74, [ADR-0030](../../adr/0030-tu-cap-nhat-tu-github-releases.md) (cập nhật trong app), [ADR-0031](../../adr/0031-doi-timezone-hom-nay-khong-di-lui.md) (đổi timezone). Nội dung mục Channel, Thông báo, Windows kiểm ở [`viec.md`](viec.md), [`thong-bao.md`](thong-bao.md), [`windows.md`](windows.md); phần kết nối Google của mục Lịch ở [`lich-google.md`](lich-google.md); tab Agent ở [`agent.md`](agent.md). Đổi timezone còn có TC-XN-11 đến 13, cập nhật và gỡ app có TC-XN-16 ([`xuyen-nhom.md`](xuyen-nhom.md)).

Bước nào kiểm một điểm suy ra của `cai-dat.md` mục 7 thì Ghi chú nêu số của điểm đó. Câu chữ trích trong kết quả mong đợi là nhãn làm việc, đã soát theo `design/.rules/UX-WRITING.md` (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

**Mặc định riêng của file này** (khác khuôn mục 6): MAU-TRONG; "Đồng hồ: T3 08/12/2026 09:00"; app đang mở ở Hôm nay. Bản đang chạy là 1.0.2.

**GitHub giả:** test case của mục Cập nhật dùng một GitHub Releases giả chạy trên máy, thay cho GitHub thật trong bản build test (TEST-06, điểm 24). GitHub giả trả danh sách release theo kịch bản ghi ở Tiền điều kiện, giả được mất mạng, trả chậm n giây, file tải hỏng hay sai chữ ký, và ghi lại mọi request nhận được.

---

## 1. Lối vào và khung

#### TC-CD-01 · ⚙ luôn mở mục Chung; mười mục theo thứ tự

| | |
|---|---|
| Truy về | FR-CD-01, FR-CD-02 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem thanh điều hướng trái | Hôm nay, Bảng, Lịch, Tập trung, Lưu trữ; cuối thanh là icon ⚙ không có chữ. Không có mục Thùng rác |
| 2 | Bấm ⚙ | Cài đặt mở trong vùng chính, ở mục Chung. Thanh trái vẫn hiện, ⚙ đang chọn. Không có thanh bên phải, không có trang tổng quan, không có ô tìm kiếm |
| 3 | Xem cột danh sách mục | Mười mục theo thứ tự: Chung, Lịch, Channel, Thông báo, Agent, Windows, Tập trung, Dữ liệu, Thùng rác, Cập nhật; Chung đang được tô |
| 4 | Bấm Cập nhật trong cột | Nội dung bên phải đổi sang mục Cập nhật; Cập nhật được tô |
| 5 | Bấm Hôm nay ở thanh trái, rồi bấm ⚙ | Cài đặt mở ở mục Chung, không phải Cập nhật |

#### TC-CD-02 · Đường vào thẳng mở đúng mục; lùi về màn trước

| | |
|---|---|
| Truy về | FR-CD-03, FR-CD-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Việc A "Viết báo cáo tuần" xếp 08/12, Kế hoạch 1g |
| Ghi chú | Bước 2: điểm 9 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở Hôm nay bấm N, gõ "Mua sữa", mở dropdown channel, bấm "Quản lý channel" | Cài đặt mở ở mục Channel, không có câu hỏi |
| 2 | Bấm mục Thông báo trong cột, rồi nhấn Alt+← | Về Hôm nay; popup Thêm việc mở lại, trống. Không về mục Channel |
| 3 | Esc đóng popup. Mở màn Lịch, kiểu xem Ngày. Mở menu `Hiện lịch` ở header màn Lịch, bấm `Kết nối Google Calendar…` | Cài đặt mở ở mục Lịch, cuộn tới phần kết nối Google |
| 4 | Bấm nút lùi của chuột | Về màn Lịch, kiểu xem Ngày, như lúc rời |
| 5 | Về Hôm nay, bấm ▶ trên A (màn Tập trung mở), nhấn Esc. Thu nhỏ cửa sổ app. Hover ⏸ của widget, bấm ⚙ | Cửa sổ app lên trước, ở Cài đặt › Tập trung; timer của A vẫn chạy |
| 6 | Nhấn Alt+← | Về Hôm nay |

#### TC-CD-03 · Vào bằng ⚙ thì lùi không làm gì; Esc không rời Cài đặt

| | |
|---|---|
| Truy về | FR-CD-05 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Có channel "Học" ngoài hai channel mặc định |
| Ghi chú | Bước 1: điểm 9. Bước 2, 3: điểm 10 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ⚙. Nhấn Alt+←, rồi bấm nút lùi của chuột | Vẫn ở Cài đặt › Chung |
| 2 | Nhấn Esc | Vẫn ở Cài đặt › Chung, không có gì đổi |
| 3 | Sang mục Channel, bấm xoá "Học" (dialog xác nhận hiện), nhấn Esc | Dialog đóng, "Học" còn. Vẫn ở Cài đặt › Channel |
| 4 | Nhấn Ctrl+2 | Sang màn Bảng |

#### TC-CD-04 · Thay đổi tự lưu, không có Lưu hay Huỷ

| | |
|---|---|
| Truy về | FR-CD-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Chung, chọn Mở vào màn là Lịch | Lưu ngay, không có nút Lưu hay Huỷ |
| 2 | Lần lượt mở mười mục | Không mục nào có nút Lưu hay Huỷ |
| 3 | Thoát hẳn app, mở lại, mở Cài đặt › Chung | Mở vào màn là Lịch |

## 2. Mục Chung

#### TC-CD-05 · Giao diện sáng, tối, theo hệ thống

| | |
|---|---|
| Truy về | FR-CD-06, FR-CD-07 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, có hồ sơ, có việc A xếp hôm nay. Windows › Personalization › Colors: chế độ ứng dụng Light |
| Ghi chú | Thủ công vì cần đổi chế độ màu của Windows thật. Bước 3, 5: điểm 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Chung | Ba dòng theo thứ tự: Giao diện (Theo hệ thống), Mở vào màn (Hôm nay), Ẩn việc đã xong ở Hôm nay (tắt) |
| 2 | Đổi chế độ ứng dụng của Windows sang Dark | App đổi sang tối ngay, không cần mở lại |
| 3 | Chọn Giao diện Sáng | App sáng ngay, dù Windows đang Dark |
| 4 | Chọn Tối. Đổi Windows về Light | App vẫn tối |
| 5 | Bấm ▶ trên A, thu nhỏ cửa sổ app. Bấm Ctrl+Alt+N | Widget nổi và cửa sổ Thêm việc nhanh đều tối |

#### TC-CD-06 · Màn mở app áp khi mở bằng tay, không áp khi bấm thông báo

| | |
|---|---|
| Truy về | FR-CD-08 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, có hồ sơ. Giờ của Windows: T3 08/12/2026 06:50. Nhắc đầu ngày 07:00 |
| Ghi chú | Thủ công vì cần menu Start, khay và thông báo Windows thật. Bước 6: điểm 1 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Chung, chọn Mở vào màn là Bảng. Đóng cửa sổ bằng × | Cửa sổ ẩn xuống khay |
| 2 | Bấm icon khay | Cửa sổ hiện ở màn Bảng |
| 3 | Mở màn Lịch. Bấm icon khay | Cửa sổ chỉ lên trước, vẫn ở màn Lịch |
| 4 | Ở màn Lịch, mở Snow Rise từ menu Start (mở lần hai) | Cửa sổ ở màn Bảng |
| 5 | Thoát hẳn từ menu khay. Mở từ menu Start | Splash, rồi màn Bảng |
| 6 | Mở màn Lịch, đóng cửa sổ bằng ×. Tới 07:00, bấm thông báo Nhắc đầu ngày | Cửa sổ hiện ở Hôm nay, không phải Bảng |

#### TC-CD-07 · Ẩn việc đã xong ở Hôm nay

| | |
|---|---|
| Truy về | FR-CD-09 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Xếp 08/12, mỗi việc Kế hoạch 30p, chưa có bản ghi: A "Gửi hợp đồng", B "Gọi khách", C "Đọc tài liệu" Hoàn thành 08/12 08:30. D "Nộp thuế" Hoàn thành T2 07/12 |
| Ghi chú | Bước 2: điểm 4. Thực tế của việc đã xong chưa có bản ghi lấy Kế hoạch (FR-HN-11) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Chung, bật "Ẩn việc đã xong ở Hôm nay". Mở Hôm nay | Danh sách chỉ có A, B; không có nhóm đã xong. Thanh tiến độ đầy 1/3. Tổng `01:30 / 00:30` |
| 2 | Xong A | A rời danh sách ngay, không có toast. Thanh tiến độ đầy 2/3. Tổng `01:30 / 01:00` |
| 3 | Nhấn Ctrl+Z | A chưa xong lại, hiện trong nhóm chưa xong. Thanh tiến độ đầy 1/3 |
| 4 | Bấm ‹ xem 07/12 | D hiện trong nhóm đã xong, mờ |
| 5 | Mở màn Bảng | Cột hôm nay có A, B ở nhóm chưa xong và C ở nhóm đã xong, mờ |
| 6 | Mở màn Lưu trữ, mở tab Hôm nay ở thanh bên | Tab có A, B và C (nhóm đã xong) |
| 7 | Tắt công tắc. Mở Hôm nay | Nhóm đã xong hiện lại với C |

#### TC-CD-08 · Ẩn việc đã xong khi mọi việc đã xong

| | |
|---|---|
| Truy về | FR-CD-09 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. "Ẩn việc đã xong ở Hôm nay" đang bật |
| Dữ liệu | A, B xếp 08/12, Kế hoạch 30p, chưa xong |
| Ghi chú | Điểm 12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xong A, xong B | Vùng danh sách trống, không có câu gợi ý. Thanh tiến độ vẫn hiện, đầy. Tổng `01:00 / 01:00` |
| 2 | Ở tab Tìm kiếm, mở Chi tiết việc của A, chọn ⋯ › Chuyển vào thùng rác; làm như vậy với B | Danh sách không còn việc nào: thanh tiến độ ẩn (FR-HN-10) |

## 3. Mục Lịch

#### TC-CD-09 · Thanh trượt giờ làm: giới hạn, bàn phím, lưu

| | |
|---|---|
| Truy về | FR-CD-10, FR-CD-11, FR-CD-12 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định (giờ làm 09:00–18:00) |
| Ghi chú | Bước 1: điểm 13. Bước 5: điểm 14 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Lịch | Phần giờ làm ở trên: số lớn "09:00 – 18:00", thanh trượt hai đầu, thang đo 00–24. Không có câu hỏi tiêu đề, không có card Thời gian lập kế hoạch mỗi ngày, không có chỗ chọn ngày làm việc hay giờ từng thứ. Phần kết nối Google ở dưới |
| 2 | Kéo đầu trái sang phải, vượt qua đầu phải rồi thả | Đầu trái dừng ở 17:45. Số lớn "17:45 – 18:00". Không có dòng báo lỗi |
| 3 | Kéo đầu phải tới tận cùng bên phải; kéo đầu trái về tận cùng bên trái | "00:00 – 24:00" |
| 4 | Tab tới đầu trái, nhấn ← | Đứng yên ở 00:00 |
| 5 | Nhấn → bốn lần. Sau mỗi lần, đọc cài đặt của hồ sơ | Giờ làm lưu lần lượt 00:15, 00:30, 00:45, 01:00 – 24:00 |
| 6 | Thoát hẳn app, mở lại, mở Cài đặt › Lịch | "01:00 – 24:00" |

#### TC-CD-10 · Đổi giờ làm áp ngay cho hôm nay

| | |
|---|---|
| Truy về | FR-CD-11, FR-CD-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng "Đồng hồ: T3 08/12/2026 10:02". Nhắc theo mặc định: Nhắc đầu ngày 07:00, Nhắc cuối ngày trước 15 phút (17:45) |
| Dữ liệu | Xếp 08/12, chưa có timebox, theo thứ tự: A "Soạn đề xuất" 30p, B "Rà hợp đồng" 1g |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Lịch, kiểu xem Ngày | Tô nhạt 00:00–09:00 và 18:00–24:00. Khối tạm A 10:05–10:35, B 10:35–11:35 |
| 2 | Mở Cài đặt › Lịch, kéo đầu trái tới 13:00 và đầu phải tới 17:00 | Lưu khi thả tay |
| 3 | Mở lại màn Lịch | Tô nhạt 00:00–13:00 và 17:00–24:00. Khối tạm A 13:00–13:30, B 13:30–14:30 |
| 4 | Mở Cài đặt › Thông báo | Nhắc đầu ngày vẫn 07:00 |
| 5 | Đồng hồ tới 16:45 | Toast Nhắc cuối ngày lúc 16:45 |
| 6 | Đồng hồ tới 17:45 | Không có Nhắc cuối ngày thứ hai |

## 4. Mục Channel, Thông báo, Windows, Dữ liệu

#### TC-CD-11 · Bốn mục ráp vào khung

| | |
|---|---|
| Truy về | FR-CD-13 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Ghi chú | Nội dung từng mục kiểm ở TC-VIEC (channel), TC-TB (Cài đặt › Thông báo), TC-WIN (Cài đặt › Windows). Nội dung mục Dữ liệu kiểm ở TC-DL-09 ([`du-lieu.md`](du-lieu.md)) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Channel | Danh sách "Công việc", "Cá nhân", mỗi channel có chấm màu; thêm, đổi tên, đổi màu, kéo, xoá như FR-VIEC-62, 63 |
| 2 | Mở Cài đặt › Thông báo | Sáu dòng như FR-TB-32 |
| 3 | Mở Cài đặt › Windows | Ba dòng như FR-WIN-25 |
| 4 | Mở Cài đặt › Dữ liệu | Mục có trong cột, giữa Tập trung và Thùng rác |

## 5. Mục Agent

#### TC-CD-12 · Mục Agent: dò khi mở mục, ba trạng thái

| | |
|---|---|
| Truy về | FR-CD-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả trả lời lần dò: chưa cài, tới khi bước 4 đổi. Khi đạt, agent giả báo phiên bản 2.1.4 |
| Ghi chú | Bước 5: điểm 5 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Agent | Khối trạng thái "Đang tìm Claude Code…", rồi "Chưa cài Claude Code" kèm link "Cách cài" và nút "Kiểm tra lại". Nhật ký agent giả có thêm một lần dò |
| 2 | Bấm "Cách cài" | Trình duyệt mặc định mở trang hướng dẫn cài Claude Code; app vẫn ở Cài đặt › Agent |
| 3 | Đổi agent giả sang chưa đăng nhập, bấm "Kiểm tra lại" | "Chưa đăng nhập Claude Code", không có "Cách cài" |
| 4 | Đổi agent giả sang đạt, bấm "Kiểm tra lại" | "Đang tìm Claude Code…", rồi ✓ "Đã tìm thấy Claude Code" kèm "2.1.4". Không có nút "Kiểm tra lại" hay nút nào dưới khối |
| 5 | Mở Hôm nay, mở tab Agent | Tab là khung trò chuyện |
| 6 | Đổi agent giả sang phiên bản cũ hơn tối thiểu. Mở lại Cài đặt › Agent | App dò lại: "Cần cập nhật Claude Code" kèm "Cách cài" |

#### TC-CD-13 · Công tắc tắt mọi lịch chạy là một cài đặt với tab Agent

| | |
|---|---|
| Truy về | FR-CD-15 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả đạt. Lịch chạy L "Lập kế hoạch sáng" 09:30, T2–T6, đang bật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Agent | Dưới khối trạng thái có công tắc "Tắt mọi lịch chạy", đang tắt |
| 2 | Bật công tắc. Mở tab Agent › ☰ › Lịch chạy | Công tắc ở đầu mục Lịch chạy đang bật. Công tắc của L giữ giá trị nhưng mờ; lần chạy kế tiếp ghi `--` |
| 3 | Đồng hồ tới 09:31 | Không có lượt nào của L, không có cuộc mới |
| 4 | Tắt công tắc ở đầu mục Lịch chạy. Mở Cài đặt › Agent | Công tắc "Tắt mọi lịch chạy" đang tắt |

## 6. Mục Tập trung

#### TC-CD-14 · Bốn dòng và giá trị mặc định

| | |
|---|---|
| Truy về | FR-CD-16 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt, xem cột mục | Có mục Tập trung, không có mục Widget |
| 2 | Mở Cài đặt › Tập trung | Bốn dòng theo thứ tự: Vào màn Tập trung khi bấm ▶ (bật), Thời lượng nghỉ (5 phút), Hiện việc đang bấm giờ khi rời Snow Rise (bật), Tiếng chuông (bật) |
| 3 | Mở dropdown Thời lượng nghỉ | Năm giá trị: 5, 10, 15, 20, 30 phút |

#### TC-CD-15 · Tắt "Vào màn Tập trung khi bấm ▶" thì chỉ chạy timer

| | |
|---|---|
| Truy về | FR-CD-17 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | A "Viết báo cáo tuần" và B "Gọi khách" xếp 08/12. B có subtask S1 "Chuẩn bị số liệu" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Tập trung, tắt "Vào màn Tập trung khi bấm ▶". Mở Hôm nay, bấm ▶ trên A | Timer chạy cho A; A có ⏸. Vẫn ở Hôm nay |
| 2 | Mở Chi tiết việc của B, bấm Bắt đầu | Timer của A dừng, timer chạy cho B. Popup Chi tiết việc của B vẫn mở |
| 3 | Trong popup, bấm ▶ ở S1 | Timer chạy cho B, gắn S1. Popup vẫn mở |
| 4 | Đóng popup. Chọn A, nhấn F | Timer chạy cho A. Vẫn ở Hôm nay |
| 5 | Nhấn Ctrl+4 | Màn Tập trung mở với A đang chạy |
| 6 | Mở Cài đặt › Tập trung, bật lại công tắc. Mở Hôm nay, bấm ▶ trên B | Màn Tập trung mở với B, timer chạy cho B |

#### TC-CD-16 · Thời lượng nghỉ

| | |
|---|---|
| Truy về | FR-CD-18 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | A "Viết báo cáo tuần" xếp 08/12 |
| Ghi chú | Bước 4: điểm 3 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Tập trung, chọn Thời lượng nghỉ 15 phút. Bấm ▶ trên A (màn Tập trung mở) | Nút nghỉ ở màn Tập trung ghi "Nghỉ" |
| 2 | Đồng hồ tới 09:05. Thu nhỏ cửa sổ, hover ⏸ của widget | Có nút "Nghỉ 15 phút" |
| 3 | Đồng hồ tới 09:10. Bấm "Nghỉ 15 phút" | Bản ghi 09:00–09:10 của A. Widget tiêu đề "Nghỉ 15 phút", đếm ngược từ 15:00 |
| 4 | Đồng hồ tới 09:12. Mở cửa sổ app, đổi Thời lượng nghỉ sang 5 phút. Đồng hồ tới 09:20 | Đang nghỉ, còn 5:00; không có chuông |
| 5 | Đồng hồ tới 09:25 | Chuông kêu; nghỉ kết thúc, A ở trạng thái dừng |
| 6 | Bấm ▶ trên A. Đồng hồ tới 09:31, bấm Nghỉ ở màn Tập trung | Đếm ngược từ 5:00 |

## 7. Mục Thùng rác

#### TC-CD-17 · Mục Thùng rác thay màn Thùng rác cũ

| | |
|---|---|
| Truy về | FR-CD-19 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng "Đồng hồ: T3 08/12/2026 10:00" |
| Dữ liệu | A "Gọi thợ sửa máy lạnh", channel Cá nhân, xếp 08/12, chuyển vào thùng rác 08/12 09:30. B "Viết báo cáo tuần", channel Công việc, ở Drift ngăn Tháng tới, chuyển vào thùng rác T7 05/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Thùng rác | A ở trên, B ở dưới. A: tiêu đề, #Cá nhân, ngày xoá 08/12, "còn 30 ngày", nút Khôi phục. B: ngày xoá 05/12, "còn 27 ngày". Không có xoá vĩnh viễn hay "Dọn sạch" |
| 2 | Bấm A | Popup Chi tiết việc của A ở chế độ chỉ đọc: không trường nào sửa được, không có menu ⋯, có nút Khôi phục |
| 3 | Đóng popup. Bấm Khôi phục ở B | B rời danh sách; B ở Drift, ngăn Tháng tới |
| 4 | Bấm Khôi phục ở A | Mục ở trạng thái trống. A ở danh sách hôm nay |

## 8. Mục Cập nhật

#### TC-CD-18 · Tự kiểm lần đầu mở app trong ngày, chỉ bản ổn định

| | |
|---|---|
| Truy về | FR-CD-20, FR-CD-21, FR-CD-22, UPD-03, PRIV-02 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | App đã thoát. Đồng hồ: T3 08/12/2026 08:00. Lần kiểm gần nhất: T2 07/12/2026, thấy 1.0.2. GitHub giả có các release: 1.0.3 (ổn định), 1.1.0-beta.1 (pre-release), 1.2.0 (draft) |
| Ghi chú | Bước 4, 5: điểm 7, 15. Giao diện vì cần cửa sổ app thật và GitHub giả |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | GitHub giả nhận đúng một request tới Releases của `tannguyenho/snow-rise`. Request không có thân, không có tham số hay header nào mang dữ liệu của người dùng (tiêu đề việc, channel, UUID hồ sơ) |
| 2 | Xem thanh trái, khay, Trung tâm thông báo | Không có chấm trên ⚙, không có toast, không có thông báo Windows |
| 3 | Mở Cài đặt › Cập nhật | "Snow Rise 1.0.2", "Có bản 1.0.3" kèm nút "Cập nhật". Không nhắc 1.1.0-beta.1 hay 1.2.0. Không có công tắc tắt kiểm tra |
| 4 | Đóng cửa sổ xuống khay, mở lại từ khay | Không có request mới |
| 5 | Thoát hẳn. Đồng hồ tới 14:00, mở app, mở Cài đặt › Cập nhật | Không có request mới. Vẫn "Có bản 1.0.3" kèm "Cập nhật" |
| 6 | Thoát hẳn. Đồng hồ tới T4 09/12/2026 08:00, mở app | GitHub giả nhận thêm một request |

#### TC-CD-19 · Kiểm tra bằng tay và các trạng thái

| | |
|---|---|
| Truy về | FR-CD-20, FR-CD-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định; hôm nay đã kiểm. GitHub giả: bản ổn định mới nhất là 1.0.2, trả lời chậm 3 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Cài đặt › Cập nhật, bấm "Kiểm tra" | "Đang kiểm…", nút "Kiểm tra" disable trong 3 giây; rồi "Đã là bản mới nhất", nút "Kiểm tra" dùng được lại |
| 2 | GitHub giả thêm release ổn định 1.0.3. Bấm "Kiểm tra" | "Có bản 1.0.3" kèm nút "Cập nhật" |
| 3 | Bấm "Cập nhật" (GitHub giả trả file chậm, 10 giây) | "Đang tải bản 1.0.3" kèm thanh tiến độ và phần trăm tăng dần; nút "Kiểm tra" disable |

#### TC-CD-20 · Không tới được GitHub

| | |
|---|---|
| Truy về | FR-CD-20, FR-CD-23 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | App đã thoát, chưa từng kiểm cập nhật. GitHub giả: mất mạng. Bản ổn định mới nhất trên GitHub giả khi có mạng: 1.0.3 |
| Ghi chú | Bước 2: điểm 16. Bước 4: điểm A. Bước 5: điểm 7. GitHub giả theo TEST-06 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app, mở Cài đặt › Cập nhật | Không có dòng báo lỗi, không có toast. Mục chỉ có "Snow Rise 1.0.2" và nút "Kiểm tra" |
| 2 | Thoát hẳn, mở lại app (cùng ngày) | App thử kiểm lại: GitHub giả ghi thêm một lần thử |
| 3 | GitHub giả có mạng lại. Bấm "Kiểm tra" | "Có bản 1.0.3" kèm "Cập nhật" |
| 4 | GitHub giả mất mạng. Bấm "Kiểm tra" | "Đang kiểm…", rồi mục hiện lại "Có bản 1.0.3" kèm nút "Cập nhật"; không có dòng báo lỗi |
| 5 | Thoát hẳn, mở lại app (cùng ngày, vẫn mất mạng), mở Cài đặt › Cập nhật | Không có lần thử mới: hôm nay đã có lần kiểm được ở bước 3. Mục hiện theo kết quả đã lưu: "Có bản 1.0.3" kèm "Cập nhật" |

#### TC-CD-21 · Cập nhật: tải, thoát, cài, mở lại

| | |
|---|---|
| Truy về | FR-CD-24, FR-CD-25, FR-CD-27, UPD-03, UPD-04, CLD-12 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản 1.0.2 đã cài bằng cập nhật trong app từ 1.0.1, có dữ liệu MAU-TUAN. Thư mục của app có installer của 1.0.2, 1.0.1 và 1.0.0. Repo release thử có 1.0.3 (ổn định, ký đúng khoá updater, có một migration). Mở vào màn: Bảng. Agent thật đã kết nối |
| Ghi chú | Thủ công, chạy trước mỗi lần phát hành với một release 1.0.3 thật trên repo release thử, vì cần installer, SmartScreen và app tự mở lại trên Windows thật (ADR-0030, mục Prototype kỹ thuật của `cai-dat.md`). Bước 2: điểm 17. Bước 4: điểm 27. Bước 6: điểm 29 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm ▶ trên một việc. Gửi một tin dài cho agent ở tab Agent | Timer chạy; lượt agent đang chạy |
| 2 | Mở Cài đặt › Cập nhật, bấm "Cập nhật". Trong lúc tải, mở Hôm nay, rồi đóng cửa sổ xuống khay | Lượt tải vẫn chạy (mở lại thấy tiến độ tăng); app dùng bình thường |
| 3 | Chờ tải xong | App thoát hẳn, không hỏi: icon khay mất, widget mất. Installer chạy mà không phải bấm gì |
| 4 | Chờ cài xong | App tự mở lại: Splash, rồi màn Bảng. Không chạy onboarding. Cài đặt › Cập nhật ghi "Snow Rise 1.0.3" |
| 5 | Xem việc vừa chạy timer, và cuộc ở tab Agent | Bản ghi kết thúc lúc app thoát (FR-TT-18). Cuộc có dòng lỗi "Lượt bị ngắt vì Snow Rise đã thoát" kèm Thử lại (FR-AG-54) |
| 6 | Xem thư mục dữ liệu và thư mục của app | Dữ liệu còn nguyên, migration đã chạy, có bản sao file DB trước migration. Có installer của 1.0.3 và 1.0.2; installer 1.0.1 và 1.0.0 đã bị xoá. Không có nút quay lại bản trước ở mục Cập nhật |

#### TC-CD-22 · Tải hỏng, chữ ký sai, cài hỏng

| | |
|---|---|
| Truy về | FR-CD-24, FR-CD-26 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện (a, b), Thủ công (c) |
| Tiền điều kiện | Mặc định. Mục Cập nhật đang "Có bản 1.0.3". Ba lần chạy: (a) GitHub giả mất mạng khi đã tải được một nửa; (b) GitHub giả trả file có chữ ký không khớp khoá updater; (c) bản đã cài thật, installer 1.0.3 thử nghiệm được dựng để thất bại giữa chừng |
| Ghi chú | (c): điểm 18 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Cập nhật", chờ | (a), (b): app không thoát, vẫn chạy bản 1.0.2; mục về "Có bản 1.0.3" kèm nút "Cập nhật"; không có dòng báo lỗi, không có toast. (c): app thoát, installer chạy rồi hỏng; bản 1.0.2 được mở lại (Splash, rồi màn mở app); mục vẫn có nút "Cập nhật", không có dòng báo lỗi |
| 2 | Kiểm dữ liệu | Không đổi, không có migration nào chạy |

## 9. Đổi timezone

#### TC-CD-23 · Đổi timezone: không báo, giờ hiện theo timezone mới ngay

| | |
|---|---|
| Truy về | FR-CD-28, FR-CD-29, CLD-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, nhưng "Đồng hồ: T3 08/12/2026 10:00 Hà Nội". Nhắc đầu ngày 07:00 |
| Dữ liệu | A xếp 08/12, timebox 14:00–15:00 Hà Nội. B hạn chót 08/12 17:00 Hà Nội. C hạn chót T4 09/12, không có giờ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone sang `Asia/Tokyo` (lúc đó 12:00 08/12 Tokyo) | Không có toast, thông báo Windows hay dòng báo nào. Hôm nay vẫn 08/12 |
| 2 | Mở màn Lịch, kiểu xem Ngày | Timebox của A 16:00–17:00. Vạch bây giờ ở 12:00. Tô nhạt 00:00–09:00 và 18:00–24:00 (giờ làm giữ 09:00–18:00 theo giờ Tokyo) |
| 3 | Mở Chi tiết việc của B, của C | B hạn 08/12 19:00. C hạn 09/12, không có giờ |
| 4 | Mở lần lượt mười mục của Cài đặt | Không mục nào hiện timezone. Cài đặt › Lịch vẫn "09:00 – 18:00"; Cài đặt › Thông báo, Nhắc đầu ngày vẫn 07:00 |

#### TC-CD-24 · Sang đông qua nửa đêm thì sang ngày ngay; đổi về tây không lùi

| | |
|---|---|
| Truy về | FR-CD-30, CLD-03 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:00 Hà Nội |
| Dữ liệu | A xếp 08/12, chưa xong |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone sang `Asia/Tokyo` (lúc đó 01:00 T4 09/12 Tokyo) | Hôm nay là 09/12 ngay lúc đổi. Quy tắc sang ngày chạy một lần: A là việc dở của 09/12, ngày dự định vẫn 08/12 |
| 2 | Đồng hồ tới 00:00 T5 10/12 Tokyo | Hôm nay là 10/12 |
| 3 | Đồng hồ tới 00:30 10/12 Tokyo. Đổi timezone về `Asia/Ho_Chi_Minh` (lúc đó 22:30 T4 09/12 Hà Nội) | Hôm nay vẫn 10/12, không lùi về 09/12. Không có quy tắc sang ngày nào chạy |
| 4 | Đồng hồ tới 23:59 09/12 Hà Nội | Hôm nay vẫn 10/12 |
| 5 | Đồng hồ tới 00:00 T5 10/12 Hà Nội | Hôm nay vẫn 10/12: ngày lịch Hà Nội (10/12) chưa lớn hơn ngày đang giữ |
| 6 | Đồng hồ tới 00:00 T6 11/12 Hà Nội | Hôm nay là 11/12; quy tắc sang ngày chạy |

#### TC-CD-25 · Ngày dài hơn 24 giờ: nhắc một lần, mọi chỗ dùng ngày đang giữ

| | |
|---|---|
| Truy về | FR-CD-31, CLD-09 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG, timezone `Asia/Tokyo`. Đồng hồ: T4 09/12/2026 08:00 Tokyo; Nhắc đầu ngày của 09/12 đã báo lúc 07:00 Tokyo. Giờ làm 09:00–18:00, Nhắc cuối ngày trước 15 phút |
| Dữ liệu | A, B xếp 09/12, chưa xong |
| Ghi chú | Bước 2, 3: điểm 19, lúc ngày đang giữ (09/12) lớn hơn ngày lịch Los Angeles (08/12). Bước 4 đến 6: điểm 25 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone sang `America/Los_Angeles` (lúc đó 15:00 T3 08/12 Los Angeles) | Hôm nay vẫn 09/12 |
| 2 | Lúc 16:00 08/12 Los Angeles, xong A | A Hoàn thành, ngày dự định 09/12, không phải 08/12 |
| 3 | Lúc 16:10 bấm ▶ trên B, lúc 16:40 bấm ⏸ | Bản ghi 16:10–16:40 của B thuộc ngày làm việc 09/12 |
| 4 | Đồng hồ tới 17:45 08/12 Los Angeles | Báo Nhắc cuối ngày của 09/12, một lần |
| 5 | Đồng hồ tới 07:00 09/12 Los Angeles | Không báo Nhắc đầu ngày: lần của 09/12 đã báo ở Tokyo |
| 6 | Đồng hồ tới 17:45 09/12 Los Angeles | Không có Nhắc cuối ngày thứ hai của 09/12 |
| 7 | Đồng hồ tới 00:00 T5 10/12 Los Angeles | Hôm nay là 10/12 |

## 10. Bàn phím

#### TC-CD-26 · Dùng Cài đặt chỉ bằng bàn phím

| | |
|---|---|
| Truy về | FR-CD-32 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Bản đã cài, có hồ sơ. Không dùng chuột. Narrator tắt, trừ bước 4 |
| Ghi chú | Thủ công vì "thấy rõ ô được chọn" và trình đọc màn hình cần người. Điểm 20 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tab tới ⚙ ở thanh trái, nhấn Enter | Cài đặt mở ở mục Chung; luôn thấy rõ ô đang được chọn |
| 2 | Tab vào cột mục, nhấn ↓ hai lần | Mục Channel được chọn, nội dung đổi theo |
| 3 | Về mục Chung bằng ↑. Tab tới dropdown Giao diện, Space, chọn Tối bằng ↓ và Enter. Tab tới công tắc Ẩn việc đã xong, Space | Giao diện tối; công tắc bật |
| 4 | Bật Narrator, Tab qua các điều khiển của mục Chung và mục Tập trung | Narrator đọc tên và trạng thái của từng công tắc, dropdown, nút |

---

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-CD-01 | TC-CD-01 |
| FR-CD-02 | TC-CD-01 |
| FR-CD-03 | TC-CD-02 |
| FR-CD-04 | TC-CD-04 |
| FR-CD-05 | TC-CD-02, TC-CD-03 |
| FR-CD-06 | TC-CD-05 |
| FR-CD-07 | TC-CD-05 |
| FR-CD-08 | TC-CD-06 |
| FR-CD-09 | TC-CD-07, TC-CD-08 |
| FR-CD-10 | TC-CD-09 |
| FR-CD-11 | TC-CD-09, TC-CD-10 |
| FR-CD-12 | TC-CD-09, TC-CD-10 |
| FR-CD-13 | TC-CD-11 |
| FR-CD-14 | TC-CD-12 |
| FR-CD-15 | TC-CD-13 |
| FR-CD-16 | TC-CD-14 |
| FR-CD-17 | TC-CD-15 |
| FR-CD-18 | TC-CD-16 |
| FR-CD-19 | TC-CD-17 |
| FR-CD-20 | TC-CD-18, TC-CD-19, TC-CD-20 |
| FR-CD-21 | TC-CD-18, TC-CD-19 |
| FR-CD-22 | TC-CD-18 |
| FR-CD-23 | TC-CD-20 |
| FR-CD-24 | TC-CD-21, TC-CD-22 |
| FR-CD-25 | TC-CD-21 |
| FR-CD-26 | TC-CD-22 |
| FR-CD-27 | TC-CD-21 |
| FR-CD-28 | TC-CD-23 |
| FR-CD-29 | TC-CD-23 |
| FR-CD-30 | TC-CD-24 |
| FR-CD-31 | TC-CD-25 |
| FR-CD-32 | TC-CD-26 |
| UPD-03 | TC-CD-18, TC-CD-21 |
| UPD-04 | TC-CD-21 |
| CLD-03 | TC-CD-23, TC-CD-24 |
| CLD-09 | TC-CD-25 |
| CLD-12 | TC-CD-21 |
| PRIV-02 | TC-CD-18 |
