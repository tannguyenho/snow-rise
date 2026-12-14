# Test xuyên nhóm

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, chờ duyệt (#10), sửa theo #15, #46, #16 (#51), #17 (#58), #18 (#62), #20 (#68), #21 (#72), #22 (#76), #74 (#79), #23 (#83); sửa theo #24 (#95); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Các kịch bản ở đây đi qua nhiều nhóm tính năng cùng lúc, để bắt lỗi ở chỗ các nhóm nối vào nhau mà test của từng nhóm không thấy. Viết theo [khuôn test case](khuon.md). Quy tắc nền: vòng đời việc (#7), thời gian và tuần (SRS mục 2.3), ràng buộc sẵn sàng cloud (SRS mục 3).

FR của các nhóm chưa viết, nên "Truy về" mới ghi yêu cầu chung của SRS và "FR: chờ #xx". Bước nào phụ thuộc quyết định còn mở thì kết quả mong đợi ghi "chờ #xx". Ticket nhóm viết xong FR thì cập nhật file này (khuôn mục 8).

Tiêu chí xong thứ hai của PRD (dùng làm app chính 2 tuần) là thử nghiệm dùng thật, không phải test case, nên không có ở đây.

---

## 1. Mở app lần đầu

Từ lúc cài tới lúc có việc đầu tiên, có và không có Claude Code.

#### TC-XN-01 · Cài và mở app lần đầu, chưa có Claude Code

| | |
|---|---|
| Truy về | UPD-01, UPD-02, CLD-05, WIN-02, WIN-04, FR-VIEC-01, FR-VIEC-03, FR-HN-11, FR-HN-12, FR-BL-02, FR-WIN-01, FR-WIN-03, FR-WIN-04, FR-WIN-09, FR-WIN-33, FR-OB-01, FR-OB-08, FR-OB-13, FR-OB-22, FR-OB-23, FR-AG-02, FR-CD-08, FR-CD-10, FR-CD-28 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Máy chưa từng cài Snow Rise, chưa cài Claude Code. Đăng nhập Windows bằng tài khoản thường, không phải admin. Đồng hồ thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy installer | Cài xong mà không hỏi quyền admin. Nếu SmartScreen cảnh báo, chọn vẫn chạy thì cài tiếp được. Bước cuối có ô "Chạy Snow Rise" đang được chọn |
| 2 | Bấm Xong ở installer | App chạy, cửa sổ app phóng to ở Splash, rồi màn Giới thiệu của onboarding. Chưa có hồ sơ nào ([ADR-0029](../../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md)) |
| 3 | Đi hết onboarding: ở màn Chọn giờ làm việc chọn 08:30–17:30; ở màn Kết nối lịch bấm Tiếp tục; ở màn Kết nối agent (báo chưa cài Claude Code) bấm Tiếp tục | Tạo đúng một hồ sơ; vào màn Hôm nay. Thanh bên có tab Agent; mở tab thì thấy khối hướng dẫn kết nối "Chưa cài Claude Code" thay cho khung trò chuyện |
| 4 | Mở Cài đặt | Mở ở mục Chung. Mục Lịch: giờ làm 08:30–17:30, không có chỗ chọn ngày làm việc hay giờ làm từng thứ, không có cài đặt mốc đầu ngày. Không mục nào hiện timezone. Mục Windows: tự khởi động đang bật. Mục Channel: "Công việc" và "Cá nhân" |
| 5 | Tạo một việc cho hôm nay | Việc hiện trong danh sách hôm nay, ngày dự định là hôm nay |
| 6 | Đóng cửa sổ bằng × | Cửa sổ ẩn, không có nút trên taskbar, không có toast hay thông báo nào; icon vẫn ở khay, tiến trình vẫn chạy |
| 7 | Khởi động lại Windows, đăng nhập | App tự chạy ở khay, không tự mở cửa sổ |
| 8 | Mở app từ khay | Mở ở màn mở app (mặc định Hôm nay), việc ở bước 5 vẫn còn. Onboarding không chạy lại |

Ghi chú: Thủ công vì cần installer, khay và khởi động lại Windows. Bước 2 theo FR-WIN-03, FR-OB-01, 08; bước 3 theo FR-OB-22, 23 (hồ sơ chỉ tạo khi xong onboarding, thay "tạo hồ sơ ngay khi app chạy" ghi trước đây); bước 7 theo WIN-04 và FR-WIN-01 (tự chạy thì chỉ có icon khay, #20); bước 8 theo FR-WIN-09, FR-CD-08. Sửa ở #79: bước 3 tab Agent luôn hiện (#74, thay "tab Agent không hiện"); bước 4 timezone không hiện trong Cài đặt (FR-CD-28), một giờ làm cho mọi ngày (FR-CD-10).

#### TC-XN-02 · Mở app lần đầu khi đã có Claude Code

| | |
|---|---|
| Truy về | [ADR-0002](../../adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md), FR-AG-01, FR-AG-02, FR-AG-04, FR-OB-18, FR-OB-19, FR-OB-21 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Như TC-XN-01, nhưng Claude Code đã cài và đăng nhập. Agent thật. Chép lại thư mục cấu hình của Claude Code trước khi chạy để so sánh |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cài và mở app, đi tới màn Kết nối agent của onboarding | App tự dò; màn báo đã tìm thấy Claude Code, có nút Xong. Không có nút kết nối |
| 2 | Bấm Xong | Vào Hôm nay; thanh bên mở ở tab Agent, một cuộc mới có câu gợi ý chưa gửi. Chưa có lượt nào chạy |
| 3 | So sánh thư mục cấu hình Claude Code với bản đã chép | Không có file nào bị thêm hay sửa |

## 2. Trọn một ngày

Một ngày làm việc từ lúc nhờ agent lập kế hoạch buổi sáng, qua làm việc có timer, tới lúc nhờ agent dời việc chưa xong cuối ngày, rồi sang sáng hôm sau.

#### TC-XN-03 · Trọn một ngày với agent

| | |
|---|---|
| Truy về | CLD-10, ADR-0002, FR-AG-26, FR-AG-29, FR-AG-33, FR-DRIFT-33, FR-HN-03, FR-HN-07, FR-HN-11, FR-HN-12, FR-HN-13, FR-HN-14, FR-BL-01, FR-BL-22, FR-BL-24, FR-BL-31, FR-BL-32, FR-TT-01, FR-TT-09, FR-TT-14, FR-TT-27, FR-TT-28, FR-TT-29, FR-WIN-35, FR-TB-04, FR-TB-08, FR-TB-10, FR-TB-18 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm dữ liệu bên dưới. Agent giả, đã kết nối. Đồng hồ: T3 08/12/2026 06:50 |
| Dữ liệu | Việc dở "Viết báo cáo tuần" (ngày dự định T2 07/12, 2 giờ). Ba việc trong Drift: "Đặt lịch khám răng", "Đọc tài liệu Tauri" (Kế hoạch 1 giờ), "Mua quà sinh nhật". Series hằng ngày "Đọc sách 30 phút". Lượt 1 của agent giả: tạo hai việc "Gọi điện cho mẹ", "Tìm hiểu bảo hiểm" vào Drift, không chọn ngăn; dời "Viết báo cáo tuần" và "Đọc tài liệu Tauri" vào 08/12; dời "Đặt lịch khám răng" sang T5 10/12. Lượt 2: dời "Viết báo cáo tuần" sang T4 09/12, đặt timebox 09/12 14:00–16:00; không đụng instance |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở màn Hôm nay | "Viết báo cáo tuần" hiện ké ở đầu nhóm chưa xong của danh sách hôm nay, ngày dự định vẫn 07/12, không có dấu gì riêng. Instance "Đọc sách 30 phút" của 08/12 cũng nằm trong danh sách, là việc của hôm nay chứ không hiện ké. Ba việc trong Drift không hiện |
| 2 | Ở tab Agent nhắn "Lập kế hoạch hôm nay, thêm: gọi điện cho mẹ, tìm hiểu bảo hiểm". Lượt 1 chạy xong | Không có thẻ duyệt. Hai việc mới ở cuối Nháp. "Viết báo cáo tuần" và "Đọc tài liệu Tauri" có ngày dự định 08/12; "Đặt lịch khám răng" có ngày dự định 10/12; "Mua quà sinh nhật" vẫn ở Drift. Không còn việc nào hiện ké. Mỗi thay đổi có dòng nhật ký, tác nhân agent |
| 3 | Xem khối Đã thay đổi | Năm dòng: hai việc mới, ba việc đổi ngày |
| 4 | Kéo "Đọc tài liệu Tauri" vào 09:00 trên tab Lịch | Timebox đã đặt 09:00–10:00, hiện ở màn Lịch và tab Lịch của thanh bên, nền đặc. Dòng việc hiện giờ 09:00–10:00 |
| 5 | Đồng hồ tới 09:00. Bấm ▶ trên "Đọc tài liệu Tauri" | Lúc 07:00 có toast Nhắc đầu ngày, lúc 08:45 có toast Việc tới giờ "Đọc tài liệu Tauri" / "09:00 – 10:00 · sau 15 phút"; không bấm cái nào. Timer chạy từ 09:00. Chỉ có một timer chạy. Màn Tập trung mở trong cửa sổ app với việc đó. Timebox giữ 09:00–10:00 |
| 6 | Đồng hồ tới 09:25. Chuyển sang một app khác | Widget nổi tự hiện: tiêu đề "Đọc tài liệu Tauri", `0:25:00 / 1:00`, ⏸ |
| 7 | Hover ⏸ của widget, bấm Xong | Việc Hoàn thành. Có một bản ghi thời gian 09:00–09:25 thuộc ngày 08/12. Không còn timer nào chạy. Timebox cắt còn 09:00–09:25; Kế hoạch vẫn 1 giờ. Widget vẫn hiện, sang việc chưa xong kế tiếp của danh sách hôm nay, ở trạng thái dừng với ▶ |
| 8 | Đồng hồ tới 18:00. Nhắn agent "Dời việc chưa xong hôm nay". Lượt 2 chạy xong | Lúc 17:45 có toast Nhắc cuối ngày; không bấm. "Viết báo cáo tuần" có ngày dự định 09/12 và một timebox đã đặt 14:00–16:00 ngày 09/12. Instance "Đọc sách 30 phút" vẫn ở ngày 08/12. Khối của lượt 2 có một dòng |
| 9 | Bấm Hoàn tác cả lượt ở khối của lượt 2 | "Viết báo cáo tuần" về 08/12, không còn timebox 09/12 |
| 10 | Nhắn lại, lượt 2 chạy lại | Kết quả như bước 8 |
| 11 | Đồng hồ tới T4 09/12/2026 00:00 | Hôm nay chuyển sang 09/12 mà không cần mở lại app. "Viết báo cáo tuần" nằm trong danh sách hôm nay. Instance 08/12 thành lần bỏ lỡ khi instance 09/12 tới: không hiện trong danh sách hôm nay, không vào Drift |
| 12 | Ở Hôm nay, chọn ngày 08/12 ở header, xem tổng Kế hoạch / Thực tế cuối thanh thêm việc | Kế hoạch là tổng thời lượng dự kiến của các việc đang hiện ở ngày 08/12, kể cả việc đã xong. Thực tế "00:25": "Đọc tài liệu Tauri" 25 phút; instance "Đọc sách 30 phút" của 08/12 chưa xong, chưa có bản ghi: thực tế tính 0. Việc đã xong mà chưa có bản ghi thì lấy thời lượng dự kiến làm thực tế (glossary **Thời gian thực tế**, #14) |

Ghi chú: agent ghi thẳng, không có thẻ duyệt ([ADR-0025](../../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), #18). Bước 11 theo định nghĩa **Instance** (#7). Tổng Kế hoạch / Thực tế của ngày ở bước 12 nằm cuối thanh thêm việc ở Hôm nay (#15).

#### TC-XN-04 · Trọn một ngày không có agent

| | |
|---|---|
| Truy về | ADR-0002, FR-AG-02, FR-HN-07, FR-HN-16, FR-HN-22, FR-BL-01, FR-TT-01, FR-TT-09, FR-TB-08, FR-TB-11, FR-TB-17 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Như TC-XN-03, nhưng không có Claude Code |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Hôm nay | Thanh bên có tab Agent, là khối hướng dẫn kết nối (lần dò chưa đạt, FR-AG-02) |
| 2 | Trong danh sách hôm nay, chọn "Viết báo cáo tuần" (đang hiện ké), bấm T | Việc có ngày dự định 08/12, không còn hiện ké |
| 3 | Mở tab Lưu trữ, kéo "Đọc tài liệu Tauri" vào hôm nay, dời "Đặt lịch khám răng" sang T5 10/12 | Ngày dự định lần lượt 08/12 và 10/12 |
| 4 | Làm bước 4–7 của TC-XN-03 | Kết quả như TC-XN-03 |
| 5 | Đồng hồ tới 17:45. Mở màn Lịch, bấm toast Nhắc cuối ngày | Màn Hôm nay. Không có cuộc nào được tạo |
| 6 | Đồng hồ tới 18:00. Tự dời "Viết báo cáo tuần" sang 09/12, để nguyên instance | Ngày dự định 09/12 |
| 7 | Đồng hồ tới T4 09/12/2026 00:00 | Như bước 11 của TC-XN-03 |

Ghi chú: kiểm rằng app dùng đủ khi không có agent (ADR-0002). Nhắc đầu ngày và Nhắc cuối ngày vẫn có khi không có agent, vì chúng là thông báo của app; bản 1.0 vẫn bỏ nhịp; bấm Nhắc cuối ngày thì về Hôm nay ([ADR-0028](../../adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md), FR-TB-17). Bước 4 có toast Nhắc đầu ngày lúc 07:00 và toast Việc tới giờ lúc 08:45 như bước 5 của TC-XN-03.

#### TC-XN-05 · Trọn một ngày với Claude Code thật

| | |
|---|---|
| Truy về | PERF-07, PRIV-02, ADR-0002, FR-AG-14, FR-AG-26, FR-AG-29, FR-AG-33, FR-AG-36 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Như TC-XN-03, nhưng agent thật. Đồng hồ thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn agent "Lập kế hoạch hôm nay" | Lượt chạy; agent ghi thẳng, không có thẻ duyệt |
| 2 | Trong lúc agent đang chạy, thêm và kéo vài việc ở màn Hôm nay | Giao diện vẫn thao tác được, không đứng. Việc agent đổi cập nhật ngay trên danh sách |
| 3 | Lượt xong, xem khối Đã thay đổi | Mỗi việc agent đổi có đúng một dòng, khớp dữ liệu; nhật ký ghi tác nhân agent |
| 4 | Hover vòng context ở tab Agent | Hiện "Cuộc này đầy <phần trăm>%" và hai thanh quota khung 5 giờ, 7 ngày kèm giờ làm mới |
| 5 | Cuối ngày nhắn "Dời việc chưa xong hôm nay sang mai", rồi bấm Hoàn tác cả lượt | Việc về như trước lượt đó |

Ghi chú: không đánh giá câu chữ của agent.

## 3. Trọn một tuần

Một tuần ISO đi qua việc dở, trôi vào Drift, mục tiêu và một lịch chạy cuối tuần để agent dọn Drift.

#### TC-XN-06 · Trọn một tuần, cuối tuần agent dọn Drift theo lịch chạy

| | |
|---|---|
| Truy về | CLD-09, CLD-10, FR-DRIFT-03, FR-DRIFT-26, FR-DRIFT-27, FR-DRIFT-28, FR-DRIFT-30, FR-DRIFT-31, FR-DRIFT-32, FR-MT-06, FR-MT-11, FR-MT-13, FR-MT-15, FR-HN-12, FR-HN-13, FR-HN-14, FR-AG-49, FR-AG-51, FR-AG-52, FR-TB-12, FR-TB-13 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG, thêm dữ liệu bên dưới. Agent giả, đã kết nối. Lịch chạy L "Tổng kết tuần", CN 19:00, lời nhắn "Tổng kết tuần và dọn Drift giúp tôi", đang bật. Đồng hồ: T2 07/12/2026 08:00 |
| Dữ liệu | Việc A "Chuẩn bị slide" xếp T2 07/12. Việc B "Nộp hồ sơ thuế" xếp T2 07/12, hạn chót T3 08/12 17:00. Series hằng ngày C "Tập thể dục". Mục tiêu M "Ra mắt bản thử", bắt đầu tuần 07/12, có hai việc M1, M2 xếp T3 08/12. Việc D "Học tiếng Nhật" ở ngăn Một ngày nào đó của Drift từ T2 30/11, chưa Keep lần nào. Lượt của L: `get_time_logs` từ 07/12 tới 13/12; `get_drift_review`; `review_drift` Let go D; `update_tasks` chuyển A sang ngăn 1–2 tuần tới |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 08:00 các ngày T3, T4, T5. Không đụng vào A, B, C | Mỗi ngày: A và B hiện ké trong danh sách hôm nay, ngày dự định vẫn 07/12. Từ 17:00 T3, B là quá hạn, có tag "Quá hạn". Mỗi ngày có đúng một instance C trong danh sách hôm nay; instance của ngày trước thành lần bỏ lỡ |
| 2 | Đồng hồ tới T6 11/12/2026 00:00 | A đã trôi vào ngăn Nháp của Drift (đủ 4 ngày T2–T5); nhật ký của A có một dòng "Trôi vào Lưu trữ" lúc 11/12 00:00. Không có thông báo. A không còn trong danh sách hôm nay. B vẫn hiện ké, có tag "Quá hạn". Không instance nào của C vào Drift |
| 3 | Xong M1 | M ở trạng thái Đang thực hiện |
| 4 | Xong M2 | M vẫn ở trạng thái Đang thực hiện: mục tiêu không tự hoàn thành ([ADR-0004](../../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md)) |
| 5 | Mở popup chi tiết M, bấm icon trạng thái | M ở trạng thái Hoàn thành, icon check. M vẫn hiện ở cột mục tiêu của Hôm nay trong ngày làm việc 11/12 |
| 6 | Mở màn Hôm nay, tab Lịch ở thanh bên. Đồng hồ tới CN 13/12/2026 19:00 | Có cuộc mới "Tổng kết tuần · CN 13/12" chạy lượt của L. `get_time_logs` trả bản ghi và tổng của từng ngày 07/12–13/12 (ISO 2026-W50), gồm T7 và CN. `get_drift_review` trả đúng D trong `review`; A chỉ có trong `draft` vì A ở Nháp |
| 7 | Lượt xong | D ở thùng rác, trạng thái Đã xoá. A ở ngăn 1–2 tuần tới. Khối Đã thay đổi có hai dòng D, A. Có toast "Mình xong rồi · 2 thay đổi". Lần chạy gần nhất của L là 13/12 19:00, Xong |
| 8 | Đồng hồ tới T2 14/12/2026 08:00. Khôi phục D từ thùng rác | Lúc CN 13/12 20:00 có toast Nhắc cuối tuần "Nhìn lại tuần 07 – 13/12", riêng với toast của lượt theo lịch L lúc 19:00. D về lại ngăn Một ngày nào đó của Drift, trạng thái trước khi xoá. M không còn ở cột mục tiêu của Hôm nay; ở tab Mục tiêu, tuần 14/12 không có M, bấm ‹ về tuần 07/12 thì thấy card M |

Ghi chú: bước 2 theo định nghĩa **Trôi vào Drift** (#7): hết Thứ Năm chưa xong thì sáng Thứ Sáu đã nằm trong Drift. Bước 6 theo **Keep / Let go** và **Nháp** (#13): việc ở Nháp không bị hỏi Keep / Let go. Tool và dạng kết quả theo [`mcp-local.md`](../mcp-local.md) mục 5.4, 5.5.

#### TC-XN-07 · (bỏ) Weekly Settle ở tuần qua năm mới

Bỏ ở #18 ([ADR-0023](../../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)): không còn bản ghi theo tuần nên không còn khoá theo tuần. Tuần ISO qua năm mới vẫn được kiểm ở TC-DRIFT-38.

## 4. Mở lại sau nhiều ngày không dùng

Mọi dữ liệu tự sinh và quy tắc theo ngày phải đúng khi app không chạy qua nhiều lần sang ngày mới (00:00) (CLD-09).

#### TC-XN-08 · Mở app sau 10 ngày đã thoát hẳn

| | |
|---|---|
| Truy về | CLD-04, CLD-09, CLD-10, PERF-02, FR-VIEC-32, FR-VIEC-52, FR-DRIFT-26, FR-DRIFT-27, FR-DRIFT-28, FR-HN-12, FR-HN-13, FR-HN-14, FR-TB-05 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp (bước 1–6), Giao diện (bước 7) |
| Tiền điều kiện | MAU-TRONG, thêm dữ liệu bên dưới. Đồng hồ: T2 07/12/2026 18:00. Thoát hẳn app từ khay |
| Dữ liệu | Việc A xếp T2 07/12. Việc B xếp T2 07/12, hạn chót T4 09/12 12:00. Series hằng ngày C. Việc E đã xoá lúc T7 14/11/2026 10:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới T5 17/12/2026 09:00. Mở app | Hôm nay là 17/12 |
| 2 | Xem A | A ở ngăn Nháp của Drift. Nhật ký của A có đúng một dòng "Trôi vào Lưu trữ", thời điểm T6 11/12/2026 00:00 (lúc lẽ ra A trôi), không phải 17/12 |
| 3 | Xem B | B hiện ké trong danh sách hôm nay, có tag "Quá hạn", ngày dự định vẫn 07/12, không trôi vào Drift |
| 4 | Xem series C | Hôm nay có đúng một instance C. Mỗi ngày gốc có nhiều nhất một instance. Instance 08–16/12 đã được sinh trước lúc thoát (sinh trước 14 ngày) nên nằm lại ở ngày của chúng như lần bỏ lỡ, không hiện trong danh sách hôm nay. Instance có tới hết 31/12; không ngày nào đã qua được sinh bù |
| 5 | Xem thùng rác | E đã bị xoá hẳn (quá 30 ngày) |
| 6 | Thoát hẳn, mở lại app | Không có gì đổi so với bước 1–5: không dòng nhật ký nào mới, không instance nào mới |
| 7 | Theo dõi thông báo trong 1 phút đầu | Không có lời nhắc nào: Nhắc đầu ngày của 17/12 (07:00) đã qua lúc mở app, và các ngày 08/12–16/12 không được nhắc bù (FR-TB-05) |

Ghi chú: đo thêm thời gian từ lúc mở app tới khi dùng được Hôm nay ở bước 1 với MAU-5NAM; phải đạt PERF-02.

#### TC-XN-09 · Máy ngủ qua nhiều ngày khi app ở khay

| | |
|---|---|
| Truy về | CLD-09, WIN-02, FR-DRIFT-27, FR-WIN-04 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Như TC-XN-08, nhưng app ở khay chứ không thoát. Đồng hồ thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cho máy ngủ (sleep) qua ít nhất hai lần nửa đêm rồi đánh thức | App vẫn ở khay, không cần khởi động lại |
| 2 | Mở app từ khay | Hôm nay là ngày hiện tại. Việc dở, Drift, instance và thùng rác đúng như kết quả TC-XN-08 với số ngày tương ứng |

Ghi chú: Thủ công vì cần trạng thái ngủ thật của Windows.

## 5. Qua nửa đêm khi app đang mở

Ranh giới của ngày làm việc là 00:00 theo timezone của hồ sơ; không còn mốc đầu ngày ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)). Việc làm quá nửa đêm thuộc ngày mới.

#### TC-XN-10 · App mở xuyên qua nửa đêm

| | |
|---|---|
| Truy về | CLD-02, SRS mục 2.3, FR-BL-01, FR-BL-23, FR-BL-31, FR-HN-07, FR-HN-12, FR-HN-14, FR-VIEC-18, FR-TT-01, FR-TT-11, FR-TT-15 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 23:50. Màn Hôm nay đang mở |
| Dữ liệu | Việc X "Sửa lỗi đăng nhập" xếp 08/12, Kế hoạch 30 phút, chưa có timebox. Việc Y "Trả lời email" xếp 08/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 23:55. Bấm ▶ trên X | Timer chạy từ 23:55; màn Tập trung mở với X. X có timebox đã đặt 23:55–00:25, thuộc ngày 08/12 |
| 2 | Đồng hồ tới T4 09/12 00:00 | Hôm nay tự chuyển sang 09/12 mà không cần mở lại app, không có thông báo. X và Y là việc dở, hiện ké ở đầu nhóm chưa xong của danh sách hôm nay, ngày dự định vẫn 08/12. Timer vẫn chạy |
| 3 | Đồng hồ tới 00:10. Tạo việc "Đặt vé tàu" cho hôm nay | Ngày dự định 09/12 |
| 4 | Đồng hồ tới 00:20. Dừng timer (⏸) | Hai bản ghi thời gian của X: 23:55–00:00 thuộc ngày 08/12 và 00:00–00:20 thuộc ngày 09/12. Không có việc mới. Timebox vẫn một khối 23:55–00:25 (⏸ không cắt) |
| 5 | Xong Y | Y Hoàn thành, ngày dự định 09/12, nằm đầu nhóm đã xong của hôm nay |
| 6 | Ở Hôm nay, chọn ngày 08/12 | Danh sách 08/12 có X (chưa xong). Không có Y. Tổng Thực tế của 08/12 có 5 phút của X. Quay lại hôm nay: tổng Thực tế của 09/12 có 20 phút của X (X hiện ké) |

Ghi chú: không còn nhịp hay thẻ duyệt (#18), nên không có câu hỏi "thẻ duyệt sau 00:00 áp cho ngày nào": agent ghi thẳng lúc tool chạy. Bước 1: điểm suy ra 36 của [`bang-va-lich.md`](../features/bang-va-lich.md). Bước 4 theo [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md) (#17, thay "bản ghi thuộc ngày của giờ bắt đầu"): ngưỡng 5 phút xét trên cả lần chạy, nên mảnh 5 phút trước 00:00 vẫn được lưu (điểm 20 của [`tap-trung.md`](../features/tap-trung.md)). Bước 5 theo FR-VIEC-18: xong thì ngày dự định thành ngày lúc bấm xong.

## 6. Đổi timezone

Ngày làm việc đứng yên, thời điểm tuyệt đối đổi giờ hiển thị, giờ lặp trong ngày theo timezone mới (SRS mục 2.3).

#### TC-XN-11 · Bay từ Hà Nội sang Tokyo

| | |
|---|---|
| Truy về | CLD-02, CLD-03, CLD-09, FR-VIEC-10, FR-VIEC-32, FR-VIEC-35, FR-BL-01, FR-BL-23, FR-AG-45, FR-AG-47, FR-TB-07, FR-TB-18, FR-CD-28, FR-CD-29, FR-CD-30 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện. Chạy thêm một lần Thủ công bằng cách đổi timezone của Windows |
| Tiền điều kiện | MAU-TRONG. Agent giả, đã kết nối. Đồng hồ: T3 08/12/2026 10:00 Hà Nội |
| Dữ liệu | Việc A xếp T4 09/12, hạn chót 09/12 17:00 Hà Nội, timebox 09/12 14:00–15:00 Hà Nội. Bản ghi thời gian của việc khác: 08/12 09:00–09:30 Hà Nội. Series hằng ngày S lập lịch cứng lúc 07:00. Lịch chạy L 07:30 mọi thứ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone của Windows sang `Asia/Tokyo` | App nhận timezone mới mà không cần khởi động lại; không có thông báo, toast hay dòng báo nào |
| 2 | Xem Hôm nay | Hôm nay vẫn là 08/12 (lúc đó 12:00 08/12 Tokyo). Ngày 08/12 kết thúc lúc 00:00 Tokyo |
| 3 | Xem A | Ngày dự định vẫn 09/12. Hạn chót hiện 19:00 ngày 09/12. Timebox hiện 16:00–17:00 ngày 09/12 |
| 4 | Xem bản ghi thời gian | Vẫn thuộc ngày 08/12, hiện 11:00–11:30 |
| 5 | Đồng hồ tới T4 09/12 08:00 Tokyo | Hôm nay là 09/12. Instance S ngày 09/12 đã sinh trước khi đổi timezone nên timebox giữ 07:00 Hà Nội, hiện 09:00 Tokyo. Instance S ngày gốc 23/12, sinh sau khi đổi, có timebox 07:00 Tokyo |
| 6 | Đồng hồ tới 08:45 Tokyo | Toast Việc tới giờ của instance S ngày 09/12 lúc 08:45 Tokyo (timebox bắt đầu 09:00 Tokyo). Nhắc đầu ngày đã báo lúc 07:00 Tokyo, trong bước 5 (giờ nhắc tính theo giờ Tokyo) |
| 7 | Mở ☰ › Lịch chạy ở tab Agent | Lần chạy kế tiếp của L là T5 10/12 07:30 giờ Tokyo |
| 8 | Đổi timezone về `Asia/Ho_Chi_Minh` | Mỗi ngày gốc của S vẫn chỉ có một instance |

#### TC-XN-12 · Đổi sang timezone lùi nhiều giờ

| | |
|---|---|
| Truy về | CLD-03, CLD-09, FR-CD-30, FR-CD-31, FR-TB-31 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | MAU-TRONG, timezone `Asia/Tokyo`. Đồng hồ: T4 09/12/2026 05:00 Tokyo (hôm nay là 09/12). Nhắc đầu ngày 07:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi timezone sang `America/Los_Angeles` (lúc đó là 12:00 T3 08/12 tại Los Angeles) | Hôm nay vẫn là 09/12, không quay về 08/12 |
| 2 | Đồng hồ tới 00:00 T4 09/12 giờ Los Angeles | Hôm nay vẫn là 09/12; không có quy tắc sang ngày nào chạy |
| 3 | Đồng hồ tới 07:00 T4 09/12 giờ Los Angeles | Báo Nhắc đầu ngày của 09/12, một lần (lúc đổi timezone, 07:00 Tokyo chưa tới) |
| 4 | Đồng hồ tới 23:59 T4 09/12 giờ Los Angeles | Hôm nay vẫn là 09/12. Không có Nhắc đầu ngày thứ hai trong ngày 09/12 |
| 5 | Đồng hồ tới 00:00 T5 10/12 giờ Los Angeles | Hôm nay là 10/12; quy tắc sang ngày chạy. Ngày 09/12 kéo dài khoảng 41 giờ |

Ghi chú: theo [ADR-0031](../../adr/0031-doi-timezone-hom-nay-khong-di-lui.md) (#74). Sửa ở #79: thay các kết quả còn để ngỏ trước đây.

#### TC-XN-13 · Nửa đêm không tồn tại vì đổi giờ mùa hè

| | |
|---|---|
| Truy về | CLD-02, CLD-03, FR-BL-01, FR-CD-30 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Unit |
| Tiền điều kiện | Timezone `America/Havana` (đổi sang giờ mùa hè lúc 00:00, đồng hồ nhảy lên 01:00). Đồng hồ: T7 13/03/2027 23:30 (00:00–01:00 ngày 14/03 không tồn tại) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 01:00 giờ mùa hè, CN 14/03/2027 | Hôm nay là 14/03/2027, bắt đầu lúc 01:00, thời điểm đầu tiên có thật của ngày; quy tắc sang ngày chạy lúc đó, một lần |
| 2 | Xem timebox của series lập lịch cứng lúc 07:00 | Vẫn lúc 07:00 giờ địa phương |
| 3 | Xem trục giờ của ngày 14/03 ở màn Lịch kiểu xem Ngày | Trục vẫn 00:00–24:00; cách vẽ giờ không tồn tại do design chốt |

Ghi chú: trước #16, test này kiểm mốc đầu ngày 02:00 ở `America/Los_Angeles`. Bỏ mốc đầu ngày (ADR-0017) thì cần một timezone đổi giờ đúng lúc 00:00.

## 7. Ghi nhanh từ ngoài app

Cửa sổ Thêm việc nhanh, khay và agent cùng ghi qua một tiến trình (CLD-07).

#### TC-XN-14 · Ghi nhanh khi cửa sổ đang đóng

| | |
|---|---|
| Truy về | WIN-03, WIN-05, PERF-04, CLD-07, FR-VIEC-07, FR-DRIFT-02, FR-WIN-10, FR-WIN-16, FR-WIN-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. App ở khay, cửa sổ đang đóng |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm phím tắt toàn cục | Cửa sổ Thêm việc nhanh hiện dưới 300 ms, chip Ngày là "Lưu trữ · Nháp" |
| 2 | Nhập "Gửi hợp đồng cho anh Minh", Enter | Cửa sổ đóng. Việc mới nằm trong Drift |
| 3 | Chọn "Thêm việc nhanh" ở menu khay, nhập "Đặt lịch khám răng", Enter | Cửa sổ Thêm việc nhanh mở như bước 1. Việc mới nằm trong Drift |
| 4 | Mở cửa sổ app, mở màn Lưu trữ | Thấy cả hai việc trong ngăn Nháp |
| 5 | Để cửa sổ mở, cho agent tạo một việc qua MCP local | Việc hiện trong Drift mà không cần tải lại |
| 6 | Thoát hẳn app, bấm phím tắt toàn cục | Không có gì xảy ra |

## 8. An toàn dữ liệu

Sao lưu, khôi phục, cập nhật app và tắt đột ngột. Khôi phục được từ sao lưu là tiêu chí xong thứ ba của PRD.

#### TC-XN-15 · Sao lưu, DB hỏng, khôi phục

| | |
|---|---|
| Truy về | SAFE-02, CLD-12, CLD-13, FR-DL-04, FR-DL-07, FR-DL-15, FR-DL-22, FR-DL-23, FR-DL-25 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp (bước 1, 4, 5), Thủ công (bước 2–3) |
| Tiền điều kiện | MAU-TUAN. Thư mục sao lưu mặc định `Documents\Snow Rise\Sao lưu`, trống |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để app chạy, cho đồng hồ chạy qua 10 ngày | Bản đầu được làm lúc mở app, mỗi ngày sau một bản lúc 00:00. Thư mục chỉ giữ 7 bản mới nhất |
| 2 | Thoát app. Ghi đè một đoạn giữa file DB bằng dữ liệu rác. Mở app | App không ghi đè DB hỏng: file DB hỏng được đổi tên và giữ lại. Sau Splash là màn Khôi phục dữ liệu, có ngày giờ của bản sao lưu mới nhất và nút Khôi phục |
| 3 | Bấm Khôi phục | App vào màn mở app. Bản xuất JSON sau khi khôi phục có dữ liệu giống bản sao lưu đó |
| 4 | Xuất JSON, nhập vào một máy khác (hoặc hồ sơ mới) | UUID hồ sơ giống. Dữ liệu giống, gồm cả việc trong thùng rác chưa purge. Không có cài đặt của máy hay token |
| 5 | Nhập một file có phiên bản schema mới hơn app | App từ chối, báo cần cập nhật app. Dữ liệu hiện tại không đổi, không có bản sao lưu mới |

#### TC-XN-16 · Cập nhật app và gỡ app

| | |
|---|---|
| Truy về | UPD-03, UPD-04, CLD-05, CLD-12, PRIV-02, FR-OB-01, FR-CD-21, FR-CD-24, FR-CD-25, FR-CD-27 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Đã cài bản trước, có dữ liệu MAU-TUAN. Repo `tannguyenho/snow-rise` có một release ổn định mới hơn, với ít nhất một migration, ký bằng khoá updater. Có installer của một bản mới hơn nữa để cài tay |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy một timer. Mở Cài đặt › Cập nhật, bấm "Kiểm tra" | "Có bản <số phiên bản mới>" kèm nút "Cập nhật" |
| 2 | Bấm "Cập nhật" | App tải bản mới, mục hiện tiến độ; vẫn thao tác được trong app. Tải xong thì app thoát hẳn không hỏi; timer tự dừng và lưu bản ghi |
| 3 | Chờ | Installer chạy không cần bấm. Cài xong app tự mở lại: Splash, rồi Hôm nay; không chạy onboarding. Mục Cập nhật hiện số phiên bản mới |
| 4 | Kiểm dữ liệu và thư mục của app | Migration đã chạy, dữ liệu còn nguyên. Có một bản sao file DB trước migration. Có installer của bản ngay trước |
| 5 | Cài bản mới hơn nữa bằng installer tải tay, đè lên | Cài được. Dữ liệu còn nguyên |
| 6 | Gỡ app | Thư mục dữ liệu vẫn còn |
| 7 | Cài lại | Dữ liệu hiện lại. Đã có hồ sơ nên không chạy onboarding: Splash xong vào màn mở app |

Ghi chú: sửa ở #79 theo [ADR-0030](../../adr/0030-tu-cap-nhat-tu-github-releases.md) (#74): cập nhật trong app thay "cập nhật bằng tay"; cài đè bằng tay vẫn được (bước 5). Chi tiết từng trạng thái của mục Cập nhật: [`tests/cai-dat.md`](cai-dat.md).

#### TC-XN-17 · Tắt đột ngột khi timer đang chạy

| | |
|---|---|
| Truy về | SAFE-01, SAFE-02, FR-TT-19 |
| Dạng | Lỗi |
| Ưu tiên | P1 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Timer đang chạy cho một việc từ 09:00, việc có timebox đã đặt 09:00–10:00 |
| Ghi chú | Kết quả bước 2 đổi theo ADR-0022 (#17): trước đây timer chạy tiếp qua lần tắt app |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | 09:20, đang sửa tiêu đề một việc khác thì kết thúc tiến trình bằng Task Manager | |
| 2 | Mở lại app | Kiểm tra DB qua, app mở bình thường. Không có timer nào chạy. Việc có một bản ghi bắt đầu 09:00, kết thúc ở mốc "còn chạy" cuối (09:19 hoặc 09:20). Timebox bị cắt, kết thúc 09:20. Không có toast hay câu hỏi. Tiêu đề đang sửa dở có thể mất, mọi thao tác đã xong trước đó còn nguyên |

---

## Bảng truy vết

| Yêu cầu | Test case |
|---|---|
| CLD-02 | TC-XN-10, TC-XN-11, TC-XN-13 |
| CLD-03 | TC-XN-11, TC-XN-12, TC-XN-13 |
| CLD-04 | TC-XN-08 |
| CLD-05 | TC-XN-01, TC-XN-16 |
| CLD-07 | TC-XN-14 |
| CLD-09 | TC-XN-06, TC-XN-08, TC-XN-09, TC-XN-11, TC-XN-12 |
| CLD-10 | TC-XN-03, TC-XN-06, TC-XN-08 |
| CLD-12 | TC-XN-15, TC-XN-16 |
| CLD-13 | TC-XN-15 |
| WIN-02 | TC-XN-01, TC-XN-09 |
| WIN-03 | TC-XN-14 |
| WIN-04 | TC-XN-01 |
| WIN-05 | TC-XN-14 |
| PERF-02 | TC-XN-08 |
| PERF-04 | TC-XN-14 |
| PERF-07 | TC-XN-05 |
| UPD-01, UPD-02 | TC-XN-01 |
| UPD-03, UPD-04 | TC-XN-16 |
| SAFE-01 | TC-XN-17 |
| SAFE-02 | TC-XN-15, TC-XN-17 |
| PRIV-02 | TC-XN-05, TC-XN-16 |
| ADR-0002 | TC-XN-02, TC-XN-03, TC-XN-04, TC-XN-05 |
