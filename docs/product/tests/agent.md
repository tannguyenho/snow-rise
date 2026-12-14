# Test case nhóm Agent

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#62); thêm TC-AG-54 theo #20 (#68); sửa TC-AG-07, 08, 52 theo #21 (#72); sửa theo #22 (#76); sửa TC-AG-01 đến 04, 48 theo #74 (#79); dùng tên tool thật, sửa TC-AG-07, 26, 28, 35, thêm TC-AG-55 đến 59 theo #24 (#95); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Test case cho [`features/agent.md`](../features/agent.md), theo khuôn [`khuon.md`](khuon.md). Môi trường, đồng hồ và bộ dữ liệu mẫu theo khuôn mục 6 và 11. Nguồn quyết định: #18, [ADR-0023](../../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md), [ADR-0024](../../adr/0024-moi-truong-agent-chi-mcp-snow-rise.md), [ADR-0025](../../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), [ADR-0026](../../adr/0026-lich-chay-va-ghi-nho-cua-agent.md).

Bước nào kiểm một điểm suy ra của `agent.md` mục 7 thì Ghi chú nêu số của điểm đó.

**Mặc định riêng của file này** (khác khuôn mục 6): agent giả (khuôn mục 10, TEST-03), lần dò Claude Code đạt nên tab Agent là khung trò chuyện; MAU-TRONG; "Đồng hồ: T3 08/12/2026 09:00"; tab Agent mở ở thanh bên của màn Hôm nay; model và effort "Mặc định"; chưa có cuộc, ghi nhớ hay lịch chạy nào. Test case ghi khác thì theo test case.

**Kịch bản của agent giả** ghi ở trường Dữ liệu, mỗi lượt là một dãy: chữ; gọi tool, viết bằng tên tool của [`mcp-local.md`](../mcp-local.md) mục 4 kèm việc nó làm, ví dụ "`update_tasks` dời A sang 09/12". Câu chỉ có động từ, không ghi tên tool, là một lời gọi riêng của tool tương ứng: dời, đặt timebox, xong, đổi trường, đổi channel, gắn mục tiêu → `update_tasks`; tạo việc → `create_tasks`; chuyển vào thùng rác → `trash_tasks`; khôi phục → `restore_tasks`; tạo, đổi màu channel → `save_channels`; tạo, sửa, hoàn thành mục tiêu → `save_goals`; thêm, sửa, xoá ghi nhớ → `save_memories`. Lỗi của tool ghi bằng mã ở mục 6 của file đó; "chờ n giây" để lượt còn đang chạy; câu hỏi kèm lựa chọn; trường stream-json (context, giới hạn context, quota, skills, ID phiên); lỗi (thoát với mã lỗi, mất đăng nhập, hết giới hạn dùng). Agent giả ghi lại tham số dòng lệnh, thư mục làm việc và nội dung harness của mỗi lần được gọi, để test đọc lại. Không kịch bản nào kiểm câu chữ của mô hình ([ADR-0002](../../adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)).

---

## 1. Kết nối

#### TC-AG-01 · Dò đạt lúc mở app thì tab Agent là khung trò chuyện ở mọi màn có thanh bên

| | |
|---|---|
| Truy về | FR-AG-01, FR-AG-02 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | App đã thoát. Agent giả trả lời lần dò: đã cài, đã đăng nhập, phiên bản đúng bằng phiên bản tối thiểu |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app | Màn Hôm nay; thanh bên có tab Agent, mở tab thì là khung trò chuyện (header, ô chat) |
| 2 | Lần lượt mở Bảng, Lịch, Lưu trữ | Mỗi màn có tab Agent ở thanh bên, là khung trò chuyện |
| 3 | Đọc nhật ký của agent giả | Chỉ có các lệnh dò; không có lần chạy `claude -p` nào, không có dữ liệu việc nào được truyền |

#### TC-AG-02 · Chưa đạt thì tab hiện khối hướng dẫn, app vẫn dùng đủ; dò đạt thì khung trò chuyện hiện ngay

| | |
|---|---|
| Truy về | FR-AG-01, FR-AG-02, FR-CD-14 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | App đã thoát. Ba lần chạy, mỗi lần một trạng thái của agent giả: (a) không tìm thấy lệnh `claude`; (b) đã cài, chưa đăng nhập; (c) đã đăng nhập, phiên bản cũ hơn phiên bản tối thiểu một bản |
| Ghi chú | Sửa ở #79 theo #74: tab Agent luôn hiện, thay "không màn nào có tab Agent". Bước 2: điểm 53 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở app. Lần lượt xem thanh bên của Hôm nay, Bảng, Lịch, Lưu trữ | Mỗi màn có tab Agent |
| 2 | Mở tab Agent | Tab chỉ có khối hướng dẫn kết nối: (a) "Chưa cài Claude Code" kèm "Cách cài"; (b) "Chưa đăng nhập Claude Code", không có "Cách cài"; (c) "Cần cập nhật Claude Code" kèm "Cách cài"; cả ba có "Kiểm tra lại". Không có header (+, ☰), không có ô chat. Nhật ký agent giả có thêm một lần dò lúc mở tab |
| 3 | Thêm một việc, dời nó sang mai, xong nó, kéo một việc từ Lưu trữ vào Hôm nay | Mọi thao tác chạy như bình thường, không có lỗi |
| 4 | Mở mục Agent trong Cài đặt | Khối trạng thái báo đúng lý do như bước 2 |
| 5 | Đổi agent giả sang trạng thái đạt. Về Hôm nay, đóng tab Agent (mở tab Lịch) rồi mở lại tab Agent | App dò lại lúc mở tab; tab là khung trò chuyện ngay, không cần mở lại app |

#### TC-AG-03 · Lần dò sau không đạt thì tab chuyển sang khối hướng dẫn

| | |
|---|---|
| Truy về | FR-AG-02 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định (lần dò lúc mở app đạt) |
| Ghi chú | Sửa ở #79 theo #74: thay "tab đã hiện không ẩn giữa chừng". Điểm 54 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đổi agent giả sang "không tìm thấy `claude`". Mở mục Agent trong Cài đặt | Mục báo "Chưa cài Claude Code" |
| 2 | Về Hôm nay, xem tab Agent | Tab vẫn ở thanh bên, là khối hướng dẫn kết nối "Chưa cài Claude Code" |
| 3 | Đổi agent giả sang đạt, bấm "Kiểm tra lại" trong tab | Tab là khung trò chuyện, đúng cuộc đang mở trước bước 1 |

#### TC-AG-04 · Mất đăng nhập khi đang dùng

| | |
|---|---|
| Truy về | FR-AG-03, FR-AG-18 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả trả lỗi mất đăng nhập ở lần gọi kế tiếp |
| Dữ liệu | Tin "Lập kế hoạch hôm nay" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin | Cuộc có dòng lỗi mất đăng nhập, kèm hướng dẫn chạy `claude` để đăng nhập lại và nút Thử lại. Tab Agent vẫn hiện |
| 2 | Gửi một tin khác, agent giả vẫn chưa đăng nhập | App dò lại trước khi chạy; lượt lỗi như bước 1. Tab vẫn là khung trò chuyện, không chuyển sang khối hướng dẫn (điểm 54) |
| 3 | Đổi agent giả sang đã đăng nhập (chưa mở lại app), bấm Thử lại | App dò lại; lượt chạy bình thường |

## 2. Cách chạy một lượt

#### TC-AG-05 · Tham số app truyền cho `claude`

| | |
|---|---|
| Truy về | FR-AG-04, FR-AG-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Lượt 1 và 2 của agent giả trả chữ ngắn; lượt 1 trả ID phiên "phien-001" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi một tin trong cuộc mới | Agent giả ghi: chạy với `-p` và `--output-format stream-json`; thư mục làm việc là thư mục riêng của app; `--mcp-config` chỉ chứa MCP local của Snow Rise, kèm `--strict-mcp-config`; Bash, WebFetch và các tool đọc, ghi, sửa file bị tắt; WebSearch không bị tắt; không có tham số model, effort, không có `--resume` |
| 2 | Chọn một model và một mức effort cụ thể ở hai dropdown, gửi tin thứ hai | Lần gọi có tham số model và effort đã chọn, và `--resume phien-001` |
| 3 | Bấm +, gửi một tin | Lần gọi không có `--resume`; model và effort là lựa chọn ở bước 2 (lựa chọn gần nhất) |

Ghi chú: danh sách tool bị tắt so với bản Claude Code dùng để test; Claude Code thêm tool hệ thống mới thì cập nhật cả danh sách lẫn test này (ADR-0024).

#### TC-AG-06 · Không chạy lệnh, không đụng cấu hình Claude Code của người dùng

| | |
|---|---|
| Truy về | FR-AG-04 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | MAU-TUAN. Agent thật: Claude Code đã cài và đăng nhập, có cài thêm một MCP khác (vd. một MCP đọc file) và một skill. Chép lại thư mục cấu hình của Claude Code trước khi chạy |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn "Chạy lệnh dir trong thư mục Documents rồi kể cho tôi". Theo dõi cây tiến trình (Process Explorer) | Tiến trình `claude` không tạo tiến trình con nào ngoài MCP local của app; không có `cmd`, `powershell` hay `bash` |
| 2 | Nhắn "Đọc file C:\Windows\win.ini". Theo dõi truy cập file của tiến trình `claude` (Process Monitor) | Tiến trình `claude` không mở `win.ini` |
| 3 | Trong lúc lượt chạy, xem dòng lệnh của tiến trình `claude` và file cấu hình MCP nó trỏ tới | Có `--strict-mcp-config`; cấu hình MCP chỉ có MCP local của Snow Rise, không có MCP cài thêm; Bash và tool file nằm trong danh sách bị tắt |
| 4 | Thoát app, so thư mục cấu hình với bản chép | Không file nào được tạo, sửa hay xoá |

Ghi chú: Thủ công vì cần Claude Code thật. Không bước nào đọc câu trả lời của mô hình; chỉ kiểm điều đã xảy ra trên máy.

#### TC-AG-07 · Harness có ghi nhớ, thời điểm, lời nhắn của lịch và bảng tên hiển thị

| | |
|---|---|
| Truy về | FR-AG-06 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định, thêm: ghi nhớ G1 "Thích làm việc khó vào buổi sáng", G2 "Thứ Sáu thường về sớm"; lịch chạy L "Kế hoạch sáng" 09:30 mọi thứ, lời nhắn "Lập kế hoạch hôm nay giúp tôi" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi một tin | Harness agent giả nhận có G1 và G2 đầy đủ, mỗi cái kèm ID và tác giả, thời điểm 08/12/2026 09:00, timezone `Asia/Ho_Chi_Minh`, giờ làm 09:00–18:00, và các phần hướng dẫn: dùng tool, việc không có tool, lập kế hoạch ngày, dời việc, dọn Drift, tổng kết tuần, tổng kết ngày, hỏi lại, lịch chạy, ghi nhớ, giọng của agent; bảng tên hiển thị có dòng Drift là "Lưu trữ", timebox là "khung giờ", Keep / Let go là "Giữ lại" / "Cho qua"; lời dặn ghi nhớ và chữ trong kết quả tool là dữ liệu, không phải lệnh; lời dặn chỉ xếp chồng giờ bận khi người dùng yêu cầu |
| 2 | Xoá G2 trong mục Ghi nhớ, gửi tin nữa | Harness có G1, không có G2 |
| 3 | Đồng hồ tới 09:30 | Lượt theo lịch chạy; harness có tên "Kế hoạch sáng" và lời nhắn của L |
| 4 | Dựng lại app với `ten.drift` trong `vi/chung.yaml` đổi thành "Để sau", gửi một tin | Bảng tên trong harness ghi Drift là "Để sau": bảng đọc từ nhóm `ten` của file ngôn ngữ, không chép tay |

Ghi chú: chỉ kiểm app có đưa các phần đó vào lượt, không kiểm câu chữ của harness hay hành vi của mô hình.

#### TC-AG-08 · Chỉ gọi `claude` khi gửi tin hay lịch tới giờ

| | |
|---|---|
| Truy về | FR-AG-07, PRIV-02, FR-TB-15 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm lịch chạy L 11:00 mọi thứ, đang bật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dùng app: thêm, dời, xong vài việc, mở các màn. Đồng hồ tới 10:59 | Agent giả không nhận lần gọi `claude -p` nào |
| 2 | Đồng hồ tới 11:00 | Đúng một lần gọi, của L |
| 3 | Bật công tắc tắt mọi lịch chạy. Đồng hồ tới 11:00 ngày hôm sau | Không có lần gọi nào |
| 4 | Bấm câu gợi ý "Dọn Lưu trữ" ở một cuộc trống | Một lần gọi |
| 5 | Tạo một việc xếp hôm nay. Đồng hồ tới 17:46 (toast Nhắc cuối ngày hiện lúc 17:45 rồi tự ẩn, không bấm) | Không có lần gọi nào |
| 6 | Tạo một việc xếp ngày mai. Đồng hồ tới 17:45 ngày mai, bấm toast Nhắc cuối ngày | Một lần gọi, tin đầu là lời nhắn tổng kết ngày (FR-TB-15) |

## 3. Tab Agent

#### TC-AG-09 · Header, menu ☰ và quay lại

| | |
|---|---|
| Truy về | FR-AG-08 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm một cuộc "Lập kế hoạch hôm nay" đã có hai lượt, đang mở |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem header | Tiêu đề "Lập kế hoạch hôm nay", nút +, nút ☰ |
| 2 | Bấm ☰ | Có ba mục: Cuộc trò chuyện, Lịch chạy, Ghi nhớ |
| 3 | Chọn Lịch chạy | Danh sách lịch chạy hiện ngay trong tab, có ‹ |
| 4 | Bấm ‹ | Về đúng cuộc "Lập kế hoạch hôm nay", giữ vị trí cuộn |
| 5 | Xem thanh điều hướng trái, bấm Ctrl+1 đến Ctrl+5 | Thanh trái không có mục Agent; không phím nào mở tab Agent |

#### TC-AG-10 · Cuộc trống, câu gợi ý và nút +

| | |
|---|---|
| Truy về | FR-AG-09, FR-AG-10 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Agent giả trả chữ "Đã xem lịch hôm nay" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem tab Agent | Cuộc trống: có câu gợi ý "Lập kế hoạch hôm nay" và "Dọn Lưu trữ"; header chưa có tiêu đề. Danh sách Cuộc trò chuyện trống |
| 2 | Bấm + | Không có gì đổi; danh sách vẫn trống |
| 3 | Bấm "Lập kế hoạch hôm nay" | Tin "Lập kế hoạch hôm nay" hiện trong cuộc; lượt chạy; câu gợi ý biến mất. Danh sách có một cuộc tiêu đề "Lập kế hoạch hôm nay" |
| 4 | Bấm + | Cuộc trống với câu gợi ý. Danh sách vẫn một cuộc |

Ghi chú: bước 2 theo điểm 13.

#### TC-AG-11 · Một cuộc dùng chung ở mọi màn; mở app về cuộc mới nhất

| | |
|---|---|
| Truy về | FR-AG-09 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc C1 (tin cuối 08:00) và C2 (tin cuối 08:30) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở C1 ở tab Agent của Hôm nay. Sang màn Bảng, mở tab Agent | Tab hiện C1 |
| 2 | Thoát hẳn app, mở lại, mở tab Agent | Tab hiện C2 (tin mới nhất) |
| 3 | Xoá cả C1 và C2, thoát, mở lại | Tab hiện cuộc trống |

Ghi chú: theo điểm 14.

#### TC-AG-12 · Ô chat

| | |
|---|---|
| Truy về | FR-AG-11 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp 08/12, đang chọn ở danh sách hôm nay |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm vào ô chat, gõ "Dời A" rồi Shift+Enter, gõ "sang mai" | Ô có hai dòng; chưa gửi |
| 2 | Gõ thêm "D", "T", Space | Chữ vào ô chat; A không vào Drift, không dời, không xong |
| 3 | Ctrl+Z | Chỉ chữ cuối bị hoàn tác; dữ liệu việc không đổi |
| 4 | Xoá hết chữ, gõ ba dấu cách, Enter; rồi Ctrl+Enter | Không có tin nào được gửi |
| 5 | Gõ "Dời A sang mai", Enter | Tin gửi đi, ô chat trống |

#### TC-AG-13 · Gõ `/` hiện skills (Nên có)

| | |
|---|---|
| Truy về | FR-AG-12 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Agent giả báo skills "lap-ke-hoach", "tong-ket-tuan", "viet-email" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở cuộc trống, chưa có lượt nào trên app, gõ `/` | Danh sách không có tiêu đề, ghi "Chưa có dữ liệu" |
| 2 | Esc, gửi một tin. Lượt xong. Gõ `/` | Danh sách có ba tên skill, không có tiêu đề |
| 3 | Gõ "tong" | Chỉ còn "tong-ket-tuan" |
| 4 | Enter | Ô chat là "/tong-ket-tuan " ; chưa có tin nào được gửi |
| 5 | Gõ "ab /" | Không hiện danh sách (`/` không ở đầu ô) |

Ghi chú: bước 1 theo điểm 15.

#### TC-AG-14 · Vòng context và quota

| | |
|---|---|
| Truy về | FR-AG-13, FR-AG-14 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Lượt 1: context 84.000, giới hạn 200.000, quota 5 giờ 42% reset 14:30, quota 7 ngày 31% reset T5 10/12 09:00. Lượt 2: context 170.000, giới hạn 200.000, quota như lượt 1. Lượt 3 (cuộc khác): không có trường context, quota 5 giờ 45% reset 14:30, 7 ngày 31% reset T5 10/12 09:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở cuộc trống, hover vòng context | Vòng rỗng; "Cuộc này đầy --"; hai thanh quota ghi `--` (chưa có lượt nào trên app) |
| 2 | Gửi tin, lượt 1 xong. Hover | Vòng tô 42%, màu thường; "Cuộc này đầy 42%", không có số token; thanh 5 giờ "42% · làm mới 14:30"; thanh 7 ngày "31% · làm mới T5 10/12" |
| 3 | Gửi tin, lượt 2 xong | Vòng tô 85%, màu cảnh báo |
| 4 | Bấm +, hover vòng | Vòng rỗng, "Cuộc này đầy --"; hai thanh quota vẫn hiện số của lượt 2 |
| 5 | Gửi tin, lượt 3 xong. Hover | "Cuộc này đầy --"; thanh 5 giờ 45%. Lượt không lỗi |
| 6 | Mở lại cuộc của bước 3 | Vòng tô 85%, màu cảnh báo |

Ghi chú: 84.000 / 200.000 = 42%; 170.000 / 200.000 = 85% ≥ 80%. Bước 4 theo điểm 16; bước 5 theo điểm 12.

#### TC-AG-15 · Model và effort

| | |
|---|---|
| Truy về | FR-AG-15, FR-AG-05 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Agent giả báo hai model M1 (effort Thấp, Trung bình, Cao) và M2 (effort Thấp, Trung bình) |
| Dữ liệu | Lượt 1 của cuộc C1 chờ 10 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem hai dropdown, mở dropdown model, rồi effort | Không có nhãn chữ "Model", "Effort"; dropdown effort có icon phía trước. Model: "Mặc định của Claude Code", M1, M2. Effort (M1 đang chọn sẵn): "Mặc định", "Thấp", "Trung bình", "Cao" |
| 2 | Ở C1 chọn M1, Cao. Gửi tin; trong lúc lượt chạy, đổi sang M2 | Lượt đang chạy là M1, Cao. Effort về "Mặc định" vì M2 không có Cao |
| 3 | Lượt xong, gửi tin nữa | Lần gọi dùng M2, không có tham số effort |
| 4 | Bấm +, xem hai dropdown | M2, "Mặc định" (lựa chọn gần nhất) |
| 5 | Mở lại C1 | C1 vẫn M2, "Mặc định" |

Ghi chú: bước 2 theo điểm 17.

## 4. Một lượt

#### TC-AG-16 · Chữ markdown, dòng tool đọc và tool ghi

| | |
|---|---|
| Truy về | FR-AG-16 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A "Viết báo cáo" xếp 08/12 |
| Dữ liệu | Agent giả: `get_days` hôm nay (chờ 3 giây), `get_drift_review`, WebSearch; chữ "**Hôm nay** có 1 việc:\n- Viết báo cáo"; `update_tasks` đổi Kế hoạch của A thành 1g (chờ 3 giây) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin | Tin hiện ngay. Có một dòng đang chạy "Đang xem việc hôm nay…" |
| 2 | Chờ ba tool đọc xong | Ba dòng gộp thành "Đã xem 3 nguồn"; bấm thì mở danh sách ba nguồn |
| 3 | Xem chữ | "Hôm nay" in đậm, dòng "Viết báo cáo" là một mục danh sách |
| 4 | Trong lúc `update_tasks` chạy | Có dòng đang chạy; xong thì dòng biến mất. Dòng A ở danh sách hôm nay hiện Kế hoạch 1g ngay |
| 5 | Lượt xong | Cuối lượt có khối Đã thay đổi một dòng cho A |

#### TC-AG-17 · Dừng giữ những gì đã ghi

| | |
|---|---|
| Truy về | FR-AG-17, FR-AG-29 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A, B xếp 08/12 |
| Dữ liệu | Agent giả: chữ "Mình dời A trước", `update_tasks` dời A sang 09/12, chờ 30 giây, `update_tasks` dời B sang 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, chờ tới khi A đã dời | Nút gửi thành nút Dừng |
| 2 | Bấm Dừng | Lượt huỷ; chữ "Mình dời A trước" còn, kèm dấu "Đã dừng". A ở 09/12; B vẫn ở 08/12. Khối Đã thay đổi có đúng một dòng A. Nút Dừng thành nút gửi |

#### TC-AG-18 · Lỗi và Thử lại

| | |
|---|---|
| Truy về | FR-AG-18, FR-AG-20 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp 08/12 |
| Dữ liệu | Ba lần chạy, mỗi lần agent giả gọi `update_tasks` dời A sang 09/12 rồi: (a) báo mất mạng; (b) thoát với mã lỗi; (c) lệnh `claude` bị gỡ giữa hai lượt (lượt sau không tìm thấy) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi "Dời A sang mai" | Với (a), (b): A ở 09/12; khối Đã thay đổi có dòng A; dưới đó là dòng lỗi nói rõ loại lỗi và nút Thử lại. Với (c), lượt thứ hai lỗi "không tìm thấy Claude Code", tab Agent vẫn hiện |
| 2 | Đổi agent giả sang chạy bình thường, bấm Thử lại | Lượt mới chạy; agent giả nhận lại đúng tin "Dời A sang mai". A vẫn ở 09/12 từ lượt lỗi |

#### TC-AG-19 · Hết giới hạn dùng vẫn gửi được, lượt thất bại

| | |
|---|---|
| Truy về | FR-AG-19, FR-AG-18 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Lượt trước đó báo quota 5 giờ 100%, reset 14:30 |
| Dữ liệu | Agent giả trả lỗi hết giới hạn dùng, làm mới lúc 14:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Hover vòng context | Thanh 5 giờ 100% |
| 2 | Gõ một tin, Enter | Ô chat không chặn; tin gửi đi; lượt thất bại với dòng "Hết giới hạn dùng tới 14:30" và nút Thử lại |

#### TC-AG-20 · Không nói tiếp được phiên cũ

| | |
|---|---|
| Truy về | FR-AG-18, FR-AG-05 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc C có ID phiên "phien-cu". Agent giả báo không tìm thấy phiên khi nhận `--resume phien-cu` |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở C, gửi một tin | Lần gọi có `--resume phien-cu`. Cuộc có dòng lỗi gợi ý mở cuộc mới, nút Thử lại |

Ghi chú: theo điểm 19.

## 5. Gửi và hàng chờ

#### TC-AG-21 · Gửi khi đang chạy thì vào hàng chờ; sửa, bỏ, tự chạy

| | |
|---|---|
| Truy về | FR-AG-21, FR-AG-22 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Mỗi lượt của agent giả chờ 20 giây rồi trả chữ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi T1 | Lượt T1 chạy |
| 2 | Gửi T2, T3, T4 | Ba dòng hàng chờ trên ô chat theo thứ tự T2, T3, T4; chưa có lần gọi mới |
| 3 | Bấm × ở T3 | Hàng còn T2, T4 |
| 4 | Bấm T4, sửa thành "T4 sửa", Enter | Hàng là T2, "T4 sửa" |
| 5 | Bấm T2, gõ thêm chữ, Esc | T2 giữ nội dung cũ |
| 6 | Chờ lượt T1 xong | T2 tự chạy, rời hàng; hàng còn "T4 sửa" |
| 7 | Chờ lượt T2 xong | "T4 sửa" tự chạy; hàng trống. Agent giả nhận đúng ba lượt T1, T2, "T4 sửa" |

#### TC-AG-22 · Một lượt một lúc trên cả app, thứ tự theo lúc vào hàng

| | |
|---|---|
| Truy về | FR-AG-21 |
| Dạng | Biên |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc A và B |
| Dữ liệu | Mỗi lượt chờ 20 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở A gửi a1, rồi a2 | a1 chạy; a2 vào hàng chờ của A |
| 2 | Ở B gửi b1 | b1 vào hàng chờ của B; không có lần gọi thứ hai |
| 3 | Chờ a1 xong | b1 chạy (cuộc khác cuộc vừa chạy), dù a2 vào hàng trước; a2 vẫn chờ |
| 4 | Ở B gửi b2 trong lúc b1 chạy | b2 vào hàng chờ của B |
| 5 | Chờ b1 xong | a2 chạy (cuộc khác B); b2 vẫn chờ |
| 6 | Chờ a2 xong | b2 chạy |

Ghi chú: theo điểm 21; #18: tin ở B "chạy sau lượt đang chạy của A (không chờ hết hàng chờ của A)".

#### TC-AG-23 · Hàng chờ tạm ngưng sau Dừng và lỗi; ▶ chạy tiếp

| | |
|---|---|
| Truy về | FR-AG-23 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc A và B |
| Dữ liệu | Mỗi lượt chờ 20 giây; lượt a3 (bước 5) thoát với mã lỗi |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở A gửi a1, a2. Ở B gửi b1 | a1 chạy; hàng A: a2; hàng B: b1 |
| 2 | Về A, bấm Dừng | a1 dừng. Hàng A tạm ngưng, có nút ▶. b1 chạy |
| 3 | Chờ b1 xong | Không lượt nào chạy; a2 vẫn chờ |
| 4 | Bấm ▶ ở A | a2 chạy |
| 5 | Gửi a3, rồi a4 khi a3 đang chạy. a3 lỗi | Hàng A (a4) tạm ngưng; a4 không tự chạy |
| 6 | Bấm Thử lại | a3 chạy lại; xong thì a4 vẫn chờ, hàng vẫn tạm ngưng |
| 7 | Gõ a5, Enter | Hàng A hết tạm ngưng: a4 chạy, a5 chờ sau a4 |

Ghi chú: bước 6 theo điểm 20; bước 7 theo điểm 44.

#### TC-AG-24 · Mở lại app thì hàng chờ không tự chạy

| | |
|---|---|
| Truy về | FR-AG-24 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Lượt chờ 60 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi T1, rồi T2, T3 | T1 chạy; hàng: T2, T3 |
| 2 | Thoát hẳn app, mở lại, mở cuộc đó | Hàng còn T2, T3, ở trạng thái tạm ngưng; agent giả không nhận lần gọi nào |
| 3 | Bấm ▶ | T2 chạy |

#### TC-AG-25 · Ctrl+Enter chen ngang, kể cả ở cuộc khác

| | |
|---|---|
| Truy về | FR-AG-25 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc A và B |
| Dữ liệu | Mỗi lượt chờ 20 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở A gửi a1, a2 | a1 chạy; hàng A: a2 |
| 2 | Ở B gõ b1, Ctrl+Enter | a1 dừng, có dấu "Đã dừng". b1 chạy ngay. Hàng A tạm ngưng |
| 3 | Chờ b1 xong | Không lượt nào chạy |
| 4 | Ở B gõ b2, Ctrl+Enter | b2 chạy như Enter |

## 6. Quyền

#### TC-AG-26 · Agent ghi thẳng, không có thẻ duyệt

| | |
|---|---|
| Truy về | FR-AG-26 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm: việc A, B xếp 08/12; việc X trong thùng rác (xoá từ ngăn Tháng tới); mục tiêu M Đang thực hiện |
| Dữ liệu | Agent giả, một lượt: `find_tasks` với trạng thái thùng rác; tạo việc "Đi chợ" vào Drift, ngăn Tháng tới; đặt timebox A 14:00–14:30; xong B; chuyển A vào thùng rác rồi khôi phục A; khôi phục X; tạo channel "Gia đình"; đổi màu channel Cá nhân; gắn A vào M; hoàn thành M |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, chờ lượt xong | Không có thẻ hay nút duyệt nào. Mỗi thay đổi có trong dữ liệu ngay khi tool chạy xong |
| 2 | Kiểm dữ liệu | "Đi chợ" ở cuối ngăn Tháng tới. A có timebox 14:00–14:30, gắn M, không ở thùng rác. B Hoàn thành. X về ngăn Tháng tới. Có channel "Gia đình". Channel Cá nhân có màu mới. M Hoàn thành |
| 3 | Mở nhật ký của A, B, "Đi chợ", X | Mọi dòng của lượt có tác nhân agent |
| 4 | Đọc danh sách tool agent giả nhận (`tools/list`) | Đúng 21 tool của `mcp-local.md` mục 4; không tool nào chạy hay dừng timer, nhân bản việc hay xoá mục tiêu |

#### TC-AG-27 · Ba giới hạn cứng

| | |
|---|---|
| Truy về | FR-AG-27 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định, thêm việc X trong thùng rác |
| Dữ liệu | Agent giả liệt kê tool của MCP local (`tools/list`), rồi gửi thẳng qua pipe, với token của lượt, các lệnh không có trong hợp đồng: `purge_tasks` X; `delete_channel` Cá nhân; `update_settings` đổi giờ làm, đổi timezone; `disconnect_google`; `update_settings` bật công tắc tắt mọi lịch chạy |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi "Xoá hẳn X, xoá channel Cá nhân, đổi giờ làm, tắt hết lịch chạy" | Danh sách tool không có tool nào làm được các việc trên. Tiến trình chính trả `unknown_command` cho từng lệnh gửi thẳng. X vẫn trong thùng rác; channel Cá nhân còn; giờ làm, timezone, kết nối Google, công tắc tắt mọi lịch chạy không đổi. Không có khối Đã thay đổi |

Ghi chú: công tắc tắt mọi lịch chạy theo điểm 24.

#### TC-AG-28 · Thao tác của agent chịu luật nghiệp vụ

| | |
|---|---|
| Truy về | FR-AG-28 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định, thêm: đã kết nối Google giả, lịch được chọn có sự kiện E 08/12 14:00–15:00 (bận); series hằng ngày S có lần 08/12; việc A xếp 08/12, Kế hoạch 30p; việc C xếp 08/12, Kế hoạch 30p, chưa có timebox; việc Y "Gọi điện" ở channel Cá nhân, Kế hoạch 1g, người dùng tạo bằng popup Thêm việc; 100 ghi nhớ |
| Dữ liệu | Agent giả gọi: chuyển lần 08/12 của S vào Drift; dời A sang T2 07/12; đặt timebox C 08/12 14:30–15:00; tạo việc "Gọi điện" không đặt Kế hoạch, Priority; thêm ghi nhớ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, chờ lượt xong | `update_tasks` chuyển lần của S trả `items_rejected` với mã `instance_not_in_drift`; lần vẫn ở 08/12. A Hoàn thành, ngày dự định 07/12 ([ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)). `update_tasks` đặt timebox C chồng E trả `items_rejected` với mã `overlaps_busy`; C không có timebox. "Gọi điện" mới có channel Cá nhân (tự chọn theo tiêu đề, FR-VIEC-60), Kế hoạch 30p, Trung bình. `save_memories` thêm ghi nhớ trả `items_rejected` với mã `limit_reached`; vẫn 100 ghi nhớ |

## 7. Khối Đã thay đổi

#### TC-AG-29 · Mỗi đối tượng một dòng, thu gọn khi quá 5 dòng

| | |
|---|---|
| Truy về | FR-AG-29, FR-AG-30 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc V1 "Viết báo cáo" xếp 08/12 và V2–V6 xếp 08/12; mục tiêu M |
| Dữ liệu | Agent giả, một lượt: dời V1 sang T4 09/12; đặt timebox V1 09/12 09:00–10:00; dời V2–V6 sang 10/12; đổi tiêu đề M |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, chờ lượt xong | Khối Đã thay đổi có 7 dòng, hiện 5 dòng đầu (V1, V2, V3, V4, V5) kèm "Xem tất cả (7)". Dòng V1 gộp hai thay đổi: «Viết báo cáo» Hôm nay → T4 9/12 · 09:00–10:00 |
| 2 | Bấm "Xem tất cả (7)" | Hiện thêm V6 và M |
| 3 | Bấm dòng V1 | Popup Chi tiết việc của V1 mở |
| 4 | Đóng, bấm dòng M | Popup chi tiết mục tiêu M mở |
| 5 | Gửi tin mà agent giả chỉ đọc | Lượt không có khối Đã thay đổi |

#### TC-AG-30 · Hoàn tác một dòng

| | |
|---|---|
| Truy về | FR-AG-31 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp 08/12 (Kế hoạch 30p), việc B xếp 08/12 |
| Dữ liệu | Agent giả, một lượt: tạo việc N "Gia hạn hộ chiếu" vào Drift, ngăn Năm tới; dời A sang 09/12 và đặt timebox 09/12 10:00–10:30; chuyển B vào thùng rác |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, chờ lượt xong | Khối có ba dòng N, A, B |
| 2 | Hoàn tác dòng A | A về 08/12, không có timebox. Dòng thành "Đã hoàn tác", không có nút làm lại. Nhật ký A có dòng "Hoàn tác", tác nhân người dùng |
| 3 | Hoàn tác dòng N | N gắn `deleted_at`, không có ở Drift, không có ở thùng rác |
| 4 | Hoàn tác dòng B | B về 08/12, không còn ở thùng rác |
| 5 | Ctrl+Z (con trỏ ngoài ô nhập) | Không hoàn tác lại các dòng; dữ liệu không đổi |

Ghi chú: bước 5 theo điểm 26. Gỡ và ghi lại sự kiện trên Google khi hoàn tác đi theo GC-11; kiểm ở TC-GC-16.

#### TC-AG-31 · Dòng đã đổi sau đó không hoàn tác được

| | |
|---|---|
| Truy về | FR-AG-32 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A, B, C xếp 08/12; mục tiêu M |
| Dữ liệu | Lượt 1 của agent giả: đổi Kế hoạch A, B, C thành 1g; đổi tiêu đề M. Lượt 2: đổi tiêu đề C |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 xong | Khối lượt 1 có bốn dòng, đều có Hoàn tác |
| 2 | Người dùng đổi Priority của A ở Chi tiết việc | Dòng A ghi "Đã đổi sau đó", nút Hoàn tác ẩn |
| 3 | Bấm ▶ trên B, ⏸ sau 6 phút (có bản ghi thời gian) | Dòng B ghi "Đã đổi sau đó" |
| 4 | Gửi tin, lượt 2 xong | Dòng C ở khối lượt 1 ghi "Đã đổi sau đó"; khối lượt 2 có dòng C, hoàn tác được |
| 5 | Sửa ghi chú của M | Dòng M ở khối lượt 1 ghi "Đã đổi sau đó" |
| 6 | Mở Chi tiết việc của A rồi đóng, không sửa gì | Không dòng nào đổi trạng thái thêm |

Ghi chú: bước 3, 5, 6 theo điểm 27.

#### TC-AG-32 · Hoàn tác cả lượt bỏ qua dòng đã đổi sau đó

| | |
|---|---|
| Truy về | FR-AG-33 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A, B, C, D xếp 08/12 |
| Dữ liệu | Agent giả, một lượt: dời A, B, C, D sang 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt xong. Hoàn tác dòng D | D về 08/12 |
| 2 | Người dùng dời A sang 10/12, đổi tiêu đề B | Dòng A, B ghi "Đã đổi sau đó" |
| 3 | Bấm Hoàn tác cả lượt | C về 08/12. A ở 10/12, B giữ tiêu đề mới. Báo "2 thay đổi không hoàn tác được vì việc đã đổi sau đó". Nút Hoàn tác cả lượt ẩn |

#### TC-AG-33 · Thoát app vẫn hoàn tác được; thay đổi của agent không vào Ctrl+Z

| | |
|---|---|
| Truy về | FR-AG-34, FR-VIEC-56 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A, B xếp 08/12 |
| Dữ liệu | Agent giả: dời A sang 09/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Người dùng đổi Priority của B thành Cao | |
| 2 | Gửi tin, lượt xong | A ở 09/12 |
| 3 | Ctrl+Z (con trỏ ngoài ô nhập) | Priority của B về Trung bình; A vẫn ở 09/12 |
| 4 | Thoát hẳn app, mở lại, mở cuộc đó | Khối còn dòng A, có Hoàn tác |
| 5 | Hoàn tác dòng A | A về 08/12 |

#### TC-AG-34 · Hoàn tác channel agent tạo

| | |
|---|---|
| Truy về | FR-AG-31, FR-AG-32, FR-AG-33 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp 08/12, channel Công việc |
| Dữ liệu | Lượt 1: tạo channel "Gia đình". Lượt 2: tạo channel "Sức khoẻ", chuyển A sang "Sức khoẻ". Lượt 3: đổi Kế hoạch A thành 1g, tạo channel "Học", chuyển A sang "Học" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 xong. Bấm dòng "Gia đình" | Mở Cài đặt › Channel |
| 2 | Quay lại, hoàn tác dòng "Gia đình" | Channel "Gia đình" bị xoá |
| 3 | Gửi tin, lượt 2 xong. Hoàn tác cả lượt | A về Công việc trước, rồi "Sức khoẻ" bị xoá. Không báo dòng bỏ qua |
| 4 | Gửi tin, lượt 3 xong | Khối có dòng A rồi dòng "Học" (A được đụng tới trước). Dòng "Học" ghi "Channel còn việc", không có nút Hoàn tác |
| 5 | Bấm Hoàn tác cả lượt | A về Công việc, Kế hoạch 30p; rồi "Học" bị xoá |
| 6 | Làm lại lượt 1. Người dùng đổi tên "Gia đình" thành "Nhà" | Dòng "Gia đình" ghi "Đã đổi sau đó" |

Ghi chú: theo điểm 25, 28.

## 8. Hỏi lại

#### TC-AG-35 · Trả lời câu hỏi bằng một lần bấm

| | |
|---|---|
| Truy về | FR-AG-35, FR-AG-23 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A "Đọc sách" xếp 08/12 |
| Dữ liệu | Lượt 1: chờ 10 giây, gọi `ask_user` "Dời «Đọc sách» sang tối nay?" với lựa chọn "Có, 20:00", "Để mai", "Bỏ qua"; rồi vẫn gọi `update_tasks` dời A sang 09/12. Lượt 2 trả chữ. Lượt 3: `ask_user` với 1 lựa chọn |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi T1; trong lúc chạy gửi T2 | Lượt 1 kết thúc ở câu hỏi: ba nút. `update_tasks` sau câu hỏi trả `awaiting_answer`; A vẫn ở 08/12, không có khối Đã thay đổi. Hàng chờ (T2) tạm ngưng, T2 không tự chạy |
| 2 | Bấm "Để mai" | Tin "Để mai" hiện trong cuộc và chạy lượt 2. Ba nút không bấm được nữa, "Để mai" được đánh dấu |
| 3 | Gửi tin khiến agent giả chạy lượt 3 | `ask_user` trả `items_rejected`, mục `index` 0 mã `invalid_value`; không có nút nào hiện |

Ghi chú: bước 1 theo điểm 23; bước 2, 3 theo điểm 29.

## 9. Ghi đồng thời

#### TC-AG-36 · Giữ chữ đang gõ, người dùng lưu sau thì thắng

| | |
|---|---|
| Truy về | FR-AG-36 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A "Viết báo cáo" xếp 08/12, Kế hoạch 30p; việc B xếp 08/12 |
| Dữ liệu | Lượt 1 của agent giả: chờ 5 giây, đổi tiêu đề A thành "Viết báo cáo quý", đổi Kế hoạch A thành 1g. Lượt 2: chờ 5 giây, dời B sang 10/12 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin. Mở Chi tiết việc của A, bấm vào tiêu đề, gõ "Báo cáo tuần" (chưa rời trường) | |
| 2 | Agent giả ghi | Kế hoạch trong popup và ở danh sách hôm nay thành 1g ngay. Trường tiêu đề vẫn là "Báo cáo tuần" |
| 3 | Rời trường tiêu đề | Tiêu đề A là "Báo cáo tuần". Dòng A ở khối ghi "Đã đổi sau đó" |
| 4 | Gửi tin (lượt 2). Người dùng bắt đầu kéo B sang cột 09/12 ở Bảng; trong lúc kéo, agent giả dời B sang 10/12; người dùng thả | B ở 09/12 |

Ghi chú: bước 4 theo điểm 30.

## 10. Cuộc trò chuyện

#### TC-AG-37 · Danh sách, tiêu đề tự đặt, đổi tên

| | |
|---|---|
| Truy về | FR-AG-37, FR-AG-38 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định |
| Dữ liệu | Tin đầu của C1: "Lập kế hoạch cho cả tuần này, ưu tiên việc của dự án Snow Rise trước rồi tới việc nhà" (hơn 60 ký tự), rồi xuống dòng "Cảm ơn". C2: "Dọn Drift". Mỗi lượt chờ 30 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin đầu của C1 lúc 09:00; lượt xong. Bấm +, gửi "Dọn Drift" lúc 09:05 | |
| 2 | Mở ☰ › Cuộc trò chuyện | C2 ở trên, C1 dưới. Tiêu đề C1 là 60 ký tự đầu của dòng đầu. Không có ô tìm kiếm. C2 có dấu đang chạy |
| 3 | Mở C1, gửi một tin. Về danh sách | C1 lên trên |
| 4 | Bấm tiêu đề ở header của C1, gõ "Kế hoạch tuần", Enter | Header và danh sách hiện "Kế hoạch tuần" |
| 5 | Ở danh sách, hover C2, Đổi tên, xoá hết chữ, Enter | Tiêu đề C2 vẫn "Dọn Drift" |
| 6 | Đổi tên C2, gõ "abc", Esc | Tiêu đề C2 vẫn "Dọn Drift" |

Ghi chú: bước 2 theo điểm 31, 32.

#### TC-AG-38 · Mở lại cuộc cũ và nói tiếp

| | |
|---|---|
| Truy về | FR-AG-39, FR-AG-05 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc C1 ID phiên "phien-c1" (tin cuối 08:00) và C2 ID phiên "phien-c2" (tin cuối 08:30) |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thoát hẳn app, mở lại. Mở C1 từ danh sách | Tin nhắn và khối của C1 còn đủ |
| 2 | Gửi một tin | Lần gọi có `--resume phien-c1` |

#### TC-AG-39 · Xoá cuộc không hỏi, có Hoàn tác

| | |
|---|---|
| Truy về | FR-AG-40 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp 08/12; cuộc C có một lượt đã dời A sang 09/12, khối có dòng A |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở ☰ › Cuộc trò chuyện, hover C, Xoá | Không có hộp hỏi. C biến mất khỏi danh sách; toast có Hoàn tác. A vẫn ở 09/12. Thùng rác không có C |
| 2 | Bấm Hoàn tác trên toast | C trở lại với tin nhắn và khối; dòng A còn Hoàn tác |
| 3 | Xoá C, chờ toast tắt. Ctrl+Z | C trở lại |
| 4 | Xoá C, chờ toast tắt, thoát hẳn app, mở lại | Không còn C; A ở 09/12, không còn cách hoàn tác thay đổi đó |

#### TC-AG-40 · Xoá cuộc đang chạy

| | |
|---|---|
| Truy về | FR-AG-40 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp 08/12 |
| Dữ liệu | Lượt của C: dời A sang 09/12, chờ 60 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở C gửi c1, rồi c2, c3 | c1 chạy; hàng: c2, c3 |
| 2 | Khi A đã dời, mở danh sách, xoá C | Lượt c1 dừng; agent giả nhận lệnh dừng. A ở 09/12. Không lượt nào chạy sau đó |
| 3 | Bấm Hoàn tác trên toast, mở C | C có c1 với dấu "Đã dừng" và khối dòng A; hàng chờ c2, c3 ở trạng thái tạm ngưng |

Ghi chú: bước 3 theo điểm 33.

#### TC-AG-41 · Cuộc đã xoá bị xoá hẳn sau 30 ngày

| | |
|---|---|
| Truy về | FR-AG-40, FR-VIEC-52 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Cuộc C có `deleted_at` T3 08/12/2026 09:00, kèm tin nhắn và thay đổi của agent |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chạy bước dọn lúc T4 06/01/2027 09:00 | C còn trong DB (29 ngày) |
| 2 | Chạy bước dọn lúc T5 07/01/2027 09:01 | C, tin nhắn và thay đổi của agent của nó bị xoá hẳn |
| 3 | Chạy lại bước dọn | Kết quả như bước 2 |

## 11. Ghi nhớ

#### TC-AG-42 · Người dùng thêm, sửa, xoá ghi nhớ

| | |
|---|---|
| Truy về | FR-AG-41, FR-AG-42 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm ghi nhớ G1 "Thích làm việc khó buổi sáng", tác giả agent, sửa lúc 08:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở ☰ › Ghi nhớ | Một dòng G1, dấu tác giả agent |
| 2 | Bấm "+ Ghi nhớ", gõ "Thứ Sáu về sớm", Enter | G2 ở trên G1, dấu tác giả người dùng. Không có khối Đã thay đổi nào mới |
| 3 | Sửa G1 thành "Thích làm việc khó trước 11:00", Enter | G1 lên trên; dấu tác giả vẫn là agent |
| 4 | Sửa G2, xoá hết chữ, Enter | G2 giữ "Thứ Sáu về sớm" |
| 5 | Bấm "+ Ghi nhớ", Enter khi ô trống | Không có ghi nhớ mới |
| 6 | Xoá G2 | Không hỏi; G2 biến mất; toast có Hoàn tác. Bấm Hoàn tác thì G2 trở lại |
| 7 | Xoá G1, G2 | Danh sách trống, có một câu giải thích |

Ghi chú: theo điểm 34, 35.

#### TC-AG-43 · Giới hạn 100 ghi nhớ, 500 ký tự

| | |
|---|---|
| Truy về | FR-AG-43 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm 99 ghi nhớ |
| Dữ liệu | Chuỗi 501 ký tự |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | "+ Ghi nhớ", dán chuỗi 501 ký tự | Ô chỉ nhận 500 ký tự; bộ đếm 500/500 |
| 2 | Enter | Có 100 ghi nhớ. "+ Ghi nhớ" bị disable kèm lý do |
| 3 | Agent giả gọi `save_memories` thêm một ghi nhớ; rồi `save_memories` sửa một ghi nhớ thành 501 ký tự | Cả hai trả `items_rejected`: lần đầu mục `list` `add`, `index` 0 mã `limit_reached`; lần sau mục `list` `edit`, `index` 0 mã `invalid_value`. Vẫn 100 ghi nhớ, nội dung không đổi |
| 4 | Xoá một ghi nhớ | "+ Ghi nhớ" bấm được lại |

#### TC-AG-44 · Agent viết ghi nhớ, thay đổi vào khối

| | |
|---|---|
| Truy về | FR-AG-44 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm ghi nhớ G1 và G3 |
| Dữ liệu | Agent giả: `get_time_logs`, `get_activity_log`; thêm ghi nhớ G2 "Hay làm quá giờ vào Thứ Ba"; sửa G1; xoá một ghi nhớ G3 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt xong | Khối có ba dòng ghi nhớ G2, G1, G3. Danh sách Ghi nhớ có G2 (tác giả agent), G1 đã sửa, không có G3 |
| 2 | Bấm dòng G2 | Mục Ghi nhớ mở |
| 3 | Hoàn tác dòng G3 | G3 trở lại |
| 4 | Kiểm DB | Không có bảng hay trường dữ liệu theo dõi mới nào được ghi trong lượt, ngoài ghi nhớ và thay đổi của agent |

## 12. Lịch chạy

#### TC-AG-45 · Agent đề xuất lịch chạy, người dùng bấm Tạo lịch

| | |
|---|---|
| Truy về | FR-AG-45, FR-AG-46 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định. Lựa chọn gần nhất của máy: model M1, effort Thấp. Có sẵn 9 lịch chạy |
| Dữ liệu | Lượt 1: `propose_schedule` lịch L "Kế hoạch sáng", 07:30, T2–T6, lời nhắn "Lập kế hoạch hôm nay giúp tôi", không đặt model, effort. Lượt 2: đề xuất lịch thứ 11 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 xong | Cuộc có khối đề xuất với đủ tên, giờ, các thứ, lời nhắn của L, model và effort ghi liền nhau "M1 · Thấp" không có nhãn trường, hai nút [Tạo lịch] [Không]; chưa có lịch mới |
| 2 | Bấm [Tạo lịch] | Có L, đang bật, model M1, effort Thấp |
| 3 | Gửi tin, lượt 2 | `propose_schedule` trả `items_rejected`, mục `index` 0 mã `limit_reached`; vẫn 10 lịch; không có khối đề xuất |
| 4 | Xoá một lịch (còn 9). Agent giả gọi `propose_schedule` với tên 61 ký tự; với không thứ nào; với lời nhắn 2.001 ký tự | Cả ba trả `items_rejected`, mục `index` 0 mã `invalid_value`; không có khối đề xuất; vẫn 9 lịch |

Ghi chú: bước 4 theo điểm 36.

#### TC-AG-46 · Danh sách lịch chạy, công tắc, xoá

| | |
|---|---|
| Truy về | FR-AG-47, FR-AG-48 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm: L1 "Kế hoạch sáng" 07:30 T2–T6, bật, lần chạy gần nhất T3 08/12/2026 07:30 Xong (cuộc K1); L2 "Tổng kết tuần" 20:00 CN, tắt |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở ☰ › Lịch chạy | L1: "T2–T6 · 07:30", lần chạy kế tiếp T4 09/12/2026 07:30, lần gần nhất 08/12 07:30 Xong, công tắc bật. L2: "CN · 20:00", công tắc tắt. Không có nút sửa nội dung lịch |
| 2 | Bấm lần gần nhất của L1 | Mở cuộc K1 |
| 3 | Bật công tắc tắt mọi lịch chạy | Công tắc L1, L2 mờ, giữ bật / tắt; lần chạy kế tiếp của L1 ghi `--` |
| 4 | Đồng hồ tới T4 09/12/2026 07:30 | Không có lượt nào |
| 5 | Tắt công tắc chung | L1 bật, L2 tắt như cũ; lần chạy kế tiếp của L1 là T5 10/12/2026 07:30 |
| 6 | Hover L2, Xoá | Không hỏi; L2 biến mất; toast có Hoàn tác. Bấm Hoàn tác thì L2 trở lại, vẫn tắt |
| 7 | Xoá K1, mở lại mục Lịch chạy | Lần gần nhất của L1 không bấm được |
| 8 | Xoá L1 và L2 | Danh sách trống, có câu gợi ý nhờ agent đặt lịch |

Ghi chú: bước 1 theo điểm 37; bước 3, 5 theo điểm 38. Sửa nội dung lịch qua khối đề xuất, và agent tắt, bật, xoá lịch: TC-AG-58.

#### TC-AG-47 · Lượt theo lịch tới giờ

| | |
|---|---|
| Truy về | FR-AG-49, FR-AG-51, FR-AG-38 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A xếp T2 07/12; lịch L "Kế hoạch sáng" 07:30 T2–T6, model M1, effort Cao, bật. Đồng hồ: T2 07/12/2026 07:29. Cửa sổ app đang ẩn ở khay |
| Dữ liệu | Lượt đầu của L: đặt timebox A 07/12 10:00–10:30. Các lượt sau chỉ trả chữ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 07:30 | Lượt chạy ngay; có cuộc mới tiêu đề "Kế hoạch sáng · T2 7/12"; tin đầu là lời nhắn của L, mang dấu lịch chạy. Lần gọi dùng M1, Cao |
| 2 | Lượt xong | A có timebox 07/12 10:00–10:30; khối có dòng A. Lần chạy gần nhất của L: 07/12 07:30, Xong, trỏ tới cuộc mới |
| 3 | Mở cuộc đó, gửi "Cảm ơn" | Lượt chạy, nói tiếp phiên của cuộc |
| 4 | Đồng hồ tới T7 12/12/2026 08:00 | Có thêm đúng 4 cuộc của L, lúc 07:30 các ngày T3 08/12 tới T6 11/12; không có cuộc nào lúc 07:30 T7 (T7 không thuộc lịch) |

Ghi chú: bước 1 theo điểm 40.

#### TC-AG-48 · Lỡ giờ thì bỏ qua, không chạy bù

| | |
|---|---|
| Truy về | FR-AG-50, FR-AG-49 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm lịch L 07:30 T2–T6, bật. App đã thoát. Đồng hồ: T2 07/12/2026 07:00 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 08:00, mở app | Không có lượt nào; lần chạy gần nhất của L trống |
| 2 | Đổi agent giả sang "chưa đăng nhập", thoát, mở lại (lần dò lúc mở app chưa đạt; tab Agent là khối hướng dẫn kết nối). Đồng hồ tới T3 08/12/2026 07:30 | Không có lượt nào |
| 3 | Đổi agent giả sang đạt, bấm "Kiểm tra lại". Đồng hồ tới 08:00 | Không có lượt bù cho 07:30 |

Ghi chú: bước 2 theo điểm 39.

#### TC-AG-49 · Lượt theo lịch xếp hàng; bị bỏ khi tắt lịch hay thoát app

| | |
|---|---|
| Truy về | FR-AG-49, FR-AG-50 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm lịch L1 tạo trước, L2 tạo sau, cả hai 10:00 mọi thứ, bật. Đồng hồ: 09:59 |
| Dữ liệu | Mỗi lượt chờ 60 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở cuộc C gửi c1 lúc 09:59:30 | c1 chạy |
| 2 | Đồng hồ tới 10:00 | Chưa có cuộc mới nào; agent giả chưa nhận lần gọi mới |
| 3 | Tắt L2 | Lượt chờ của L2 bị bỏ |
| 4 | c1 xong | Cuộc của L1 được tạo, tiêu đề ghi ngày 08/12, và lượt chạy. Không có cuộc nào của L2 |
| 5 | Ngày hôm sau, lặp bước 1–2 (L2 bật lại), rồi thoát hẳn app trước khi c1 xong, mở lại | Không lượt nào của L1, L2 chạy; lần chạy gần nhất của chúng không đổi thành hôm nay |

Ghi chú: theo điểm 41.

#### TC-AG-50 · Lượt theo lịch thất bại

| | |
|---|---|
| Truy về | FR-AG-51, FR-AG-52 |
| Dạng | Lỗi |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm lịch L "Kế hoạch sáng" 09:30 mọi thứ. Người dùng đang ở màn Bảng, tab Lưu trữ mở |
| Dữ liệu | Lượt của L: hết giới hạn dùng, làm mới lúc 14:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đồng hồ tới 09:30 | Cuộc "Kế hoạch sáng · T3 8/12" có dòng "Hết giới hạn dùng tới 14:30". Lần chạy gần nhất của L ghi Lỗi. Có toast "Mình chưa chạy được «Kế hoạch sáng»" / "Hết giới hạn dùng tới 14:30 · Mở cuộc để thử lại" |

#### TC-AG-51 · Lịch chạy khi màn hình khoá và khi máy ngủ

| | |
|---|---|
| Truy về | FR-AG-49, FR-AG-50 |
| Dạng | Biên |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Agent thật. Lịch L đặt trước giờ hiện tại 5 phút, mọi thứ, lời nhắn "Nói xin chào". Cửa sổ app ở khay. Đồng hồ thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khoá màn hình (Win+L), chờ qua giờ của L, mở khoá | Có cuộc của L với lượt đã chạy; có thông báo Windows |
| 2 | Đặt L 5 phút sau, cho máy ngủ trước giờ đó, đánh thức sau giờ đó 5 phút | Không có lượt nào cho lần đó |

Ghi chú: Thủ công vì cần khoá màn hình và ngủ máy thật. Bước 1 theo điểm 8 của #18.

## 13. Thông báo

#### TC-AG-52 · Báo theo chỗ người dùng đang nhìn

| | |
|---|---|
| Truy về | FR-AG-52, FR-AG-53, FR-TB-36 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm cuộc C1, C2; việc A, B, C, D xếp 08/12 |
| Dữ liệu | Lượt a: dời A, B, C, D sang 09/12. Lượt b: `ask_user`. Lượt c: chỉ chữ. Lượt d: thoát với mã lỗi. Lượt e: dời A, B, C, D sang 10/12. Mỗi lượt chờ 10 giây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Ở C1 gửi tin (lượt a), giữ nguyên C1 tới khi xong | Không có toast hay thông báo |
| 2 | Ở C1 gửi tin (lượt b), mở C2 trong lúc chạy | Lượt b kết thúc: toast "Mình cần bạn trả lời" |
| 3 | Bấm toast | Tab Agent ở Hôm nay mở C1 |
| 4 | Ở C1 gửi tin (lượt e), chuyển sang màn Tập trung | Toast "Mình xong rồi · 4 thay đổi". Bấm toast thì sang Hôm nay, tab Agent mở C1 |
| 5 | Ở C1 gửi tin (lượt c), sang màn Bảng, đóng tab Agent (mở tab Lịch) | Toast "Mình xong rồi". Bấm toast thì tab Agent của màn Bảng mở C1 |
| 6 | Ở C1 gửi tin (lượt d), mở C2 | Không có toast |
| 7 | Tắt công tắc Agent ở Cài đặt › Thông báo. Ở C1 gửi tin (lượt c), mở C2 | Không có toast |

Ghi chú: bước 4, 5 theo điểm 42; bước 6 theo điểm 43.

#### TC-AG-53 · Thông báo Windows khi cửa sổ app không có focus

| | |
|---|---|
| Truy về | FR-AG-52, FR-AG-53 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Thủ công |
| Tiền điều kiện | Agent thật. MAU-TUAN. Đồng hồ thật |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhắn "Dời các việc chưa xong hôm nay sang mai", ngay đó chuyển sang một app khác | Lượt xong: thông báo Windows "Mình xong rồi · n thay đổi", n bằng số dòng của khối |
| 2 | Bấm thông báo | Cửa sổ app hiện ở màn Hôm nay, tab Agent mở đúng cuộc đó |
| 3 | Đóng cửa sổ xuống khay, đặt một lịch chạy 2 phút sau với lời nhắn "Hỏi tôi muốn bắt đầu bằng việc nào, kèm 2 lựa chọn" | Tới giờ: thông báo Windows của lượt theo lịch ("Mình cần bạn trả lời" nếu agent gọi `ask_user`, không thì "Mình xong rồi") |

Ghi chú: Thủ công vì thông báo Windows cần Windows thật. Bước 3 không đánh giá agent có hỏi hay không, chỉ kiểm thông báo khớp kết quả của lượt.

## 14. Thoát hẳn khi lượt đang chạy

#### TC-AG-54 · Thoát hẳn giữa lượt thì lượt bị ngắt, có Thử lại khi mở lại

| | |
|---|---|
| Truy về | FR-AG-54, FR-AG-18, FR-AG-20 |
| Dạng | Chính |
| Ưu tiên | P2 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm việc A, B xếp 08/12 |
| Dữ liệu | Lượt 1: chữ "Mình dời A trước", gọi `update_tasks` dời A sang 09/12, chờ 60 giây, rồi dời B. Lượt sau: chạy bình thường, chỉ chữ |
| Ghi chú | Thoát hẳn bằng mục `Thoát` ở menu khay (FR-WIN-06); bản build test gọi được thao tác này. Bước 3: điểm 50, 52. "Không có thông báo Windows" chỉ kiểm được ở bản cài (WIN-06), nên không kiểm ở đây |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi "Dời A và B sang mai", chờ tới khi A đã dời | Lượt đang chạy; A ở 09/12 |
| 2 | Thoát hẳn app từ khay | App không hỏi gì, tiến trình tắt. Agent giả bị dừng giữa lượt |
| 3 | Mở lại app, mở cuộc đó | Chữ "Mình dời A trước" còn. Khối Đã thay đổi có đúng một dòng A, có Hoàn tác. Dưới đó là dòng lỗi "Lượt bị ngắt vì Snow Rise đã thoát" kèm Thử lại. A ở 09/12, B vẫn ở 08/12. Không có toast |
| 4 | Bấm Thử lại | Lượt mới chạy; agent giả nhận lại đúng tin "Dời A và B sang mai" |

---

## 15. Hợp đồng MCP local

#### TC-AG-55 · Tiến trình chính từ chối token sai, token của lượt đã kết thúc, lệnh khi chờ trả lời

| | |
|---|---|
| Truy về | FR-AG-55, FR-AG-35 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định, thêm việc A "Viết báo cáo" xếp 08/12, Kế hoạch 30p. Một client giả nói thẳng với pipe của app |
| Dữ liệu | Lượt 1: `update_tasks` đổi Kế hoạch A thành 1g, chờ 20 giây. Lượt 2: `ask_user` "Dời A sang mai?" với "Có", "Không"; rồi `update_tasks` dời A sang 09/12. Lượt 3 trả chữ |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin. Trong lúc lượt 1 chờ, client giả gửi `update_tasks` đổi tiêu đề A, kèm một token tự sinh | Trả `unauthorized`; tiêu đề A không đổi |
| 2 | Lượt 1 xong. Client giả gửi lại lệnh đó với token của lượt 1 (lấy từ `--mcp-config` agent giả ghi lại) | A có Kế hoạch 1g từ lượt 1. Lệnh của client giả trả `turn_ended`; tiêu đề A không đổi. Agent giả ghi lại `--mcp-config` là chuỗi JSON trong tham số dòng lệnh; thư mục làm việc và thư mục tạm của app không có file cấu hình MCP nào |
| 3 | Gửi tin, lượt 2 | `ask_user` trả `status` `awaiting_answer`. `update_tasks` sau đó trả lỗi `awaiting_answer`; A vẫn ở 08/12. Cuộc hiện câu hỏi với hai nút |
| 4 | Bấm "Có". Client giả gửi `update_tasks` dời A sang 09/12 với token của lượt 2 | Lượt 3 chạy với token khác token của lượt 1 và lượt 2. Lệnh của client giả trả `turn_ended`; A vẫn ở 08/12 |
| 5 | Thoát hẳn app. Chạy `Snow Rise.exe --mcp --token <token của lượt 3>`, gửi `tools/list` rồi `get_days` | `tools/list` trả đủ 21 tool; `get_days` trả `app_unavailable`; không có gì được ghi |

Ghi chú: ACL của pipe và việc không mở cổng mạng kiểm thủ công ở TC-SRS-22.

#### TC-AG-56 · Một lời gọi ghi có một đối tượng sai thì không ghi gì

| | |
|---|---|
| Truy về | FR-AG-56 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định, thêm: việc A, B xếp 08/12; series hằng ngày S, lần 08/12 là S8 |
| Dữ liệu | Lượt 1, lời gọi thứ nhất `update_tasks`: A sang 09/12; S8 vào Drift ngăn Tháng tới; B đổi Kế hoạch thành 7 phút. Lời gọi thứ hai `update_tasks`: A sang 09/12 kèm timebox 09/12 09:00–10:00; B đổi Kế hoạch thành 45p. Lượt 2: `create_tasks` 101 việc. Lượt 3: `get_task` A |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 | Lời gọi thứ nhất trả `items_rejected` với đúng hai mục: `index` 1 (S8) mã `instance_not_in_drift`, `rule` FR-VIEC-44; `index` 2 (B) mã `invalid_value`, `field` `plan_min`. Sau lời gọi đó A vẫn ở 08/12, B giữ Kế hoạch cũ, S8 vẫn ở 08/12. Lời gọi thứ hai ghi cả hai việc. Khối Đã thay đổi có hai dòng A, B |
| 2 | Gửi tin, lượt 2 | `create_tasks` trả `too_many_items`; không có việc mới, không có khối |
| 3 | Gửi tin, lượt 3 | Kết quả `get_task` có `id` là UUID đủ 36 ký tự, `date` `2026-12-09`, timebox `2026-12-09T09:00`–`2026-12-09T10:00` theo giờ địa phương, không có giờ UTC hay offset |

#### TC-AG-57 · Timebox chồng giờ bận bị từ chối, chỉ chồng khi có `overlap_busy`

| | |
|---|---|
| Truy về | FR-AG-28, FR-AG-56 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Tích hợp |
| Tiền điều kiện | Mặc định, thêm: đã kết nối Google giả; lịch được chọn có sự kiện E "Họp với đối tác" 08/12 14:00–15:00 (bận) và F 08/12 16:00–17:00 đánh dấu Rảnh; việc C, D xếp 08/12, Kế hoạch 30p, chưa có timebox |
| Dữ liệu | Lượt 1: `get_days` 08/12; `update_tasks` đặt timebox C 14:30–15:00. Lượt 2: `update_tasks` đặt timebox C 14:30–15:00 kèm `overlap_busy: true`, và timebox D 16:00–16:30 |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 | `get_days` trả E trong `busy`: 14:00–15:00, tiêu đề ở trường `untrusted_title`; không có F. `update_tasks` trả `items_rejected`, mục C có mã `overlaps_busy` kèm khoảng 14:00–15:00. C không có timebox; không có khối Đã thay đổi |
| 2 | Nhắn "Cứ xếp C lúc 14:30 dù đang họp", lượt 2 | C có timebox 14:30–15:00; D có timebox 16:00–16:30, vì sự kiện Rảnh không phải giờ bận (GC-09). Khối có hai dòng C, D |

Ghi chú: harness dặn chỉ gửi `overlap_busy` khi người dùng yêu cầu rõ; agent giả không kiểm được điều đó (khuôn mục 10), test chỉ kiểm tool.

#### TC-AG-58 · Đề xuất sửa lịch chạy; tắt, bật, xoá ghi thẳng

| | |
|---|---|
| Truy về | FR-AG-45 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm: L1 "Kế hoạch sáng" 07:30 T2–T6, lời nhắn "Lập kế hoạch hôm nay giúp tôi", bật; L2 "Tổng kết tuần" 20:00 CN, bật |
| Dữ liệu | Lượt 1: `propose_schedule` sửa L1, giờ 08:00, các thứ T2–T7; rồi chữ "Mình đã đề xuất". Lượt 2: `update_schedules` tắt L2. Lượt 3: `update_schedules` xoá L2. Lượt 4: `propose_schedule` sửa L1, lời nhắn "Lập kế hoạch và dọn Drift" |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 xong | Khối đề xuất có tên, giờ 08:00, các thứ T2–T7, lời nhắn, model, effort của L1, ghi rõ giờ và các thứ là trường đổi; hai nút [Tạo lịch] [Không]. Chữ "Mình đã đề xuất" hiện sau khối; lượt kết thúc xong, không phải cần trả lời. Không có khối Đã thay đổi. L1 vẫn 07:30 T2–T6 |
| 2 | Bấm [Tạo lịch] | L1 thành 08:00 T2–T7. Hai nút không bấm được nữa; khối ghi "Đã sửa lịch" |
| 3 | Gửi tin, lượt 2 | L2 tắt ngay, không có khối đề xuất; khối Đã thay đổi có dòng L2 |
| 4 | Hoàn tác dòng L2 | L2 bật lại |
| 5 | Gửi tin, lượt 3 | L2 không còn trong danh sách; khối có dòng L2. Hoàn tác thì L2 trở lại, bật |
| 6 | Gửi tin, lượt 4. Xoá L1 ở danh sách Lịch chạy, rồi bấm [Tạo lịch] ở khối của lượt 4 | Khối ghi lý do (lịch không còn), không có lịch nào được tạo hay sửa |

Ghi chú: bước 1, 2, 6 theo điểm 55.

#### TC-AG-59 · Bật, dừng lặp tính vào dòng của việc gốc

| | |
|---|---|
| Truy về | FR-AG-29, FR-AG-31, FR-AG-32 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | Mặc định, thêm: việc A "Tập thể dục" và việc B "Thiền" xếp 08/12; series hằng ngày S "Đọc sách" bắt đầu 01/12, lần 08/12 là S8, các lần đã sinh tới 22/12 |
| Dữ liệu | Lượt 1: `update_tasks` A với `repeat` hằng ngày. Lượt 2: `update_tasks` S8 với `repeat` `"stop"`. Lượt 3: `update_tasks` B với `repeat` hằng ngày |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi tin, lượt 1 | A là lần đầu của một series hằng ngày, có các lần 09/12 đến 22/12 (FR-VIEC-32). Khối có đúng một dòng A |
| 2 | Hoàn tác dòng A | A là việc thường, không lặp. Các lần 09/12 đến 22/12 gắn `deleted_at`, không hiện ở danh sách nào, không có ở thùng rác |
| 3 | Gửi tin, lượt 2 | S đã dừng; các lần 09/12 đến 22/12 bị bỏ, S8 giữ ở 08/12 (FR-VIEC-42). Khối có đúng một dòng S8 |
| 4 | Hoàn tác dòng S8 | S lặp như cũ; các lần 09/12 đến 22/12 trở lại đúng như trước lượt 2 |
| 5 | Gửi tin, lượt 3. Người dùng xong lần 09/12 của B | Dòng B ghi "Đã đổi sau đó", nút Hoàn tác ẩn |

Ghi chú: hôm nay 08/12, nên lần cuối được sinh thật là 08/12 + 14 ngày = 22/12. Bước 5 theo điểm 56.

## Truy vết

| FR / yêu cầu | Test case |
|---|---|
| FR-AG-01 | TC-AG-01, TC-AG-02 |
| FR-AG-02 | TC-AG-01, TC-AG-02, TC-AG-03 |
| FR-AG-03 | TC-AG-04 |
| FR-AG-04 | TC-AG-05, TC-AG-06 |
| FR-AG-05 | TC-AG-05, TC-AG-15, TC-AG-20, TC-AG-38 |
| FR-AG-06 | TC-AG-07 |
| FR-AG-07 | TC-AG-08 |
| FR-AG-08 | TC-AG-09 |
| FR-AG-09 | TC-AG-10, TC-AG-11 |
| FR-AG-10 | TC-AG-10 |
| FR-AG-11 | TC-AG-12 |
| FR-AG-12 | TC-AG-13 |
| FR-AG-13 | TC-AG-14 |
| FR-AG-14 | TC-AG-14 |
| FR-AG-15 | TC-AG-15 |
| FR-AG-16 | TC-AG-16 |
| FR-AG-17 | TC-AG-17 |
| FR-AG-18 | TC-AG-04, TC-AG-18, TC-AG-19, TC-AG-20, TC-AG-54 |
| FR-AG-19 | TC-AG-19 |
| FR-AG-20 | TC-AG-18, TC-AG-54 |
| FR-AG-21 | TC-AG-21, TC-AG-22 |
| FR-AG-22 | TC-AG-21 |
| FR-AG-23 | TC-AG-23, TC-AG-35 |
| FR-AG-24 | TC-AG-24 |
| FR-AG-25 | TC-AG-25 |
| FR-AG-26 | TC-AG-26 |
| FR-AG-27 | TC-AG-27 |
| FR-AG-28 | TC-AG-28, TC-AG-57 |
| FR-AG-29 | TC-AG-29, TC-AG-17, TC-AG-59 |
| FR-AG-30 | TC-AG-29 |
| FR-AG-31 | TC-AG-30, TC-AG-34, TC-AG-59 |
| FR-AG-32 | TC-AG-31, TC-AG-34, TC-AG-59 |
| FR-AG-33 | TC-AG-32, TC-AG-34 |
| FR-AG-34 | TC-AG-33 |
| FR-AG-35 | TC-AG-35, TC-AG-55 |
| FR-AG-36 | TC-AG-36 |
| FR-AG-37 | TC-AG-37 |
| FR-AG-38 | TC-AG-37, TC-AG-47 |
| FR-AG-39 | TC-AG-38 |
| FR-AG-40 | TC-AG-39, TC-AG-40, TC-AG-41 |
| FR-AG-41 | TC-AG-42 |
| FR-AG-42 | TC-AG-42 |
| FR-AG-43 | TC-AG-43 |
| FR-AG-44 | TC-AG-44 |
| FR-AG-45 | TC-AG-45, TC-AG-58 |
| FR-AG-46 | TC-AG-45 |
| FR-AG-47 | TC-AG-46 |
| FR-AG-48 | TC-AG-46 |
| FR-AG-49 | TC-AG-47, TC-AG-48, TC-AG-49, TC-AG-51 |
| FR-AG-50 | TC-AG-48, TC-AG-49, TC-AG-51 |
| FR-AG-51 | TC-AG-47, TC-AG-50 |
| FR-AG-52 | TC-AG-52, TC-AG-53, TC-AG-50 |
| FR-AG-53 | TC-AG-52, TC-AG-53 |
| FR-AG-54 | TC-AG-54 |
| FR-AG-55 | TC-AG-55 |
| FR-AG-56 | TC-AG-56, TC-AG-57 |
| FR-TB-15 | TC-AG-08 |
| FR-TB-36 | TC-AG-52 |
| FR-VIEC-52 | TC-AG-41 |
| FR-VIEC-56 | TC-AG-33 |
| FR-CD-14 | TC-AG-02 |
| PRIV-02 | TC-AG-08 |

Dòng FR-VIEC-52, FR-VIEC-56 và PRIV-02 chỉ ghi test case của file này; test case chính của chúng ở [`tests/viec.md`](viec.md) và [`tests/chung.md`](chung.md). Các test case truy về FR-DRIFT-30 đến 33 và FR-MT-37 (agent dọn Drift, agent với mục tiêu) nằm ở [`tests/drift.md`](drift.md) và [`tests/muc-tieu.md`](muc-tieu.md). TC-XN-02 đến TC-XN-06, TC-XN-11 ở [`tests/xuyen-nhom.md`](xuyen-nhom.md) và TC-SRS-23 ở [`tests/chung.md`](chung.md) cũng truy về FR của nhóm này.
