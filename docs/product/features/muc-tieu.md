# Nhóm Mục tiêu

Cập nhật: 11/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#39), sửa theo #15, sửa theo #16 (#51), sửa theo #17 (#58), sửa theo #18 (#62); sửa theo #24 (#95); sửa câu chữ theo #25 (#99)

Flow, checklist nghiệm thu và FR của nhóm Mục tiêu. Nguồn là kết quả grilling ở #14, [ADR-0004](../../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md) và [ADR-0005](../../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md). Ranh giới ngày và quy tắc thả vào ngày đã qua sửa theo #16 ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md), [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md), [`bang-va-lich.md`](bang-va-lich.md)). Mô hình dữ liệu và ràng buộc chung nằm ở [`SRS.md`](../SRS.md); mâu thuẫn thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Mục tiêu, Tuần bắt đầu, Thời gian thực tế, Tuần. Test case: [`tests/muc-tieu.md`](../tests/muc-tieu.md).

Cả nhóm là **Bắt buộc**, kể cả kéo thả, xem theo tuần, footer theo ngày và việc nhắc lên kế hoạch (#14).

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code. Màu của icon trạng thái: Hoàn thành object-success, Đang thực hiện object-in-progress (`design/DESIGN-TOKEN.md`); xanh lá của Hoàn thành cùng họ màu với thanh tiến độ ngày ở Hôm nay.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Thuộc tính và trạng thái của mục tiêu | Thuộc tính việc, popup Thêm việc, Chi tiết việc, dropdown Mục tiêu, menu ⋯ Đặt mục tiêu: [`viec.md`](viec.md) |
| Nội dung, vị trí và kích thước cột mục tiêu ở Hôm nay | Phần còn lại của màn Hôm nay: [`hom-nay.md`](hom-nay.md) |
| Tab Mục tiêu theo tuần, card mục tiêu | Quy tắc thả việc vào vùng chính của Bảng, Lịch (FR-BL-09, FR-BL-24, FR-BL-37) và vào ngày đã qua (FR-BL-12): [`bang-va-lich.md`](bang-va-lich.md) |
| Popup Thêm mục tiêu, popup Chi tiết mục tiêu, điều hướng việc ↔ mục tiêu | Ngăn và vào Drift: [`drift.md`](drift.md) |
| Tổng thời gian và Thực tế theo ngày của mục tiêu | Bản ghi thời gian, timer: [`tap-trung.md`](tap-trung.md) |
| Việc nhắc lên kế hoạch, xoá mục tiêu, kéo thả | Quyền của agent, khối Đã thay đổi: [`agent.md`](agent.md) FR-AG-26, 29 đến 34. Tool MCP: [`mcp-local.md`](../mcp-local.md) |

## 2. Thuộc tính của mục tiêu

| Thuộc tính | Nhãn giao diện | Giá trị | Mặc định khi tạo |
|---|---|---|---|
| Tiêu đề | | Một dòng, 1–200 ký tự sau khi cắt khoảng trắng hai đầu | |
| Channel | Channel | Đúng một channel | Tự chọn (mục 3.1) |
| Tuần bắt đầu | Bắt đầu | Một tuần ISO, lưu là ngày Thứ Hai của tuần | Tuần hiện tại; thêm từ tab khi đang xem một tuần tương lai thì là tuần đó |
| Ghi chú | | Văn bản thuần, tối đa 10.000 ký tự | Trống |
| Trạng thái | Icon trạng thái | Mới tạo, Đang thực hiện, Hoàn thành | Mới tạo |
| Thời điểm hoàn thành | | Thời điểm, chỉ có khi Hoàn thành | |
| Thứ tự | | Một thứ tự cho mọi mục tiêu, dùng chung giữa cột và tab | Cuối danh sách |

- Mục tiêu **không** có hạn chót, ngày đích, màu hay icon riêng (ADR-0004). Màu của mục tiêu là màu channel của nó ([ADR-0016](../../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)): vạch màu trên card và popup.
- Việc của mục tiêu có thể thuộc channel khác channel của mục tiêu. Đổi channel của mục tiêu không đổi channel của việc.
- App ghi thêm mục tiêu **đã từng có việc** hay chưa, để biết mở lại về trạng thái nào (mục 3.2).
- **Tổng Kế hoạch, tổng Thực tế và Thực tế theo ngày** chỉ suy ra từ việc, không lưu (CLD-10, mục 3.8).
- Không có số đếm việc, phần trăm hay thanh tiến độ ở bất cứ đâu.

## 3. Flow

### 3.1 Tạo mục tiêu

```
Tiêu đề lớn ________________________________________
                                          [Channel]
```

1. Người dùng bấm "+ Mục tiêu" ở cuối cột mục tiêu của Hôm nay, hoặc ở cuối tab Mục tiêu. Popup Thêm mục tiêu mở, con trỏ ở ô tiêu đề.
2. Người dùng gõ tiêu đề. Channel tự chọn theo tiêu đề đang gõ.
3. Enter lưu rồi đóng popup. Ctrl+Enter lưu rồi để popup trống cho mục tiêu tiếp theo. Lưu xong không mở popup chi tiết.

- **Channel tự chọn:**
  1. Tiêu đề trùng hẳn với tiêu đề một mục tiêu chưa bị xoá (không phân biệt hoa thường và dấu): lấy channel của mục tiêu đó; nhiều mục tiêu trùng thì lấy mục tiêu tạo gần nhất.
  2. Không trùng: lấy channel của mục tiêu tạo gần nhất bằng popup này.
  3. Chưa có mục tiêu nào: channel đầu danh sách.

  Người dùng đã tự chọn channel thì app không chọn đè nữa. Dropdown channel giống của việc: chỉ để chọn, không tạo channel nhanh; cuối dropdown có "Quản lý channel" mở mục Channel trong Cài đặt (FR-VIEC-61, #15).
- **"Quản lý channel" khi đang viết:** như popup Thêm việc (FR-VIEC-61): popup Thêm mục tiêu cũng xoá nội dung đang viết và mở lại trống khi quay lại; từ popup chi tiết mục tiêu thì chuỗi popup đóng (#15).
- **Tuần bắt đầu:** tuần hiện tại. Bấm "+ Mục tiêu" ở tab khi đang xem một tuần tương lai thì là tuần đang xem, để mục tiêu hiện ngay trong tuần đó. Bấm "+ Mục tiêu" ở cột khi Hôm nay đang xem một ngày tương lai thì là tuần chứa ngày đó (#15). Popup này không có chip Bắt đầu; đổi ở popup chi tiết.
- Mục tiêu mới ở trạng thái **Mới tạo**, nằm cuối thứ tự mục tiêu.
- **Nhánh:**
  - tiêu đề rỗng thì Enter không lưu;
  - Esc khi chưa gõ gì thì đóng ngay;
  - Esc khi đã gõ hoặc đổi chip thì hỏi "Bỏ mục tiêu đang viết?".
- Ctrl+Z hoàn tác được việc tạo mục tiêu: mục tiêu bị gắn `deleted_at`, không để lại gì.

### 3.2 Trạng thái

| Từ | Khi | Tới |
|---|---|---|
| Mới tạo | Mục tiêu có việc đầu tiên, bằng bất kỳ đường nào (kể cả lần lặp do series sinh, việc agent tạo) | Đang thực hiện |
| Mới tạo, Đang thực hiện | Người dùng bấm icon trạng thái ở popup chi tiết hoặc ở card | Hoàn thành |
| Hoàn thành | Người dùng bấm lại icon trạng thái | Đang thực hiện; Mới tạo nếu chưa từng có việc |
| Hoàn thành | Người dùng hoặc agent gắn một việc vào mục tiêu (xem dưới) | Đang thực hiện |

- **Không tự hoàn thành:** xong việc cuối cùng của mục tiêu không đổi trạng thái mục tiêu (ADR-0004).
- **Hoàn thành khi còn việc chưa xong:** không hỏi gì. Các việc giữ nguyên: vẫn gắn mục tiêu, vẫn ở ngày hoặc ngăn của chúng.
- **Mất hết việc** (xoá, bỏ hoặc đổi mục tiêu của mọi việc): mục tiêu vẫn ở Đang thực hiện. Mới tạo chỉ có nghĩa là chưa từng có việc.
- **Gắn việc làm mục tiêu Hoàn thành mở lại.** "Gắn" nghĩa là một việc trước đó không thuộc mục tiêu (việc mới, hoặc việc đang không gắn hay gắn mục tiêu khác) trở thành việc của nó, do người dùng hoặc agent làm:
  - chọn mục tiêu ở dropdown Mục tiêu của popup Thêm việc hoặc ⋯ › Đặt/Đổi mục tiêu;
  - nhân bản một việc của nó (bản sao là việc mới);
  - "Cập nhật mọi lần chưa xong theo việc này" làm những lần trước đó chưa gắn nó thành gắn nó;
  - agent gắn việc vào nó.
- **Không mở lại:** series tự sinh lần mới; khôi phục một việc của nó từ thùng rác; bỏ hoàn thành một việc của nó; "Cập nhật mọi lần…" khi các lần vốn đã gắn nó; Hoàn tác.
- Hoàn thành và mở lại **không có toast**. Ctrl+Z hoàn tác được. Mục tiêu không có nhật ký hoạt động; nhật ký của việc không đổi.
- **Icon trạng thái:** Mới tạo là vòng xám, Đang thực hiện là vòng tím, Hoàn thành là check xanh lá (cùng họ màu với thanh tiến độ ngày).
- **Mục tiêu Hoàn thành:** popup không có nút "+ Thêm việc" và icon lịch; card, mục ở cột không nhận việc thả vào. Muốn thêm việc thì mở lại, hoặc chọn mục tiêu ở dropdown của việc.

### 3.3 Cột mục tiêu ở Hôm nay

```
○ Học xong khoá Rust          (vòng xám: Mới tạo)
○ Ra mắt bản thử              (vòng tím: Đang thực hiện)
✓ Chuyển nhà                  (check xanh: hoàn thành hôm nay)
+ Mục tiêu
```

Mới tạo và Đang thực hiện là cùng một hình vòng tròn, chỉ khác màu.

- **Vị trí:** cột nằm bên trái body của màn Hôm nay, cạnh phần ngày; rộng cố định, không thu gọn được (#15).
- **Hiện**, khi Hôm nay đang xem ngày D (hôm nay hay ngày khác): mục tiêu có tuần bắt đầu không muộn hơn tuần chứa D, và chưa hoàn thành hoặc hoàn thành vào ngày D hay sau ngày D (theo ngày làm việc của thời điểm hoàn thành). Theo thứ tự mục tiêu. Icon luôn là trạng thái **hiện tại**. Với D là hôm nay, quy tắc này nghĩa là mục tiêu chưa hoàn thành hoặc hoàn thành trong ngày làm việc hôm nay (#15, thay quy tắc "như tab Mục tiêu ở tuần W").
- Bộ lọc channel của Hôm nay không áp cho cột.
- **Mỗi dòng** chỉ có icon trạng thái và tiêu đề. Bấm icon hay tiêu đề đều mở popup chi tiết mục tiêu. Không đổi trạng thái ở cột, để không bấm nhầm.
- **Sang ngày mới (00:00):** mục tiêu hoàn thành hôm trước rời cột. Lúc 00:00 Thứ Hai của tuần bắt đầu thì mục tiêu xuất hiện (ADR-0017; thay "mốc đầu ngày").
- Cuối cột có "+ Mục tiêu". Chưa có mục tiêu nào thì cột chỉ có nút này. Khi đang xem một ngày đã qua, "+ Mục tiêu" ẩn; khi đang xem một ngày tương lai, tuần bắt đầu mặc định của mục tiêu mới là tuần chứa ngày đó (#15).
- Cột và tab Mục tiêu cùng có ở Hôm nay: ngoại lệ có chủ đích của nguyên tắc thanh bên (PRD mục 5.1, ADR-0004).

### 3.4 Tab Mục tiêu

```
‹  Tuần 07/12 – 13/12  ›
┃ ○ Ra mắt bản thử        Công việc       12:30 · 04:15   (vòng tím)
┃   ☐ Viết đề xuất                T4      00:30   --:--
┃   ☐ Gọi khách hàng              16/12   01:00   --:--
┃   ☐ Đọc tài liệu Tauri          Nháp    02:00   00:45
┃   ☑ Chốt phạm vi                T2      01:00   01:20   (mờ)
┃ ○ Học xong khoá Rust    Cá nhân         --:-- · --:--   (vòng xám)
+ Mục tiêu
```

- Tab Mục tiêu ở thanh bên của Hôm nay, Bảng, Lịch và Lưu trữ.
- **Tuần đang xem:** đầu tab có "‹ <tuần> ›", mặc định tuần hiện tại, đi được cả hai chiều. Rời màn đang mở rồi quay lại thì về tuần hiện tại.
- **Tuần W hiện card của** mục tiêu có tuần bắt đầu không muộn hơn W, và chưa hoàn thành hoặc hoàn thành trong tuần W hay sau W (theo ngày làm việc của thời điểm hoàn thành). Theo thứ tự mục tiêu. Nhờ vậy xem lại một tuần đã qua vẫn thấy những mục tiêu đang theo đuổi lúc đó. Icon luôn là trạng thái **hiện tại**.
- **Card:**
  - Đầu card: vạch màu theo màu channel của mục tiêu, icon trạng thái, tiêu đề, tên channel của mục tiêu, tổng Kế hoạch · tổng Thực tế của toàn mục tiêu (mục 3.8). Dòng việc bên dưới không hiện channel, vì channel của việc có thể khác channel của mục tiêu.
  - Bấm icon thì hoàn thành hoặc mở lại (mục 3.2). Bấm tiêu đề thì mở popup chi tiết.
  - Thân card: dòng việc (mục 3.5) gồm mọi việc chưa xong và việc xong trong tuần W, mờ ở dưới. Việc xong ở tuần khác không hiện trong card.
  - Không có nút thêm việc. Kéo việc vào card để gắn (mục 3.10). Mục tiêu không có việc nào để hiện thì card chỉ có phần đầu, không có câu gợi ý; card vẫn nhận việc thả vào.
  - Hover card mục tiêu chưa hoàn thành thì hiện icon lịch (mục 3.9).
- **Danh sách dài:** card chỉ hiện một phần, tải thêm khi cuộn. Ngưỡng do design chốt.
- Cuối tab có "+ Mục tiêu", ẩn khi tuần đang xem đã qua.
- **Tuần không có mục tiêu nào:** một câu trạng thái, kèm "+ Mục tiêu" nếu tuần chưa qua.

### 3.5 Dòng việc trong mục tiêu

Dùng cho card ở tab Mục tiêu và popup chi tiết mục tiêu. Khác dòng việc chung ở [viec.md mục 3.15](viec.md#315-dòng-việc).

```
☐ | Tiêu đề (giãn hết chỗ còn lại) | Ngày | Kế hoạch | Thực tế
○   Viết đề xuất                     T4     00:30      --:--
```

- **Ngày:**
  - ngày dự định trong tuần hiện tại: chỉ hiện thứ, ví dụ "T4";
  - ngày dự định ở tuần khác, kể cả việc dở của tuần trước: "16/12";
  - việc ở Drift: chỉ tên ngăn, ví dụ "Nháp", "Tháng tới"; không có chữ "Lưu trữ".
- **Kế hoạch, Thực tế:** dạng `HH:MM`, chưa có thì `--:--`. Thực tế là tổng bản ghi thời gian của việc, kể cả việc đang ở Drift (vì bản ghi cũ vẫn được cộng vào tổng của mục tiêu). Việc đã xong mà chưa có bản ghi thì dòng hiện `--:--`, dù tổng của mục tiêu tính Kế hoạch của nó (mục 3.8); vì vậy cộng các dòng không nhất thiết ra tổng.
- Không hiện channel, priority, hạn chót, subtask.
- **Bấm:**
  - ô xong: xong hoặc bỏ xong như ở mọi chỗ (FR-VIEC-18), không có toast, Ctrl+Z hoàn tác được;
  - tiêu đề: mở Chi tiết việc (trong popup mục tiêu thì thay chỗ, mục 3.7);
  - ngày: mở đúng menu của chip Ngày trong Chi tiết việc (FR-VIEC-12): chọn ngày để xếp, chọn Lưu trữ hoặc một ngăn để cho vào Drift; việc ở Drift chọn ngày thì ra khỏi Drift. Việc Hoàn thành thì ngày không bấm được (FR-VIEC-19). Lần lặp không có lựa chọn Lưu trữ (FR-VIEC-44).
- **Thứ tự:** mỗi mục tiêu có một thứ tự riêng cho việc của nó, khác thứ tự trong ngày hay trong ngăn, dùng chung giữa card và popup.
  - Nhóm chưa xong ở trên, kéo sắp được. Việc vừa gắn, việc bỏ xong, lần lặp vừa sinh vào cuối nhóm.
  - Nhóm đã xong ở dưới, mờ, mới xong ở trên, không kéo được.
  - Đổi thứ tự không ghi nhật ký, Ctrl+Z hoàn tác được.
- **Lần lặp:** với mỗi series, chỉ hiện lần chưa xong có ngày gốc gần nhất từ hôm nay trở đi, cộng các lần dở. Các lần xa hơn và lần bỏ lỡ không hiện dòng, nhưng vẫn được tính vào tổng.

### 3.6 Popup chi tiết mục tiêu

```
┃ [Channel ▾]  [Bắt đầu · tuần 07/12 ▾]  [📅]          [⋯] [×]
○ Ra mắt bản thử                          12:30      04:15   (vòng tím)
  ☐ Viết đề xuất                T4         00:30      --:--
  ☐ Gọi khách hàng              16/12      01:00      --:--
  ☑ Chốt phạm vi                T2         01:00      01:20   (mờ)
  + Thêm việc
Ghi chú (textarea, tự cao theo nội dung)
──────────────
 T2      T3      T4      T5      T6      T7      CN
01:20   00:45   --:--   --:--   --:--   --:--   --:--
```

- **Vào:** bấm một mục tiêu ở cột Hôm nay, tiêu đề card ở tab Mục tiêu, dòng mục tiêu trong Chi tiết việc (thay chỗ, mục 3.7).
- **Header:** vạch màu (màu channel của mục tiêu), chip Channel, chip Bắt đầu, icon lịch (mục 3.9, ẩn khi Hoàn thành), menu ⋯ chỉ có "Xoá mục tiêu" (mục 3.11), nút đóng. Không có hạn chót.
- **Body:** icon trạng thái (bấm để hoàn thành hoặc mở lại), tiêu đề, tổng Kế hoạch, tổng Thực tế; danh sách việc (mục 3.5); nút "+ Thêm việc" (ẩn khi Hoàn thành); ghi chú.
- **Danh sách việc trong popup** gồm mọi việc chưa xong và **mọi** việc đã xong của mục tiêu, không giới hạn theo tuần như card. Đây là chỗ duy nhất xem lại việc đã xong từ các tuần trước.
- **Tự lưu:** tiêu đề lưu khi rời trường, rỗng thì trả lại tiêu đề cũ; ghi chú lưu sau khi ngừng gõ 1 giây; channel và Bắt đầu lưu khi chọn. Không có nút Lưu. Ctrl+Z hoàn tác được.
- **Chip Bắt đầu:** hiện "Bắt đầu · tuần dd/mm" theo ngày Thứ Hai của tuần. Menu có ba lựa chọn: Tuần này, Tuần sau, Tháng sau (tuần có Thứ Hai đầu tiên của tháng sau). Đổi Bắt đầu không đổi trạng thái và không đụng tới việc.
- **"+ Thêm việc":**
  - mở popup Thêm việc **chồng lên trên**: chip Ngày "Lưu trữ · Nháp", gắn sẵn mục tiêu, channel của mục tiêu (FR-VIEC-04);
  - Enter lưu rồi về popup mục tiêu, việc mới ở cuối nhóm chưa xong; Ctrl+Enter lưu rồi thêm tiếp.
- **Mục tiêu chưa có việc:** chỉ có nút "+ Thêm việc", không có câu gợi ý.
- **Footer:**
  - bảy ô Thứ Hai–Chủ Nhật; mỗi ô có thứ và Thực tế của mục tiêu trong ngày đó (mục 3.8), `--:--` khi bằng 0;
  - ô hôm nay dùng màu trung tính, tương phản cao hơn các ngày khác một bậc;
  - nút ‹ › chỉ hiện khi hover footer, đi được cả hai chiều; đang xem tuần khác tuần hiện tại thì hiện thêm khoảng ngày của tuần đó;
  - mở popup thì footer luôn ở tuần hiện tại.
- Không có nhật ký cho mục tiêu.

### 3.7 Đi giữa việc và mục tiêu

Theo [ADR-0005](../../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md).

1. Trong popup chi tiết mục tiêu, bấm tiêu đề một việc: popup Chi tiết việc **thay chỗ** popup mục tiêu.
2. Trong Chi tiết việc, bấm dòng mục tiêu: popup chi tiết mục tiêu thay chỗ.
3. **Nút lùi của chuột** hoặc **Alt+←**: quay về popup trước. Ở popup đầu tiên thì đóng popup.
4. **Esc:** đóng hẳn cả chuỗi.

- Trên giao diện không có nút quay lại; Chi tiết việc giữ nguyên bố cục.
- Chuỗi popup đã đi qua chỉ nằm trong bộ nhớ, không giới hạn số bước, mất khi đóng. Mở hay đóng popup không ghi vào nhật ký.
- Popup Thêm việc vẫn chồng lên trên popup đang mở; Esc lúc đó chỉ đóng popup trên cùng. Không còn popup Quản lý channel (#15).

### 3.8 Thời gian của mục tiêu

Tính lại mỗi khi cần, không lưu (CLD-10). "Việc của mục tiêu" là mọi việc gắn mục tiêu mà không ở thùng rác.

| Số | Cách tính |
|---|---|
| Tổng Kế hoạch | Cộng thời lượng dự kiến của mọi việc của mục tiêu: đã xong, chưa xong, ở Drift, mọi lần lặp đã sinh |
| Tổng Thực tế | Cộng bản ghi thời gian của mọi việc của mục tiêu. Việc **đã xong** chưa có bản ghi thì lấy Kế hoạch; việc **chưa xong** chưa có bản ghi tính 0 |
| Thực tế của ngày D | Cộng bản ghi thời gian thuộc ngày làm việc D của các việc của mục tiêu. Việc đã xong chưa có bản ghi thì tính Kế hoạch vào ngày dự định của nó (ngày xong) |

- Hiện dạng `HH:MM`, giờ có thể quá 24 ("36:30"). Bằng 0 thì hiện `--:--`.
- Bản ghi thời gian thuộc ngày làm việc lưu lúc tạo (SRS mục 2.3), nên đổi timezone không làm số của ngày cũ đổi. Bản ghi nằm trọn trong một ngày: lần chạy 23:30–00:30 được lưu thành hai bản ghi 23:30–00:00 và 00:00–00:30, mỗi ngày tính 30 phút ([ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md), FR-TT-15; thay "bản ghi thuộc ngày lịch lúc nó bắt đầu" của #16). Timer đang chạy thì phần đang chạy cũng được cộng (FR-TT-12).

### 3.9 Việc nhắc lên kế hoạch

1. Người dùng hover card của một mục tiêu chưa hoàn thành, bấm icon lịch. Hoặc bấm icon lịch ở header popup chi tiết.
2. Một lịch tháng mở ra, mặc định ở tháng hiện tại. Ngày đã qua bị mờ, không chọn được. Không chọn giờ.
3. Người dùng chọn một ngày. App tạo ngay một việc:
   - tiêu đề "Lên kế hoạch cho «tiêu đề mục tiêu»";
   - gắn mục tiêu đó, channel của mục tiêu, Kế hoạch 15 phút, Ưu tiên Trung bình;
   - ngày dự định là ngày đã chọn, cuối nhóm chưa xong của ngày đó;
   - trong mục tiêu, nằm cuối nhóm chưa xong.
4. Có toast "Đã thêm vào <thứ> <dd/mm>" kèm Hoàn tác. Popup Thêm việc không mở. Nhật ký của việc ghi "Tạo việc", nguồn "Nhắc lên kế hoạch".

### 3.10 Kéo thả

| Kéo | Thả lên | Kết quả |
|---|---|---|
| Một việc, từ bất kỳ danh sách nào (Hôm nay, Bảng, Lịch, Lưu trữ, card khác) | Một mục tiêu ở cột Hôm nay, hoặc một card, của mục tiêu chưa hoàn thành | Việc gắn mục tiêu đó; đang gắn mục tiêu khác thì đổi. Việc chưa xong vào cuối nhóm chưa xong; việc đã xong vào nhóm đã xong. Không toast, Ctrl+Z hoàn tác được, nhật ký ghi mục tiêu (trống → M, hoặc M cũ → M) |
| Một việc | Mục tiêu đang gắn chính nó | Không đổi gì |
| Một việc | Mục tiêu Hoàn thành | Dấu cấm, không đổi gì |
| Một việc trong card hoặc popup | Chỗ khác trong nhóm chưa xong của cùng mục tiêu | Đổi thứ tự trong mục tiêu |
| Một việc từ card | Vùng chính của Hôm nay, Bảng, Lịch | Danh sách Hôm nay: việc nhận ngày đang xem, đúng chỗ thả trong nhóm chưa xong; thả vào nhóm đã xong thì nằm cuối nhóm chưa xong. Bảng, Lịch: theo chỗ thả (FR-BL-09, FR-BL-24, FR-BL-37). Ngày đã qua: việc thành Hoàn thành ở ngày đó (FR-BL-12; thay "ngày đã qua không nhận việc thả vào" của #15). Việc vẫn gắn mục tiêu |
| Một việc từ card | Tab hoặc màn Lưu trữ | Vào Drift theo FR-DRIFT-02. Việc vẫn gắn mục tiêu |
| Một mục tiêu (ở cột hoặc card) | Chỗ khác trong cột hoặc tab | Đổi thứ tự mục tiêu; một thứ tự dùng chung cho cột và tab. Không ghi nhật ký, Ctrl+Z hoàn tác được |

- **Kéo mục tiêu khi có mục tiêu đang ẩn** (cột ẩn mục tiêu chưa tới tuần bắt đầu, tab ẩn mục tiêu không thuộc tuần đang xem): mục tiêu thả xuống nằm ngay sau mục tiêu đang hiện phía trên chỗ thả, hoặc đầu danh sách nếu phía trên không có gì. Mục tiêu bị ẩn giữ nguyên vị trí.
- **Đường bàn phím** thay cho kéo việc vào mục tiêu: ⋯ › Đặt mục tiêu ở Chi tiết việc (FR-VIEC-16). Nhóm này không có phím tắt riêng.

### 3.11 Xoá mục tiêu

1. Người dùng mở ⋯ ở popup chi tiết, chọn "Xoá mục tiêu". Mục này nằm trong ⋯ để không khuyến khích xoá.
2. Dialog xác nhận nói rõ số việc sẽ được giữ lại và chỉ bỏ liên kết với mục tiêu.
3. Đồng ý:
   - mục tiêu được gắn `deleted_at`, không còn hiện ở đâu, **không vào Thùng rác**;
   - mọi việc gắn mục tiêu (kể cả việc trong thùng rác) và mọi mẫu series gắn mục tiêu bỏ liên kết;
   - nhật ký của từng việc ghi "Bỏ mục tiêu «M»";
   - popup đóng; có toast Hoàn tác.
4. Hoàn tác khôi phục mục tiêu với trạng thái và thứ tự cũ, gắn lại đúng các việc và mẫu series đó.

Mục tiêu đã xoá bị purge sau 30 ngày như việc (CLD-04).

### 3.12 Channel

- Thêm việc từ popup chi tiết mục tiêu: channel mặc định là channel của mục tiêu, không tự chọn theo tiêu đề (viec.md mục 3.1).
- Đổi channel của mục tiêu không đổi channel của việc.
- Đổi màu channel thì vạch màu của mục tiêu đổi theo (ADR-0016).
- Xoá một channel còn mục tiêu thì mục tiêu chuyển sang channel nhận (FR-VIEC-63).

### 3.13 Agent

Quyền chung của agent và khối Đã thay đổi theo [`agent.md`](agent.md) mục 3.10, 3.11; tool `list_goals`, `save_goals` và `update_tasks` (`goal_id`) ở [`mcp-local.md`](../mcp-local.md). Agent không xoá được mục tiêu: không có tool ([ADR-0033](../../adr/0033-hop-dong-mcp-local-tool-theo-viec-ghi-hang-loat.md)). Nhóm này chốt ranh giới với mục tiêu.

- Agent **đọc** được mục tiêu: tiêu đề, channel, tuần bắt đầu, trạng thái, việc của nó, tổng thời gian.
- Agent **tạo, sửa mục tiêu** và **gắn việc** vào mục tiêu, ghi thẳng, không có thẻ duyệt ([ADR-0025](../../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), #18). Nhật ký của việc ghi tác nhân agent; mỗi mục tiêu, mỗi việc bị đổi là một dòng trong khối Đã thay đổi, hoàn tác được ở đó.
- Agent **hoàn thành và mở lại** mục tiêu khi người dùng yêu cầu, hoặc đã dặn qua lời nhắn của lịch chạy hay ghi nhớ; app không chặn thêm (#18, thay "chỉ khi người dùng yêu cầu trong cuộc trò chuyện" của #14). Mục tiêu vẫn không tự hoàn thành.
- Tìm kiếm ở tab Tìm kiếm không tìm mục tiêu, không lọc việc theo mục tiêu.

## 4. Checklist nghiệm thu

- [ ] **NT-MT-01** Tạo được mục tiêu thật nhanh ở Hôm nay và tab Mục tiêu, đúng channel và tuần bắt đầu.
- [ ] **NT-MT-02** Mục tiêu chỉ hoàn thành khi người dùng tự bấm hay nhờ agent, kể cả khi còn việc chưa xong; mở lại được bằng tay hoặc khi gắn thêm việc.
- [ ] **NT-MT-03** Cột mục tiêu ở Hôm nay chỉ hiện mục tiêu đang theo đuổi từ tuần bắt đầu; mục tiêu vừa xong còn hiện trong ngày đó.
- [ ] **NT-MT-04** Xem mục tiêu theo từng tuần ở tab Mục tiêu, mỗi mục tiêu một card có việc và thời gian, đánh dấu xong ngay trên card.
- [ ] **NT-MT-05** Xem và sửa một mục tiêu ở popup chi tiết: việc, tổng thời gian, thời gian từng ngày trong tuần, ghi chú, tuần bắt đầu.
- [ ] **NT-MT-06** Đi qua lại giữa việc và mục tiêu mà không chồng popup, quay lại bằng nút lùi.
- [ ] **NT-MT-07** Gắn việc vào mục tiêu và sắp thứ tự mục tiêu, việc bằng kéo thả.
- [ ] **NT-MT-08** Thời gian của mục tiêu luôn khớp với việc của nó, không có số đếm hay thanh tiến độ.
- [ ] **NT-MT-09** Tạo được một việc nhắc lên kế hoạch cho mục tiêu vào một ngày đã chọn.
- [ ] **NT-MT-10** Xoá mục tiêu không làm mất việc nào và hoàn tác được.
- [ ] **NT-MT-11** Agent làm việc với mục tiêu trong ranh giới: đọc, tạo, gắn việc, hoàn thành hay mở lại khi được nhờ hoặc đã dặn; mọi thay đổi xem lại và hoàn tác được.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Thuộc tính và tạo mục tiêu

**FR-MT-01** Mục tiêu có tiêu đề (một dòng, 1–200 ký tự sau khi cắt khoảng trắng hai đầu), đúng một channel, tuần bắt đầu (một tuần ISO, lưu là ngày Thứ Hai), ghi chú (văn bản thuần, tối đa 10.000 ký tự), trạng thái, thời điểm hoàn thành và thứ tự. Mục tiêu không có hạn chót, ngày đích, màu hay icon riêng.
Truy về: NT-MT-01

**FR-MT-02** Nút "+ Mục tiêu" ở cuối cột mục tiêu của Hôm nay và ở cuối tab Mục tiêu mở popup Thêm mục tiêu gồm ô tiêu đề và chip Channel. Enter lưu rồi đóng; Ctrl+Enter lưu rồi để popup trống; tiêu đề rỗng thì không lưu; Esc đóng ngay nếu chưa gõ và chưa đổi chip, ngược lại hỏi "Bỏ mục tiêu đang viết?". Lưu xong không mở popup chi tiết.
Truy về: NT-MT-01

**FR-MT-03** Channel của mục tiêu mới tự chọn theo thứ tự: channel của mục tiêu chưa xoá có tiêu đề trùng hẳn (không phân biệt hoa thường và dấu, lấy mục tiêu tạo gần nhất); channel của mục tiêu tạo gần nhất bằng popup Thêm mục tiêu; channel đầu danh sách. Người dùng đã tự chọn thì app không chọn đè. Dropdown channel như của việc: chỉ để chọn, cuối có "Quản lý channel" mở mục Channel trong Cài đặt; không có "Tạo channel «X»" (#15). Bấm "Quản lý channel" trong popup Thêm mục tiêu hay popup chi tiết mục tiêu thì làm như FR-VIEC-61 (#15).
Truy về: NT-MT-01

**FR-MT-04** Mục tiêu mới ở trạng thái Mới tạo, cuối thứ tự mục tiêu. Tuần bắt đầu mặc định là tuần hiện tại; thêm từ tab Mục tiêu khi đang xem một tuần tương lai thì là tuần đang xem; thêm từ cột mục tiêu khi Hôm nay đang xem một ngày tương lai thì là tuần chứa ngày đó (#15).
Truy về: NT-MT-01

### Trạng thái

**FR-MT-05** Mục tiêu Mới tạo chuyển sang Đang thực hiện khi có việc đầu tiên, bằng bất kỳ đường nào, kể cả lần lặp do series sinh và việc agent tạo. App ghi mục tiêu đã từng có việc. Mục tiêu mất hết việc vẫn ở Đang thực hiện.
Truy về: NT-MT-02

**FR-MT-06** Mục tiêu chỉ thành Hoàn thành khi người dùng bấm icon trạng thái ở popup chi tiết hoặc ở card, hoặc khi agent làm theo yêu cầu hay lời dặn của người dùng (FR-MT-37). Xong mọi việc không làm mục tiêu tự hoàn thành. Hoàn thành khi còn việc chưa xong thì không hỏi, các việc giữ nguyên. App lưu thời điểm hoàn thành. Không có toast; Ctrl+Z hoàn tác được.
Truy về: NT-MT-02

**FR-MT-07** Bấm icon trạng thái của mục tiêu Hoàn thành thì mở lại: Đang thực hiện nếu đã từng có việc, Mới tạo nếu chưa; bỏ thời điểm hoàn thành. Không có toast; Ctrl+Z hoàn tác được.
Truy về: NT-MT-02

**FR-MT-08** Mục tiêu Hoàn thành tự về Đang thực hiện khi người dùng hoặc agent làm một việc trước đó không thuộc nó trở thành việc của nó: chọn nó ở dropdown Mục tiêu (popup Thêm việc, Đặt hoặc Đổi mục tiêu), nhân bản một việc của nó, "Cập nhật mọi lần chưa xong theo việc này" làm những lần chưa gắn nó thành gắn nó, agent gắn việc. Không mở lại khi series tự sinh lần mới, khi khôi phục một việc từ thùng rác, khi bỏ hoàn thành một việc, khi "Cập nhật mọi lần…" mà các lần vốn đã gắn nó, hay khi Hoàn tác.
Truy về: NT-MT-02

**FR-MT-09** Mục tiêu Hoàn thành không có nút "+ Thêm việc" và icon lịch ở popup chi tiết; mục ở cột và card của nó không nhận việc thả vào (con trỏ hiện dấu cấm, thả ra không có gì đổi).
Truy về: NT-MT-02

**FR-MT-10** Icon trạng thái: Mới tạo là vòng xám, Đang thực hiện là vòng tím, Hoàn thành là check xanh lá. Cùng một icon ở cột, card và popup.
Truy về: NT-MT-02

### Cột mục tiêu ở Hôm nay

**FR-MT-11** Khi Hôm nay đang xem ngày D (hôm nay hay ngày khác), cột mục tiêu hiện, theo thứ tự mục tiêu, các mục tiêu có tuần bắt đầu không muộn hơn tuần chứa D và chưa hoàn thành hoặc hoàn thành vào ngày D hay sau ngày D, tính theo ngày làm việc chứa thời điểm hoàn thành. Icon là trạng thái hiện tại của mục tiêu. Mỗi dòng chỉ có icon trạng thái và tiêu đề. Cuối cột có "+ Mục tiêu"; chưa có mục tiêu nào thì cột chỉ có nút này. "+ Mục tiêu" ẩn khi D là ngày đã qua; khi D là ngày tương lai, tuần bắt đầu mặc định của mục tiêu mới là tuần chứa D. Cột nằm bên trái body, rộng cố định, không thu gọn được (#15, thay quy tắc "theo FR-MT-15 với tuần W").
Truy về: NT-MT-03

**FR-MT-12** Bấm icon hay tiêu đề một mục tiêu ở cột đều mở popup chi tiết mục tiêu; cột không đổi trạng thái mục tiêu.
Truy về: NT-MT-03

**FR-MT-13** Lúc sang ngày mới (00:00), mục tiêu hoàn thành ở ngày làm việc trước rời cột, và mục tiêu có tuần bắt đầu là tuần mới vào cột. Thứ tự các mục tiêu còn lại không đổi (ADR-0017; thay "mốc đầu ngày").
Truy về: NT-MT-03

### Tab Mục tiêu

**FR-MT-14** Tab Mục tiêu ở thanh bên của Hôm nay, Bảng, Lịch và Lưu trữ. Đầu tab có "‹ <tuần> ›", mặc định tuần hiện tại, đi được cả hai chiều. Rời màn đang mở rồi quay lại thì tab về tuần hiện tại.
Truy về: NT-MT-04

**FR-MT-15** Tuần W hiện card của các mục tiêu có tuần bắt đầu không muộn hơn W, và chưa hoàn thành hoặc có thời điểm hoàn thành thuộc tuần W hay sau W, theo thứ tự mục tiêu. Thời điểm hoàn thành thuộc tuần của ngày làm việc chứa nó. Ngày làm việc là ngày lịch, nên 23:59 Chủ Nhật thuộc tuần đó, còn 00:00 hay 02:00 sáng Thứ Hai thuộc tuần mới (ADR-0017; thay ví dụ "02:00 sáng Thứ Hai vẫn thuộc tuần trước"). Icon là trạng thái hiện tại của mục tiêu.
Truy về: NT-MT-04

**FR-MT-16** Đầu card có vạch màu theo màu channel của mục tiêu, icon trạng thái (bấm để hoàn thành hoặc mở lại), tiêu đề (bấm để mở popup chi tiết), tên channel của mục tiêu, tổng Kế hoạch và tổng Thực tế của toàn mục tiêu. Thân card có dòng việc của mọi việc chưa xong theo FR-MT-22, và việc xong trong tuần W ở dưới, mờ. Card không có nút thêm việc. Không có việc nào để hiện thì card chỉ có phần đầu, không có câu gợi ý, và vẫn nhận việc thả vào.
Truy về: NT-MT-04

**FR-MT-17** Danh sách việc dài trong card và popup chỉ hiện một phần, tải thêm khi cuộn; ngưỡng do design chốt.
Truy về: NT-MT-04

**FR-MT-18** "+ Mục tiêu" ở cuối tab ẩn khi tuần đang xem đã qua. Tuần không có mục tiêu nào thì tab hiện một câu trạng thái, kèm "+ Mục tiêu" nếu tuần chưa qua.
Truy về: NT-MT-04

### Dòng việc và popup chi tiết

**FR-MT-19** Dòng việc trong card và popup mục tiêu nằm trên một dòng: ô xong, tiêu đề, ngày, Kế hoạch, Thực tế; không có channel. Ngày là thứ ("T4") nếu ngày dự định thuộc tuần hiện tại, "dd/mm" nếu thuộc tuần khác, tên ngăn nếu việc ở Drift. Kế hoạch và Thực tế dạng `HH:MM`, `--:--` khi trống; Thực tế là tổng bản ghi thời gian, kể cả với việc ở Drift. Việc đã xong chưa có bản ghi thì dòng hiện Thực tế `--:--`, dù tổng của mục tiêu tính Kế hoạch của nó.
Truy về: NT-MT-05

**FR-MT-20** Trên dòng việc: bấm ô xong thì xong hoặc bỏ xong như FR-VIEC-18, không có toast, Ctrl+Z hoàn tác được; bấm tiêu đề thì mở Chi tiết việc; bấm ngày thì mở menu chip Ngày như FR-VIEC-12. Việc Hoàn thành không bấm được ngày; lần lặp không có lựa chọn Lưu trữ.
Truy về: NT-MT-05

**FR-MT-21** Mỗi mục tiêu có một thứ tự riêng cho việc của nó, dùng chung giữa card và popup. Nhóm chưa xong ở trên, kéo sắp được; việc vừa gắn, việc bỏ xong và lần lặp vừa sinh vào cuối nhóm. Nhóm đã xong ở dưới, mờ, mới xong ở trên, không kéo được. Đổi thứ tự không ghi nhật ký; Ctrl+Z hoàn tác được.
Truy về: NT-MT-07

**FR-MT-22** Với mỗi series, card và popup chỉ hiện lần chưa xong có ngày gốc gần nhất từ hôm nay trở đi, cộng các lần dở. Các lần xa hơn và lần bỏ lỡ không hiện dòng nhưng vẫn được tính vào tổng (FR-MT-29).
Truy về: NT-MT-05

**FR-MT-23** Popup chi tiết mục tiêu có bố cục như mục 3.6. Header gồm vạch màu (màu channel của mục tiêu), chip Channel, chip Bắt đầu, icon lịch, menu ⋯ (chỉ có Xoá mục tiêu), nút đóng. Body gồm icon trạng thái, tiêu đề, tổng Kế hoạch, tổng Thực tế, danh sách việc, nút "+ Thêm việc", ghi chú. Footer là Thực tế theo ngày. Danh sách việc trong popup gồm mọi việc chưa xong và mọi việc đã xong của mục tiêu, không giới hạn theo tuần. Popup mở từ cột Hôm nay, tiêu đề card và dòng mục tiêu trong Chi tiết việc.
Truy về: NT-MT-05

**FR-MT-24** Popup chi tiết mục tiêu không có nút Lưu: tiêu đề lưu khi rời trường (rỗng thì trả lại tiêu đề cũ), ghi chú lưu sau khi ngừng gõ 1 giây, channel và Bắt đầu lưu khi chọn. Mỗi lần sửa vào lịch sử Hoàn tác. Mục tiêu không có nhật ký hoạt động.
Truy về: NT-MT-05

**FR-MT-25** Chip Bắt đầu hiện "Bắt đầu · tuần dd/mm" theo ngày Thứ Hai của tuần bắt đầu. Menu có Tuần này, Tuần sau, Tháng sau; Tháng sau là tuần có Thứ Hai đầu tiên của tháng sau. Đổi Bắt đầu không đổi trạng thái mục tiêu và không đụng tới việc.
Truy về: NT-MT-05

**FR-MT-26** Nút "+ Thêm việc" mở popup Thêm việc chồng lên trên, với chip Ngày "Lưu trữ · Nháp", mục tiêu gắn sẵn và channel của mục tiêu. Enter lưu rồi về popup mục tiêu, việc mới ở cuối nhóm chưa xong; Ctrl+Enter lưu rồi thêm tiếp. Mục tiêu chưa có việc thì danh sách chỉ có nút này, không có câu gợi ý.
Truy về: NT-MT-05

**FR-MT-27** Footer popup có bảy ô Thứ Hai–Chủ Nhật, mỗi ô là Thực tế của mục tiêu trong ngày đó (FR-MT-30), `--:--` khi bằng 0. Ô hôm nay dùng màu trung tính, tương phản cao hơn các ngày khác một bậc. Nút ‹ › chỉ hiện khi hover footer và đi được cả hai chiều; tuần khác tuần hiện tại thì hiện thêm khoảng ngày. Mở popup thì footer ở tuần hiện tại.
Truy về: NT-MT-05

### Đi giữa việc và mục tiêu

**FR-MT-28** Bấm một việc trong popup chi tiết mục tiêu thì Chi tiết việc thay chỗ popup đó; bấm dòng mục tiêu trong Chi tiết việc thì popup chi tiết mục tiêu thay chỗ. Không có nút quay lại trên giao diện. Nút lùi của chuột hoặc Alt+← về popup trước, ở popup đầu tiên thì đóng popup; Esc đóng cả chuỗi. Chuỗi chỉ nằm trong bộ nhớ, không giới hạn số bước, không ghi nhật ký. Popup Thêm việc chồng lên trên; Esc lúc đó chỉ đóng popup trên cùng.
Truy về: NT-MT-06

### Thời gian

**FR-MT-29** Tổng Kế hoạch của mục tiêu là tổng thời lượng dự kiến của mọi việc gắn nó mà không ở thùng rác, gồm việc đã xong, việc ở Drift và mọi lần lặp đã sinh. Tổng Thực tế là tổng bản ghi thời gian của các việc đó; việc đã xong chưa có bản ghi thì lấy Kế hoạch, việc chưa xong chưa có bản ghi tính 0. Các tổng tính lại mỗi khi cần, không lưu (CLD-10); bằng 0 thì hiện `--:--`. Không có số đếm việc, phần trăm hay thanh tiến độ ở bất cứ đâu.
Truy về: NT-MT-08

**FR-MT-30** Thực tế của mục tiêu trong ngày làm việc D là tổng bản ghi thời gian thuộc ngày D của các việc của mục tiêu, cộng Kế hoạch của việc đã xong ở ngày D mà chưa có bản ghi nào.
Truy về: NT-MT-08

### Kéo thả

**FR-MT-31** Thả một việc lên một mục tiêu chưa hoàn thành ở cột Hôm nay hoặc lên card của nó thì việc gắn mục tiêu đó (đổi nếu đang gắn mục tiêu khác): việc chưa xong vào cuối nhóm chưa xong, việc đã xong vào nhóm đã xong. Không có toast; Ctrl+Z hoàn tác được; nhật ký của việc ghi mục tiêu cũ và mới. Thả lên mục tiêu việc đang gắn thì không đổi gì.
Truy về: NT-MT-07

**FR-MT-32** Kéo một việc từ card ra danh sách Hôm nay thì việc nhận ngày đang xem, đúng chỗ thả trong nhóm chưa xong, hoặc cuối nhóm chưa xong nếu thả vào nhóm đã xong. Kéo ra vùng chính của Bảng hoặc Lịch thì xếp việc theo chỗ thả (FR-BL-09, FR-BL-24, FR-BL-37). Thả vào một ngày đã qua, ở danh sách hay trên lịch, thì việc thành Hoàn thành ở ngày đó theo FR-BL-12 (#16, ADR-0019; thay "ngày đã qua không nhận việc thả vào" của #15). Kéo vào tab hoặc màn Lưu trữ thì việc vào Drift theo FR-DRIFT-02. Việc vẫn gắn mục tiêu.
Truy về: NT-MT-07

**FR-MT-33** Kéo một mục tiêu ở cột hoặc tab để đổi thứ tự mục tiêu; cột và tab dùng chung một thứ tự. Mục tiêu thả xuống nằm ngay sau mục tiêu đang hiện phía trên chỗ thả, hoặc đầu danh sách nếu không có; mục tiêu đang ẩn giữ nguyên vị trí. Không ghi nhật ký; Ctrl+Z hoàn tác được.
Truy về: NT-MT-07

### Việc nhắc lên kế hoạch

**FR-MT-34** Hover card của mục tiêu chưa hoàn thành thì hiện icon lịch; header popup chi tiết cũng có icon này (ẩn khi Hoàn thành). Bấm thì mở lịch tháng để chọn một ngày; ngày đã qua bị mờ, không chọn giờ. Chọn một ngày thì app tạo việc "Lên kế hoạch cho «tiêu đề mục tiêu»" gắn mục tiêu, channel của mục tiêu, Kế hoạch 15 phút, Ưu tiên Trung bình, ngày dự định là ngày đã chọn, ở cuối nhóm chưa xong của ngày đó và của mục tiêu. Có toast Hoàn tác; popup Thêm việc không mở; nhật ký ghi nguồn tạo "Nhắc lên kế hoạch".
Truy về: NT-MT-09

### Xoá

**FR-MT-35** Menu ⋯ của popup chi tiết có "Xoá mục tiêu", kèm dialog xác nhận nói số việc sẽ được giữ lại và chỉ bỏ liên kết. Xác nhận thì mục tiêu được gắn `deleted_at`, không hiện ở đâu và không vào Thùng rác; mọi việc (kể cả trong thùng rác) và mẫu series gắn nó bỏ liên kết; nhật ký mỗi việc ghi "Bỏ mục tiêu «M»". Toast Hoàn tác khôi phục mục tiêu với trạng thái và thứ tự cũ, gắn lại đúng các việc và mẫu series đó. Mục tiêu đã xoá bị purge sau 30 ngày.
Truy về: NT-MT-10

### Channel

**FR-MT-36** Đổi channel của mục tiêu không đổi channel của việc. Đổi màu channel thì vạch màu của mục tiêu đổi theo. Xoá một channel còn mục tiêu thì mục tiêu chuyển sang channel nhận (FR-VIEC-63).
Truy về: NT-MT-01

### Agent

**FR-MT-37** Agent đọc được mục tiêu: tiêu đề, channel, tuần bắt đầu, trạng thái, việc và tổng thời gian. Agent tạo, sửa mục tiêu và gắn việc vào mục tiêu, ghi thẳng không cần duyệt; nhật ký của việc ghi tác nhân agent; mục tiêu và việc bị đổi có dòng trong khối Đã thay đổi, hoàn tác được theo FR-AG-31 đến 33. Agent hoàn thành và mở lại mục tiêu qua tool khi người dùng yêu cầu hay đã dặn (lời nhắn của lịch chạy, ghi nhớ); app không chặn thêm. Hoàn thành, mở lại của agent theo đúng FR-MT-06, 07 (thời điểm hoàn thành, Đang thực hiện hay Mới tạo) nhưng không vào lịch sử Ctrl+Z (ADR-0025, #18). Tool: `list_goals`, `save_goals`, `update_tasks` ([`mcp-local.md`](../mcp-local.md)); không có tool xoá mục tiêu (ADR-0033).
Truy về: NT-MT-11

**FR-MT-38** Nhóm Mục tiêu không có phím tắt riêng. Đường bàn phím để gắn việc vào mục tiêu là ⋯ › Đặt mục tiêu ở Chi tiết việc. Tab Tìm kiếm không tìm mục tiêu và không lọc việc theo mục tiêu.
Truy về: NT-MT-07

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-MT-01 | FR-MT-01, 02, 03, 04, 36 |
| NT-MT-02 | FR-MT-05, 06, 07, 08, 09, 10 |
| NT-MT-03 | FR-MT-11, 12, 13 |
| NT-MT-04 | FR-MT-14, 15, 16, 17, 18 |
| NT-MT-05 | FR-MT-19, 20, 22, 23, 24, 25, 26, 27 |
| NT-MT-06 | FR-MT-28 |
| NT-MT-07 | FR-MT-21, 31, 32, 33, 38 |
| NT-MT-08 | FR-MT-29, 30 |
| NT-MT-09 | FR-MT-34 |
| NT-MT-10 | FR-MT-35 |
| NT-MT-11 | FR-MT-37 |

## 7. Điểm suy ra khi viết

Những điểm #14 chưa nói thẳng, được suy ra khi viết FR hoặc khi sửa theo review độc lập. Đã duyệt 03/12/2026 (#39), giữ nguyên cách chọn channel theo tiêu đề mục tiêu:

- **Channel tự chọn của mục tiêu** (FR-MT-03) dựa trên tiêu đề của mục tiêu khác, rồi mục tiêu tạo gần nhất; không dựa trên tiêu đề việc.
- **Esc ở popup Thêm mục tiêu** hỏi "Bỏ mục tiêu đang viết?" như popup Thêm việc.
- **Mở lại khi gắn việc** (FR-MT-08) chỉ tính khi một việc trước đó không thuộc mục tiêu trở thành việc của nó; bản nhân bản là việc mới nên có tính. Khôi phục một việc từ thùng rác, bỏ hoàn thành một việc, "Cập nhật mọi lần…" khi các lần vốn đã gắn mục tiêu, và Hoàn tác không mở lại.
- **Popup hiện mọi việc đã xong** của mục tiêu, còn card chỉ hiện việc xong trong tuần đang xem.
- **Card không có việc nào** chỉ có phần đầu, không câu gợi ý (theo Q40: mục tiêu chưa có việc không cần gợi ý), vẫn nhận việc thả vào.
- **Dòng việc đã xong chưa có bản ghi** hiện Thực tế `--:--` (theo Q31), dù tổng của mục tiêu tính Kế hoạch của nó.
- **Vạch màu** theo màu channel của mục tiêu (ADR-0016, thay màu theo loại) có ở card và popup, không có ở cột Hôm nay (cột chỉ có icon và tiêu đề).
- **Lần bỏ lỡ** của series không hiện dòng trong mục tiêu, vẫn tính vào tổng.
- **Lần lặp vừa sinh** nằm cuối nhóm chưa xong của mục tiêu.
- **Rời màn rồi quay lại** thì tab Mục tiêu về tuần hiện tại, như tab Hôm nay ở màn Lưu trữ.
- **Footer xem tuần khác** thì hiện thêm khoảng ngày để người dùng biết đang xem tuần nào.
- **Kéo mục tiêu khi có mục tiêu đang ẩn** theo cùng quy tắc kéo khi đang lọc ở Drift.
- **Kéo một việc đã xong lên mục tiêu** thì vẫn gắn, việc vào nhóm đã xong.
- **Xoá mục tiêu** bỏ liên kết cả việc trong thùng rác và mẫu series; mục tiêu đã xoá bị purge sau 30 ngày như việc.
- **Tổng bằng 0** hiện `--:--`, giống Thực tế của việc chưa có bản ghi.
- **Việc nhắc lên kế hoạch:** lịch mở ở tháng hiện tại; việc nằm cuối nhóm chưa xong của ngày đã chọn; nhật ký ghi nguồn "Nhắc lên kế hoạch".
- **Ctrl+Z hoàn tác được việc tạo mục tiêu**, như tạo việc.
- **Tuần của thời điểm hoàn thành** tính theo ngày làm việc chứa nó (FR-MT-15), cùng cách với cột Hôm nay. Sửa theo #16 (ADR-0017): ngày làm việc nay là ngày lịch, nên hoàn thành lúc 02:00 sáng Thứ Hai thuộc Thứ Hai và tuần mới, không còn thuộc Chủ Nhật và tuần trước.

**Sửa theo #17 (#58):** lần chạy timer qua 00:00 tách thành hai bản ghi, mỗi ngày một bản (ADR-0022); tổng của mục tiêu cộng phần đang chạy (mục 3.8).
