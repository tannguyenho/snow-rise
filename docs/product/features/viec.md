# Nhóm Việc

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, chờ duyệt (#31; sửa theo #15, #46; sửa theo #16 (#51); sửa theo #17 (#58); sửa theo #20 (#68); sửa theo #22 (#76); sửa FR-VIEC-50 theo #74 (#79)); sửa theo #24 (#95); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa theo kết quả prototype #115, #116 và #123

Flow, checklist nghiệm thu và FR của nhóm Việc. Nguồn là kết quả grilling ở #12 cùng comment đính chính sau review, vòng đời việc ở #7, flow màn Hôm nay ở #15 ([ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md), [ADR-0016](../../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)), flow Chế độ tập trung ở #17 ([`tap-trung.md`](tap-trung.md); [ADR-0021](../../adr/0021-subtask-co-ke-hoach-va-timer.md), [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md)), và flow Bảng, Lịch ở #16 ([`bang-va-lich.md`](bang-va-lich.md); [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md), [ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md), [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)). Mô hình dữ liệu và ràng buộc chung nằm ở [`SRS.md`](../SRS.md); mâu thuẫn thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md). Test case: [`tests/viec.md`](../tests/viec.md).

Cả nhóm là **Bắt buộc**. Tìm kiếm, phím tắt trong app và bảng phím tắt được nâng từ *Nên có* lên bắt buộc ở #12.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Thuộc tính của việc; popup Thêm việc và Chi tiết việc | Màn Hôm nay, danh sách hôm nay (việc hiện ké, xếp vào hôm nay, thứ tự): [`hom-nay.md`](hom-nay.md). FR-VIEC-75 đã chuyển sang FR-HN-15 (#46) |
| Hoàn thành, đổi ngày dự định, cho vào Drift từ popup và phím tắt | Ngăn, màn Lưu trữ, trôi vào Drift, Keep / Let go: [`drift.md`](drift.md) |
| Subtask, lặp lại, lập lịch cứng, nhân bản | Màn Bảng, màn Lịch, kéo thả, ngày đã qua, timebox tạm, timebox khi chạy timer, lần dự kiến: [`bang-va-lich.md`](bang-va-lich.md) (#16) |
| Xoá, thùng rác, Hoàn tác, nhật ký hoạt động | Timer, màn Tập trung, bản ghi thời gian, dropdown Thực tế, popup Thời gian thực tế, widget nổi: [`tap-trung.md`](tap-trung.md) |
| Channel, tìm kiếm, phím tắt trong app | Cửa sổ Thêm việc nhanh như một cửa sổ Windows (vị trí, lớp, focus, bấm ra ngoài, giữ nội dung): [`windows.md`](windows.md) mục 3.5, FR-WIN-16 đến 24. Đổi phím toàn cục ở Cài đặt › Windows: FR-WIN-25 đến 31 |
| Quy tắc dừng timer khi việc đổi trạng thái | Agent và khối Đã thay đổi: [`agent.md`](agent.md). Tool MCP: [`mcp-local.md`](../mcp-local.md). Ghi timebox lên Google: SRS mục 6 |

## 2. Thuộc tính của việc

| Thuộc tính | Nhãn giao diện | Giá trị | Mặc định khi tạo |
|---|---|---|---|
| Tiêu đề | | Một dòng, 1–200 ký tự sau khi cắt khoảng trắng hai đầu | |
| Channel | Channel | Đúng một channel | Tự chọn (mục 3.1) |
| Mục tiêu | Mục tiêu | Không hoặc một mục tiêu | Trống, trừ khi thêm từ popup chi tiết mục tiêu |
| Ngày dự định | Ngày | Một ngày làm việc từ hôm nay trở đi, hoặc Drift kèm một ngăn (#13) | Theo chỗ bấm thêm (mục 3.1) |
| Thời lượng dự kiến | Kế hoạch | 5p, 10p, 15p, 20p, 30p, 45p, 1g, 1g30, 2g, 2g30, 3g, 4g, 5g, 6g, 7g, 8g. Luôn có. Có thể là một số lẻ khi đến từ co kéo timebox (bậc 5 phút, tối đa 8g) | 30p, hoặc Kế hoạch của việc trùng tiêu đề (mục 3.1) (#15) |
| Priority | Ưu tiên | Gấp, Cao, Trung bình, Thấp. Luôn có một mức | Trung bình, với mọi nguồn tạo |
| Hạn chót | Hạn chót | Ngày, kèm giờ tuỳ chọn | Trống |
| Ghi chú | | Văn bản thuần, tối đa 10.000 ký tự | Trống |
| Thời gian thực tế | Thực tế | Tổng mọi bản ghi thời gian của việc, kể cả bản ghi gắn subtask (FR-TT-12); `--:--` khi chưa có | — |

- **Hạn chót có giờ** là một thời điểm. **Hạn chót chỉ có ngày** là một ngày làm việc: việc thành quá hạn lúc sang ngày mới (00:00) của ngày lịch hôm sau, không bỏ qua ngày nghỉ (SRS 2.3; ADR-0017).
- **Thời lượng** hiện dạng "45p", "1g30". Thời gian thực tế không bị giới hạn 8 giờ.
- **Kế hoạch luôn có** (#15, thay lựa chọn "trống"): mặc định 30 phút ở mọi chỗ tạo việc, kể cả Thêm việc nhanh và việc agent tạo khi agent không đặt Kế hoạch. Ngoại lệ: lần lặp lấy Kế hoạch của mẫu; việc "Lên kế hoạch cho «M»" là 15 phút (#14); thêm từ Lịch sau khi kéo một khoảng giờ thì Kế hoạch bằng độ dài khoảng đó.
- **Timebox và Kế hoạch** (#15, #16). "Timebox" trong mục này là timebox đã đặt; timebox tạm không phải dữ liệu (ADR-0018):
  - người dùng co hoặc kéo dài một timebox trong app thì Kế hoạch thành tổng độ dài mọi timebox của việc, kể cả timebox đã qua, làm tròn tới bậc 5 phút gần nhất, trong khoảng 5 phút–8 giờ; timebox vẫn dài hơn 8 giờ được;
  - người dùng co mép dưới một timebox tạm thì Kế hoạch thành độ dài mới (bậc 5 phút, 5 phút–8 giờ); khối vẫn là tạm (FR-BL-30);
  - hệ thống cắt, gỡ, dời hay kéo dài timebox khi xong việc, khi bấm ▶ (trên việc này hay ở một việc khác) hay khi timer chạy quá giờ hoặc tự dừng thì Kế hoạch không đổi (FR-BL-31, 32; FR-TT-18, 19). Gỡ timebox bằng Delete cũng không đổi Kế hoạch (FR-BL-27);
  - đổi Kế hoạch chỉ chỉnh timebox khi việc có đúng một timebox và timebox đó chưa bắt đầu: giờ kết thúc thành giờ bắt đầu cộng Kế hoạch. Việc có nhiều timebox, hay timebox duy nhất đã bắt đầu, thì timebox giữ nguyên. Việc chưa có timebox thì khối tạm dài theo Kế hoạch mới;
  - đổi giờ sự kiện bên Google thì Kế hoạch không đổi;
  - Kế hoạch là số lẻ (ví dụ 50p) thì dropdown Kế hoạch hiện giá trị đó ở đầu, trên 16 mức.
- **Màu Priority:** Gấp đỏ, Cao cam, Thấp xanh dương. Trung bình không có màu nhấn. Token do #33.

## 3. Flow

### 3.1 Thêm việc

Popup Thêm việc giống nhau ở mọi chỗ, chỉ giá trị mặc định đổi theo chỗ bấm.

```
Tiêu đề lớn ________________________________________
                [Ngày] [Kế hoạch] [Channel] [Mục tiêu] [Ưu tiên]
```

1. Người dùng bấm nút thêm việc, hoặc bấm phím N. Popup mở, con trỏ ở ô tiêu đề.
2. Người dùng gõ tiêu đề. Channel và Kế hoạch tự chọn theo tiêu đề đang gõ.
3. Người dùng đổi chip nếu cần.
4. Enter lưu rồi đóng popup. Ctrl+Enter lưu rồi để popup trống cho việc tiếp theo; chip Ngày giữ nguyên, các chip khác về mặc định.

**Ngày mặc định:**

| Bấm thêm ở | Ngày mặc định |
|---|---|
| Hôm nay | Ngày đang xem: hôm nay, hoặc ngày tương lai đang xem (#15) |
| Bảng, cột ngày X từ hôm nay trở đi | X |
| Bảng, cột ngày đã qua | Không thêm được: `+ Thêm việc` hiện nhưng bị disable, phím N không có tác dụng (FR-BL-11; #16, ADR-0019, thay "Hôm nay") |
| Lịch, sau khi kéo một khoảng giờ hoặc bấm vào giờ trống | Ngày đó; chip Ngày kèm giờ. Kéo khoảng giờ: Kế hoạch = độ dài khoảng kéo. Bấm giờ trống: giờ bắt đầu là giờ bấm, làm tròn xuống bậc 5 phút; Kế hoạch theo quy tắc thường. Lưu thì tạo timebox đã đặt dài bằng Kế hoạch. Ngày đã qua không mở popup (FR-BL-11, 25) |
| Màn hoặc tab Lưu trữ, nút "+ Thêm việc" | Drift, ngăn Nháp |
| Nút + của một ngăn ở Lưu trữ | Drift, ngăn đó (#13) |
| Màn Lưu trữ, phím N | Drift, ngăn Nháp |
| Popup chi tiết mục tiêu | Drift, ngăn Nháp; gắn sẵn mục tiêu đó, channel mặc định là channel của mục tiêu (#14) |
| Cửa sổ Thêm việc nhanh | Drift, ngăn Nháp |
| Chỗ khác (ví dụ phím N ở màn Tập trung) | Hôm nay |

Ở mọi chỗ hiện một ngày đã qua (cột Bảng, Hôm nay khi xem ngày đã qua, tab Hôm nay, tab Lịch, màn Lịch kể cả ô Tháng), popup Thêm việc không mở với ngày đó. Muốn ghi lại việc đã làm thì thả việc vào ngày đó (mục 3.4).

**Channel tự chọn:**

1. Tiêu đề trùng hẳn với tiêu đề một việc chưa bị xoá (không phân biệt hoa thường và dấu): lấy channel của việc đó. Nhiều việc trùng thì lấy việc tạo gần nhất.
2. Không trùng: lấy channel của việc người dùng tạo gần nhất bằng popup Thêm việc, kể cả cửa sổ Thêm việc nhanh. Không tính lần do series sinh, việc agent tạo, bản nhân bản.
3. Chưa có việc nào như vậy: channel đầu danh sách.

Thêm từ popup chi tiết mục tiêu thì không tự chọn theo tiêu đề: channel là channel của mục tiêu (#14).

Người dùng đã tự chọn channel trong popup đang mở thì app không chọn đè nữa, dù tiêu đề đổi.

**Kế hoạch tự chọn** (#15): tiêu đề trùng hẳn với tiêu đề một việc chưa bị xoá (cùng quy tắc so khớp như bước 1 của channel tự chọn, nhiều việc trùng thì lấy việc tạo gần nhất) thì chip Kế hoạch lấy Kế hoạch của việc đó. Không trùng thì 30 phút; tiêu đề đang trùng mà sửa thành hết trùng thì chip về 30 phút. Thêm từ Lịch sau khi kéo một khoảng giờ thì Kế hoạch giữ bằng độ dài khoảng đó, thắng quy tắc tiêu đề trùng. Người dùng đã tự đổi chip Kế hoạch trong popup đang mở thì app không chọn đè nữa.

**Dropdown:**

- **Channel:** chỉ để chọn: các channel theo thứ tự, mỗi channel có chấm màu của nó; cuối dropdown là mục "Quản lý channel", mở Cài đặt › Channel (mục 3.12). Không tạo channel ở đây (#15, bỏ "Tạo channel «X»"). Bấm "Quản lý channel" thì app không hỏi gì, sang Cài đặt › Channel ngay; nội dung đang viết trong popup Thêm việc bị xoá. Quay lại bằng nút lùi của chuột hoặc Alt+← thì về màn trước với popup Thêm việc mở lại, trống. Bấm "Quản lý channel" từ Chi tiết việc thì cũng sang Cài đặt ngay, chuỗi popup đóng (#15).
- **Mục tiêu:** ba nhóm theo thứ tự Đang thực hiện, Mới tạo, Đã hoàn thành, rồi "Bỏ chọn". Chọn một mục tiêu Đã hoàn thành thì mục tiêu tự mở lại khi lưu. Không tạo mục tiêu ở đây (#14).
- **Ưu tiên:** bốn mức, không có "Bỏ chọn".
- **Kế hoạch:** 16 mức, không có "Bỏ chọn" (#15). Kế hoạch đang là số lẻ thì giá trị đó hiện ở đầu.

**Nhánh:**

- Tiêu đề rỗng (hoặc chỉ có khoảng trắng): Enter không lưu, popup vẫn mở.
- Esc khi chưa gõ gì: đóng. Esc khi đã gõ tiêu đề hoặc đổi chip: hỏi "Bỏ việc đang viết?"; đồng ý thì đóng, không lưu.
- Việc mới nằm cuối nhóm việc chưa xong của ngày đó, hoặc cuối ngăn của Drift (Nháp nếu không chọn ngăn).

### 3.2 Thêm việc nhanh

1. Người dùng bấm phím tắt toàn cục (mặc định Ctrl+Alt+N) hoặc chọn "Thêm việc nhanh" ở menu khay, khi app đang mở, thu nhỏ hay ẩn ở khay. Cửa sổ app đang có focus thì vẫn mở cửa sổ riêng (FR-WIN-16).
2. Cửa sổ Thêm việc nhanh hiện ở giữa màn hình chính, nằm trên mọi cửa sổ trừ widget (FR-WIN-17, 18). Trong đó là popup Thêm việc, chip Ngày là "Lưu trữ · Nháp".
3. Enter: việc được lưu, cửa sổ đóng, app giữ nguyên trạng thái trước đó (ẩn thì vẫn ẩn), không có toast; lần mở sau trống. Esc: huỷ như mục 3.1.

- **Bấm ra ngoài** (cửa sổ mất focus): cửa sổ đóng, việc không được lưu, nội dung đang viết được giữ cho lần mở sau, kể cả khi đang hỏi "Bỏ việc đang viết?" (FR-WIN-20, #20).
- Bấm phím khi cửa sổ đang mở thì cửa sổ lên trước, con trỏ về ô tiêu đề, nội dung giữ (FR-WIN-19).
- Chưa xong onboarding thì phím và mục khay mở cửa sổ app ở onboarding, không mở cửa sổ Thêm việc nhanh (FR-WIN-24).
- Phím đổi được ở Cài đặt › Windows (FR-WIN-26, 27). Phím bị app khác chiếm hay trùng phím bấm giờ thì giữ phím cũ, dòng đỏ dưới ô (WIN-05, FR-WIN-28, 30).
- Chuột có phần mềm gán phím (ví dụ Logi Options+) gán một nút cho phím này là dùng được; app không tích hợp gì thêm.
- App đã thoát hẳn thì phím không có tác dụng, và nội dung đang giữ trong cửa sổ Thêm việc nhanh mất (FR-WIN-07, 31).
- Bấm "Quản lý channel" ở dropdown channel trong cửa sổ Thêm việc nhanh: cửa sổ đóng, nội dung đang viết bị xoá, cửa sổ app mở ở Cài đặt › Channel; không có đường quay lại cửa sổ nhanh (suy ra ở #15, đã duyệt ở #46).

### 3.3 Chi tiết việc

```
[Channel ▾] [Ưu tiên]   [Ngày dự định · giờ timebox đã đặt] [Hạn chót]   … [+ Bước] [⋯] [×]
◎ Mục tiêu (ẩn nếu chưa có)              ↻ Quy tắc lặp (ẩn nếu không lặp)
○ Tiêu đề lớn            [▶ Bắt đầu]     Kế hoạch 1g30 · Thực tế --:--   (việc ở Drift: chỉ có Kế hoạch)
☐ subtask … Thực tế · Kế hoạch · ▶ (hover)   + Thêm bước (cả khối ẩn nếu chưa có subtask)
Ghi chú (textarea, tự cao theo nội dung)
──────────────
Tạo việc · 14:14   (lịch sử chỉnh sửa, không có tiêu đề mục)
```

- Bấm một việc ở bất kỳ màn, tab, kết quả tìm kiếm, mục Thùng rác của Cài đặt hay popup chi tiết mục tiêu thì mở popup này. Mở từ popup chi tiết mục tiêu thì popup này thay chỗ popup mục tiêu; nút lùi của chuột hoặc Alt+← quay lại ([ADR-0005](../../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md)).
- **Tự lưu:** không có nút Lưu. Mỗi trường lưu khi rời khỏi trường; ghi chú lưu sau khi ngừng gõ 1 giây. Tiêu đề bị xoá rỗng thì khi rời trường app trả lại tiêu đề cũ.
- **Menu ⋯:**
  - Lặp lại… (việc thường) hoặc ba mục series (một lần lặp, mục 3.7).
  - Đặt mục tiêu; đã có thì "Đổi mục tiêu" và "Bỏ mục tiêu".
  - Nhân bản.
  - Chuyển vào thùng rác.
- **Dòng mục tiêu:** bấm thì popup chi tiết mục tiêu thay chỗ popup này; nút lùi của chuột hoặc Alt+← quay lại (ADR-0005, #14).
- **Dòng lặp:** bấm thì mở phần cài đặt lặp.
- **Bắt đầu:** chạy timer và mở màn Tập trung với việc này (FR-TT-01); Cài đặt › Tập trung › "Vào màn Tập trung khi bấm ▶" đang tắt thì chỉ chạy timer ([`cai-dat.md`](cai-dat.md) FR-CD-17). Việc đang hiện ké ở danh sách hôm nay, hoặc việc ở ngày khác hôm nay, thì bấm Bắt đầu cũng xếp việc vào hôm nay; với việc hiện ké, sửa Kế hoạch hoặc Thực tế cũng vậy (mục 3.15).
- **Việc ở Drift:** không có nút Bắt đầu và ô Thực tế; vẫn có Kế hoạch. Bản ghi thời gian cũ của việc vẫn giữ và hiện lại khi việc về một ngày (#13).
- **Kế hoạch:** bấm thì mở dropdown thời lượng. **Thực tế:** bấm thì mở dropdown Thực tế (mục 3.6).
- **Timebox:** giờ của timebox đã đặt hiện trong chip ngày dự định, ví dụ "Th 4, 09/12 · 09:00–10:30". Giờ của timebox tạm không hiện ở đây, chỉ hiện trên lịch (FR-BL-29).
- **Hạn chót:** chọn ngày, giờ tuỳ chọn. Chọn được ngày đã qua. Hạn chót sớm hơn ngày dự định thì vẫn lưu, kèm cảnh báo nhẹ "Hạn chót trước ngày dự định".
- **Ngày dự định:** ô chọn ngày không cho chọn ngày đã qua; có lựa chọn "Lưu trữ" (Drift) kèm sáu ngăn (chọn "Lưu trữ" mà không chọn ngăn thì vào Nháp). Việc ở Drift thì chip hiện "Lưu trữ · <ngăn>" (#13). Việc Hoàn thành thì chip ngày không đổi được; chỉ kéo mới đổi được ngày của nó (mục 3.4).
- **Ghi chú:** link được tự nhận ra, bấm thì mở trình duyệt mặc định.
- **Trong thùng rác:** popup mở ở chế độ chỉ đọc, chỉ có nút Khôi phục và đóng.

### 3.4 Hoàn thành, đổi ngày, cho vào Drift

Theo vòng đời ở #7:

- **Hoàn thành:** ngày dự định thành ngày làm việc lúc bấm xong, kể cả việc dở, việc ở ngày tương lai và việc trong Drift. Lần lặp giữ ngày gốc.
- **Thả vào một ngày đã qua** (cột Bảng, giờ trên lịch, danh sách Hôm nay, tab Hôm nay, ô Tháng): việc thành Hoàn thành ở ngày đó, không phải ngày lúc thả. Thả vào một giờ thì có timebox đã đặt ở chỗ thả, dài bằng Kế hoạch, và thời điểm hoàn thành là cuối timebox; thả vào danh sách thì thời điểm hoàn thành là 23:59 của ngày đó. Việc ở Drift rời Drift; lần lặp cũng nhận. Có toast Hoàn tác ([`bang-va-lich.md`](bang-va-lich.md) mục 3.6, FR-BL-12; #16, ADR-0019).
- **Bỏ hoàn thành:** việc về Đã xếp ở ngày dự định đó; ngày đó đã qua thì việc là việc dở.
- **Việc Hoàn thành:** chip Ngày khoá, phím T và D không có tác dụng; các trường khác vẫn sửa được. Chỉ kéo mới đổi được ngày: kéo sang một ngày đã qua khác thì việc vẫn Hoàn thành, ở ngày mới; kéo sang hôm nay hay một ngày tương lai thì việc thành chưa xong (Đã xếp) ở ngày đó, nằm đúng chỗ thả. Có toast Hoàn tác (FR-BL-13; #16, ADR-0019, thay "kéo sang ngày khác không có tác dụng").
- **Đổi ngày dự định:** timebox đã đặt chưa diễn ra bị gỡ, kèm sự kiện trên Google; số ngày bị hoãn đếm lại (#7). Timebox tạm không phải dữ liệu nên không có gì để gỡ; hàng tạm tự tính lại (ADR-0018).
- **Cho vào Drift:** ngày dự định trống, việc vào cuối ngăn Nháp trừ khi người dùng chọn ngăn (#13), timebox đã đặt chưa diễn ra bị gỡ. Lần lặp không vào Drift được (mục 3.7).

**Timer:** việc đang chạy timer thì timer dừng và lưu bản ghi thời gian khi việc xong, dời sang ngày khác, vào Drift, vào thùng rác hay bị bỏ lần này, khi người dùng bấm ⏸ trên dòng việc, hoặc khi người dùng bấm ▶ ở một việc khác (việc cũ dừng và lưu bản ghi, rồi màn Tập trung mở với việc mới, không hỏi xác nhận, không có toast). Chỉ chọn việc khác ở lịch mép phải của màn Tập trung thì timer không dừng (FR-TT-32). Xong hay xoá subtask đang chạy cũng dừng timer (FR-TT-09, 11). Lần chạy dưới 5 phút không thành bản ghi (FR-TT-14). Không có trạng thái tạm dừng: bấm ▶ lại là chạy timer mới với bản ghi mới (#15). Xếp một việc dở vào hôm nay hay sửa trường khác thì timer chạy tiếp. Timer còn tự dừng khi khoá màn hình, máy ngủ hay thoát app ([`tap-trung.md`](tap-trung.md) mục 3.9, ADR-0022). Timebox khi bấm ▶, ⏸, xong việc hay timer chạy quá giờ: [`bang-va-lich.md`](bang-va-lich.md) mục 3.14 (FR-BL-31, 32).

### 3.5 Subtask

- Thêm bằng nút + Bước ở header, hoặc "+ Thêm bước" cuối danh sách. Enter trong một subtask thì thêm subtask mới ngay dưới.
- Sửa tiêu đề tại chỗ, kéo để đổi thứ tự, xoá bằng nút xoá của từng subtask.
- Tối đa 100 subtask mỗi việc, tiêu đề 1–200 ký tự.
- Dòng việc hiện số đếm "2/5".
- **Kế hoạch, Thực tế, ▶** (ADR-0021; thay "subtask không có thời lượng" của [ADR-0012](../../adr/0012-subtask-la-thuc-the-rieng-mot-cap.md)):
  - Kế hoạch tuỳ chọn, mặc định `--:--`, dropdown 5p–8g kèm "Bỏ"; **không cộng** vào Kế hoạch của việc;
  - Thực tế là tổng bản ghi gắn subtask; bấm thì mở dropdown Thực tế của subtask ([`tap-trung.md`](tap-trung.md) mục 3.10);
  - ▶ hiện khi hover: chạy timer của việc, bản ghi gắn subtask, rồi mở màn Tập trung, trừ khi công tắc ở FR-CD-17 đang tắt (FR-TT-01, 10);
  - việc ở Drift: subtask giữ Kế hoạch, không có Thực tế và ▶.
- Việc và subtask không kéo nhau: xong hết subtask không tự xong việc; xong việc không tự xong subtask.
- Xoá subtask không hỏi, không hiện ở thùng rác, Ctrl+Z hoàn tác được. Dữ liệu vẫn gắn `deleted_at` (CLD-04). Bản ghi thời gian của subtask bị xoá giữ lại, thành bản ghi ở mức việc (ADR-0021).

### 3.6 Sửa thời gian thực tế

Bấm "Thực tế" trong Chi tiết việc hoặc trên dòng việc (mục 3.15) thì mở dropdown Thực tế: các mức 5p–8g, chọn một mức là **đặt thành** mức đó bằng một bản ghi nhập tay phần chênh; 3 bản ghi gần nhất; "Sửa bản ghi…" mở popup Thời gian thực tế. Flow đầy đủ ở [`tap-trung.md`](tap-trung.md) mục 3.10, 3.11 (#17; thay Clear và quy tắc "thay mọi bản ghi nhập tay" của #12).

Việc ở Drift không có ô Thực tế nên không nhập tay được (#13).

### 3.7 Lặp lại

**Bật lặp:**

1. Chi tiết việc › ⋯ › Lặp lại…. Popup Thêm việc không có lựa chọn này.
2. Phần cài đặt lặp mở ngay trong popup. Loại mặc định là Mỗi ngày, mỗi 1 ngày; khi đổi loại, thứ, ngày trong tháng và ngày trong năm chọn sẵn theo ngày dự định.
3. Lưu: việc thành lần đầu của series, ngày gốc = ngày dự định. Các lần sau được sinh theo quy tắc.

| Lặp | Dropdown kèm theo |
|---|---|
| Mỗi ngày | Mỗi [1–12] ngày |
| Các ngày trong lịch làm việc | Không có |
| Mỗi tuần | Vào [chọn nhiều thứ] · Mỗi [1–12] tuần |
| Mỗi tháng vào ngày | Ngày [1–31] · Mỗi [1–12] tháng |
| Mỗi tháng vào thứ… | [Đầu tiên / Thứ hai / Thứ ba / Thứ tư / Cuối cùng] [Thứ Hai…Chủ Nhật] · Mỗi [1–12] tháng |
| Mỗi năm | Ngày [dd/mm] |

Dưới dãy dropdown là ô "Vào lúc" (giờ, tuỳ chọn), rồi Lưu và Huỷ.

- **Ngày dự định không khớp quy tắc:** việc giữ nguyên ngày và vẫn là lần đầu; các lần sau theo quy tắc.
- **Việc dở:** bật được; lần đầu là chính việc dở đó, các lần sau sinh từ hôm nay.
- **Việc trong Drift:** app hỏi ngày bắt đầu, mặc định hôm nay; việc nhận ngày đó làm ngày dự định và ngày gốc.
- **Việc Hoàn thành:** "Lặp lại…" bị mờ, kèm gợi ý "Bỏ xong để bật lặp".
- **Ngày không có trong tháng:** ngày 29–31 rơi vào ngày cuối của tháng ngắn; 29/2 rơi vào 28/2 ở năm không nhuận.
- **Các ngày trong lịch làm việc:** dùng lịch làm việc hiện tại của hồ sơ.

**Mẫu:** lúc bật lặp, app chép tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority và subtask (đều chưa xong, kèm Kế hoạch của subtask, không kèm bản ghi) của việc làm mẫu. Mẫu không có hạn chót.

**Sinh lần:**

- Lần thật được sinh cho mọi ngày gốc từ hôm nay tới hết 14 ngày sau hôm nay, trừ ngày ngoại lệ và ngày đã có lần của series.
- Sinh khi mở app, lúc sang ngày mới (00:00), và ngay sau mỗi thao tác bật lặp hay sửa series. Không sinh bù cho ngày đã qua. Chạy lại bao nhiêu lần cũng cho cùng kết quả (CLD-09).
- Ngày gốc xa hơn 14 ngày sau hôm nay là **lần dự kiến**: hiện giống hệt lần đã sinh ở Bảng, Lịch và Tháng (không mờ, tính vào tổng và thanh tiến độ, có timebox tạm). Thao tác lên nó (mở Chi tiết việc, xong, kéo, sửa trường, ▶) thì app sinh ngay lần đó thành việc thật rồi áp thao tác. Không lưu, không có trong file xuất cho tới khi được sinh ([`bang-va-lich.md`](bang-va-lich.md) mục 3.18, FR-BL-38; ghi chú 04/12/2026 ở [ADR-0010](../../adr/0010-series-sinh-truoc-14-ngay-khong-bu-khong-ket-thuc.md); #16, thay "mờ, không bấm được, không tính vào tổng").
- Lần mới nằm cuối nhóm việc chưa xong của ngày gốc, priority và các thuộc tính khác lấy theo mẫu.

**Lập lịch cứng ("Vào lúc"):**

- Có giờ: mỗi lần được sinh kèm một timebox đã đặt ở ngày gốc vào giờ đó, độ dài = thời lượng của mẫu (mẫu luôn có Kế hoạch, #15). Timebox được tạo cả khi trùng giờ bận (GC-09) và được ghi lên Google như mọi timebox đã đặt.
- Lần dự kiến của series có giờ vẽ thành block đặc ở giờ đó, như timebox đã đặt; nó vẫn không được lưu và không ghi lên Google cho tới khi lần đó được sinh (FR-BL-38).
- Lúc bật lặp, lần đầu cũng nhận timebox nếu nó chưa có timebox đã đặt và giờ đó ở ngày gốc chưa qua.
- Trống: các lần không có timebox đã đặt; trên lịch chúng nằm trong hàng timebox tạm như việc thường (ADR-0018).
- **Đổi timezone:** timebox đã sinh giữ nguyên thời điểm ban đầu, không dời theo timezone mới; ví dụ 07:00 Hà Nội hiện thành 09:00 Tokyo. Lần được sinh sau khi đổi timezone dùng giờ cố định theo timezone hiện tại. Giờ cố định quy ra thời điểm theo luật giờ của chính ngày gốc, nên giờ mùa hè không làm lệch.

**Hiển thị:** dòng việc của một lần có biểu tượng lặp. Chi tiết việc có dòng quy tắc, ví dụ "Mỗi tuần T2, T4 · 07:00"; series đã dừng thì dòng ghi "Đã dừng lặp".

**Sửa một lần:** sửa trực tiếp chỉ đổi lần đó, không hỏi phạm vi. Lần đó thành lần đã sửa riêng.

**Sửa series** (⋯ trên một lần của series đang lặp):

| Mục | Tác dụng |
|---|---|
| Đổi quy tắc lặp | Mở phần cài đặt lặp. Lưu thì áp dụng quy tắc mới (dưới) |
| Cập nhật mọi lần chưa xong theo việc này | Chép tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority và subtask (kèm Kế hoạch của subtask) của lần này vào mẫu và vào mọi lần trong phạm vi, ghi đè cả lần đã sửa riêng |
| Dừng lặp | Dừng series (dưới) |

**Phạm vi** của mọi thao tác series: các lần chưa xong có ngày gốc từ ngày mai trở đi. Lần hôm nay, lần đã qua, lần đã xong không đổi. Mọi thao tác series có toast Hoàn tác.

**Đổi quy tắc lặp**, trong phạm vi:

- Lần chưa ai đụng tới mà ngày gốc không khớp quy tắc mới: bị bỏ (gắn `deleted_at`, không vào thùng rác).
- Lần đã sửa riêng hoặc đã dời mà ngày gốc vẫn khớp: giữ, vẫn thuộc series.
- Lần đã sửa riêng hoặc đã dời mà ngày gốc không khớp: **tách khỏi series** thành việc thường; ngày gốc đó thành ngày ngoại lệ; nhật ký ghi "Tách khỏi việc lặp" (giao diện không gọi tên series, #25).
- Ngày gốc mới theo quy tắc mới được sinh lần.
- Đổi hoặc bỏ "Vào lúc": timebox của các lần trong phạm vi dời sang giờ mới hoặc bị gỡ. Lần đã dời sang ngày khác không có timebox nên không đổi.

**Đổi lịch làm việc:** không có ở bản 1.0, vì ngày làm việc cố định Thứ Hai–Thứ Sáu (#74). Khi có (sau 1.0), mọi series "Các ngày trong lịch làm việc" được xử lý như đổi quy tắc lặp, phạm vi từ ngày mai.

**Dừng lặp:**

- Lần chưa ai đụng tới trong phạm vi: bị bỏ. Lần đã sửa riêng hoặc đã dời trong phạm vi: tách thành việc thường.
- Lần hôm nay và các lần trước đó giữ nguyên, thuộc series đã dừng.
- Series đã dừng không bật lại được. "Lặp lại…" trên một lần của series đã dừng tạo series mới: lần đó tách khỏi series cũ và thành lần đầu của series mới.

**Một lần lặp:**

- **Bỏ lần này** (thay cho thao tác cho vào Drift ở menu và phím D) và **Chuyển vào thùng rác** là cùng một thao tác: lần đó vào thùng rác, ngày gốc thành ngày ngoại lệ. Xoá lần đầu không dừng series.
- **Không bao giờ vào Drift**, dù bằng đường nào: kéo vào màn hoặc tab Lưu trữ thì không nhận (con trỏ hiện dấu cấm, thả ra không có gì xảy ra); tool MCP trả lỗi `instance_not_in_drift` ([`mcp-local.md`](../mcp-local.md) mục 6); chip Ngày và icon lịch trên dòng việc của một lần không có lựa chọn Lưu trữ. Giao diện không có thao tác đưa hàng loạt vào Drift (#15, bỏ khu Cần xử lý).
- **Dời:** ngày gốc giữ nguyên. Dời vào ngày đã có lần khác của cùng series vẫn được, kèm cảnh báo "Ngày này đã có «tiêu đề»".
- **Xong sớm** một lần ở ngày tương lai: ngày dự định thành hôm nay, ngày gốc giữ nguyên; series không sinh lại lần cho ngày gốc đó.
- **Khôi phục** từ thùng rác: lần đó về đúng như trước khi xoá, giữ series và ngày gốc, dù series đã dừng hay đã đổi quy tắc. Ngày ngoại lệ vẫn giữ.

Không có màn quản lý việc lặp; không giới hạn số series.

### 3.8 Nhân bản

Chi tiết việc › ⋯ › Nhân bản, hoặc Ctrl+D trên việc đang chọn.

- **Chép:** tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority, hạn chót, subtask (đều chưa xong, kèm Kế hoạch của subtask).
- **Không chép:** timebox, bản ghi thời gian, nhật ký, series. Bản sao của một lần lặp là việc thường.
- **Ngày:** giữ ngày dự định hoặc Drift của bản gốc. Bản gốc Hoàn thành ở ngày đã qua thì bản sao vào hôm nay. Bản sao luôn chưa xong.
- Bản sao nằm ngay dưới bản gốc. Không mở popup; toast Hoàn tác. Nhật ký của bản sao ghi "Nhân bản từ «tiêu đề»".

### 3.9 Xoá và thùng rác

**Xoá** (⋯ › Chuyển vào thùng rác, phím Delete):

- Không hỏi xác nhận; toast Hoàn tác.
- Timer của việc đang chạy thì dừng và lưu bản ghi trước.
- Sự kiện trên Google của các timebox bị xoá (GC-11); timebox vẫn nằm trong dữ liệu.

**Mục Thùng rác** (một mục của Cài đặt, không còn trên thanh trái; [`cai-dat.md`](cai-dat.md) FR-CD-19, #74):

- Việc ở trạng thái Đã xoá, mới xoá ở trên. Mỗi dòng: tiêu đề, channel, ngày xoá, "còn n ngày", nút Khôi phục.
- Không có xoá vĩnh viễn hay "Dọn sạch" (CLD-04).
- Trống thì hiện trạng thái trống.

**Khôi phục:** việc về đúng trạng thái trước khi xoá. Ngày dự định đã qua thì là việc dở. Timebox chưa diễn ra được ghi lại lên Google; timebox đã qua giữ nguyên.

**Purge:** mọi bản ghi có `deleted_at` quá 30 ngày bị xoá hẳn, gồm việc, subtask và lần bị bỏ. Chạy khi mở app và lúc sang ngày mới (00:00); chạy lại cho cùng kết quả.

### 3.10 Hoàn tác

- **Toast** 6 giây có nút Hoàn tác sau: dời, cho vào Drift, chuyển vào thùng rác, bỏ lần này, nhân bản, kéo sang ngày khác, thao tác series, khôi phục từ thùng rác (người dùng chốt ở #127). Sửa thuộc tính nhỏ và tạo việc không có toast.
- **Xong và bỏ xong không có toast** ở mọi chỗ: người dùng xong rất nhiều việc mỗi ngày, và bấm lại ô xong là đảo được ngay. Ctrl+Z vẫn hoàn tác được (#14, thay quyết định có toast ở #12).
- **Ctrl+Z** (con trỏ không ở ô nhập): hoàn tác thao tác gần nhất còn trong lịch sử, lùi tối đa 20 thao tác. Lịch sử gồm mọi thao tác có toast, xong và bỏ xong, mọi lần sửa thuộc tính, tạo việc (kể cả từ cửa sổ Thêm việc nhanh) và thao tác trên subtask. Không có làm lại.
- **Trong ô nhập**, Ctrl+Z chỉ hoàn tác chữ đang gõ.
- **Lịch sử** chỉ nằm trong bộ nhớ: ẩn xuống khay vẫn giữ, thoát hẳn app thì mất.
- **Không hoàn tác được:** thay đổi do hệ thống (trôi vào Drift, sinh lần, purge, thay đổi từ Google).
- **Thay đổi của agent** không vào lịch sử này: chúng hoàn tác ở khối Đã thay đổi của cuộc trò chuyện ([`agent.md`](agent.md) mục 3.11, FR-AG-31 đến 34; #18, thay "áp dụng thẻ agent có toast").
- **Xung đột:** mỗi mục nhớ trạng thái của việc ngay sau thao tác. Nếu sau đó hệ thống, Google hay agent đã đổi việc, Ctrl+Z không hoàn tác mà hiện toast "Việc đã thay đổi sau thao tác này" và bỏ mục đó; Ctrl+Z lần nữa thì lùi tiếp.
- **Hoàn tác tạo việc:** việc gắn `deleted_at`, không hiện ở thùng rác.
- Mỗi lần hoàn tác ghi một dòng nhật ký.

### 3.11 Nhật ký hoạt động

Ghi kèm thời điểm, tác nhân (người dùng, agent, hệ thống), giá trị trước và sau:

- tạo việc, kèm nguồn: popup Thêm việc, Thêm việc nhanh, agent, nhân bản, series;
- tiêu đề, ngày dự định, vào hoặc ra Drift, trôi vào Drift; việc hiện ké được xếp ngầm vào hôm nay thì ghi "Xếp vào hôm nay" ([`hom-nay.md`](hom-nay.md) mục 3.6, #15);
- xong, bỏ xong, xoá, khôi phục;
- thời lượng, hạn chót, priority, channel, mục tiêu;
- timebox đã đặt thêm, đổi, gỡ, kể cả thay đổi từ Google (nguồn Google Calendar) và thay đổi do timer hay xong việc (tác nhân hệ thống, FR-BL-32). Timebox tạm không có dòng nhật ký (FR-BL-29);
- bản ghi thời gian thêm, sửa, xoá;
- tách khỏi series; hoàn tác.

Ghi chú chỉ ghi "Sửa ghi chú", không lưu nội dung. Không ghi subtask và thứ tự trong danh sách.

Các lần sửa cùng một trường, cùng một tác nhân, trong 2 phút gộp thành một dòng: giá trị trước của lần đầu, giá trị sau của lần cuối.

Hiển thị dưới đường kẻ cuối Chi tiết việc, mới nhất ở trên, 20 dòng đầu, "Xem thêm" để tải thêm 20. Thời gian là "14:14" nếu trong hôm nay, "02/12 14:14" nếu là ngày khác.

### 3.12 Channel

Quản lý channel ở mục Channel trong Cài đặt; mục "Quản lý channel" cuối dropdown channel mở thẳng tới đó. Không có popup Quản lý channel (#15, [ADR-0016](../../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)).

- Thêm, đổi tên, đổi màu, kéo để sắp thứ tự.
- Tên duy nhất (không phân biệt hoa thường), 1–40 ký tự.
- Channel không có loại (bỏ việc làm / việc đời sống).
- **Màu:** mỗi channel có một màu, chọn từ bảng 12 màu cố định; xám là một trong 12 màu. Không có ô chọn màu tự do. Hai channel được trùng màu nếu người dùng tự chọn.
  - Channel mới nhận màu đầu tiên trong bảng chưa channel nào dùng, theo thứ tự bảng; xám đứng đầu. Hai channel tạo sẵn có màu riêng: "Công việc" cam, "Cá nhân" xám ([`onboarding.md`](onboarding.md) FR-OB-23). Hết màu thì quay vòng từ đầu bảng.
  - Màu hiện ở: dấu `#` trước tên channel (chữ tên vẫn xám); chấm màu ở dropdown channel và bộ lọc channel; block và badge timebox trên lịch; vạch màu ở card và popup mục tiêu (màu channel của mục tiêu). Dòng việc không có vạch màu.
  - Đổi màu thì mọi chỗ đổi theo, kể cả việc cũ; Ctrl+Z hoàn tác được. Sự kiện ghi lên Google không mang màu. Màu là dữ liệu của hồ sơ, có trong file xuất.
- **Xoá:** dialog xác nhận. Channel còn việc ở bất kỳ trạng thái nào (kể cả thùng rác, đã xoá chưa purge, mẫu series) hoặc còn mục tiêu thì người dùng phải chọn channel nhận; mọi việc, series và mục tiêu chuyển sang (#14). Không xoá được channel cuối cùng.

### 3.13 Tìm kiếm

Tab Tìm kiếm ở thanh bên; Ctrl+F mở tab và đặt con trỏ vào ô tìm.

- Tìm ngay khi gõ, chỉ trong **tiêu đề**. Không phân biệt hoa thường và dấu; "đ" khớp "d".
- Phạm vi: việc Đã xếp, Drift và Hoàn thành. Không gồm thùng rác.
- **Bộ lọc:** channel (chọn nhiều), ưu tiên (chọn nhiều), ngày (Mọi lúc · Hôm nay · Tuần này · Tuần sau · Đã qua · Chưa xếp ngày · Chọn khoảng ngày), "Ẩn việc đã xong". Lọc theo ngày dùng ngày dự định.
- Chưa gõ và chưa lọc: tab trống. Đã lọc mà chưa gõ: liệt kê theo bộ lọc.
- **Thứ tự:** việc chưa xong có ngày dự định (gần hôm nay nhất ở trên), rồi Drift, rồi Hoàn thành (mới xong nhất ở trên). Tối đa 50 kết quả.
- Không có kết quả: hiện trạng thái trống.
- Bấm một kết quả: mở Chi tiết việc.

### 3.14 Phím tắt trong app

Phím một chữ chỉ chạy khi con trỏ không ở ô nhập. Bản 1.0 không cho đổi phím trong app.

| Phím | Tác dụng |
|---|---|
| N | Thêm việc, mặc định theo màn hiện tại. Ở ngày đã qua không có tác dụng (FR-BL-11) |
| ↑ ↓ | Chọn việc trong danh sách |
| Alt+↑ / Alt+↓ | Đổi chỗ việc đang chọn với việc ngay trên / ngay dưới trong cùng nhóm; ở đầu hay cuối nhóm thì không có tác dụng (#15) |
| Enter | Mở chi tiết việc đang chọn |
| Space | Xong / bỏ xong. Không có tác dụng ở màn Lưu trữ (#13) và ở cột ngày đã qua của Bảng (FR-BL-10). Ở màn Tập trung là ▶ / ⏸ (FR-TT-33) |
| T | Dời vào hôm nay. Trên một việc hiện ké: xem [`hom-nay.md`](hom-nay.md) mục 3.6 |
| D | Cho vào Drift; với một lần lặp là Bỏ lần này. Không có tác dụng với việc đã ở Drift |
| F | Chạy timer cho việc đang chọn và mở màn Tập trung, như nút ▶ (#15); công tắc ở FR-CD-17 tắt thì chỉ chạy timer. Không có tác dụng với việc ở Drift (#13) |
| 1 / 2 / 3 / 4 | Priority Gấp / Cao / Trung bình / Thấp |
| Ctrl+D | Nhân bản |
| Delete | Chuyển vào thùng rác. Khi một timebox trên lịch đang chọn: gỡ timebox, việc không vào thùng rác (FR-BL-27) |
| Ctrl+Z | Hoàn tác |
| Ctrl+F | Tìm kiếm |
| Ctrl+1 / 2 / 3 / 4 / 5 | Hôm nay / Bảng / Lịch / Tập trung / Lưu trữ |
| ? | Bảng phím tắt |
| Esc | Đóng popup trên cùng; với chuỗi popup việc ↔ mục tiêu thì đóng hẳn cả chuỗi (ADR-0005). Ở màn Tập trung, khi không có popup hay ô nhập, là về màn trước (FR-TT-04) |
| Alt+← (hoặc nút lùi của chuột) | Quay về popup trước trong chuỗi việc ↔ mục tiêu; ở popup đầu tiên thì đóng popup (ADR-0005, #14) |

Phím riêng của màn Tập trung: [`tap-trung.md`](tap-trung.md) mục 3.16.

Bảng phím tắt là một popup liệt kê các phím theo nhóm, kèm ghi chú phím một chữ không chạy khi đang gõ.

Phím riêng của màn Hôm nay (↑ ↓ xuyên hai nhóm, Space ở ngày đã qua, D, T và F trên việc hiện ké): [`hom-nay.md`](hom-nay.md) mục 3.13.

### 3.15 Dòng việc

Dùng chung cho mọi danh sách: Hôm nay, Bảng, Lưu trữ (màn và tab), Tìm kiếm. Chỗ hẹp thì design rút bớt cột. Popup chi tiết mục tiêu và card ở tab Mục tiêu dùng dòng việc riêng, gọn hơn: ô xong, tiêu đề, ngày hoặc ngăn, Kế hoạch, Thực tế (#14, [`muc-tieu.md`](muc-tieu.md)). Dòng việc dưới đây thay dòng việc cũ của #12 (#15).

```
☐ | Tiêu đề | Ưu tiên | Mục tiêu | #Channel | ▶ | Kế hoạch | Thực tế
```

- **Ẩn khi không có:** Ưu tiên ẩn khi là Trung bình; Mục tiêu ẩn khi chưa gắn; Thực tế ẩn khi chưa có bản ghi. Channel và Kế hoạch luôn hiện.
- **Cạnh tiêu đề, khi có:** giờ timebox đã đặt, biểu tượng lặp, số subtask "2/5", tag hạn chót. Giờ của timebox tạm không hiện trên dòng việc, chỉ hiện trên lịch (FR-BL-29).
- **Hạn chót:**
  - đã qua: tag "Quá hạn" (thay quy tắc "chỉ đổi màu chữ"); không gạch đỏ, không nhãn "Dời n ngày";
  - hôm nay, chưa qua: `Hạn 17:00`, hoặc `Hạn hôm nay` nếu hạn chỉ có ngày; không có màu nhấn;
  - ở một ngày sau hôm nay: `Hạn 16/12`, không có màu nhấn (#15).
- **Màu channel:** không còn vạch màu. Màu channel chỉ nằm ở dấu `#` đứng trước tên channel; chữ tên vẫn xám (ADR-0016).
- **Việc ở Drift:** ngoài màn và tab Lưu trữ (Tìm kiếm, danh sách hôm nay khi việc hiện ké), dòng việc hiện nhãn "Lưu trữ · <ngăn>" (#13).
- **Việc hiện ké và xếp ngầm vào hôm nay** (danh sách hôm nay): [`hom-nay.md`](hom-nay.md) mục 3.5, 3.6, FR-HN-12 đến 16.
- **Nút ▶:** chạy timer và mở màn Tập trung; Esc thì về màn trước đó, timer vẫn chạy ([`tap-trung.md`](tap-trung.md) mục 3.1, 3.2).
  - Ở mọi danh sách (Hôm nay, kể cả khi xem ngày khác, Bảng, Tìm kiếm, tab Hôm nay ở màn Lưu trữ), ▶ hiện khi hover ở mọi việc chưa xong không ở Drift.
  - Riêng danh sách hôm nay: ▶ luôn hiện, không cần hover, ở việc chưa xong đầu tiên và ở việc đã có Thực tế.
  - Không có ▶ ở việc đã xong và việc ở Drift (kể cả khi hiện ké).
  - Bấm ▶, phím F hay nút Bắt đầu trong Chi tiết việc trên một việc của ngày khác hôm nay thì việc được xếp vào hôm nay, như việc hiện ké (#15).
  - Việc đang chạy timer thì chỗ ▶ thành **⏸** kèm tổng Thực tế của việc, ⏸ và thời gian là chữ trung tính, không đổ nền màu (#123; thay nền xanh lá của #17); khi đó ▶ của việc chưa xong đầu tiên chỉ hiện lúc hover.
  - **⏸ là dừng:** timer dừng và lưu một bản ghi thời gian (dưới 5 phút thì không lưu, FR-TT-14), không mở Tập trung. Bản ghi đã lưu sửa được qua ô Thực tế.
  - **Timebox:** ▶ tạo hoặc dời một timebox đã đặt về bây giờ; ⏸ không cắt timebox; xong việc thì timebox đang diễn ra kết thúc lúc đó; ▶ ở việc khác thì nó kết thúc đúng ở đầu timebox của việc mới. Các thay đổi này không đổi Kế hoạch ([`bang-va-lich.md`](bang-va-lich.md) mục 3.14, FR-BL-31, 32).
- **Hover:** cả dòng đổi nền. Ở chỗ trống hiện icon lịch (chọn ngày hoặc ngăn Lưu trữ, như chip Ngày), cờ (Ưu tiên), mục tiêu (dropdown để gắn).
- **Bấm trên dòng:**
  - mục tiêu đã gắn: mở popup chi tiết mục tiêu;
  - channel: mở dropdown channel;
  - Kế hoạch: mở dropdown 5p–8g;
  - Thực tế: mở dropdown Thực tế (mục 3.6);
  - bất kỳ chỗ nào khác (trừ ô xong và các nút trên): mở Chi tiết việc.

## 4. Checklist nghiệm thu

- [ ] **NT-VIEC-01** Thêm được một việc ở mọi chỗ bằng cùng một popup, chỉ cần gõ tiêu đề; ngày, mục tiêu và vị trí mặc định đúng theo chỗ bấm.
- [ ] **NT-VIEC-02** Thêm được việc bằng phím tắt toàn cục hoặc menu khay khi app đang ẩn; việc vào Drift.
- [ ] **NT-VIEC-03** Xem và sửa mọi thuộc tính trong Chi tiết việc, mỗi thay đổi tự lưu.
- [ ] **NT-VIEC-04** Priority luôn có, mặc định Trung bình; Kế hoạch luôn có, mặc định 30 phút hoặc theo việc trùng tiêu đề, chọn từ 5 phút tới 8 giờ và đi theo timebox; hạn chót có hoặc không có giờ và quá hạn đúng lúc.
- [ ] **NT-VIEC-05** Hoàn thành, bỏ hoàn thành, đổi ngày dự định và cho vào Drift đúng vòng đời #7 và quy tắc ngày đã qua của #16.
- [ ] **NT-VIEC-06** Mỗi việc có danh sách subtask một cấp.
- [ ] **NT-VIEC-07** Nhập tay được thời gian thực tế mà không làm sai số liệu của ngày.
- [ ] **NT-VIEC-08** Bật lặp với sáu loại quy tắc; các lần được sinh đúng ngày, không trùng, không sinh bù.
- [ ] **NT-VIEC-09** Series có giờ cố định thì mỗi lần có timebox đúng giờ.
- [ ] **NT-VIEC-10** Sửa một lần không đụng tới series; sửa series và dừng lặp chỉ đổi các lần từ ngày mai.
- [ ] **NT-VIEC-11** Một lần lặp bỏ được, dời được, xong sớm được, khôi phục được, và không bao giờ vào Drift.
- [ ] **NT-VIEC-12** Nhân bản được một việc.
- [ ] **NT-VIEC-13** Việc xoá vào thùng rác 30 ngày, khôi phục về đúng trạng thái cũ, rồi tự được dọn.
- [ ] **NT-VIEC-14** Hoàn tác được thao tác vừa làm bằng toast hoặc Ctrl+Z.
- [ ] **NT-VIEC-15** Mỗi việc có nhật ký hoạt động đọc được.
- [ ] **NT-VIEC-16** Quản lý được channel và màu của nó ở Cài đặt; việc mới tự nhận đúng channel.
- [ ] **NT-VIEC-17** Tìm được việc theo tiêu đề và lọc theo channel, ưu tiên, ngày.
- [ ] **NT-VIEC-18** Làm các thao tác chính bằng phím tắt và xem được bảng phím tắt.
- [ ] **NT-VIEC-19** Dòng việc cho biết đủ thông tin chính mà không tạo cảm giác tội lỗi, và làm được các thao tác thường dùng ngay trên dòng.
- [ ] **NT-VIEC-20** Bắt đầu và dừng được timer ngay trên dòng việc; timer dừng và lưu bản ghi khi người dùng dừng, chuyển sang việc khác, hoặc khi việc đang làm rời khỏi hôm nay.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

FR thêm ở #15 đánh số tiếp từ FR-VIEC-70 và đặt trong mục theo chủ đề; số cũ giữ nguyên.

### Thêm việc

**FR-VIEC-01** Popup Thêm việc gồm ô tiêu đề và đúng năm chip: Ngày, Kế hoạch, Channel, Mục tiêu, Ưu tiên. Không có hạn chót, ghi chú, subtask, lặp lại hay menu ⋯. Mọi điểm vào (nút thêm việc ở các màn và tab, phím N, cửa sổ Thêm việc nhanh) mở cùng một popup.
Truy về: NT-VIEC-01

**FR-VIEC-02** Tiêu đề là một dòng, được cắt khoảng trắng hai đầu, dài 1–200 ký tự. Tiêu đề rỗng thì không lưu: Enter ở popup Thêm việc không làm gì; ở Chi tiết việc, rời trường thì app trả lại tiêu đề cũ.
Truy về: NT-VIEC-01

**FR-VIEC-03** Ngày mặc định của popup Thêm việc theo bảng ở mục 3.1. Thêm từ Lịch sau khi kéo một khoảng giờ thì lưu việc kèm một timebox đã đặt đúng khoảng đó và Kế hoạch bằng độ dài khoảng đó; bấm vào giờ trống theo FR-BL-25. Ở ngày đã qua, popup Thêm việc không mở với ngày đó: `+ Thêm việc` bị disable, phím N, kéo khoảng giờ và bấm giờ trống không có tác dụng (FR-BL-11; #16, ADR-0019, thay "cột ngày đã qua thì mặc định hôm nay").
Truy về: NT-VIEC-01

**FR-VIEC-04** Dropdown mục tiêu liệt kê ba nhóm theo thứ tự Đang thực hiện, Mới tạo, Đã hoàn thành, rồi "Bỏ chọn". Chọn một mục tiêu Đã hoàn thành thì mục tiêu đó mở lại khi lưu. Mặc định trống, trừ khi thêm từ popup chi tiết mục tiêu thì mặc định là mục tiêu đó và channel mặc định là channel của mục tiêu (#14, thay quy tắc "chỉ mục tiêu chưa hoàn thành").
Truy về: NT-VIEC-01

**FR-VIEC-05** Trong popup Thêm việc: Enter lưu rồi đóng; Ctrl+Enter lưu rồi để popup trống, chip Ngày giữ nguyên, các chip khác về mặc định; Esc đóng ngay nếu chưa gõ gì và chưa đổi chip, ngược lại hỏi "Bỏ việc đang viết?" trước khi đóng mà không lưu.
Truy về: NT-VIEC-01

**FR-VIEC-06** Việc mới (từ popup, Thêm việc nhanh, agent, nhân bản ngoại trừ vị trí ở FR-VIEC-48, lần do series sinh) nằm cuối nhóm việc chưa xong của ngày dự định, hoặc cuối Drift.
Truy về: NT-VIEC-01

**FR-VIEC-07** Phím tắt toàn cục (mặc định Ctrl+Alt+N, đổi được ở Cài đặt › Windows) và mục "Thêm việc nhanh" ở menu khay mở popup Thêm việc trong cửa sổ Thêm việc nhanh, kể cả khi app thu nhỏ hay ẩn ở khay. Chip Ngày mặc định là Drift. Enter lưu, đóng cửa sổ, giữ app ở trạng thái trước đó, không hiện toast. Vị trí, lớp, focus, bấm ra ngoài giữ nội dung và đổi phím theo FR-WIN-16 đến 31.
Truy về: NT-VIEC-02

### Thuộc tính

**FR-VIEC-08** Mọi việc luôn có đúng một trong bốn mức Gấp, Cao, Trung bình, Thấp. Việc mới có mức Trung bình với mọi nguồn tạo; lần do series sinh lấy mức của mẫu. Dropdown ưu tiên không có "Bỏ chọn".
Truy về: NT-VIEC-04

**FR-VIEC-09** Mọi việc luôn có Kế hoạch. Kế hoạch chọn từ dropdown 5p, 10p, 15p, 20p, 30p, 45p, 1g, 1g30, 2g, 2g30, 3g, 4g, 5g, 6g, 7g, 8g; không có "Bỏ chọn", không có ô nhập tay (#15, thay lựa chọn "trống"). Hiện dạng "45p", "1g30". Kế hoạch đang là số lẻ (FR-VIEC-71) thì dropdown hiện giá trị đó ở đầu.
Truy về: NT-VIEC-04

**FR-VIEC-70** Việc mới có Kế hoạch 30 phút với mọi nguồn tạo, kể cả Thêm việc nhanh và việc agent tạo khi agent không đặt Kế hoạch. Trong popup Thêm việc, tiêu đề trùng hẳn với tiêu đề một việc chưa bị xoá (quy tắc so khớp như bước 1 của channel tự chọn, nhiều việc trùng thì lấy việc tạo gần nhất) thì chip Kế hoạch lấy Kế hoạch của việc đó, trừ khi người dùng đã tự đổi chip trong popup đang mở. Tiêu đề hết trùng thì chip về 30 phút, nếu người dùng chưa tự đổi chip. Ngoại lệ: lần do series sinh lấy Kế hoạch của mẫu; việc "Lên kế hoạch cho «M»" là 15 phút (#14); thêm từ Lịch sau khi kéo một khoảng giờ thì Kế hoạch bằng độ dài khoảng đó (FR-VIEC-03), thắng quy tắc tiêu đề trùng (#15).
Truy về: NT-VIEC-04

**FR-VIEC-71** Người dùng co hoặc kéo dài một timebox trong app thì Kế hoạch của việc thành tổng độ dài mọi timebox của việc, kể cả timebox đã qua, làm tròn tới bậc 5 phút gần nhất, trong khoảng 5 phút–8 giờ; timebox vẫn dài hơn 8 giờ được. Đổi Kế hoạch chỉ chỉnh timebox khi việc có đúng một timebox và timebox đó chưa bắt đầu: giờ kết thúc thành giờ bắt đầu cộng Kế hoạch; ngoài ra timebox giữ nguyên. Đổi giờ sự kiện bên Google thì Kế hoạch không đổi (#15). "Timebox" ở đây là timebox đã đặt. Ngoại lệ: hệ thống cắt, gỡ, dời hay kéo dài timebox khi xong việc, khi bấm ▶ (trên việc này hay ở một việc khác) hay khi timer chạy quá giờ hoặc tự dừng thì Kế hoạch không đổi (FR-BL-31, 32; FR-TT-18, 19); gỡ timebox bằng Delete cũng không đổi Kế hoạch (FR-BL-27). Người dùng co mép dưới một timebox tạm thì Kế hoạch thành độ dài mới, bậc 5 phút, 5 phút–8 giờ (FR-BL-30) (#16, ADR-0018).
Truy về: NT-VIEC-04

**FR-VIEC-10** Hạn chót gồm ngày và giờ tuỳ chọn. Có giờ thì lưu thời điểm; chỉ có ngày thì lưu ngày làm việc, và việc chưa xong thành quá hạn lúc 00:00 của ngày lịch hôm sau theo timezone hiện tại. Chọn được ngày đã qua. Đổi timezone không đổi ngày của hạn chót chỉ có ngày (#16, ADR-0017; thay "mốc đầu ngày").
Truy về: NT-VIEC-04

**FR-VIEC-11** Hạn chót sớm hơn ngày dự định vẫn lưu được, kèm cảnh báo nhẹ ngay trong popup.
Truy về: NT-VIEC-04

**FR-VIEC-12** Ô chọn ngày dự định không cho chọn ngày đã qua và có lựa chọn Drift kèm sáu ngăn; không chọn ngăn thì vào Nháp (#13). Việc dở giữ ngày cũ cho tới khi người dùng đổi. Người dùng chỉ đưa được việc vào một ngày đã qua bằng kéo thả, và việc thành Hoàn thành ở ngày đó (FR-BL-12).
Truy về: NT-VIEC-05

### Chi tiết việc

**FR-VIEC-13** Popup Chi tiết việc có bố cục như mục 3.3: header gồm channel, ưu tiên, cụm ngày dự định (kèm giờ timebox đã đặt; giờ tạm chỉ hiện trên lịch, FR-BL-29) và hạn chót, nút + Bước, menu ⋯, nút đóng; body gồm dòng mục tiêu và dòng lặp (ẩn khi không có), ô xong và tiêu đề, nút Bắt đầu, Kế hoạch và Thực tế (việc ở Drift không có Bắt đầu và Thực tế, #13), subtask (ẩn khi không có; mỗi dòng có Thực tế, Kế hoạch và ▶ khi hover, FR-VIEC-76), ghi chú, lịch sử. Không có mục Bản ghi riêng (#17). Cùng một popup ở mọi điểm vào.
Truy về: NT-VIEC-03

**FR-VIEC-14** Chi tiết việc không có nút Lưu. Mỗi trường lưu khi rời khỏi trường; ghi chú lưu sau khi ngừng gõ 1 giây. Đóng popup không làm mất thay đổi nào đã gõ.
Truy về: NT-VIEC-03

**FR-VIEC-15** Ghi chú là textarea văn bản thuần, tối đa 10.000 ký tự, tự cao theo nội dung. Link trong ghi chú bấm được và mở trình duyệt mặc định.
Truy về: NT-VIEC-03

**FR-VIEC-16** Menu ⋯ gồm: Lặp lại… (hoặc ba mục series với một lần của series đang lặp), Đặt mục tiêu (hoặc Đổi mục tiêu và Bỏ mục tiêu), Nhân bản, Chuyển vào thùng rác. Đặt và Đổi mục tiêu dùng cùng danh sách ba nhóm như FR-VIEC-04. Bấm dòng mục tiêu thì popup chi tiết mục tiêu thay chỗ popup này, nút lùi của chuột hoặc Alt+← quay lại (ADR-0005, #14); bấm Bắt đầu thì mở màn Tập trung với việc này.
Truy về: NT-VIEC-03

**FR-VIEC-17** Việc trong thùng rác mở Chi tiết việc ở chế độ chỉ đọc: không trường nào sửa được, menu ⋯ ẩn, có nút Khôi phục.
Truy về: NT-VIEC-13

### Vòng đời

**FR-VIEC-18** Xong một việc thì ngày dự định thành ngày làm việc lúc bấm xong, kể cả việc dở, việc ở ngày tương lai, việc trong Drift. Ngoại lệ: việc thả vào một ngày đã qua thành Hoàn thành ở ngày đó, với thời điểm hoàn thành theo FR-BL-12 (cuối timebox nếu thả vào một giờ, 23:59 nếu thả vào danh sách) (#16, ADR-0019). Bỏ hoàn thành thì việc về Đã xếp ở ngày đó; ngày đó đã qua thì việc là việc dở.
Truy về: NT-VIEC-05

**FR-VIEC-19** Việc Hoàn thành không đổi được ngày dự định bằng chip hay phím: chip ngày khoá, phím T và D không có tác dụng. Các trường khác vẫn sửa được. Kéo thì đổi được ngày, theo FR-BL-13: kéo sang một ngày đã qua khác thì việc vẫn Hoàn thành, ở ngày mới; kéo sang hôm nay hay một ngày tương lai thì việc thành chưa xong ở ngày đó (#16, ADR-0019; thay "kéo sang ngày khác không có tác dụng").
Truy về: NT-VIEC-05

**FR-VIEC-20** Đổi ngày dự định hoặc cho vào Drift thì timebox đã đặt chưa diễn ra của việc bị gỡ kèm sự kiện trên Google; timebox đã qua giữ lại (#7). Timebox tạm không phải dữ liệu nên không có gì để gỡ; hàng tạm tính lại (#16, ADR-0018).
Truy về: NT-VIEC-05

**FR-VIEC-21** Việc đang chạy timer thì timer dừng và lưu một bản ghi thời gian khi việc xong, dời sang ngày khác, vào Drift, vào thùng rác, bị bỏ lần này, khi người dùng bấm ⏸, hoặc khi người dùng bấm ▶ ở một việc khác; chọn việc khác ở lịch mép phải của màn Tập trung thì timer không dừng (FR-TT-32). Xong hay xoá subtask đang chạy cũng dừng timer (FR-TT-09, 11). Lần chạy dưới 5 phút không thành bản ghi (FR-TT-14). Bấm ▶ ở một việc khác thì việc cũ dừng và lưu bản ghi, rồi màn Tập trung mở với việc mới; không hỏi xác nhận, không có toast. Không có trạng thái tạm dừng: chạy lại là một timer mới với bản ghi mới (#15). Xếp việc vào hôm nay hay sửa trường khác thì timer không dừng. Timer còn tự dừng theo FR-TT-18, 19 (#17).
Truy về: NT-VIEC-20

### Subtask

**FR-VIEC-22** Mỗi việc có tối đa 100 subtask một cấp, tiêu đề 1–200 ký tự. Thêm bằng nút + Bước hoặc "+ Thêm bước"; Enter trong một subtask thêm subtask mới ngay dưới; sửa tại chỗ; kéo để đổi thứ tự. Khối subtask ẩn khi việc chưa có subtask. Dòng việc hiện số đếm đã xong / tổng.
Truy về: NT-VIEC-06

**FR-VIEC-23** Xong hết subtask không tự xong việc; xong hay bỏ xong việc không đổi trạng thái subtask.
Truy về: NT-VIEC-06

**FR-VIEC-24** Xoá subtask không hỏi, không hiện ở thùng rác, hoàn tác được bằng Ctrl+Z. Subtask bị xoá gắn `deleted_at`. Bản ghi thời gian của nó giữ lại, thành bản ghi ở mức việc (ADR-0021).
Truy về: NT-VIEC-06

### Thời gian thực tế

**FR-VIEC-25** Ô Thực tế hiện tổng mọi bản ghi thời gian của việc, kể cả bản ghi gắn subtask (FR-TT-12); chưa có bản ghi nào thì hiện `--:--`. Các số tổng kết của nhóm khác lấy Kế hoạch khi việc đã xong mà chưa có bản ghi, và tính 0 khi việc chưa xong mà chưa có bản ghi (#14).
Truy về: NT-VIEC-07

**FR-VIEC-26** Bấm Thực tế mở dropdown Thực tế theo FR-TT-20: các mức 5p–8g (mức nhỏ hơn hoặc bằng Thực tế hiện tại bị mờ), 3 bản ghi gần nhất, "Sửa bản ghi…"; không có Clear. Chọn một mức thì Thực tế thành mức đó theo FR-TT-21 (#17; thay Clear và quy tắc "thay mọi bản ghi nhập tay bằng mức đó trừ tổng timer" của #12).
Truy về: NT-VIEC-07

**FR-VIEC-27** Bản ghi nhập tay từ dropdown Thực tế kết thúc lúc bây giờ; việc ở ngày đã qua thì kết thúc 23:59 ngày dự định; việc ở ngày tương lai thì bản ghi ở hôm nay (FR-TT-21). Việc ở Drift không có ô Thực tế (#13, #17).
Truy về: NT-VIEC-07

### Lặp lại

**FR-VIEC-28** Lặp lại chỉ bật được từ Chi tiết việc › ⋯ › Lặp lại…. Phần cài đặt lặp có sáu loại quy tắc và các dropdown như bảng ở mục 3.7, "Mỗi N" từ 1 tới 12, ô "Vào lúc" tuỳ chọn, nút Lưu và Huỷ. Loại mặc định là Mỗi ngày, mỗi 1 ngày; thứ, ngày trong tháng và ngày trong năm chọn sẵn theo ngày dự định của việc.
Truy về: NT-VIEC-08

**FR-VIEC-29** Lưu cài đặt lặp thì việc thành lần đầu của series, ngày gốc là ngày dự định, kể cả khi ngày đó không khớp quy tắc hay đã qua. Việc trong Drift thì app hỏi ngày bắt đầu (mặc định hôm nay) và dùng nó làm ngày dự định và ngày gốc. Việc Hoàn thành không bật lặp được.
Truy về: NT-VIEC-08

**FR-VIEC-30** Mẫu của series chép tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority và subtask (đều chưa xong) của việc lúc bật lặp. Mẫu không có hạn chót; lần mới không có hạn chót.
Truy về: NT-VIEC-08

**FR-VIEC-31** Ngày gốc tính theo quy tắc: ngày 29–31 rơi vào ngày cuối của tháng ngắn; 29/2 rơi vào 28/2 năm không nhuận; "thứ n" và "cuối cùng" tính trong tháng; "Các ngày trong lịch làm việc" theo lịch làm việc hiện tại; "Mỗi N" đếm từ ngày gốc của lần đầu.
Truy về: NT-VIEC-08

**FR-VIEC-32** App sinh lần thật cho mọi ngày gốc từ hôm nay tới hết 14 ngày sau hôm nay, trừ ngày ngoại lệ và ngày gốc đã có lần. Sinh khi mở app, lúc sang ngày mới (00:00), và ngay sau mỗi thao tác bật lặp hay sửa series. Không sinh cho ngày đã qua. Chạy lại cho cùng kết quả; mỗi (series, ngày gốc) có nhiều nhất một lần (CLD-09). (#16, ADR-0017; thay "khi qua mốc đầu ngày".)
Truy về: NT-VIEC-08

**FR-VIEC-33** Ngày gốc xa hơn 14 ngày sau hôm nay hiện là lần dự kiến. Cách hiện và cách sinh lần dự kiến theo FR-BL-38: hiện giống hệt lần đã sinh, thao tác lên nó (kể cả mở Chi tiết việc) thì app sinh ngay lần đó (ghi chú 04/12/2026 ở ADR-0010) (#16; thay "mờ, không bấm được, không tính vào tổng").
Truy về: NT-VIEC-08

**FR-VIEC-34** Dòng việc của một lần lặp có biểu tượng lặp. Chi tiết việc của một lần có dòng quy tắc kèm giờ "Vào lúc" nếu có; bấm thì mở phần cài đặt lặp. Lần của series đã dừng hiện "Đã dừng lặp".
Truy về: NT-VIEC-08

**FR-VIEC-35** Series có "Vào lúc" thì mỗi lần được sinh kèm một timebox đã đặt ở ngày gốc vào giờ đó, độ dài bằng thời lượng của mẫu, kể cả khi trùng giờ bận; timebox này ghi lên Google như mọi timebox đã đặt. Lúc bật lặp, lần đầu cũng nhận timebox nếu chưa có timebox đã đặt và giờ đó ở ngày gốc chưa qua. Giờ cố định quy ra thời điểm lúc sinh lần, theo timezone hiện tại và luật giờ của ngày gốc; đổi timezone sau đó không dời timebox đã sinh. Lần dự kiến của series có "Vào lúc" vẽ thành block đặc ở giờ đó, nhưng không lưu và không ghi lên Google cho tới khi được sinh (FR-BL-38) (#16, ADR-0018).
Truy về: NT-VIEC-09

**FR-VIEC-36** Đổi hoặc bỏ "Vào lúc" thì timebox của các lần chưa xong có ngày gốc từ ngày mai dời sang giờ mới hoặc bị gỡ. Lần đã dời sang ngày khác không đổi.
Truy về: NT-VIEC-09

**FR-VIEC-37** Sửa trực tiếp một lần chỉ đổi lần đó, không hỏi phạm vi, không đổi mẫu. Lần đó được đánh dấu đã sửa riêng; dời lần đó cũng đánh dấu đã dời.
Truy về: NT-VIEC-10

**FR-VIEC-38** Menu ⋯ của một lần thuộc series đang lặp có ba mục: Đổi quy tắc lặp, Cập nhật mọi lần chưa xong theo việc này, Dừng lặp. Mọi mục chỉ tác động lên các lần chưa xong có ngày gốc từ ngày mai trở đi, và có toast Hoàn tác.
Truy về: NT-VIEC-10

**FR-VIEC-39** "Cập nhật mọi lần chưa xong theo việc này" chép tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority và subtask (kèm Kế hoạch của subtask) của lần đang mở vào mẫu và vào mọi lần trong phạm vi, ghi đè cả lần đã sửa riêng.
Truy về: NT-VIEC-10

**FR-VIEC-40** Đổi quy tắc lặp, trong phạm vi: lần chưa ai đụng tới mà ngày gốc không khớp quy tắc mới bị bỏ (gắn `deleted_at`, không vào thùng rác); lần đã sửa riêng hoặc đã dời mà ngày gốc vẫn khớp được giữ trong series; lần đã sửa riêng hoặc đã dời mà ngày gốc không khớp được tách thành việc thường, ngày gốc đó thành ngày ngoại lệ, nhật ký ghi "Tách khỏi việc lặp"; rồi app sinh lần cho các ngày gốc mới.
Truy về: NT-VIEC-10

**FR-VIEC-41** (bỏ) Bản 1.0 không đổi được lịch làm việc: ngày làm việc cố định Thứ Hai–Thứ Sáu (#74). Trước đây: đổi lịch làm việc thì mọi series "Các ngày trong lịch làm việc" được xử lý như FR-VIEC-40 theo lịch mới, phạm vi từ ngày mai.
Truy về: NT-VIEC-10

**FR-VIEC-42** Dừng lặp: trong phạm vi, lần chưa ai đụng tới bị bỏ, lần đã sửa riêng hoặc đã dời tách thành việc thường; lần hôm nay và các lần trước đó giữ nguyên trong series đã dừng. Series đã dừng không sinh thêm lần, không bật lại được. "Lặp lại…" trên một lần của series đã dừng tạo series mới với lần đó làm lần đầu.
Truy về: NT-VIEC-10

### Một lần lặp

**FR-VIEC-43** Bỏ lần này và chuyển một lần vào thùng rác là cùng một thao tác: lần đó vào thùng rác, ngày gốc thành ngày ngoại lệ. Xoá lần đầu không dừng series. Với một lần lặp, mọi lựa chọn cho vào Drift (menu, phím D) được thay bằng Bỏ lần này (#15 bỏ khu Cần xử lý).
Truy về: NT-VIEC-11

**FR-VIEC-44** Một lần lặp không bao giờ chuyển sang trạng thái Drift. Logic nghiệp vụ từ chối mọi đường: kéo vào màn hoặc tab Lưu trữ (không nhận, không có thay đổi), tool MCP (trả lỗi `instance_not_in_drift`); chip Ngày và icon lịch trên dòng việc của một lần không có lựa chọn Lưu trữ. Giao diện không có thao tác đưa hàng loạt vào Drift (#15).
Truy về: NT-VIEC-11

**FR-VIEC-45** Dời một lần giữ nguyên ngày gốc. Dời vào ngày đã có lần khác của cùng series vẫn được, kèm cảnh báo.
Truy về: NT-VIEC-11

**FR-VIEC-46** Xong một lần ở ngày tương lai thì ngày dự định thành hôm nay, ngày gốc giữ nguyên, và series không sinh lại lần cho ngày gốc đó.
Truy về: NT-VIEC-11

**FR-VIEC-47** Khôi phục một lần lặp từ thùng rác trả lần đó về đúng như trước khi xoá, giữ series và ngày gốc, dù series đã dừng hay đã đổi quy tắc. Ngày ngoại lệ vẫn giữ.
Truy về: NT-VIEC-11

### Nhân bản

**FR-VIEC-48** Nhân bản (⋯ › Nhân bản, Ctrl+D) tạo một việc chưa xong, chép tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority, hạn chót và subtask (đều chưa xong, kèm Kế hoạch của subtask, ADR-0021); không chép timebox, bản ghi thời gian, nhật ký, series. Bản sao giữ ngày dự định hoặc Drift của bản gốc, trừ bản gốc Hoàn thành ở ngày đã qua thì bản sao vào hôm nay. Bản sao nằm ngay dưới bản gốc, popup không mở, có toast Hoàn tác, nhật ký của bản sao ghi "Nhân bản từ «tiêu đề»".
Truy về: NT-VIEC-12

### Xoá và thùng rác

**FR-VIEC-49** Chuyển vào thùng rác (⋯, phím Delete) không hỏi xác nhận, có toast Hoàn tác, lưu "trạng thái trước khi xoá", xoá sự kiện Google của các timebox nhưng giữ timebox trong dữ liệu. Timer đang chạy của việc dừng và lưu bản ghi trước.
Truy về: NT-VIEC-13

**FR-VIEC-50** Mục Thùng rác trong Cài đặt (FR-CD-19) liệt kê việc Đã xoá, mới xoá ở trên; mỗi dòng có tiêu đề, channel, ngày xoá, số ngày còn lại trước khi bị dọn, nút Khôi phục. Có trạng thái trống. Không có thao tác xoá vĩnh viễn.
Truy về: NT-VIEC-13

**FR-VIEC-51** Khôi phục đưa việc về đúng trạng thái trước khi xoá; ngày dự định đã qua thì việc là việc dở. Timebox chưa diễn ra được ghi lại lên Google; timebox đã qua giữ nguyên.
Truy về: NT-VIEC-13

**FR-VIEC-52** Mọi bản ghi có `deleted_at` quá 30 ngày bị xoá hẳn: việc, subtask, lần bị bỏ, việc bị hoàn tác lúc tạo. Bước dọn chạy khi mở app và lúc sang ngày mới (00:00), chạy lại cho cùng kết quả (#16, ADR-0017; thay "khi qua mốc đầu ngày").
Truy về: NT-VIEC-13

### Hoàn tác

**FR-VIEC-53** Toast có nút Hoàn tác hiện 6 giây sau các thao tác liệt kê ở mục 3.10, kể cả khôi phục từ thùng rác (#127). Xong, bỏ xong, sửa thuộc tính nhỏ và tạo việc không có toast (#14). Bấm Hoàn tác đưa dữ liệu về như trước thao tác, kể cả timebox và sự kiện Google liên quan.
Truy về: NT-VIEC-14

**FR-VIEC-54** Ctrl+Z (con trỏ không ở ô nhập) hoàn tác thao tác gần nhất trong lịch sử, lùi tối đa 20 thao tác, gồm thao tác có toast, xong và bỏ xong, sửa thuộc tính, tạo việc (kể cả từ cửa sổ Thêm việc nhanh), thao tác subtask, và kéo đổi chỗ hay Alt+↑ ↓ trong một danh sách hoặc một ngăn (#116). Không có làm lại. Trong ô nhập, Ctrl+Z chỉ hoàn tác chữ. Hoàn tác tạo việc thì việc gắn `deleted_at`, không hiện ở thùng rác. Lịch sử chỉ gồm thao tác của người dùng; thay đổi của agent hoàn tác ở khối Đã thay đổi (FR-AG-34, #18).
Truy về: NT-VIEC-14

**FR-VIEC-55** Lịch sử Hoàn tác chỉ nằm trong bộ nhớ: còn khi cửa sổ ẩn xuống khay, mất khi thoát hẳn app.
Truy về: NT-VIEC-14

**FR-VIEC-56** Thay đổi do hệ thống (trôi vào Drift, sinh lần, purge, thay đổi từ Google) không vào lịch sử Hoàn tác. Nếu việc đã bị hệ thống, Google hay agent đổi sau một thao tác, Ctrl+Z tới thao tác đó không hoàn tác mà báo "Việc đã thay đổi sau thao tác này" và bỏ mục đó khỏi lịch sử.
Truy về: NT-VIEC-14

### Nhật ký hoạt động

**FR-VIEC-57** Nhật ký hoạt động ghi các thay đổi liệt kê ở mục 3.11, mỗi dòng kèm thời điểm, tác nhân, giá trị trước và sau. Sửa ghi chú chỉ ghi "Sửa ghi chú". Subtask và thứ tự không được ghi. Nhật ký chỉ thêm, không sửa.
Truy về: NT-VIEC-15

**FR-VIEC-58** Các lần sửa cùng một trường của cùng một việc, cùng một tác nhân, cách nhau không quá 2 phút kể từ dòng đầu, gộp thành một dòng giữ giá trị trước của lần đầu và giá trị sau của lần cuối.
Truy về: NT-VIEC-15

**FR-VIEC-59** Nhật ký hiện dưới đường kẻ cuối Chi tiết việc, mới nhất ở trên, 20 dòng đầu, "Xem thêm" tải tiếp 20 dòng. Thời gian là "HH:mm" nếu trong hôm nay, "dd/MM HH:mm" nếu khác ngày. Mỗi dòng có biểu tượng tác nhân.
Truy về: NT-VIEC-15

### Channel

**FR-VIEC-60** Channel của việc mới được tự chọn theo ba bước ở mục 3.1, kể cả việc agent tạo mà không chọn channel ([ADR-0033](../../adr/0033-hop-dong-mcp-local-tool-theo-viec-ghi-hang-loat.md)). Người dùng đã tự chọn channel trong popup đang mở thì app không chọn đè.
Truy về: NT-VIEC-16

**FR-VIEC-61** Dropdown channel chỉ để chọn: liệt kê channel theo thứ tự, mỗi channel kèm chấm màu; cuối dropdown có mục "Quản lý channel" mở Cài đặt › Channel. Không tạo channel từ dropdown. Bấm "Quản lý channel" trong popup Thêm việc thì app không hỏi gì, sang Cài đặt › Channel ngay và xoá nội dung đang viết; quay lại bằng nút lùi của chuột hoặc Alt+← thì về màn trước với popup Thêm việc mở lại, trống. Bấm từ Chi tiết việc thì sang Cài đặt ngay, chuỗi popup đóng (#15, thay "Tạo channel «X»" và popup Quản lý channel). Bấm trong cửa sổ Thêm việc nhanh thì cửa sổ đóng, nội dung đang viết bị xoá, cửa sổ app mở ở Cài đặt › Channel, không có đường quay lại cửa sổ nhanh (suy ra ở #15, đã duyệt ở #46).
Truy về: NT-VIEC-16

**FR-VIEC-62** Mục Channel trong Cài đặt cho thêm, đổi tên, đổi màu, kéo sắp thứ tự. Tên duy nhất không phân biệt hoa thường, 1–40 ký tự. Channel không có loại. Không có popup Quản lý channel riêng (#15, ADR-0016).
Truy về: NT-VIEC-16

**FR-VIEC-74** Mỗi channel có một màu chọn từ bảng 12 màu cố định (xám là một màu); không có ô chọn màu tự do; hai channel được trùng màu khi người dùng tự chọn. Channel mới nhận màu đầu tiên chưa channel nào dùng theo thứ tự bảng, xám đứng đầu; hết màu thì quay vòng. Màu hiện ở dấu `#` trước tên channel (chữ tên xám), chấm màu ở dropdown và bộ lọc channel, block và badge timebox trên lịch, vạch màu ở card và popup mục tiêu. Đổi màu thì mọi chỗ đổi theo, Ctrl+Z hoàn tác được. Sự kiện ghi lên Google không mang màu. Màu là dữ liệu của hồ sơ, có trong file xuất (#15, ADR-0016).
Truy về: NT-VIEC-16

**FR-VIEC-63** Xoá channel (ở Cài đặt › Channel) có dialog xác nhận. Channel còn việc, mẫu series hay mục tiêu ở bất kỳ trạng thái nào thì người dùng phải chọn channel nhận, và mọi việc, mẫu series, mục tiêu chuyển sang đó (#14). Channel cuối cùng không xoá được.
Truy về: NT-VIEC-16

### Tìm kiếm

**FR-VIEC-64** Tab Tìm kiếm (Ctrl+F mở tab và đặt con trỏ vào ô tìm) tìm ngay khi gõ, chỉ trong tiêu đề, không phân biệt hoa thường và dấu, "đ" khớp "d". Phạm vi là việc Đã xếp, Drift, Hoàn thành; không gồm việc đã xoá.
Truy về: NT-VIEC-17

**FR-VIEC-65** Bộ lọc gồm channel (nhiều), ưu tiên (nhiều), ngày dự định (Mọi lúc, Hôm nay, Tuần này, Tuần sau, Đã qua, Chưa xếp ngày, khoảng ngày) và "Ẩn việc đã xong". Đã lọc mà chưa gõ thì vẫn liệt kê theo bộ lọc; chưa gõ và chưa lọc thì tab trống.
Truy về: NT-VIEC-17

**FR-VIEC-66** Kết quả xếp: việc chưa xong có ngày dự định (gần hôm nay nhất ở trên), rồi Drift, rồi Hoàn thành (mới xong nhất ở trên); tối đa 50; có trạng thái không có kết quả. Bấm một kết quả thì mở Chi tiết việc.
Truy về: NT-VIEC-17

### Phím tắt

**FR-VIEC-67** Các phím ở bảng mục 3.14 hoạt động như mô tả. Phím một chữ không có tác dụng khi con trỏ ở ô nhập. Phím trong app không đổi được.
Truy về: NT-VIEC-18

**FR-VIEC-68** Phím ? mở popup Bảng phím tắt liệt kê mọi phím trong app theo nhóm, kèm ghi chú phím một chữ không chạy khi đang gõ; Esc đóng.
Truy về: NT-VIEC-18

### Dòng việc

**FR-VIEC-69** Dòng việc ở Hôm nay, Bảng, Lưu trữ và Tìm kiếm có các cột theo thứ tự: ô xong, tiêu đề, Ưu tiên, Mục tiêu, `#`Channel, ▶, Kế hoạch, Thực tế. Ưu tiên ẩn khi là Trung bình (mức khác có màu nhấn theo mức); Mục tiêu ẩn khi chưa gắn; Thực tế ẩn khi chưa có bản ghi; Channel và Kế hoạch luôn hiện. Cạnh tiêu đề, khi có: giờ timebox đã đặt (giờ tạm chỉ hiện trên lịch, FR-BL-29; #16), biểu tượng lặp, số subtask, tag hạn chót. Hạn chót đã qua hiện tag "Quá hạn"; hạn chót hôm nay chưa qua hiện `Hạn <giờ>`, hoặc `Hạn hôm nay` nếu hạn chỉ có ngày, không có màu nhấn; hạn chót ở một ngày sau hôm nay hiện `Hạn <dd/MM>`, không có màu nhấn; không gạch đỏ, không nhãn đếm ngày bị hoãn. Dòng việc không có vạch màu; màu channel chỉ ở dấu `#`, chữ tên channel xám. Ngoài màn và tab Lưu trữ, việc ở Drift hiện nhãn "Lưu trữ · <ngăn>" (#13). Chỗ hẹp thì design rút bớt cột. Không áp dụng cho popup chi tiết mục tiêu và card ở tab Mục tiêu, nơi dùng dòng việc riêng (#14). (#15, thay vạch màu theo loại channel và quy tắc "hạn chót quá hạn chỉ đổi màu chữ".)
Truy về: NT-VIEC-19

**FR-VIEC-72** Nút ▶ trên dòng việc chạy timer cho việc đó và mở màn Tập trung (FR-TT-01), trừ khi Cài đặt › Tập trung › "Vào màn Tập trung khi bấm ▶" đang tắt (FR-CD-17); phím F làm giống vậy. Esc ở Tập trung thì về màn trước đó, timer vẫn chạy (FR-TT-04). Ở mọi danh sách (Hôm nay kể cả khi xem ngày khác, Bảng, Tìm kiếm, tab Hôm nay ở màn Lưu trữ và màn Lịch), ▶ hiện khi hover ở mọi việc chưa xong không ở Drift; riêng màn Hôm nay khi xem hôm nay, ▶ luôn hiện ở việc chưa xong đầu tiên và ở việc đã có Thực tế. Cột hôm nay của Bảng và tab Hôm nay chỉ hiện ▶ khi hover (FR-BL-06). Không có ▶ ở việc đã xong và việc ở Drift. Bấm ▶, phím F hay nút Bắt đầu trên một việc của ngày khác hôm nay thì việc được xếp vào hôm nay, như việc hiện ké. Việc đang chạy timer thì chỗ ▶ thành ⏸ kèm tổng Thực tế của việc, ⏸ và thời gian là chữ trung tính, không đổ nền màu; màn Hôm nay không có chip việc đang chạy cạnh thứ và ngày (#123), và ▶ của việc chưa xong đầu tiên chỉ hiện khi hover. Bấm ⏸ thì timer dừng và lưu một bản ghi thời gian, không mở Tập trung (#15). Timebox đi theo timer theo FR-BL-31, 32: ▶ tạo timebox đã đặt từ bây giờ hoặc dời timebox đã đặt chưa bắt đầu về bây giờ; ⏸ không cắt timebox (#16).
Truy về: NT-VIEC-20

**FR-VIEC-73** Hover một dòng việc thì cả dòng đổi nền, và ở chỗ trống trên dòng hiện icon lịch (chọn ngày hoặc ngăn Lưu trữ, như chip Ngày), icon cờ (Ưu tiên) và icon mục tiêu (dropdown để gắn). Bấm mục tiêu đã gắn thì mở popup chi tiết mục tiêu; bấm channel thì mở dropdown channel; bấm Kế hoạch thì mở dropdown 5p–8g; bấm Thực tế thì mở dropdown Thực tế (mục 3.6). Bấm vào chỗ khác trên dòng (trừ ô xong và các nút) thì mở Chi tiết việc (#15).
Truy về: NT-VIEC-19

**FR-VIEC-75** (bỏ) Chuyển sang FR-HN-15 và FR-HN-16 ở [`hom-nay.md`](hom-nay.md) (#46).

**FR-VIEC-76** Mỗi subtask có Kế hoạch tuỳ chọn (mặc định `--:--`, dropdown 5p–8g kèm "Bỏ") và Thực tế (tổng bản ghi gắn nó, `--:--` khi chưa có). Kế hoạch của subtask không cộng vào Kế hoạch của việc. Trong Chi tiết việc, mỗi dòng subtask có ô xong, tiêu đề, Thực tế (dropdown theo FR-TT-20), Kế hoạch và ▶ khi hover; ▶ chạy timer của việc, bản ghi gắn subtask, rồi mở màn Tập trung (FR-TT-01). Việc ở Drift: subtask giữ Kế hoạch, không có Thực tế và ▶ (#17, ADR-0021).
Truy về: NT-VIEC-06

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-VIEC-01 | FR-VIEC-01, 02, 03, 04, 05, 06 |
| NT-VIEC-02 | FR-VIEC-07 |
| NT-VIEC-03 | FR-VIEC-13, 14, 15, 16 |
| NT-VIEC-04 | FR-VIEC-08, 09, 10, 11, 70, 71 |
| NT-VIEC-05 | FR-VIEC-12, 18, 19, 20 |
| NT-VIEC-06 | FR-VIEC-22, 23, 24, 76 |
| NT-VIEC-07 | FR-VIEC-25, 26, 27 |
| NT-VIEC-08 | FR-VIEC-28, 29, 30, 31, 32, 33, 34 |
| NT-VIEC-09 | FR-VIEC-35, 36 |
| NT-VIEC-10 | FR-VIEC-37, 38, 39, 40, 41, 42 |
| NT-VIEC-11 | FR-VIEC-43, 44, 45, 46, 47 |
| NT-VIEC-12 | FR-VIEC-48 |
| NT-VIEC-13 | FR-VIEC-17, 49, 50, 51, 52 |
| NT-VIEC-14 | FR-VIEC-53, 54, 55, 56 |
| NT-VIEC-15 | FR-VIEC-57, 58, 59 |
| NT-VIEC-16 | FR-VIEC-60, 61, 62, 63, 74 |
| NT-VIEC-17 | FR-VIEC-64, 65, 66 |
| NT-VIEC-18 | FR-VIEC-67, 68 |
| NT-VIEC-19 | FR-VIEC-69, 73 |
| NT-VIEC-20 | FR-VIEC-21, 72 |

## 7. Điểm suy ra khi viết

Những điểm #12 chưa nói thẳng, được suy ra khi viết FR. Đã duyệt 03/12/2026 (#31):

- ~~Thêm việc từ cột ngày đã qua trên Bảng thì ngày mặc định là hôm nay (vì ô chọn ngày không cho ngày đã qua).~~ Đã thay bởi ADR-0019 (#16): ở ngày đã qua, `+ Thêm việc` bị disable và phím N không có tác dụng (FR-BL-11, FR-VIEC-03).
- Channel tự chọn khi chưa có việc nào do người dùng tạo: channel đầu danh sách. Nhiều việc trùng tiêu đề: lấy việc tạo gần nhất.
- Ctrl+Enter ở popup Thêm việc giữ chip Ngày, các chip khác về mặc định.
- Tiêu đề bị xoá rỗng trong Chi tiết việc thì trả lại tiêu đề cũ khi rời trường.
- Lúc bật lặp có "Vào lúc", lần đầu cũng nhận timebox nếu giờ đó chưa qua.
- "Mỗi N" đếm từ ngày gốc của lần đầu.
- Enter trong một subtask thêm subtask mới ngay dưới.
- Xoá channel còn việc chuyển cả mẫu series sang channel nhận.

**Đã chốt 03/12/2026 (#31):** đổi timezone thì timebox lập lịch cứng đã sinh giữ nguyên thời điểm ban đầu (07:00 Hà Nội hiện 09:00 Tokyo); chỉ lần sinh sau đó dùng giờ cố định theo timezone mới. TC-XN-11 bước 5 sửa theo.

**Suy ra khi sửa theo #15, đã duyệt ở #15:**

- Màu mặc định của channel mới là màu đầu tiên chưa channel nào dùng, theo thứ tự bảng; xám đứng đầu nên "Công việc" là xám (thay ở #76: "Công việc" cam, "Cá nhân" xám, FR-OB-23); hết màu thì quay vòng; người dùng tự chọn thì được trùng (FR-VIEC-74).
- Bấm ▶, phím F hay nút Bắt đầu trên một việc của ngày khác hôm nay thì việc được xếp vào hôm nay, như việc hiện ké (FR-VIEC-72).
- Việc được xếp ngầm rời khối hiện ké, nằm ngay dưới khối, trừ khi kéo thì nằm theo chỗ thả (FR-HN-15).

- Thêm từ Lịch sau khi kéo một khoảng giờ thì Kế hoạch giữ bằng độ dài khoảng kéo, thắng quy tắc tiêu đề trùng (mục 3.1, FR-VIEC-70).
- Chip Kế hoạch đi theo tiêu đề như channel tự chọn: tiêu đề hết trùng thì về 30 phút, cho tới khi người dùng tự đổi chip (mục 3.1, FR-VIEC-70).
- Một lần lặp: chip Ngày và icon lịch trên dòng việc không có lựa chọn Lưu trữ, theo quy tắc "không bao giờ vào Drift" (mục 3.7, FR-VIEC-44).

Điểm suy ra trước đây "hỏi «Bỏ việc đang viết?» khi bấm «Quản lý channel»" bị bỏ: #15 chốt không hỏi gì, sang Cài đặt ngay (mục 3.1).

FR-VIEC-75 và phần việc hiện ké ở mục 3.15 đã chuyển sang [`hom-nay.md`](hom-nay.md) (#46).

**Suy ra ở #15, đã duyệt ở #46:** "Quản lý channel" trong cửa sổ Thêm việc nhanh đóng cửa sổ, xoá nội dung đang viết và mở cửa sổ app ở Cài đặt › Channel; không có đường quay lại cửa sổ nhanh (mục 3.2, FR-VIEC-61).

**Sửa theo #16 (#51):** bỏ mốc đầu ngày, mọi quy tắc "qua mốc đầu ngày" chạy lúc 00:00 (ADR-0017); "timebox" ở file này là timebox đã đặt, timebox tạm chỉ hiện trên lịch (ADR-0018); ngày đã qua nhận việc thả vào và việc đã xong kéo được sang ngày khác (ADR-0019); lần dự kiến hiện như lần đã sinh (FR-BL-38). Các điểm #16 chưa nói thẳng nằm ở [`bang-va-lich.md`](bang-va-lich.md) mục 7, đã duyệt ở #51.

**Sửa theo #17 (#58):** màn Tập trung nằm trong cửa sổ app, không có nút thoát (mục 3.15, FR-VIEC-72); subtask có Kế hoạch, Thực tế và ▶ (ADR-0021; mục 3.3, 3.5, FR-VIEC-13, 24, 76); bản sao và mẫu series chép Kế hoạch của subtask (mục 3.7, 3.8, FR-VIEC-39, 48); dropdown Thực tế bỏ Clear, chọn mức là đặt thành mức đó (mục 3.6, FR-VIEC-26, 27); ⏸ trên dòng việc kèm tổng Thực tế (nền màu của #17 sau đó #123 thay bằng chữ trung tính, FR-VIEC-72); timer tự dừng (ADR-0022, FR-VIEC-21). Không đánh lại số FR. Điểm suy ra mới nằm ở [`tap-trung.md`](tap-trung.md) mục 7, điểm 35 là của FR-VIEC-76.
