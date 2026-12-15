# Snow Rise 1.0: PRD

> **Every morning, a fresh start.**

Cập nhật: 11/12/2026 · Trạng thái: bản nháp, chờ duyệt (#8); sửa câu chữ theo #25 (#99)

Tài liệu này mô tả Snow Rise 1.0 ở mức tổng quan: vấn đề, người dùng, mục tiêu, tính năng theo nhóm, kiến trúc thông tin, danh mục màn hình và phạm vi sau 1.0. Flow, checklist nghiệm thu và FR của từng nhóm nằm ở `features/<nhóm>.md`. Yêu cầu phi chức năng và mô hình dữ liệu nằm ở [`SRS.md`](SRS.md). Thuật ngữ theo [`context/GLOSSARY.md`](../../context/GLOSSARY.md).

---

## 1. Vấn đề

- Danh sách việc lúc nào cũng dài hơn thời gian có trong ngày.
- Phần lớn app năng suất thúc người dùng làm *nhiều hơn*, nên công việc lấn dần sang buổi tối và cuối tuần.
- Việc chưa xong bị coi là thất bại, khiến người dùng thấy tội lỗi và căng thẳng.
- Thời gian cho cuộc sống (gia đình, sức khoẻ, nghỉ ngơi) không được lên kế hoạch như công việc, nên luôn bị hy sinh trước.

### Định vị

Sunsama đã chiếm hình ảnh "calm productivity" và đã có planning, shutdown, weekly planning, review. Snow Rise không khác biệt nhờ luồng màn hình. Bản 1.0 khác biệt ở bốn điểm:

1. **Agent lập kế hoạch cùng người dùng, học theo thói quen.** Người dùng trò chuyện với agent trong tab Agent; agent ghi thẳng dữ liệu, ghi nhớ thói quen và tự chạy theo lịch chạy hợp với người dùng. Agent là Claude Code mà người dùng tự cài và tự đăng nhập, nên app không trả chi phí mô hình ([ADR-0002](../adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md)). Bản 1.0 bỏ ba nhịp Morning Rise, Snow Path, Weekly Settle ([ADR-0023](../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)). Không có agent, app vẫn dùng đủ.
2. **App Windows native, dữ liệu nằm trên máy** ([ADR-0001](../adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md)). Chưa app "calm" nào vừa native Windows vừa local-first.
3. **Mục tiêu đứng đầu ngày.** Mục tiêu có thể kéo dài nhiều tuần, luôn thấy được danh sách việc phục vụ nó. Mỗi việc thuộc một channel, tức một mảng trong đời.
4. **Không có cảm giác tội lỗi.** Việc chưa xong không bị gạch đỏ; nó thành việc dở, vẫn hiện trong danh sách hôm nay, hoặc trôi vào Drift sau 4 ngày làm việc.

## 2. Người dùng mục tiêu

**Người dùng của bản 1.0:** chính người làm sản phẩm, dùng hằng ngày trước khi đưa cho người khác. Nhóm mục tiêu dài hạn dưới đây giữ làm hướng thiết kế.

**Ai:** người có quá nhiều việc và khó cân bằng công việc với cuộc sống. Họ làm nhiều mảng cùng lúc (một hoặc vài công ty, dự án cá nhân, gia đình) và thường để việc đời sống bị hy sinh trước.

**Họ cần:** mỗi ngày dành ít phút chậm lại để bình tĩnh chọn những việc vừa sức cho hôm nay và cho tuần, thấy rõ việc nào phục vụ mục tiêu nào, và khép ngày mà không mang cảm giác nợ nần.

**Điều kiện dùng bản 1.0:**

- Dùng máy Windows, một người một máy. Bản 1.0 có đúng một hồ sơ mỗi máy, không có tài khoản.
- Đọc giao diện tiếng Việt. Tiếng Anh thêm ở bản sau.
- Muốn dùng agent thì cần tự có Claude Code và gói thuê bao của Anthropic. Không có thì vẫn tự xếp việc ở Hôm nay, Bảng, Lịch và Drift.
- Có thể đã dùng Google Calendar; app kết nối được để thấy sự kiện và đồng bộ timebox.

## 3. Mục tiêu và chỉ số thành công của bản 1.0

**Mục tiêu:** build Snow Rise thành một app Windows hoàn chỉnh, chạy được, để chính người làm sản phẩm dùng hằng ngày trước. Design làm trên Subframe.

**Chỉ số:** bản 1.0 chưa đo chỉ số định lượng và không có telemetry, vì không có server ([ADR-0001](../adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md)). Tracking chi tiết làm ở phase sau. Muốn gửi dữ liệu sử dụng ra khỏi máy thì phải mở lại ADR-0001.

**Tiêu chí xong:** bản 1.0 xong khi đủ cả ba điều:

1. Mọi tính năng *Bắt buộc* chạy được và qua test case.
2. Người làm sản phẩm dùng Snow Rise làm app lập kế hoạch chính liên tục 2 tuần, không phải quay lại app cũ.
3. Khôi phục được từ bản sao lưu mà không mất dữ liệu.

## 4. Tính năng theo nhóm

### Ba mức ưu tiên

| Mức | Nghĩa |
|---|---|
| **Bắt buộc** | Thiếu thì không phát hành. Có flow, FR và test case. |
| **Nên có** | Trong phạm vi 1.0, cũng có flow, FR và test case. Có thể cắt khi lập milestone code mà không phải viết lại tài liệu. |
| **Sau 1.0** | Chỉ có một dòng trong [mục 7](#7-sau-10). |

### Tóm tắt 12 nhóm

| # | Nhóm | File | Mức | Ticket flow |
|---|---|---|---|---|
| 1 | Việc | [`features/viec.md`](features/viec.md) | Bắt buộc | #12 |
| 2 | Drift | [`features/drift.md`](features/drift.md) | Bắt buộc | #13 |
| 3 | Mục tiêu | [`features/muc-tieu.md`](features/muc-tieu.md) | Bắt buộc | #14 |
| 4 | Hôm nay | [`features/hom-nay.md`](features/hom-nay.md) | Bắt buộc | #15, #46 |
| 5 | Bảng và Lịch | [`features/bang-va-lich.md`](features/bang-va-lich.md) | Bắt buộc | #16 |
| 6 | Chế độ tập trung | [`features/tap-trung.md`](features/tap-trung.md) | Bắt buộc | #17 |
| 7 | Agent | [`features/agent.md`](features/agent.md) | Bắt buộc, có phần nên có | #18 |
| 8 | Google Calendar | [`features/lich-google.md`](features/lich-google.md) | Bắt buộc | #11, #19 |
| 9 | Windows | [`features/windows.md`](features/windows.md) | Bắt buộc, có phần nên có | #20 |
| 10 | Thông báo | [`features/thong-bao.md`](features/thong-bao.md) | Bắt buộc | #21 |
| 11 | Cài đặt và onboarding | [`features/onboarding.md`](features/onboarding.md), [`features/cai-dat.md`](features/cai-dat.md) | Bắt buộc | #22 (onboarding), #74 (Cài đặt) |
| 12 | Dữ liệu | [`features/du-lieu.md`](features/du-lieu.md) | Bắt buộc | #23 |

Ngoài 12 nhóm còn [`mcp-local.md`](mcp-local.md): hợp đồng tool đầy đủ cho agent (tên, tham số, kết quả, lỗi, ví dụ), tên và mô tả tool viết bằng tiếng Anh ([ADR-0033](../adr/0033-hop-dong-mcp-local-tool-theo-viec-ghi-hang-loat.md), #24).

### Chi tiết từng nhóm

Dòng không ghi mức là **bắt buộc**.

**1. Việc** ([`features/viec.md`](features/viec.md))

- Thuộc tính của việc: tiêu đề, channel, thời lượng dự kiến (5 phút–8 giờ, luôn có, mặc định 30 phút; việc mới trùng tiêu đề với một việc chưa xoá thì lấy Kế hoạch của việc đó, #15), ghi chú, Priority 4 mức (mặc định Trung bình), hạn chót (ngày, giờ tuỳ chọn), trạng thái hoàn thành, thời gian thực tế.
- Việc ở đúng một trong bốn trạng thái: Đã xếp, Drift, Hoàn thành, Đã xoá.
- Popup Thêm việc tối giản và giống nhau ở mọi chỗ; popup Chi tiết việc giống nhau ở mọi chỗ.
- Subtask một cấp, việc lặp lại (series, instance, lập lịch cứng), nhân bản, nhật ký hoạt động của từng việc.
- Hoàn tác bằng toast và Ctrl+Z. Thùng rác (một mục của Cài đặt, #74) giữ việc đã xoá 30 ngày; khôi phục thì việc về đúng trạng thái trước khi xoá.
- Channel: danh sách phẳng, mỗi channel có một màu riêng chọn từ bảng 12 màu cố định, không có loại ([ADR-0016](../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)). App tạo sẵn "Công việc" và "Cá nhân". Việc mới tự chọn channel.
- Quản lý channel (thêm, đổi tên, đổi màu, kéo sắp thứ tự, xoá) nằm ở mục Channel trong Cài đặt. Dropdown channel chỉ để chọn, cuối dropdown có mục "Quản lý channel" mở Cài đặt › Channel; không tạo channel nhanh ở dropdown (#15).
- Tìm kiếm theo tiêu đề, lọc theo channel, ưu tiên, ngày. Phím tắt trong app và bảng xem phím tắt. Cả hai nâng từ *Nên có* lên bắt buộc ở #12.
- Phím tắt toàn cục (mặc định Ctrl+Alt+N, đổi được) mở cửa sổ Thêm việc nhanh, kể cả khi app thu nhỏ hay ẩn. Nút chuột gán phím này trong phần mềm của chuột cũng dùng được.

**2. Drift** ([`features/drift.md`](features/drift.md))

- Drift là danh sách chờ duy nhất cho việc chưa xếp vào ngày nào; trên giao diện gọi là "Lưu trữ". Drift có màn riêng trên thanh điều hướng trái, và một tab dạng gọn ở thanh bên của Hôm nay, Bảng, Lịch (#13).
- Drift chia thành sáu ngăn: Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó. Ngăn chỉ ghi ý định: không gắn ngày, không tự chuyển, không nhắc (#13).
- Việc vào Drift thì vào Nháp, trừ khi người dùng tự chọn ngăn (nút + của ngăn, kéo thả, chip Ngày) hoặc agent đặt thẳng một ngăn (#18). Kéo để đổi chỗ trong ngăn và sang ngăn khác.
- Lọc theo channel và Priority. Không có số đếm việc, không giới hạn số việc.
- Ghi nhanh vào Drift: cửa sổ Thêm việc nhanh có ngày mặc định là Drift (#12).
- Việc dở bị hoãn hết ngày thứ 4 trong lịch làm việc thì tự trôi vào Nháp, không có thông báo, không có nhãn "Dời n ngày". Không áp dụng cho việc quá hạn và instance.
- Việc ở Drift chưa xong có hạn chót hôm nay hoặc đã qua thì hiện ké trong danh sách hôm nay ([`features/hom-nay.md`](features/hom-nay.md)).
- Việc trong Drift không có nút Bắt đầu và ô Thực tế (#13).
- Drift không bao giờ tự xoá việc.

**3. Mục tiêu** ([`features/muc-tieu.md`](features/muc-tieu.md))

- Mục tiêu có thể kéo dài nhiều tuần. Một việc gắn với không hoặc một mục tiêu. Luôn xem được danh sách việc của một mục tiêu.
- Mục tiêu có tiêu đề, channel (việc của nó có thể thuộc channel khác), tuần bắt đầu (Tuần này, Tuần sau, Tháng sau) và ghi chú. Không có hạn chót hay ngày đích ([ADR-0004](../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md)).
- Tổng Kế hoạch và Thực tế của mục tiêu cộng từ các việc của nó. Popup chi tiết có thêm Thực tế theo từng ngày từ Thứ Hai tới Chủ Nhật. Không có số đếm việc hay thanh tiến độ.
- Ba trạng thái: Mới tạo; Đang thực hiện (khi có việc đầu tiên); Hoàn thành (**chỉ khi người dùng bấm**, hoặc agent làm khi người dùng yêu cầu hay đã dặn, #18; kể cả khi còn việc chưa xong). Bấm lại thì mục tiêu mở lại. Gắn một việc vào mục tiêu đã hoàn thành thì mục tiêu tự mở lại, trừ lần lặp do series tự sinh (#14).
- Mục tiêu hiện ở màn Hôm nay từ tuần bắt đầu. Mục tiêu đã hoàn thành chỉ còn hiện ở Hôm nay trong ngày nó được hoàn thành.
- Tab Mục tiêu xem theo tuần, mỗi mục tiêu là một card có việc của nó. Kéo việc vào mục tiêu để gắn, kéo để sắp thứ tự mục tiêu và việc trong mục tiêu.
- Từ card, tạo được một việc nhắc lên kế hoạch cho mục tiêu vào một ngày đã chọn.

**4. Hôm nay** ([`features/hom-nay.md`](features/hom-nay.md))

Flow chốt ở #15; flow chi tiết, FR và test case: [`features/hom-nay.md`](features/hom-nay.md), [`tests/hom-nay.md`](tests/hom-nay.md) (#46).

- Body có hai phần: cột mục tiêu bên trái (rộng cố định, không thu gọn; chỉ icon trạng thái và tiêu đề, cuối cột là "+ Mục tiêu", #14) và phần ngày.
- Header `‹ Hôm nay ›` để xem ngày khác: nhãn là Hôm qua / Hôm nay / Ngày mai, xa hơn thì `08/12`; bấm nhãn thì mở lịch chọn ngày; ở ngày khác có "Quay lại hôm nay". Cạnh đó là bộ lọc channel chọn được nhiều, chỉ lọc danh sách việc, không lưu; nút ghi `Bộ lọc`, đang lọc thì thành `#Cá nhân +2 ×`, bấm × để bỏ lọc (#16). Header không có số đếm việc hay tổng thời gian (#15).
- Phần ngày từ trên xuống: thứ và ngày; thanh tiến độ; thanh thêm việc; danh sách việc (#15).
  - **Thanh tiến độ** không có chữ số, đầy dần có hiệu ứng mỗi lần xong một việc, rút lại khi bỏ xong; mẫu số là mọi việc đang hiện, kể cả việc hiện ké và việc đã xong. Danh sách trống thì ẩn thanh.
  - **Thanh thêm việc:** `+ Thêm việc` rộng hết hàng mở popup Thêm việc (phím N, [ADR-0014](../adr/0014-mot-popup-them-viec-toi-gian-cho-moi-diem-vao.md)); cuối thanh là tổng `Kế hoạch / Thực tế` của các việc đang hiện, Thực tế chỉ tính bản ghi thuộc ngày đó và ẩn khi bằng 0.
- **Danh sách hôm nay** ([ADR-0015](../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)): việc có ngày dự định hôm nay, cộng việc dở và việc chưa xong có hạn chót hôm nay hoặc đã qua mà chưa xếp vào hôm nay, kể cả việc ở Drift; việc có ngày dự định sau hôm nay thì không hiện ké (#51).
  - Các việc thêm vào chỉ **hiện ké**: dữ liệu giữ nguyên, đứng đầu nhóm chưa xong, việc cũ nhất ở trên. Việc quá hạn có tag "Quá hạn"; việc có hạn hôm nay chưa qua hiện `Hạn 17:00` hoặc `Hạn hôm nay`.
  - Làm việc với một việc hiện ké ngay trên danh sách (kéo, ▶, sửa Kế hoạch hay Thực tế…) thì việc được xếp ngầm vào hôm nay, không có toast; quy tắc đầy đủ ở [`features/hom-nay.md`](features/hom-nay.md) mục 3.6 (#15).
  - Không có khu Cần xử lý và không có thao tác hàng loạt trên giao diện; chỉ agent làm hàng loạt. Instance của hôm nay vào thẳng danh sách; lần bỏ lỡ không hiện ké.
  - Hai nhóm: chưa xong ở trên; đã xong ở dưới, mờ, luôn hiện. Thứ tự do người dùng kéo trong từng nhóm, hoặc Alt+↑ / Alt+↓; việc có timebox không tự sắp theo giờ. Danh sách trống thì để trống, không có câu gợi ý.
- **Dòng việc** mới, dùng cho mọi danh sách (Hôm nay, Bảng, Lưu trữ, Tìm kiếm): ô xong, tiêu đề, Ưu tiên, Mục tiêu, `#Channel`, ▶, Kế hoạch, Thực tế. Ưu tiên Trung bình, mục tiêu chưa gắn và Thực tế chưa có bản ghi thì ẩn. Cạnh tiêu đề có tag "Quá hạn", `Hạn 17:00` / `Hạn hôm nay` khi hạn là hôm nay, hoặc `Hạn 16/12` khi hạn ở một ngày sau, hai dạng sau không có màu nhấn. Không còn vạch màu: màu channel nằm ở dấu `#`. Hover hiện icon lịch, cờ và mục tiêu để sửa nhanh; bấm chỗ khác trên dòng thì mở Chi tiết việc (#15).
- **▶ và ⏸:** ▶ (hoặc phím F) chạy timer và mở màn Tập trung; thoát Tập trung thì về màn trước đó. Ở mọi danh sách (Hôm nay kể cả khi xem ngày khác, Bảng, Tìm kiếm), ▶ hiện khi hover ở mọi việc chưa xong không ở Drift; riêng danh sách hôm nay, ▶ luôn hiện ở việc chưa xong đầu tiên và việc đã có Thực tế. Không có ▶ ở việc đã xong và việc ở Drift. Bấm ▶ trên một việc ở ngày khác hôm nay thì việc được xếp vào hôm nay. Việc đang chạy timer thì ▶ thành ⏸ kèm tổng Thực tế của việc, chữ trung tính, không đổ nền màu (#123); bấm ⏸ là dừng và lưu một bản ghi thời gian, không có tạm dừng (#15, #17).
- **Xem ngày khác:** ngày đã qua hiện mọi việc có ngày dự định là ngày đó, kể cả lần bỏ lỡ và việc dở; xem và sửa được (xong, bỏ xong, dời); phần ngày mờ một bậc, `+ Thêm việc` hiện nhưng bị disable; thả một việc vào thì việc thành Hoàn thành ở ngày đó, để log ([ADR-0019](../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)); ngày tương lai thêm được việc. Việc hiện ké chỉ có ở hôm nay. Cột mục tiêu khi xem ngày D hiện mục tiêu có tuần bắt đầu không muộn hơn tuần chứa D, chưa hoàn thành hoặc hoàn thành vào hay sau ngày D; "+ Mục tiêu" ẩn ở ngày đã qua; ở ngày tương lai, tuần bắt đầu mặc định là tuần chứa ngày đó. Rời màn rồi quay lại thì về hôm nay; sang ngày mới (00:00, [ADR-0017](../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)) lúc đang xem hôm nay thì màn tự sang ngày mới (#15).
- Thanh bên với các tab Lịch, Mục tiêu, Lưu trữ, Tìm kiếm, Agent (xem [mục 5](#5-kiến-trúc-thông-tin)). Tab Lịch đi theo ngày đang xem.

**5. Bảng và Lịch** ([`features/bang-va-lich.md`](features/bang-va-lich.md))

Flow chốt ở #16; flow chi tiết, 38 FR `FR-BL` và test case viết ở #51. Mọi kiểu xem đều bắt buộc.

- **Bảng** ([ADR-0020](../adr/0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md)):
  - các cột ngày cuộn ngang liên tục, tải dần về trước và về sau; mở màn thì hôm nay là cột đầu;
  - header `‹ Hôm nay ›` (‹ › cuộn một ngày, nhãn là ngày của cột đầu, "Quay lại hôm nay") và bộ lọc channel áp cho mọi cột;
  - mỗi cột: thứ và ngày, thanh tiến độ, `+ Thêm việc` kèm `Kế hoạch / Thực tế`, nhóm chưa xong, nhóm đã xong (mờ); dòng việc rút gọn;
  - cột hôm nay là đúng danh sách hôm nay, kể cả việc hiện ké; mỗi việc một dòng trên Bảng;
  - kéo trong cột đổi chỗ, sang cột khác là dời có chủ đích, tới mép thì Bảng tự cuộn; ↑ ↓ ← → di chuyển, Alt+↑ ↓ đổi chỗ, không có Alt+← →.
- **Ngày đã qua** ở mọi chỗ hiện một ngày: mờ một bậc, `+ Thêm việc` disable, nhận việc thả vào và việc thành Hoàn thành ở ngày đó. Việc đã xong kéo sang hôm nay hay ngày tương lai thì thành chưa xong ([ADR-0019](../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)).
- **Lịch:**
  - bốn kiểu xem: **Ngày**, **5 ngày** (Thứ Hai–Thứ Sáu), **Tuần**, **Tháng**; kiểu xem là cài đặt của máy;
  - header theo kiểu xem (ngày, tuần, tháng: `Tháng này`, xa hơn `12/2025`), "Quay lại …", bộ lọc channel, chọn kiểu xem, menu `Hiện lịch`;
  - trục 00:00–24:00, ngoài giờ làm tô nhạt, lưới 5 phút; thanh bên có tab Hôm nay để kéo việc vào giờ;
  - timebox chưa diễn ra luôn nằm trong ngày dự định; block đã đặt có tiêu đề, giờ, màu channel; kéo thân đổi giờ, chỉ co mép dưới, Delete gỡ timebox;
  - **timebox tạm** ([ADR-0018](../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)): việc chưa có giờ tự xếp nối đuôi theo thứ tự danh sách trong giờ làm, vẽ mờ chấm chấm, không lưu, không ghi lên Google;
  - khối chồng nhau chia cột; sự kiện Google chỉ đọc, bấm mở popover;
  - Tháng: ô ngày là danh sách sự kiện Google rồi việc (`● | giờ | tiêu đề`), kéo đổi chỗ và sang ngày khác.
- **Ngày làm việc** là ngày lịch 00:00–24:00; giờ làm nhập ở onboarding ([ADR-0017](../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)).

**6. Chế độ tập trung** ([`features/tap-trung.md`](features/tap-trung.md))

Flow chốt ở #17; flow chi tiết, FR và test case: [`features/tap-trung.md`](features/tap-trung.md), [`tests/tap-trung.md`](tests/tap-trung.md) (#58). Cả nhóm Bắt buộc.

- **Màn Tập trung** nằm trong cửa sổ app, không toàn màn hình: thanh trái thu gọn (icon ở header mở lại được), thanh bên ẩn; rê chuột vào mép phải (hoặc phím H) thì trượt ra **lịch của hôm nay**, chỉ có timebox và việc, không đổi ngày.
  - ▶ hay F trên một việc thì chạy timer và mở màn (tắt "Vào màn Tập trung khi bấm ▶" ở Cài đặt › Tập trung thì chỉ chạy timer, #74); vào từ thanh trái thì hiện việc đang chạy, hoặc việc chưa xong đầu tiên của hôm nay mà chưa chạy. Hết việc chưa xong thì chỉ hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn" (#25).
  - Esc về màn trước, hiện lại như lúc rời; timer vẫn chạy.
  - Hàng việc: ô xong, tiêu đề, Thực tế, Kế hoạch, ▶ / ⏸, Nghỉ. Bên dưới là subtask (ô xong, tiêu đề, Thực tế, Kế hoạch, ▶ khi hover; kéo đổi chỗ; thêm tại chỗ) và ghi chú sửa tại chỗ.
  - Bấm một block ở lịch bên phải thì màn đổi sang việc đó, timer cũ vẫn chạy; bấm ▶ thì việc cũ dừng, việc mới chạy. Việc không có block trên lịch thì không chọn được ở đây: lập kế hoạch rồi mới tracking.
  - Xong subtask hay xong việc thì con trỏ sang dòng kế tiếp, sẵn ▶, không tự chạy.
- **Timer:** mỗi lúc một timer; ⏸ dừng và lưu bản ghi, không cắt timebox. Mọi chỗ hiện tổng Thực tế của việc; việc đang chạy có ⏸, thời gian chữ trung tính, không đổ nền màu (#123). Chạm Kế hoạch thì kêu một tiếng chuông, không toast.
- **Bản ghi** ([ADR-0022](../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md)): lần chạy dưới 5 phút không lưu, trừ khi kết thúc bằng xong việc hay xong subtask. Qua 00:00 thì tách thành hai bản ghi. Timer **tự dừng** khi khoá màn hình, máy ngủ, thoát app, tắt máy hay app crash; bản ghi kết thúc lúc đó và timebox đang diễn ra bị cắt.
- **Subtask** có Kế hoạch (không cộng vào việc), Thực tế và ▶ ở màn Tập trung và Chi tiết việc ([ADR-0021](../adr/0021-subtask-co-ke-hoach-va-timer.md)). Thực tế của việc là tổng mọi bản ghi, kể cả bản ghi gắn subtask.
- **Sửa Thực tế:** dropdown 5p–8g ở việc và subtask, chọn một mức là đặt thành mức đó; dropdown hiện 3 bản ghi gần nhất và "Sửa bản ghi…" mở popup Thời gian thực tế (bản ghi theo subtask, sửa giờ, xoá, thêm; lịch một ngày bên phải).
- **Widget nổi:** tự hiện khi có timer chạy mà cửa sổ app mất focus, ẩn khi quay lại app. Hiện việc hoặc subtask đang làm, `0:00:00 / Kế hoạch` nhảy giây, ⏸ / ▶; hover hiện Xong, Nghỉ, Cài đặt (mở Cài đặt › Tập trung), ẩn widget. Thời lượng nghỉ chọn 5, 10, 15, 20 hay 30 phút, mặc định 5 (#74).
- Mọi số liệu hiện cả kế hoạch lẫn thực tế. Việc đã xong mà chưa có bản ghi thời gian thì lấy thời lượng dự kiến; việc chưa xong mà chưa có bản ghi thì tính 0 (#14).

**7. Agent** ([`features/agent.md`](features/agent.md))

- **Kết nối:** dò Claude Code khi mở app, khi mở mục Agent trong Cài đặt, khi mở tab Agent lúc chưa đạt và khi bấm "Kiểm tra lại": đã cài, đã đăng nhập, đủ phiên bản tối thiểu. Tab Agent luôn hiện: chưa đạt thì tab hiện khối hướng dẫn kết nối (lý do, "Cách cài", "Kiểm tra lại") thay cho khung trò chuyện (#74); đang dùng mà mất đăng nhập thì báo lỗi trong cuộc kèm hướng dẫn đăng nhập lại.
- **Cách chạy** ([ADR-0024](../adr/0024-moi-truong-agent-chi-mcp-snow-rise.md)): mỗi lượt chạy `claude -p` trong thư mục riêng của app, chỉ nạp MCP của Snow Rise, tắt Bash và tool ghi file, giữ WebSearch và skills của người dùng, tắt WebFetch ([ADR-0036](../adr/0036-agent-khong-co-webfetch.md)); không ghi vào cấu hình Claude Code của người dùng. Chỉ hỗ trợ Claude Code; harness nằm trong app, không phát hành plugin.
- **Tab Agent** là khung trò chuyện, không có nhịp hay bước cố định ([ADR-0023](../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)):
  - Header: tiêu đề cuộc, nút + (cuộc mới), nút ☰ mở Cuộc trò chuyện (lịch sử), Lịch chạy, Ghi nhớ; mỗi mục hiện trong tab, có ‹ để quay lại.
  - Cuộc trống hiện vài câu gợi ý bấm được ("Lập kế hoạch hôm nay", "Dọn Lưu trữ").
  - Đáy tab: ô chat, vòng tròn context window của cuộc đang mở (hover hiện "Cuộc này đầy 42%" và hai thanh quota 5 giờ, 7 ngày kèm giờ làm mới; từ 80% đổi màu cảnh báo), dropdown model và effort.
  - *Nên có:* gõ `/` trong ô chat hiện danh sách skills đang nạp.
- **Một lượt:** chữ của agent hiện dạng markdown; tool đọc hiện một dòng đang chạy, xong gộp thành "Đã xem n nguồn"; nút Dừng huỷ lượt, giữ những gì đã ghi. Lỗi (mất mạng, Claude Code thoát, hết giới hạn dùng) báo trong cuộc kèm Thử lại.
- **Gửi và hàng chờ:** Enter gửi; agent đang chạy thì tin vào hàng chờ của cuộc (sửa, bỏ được; Dừng hoặc lỗi thì hàng chờ tạm ngưng). Ctrl+Enter dừng lượt đang chạy và chạy ngay tin này. Cả app mỗi lúc một lượt.
- **Quyền** ([ADR-0025](../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)): agent ghi thẳng mọi thứ người dùng làm được, kể cả xong và mở lại việc, hoàn thành và mở lại mục tiêu; không có thẻ duyệt. Không xoá vĩnh viễn, không xoá channel, không đổi Cài đặt hay kết nối, trừ lịch chạy và ghi nhớ của nó: MCP local không có tool cho những việc này ([ADR-0034](../adr/0034-gioi-han-cung-cua-agent-la-khong-co-tool.md)). Ghi sau thì thắng, không khoá việc nào.
- **Đã thay đổi:** khối cuối mỗi lượt có ghi dữ liệu, mỗi việc một dòng kèm Hoàn tác, cả khối có Hoàn tác cả lượt; lưu cùng cuộc, thoát app vẫn hoàn tác được tới khi việc bị đổi tiếp. Nhật ký hoạt động ghi tác nhân agent.
- **Hỏi lại:** agent hỏi bằng câu hỏi kèm 2–4 nút lựa chọn; lượt dừng ở đó.
- **Cuộc trò chuyện:** lịch sử nhiều cuộc, mới nhất ở trên, tiêu đề tự đặt, đổi tên và xoá được (không hỏi, có Hoàn tác); mở cuộc cũ thì nói tiếp được.
- **Ghi nhớ và lịch chạy** ([ADR-0026](../adr/0026-lich-chay-va-ghi-nho-cua-agent.md)): agent ghi nhớ thói quen rút từ dữ liệu app đã có và đề xuất lịch chạy; lịch chỉ được tạo hay sửa khi người dùng bấm [Tạo lịch] trên khối đề xuất ([ADR-0035](../adr/0035-lich-chay-chi-tao-khi-nguoi-dung-bam.md)). Lượt theo lịch chạy khi app đang chạy, lỡ giờ thì bỏ qua, mỗi lượt một cuộc mới.
- **Thông báo:** lượt xong hoặc cần người dùng trả lời mà cửa sổ app không có focus thì bật thông báo Windows; đang trong app mà không xem cuộc đó thì toast. Bấm vào mở đúng cuộc.
- Agent dọn Drift theo quy tắc Keep / Let go và xếp Nháp vào ngăn của [`features/drift.md`](features/drift.md); agent tạo việc vào Drift thì đặt thẳng ngăn nó chọn.

**8. Google Calendar** ([`features/lich-google.md`](features/lich-google.md))

- Kết nối một tài khoản Google, không qua server ([ADR-0003](../adr/0003-ket-noi-google-calendar-tren-may-lich-rieng.md); yêu cầu chi tiết ở [SRS mục 6](SRS.md#6-tích-hợp-google-calendar)).
- Hiện sự kiện của các lịch người dùng chọn, kể cả khi offline: app giữ bản sao từ đầu tháng trước tới hết 3 tháng tới. Sự kiện dùng để xem, để nhắc trước, và để agent tránh giờ bận khi lập kế hoạch.
- Ghi mọi timebox đã đặt chưa diễn ra lên một lịch riêng "Snow Rise" do app tạo, chỉ mang tiêu đề việc; timebox tạm không ghi (ADR-0018). Người dùng đổi giờ hay xoá sự kiện ở bên Google thì timebox đổi theo.
- App tự kéo thay đổi khi mở, khi cửa sổ hiện lại, mỗi 5 phút, khi có mạng lại, và khi bấm "Đồng bộ ngay". Có mạng thì đẩy ngay sau mỗi thay đổi; timebox chưa đẩy được có nút ↻ trên khối (#19).
- Kết nối, ngắt kết nối và chọn lịch ở mục **Lịch** trong Cài đặt. Ngắt kết nối thì xoá lịch Snow Rise trên Google, không hỏi; lịch Snow Rise bị xoá bên Google thì app tạo lại, không gỡ timebox ([ADR-0027](../adr/0027-vong-doi-lich-snow-rise.md)).
- Token chết hay thiếu quyền là **lỗi kết nối**: dòng báo đầu lịch kèm "Kết nối lại", không thông báo Windows (#19).

**9. Windows** ([`features/windows.md`](features/windows.md))

- Icon khay hệ thống: bấm trái mở cửa sổ app; menu `Mở Snow Rise` · `Thêm việc nhanh` · `Thoát`. Đóng cửa sổ (×, Alt+F4) là **chạy nền**, không báo gì; **thoát hẳn** chỉ từ menu khay, không hỏi, kể cả khi timer đang chạy (#20).
- Tự khởi động cùng Windows, mặc định bật, tắt được: tự chạy thì app nằm ở khay, không mở cửa sổ (#20).
- Cửa sổ app không có thanh tiêu đề của Windows: ba nút – □ × do app vẽ ở góc phải trên; kéo cửa sổ ở vùng trống của header. Lần đầu mở phóng to (#20).
- Phím tắt toàn cục mở cửa sổ Thêm việc nhanh (ngày mặc định là Drift), kể cả khi cửa sổ app đang đóng. Cửa sổ hiện giữa màn hình chính; bấm ra ngoài thì đóng mà giữ nội dung đang viết (#20).
- Widget nổi: nội dung và nút chốt ở #17 (nhóm 6), hành vi cửa sổ ở #20: nền đặc bo góc, lần đầu ở góc phải trên màn hình chính, kéo thả được, nhớ vị trí, nằm trên mọi cửa sổ, không giành focus. Tự hiện khi có timer chạy mà cửa sổ app mất focus. Nâng từ *Nên có* lên *Bắt buộc* ở #8. Prototype kỹ thuật làm ở milestone code, không chặn flow (#20).
- *Nên có:* phím tắt toàn cục bấm giờ, mặc định Ctrl+Alt+Space (#20).
- Hiệu ứng Mica chuyển sang sau 1.0 (#20).

**10. Thông báo** ([`features/thong-bao.md`](features/thong-bao.md))

- Sáu loại (#21): **Nhắc đầu ngày**, **Nhắc cuối ngày**, **Nhắc cuối tuần**, **Việc tới giờ**, **Sự kiện Google**, **Agent** (kết quả lượt). Ba lời nhắc ngày và tuần chỉ là thông báo, bản 1.0 vẫn bỏ nhịp ([ADR-0028](../adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md)). Không nhắc hạn chót.
- **Báo ở đâu:** cửa sổ app không có focus thì thông báo Windows; đang ở trong app thì toast 6 giây. Thông báo Windows dùng âm của Windows, toast im lặng; Không làm phiền của Windows do Windows xử lý. Bấm ở Trung tâm thông báo không có tác dụng (WIN-06).
- **Nhắc đầu ngày:** mỗi ngày làm việc, ở giờ lập kế hoạch người dùng chọn (mặc định 07:00, #76); "Mỗi sáng, một khởi đầu mới / Dành vài phút lên kế hoạch cho hôm nay?" (#25). Bấm thì mở Hôm nay.
- **Nhắc cuối ngày:** ngày làm việc, trước giờ kết thúc của giờ làm, chỉ khi hôm đó có bản ghi thời gian, việc xếp hôm nay hay việc xong hôm nay; "Khép lại hôm nay / Nhìn lại hôm nay cùng agent?" (#25).
- **Nhắc cuối tuần:** Thứ Sáu, Thứ Bảy hoặc Chủ Nhật, chỉ khi tuần ISO đó có dữ liệu như trên; "Nhìn lại tuần 07 – 13/12 / Tổng kết tuần rồi cùng lên kế hoạch tuần tới?", khoảng của tuần ở dòng 1 (#25).
- **Bấm Nhắc cuối ngày hay cuối tuần:** tab Agent mở một cuộc mới và app tự gửi lời nhắn nhờ tổng kết (cuối tuần: tổng kết rồi lên kế hoạch tuần tới). Không có Claude Code thì mở Hôm nay (cuối ngày) hoặc màn Lịch, kiểu xem Tuần, ở tuần vừa rồi (cuối tuần).
- **Việc tới giờ:** trước giờ bắt đầu của timebox đã đặt, việc chưa xong; không nhắc timebox tạm. Nút **Bắt đầu** chạy timer; bấm thân mở Hôm nay kèm popup việc.
- **Sự kiện Google:** trước giờ bắt đầu của sự kiện có giờ, đọc từ bản sao nên chạy cả khi offline; không nhắc sự kiện cả ngày, nơi làm việc, đã từ chối, thuộc lịch đang ẩn. Bấm thì mở Hôm nay.
- **Khi đang có timer chạy:** không nhắc Việc tới giờ (kể cả khi việc đang làm đã lố giờ); ba lời nhắc ngày và tuần lùi tới lúc timer dừng, nếu vẫn trong ngày; Sự kiện Google và Agent vẫn báo.
- Không nhắc bù: lúc tới giờ mà app đã thoát hẳn hay máy ngủ thì bỏ. Mỗi cái một thông báo, không gộp.
- **Cài đặt › Thông báo:** mỗi loại một công tắc, mặc định bật; Nhắc đầu ngày chọn một giờ chẵn 00:00–23:00, mặc định 07:00; Nhắc cuối ngày chọn Lúc kết thúc giờ làm, Trước 15 phút, 30 phút, 1 giờ, mặc định Trước 15 phút; Nhắc cuối tuần chọn thứ và giờ, mặc định Chủ Nhật 20:00; Việc tới giờ và Sự kiện Google chọn Đúng giờ, Trước 5, 10, 15, 30 phút, 1 giờ, mặc định Trước 15 phút.

**11. Cài đặt và onboarding** ([`features/onboarding.md`](features/onboarding.md), [`features/cai-dat.md`](features/cai-dat.md))

- **Onboarding** ([ADR-0029](../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md), #22) chạy ở lần mở app đầu tiên trên máy, trong cửa sổ app không có thanh điều hướng trái và thanh bên phải. Năm màn:
  - **Splash:** logo bông tuyết chạy lặp, chữ "Snow Rise", một tip ngẫu nhiên lấy từ bảng tip trong DB (thêm, sửa tip không cần sửa code, #76). Splash có ở mọi lần khởi động có mở cửa sổ, chỉ kéo dài đúng lúc app tải.
  - **Giới thiệu:** "Snow Rise xin chào", một câu dẫn, ba card tính năng (thói quen lập kế hoạch mỗi ngày; tập trung mục tiêu và đánh giá hiệu quả; agent đồng hành), ban đầu cùng màu gray, hover card nào thì card đó chuyển động và đổi màu; nút "Bắt đầu nào"; link "Khôi phục từ bản sao lưu" cho máy mới: chọn file xong thì hồ sơ lấy theo file, bỏ qua các màn còn lại (#23).
  - **Chọn giờ làm việc:** "Thời gian tập trung cho công việc?", thanh trượt hai đầu 00:00–24:00, bước 15 phút, chọn sẵn 08:00–18:00, lưu thành giờ làm; dưới thanh là card "Thời gian lập kế hoạch mỗi ngày", dropdown giờ 00:00–23:00, chọn sẵn 07:00, lưu thành giờ Nhắc đầu ngày (#76). Ngày làm việc không hỏi, cố định Thứ Hai–Thứ Sáu (#74).
  - **Kết nối lịch:** "Kết nối với lịch của bạn", luồng kết nối Google như #19, không bắt buộc: luôn có "Tiếp tục".
  - **Kết nối agent:** "Kết nối với agent của bạn", app tự dò Claude Code; đạt thì Xong; đang dò hay không đạt thì "Tiếp tục", không đạt có thêm Kiểm tra lại.
  - Màn Giới thiệu tới Kết nối agent có chấm tiến trình; từ Chọn giờ làm việc có "‹ Quay lại". Onboarding không có nút "Bỏ qua".
  - Hồ sơ, hai channel "Công việc" (cam) và "Cá nhân" (xám) cùng cài đặt của hồ sơ chỉ được tạo khi bấm Xong hoặc Tiếp tục ở màn Kết nối agent. Đóng cửa sổ giữa chừng thì mở lại đúng màn đang làm; thoát hẳn thì lần sau làm lại từ đầu.
  - Câu chữ, màu, chuyển động của onboarding là bản tạm; design là chốt cuối. Chi tiết: [`features/onboarding.md`](features/onboarding.md).
- **Cài đặt** (#74): hiếm khi mở và luôn có chủ đích, nên không có trang tổng quan hay ô tìm kiếm. Lối vào là icon ⚙ không chữ ở cuối thanh trái, luôn mở mục Chung; các đường vào thẳng mở đúng mục của nó. Mười mục theo thứ tự: Chung, Lịch, Channel, Thông báo, Agent, Windows, Tập trung, Dữ liệu (#23), Thùng rác, Cập nhật. Mọi thay đổi tự lưu, không có nút Lưu hay Huỷ.
  - **Chung:** Giao diện (Theo hệ thống, Sáng, Tối; mặc định Theo hệ thống); Mở vào màn (màn mở app: Hôm nay, Bảng, Lịch; mặc định Hôm nay); Ẩn việc đã xong ở Hôm nay (mặc định tắt; chỉ ẩn nhóm đã xong ở màn Hôm nay khi xem hôm nay, Bảng và Lịch giữ nguyên).
  - **Lịch:** giờ làm là một khoảng cho mọi ngày, chỉnh bằng thanh trượt như màn Chọn giờ làm việc của onboarding, thả tay là lưu và áp ngay cho hôm nay. Ngày làm việc cố định Thứ Hai–Thứ Sáu; chọn ngày làm việc và giờ làm riêng từng ngày là việc sau 1.0. Bên dưới là phần kết nối Google (#19).
  - **Agent:** khối trạng thái dò Claude Code giống màn Kết nối agent của onboarding, và công tắc tắt mọi lịch chạy.
  - **Tập trung** (thay mục Widget): Vào màn Tập trung khi bấm ▶ (mặc định bật), Thời lượng nghỉ (5, 10, 15, 20, 30 phút; mặc định 5), Hiện việc đang bấm giờ khi rời Snow Rise, Tiếng chuông.
  - **Dữ liệu** (#23): thư mục sao lưu kèm "Đổi…" và "Mở thư mục"; danh sách bản sao lưu, mới ở trên, mỗi dòng ngày giờ và "Khôi phục"; "Xuất…" và "Nhập…" ở cuối.
  - **Thùng rác** chuyển từ thanh trái vào đây, nội dung giữ nguyên.
  - **Cập nhật** ([ADR-0030](../adr/0030-tu-cap-nhat-tu-github-releases.md)): số phiên bản và nút "Kiểm tra"; lần đầu mở app trong ngày thì app tự kiểm GitHub Releases. Có bản mới thì nút "Cập nhật": tải xong thì app thoát, cài, tự mở lại; dữ liệu giữ nguyên. Không có bản mới thì "Đã là bản mới nhất".
- **Timezone** theo Windows, không có thông báo khi đổi và không hiện trong Cài đặt. Đổi timezone thì hôm nay không đi lùi, sang ngày lúc 00:00 theo timezone mới ([ADR-0031](../adr/0031-doi-timezone-hom-nay-khong-di-lui.md), #74).
- Mọi chuỗi chữ trên giao diện nằm trong file ngôn ngữ có `vi` và `en` cùng bộ khoá; code chỉ gọi khoá, một script kiểm tra hai file khớp khoá. Bản 1.0 hiện tiếng Việt; file `en` chưa cần dịch chuẩn (#22). File ngôn ngữ là YAML chia theo màn, tên khái niệm nằm một chỗ để đổi tên không phải sửa từng câu (#25, `apps/docs/file-ngon-ngu.md`).
- Câu chữ giao diện thuần Việt, theo `design/.rules/UX-WRITING.md`: tên hiển thị của khái niệm (Drift là "Lưu trữ", timebox là "khung giờ", Keep / Let go là "Giữ lại" / "Cho qua"), giọng không xưng của app, agent xưng "mình" và không có tên riêng ([ADR-0037](../adr/0037-giao-dien-thuan-viet-ten-hien-thi-tach-thuat-ngu.md), #25).

**12. Dữ liệu** ([`features/du-lieu.md`](features/du-lieu.md))

Ba tình huống: đổi máy hay cài lại Windows; DB hỏng; dữ liệu bị sửa sai hàng loạt mà vài ngày sau mới phát hiện. Người dùng không phải nghĩ tới sao lưu, chỉ thấy nó khi có lỗi ([ADR-0032](../adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md), #23).

- **Sao lưu tự động:** bật sẵn từ lần mở app đầu tiên, không có công tắc tắt. Thư mục mặc định `Documents\Snow Rise\Sao lưu`, đổi ở Cài đặt › Dữ liệu. Mỗi ngày lịch tối đa một bản, làm lúc mở app, lúc vừa có hồ sơ (#83) hay lúc qua 00:00 nếu hôm nay chưa có; ngày không mở app thì không làm bù. Giữ 7 bản mới nhất, không tính theo ngày lịch; app chỉ xoá file do nó tạo. Tên file `Snow Rise 2026-12-08 00-00.json`.
- **Bản sao lưu là file xuất do app tự làm:** cùng định dạng JSON (CLD-13), gồm mọi dữ liệu của hồ sơ, kể cả cuộc trò chuyện, ghi nhớ, lịch chạy và việc trong thùng rác. Khôi phục một bản là nhập nó, thay thế toàn bộ.
- **Xuất:** hộp lưu file của Windows, tên sẵn `Snow Rise 2026-12-08.json`, mở ở Documents; xong thì toast "Đã xuất" kèm "Mở thư mục".
- **Nhập và khôi phục:** không hỏi xác nhận. App kiểm file trước; file hỏng, không phải của Snow Rise hay của bản app mới hơn thì báo lỗi, dữ liệu giữ nguyên. File hợp lệ thì app dừng timer (lưu bản ghi) và lượt agent đang chạy, bỏ hàng chờ, sao lưu dữ liệu đang có, thay toàn bộ, xoá lịch sử Hoàn tác, rồi về màn mở app. File của bản app cũ hơn thì tự nâng schema.
- **Sao lưu lỗi** (thư mục mất, không ghi được, ổ đầy): thông báo "Không sao lưu được dữ liệu" (thông báo Windows, hay toast khi cửa sổ app có focus, #83), mỗi ngày tối đa một lần, không có công tắc; bấm vào mở Cài đặt › Dữ liệu, có dòng đỏ dưới đường dẫn.
- **DB hỏng khi mở app** (SAFE-02): màn Khôi phục dữ liệu thay cho màn mở app.
- **Máy mới:** màn Giới thiệu của onboarding có link "Khôi phục từ bản sao lưu"; khôi phục xong thì bỏ qua các màn còn lại.
- Agent không xuất, nhập hay khôi phục được.

## 5. Kiến trúc thông tin

### 5.1 Khung cửa sổ

```
┌───────────┬──────────────────────────────┬──────────────────┐
│ Hôm nay   │                              │ Lịch · Mục tiêu  │
│ Bảng      │          Vùng chính          │ Lưu trữ · Tìm    │
│ Lịch      │      (view đang chọn)        │ kiếm · Agent     │
│ Tập trung │                              │                  │
│ Lưu trữ   │                              │   nội dung tab   │
│ ───────── │                              │                  │
│ ⚙ Cài đặt │                              │                  │
└───────────┴──────────────────────────────┴──────────────────┘
 Thanh điều hướng trái                        Thanh bên phải
```

- **Thanh điều hướng trái** có năm mục chính: Hôm nay, Bảng, Lịch, Tập trung, Lưu trữ (Drift, #13). Cuối thanh chỉ có icon ⚙ mở Cài đặt, không có chữ; Thùng rác là một mục của Cài đặt (#74).
- **Vùng chính** hiện màn đang chọn.
- **Thanh bên phải** có ở bốn màn Hôm nay, Bảng, Lịch và Lưu trữ. Cài đặt không có thanh bên. Tập trung không có thanh bên, chỉ có lịch của hôm nay trượt ra khi rê chuột vào mép phải (#17).
- **Nguyên tắc thanh bên** (#13): thanh bên của một màn hiện bản gọn của các màn khác để nối các màn với nhau, không bao giờ lặp lại màn đang mở. Kéo việc từ vùng chính vào tab, hoặc từ tab vào vùng chính.

  | Màn | Các tab của thanh bên |
  |---|---|
  | Hôm nay | Lịch · Mục tiêu · Lưu trữ · Tìm kiếm · Agent |
  | Bảng | Lịch · Mục tiêu · Lưu trữ · Tìm kiếm · Agent |
  | Lịch | Hôm nay · Mục tiêu · Lưu trữ · Tìm kiếm · Agent |
  | Lưu trữ | Hôm nay · Lịch · Mục tiêu · Tìm kiếm · Agent |

  - Tab **Agent** luôn hiện; chưa cài, chưa đăng nhập hay Claude Code cũ thì tab hiện khối hướng dẫn kết nối thay cho khung trò chuyện (#74).
  - Bảng không có tab Hôm nay (#15). Lịch có tab Hôm nay để kéo việc vào giờ, thay quyết định của #15 (#16). Màn Lưu trữ giữ tab Hôm nay (#13). Tab Lịch ở Bảng hiện lịch của hôm nay (#15).
  - **Ngoại lệ có chủ đích** (#14, [ADR-0004](../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md)): Hôm nay có cả cột mục tiêu lẫn tab Mục tiêu. Cột chỉ hiện tên và trạng thái, còn tab hiện card có việc và thời gian, nên hai chỗ không lặp nhau.
- Thanh điều hướng trái và thanh bên phải đều thu gọn được thành một dải icon, mặc định mở, không có phím tắt. Trạng thái đóng/mở của mỗi thanh là cài đặt của máy (#15). Cửa sổ hẹp ([ADR-0039](../adr/0039-cua-so-hep-app-tu-thu-thanh-tam-theo-nguong-chung.md), #110): vùng chính luôn đọc được trọn, phần ngày của Hôm nay rộng tối thiểu 600; dưới 1304 app tự thu thanh trái, dưới 1168 thu cả thanh bên, cùng ngưỡng cho mọi màn có thanh bên. Tự thu không đổi cài đặt của máy; bấm icon trên thanh đang bị tự thu thì thanh mở dạng phủ, bấm ra ngoài hay Esc thì thu lại.
- **Không có thanh tiêu đề** của Windows (#20): ba nút – □ × do app vẽ, nằm trong một khối ở góc phải trên cửa sổ, cùng tông với app. Vùng trống ở header của mỗi màn dùng để kéo cửa sổ, bấm đúp để phóng to hay khôi phục, bấm chuột phải để mở menu hệ thống; rê chuột lên □ hiện Snap Layouts. Design phải chừa vùng trống ở header mọi màn, kể cả Tập trung. Cửa sổ nhỏ nhất 960×600; vùng làm việc nhỏ hơn thì nhỏ nhất bằng vùng làm việc (#68).
- Mục tiêu không có màn riêng: nó là một tab trong thanh bên của Hôm nay, Bảng, Lịch và Lưu trữ.

### 5.2 Popup

- Thêm việc, chi tiết việc, thêm mục tiêu và chi tiết mục tiêu đều mở bằng popup.
- **Việc ↔ mục tiêu thay chỗ nhau** ([ADR-0005](../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md)): bấm một việc trong popup chi tiết mục tiêu thì popup Chi tiết việc thay chỗ, và ngược lại. Nút lùi của chuột hoặc Alt+← quay về popup trước; ở popup đầu tiên thì đóng popup. Esc đóng hẳn. Không có nút quay lại trên giao diện; chuỗi popup chỉ nằm trong bộ nhớ.
- Popup Thêm việc chồng lên trên popup đang mở. Popup trên cùng phải đóng thì mới dùng tiếp được popup bên dưới.
- Không có popup Quản lý channel: mục "Quản lý channel" ở cuối dropdown channel mở Cài đặt › Channel (#15). Bấm mục này khi đang viết trong popup Thêm việc hay Thêm mục tiêu thì app không hỏi gì, sang Cài đặt ngay và nội dung đang viết bị xoá; nút lùi của chuột hoặc Alt+← đưa về màn trước với popup đó mở lại, trống. Bấm từ Chi tiết việc hay Chi tiết mục tiêu thì sang Cài đặt ngay, chuỗi popup đóng (#15).

### 5.3 Tập trung và widget nổi

- Tập trung nằm trong cửa sổ app và chỉ hiện một việc; thanh trái thu gọn, thanh bên ẩn (#17, thay "mở toàn màn hình, che cả taskbar").
- Bấm Esc thì về màn trước đó, hiện lại như lúc rời; timer vẫn chạy. Không có nút thoát.
- Có timer chạy mà người dùng rời cửa sổ app (sang app khác, thu nhỏ, đóng xuống khay) thì widget nổi tự hiện, ở bất kỳ màn nào; quay lại app thì widget ẩn (#17).

### 5.4 Điểm vào app

| Điểm vào | Mở ra |
|---|---|
| Mở app khi DB hỏng | Splash, rồi màn Khôi phục dữ liệu (SAFE-02, #23) |
| Bấm thông báo hay toast "Không sao lưu được dữ liệu" | Cài đặt › Dữ liệu (#23, #83) |
| Mở app lần đầu tiên | Splash, rồi Onboarding. Xong thì sang Hôm nay; bấm Xong ở màn Kết nối agent khi dò đạt thì tab Agent mở ở một cuộc mới, có câu gợi ý chưa gửi (#22) |
| Mở app bằng tay những lần sau (Start, shortcut, mở lần hai), hay bấm icon khay khi cửa sổ đang ẩn | Màn chọn ở Cài đặt › Chung › Mở vào màn, mặc định Hôm nay (#74). Bấm icon khay khi cửa sổ đang hiện thì chỉ đưa lên trước, giữ màn đang xem (#20) |
| Windows khởi động, app tự chạy | Chỉ icon khay, không mở cửa sổ (#20) |
| Bấm thông báo của agent (lượt xong hoặc cần trả lời) | Hôm nay, tab Agent mở đúng cuộc đó |
| Bấm Nhắc đầu ngày, Sự kiện Google | Hôm nay (#21) |
| Bấm Việc tới giờ | Hôm nay, popup chi tiết việc mở sẵn; nút Bắt đầu chỉ chạy timer, không mở cửa sổ app (#21) |
| Bấm Nhắc cuối ngày, Nhắc cuối tuần | Hôm nay, tab Agent ở một cuộc mới, lời nhắn tổng kết đã gửi. Không có Claude Code: Hôm nay (cuối ngày) hoặc màn Lịch, kiểu xem Tuần, ở tuần vừa rồi (cuối tuần) (#21) |
| Phím tắt toàn cục thêm việc nhanh, hoặc mục Thêm việc nhanh ở menu khay | Cửa sổ Thêm việc nhanh, không mở cửa sổ app |
| Rời cửa sổ app khi timer đang chạy | Widget nổi |

## 6. Danh mục màn hình

Danh mục là đầu vào cho design trên Subframe và cho test case (#10): mỗi dòng là một thứ cần vẽ, kèm đủ trạng thái, và mỗi trạng thái có ít nhất một test case. Danh mục chia bốn loại (thẻ của agent bỏ cùng ba nhịp, #18):

- **Màn:** chiếm vùng chính hoặc cả màn hình.
- **Tab thanh bên.**
- **Popup.**
- **Cửa sổ ngoài app.**

Dialog xác nhận, menu và toast không liệt kê ở đây; chúng nằm trong flow của từng nhóm. Ô ghi "chờ #xx" thì ticket grilling của nhóm đó điền khi xong, và sửa luôn dòng tương ứng trong mục này.

### 6.1 Màn

| Màn | Mục đích | Nội dung chính | Trạng thái | Vào / ra |
|---|---|---|---|---|
| Splash | Che lúc app tải | Logo bông tuyết sáu mũi tên chạy lặp, chữ "Snow Rise", một tip ngẫu nhiên ở đáy (#22) | Một trạng thái; tip đổi mỗi lần | **Vào:** khởi động có mở cửa sổ (không có khi tự chạy cùng Windows). **Ra:** Khôi phục dữ liệu nếu DB hỏng (#23); Onboarding nếu chưa có hồ sơ, không thì màn mở app (Cài đặt › Chung, mặc định Hôm nay, #74) |
| Khôi phục dữ liệu | Lấy lại dữ liệu khi DB hỏng (SAFE-02) | Cửa sổ không có thanh trái và thanh bên. Một dòng tiêu đề; ngày giờ của bản sao lưu mới nhất ở thư mục sao lưu, nút "Khôi phục", link "Chọn bản khác…" (hộp chọn file mở ở thư mục sao lưu). Không có đoạn giải thích. File DB hỏng được đổi tên và giữ lại, không xoá (ADR-0032, #23) | Có bản sao lưu; không có bản nào (chỉ "Chọn bản sao lưu…" và "Bắt đầu mới"); đang khôi phục; file chọn không nhập được (dòng đỏ trên màn, không có nút, kể cả khi file của bản app mới hơn; từ lần lỗi đầu có thêm "Bắt đầu mới", #83). Chi tiết: [`features/du-lieu.md`](features/du-lieu.md) | **Vào:** mở app mà DB hỏng, sau Splash. **Ra:** khôi phục xong thì màn mở app; "Bắt đầu mới" thì Onboarding |
| Onboarding | Giới thiệu app và thiết lập lần đầu | Năm màn Splash, Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent trong cửa sổ không có thanh trái và thanh bên; chấm tiến trình ở màn Giới thiệu tới Kết nối agent ([ADR-0029](../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md), #22). Màn Giới thiệu có link "Khôi phục từ bản sao lưu" (#23) | Giới thiệu (hover card); Chọn giờ làm việc (đang kéo); Kết nối lịch: chưa kết nối, đang chờ trình duyệt, đã kết nối, thiếu quyền; Kết nối agent: đang dò, đạt, chưa cài, chưa đăng nhập, cần cập nhật | **Vào:** lần mở app đầu tiên, sau Splash. **Ra:** Hôm nay (Xong khi dò đạt: tab Agent ở cuộc mới có câu gợi ý); khôi phục từ bản sao lưu ở màn Giới thiệu thì màn mở app (#23) |
| Hôm nay | Màn chính của ngày | Header `‹ Hôm nay ›` (xem ngày khác, bấm nhãn mở lịch chọn ngày) và bộ lọc channel; cột mục tiêu bên trái (icon trạng thái và tiêu đề; mục tiêu đã tới tuần bắt đầu, chưa hoàn thành hoặc hoàn thành hôm nay; nút "+ Mục tiêu"; bấm thì mở popup chi tiết, không check tại cột, #14; xem ngày D thì hiện mục tiêu bắt đầu không muộn hơn tuần chứa D, chưa hoàn thành hoặc hoàn thành vào hay sau ngày D, "+ Mục tiêu" ẩn ở ngày đã qua, #15); phần ngày: thứ và ngày, thanh tiến độ, thanh `+ Thêm việc` kèm tổng `Kế hoạch / Thực tế`, danh sách hôm nay hai nhóm chưa xong / đã xong (việc dở và việc tới hạn hiện ké ở đầu nhóm chưa xong, ADR-0015; gồm instance của hôm nay); dòng việc có ▶ / ⏸; thanh bên. Chi tiết: #15 | Có việc; danh sách trống (để trống, ẩn thanh tiến độ); có việc hiện ké; đang lọc channel (`#Cá nhân +2 ×`, #16); đang chạy timer (⏸ trên dòng việc); đang xem ngày đã qua (mọi việc có ngày dự định là ngày đó, kể cả lần bỏ lỡ; mờ một bậc, `+ Thêm việc` disable, "+ Mục tiêu" ẩn; thả việc vào thì việc thành Hoàn thành, ADR-0019); đang xem ngày tương lai; chưa có mục tiêu nào; đang ẩn việc đã xong (nhóm đã xong không hiện khi xem hôm nay, #74). Chi tiết từng trạng thái: [`features/hom-nay.md`](features/hom-nay.md) | **Vào:** mở app, thanh trái, sau onboarding, toast nhắc, thoát Tập trung; rời màn rồi quay lại thì về hôm nay. **Ra:** các mục của thanh trái, popup thêm việc, chi tiết việc, chi tiết mục tiêu; ▶ hoặc phím F mở Tập trung |
| Bảng | Xếp việc trên nhiều ngày | Các cột ngày cuộn ngang liên tục, hôm nay ở cột đầu (ADR-0020); header `‹ Hôm nay ›` và bộ lọc channel; mỗi cột: thứ và ngày, thanh tiến độ, `+ Thêm việc` kèm `Kế hoạch / Thực tế`, nhóm chưa xong, nhóm đã xong; thanh bên (Lịch · Mục tiêu · Lưu trữ · Tìm kiếm · Agent). Chi tiết: #16 | Có việc; cột trống; đang lọc; cột hôm nay có việc hiện ké; cột ngày đã qua (mờ, `+ Thêm việc` disable, nhận thả để log); cột ngày tương lai; đang kéo tới mép (tự cuộn); cột hôm nay không ở đầu ("Quay lại hôm nay") | **Vào:** thanh trái, thoát Tập trung. **Ra:** các mục của thanh trái, popup việc |
| Lịch | Xếp việc theo giờ | Kiểu xem Ngày, 5 ngày (Thứ Hai–Thứ Sáu), Tuần, Tháng; header theo kiểu xem, bộ lọc channel, chọn kiểu xem, menu `Hiện lịch`; trục 00:00–24:00, ngoài giờ làm tô nhạt, vạch bây giờ, lưới 5 phút; timebox đã đặt và timebox tạm (ADR-0018); sự kiện Google (cả ngày ở dải trên cùng, chỉ đọc, popover); Tháng: ô ngày là danh sách sự kiện rồi việc; thanh bên (Hôm nay · Mục tiêu · Lưu trữ · Tìm kiếm · Agent, không có tab Lịch). Chi tiết: #16 | Từng kiểu xem; chưa kết nối Google Calendar; đã kết nối; lỗi kết nối hoặc thiếu quyền (dòng báo đầu lịch kèm "Kết nối lại", GC-05); timebox chưa đồng bộ (nút ↻ trên khối, GC-13); khối chồng giờ; đang kéo hay co timebox; ngày đã qua; offline với ngày ngoài phạm vi bản sao (dòng báo cần mạng, GC-08); đang lọc | **Vào:** thanh trái, thoát Tập trung. **Ra:** các mục của thanh trái, popup việc |
| Lưu trữ | Giữ và sắp việc chưa xếp ngày (Drift) | Sáu ngăn (Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó) luôn hiện đủ, thu gọn được; nút "+ Thêm việc" ở đầu màn và nút + của từng ngăn; lọc channel và Priority; kéo đổi chỗ và đổi ngăn; thanh bên. Không có số đếm | Có việc; Drift trống; ngăn trống; đang lọc (nút bộ lọc thành `#Cá nhân +2 ×`, #16); lọc không ra việc nào. Chi tiết: #13 | **Vào:** thanh trái, Ctrl+5. **Ra:** các mục của thanh trái, popup thêm việc, chi tiết việc; kéo việc vào tab Hôm nay hoặc Lịch |
| Tập trung | Làm một việc duy nhất | Trong cửa sổ app, thanh trái thu gọn (icon ở header mở lại), không có thanh bên. Hàng việc: ô xong, tiêu đề, Thực tế (dropdown, số nhảy giây khi đang chạy), Kế hoạch (dropdown), ▶ / ⏸, Nghỉ (thời lượng chọn ở Cài đặt › Tập trung, #74); subtask (ô xong, tiêu đề, Thực tế, Kế hoạch, ▶ khi hover, kéo đổi chỗ, thêm tại chỗ); ghi chú sửa tại chỗ. Mép phải: lịch của hôm nay (timebox và việc, không đổi ngày) trượt ra khi rê chuột hoặc phím H. Chi tiết: [`features/tap-trung.md`](features/tap-trung.md) | Đang chạy timer; chưa chạy; đang hiện một việc trong khi timer của việc khác chạy; đang nghỉ; hết việc chưa xong (hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn", #25) | **Vào:** mục Tập trung trên thanh trái hoặc Ctrl+4 (có timer thì hiện việc đó, không thì việc chưa xong đầu tiên của hôm nay, chưa chạy); ▶ hoặc F trên dòng việc, ▶ trên subtask hay Bắt đầu trong Chi tiết việc (chạy timer; tắt "Vào màn Tập trung khi bấm ▶" thì chỉ chạy timer, không mở màn, #74); bấm widget nổi. **Ra:** Esc về màn trước, hiện lại như lúc rời; Ctrl+1/2/3/5; timer vẫn chạy |
| Cài đặt | Chỉnh app | Màn trong vùng chính, thanh trái vẫn hiện (⚙ đang chọn), không có thanh bên. Cột danh sách mục bên trái, nội dung mục bên phải; mọi thay đổi tự lưu (#74). Mười mục theo thứ tự: **Chung** (Giao diện: Theo hệ thống, Sáng, Tối; Mở vào màn: Hôm nay, Bảng, Lịch; công tắc Ẩn việc đã xong ở Hôm nay); **Lịch** (giờ làm bằng thanh trượt hai đầu 00:00–24:00, bước 15 phút, ở trên; phần kết nối Google ở dưới: chưa kết nối thì nút "Kết nối Google Calendar"; đang chờ trình duyệt thì "Đang chờ trình duyệt…" và Huỷ; đã kết nối thì tên tài khoản, "Ngắt kết nối", "Đồng bộ ngay", danh sách lịch có ô chọn; lỗi kết nối thì "Kết nối lại"; GC-02, GC-05, GC-06, GC-14); **Channel** (thêm, đổi tên, đổi màu từ bảng 12 màu, kéo sắp thứ tự, xoá kèm chọn channel nhận việc; chỉ còn một channel thì không xoá được; #15); **Thông báo** (sáu dòng chia hai nhóm: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần · Việc tới giờ, Sự kiện Google, Agent; mỗi dòng một công tắc kèm ô chọn giờ, tắt thì ô disable mà giữ giá trị; không có "Tắt tất cả", #21); **Agent** (khối trạng thái dò: đạt thì ✓ và phiên bản Claude Code, chưa đạt thì lý do, "Cách cài" khi cần, "Kiểm tra lại"; công tắc tắt mọi lịch chạy); **Windows** (tự khởi động, phím Thêm việc nhanh, phím bấm giờ; phím bị chiếm hay trùng thì dòng đỏ dưới ô, #20); **Tập trung** (Vào màn Tập trung khi bấm ▶, Thời lượng nghỉ, Hiện việc đang bấm giờ khi rời Snow Rise, Tiếng chuông); **Dữ liệu** (thư mục sao lưu: đường dẫn, "Đổi…", "Mở thư mục", dòng đỏ khi sao lưu lỗi; danh sách bản sao lưu của thư mục đang chọn, mới ở trên, mỗi dòng ngày giờ và "Khôi phục"; "Xuất…", "Nhập…" ở cuối; #23); **Thùng rác** (việc ở trạng thái Đã xoá trong 30 ngày, mới xoá ở trên; mỗi dòng: tiêu đề, channel, ngày xoá, "còn n ngày", nút Khôi phục; không có xoá vĩnh viễn); **Cập nhật** (số phiên bản, nút "Kiểm tra"; nút "Cập nhật" khi có bản mới, ADR-0030) | Từng mục. Agent: đang dò, đạt, chưa cài, chưa đăng nhập, cần cập nhật. Thùng rác: có việc, trống. Cập nhật: đang kiểm, có bản mới, đã là bản mới nhất, đang tải, offline (chỉ số phiên bản) | **Vào:** icon ⚙ cuối thanh trái (luôn mở mục Chung); mục "Quản lý channel" ở dropdown channel mở thẳng mục Channel; `Quản lý lịch…` hoặc `Kết nối Google Calendar…` ở dòng cuối menu `Hiện lịch` (header tab Lịch và màn Lịch) mở thẳng phần kết nối của mục Lịch (#15, #19); nút cài đặt trên widget mở mục Tập trung. **Ra:** các mục của thanh trái; vào bằng đường vào thẳng thì nút lùi của chuột hoặc Alt+← về màn trước; Esc không làm gì. Bấm một việc ở mục Thùng rác thì mở popup chi tiết việc chỉ đọc |

### 6.2 Tab thanh bên

| Tab | Mục đích | Nội dung chính | Trạng thái | Vào / ra |
|---|---|---|---|---|
| Hôm nay | Xếp việc vào một ngày từ màn Lưu trữ | Danh sách việc của một ngày, mặc định hôm nay; khi xem hôm nay thì hiện đúng danh sách hôm nay, kể cả việc hiện ké (#15); nút ‹ › và ô chọn ngày; thả việc vào thì việc có ngày đó, đúng chỗ thả. Ngày đã qua mờ một bậc, việc thả vào thành Hoàn thành (ADR-0019) | Có việc; ngày trống; đang xem ngày khác hôm nay; ngày đã qua. Chi tiết: #13; Bảng không có tab này (#15); Lịch có (#16) | **Vào:** thanh bên ở Lưu trữ và Lịch. **Ra:** popup việc |
| Lịch | Thấy giờ trong ngày cạnh danh sách việc | Lịch một ngày. Ở Hôm nay đi theo ngày đang xem của body, không có ‹ › riêng; ở Bảng hiện lịch của hôm nay; ở màn Lưu trữ có nút ‹ › và ô chọn ngày (#13). Thả việc vào một giờ thì tạo timebox dài bằng Kế hoạch; ở Hôm nay, ngày đang xem khác ngày dự định thì việc dời sang ngày đó. Header có menu `Hiện lịch`: Snow Rise (timebox), từng lịch Google đang đồng bộ, `Việc đã hoàn thành` (bật thì timebox việc xong hiện mờ); dòng cuối menu là `Quản lý lịch…`, chưa kết nối thì là `Kết nối Google Calendar…`, mở thẳng phần kết nối của mục Lịch trong Cài đặt (#19). Ẩn một lịch chỉ ảnh hưởng chỗ xem; lựa chọn dùng chung cho tab Lịch ở mọi màn và màn Lịch (#15). Vẽ timebox đã đặt, timebox tạm và sự kiện như màn Lịch, kiểu xem Ngày (#16). Ngày đã qua nhận việc thả vào (ADR-0019) | Chưa kết nối Google Calendar; đã kết nối; đang ẩn một số lịch; ngày đã qua; lỗi kết nối hoặc thiếu quyền (dòng báo đầu lịch kèm "Kết nối lại", GC-05); timebox chưa đồng bộ (nút ↻ trên khối, GC-13) | **Vào:** thanh bên ở Hôm nay, Bảng, Lưu trữ. **Ra:** popup việc; `Quản lý lịch…` hoặc `Kết nối Google Calendar…` mở mục Lịch trong Cài đặt |
| Mục tiêu | Theo đuổi mục tiêu theo tuần | Thanh "‹ tuần ›", mặc định tuần hiện tại. Mỗi mục tiêu của tuần là một card: check mục tiêu, tiêu đề, channel, tổng Kế hoạch / Thực tế; việc chưa xong và việc xong trong tuần đó (mờ, ở dưới), check được. Hover card hiện icon lịch để tạo việc nhắc lên kế hoạch. Kéo việc vào card để gắn; kéo sắp thứ tự. Nút "+ Mục tiêu" ở cuối (ẩn ở tuần đã qua). Chi tiết: #14, [ADR-0004](../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md) | Có mục tiêu; tuần chưa có mục tiêu; đang xem tuần khác tuần hiện tại; danh sách việc dài (tải dần khi cuộn) | **Vào:** thanh bên ở Hôm nay, Bảng, Lịch, Lưu trữ. **Ra:** popup chi tiết mục tiêu, chi tiết việc, Thêm mục tiêu; kéo việc ra vùng chính |
| Lưu trữ (Drift) | Kéo việc chưa xếp ngày vào một ngày | Bản gọn của màn Lưu trữ: sáu ngăn thu gọn được, bộ lọc, nút "+ Thêm việc", nút + của ngăn, kéo đổi chỗ. Trạng thái thu gọn và bộ lọc dùng chung với màn Lưu trữ | Như màn Lưu trữ. Chi tiết: #13 | **Vào:** thanh bên ở Hôm nay, Bảng, Lịch. **Ra:** popup chi tiết việc; kéo việc vào vùng chính |
| Tìm kiếm | Tìm việc | Ô tìm theo tiêu đề (không phân biệt hoa thường và dấu); lọc channel, ưu tiên, ngày; nút "Ẩn việc đã xong"; tối đa 50 kết quả | Chưa gõ, chưa lọc; có kết quả; không có kết quả | **Vào:** thanh bên, Ctrl+F. **Ra:** popup chi tiết việc |
| Agent | Lập kế hoạch cùng agent | Header (tiêu đề cuộc, +, ☰); cuộc trò chuyện với khối Đã thay đổi và nút hỏi lại; hàng chờ; ô chat, vòng context (hover hiện quota 5 giờ, 7 ngày), dropdown model và effort. Ba mục trong ☰: Cuộc trò chuyện (danh sách), Lịch chạy (danh sách, công tắc từng lịch và tắt tất cả), Ghi nhớ (danh sách, thêm, sửa, xoá). Chi tiết: [`features/agent.md`](features/agent.md) | Chưa kết nối (khối hướng dẫn kết nối thay khung trò chuyện: chưa cài, chưa đăng nhập, phiên bản cũ; #74); cuộc trống (câu gợi ý); đang chạy; có hàng chờ; hàng chờ tạm ngưng; chờ trả lời; lỗi (Thử lại); hết giới hạn dùng; mất đăng nhập khi đang dùng (tab vẫn hiện, báo lỗi kèm hướng dẫn) | **Vào:** thanh bên, thông báo của agent. **Ra:** bấm dòng của khối Đã thay đổi mở việc |

### 6.3 Popup

| Popup | Mục đích | Nội dung chính | Trạng thái | Vào / ra |
|---|---|---|---|---|
| Thêm việc | Tạo một việc thật nhanh | Tiêu đề lớn; chip Ngày, Kế hoạch, Channel, Mục tiêu, Ưu tiên. Kế hoạch mặc định 30 phút; gõ tiêu đề trùng hẳn với một việc chưa xoá thì chip Kế hoạch tự lấy Kế hoạch của việc đó, trừ khi người dùng đã tự đổi chip (#15). Dropdown channel chỉ để chọn, cuối có mục "Quản lý channel". Không có hạn chót, ghi chú, subtask, lặp lại hay menu ⋯. Giống nhau ở mọi chỗ, chỉ giá trị mặc định đổi theo chỗ bấm | Trống; đang gõ; hỏi "Bỏ việc đang viết?" | **Vào:** nút thêm việc ở các màn và tab, nút + của từng ngăn ở Lưu trữ, phím N, cửa sổ Thêm việc nhanh. **Ra:** Enter lưu rồi đóng; Ctrl+Enter lưu rồi thêm tiếp; Esc huỷ; "Quản lý channel" mở Cài đặt › Channel ngay, không hỏi, nội dung đang viết bị xoá; lùi thì popup mở lại, trống (#15) |
| Chi tiết việc | Xem và sửa một việc | **Header:** channel, priority, cụm ngày dự định (kèm giờ timebox) và hạn chót, nút + Bước, menu ⋯ (Lặp lại, Đặt mục tiêu, Nhân bản, Chuyển vào thùng rác), nút đóng. **Body:** dòng mục tiêu và dòng lặp (ẩn khi không có), ô xong và tiêu đề, nút Bắt đầu, Kế hoạch và Thực tế (`--:--` khi chưa có bản ghi), subtask (ô xong, tiêu đề, Thực tế, Kế hoạch, ▶ khi hover, ADR-0021), ghi chú, lịch sử chỉnh sửa. Tự lưu từng trường | Đã xếp; Drift (không có Bắt đầu và Thực tế, chip Ngày hiện "Lưu trữ · <ngăn>", #13); Hoàn thành; một lần lặp; đang cài đặt lặp; chỉ đọc (trong thùng rác) | **Vào:** bấm một việc ở mọi màn, tab, kết quả tìm kiếm, Thùng rác và popup chi tiết mục tiêu. **Ra:** đóng; Bắt đầu mở màn Tập trung; bấm dòng mục tiêu thì popup chi tiết mục tiêu thay chỗ (ADR-0005) |
| Bảng phím tắt | Xem phím tắt trong app | Danh sách phím tắt theo nhóm; ghi chú phím một chữ không chạy khi đang gõ | Một trạng thái | **Vào:** phím ?. **Ra:** Esc |
| Thêm mục tiêu | Tạo một mục tiêu thật nhanh | Tiêu đề lớn và chip Channel (tự chọn theo tiêu đề). Tuần bắt đầu mặc định là tuần này, hoặc tuần đang xem ở tab nếu là tuần tương lai, hoặc tuần chứa ngày đang xem ở Hôm nay nếu là ngày tương lai (#15). "Quản lý channel" như popup Thêm việc | Trống; đang gõ; hỏi "Bỏ mục tiêu đang viết?" | **Vào:** nút "+ Mục tiêu" ở cột mục tiêu của Hôm nay và ở tab Mục tiêu. **Ra:** Enter lưu rồi đóng; Ctrl+Enter lưu rồi thêm tiếp; Esc huỷ |
| Chi tiết mục tiêu | Xem và sửa mục tiêu và việc của nó | **Header:** channel, Bắt đầu (Tuần này / Tuần sau / Tháng sau), icon lịch (việc nhắc lên kế hoạch), menu ⋯ (Xoá mục tiêu), nút đóng. **Body:** icon trạng thái (bấm để hoàn thành hoặc mở lại), tiêu đề, tổng Kế hoạch, tổng Thực tế; danh sách việc một dòng (check, tiêu đề, ngày hoặc ngăn, Kế hoạch, Thực tế), kéo sắp được, việc đã xong mờ ở dưới; nút "+ Thêm việc" (ẩn khi Hoàn thành); ghi chú. **Footer:** Thứ Hai–Chủ Nhật, Thực tế của từng ngày, ‹ › hiện khi hover. Tự lưu từng trường. Chi tiết: #14 | Mới tạo; Đang thực hiện; Hoàn thành; chưa có việc | **Vào:** cột mục tiêu ở Hôm nay, tab Mục tiêu, dòng mục tiêu trong Chi tiết việc. **Ra:** đóng; bấm một việc thì popup chi tiết việc thay chỗ, nút lùi quay lại (ADR-0005); "+ Thêm việc" chồng popup Thêm việc |
| Thời gian thực tế | Xem và sửa bản ghi thời gian của một việc | Header: tên việc. Trái: bản ghi nhóm theo subtask (nhóm riêng cho bản ghi ở mức việc), mỗi nhóm có tổng; dòng gồm ngày, bắt đầu, kết thúc, thời lượng (sửa được), đổi ngày, xoá; "+ Thêm khoảng thời gian" ở mỗi nhóm. Phải: lịch một ngày, bản ghi của việc này kéo và co được, bản ghi việc khác mờ, không có timebox. Chi tiết: [`features/tap-trung.md`](features/tap-trung.md) | Có bản ghi; chưa có bản ghi | **Vào:** "Sửa bản ghi…" hay một trong 3 bản ghi gần nhất ở dropdown Thực tế của việc hay subtask (Chi tiết việc, màn Tập trung, dòng việc). **Ra:** đóng |

### 6.4 Cửa sổ ngoài app

| Cửa sổ | Mục đích | Nội dung chính | Trạng thái | Vào / ra |
|---|---|---|---|---|
| Widget nổi | Theo dõi việc đang làm khi rời cửa sổ app | Tiêu đề là việc hoặc subtask đang làm (không cả hai), `0:00:00 / Kế hoạch` nhảy giây, ⏸ / ▶; hover hiện Xong, Nghỉ, Cài đặt (mở Cài đặt › Tập trung), ẩn widget. Nền đặc bo góc, kích thước cố định; lần đầu ở góc phải trên màn hình chính (cách mép phải 40 px, mép trên 56 px), kéo thả được, nhớ vị trí theo màn hình; nằm trên mọi cửa sổ, không giành focus, không có ở taskbar và Alt+Tab (#20). Chi tiết: [`features/tap-trung.md`](features/tap-trung.md) | Đang chạy; đã dừng; đang nghỉ (đếm ngược theo thời lượng nghỉ, hover hiện "Tiếp tục công việc") | **Vào:** tự hiện khi có timer chạy mà cửa sổ app mất focus. **Ra:** quay lại app; bấm widget (mở màn Tập trung); ẩn widget (tới lần timer chạy kế tiếp); timer tự dừng |
| Thêm việc nhanh | Thêm việc mà không mở app | Popup Thêm việc trong một cửa sổ riêng ở giữa màn hình chính, nằm trên mọi cửa sổ trừ widget, không kéo được, không có ở taskbar; ngày mặc định là Drift | Như popup Thêm việc; mở lại sau khi bấm ra ngoài thì còn nội dung đang viết (#20) | **Vào:** phím tắt toàn cục (mặc định Ctrl+Alt+N) hay mục Thêm việc nhanh ở menu khay, kể cả khi app thu nhỏ hay ẩn; chưa xong onboarding thì mở cửa sổ app ở onboarding. **Ra:** Enter lưu, cửa sổ đóng, app vẫn ẩn; Esc huỷ; bấm ra ngoài thì đóng, giữ nội dung (#20) |

## 7. Sau 1.0

Chỉ liệt kê, không có flow, FR hay test case ở bản 1.0.

- **Drift:** phím tắt đổi ngăn; chọn nhiều việc và xoá hàng loạt trong Lưu trữ.
- **Việc:** đọc ngày trong tiêu đề khi thêm việc ("mai", "thứ 2"); đổi subtask thành việc; màn quản lý việc lặp; đổi phím tắt trong app; chọn việc mới nằm đầu hay cuối danh sách (#74); xoá vĩnh viễn bằng tay khỏi thùng rác.
- **Giao diện:** Sun Arc; sức chứa (mặc định 6 giờ) và quá tải, kèm câu hỏi "Việc nào có thể chờ?"; thanh cân bằng work/life (cần thêm lại loại channel và hỏi người dùng gán loại cho từng channel đang có, [ADR-0016](../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)); các khoảnh khắc có dẫn dắt đầu ngày, cuối ngày, cuối tuần do agent dẫn (bỏ ở 1.0, ADR-0023; ý tưởng ở `context/CONTEXT.md` mục 4), kèm màn đầu ngày toàn màn hình và vòng tròn thở, cuối ngày vẽ dấu chân, Seven Hills vẽ hình đồi; command palette; sắp xếp theo nhiều tiêu chí.
- **Theo dõi:** Pomodoro, theo dõi thói quen, nhắc uống nước, analytics và tracking chỉ số sử dụng (cần mở lại ADR-0001), xuất CSV, khôi phục chọn lọc, khung giờ riêng của channel.
- **Agent:** hỗ trợ agent khác ngoài Claude Code, plugin Claude Code của Snow Rise, gợi ý thời lượng; agent tự gợi ý channel, Kế hoạch, mục tiêu cho việc mới và tự tóm tắt ngày (cần mở lại PRIV-02, #74). Học từ thói quen chuyển vào 1.0 (#18).
- **Kết nối ngoài:** Outlook; tích hợp Gmail, Jira, Notion, Slack, Teams; chia sẻ và recap qua email.
- **Google Calendar:** nhiều tài khoản Google; chọn lịch đích để ghi timebox, kể cả lịch chính; kéo sự kiện thành việc (timebox liên kết sự kiện); sửa sự kiện Google từ app (đồng bộ hai chiều, #74); xác minh app với Google, bắt buộc trước khi vượt 100 người dùng (cần trang chủ và chính sách quyền riêng tư trên domain đã xác minh, giải trình scope, video demo).
- **Windows:** hiệu ứng Mica (#20).
- **Cài đặt** (#74): chọn ngày làm việc và giờ làm riêng từng ngày; chọn timezone khác Windows và báo khi timezone đổi; định dạng giờ; tắt mọi phím tắt trong app; công tắc thôi lấy Kế hoạch làm Thực tế cho việc xong chưa có bản ghi; thời lượng mặc định khi kéo việc vào lịch; tự dời timebox khi trùng giờ hay khi xong sớm; lập lịch cứng làm mặc định cho series; hiện widget cả khi đang ở trong app; công tắc tắt agent.
- **Tổng kết và thông báo:** màn Tổng kết ngày, ưu tiên cho bản kế tiếp; agent đặt chữ thông báo thay chữ mặc định (#21).
- **Tài khoản và ngôn ngữ:** tài khoản, đồng bộ cloud, thanh toán, giao diện tiếng Anh, mobile.

### Đã bỏ, không làm ở bản nào

Comment trên việc, tạo việc từ link, streak, nhãn "Dời n ngày".
