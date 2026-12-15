# Nhóm Drift

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#35), sửa theo #15, #46, sửa theo #16 (#51), sửa theo #18 (#62), sửa FR-DRIFT-09 theo #74 (#79); sửa theo #24 (#95); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa theo kết quả prototype #115, #116 và #123

Flow, checklist nghiệm thu và FR của nhóm Drift. Nguồn là kết quả grilling ở #13 và vòng đời việc ở #7; chỗ hiện việc tới hạn sửa theo #15 ([ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)). Giờ trôi, ngày đã qua và bộ lọc sửa theo #16 ([`bang-va-lich.md`](bang-va-lich.md), [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md), [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md)). Mô hình dữ liệu và ràng buộc chung nằm ở [`SRS.md`](../SRS.md); mâu thuẫn thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Drift, Ngăn, Nháp, Keep / Let go, Trôi vào Drift, Số ngày bị hoãn. Test case: [`tests/drift.md`](../tests/drift.md).

Cả nhóm là **Bắt buộc**, kể cả ngăn, bộ lọc và kéo để đổi chỗ (#13).

Trên giao diện, Drift gọi là "Lưu trữ". Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Sáu ngăn; vào Drift vào ngăn nào, nằm ở đâu | Thuộc tính việc, popup Thêm việc và Chi tiết việc, phím chung: [`viec.md`](viec.md) |
| Màn Lưu trữ và tab Lưu trữ ở thanh bên | Thanh bên của Bảng và Lịch: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-09, FR-BL-20, FR-BL-21. Màn Lịch có tab Hôm nay, là đúng tab Hôm nay ở đây (FR-BL-20; thay "không có tab Hôm nay" của #15) |
| Tab Hôm nay và tab Lịch ở thanh bên của màn Lưu trữ | Quy tắc thả việc vào vùng chính của Bảng và Lịch (FR-BL-09, FR-BL-24, FR-BL-37), lưới 5 phút (FR-BL-18), cách vẽ tab Lịch (FR-BL-22), ngày đã qua (FR-BL-11 đến 13), dạng nút của bộ lọc (FR-BL-14): [`bang-va-lich.md`](bang-va-lich.md) |
| Đổi ngăn, đổi thứ tự, lọc | Màn Hôm nay và danh sách hôm nay, kể cả việc ở Drift hiện ké và xếp ngầm: [`hom-nay.md`](hom-nay.md). Phần hiện ké của FR-DRIFT-17 và FR-DRIFT-25 đã chuyển sang FR-HN-12 đến 16 (#46) |
| Việc trong Drift: Chi tiết việc, phím, hạn chót | Màn Tập trung, timer: [`tap-trung.md`](tap-trung.md) |
| Trôi vào Drift | Tab Agent, quyền của agent, khối Đã thay đổi: [`agent.md`](agent.md). Tool MCP: [`mcp-local.md`](../mcp-local.md) |
| Quy tắc chọn việc hỏi Keep / Let go, xếp Nháp vào ngăn khi agent dọn Drift | Hiệu năng (PERF-08): `tests/chung.md` (#29) |

## 2. Ngăn

Drift là danh sách chờ duy nhất, chia thành sáu ngăn, xếp từ trên xuống:

| # | Ngăn | Ý định |
|---|---|---|
| 1 | Nháp | Chưa nghĩ khi nào làm. Ngăn mặc định |
| 2 | 1–2 tuần tới | Làm trong vài tuần tới |
| 3 | Tháng tới | Làm trong tháng tới |
| 4 | Quý tới | Làm trong quý tới |
| 5 | Năm tới | Làm trong năm tới |
| 6 | Một ngày nào đó | Không có mốc |

- Mỗi việc ở Drift nằm ở đúng một ngăn. Ngăn chỉ ghi ý định: không gắn với ngày nào, việc không tự chuyển ngăn theo thời gian, ngăn không có nhắc.
- Việc ở Drift giữ thêm ba giá trị: **ngăn**, **thời điểm vào ngăn** (đặt lại mỗi khi việc vào Drift hoặc đổi ngăn; đổi thứ tự trong ngăn không đặt lại), **thời điểm Keep gần nhất** (trống cho tới lần Keep đầu). Việc rời Drift thì bỏ cả ba (SRS mục 2).
- Không có số đếm: tab, đầu màn và tiêu đề ngăn không hiện số việc; dòng việc không hiện việc đã ở Drift bao lâu.
- Drift không giới hạn số việc (PERF-08).

## 3. Flow

### 3.1 Màn Lưu trữ

```
Lưu trữ              [Channel] [Ưu tiên]               [+ Thêm việc]
                     (nút Channel, nút Ưu tiên; khi lọc: [#Cá nhân +2 ×] [Gấp +1 ×])
▾ Nháp                                                         [+]
    ○ Gọi thợ sửa máy lạnh                     Cá nhân
    ○ Đọc tài liệu Tauri                       Công việc · 1g
▾ 1–2 tuần tới                                                 [+]
    ○ Đặt lịch khám răng                       Cá nhân · Hạn 18/12
▸ Tháng tới                                                    [+]
▾ Quý tới                                                      [+]
    (ngăn trống: vùng thả mỏng)
▸ Năm tới                                                      [+]
▸ Một ngày nào đó                                              [+]
```

- **Vào:** mục Lưu trữ trên thanh điều hướng trái (sau Tập trung), Ctrl+5.
- **Sáu tiêu đề ngăn luôn hiện**, kể cả ngăn trống, để còn chỗ thả việc vào. Ngăn trống đang mở hiện một vùng thả mỏng.
- **Thu gọn:** bấm tiêu đề ngăn để thu gọn hoặc mở. Ngăn nào đang thu gọn là cài đặt của máy, dùng chung giữa màn và tab Lưu trữ. Mặc định mọi ngăn đều mở.
- **Dòng việc:** dùng chung dòng việc ([viec.md mục 3.15](viec.md#315-dòng-việc)). Trong màn và tab Lưu trữ, dòng việc không hiện nhãn ngăn và không hiện ngày.
- **Drift trống:** sáu ngăn vẫn hiện, đầu màn có một câu trạng thái trống.
- **Thanh bên phải** có các tab Hôm nay, Lịch, Mục tiêu, Tìm kiếm, Agent; không có tab Lưu trữ (nguyên tắc thanh bên, PRD mục 5.1).

### 3.2 Tab Hôm nay và tab Lịch ở màn Lưu trữ

Hai tab là bản gọn của Hôm nay và Lịch, để xếp việc từ Drift vào một ngày mà không rời màn Lưu trữ.

- **Ngày đang xem:** mặc định hôm nay. Đầu tab có nút ‹ › để lùi hoặc tiến một ngày và một ô chọn ngày trên lịch. Hai tab dùng chung ngày đang xem. Rời màn Lưu trữ rồi quay lại thì ngày đang xem về hôm nay.
- **Tab Hôm nay:** danh sách việc của ngày đang xem. Khi đang xem hôm nay, tab hiện đúng danh sách hôm nay như màn Hôm nay, kể cả việc hiện ké (ADR-0015, #15). Thả một việc từ Drift vào: việc có ngày dự định là ngày đó, nằm đúng chỗ thả trong nhóm chưa xong; thả vào nhóm đã xong thì nằm cuối nhóm chưa xong. Tab Hôm nay của màn Lịch là đúng tab này (FR-BL-20).
- **Tab Lịch:** lịch một ngày của ngày đang xem, vẽ như kiểu xem Ngày của màn Lịch (FR-BL-22): trục 00:00–24:00, ngoài giờ làm tô nhạt, timebox đã đặt, timebox tạm, sự kiện Google. Thả một việc vào một giờ: việc có ngày dự định là ngày đó và một **timebox đã đặt** bắt đầu ở giờ thả (lưới 5 phút, FR-BL-18), dài bằng Kế hoạch (Kế hoạch luôn có, #15). Timebox vẫn tạo khi trùng giờ bận. Kế hoạch không đổi (FR-BL-24).
- **Ngày đã qua:** mờ một bậc, layout giữ nguyên (FR-BL-11). Hai tab vẫn nhận việc thả vào, và việc thả vào **thành Hoàn thành ở ngày đó** (FR-BL-12):
  - thả vào một giờ trên tab Lịch: timebox đã đặt nằm đúng chỗ thả, dài bằng Kế hoạch; thời điểm hoàn thành là cuối timebox;
  - thả vào tab Hôm nay: thời điểm hoàn thành là 23:59 của ngày đó;
  - việc rời Drift, nằm trong nhóm đã xong theo thời điểm hoàn thành; không tạo bản ghi thời gian.

  (#16, ADR-0019; thay "ngày đã qua không nhận việc thả vào" của #13.)
- Thả xong có toast Hoàn tác, như kéo việc sang ngày khác (viec.md mục 3.10). Một lần Hoàn tác đưa việc về đúng chỗ cũ trong Drift.

### 3.3 Tab Lưu trữ ở Hôm nay, Bảng, Lịch

- Tab Lưu trữ là bản gọn của cùng bộ phận với màn Lưu trữ: sáu ngăn, thu gọn hoặc mở, bộ lọc, nút "+ Thêm việc", nút + của từng ngăn, kéo để đổi chỗ và đổi ngăn.
- Trạng thái thu gọn và bộ lọc dùng chung với màn Lưu trữ.
- **Kéo từ tab vào vùng chính** (danh sách Hôm nay, một cột Bảng, một giờ trên Lịch): việc rời Drift, nhận ngày (và timebox nếu thả vào giờ) theo chỗ thả. Thả vào danh sách Hôm nay: việc nhận ngày đang xem, đúng chỗ thả trong nhóm chưa xong; thả vào nhóm đã xong thì nằm cuối nhóm chưa xong. Thả vào một cột Bảng: theo FR-BL-09. Thả vào một giờ trên Lịch: timebox đã đặt theo FR-BL-24. Thả vào một ô Tháng: việc nhận ngày đó, không có timebox (FR-BL-37). Ngày đã qua nhận việc thả vào, và việc thành Hoàn thành ở ngày đó (FR-BL-12; thay "ngày đã qua không nhận việc thả vào" của #15).
- **Kéo từ vùng chính vào tab:** việc vào Drift theo mục 3.5.

### 3.4 Thêm việc vào Drift

| Bấm thêm ở | Chip Ngày của popup Thêm việc | Việc mới nằm ở |
|---|---|---|
| Nút "+ Thêm việc" ở đầu màn hoặc tab Lưu trữ | Lưu trữ · Nháp | Cuối Nháp |
| Phím N ở màn Lưu trữ | Lưu trữ · Nháp | Cuối Nháp |
| Nút + của một ngăn | Lưu trữ · <ngăn đó> | Cuối ngăn đó |
| Cửa sổ Thêm việc nhanh | Lưu trữ · Nháp | Cuối Nháp |
| Popup chi tiết mục tiêu | Lưu trữ · Nháp, gắn sẵn mục tiêu, channel của mục tiêu (#14) | Cuối Nháp |

Đổi chip Ngày trong popup sang ngăn khác hay sang một ngày thì việc theo chip. Ctrl+Enter giữ chip Ngày, kể cả ngăn (FR-VIEC-05).

### 3.5 Vào Drift: ngăn nào, nằm đâu

Việc vào **Nháp**, trừ khi người dùng tự chọn ngăn.

| Đường vào | Ngăn | Vị trí |
|---|---|---|
| Phím D (kể cả trên việc dở hiện ké ở Hôm nay, #15); chip Ngày hoặc icon lịch trên dòng việc chọn "Lưu trữ" mà không chọn ngăn; Thêm việc nhanh | Nháp | Cuối Nháp |
| Chip Ngày (popup Thêm việc, Chi tiết việc) hoặc icon lịch trên dòng việc (#15) chọn một ngăn | Ngăn đó | Cuối ngăn |
| Nút + của một ngăn | Ngăn đó | Cuối ngăn |
| Kéo thả vào một ngăn đang mở | Ngăn đó | Đúng chỗ thả |
| Kéo thả lên tiêu đề của một ngăn, đang mở hay đang thu gọn (#116) | Ngăn đó | Cuối ngăn |
| Agent tạo việc hay chuyển việc vào Drift | Ngăn agent chọn; không chọn thì Nháp (mục 3.11) | Cuối ngăn |
| Trôi vào Drift | Nháp | Cuối Nháp (mục 3.10) |
| Khôi phục từ thùng rác | Ngăn trước khi xoá | Cuối ngăn |

- Việc rời Drift rồi quay lại thì đi theo bảng trên như một lần vào mới: thời điểm vào ngăn đặt lại, thời điểm Keep bị bỏ.
- **Lần lặp** không vào Drift bằng bất kỳ đường nào (FR-VIEC-44): màn và tab Lưu trữ không nhận, con trỏ hiện dấu cấm.
- **Việc Hoàn thành** kéo vào Lưu trữ không có tác dụng (FR-VIEC-19).
- Vào Drift thì timebox chưa diễn ra bị gỡ, timer đang chạy dừng (FR-VIEC-20, 21).

### 3.6 Đổi ngăn và đổi thứ tự

- **Kéo** một việc lên xuống trong ngăn để đổi thứ tự, hoặc sang ngăn khác (đúng chỗ thả, hoặc cuối ngăn nếu thả lên tiêu đề ngăn, đang mở hay thu gọn, #116).
- **Chip Ngày** trong Chi tiết việc hiện "Lưu trữ · <ngăn>"; menu của chip liệt kê sáu ngăn, chọn ngăn khác thì việc vào cuối ngăn đó.
- Đổi ngăn không có toast; Ctrl+Z hoàn tác được. Nhật ký ghi "Chuyển sang ngăn <ngăn>". Đổi thứ tự không ghi nhật ký (viec.md mục 3.11).
- Bản 1.0 không có phím riêng để đổi ngăn (để sau 1.0).

### 3.7 Lấy việc ra khỏi Drift

- Kéo vào tab Hôm nay hoặc tab Lịch ở màn Lưu trữ (mục 3.2).
- Kéo từ tab Lưu trữ vào vùng chính của Hôm nay, Bảng, Lịch (mục 3.3).
- Kéo vào một ngày đã qua, ở bất kỳ chỗ nào ở trên: việc rời Drift và thành Hoàn thành ở ngày đó (FR-BL-12).
- Phím T: vào hôm nay, cuối nhóm chưa xong. Trên một việc đang hiện ké ở danh sách hôm nay: [`hom-nay.md`](hom-nay.md) mục 3.6.
- Việc ở Drift đang hiện ké trong danh sách hôm nay được xếp ngầm vào hôm nay khi người dùng làm việc với nó trên danh sách: [`hom-nay.md`](hom-nay.md) mục 3.6, FR-HN-15.
- Chip Ngày trong Chi tiết việc, hoặc icon lịch trên dòng việc (#15): chọn một ngày.
- Bấm ô xong: việc Hoàn thành, ngày dự định thành hôm nay (#7, FR-VIEC-18).

Rời Drift thì việc mất ngăn, thời điểm vào ngăn và thời điểm Keep. Kéo sang một ngày và phím T có toast Hoàn tác; xong không có toast, Ctrl+Z hoàn tác được (viec.md mục 3.10). Xếp ngầm việc hiện ké: [`hom-nay.md`](hom-nay.md) mục 3.6. Nhật ký ghi ra khỏi Drift (viec.md mục 3.11).

### 3.8 Lọc

- Đầu màn và đầu tab Lưu trữ có hai bộ lọc: **Channel** (chọn nhiều channel) và **Ưu tiên** (chọn nhiều mức trong Gấp, Cao, Trung bình, Thấp).
- Một việc hiện khi channel của nó nằm trong các channel đã chọn **và** mức của nó nằm trong các mức đã chọn. Bộ nào chưa chọn gì thì không lọc theo bộ đó.
- Bộ lọc áp cho cả sáu ngăn. Ngăn không có việc khớp vẫn hiện tiêu đề.
- **Mỗi bộ lọc là một nút**, theo quy tắc chung FR-BL-14 (#16; thay dòng "Đang lọc · Bỏ lọc" của #13):

  ```
  Chưa lọc:         [Channel]         [Ưu tiên]
  Một giá trị:      [#Cá nhân ×]      [Gấp ×]
  Nhiều giá trị:    [#Cá nhân +2 ×]   [Gấp +1 ×]
  ```

  - Chưa lọc thì hai nút ghi tên bộ lọc, `Channel` và `Ưu tiên`, để phân biệt được hai nút. Chọn một giá trị thì nút ghi giá trị đó kèm ×; channel có chấm màu như dropdown channel (FR-VIEC-74). Chọn nhiều thì ghi giá trị đứng đầu kèm `+n ×`: channel theo thứ tự channel, mức theo thứ tự Gấp, Cao, Trung bình, Thấp.
  - Bấm phần tên thì mở lại danh sách chọn. Bấm × thì bỏ lọc của bộ đó; bộ kia giữ nguyên.
  - Không có dòng "Đang lọc · Bỏ lọc".
- Không có việc nào khớp thì hiện một câu trạng thái, kèm một nút Bỏ lọc bỏ cả hai bộ.
- Bộ lọc dùng chung giữa màn và tab Lưu trữ, nên đổi màn không làm mất. Ẩn cửa sổ xuống khay vẫn giữ; thoát hẳn app thì mất, để không có việc nào bị giấu mà người dùng quên mất.
- **Kéo khi đang lọc:** việc thả xuống nằm ngay sau việc đang hiện phía trên chỗ thả, hoặc đầu ngăn nếu không có việc nào phía trên. Việc bị ẩn giữ nguyên vị trí.
- Việc mới thêm khi đang lọc mà không khớp bộ lọc vẫn hiện cho tới khi đổi bộ lọc hoặc rời màn, để người dùng thấy việc vừa thêm.
- Không có ô tìm riêng: Ctrl+F mở tab Tìm kiếm ở thanh bên như mọi màn khác (FR-VIEC-64).
- Không có chọn nhiều việc và "Xoá tất cả" (để sau 1.0).

### 3.9 Việc trong Drift

- **Chi tiết việc:** không có nút Bắt đầu và ô Thực tế; vẫn có Kế hoạch. Chip Ngày hiện "Lưu trữ · <ngăn>". Bản ghi thời gian cũ của việc vẫn được giữ và hiện lại khi việc về một ngày.
- **Phím ở màn Lưu trữ:**

  | Phím | Tác dụng |
  |---|---|
  | ↑ ↓ | Chọn việc, đi xuyên các ngăn đang mở, bỏ qua ngăn thu gọn |
  | Enter | Mở Chi tiết việc |
  | T | Vào hôm nay |
  | N | Thêm việc vào Nháp |
  | 1 / 2 / 3 / 4, Ctrl+D, Delete, Ctrl+Z | Như viec.md mục 3.14. Bản nhân bản nằm ngay dưới bản gốc, cùng ngăn |
  | Space | Không có tác dụng |
  | F, D | Không có tác dụng với việc ở Drift, ở mọi chỗ |

  Ô xong trên dòng việc vẫn bấm được.
- **Màn Tập trung** không cho chọn việc ở Drift. Dòng việc của việc ở Drift không có nút ▶ (FR-VIEC-72), ở mọi chỗ.
- **Hạn chót:** việc ở Drift có hạn chót hôm nay hoặc đã qua thì vẫn ở Drift, đúng ngăn và vị trí; không có gì tự xảy ra. Hạn chót đã qua thì dòng việc có tag "Quá hạn", ở mọi chỗ. Việc đó hiện ké trong danh sách hôm nay: [`hom-nay.md`](hom-nay.md) mục 3.5 (#15, ADR-0015).
- **Ngoài Lưu trữ** (Tìm kiếm, danh sách hôm nay), dòng việc hiện nhãn "Lưu trữ · <ngăn>" thay cho ngày dự định (FR-VIEC-69). Popup chi tiết mục tiêu và card ở tab Mục tiêu chỉ hiện tên ngăn (#14).

### 3.10 Trôi vào Drift

**Điều kiện.** Một việc đủ điều kiện trôi khi cả bốn điều đúng:

1. Việc là việc dở (Đã xếp, chưa xong, ngày dự định trước hôm nay).
2. Đã hết ngày thứ 4 của số ngày bị hoãn.
3. Việc không có hạn chót hôm nay hoặc đã qua: việc tới hạn hôm nay không trôi, kể cả khi hạn chưa tới giờ (#115).
4. Việc không phải instance.

Không có ngoại lệ nào khác: việc vừa có bản ghi thời gian, vừa xong subtask hay đang chạy timer vẫn trôi.

**Số ngày bị hoãn** đếm các ngày nằm trong lịch làm việc **hiện tại**, từ ngày dự định tới hôm qua, kể cả ngày dự định nếu nó nằm trong lịch. Đổi ngày dự định thì đếm lại. Đổi lịch làm việc (sau 1.0; bản 1.0 cố định Thứ Hai–Thứ Sáu, #74) thì đếm lại cho cả những ngày đã qua; việc đã trôi trước đó không quay ra lại.

| Lịch làm việc | Ngày dự định | Bốn ngày được đếm | Trôi lúc |
|---|---|---|---|
| T2–T6 | T2 07/12 | T2, T3, T4, T5 | T6 11/12 00:00 |
| T2–T6 | T5 10/12 | T5, T6, T2 14/12, T3 15/12 | T4 16/12 00:00 |
| T2–T6 | T7 12/12 (ngoài lịch) | T2 14/12, T3, T4, T5 17/12 | T6 18/12 00:00 |
| Cả tuần | T5 10/12 | T5, T6, T7, CN | T2 14/12 00:00 |

**Bước trôi** chạy khi mở app và lúc sang ngày mới (00:00) khi app đang chạy, kể cả lúc ở khay (ADR-0017; thay "mốc đầu ngày"). Nó chuyển vào **cuối Nháp** mọi việc đủ điều kiện có thời điểm trôi (xem dưới) không muộn hơn hiện tại. Việc có thời điểm trôi còn ở phía trước thì chờ tới lúc đó, nên việc chỉ trôi lúc 00:00:

- Nhiều việc trôi cùng lúc thì xếp theo ngày dự định cũ (cũ trước), rồi theo thứ tự cũ trong ngày.
- Timebox chưa diễn ra bị gỡ; timer đang chạy dừng và lưu bản ghi thời gian (FR-VIEC-20, 21).
- Không có thông báo. Không có toast. Không hoàn tác được (FR-VIEC-56).
- Chạy lại bao nhiêu lần cũng cho cùng kết quả (CLD-09).

**Thời điểm trôi** ghi vào nhật ký là mốc muộn hơn trong hai mốc (SRS mục 2.5):

- 00:00 ngay sau ngày thứ 4 của số ngày bị hoãn;
- 00:00 đầu tiên sau lần chạy trước của bước trôi.

Chưa có lần chạy trước (hồ sơ mới, hoặc vừa nhập dữ liệu thay thế toàn bộ) thì chỉ dùng mốc thứ nhất.

Nhờ mốc thứ hai, nhật ký không bao giờ ghi một thời điểm mà lúc đó người dùng còn thấy việc hiện ké trong danh sách hôm nay. Ví dụ: người dùng bỏ hạn chót đã qua của một việc dở lúc T2 14/12 10:00, thì việc trôi lúc T3 15/12 00:00, không phải lúc 10:00 hay một lần 00:00 trước đó; thoát app rồi mở lại lúc 15:00 cùng ngày cũng không làm việc trôi sớm hơn. App tắt nhiều ngày thì mốc thứ nhất là mốc muộn hơn, nên nhật ký ghi đúng lúc lẽ ra việc trôi (TC-XN-08).

Nhật ký ghi "Trôi vào Lưu trữ", tác nhân hệ thống. `updated_at` của việc vẫn theo đồng hồ máy (CLD-07).

### 3.11 Agent dọn Drift

Bản 1.0 không có bước cố định nào để dọn Drift ([ADR-0023](../../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md), #18, thay các bước của Weekly Settle). Agent dọn Drift trong cuộc trò chuyện khi người dùng nhờ hoặc khi tới một lịch chạy, theo hướng dẫn của harness ([`agent.md`](agent.md) mục 3.3). Agent ghi thẳng, không có thẻ duyệt; mỗi việc agent đổi là một dòng trong khối Đã thay đổi, hoàn tác được ở đó ([ADR-0025](../../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), FR-AG-29 đến 33). Không có agent thì người dùng tự sắp và xoá việc ở Drift.

**Việc đến lượt hỏi Keep / Let go:**

- Việc thoả cả ba:
  - ở một ngăn khác Nháp;
  - thời điểm vào ngăn trước 00:00 Thứ Hai của tuần hiện tại, tức tuần chứa lúc agent đọc (ADR-0017);
  - chưa được Keep ở tuần hiện tại và ba tuần trước đó (Keep ở tuần W thì hỏi lại từ tuần W+4, tuần theo ISO).
- App tính danh sách này và đưa cho agent qua tool `get_drift_review` ([`mcp-local.md`](../mcp-local.md) mục 5.4), xếp theo ngăn rồi theo thứ tự trong ngăn. Harness dặn agent chỉ hỏi những việc này (điểm suy ra ở mục 7).

**Tác dụng của Keep / Let go:**

- Let go: agent chuyển việc vào thùng rác.
- Keep: agent gọi `review_drift` với `keep`, thời điểm Keep của việc thành lúc ghi; việc giữ nguyên ngăn và vị trí.
- Việc agent không hỏi, hay người dùng không trả lời, thì không đổi và không được tính là Keep.

**Xếp Nháp vào ngăn:** agent chuyển việc ở Nháp sang ngăn nó chọn, khác Nháp, hoặc Let go việc đó. Việc vào cuối ngăn mới; nhật ký ghi tác nhân agent.

**Agent tạo hay chuyển việc vào Drift** (dọn Drift hay bất kỳ lúc nào): việc vào thẳng ngăn agent chọn, cuối ngăn. Tool `create_tasks` nhận tham số ngăn `bin`, mặc định Nháp; `update_tasks` với `bin` chuyển việc vào ngăn ([`mcp-local.md`](../mcp-local.md) mục 5.10, 5.11).

## 4. Checklist nghiệm thu

- [ ] **NT-DRIFT-01** Mỗi việc chưa xếp ngày nằm ở một trong sáu ngăn; việc mặc định vào Nháp, người dùng tự chọn ngăn khi muốn.
- [ ] **NT-DRIFT-02** Xem và sắp Drift ở màn Lưu trữ và ở tab Lưu trữ của các màn khác, không thấy số đếm nào.
- [ ] **NT-DRIFT-03** Đổi thứ tự và đổi ngăn được bằng kéo hoặc chip Ngày, hoàn tác được.
- [ ] **NT-DRIFT-04** Lọc được Drift theo channel và Priority mà không có việc nào bị giấu lâu dài.
- [ ] **NT-DRIFT-05** Xếp được việc từ Drift vào một ngày hay một giờ cụ thể ngay ở màn Lưu trữ, kể cả ghi lại việc đã làm ở một ngày đã qua.
- [ ] **NT-DRIFT-06** Việc trong Drift gọn: không bắt đầu tập trung được, không có thời gian thực tế; việc tới hạn vẫn hiện ké trong danh sách hôm nay.
- [ ] **NT-DRIFT-07** Việc dở trôi vào Nháp đúng lúc, lặng lẽ, kể cả khi app tắt nhiều ngày.
- [ ] **NT-DRIFT-08** Khi agent dọn Drift, nó chỉ hỏi Keep / Let go những việc đáng hỏi, không hỏi lại việc vừa Keep; agent xếp việc ở Nháp và việc nó tạo vào ngăn hợp ý định, xem lại và hoàn tác được.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Ngăn

**FR-DRIFT-01** Drift có đúng sáu ngăn theo thứ tự: Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó. Mỗi việc ở Drift nằm ở đúng một ngăn. Việc không tự chuyển ngăn theo thời gian; ngăn không có nhắc.
Truy về: NT-DRIFT-01

**FR-DRIFT-02** Việc vào Drift vào ngăn và vị trí theo bảng ở mục 3.5: Nháp, trừ khi người dùng tự chọn ngăn bằng nút + của ngăn, kéo thả, chip Ngày, hoặc agent đặt thẳng một ngăn (FR-DRIFT-33). Việc vào cuối ngăn, trừ kéo thả vào một ngăn đang mở thì nằm đúng chỗ thả.
Truy về: NT-DRIFT-01

**FR-DRIFT-03** Khôi phục một việc đã xoá khi đang ở Drift thì việc về đúng ngăn cũ, ở cuối ngăn.
Truy về: NT-DRIFT-01

**FR-DRIFT-04** Việc ở Drift lưu ngăn, thời điểm vào ngăn và thời điểm Keep gần nhất. Thời điểm vào ngăn đặt lại khi việc vào Drift hoặc đổi ngăn, không đặt lại khi đổi thứ tự. Việc rời Drift thì bỏ cả ba giá trị.
Truy về: NT-DRIFT-01

### Màn và tab Lưu trữ

**FR-DRIFT-05** Màn Lưu trữ nằm trên thanh điều hướng trái sau Tập trung, mở bằng Ctrl+5. Vùng chính gồm hai bộ lọc, nút "+ Thêm việc" và sáu ngăn luôn hiện đủ kể cả khi trống; mỗi ngăn có tiêu đề và nút +.
Truy về: NT-DRIFT-02

**FR-DRIFT-06** Màn Lưu trữ, tab Lưu trữ và tiêu đề ngăn không hiện số việc. Dòng việc không hiện việc đã ở Drift bao lâu. Trong màn và tab Lưu trữ, dòng việc không hiện nhãn ngăn.
Truy về: NT-DRIFT-02

**FR-DRIFT-07** Bấm tiêu đề ngăn thì thu gọn hoặc mở ngăn đó. Ngăn nào đang thu gọn là cài đặt của máy, dùng chung giữa màn và tab Lưu trữ, giữ qua các lần mở app. Mặc định mọi ngăn đều mở.
Truy về: NT-DRIFT-02

**FR-DRIFT-08** Ngăn trống đang mở hiện một vùng thả. Drift không có việc nào thì đầu màn hiện câu trạng thái trống, sáu ngăn vẫn hiện.
Truy về: NT-DRIFT-02

**FR-DRIFT-09** Thanh bên phải của màn Lưu trữ có các tab Hôm nay, Lịch, Mục tiêu, Tìm kiếm, Agent (Agent luôn hiện; chưa kết nối Claude Code thì là khối hướng dẫn kết nối, FR-AG-02); không có tab Lưu trữ.
Truy về: NT-DRIFT-05

**FR-DRIFT-10** Tab Hôm nay và tab Lịch ở màn Lưu trữ hiện một ngày, mặc định hôm nay, có nút ‹ › lùi hoặc tiến một ngày và ô chọn ngày trên lịch. Hai tab dùng chung ngày đang xem. Rời màn Lưu trữ rồi quay lại thì ngày đang xem về hôm nay. Khi đang xem hôm nay, tab Hôm nay hiện đúng danh sách hôm nay, kể cả việc hiện ké (ADR-0015, #15). Tab Lịch vẽ một ngày như kiểu xem Ngày của màn Lịch (FR-BL-22). Ngày đang xem đã qua thì hai tab mờ một bậc, layout giữ nguyên (FR-BL-11). Tab Hôm nay của màn Lịch là đúng tab Hôm nay này (FR-BL-20) (#16).
Truy về: NT-DRIFT-05

**FR-DRIFT-11** Thả một việc từ Drift vào tab Hôm nay thì việc có ngày dự định là ngày đang xem, đúng chỗ thả trong nhóm chưa xong. Thả vào một giờ trên tab Lịch thì việc có ngày đó và một timebox đã đặt bắt đầu ở giờ thả (lưới 5 phút, FR-BL-18), dài bằng Kế hoạch; Kế hoạch không đổi. Ngày đang xem đã qua thì việc thả vào thành Hoàn thành ở ngày đó theo FR-BL-12: thả vào một giờ thì thời điểm hoàn thành là cuối timebox, thả vào tab Hôm nay thì là 23:59 của ngày đó. Có toast Hoàn tác (#16, ADR-0019; thay "ngày đang xem đã qua thì hai tab không nhận việc thả vào").
Truy về: NT-DRIFT-05

**FR-DRIFT-12** Thanh bên của Hôm nay, Bảng và Lịch có tab Lưu trữ: sáu ngăn, thu gọn, bộ lọc, nút "+ Thêm việc", nút + của ngăn, kéo để đổi chỗ và đổi ngăn, như màn Lưu trữ. Kéo việc từ tab vào vùng chính thì việc rời Drift theo chỗ thả (FR-BL-09, FR-BL-24, FR-BL-37; ngày đã qua theo FR-BL-12); kéo việc từ vùng chính vào tab thì việc vào Drift theo FR-DRIFT-02.
Truy về: NT-DRIFT-02

### Thêm việc

**FR-DRIFT-13** Nút "+ Thêm việc" của màn hoặc tab Lưu trữ và phím N ở màn Lưu trữ mở popup Thêm việc với chip Ngày "Lưu trữ · Nháp". Nút + của một ngăn mở popup với chip Ngày "Lưu trữ · <ngăn đó>". Lưu thì việc vào cuối ngăn trên chip.
Truy về: NT-DRIFT-01

### Đổi ngăn và thứ tự

**FR-DRIFT-14** Kéo một việc trong màn hoặc tab Lưu trữ để đổi thứ tự trong ngăn, hoặc sang ngăn khác (đúng chỗ thả; cuối ngăn nếu thả lên tiêu đề ngăn, đang mở hay thu gọn, #116). Menu chip Ngày của một việc ở Drift liệt kê sáu ngăn; chọn ngăn khác thì việc vào cuối ngăn đó.
Truy về: NT-DRIFT-03

**FR-DRIFT-15** Đổi ngăn không có toast, Ctrl+Z hoàn tác được, nhật ký ghi "Chuyển sang ngăn <ngăn>". Đổi thứ tự không ghi nhật ký.
Truy về: NT-DRIFT-03

**FR-DRIFT-16** Màn và tab Lưu trữ không nhận một lần lặp hay một việc Hoàn thành kéo vào: con trỏ hiện dấu cấm, thả ra không có gì đổi.
Truy về: NT-DRIFT-03

### Ra khỏi Drift

**FR-DRIFT-17** Việc rời Drift khi được kéo vào một ngày (tab Hôm nay, tab Lịch, vùng chính của Hôm nay, Bảng, Lịch; kể cả một ngày đã qua, khi đó việc thành Hoàn thành theo FR-BL-12), bấm T, chọn một ngày ở chip Ngày hoặc icon lịch trên dòng việc, bấm xong, hoặc khi được xếp ngầm vào hôm nay lúc đang hiện ké (FR-HN-15). Kéo sang một ngày và T có toast Hoàn tác. Xong không có toast, Ctrl+Z hoàn tác được (#14). Nhật ký ghi việc ra khỏi Drift. (Phần hiện ké chuyển sang FR-HN-15, 16 ở #46.)
Truy về: NT-DRIFT-05

### Lọc

**FR-DRIFT-18** Bộ lọc Channel và Ưu tiên chọn được nhiều giá trị. Việc hiện khi khớp cả hai bộ; bộ chưa chọn gì thì không lọc. Bộ lọc áp cho cả sáu ngăn và dùng chung giữa màn và tab Lưu trữ.
Truy về: NT-DRIFT-04

**FR-DRIFT-19** Mỗi bộ lọc (Channel, Ưu tiên) là một nút theo FR-BL-14: chưa lọc thì nút ghi tên bộ lọc (`Channel`, `Ưu tiên`); chọn một giá trị thì ghi `#Cá nhân ×` (channel kèm chấm màu) hay `Gấp ×`; chọn nhiều thì `#Cá nhân +2 ×` hay `Gấp +1 ×`, tên là giá trị đứng đầu theo thứ tự channel hay thứ tự mức. Bấm phần tên thì mở lại danh sách chọn; bấm × thì bỏ lọc của bộ đó, bộ kia giữ nguyên. Không có dòng "Đang lọc · Bỏ lọc". Không việc nào khớp thì hiện câu trạng thái kèm một nút bỏ cả hai bộ lọc. Ngăn không có việc khớp vẫn hiện tiêu đề (#16; thay dòng "Đang lọc · Bỏ lọc" của #13).
Truy về: NT-DRIFT-04

**FR-DRIFT-20** Bộ lọc giữ khi ẩn cửa sổ xuống khay, mất khi thoát hẳn app. Việc mới thêm khi đang lọc mà không khớp bộ lọc vẫn hiện cho tới khi đổi bộ lọc hoặc rời màn.
Truy về: NT-DRIFT-04

**FR-DRIFT-21** Kéo khi đang lọc: việc thả xuống nằm ngay sau việc đang hiện phía trên chỗ thả, hoặc đầu ngăn nếu không có việc nào phía trên. Việc bị ẩn giữ nguyên vị trí.
Truy về: NT-DRIFT-04

### Việc trong Drift

**FR-DRIFT-22** Chi tiết việc của một việc ở Drift không có nút Bắt đầu và ô Thực tế; có Kế hoạch; chip Ngày hiện "Lưu trữ · <ngăn>". Bản ghi thời gian của việc vẫn giữ và hiện lại trong ô Thực tế khi việc về một ngày.
Truy về: NT-DRIFT-06

**FR-DRIFT-23** Ở màn Lưu trữ: ↑ ↓ đi xuyên các ngăn đang mở, bỏ qua ngăn thu gọn; T đưa việc vào hôm nay; N thêm việc vào Nháp; Space không có tác dụng. Ở mọi chỗ, F và D không có tác dụng với việc ở Drift. Ô xong trên dòng việc vẫn bấm được. Ctrl+D tạo bản sao ngay dưới bản gốc, cùng ngăn.
Truy về: NT-DRIFT-06

**FR-DRIFT-24** Màn Tập trung không cho chọn một việc ở Drift để làm. Dòng việc của việc ở Drift không có nút ▶ (FR-VIEC-72).
Truy về: NT-DRIFT-06

**FR-DRIFT-25** Việc ở Drift có hạn chót hôm nay hoặc đã qua vẫn ở Drift, đúng ngăn và vị trí; không có thay đổi nào tự xảy ra. Hạn chót đã qua thì dòng việc có tag "Quá hạn" ở mọi chỗ, kể cả màn và tab Lưu trữ (ADR-0015). Việc đó hiện ké trong danh sách hôm nay theo FR-HN-12 đến 14 (phần hiện ké chuyển sang `hom-nay.md` ở #46).
Truy về: NT-DRIFT-06

### Trôi vào Drift

**FR-DRIFT-26** Một việc đủ điều kiện trôi khi: là việc dở; đã hết ngày thứ 4 của số ngày bị hoãn (đếm theo lịch làm việc hiện tại, kể cả ngày dự định nếu nó nằm trong lịch, đếm lại khi đổi ngày dự định); không có hạn chót hôm nay hoặc đã qua (việc tới hạn hôm nay không trôi, #115); không phải instance. Không có ngoại lệ cho việc có hoạt động gần đây. Đổi lịch làm việc (sau 1.0, #74) không đưa việc đã trôi ra khỏi Drift.
Truy về: NT-DRIFT-07

**FR-DRIFT-27** Bước trôi chạy khi mở app và lúc sang ngày mới (00:00) khi app đang chạy, kể cả ở khay. Nó chuyển vào cuối Nháp mọi việc đủ điều kiện có thời điểm trôi (FR-DRIFT-28) không muộn hơn hiện tại, nên việc chỉ trôi lúc 00:00; xếp theo ngày dự định cũ rồi thứ tự cũ. Chạy lại cho cùng kết quả (CLD-09) (ADR-0017; thay "mốc đầu ngày").
Truy về: NT-DRIFT-07

**FR-DRIFT-28** Mỗi việc trôi có một dòng nhật ký "Trôi vào Lưu trữ", tác nhân hệ thống, với thời điểm là mốc muộn hơn giữa 00:00 ngay sau ngày thứ 4 của số ngày bị hoãn và 00:00 đầu tiên sau lần chạy trước của bước trôi (ADR-0017); chưa có lần chạy trước thì chỉ dùng mốc thứ nhất. Không có thông báo, không có toast, không hoàn tác được. Timebox chưa diễn ra bị gỡ; timer đang chạy dừng và lưu bản ghi, và timebox đang diễn ra kết thúc lúc trôi, như khi xong việc (FR-BL-32).
Truy về: NT-DRIFT-07

### Agent dọn Drift

**FR-DRIFT-29** (bỏ) Ứng viên của thẻ kế hoạch ngày ở Morning Rise. Bỏ cùng ba nhịp ở #18 (ADR-0023): không còn thẻ kế hoạch ngày; agent đọc được mọi việc khi giúp lập kế hoạch (FR-AG-26).
Truy về: NT-DRIFT-08

**FR-DRIFT-30** Tool đọc Drift trả cho agent danh sách việc đến lượt hỏi Keep / Let go: việc ở ngăn khác Nháp, có thời điểm vào ngăn trước 00:00 Thứ Hai của tuần hiện tại (ADR-0017), và chưa được Keep ở tuần đó hay ba tuần ISO trước đó; xếp theo ngăn rồi theo thứ tự trong ngăn. Harness dặn agent chỉ hỏi những việc này khi dọn Drift (#18, thay "bước Keep / Let go của Weekly Settle").
Truy về: NT-DRIFT-08

**FR-DRIFT-31** Let go của agent chuyển việc vào thùng rác. Keep của agent đặt thời điểm Keep của việc là lúc ghi, việc giữ ngăn và vị trí. Mỗi việc Keep hay Let go là một dòng trong khối Đã thay đổi, hoàn tác được theo FR-AG-31 (hoàn tác Keep trả lại thời điểm Keep cũ). Việc không được Keep hay Let go thì không đổi (#18, thay "áp dụng một lần cho cả bước").
Truy về: NT-DRIFT-08

**FR-DRIFT-32** Agent chuyển một việc ở Nháp sang ngăn khác thì việc vào cuối ngăn đó ngay, không có thẻ duyệt; nhật ký ghi đổi ngăn, tác nhân agent; thời điểm vào ngăn thành lúc chuyển (FR-DRIFT-04). Việc có dòng trong khối Đã thay đổi (#18, thay "bước xếp Nháp vào ngăn của Weekly Settle").
Truy về: NT-DRIFT-08

**FR-DRIFT-33** Việc agent tạo vào Drift, hay agent chuyển vào Drift, vào thẳng cuối ngăn agent chọn; không chọn thì vào cuối Nháp. Không có thẻ duyệt. Tool tạo việc (`create_tasks`) nhận tham số ngăn, mặc định Nháp. Instance không vào Drift dù agent chọn ngăn (FR-AG-28) (#18, thay "vào Nháp, duyệt thì chuyển ngăn").
Truy về: NT-DRIFT-01, NT-DRIFT-08

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-DRIFT-01 | FR-DRIFT-01, 02, 03, 04, 13, 33 |
| NT-DRIFT-02 | FR-DRIFT-05, 06, 07, 08, 12 |
| NT-DRIFT-03 | FR-DRIFT-14, 15, 16 |
| NT-DRIFT-04 | FR-DRIFT-18, 19, 20, 21 |
| NT-DRIFT-05 | FR-DRIFT-09, 10, 11, 17 |
| NT-DRIFT-06 | FR-DRIFT-22, 23, 24, 25 |
| NT-DRIFT-07 | FR-DRIFT-26, 27, 28 |
| NT-DRIFT-08 | FR-DRIFT-29, 30, 31, 32, 33 |

## 7. Điểm suy ra khi viết

Những điểm #13 chưa nói thẳng, được suy ra khi viết FR. Đã duyệt 03/12/2026 (#35):

- **Thời điểm trôi không sớm hơn lần chạy trước** (FR-DRIFT-28). #13 chốt nhật ký ghi "thời điểm lẽ ra trôi". Khi một việc chỉ đủ điều kiện sau khi người dùng bỏ hạn chót hay đổi lịch làm việc, "thời điểm lẽ ra trôi" theo dữ liệu mới có thể rơi vào lúc người dùng còn thấy việc hiện ké trong danh sách hôm nay. Chặn bằng mốc "lần chạy trước". App lưu thời điểm chạy gần nhất của bước trôi (SRS mục 2.5).
- **Việc chỉ trôi lúc 00:00.** Bỏ hạn chót hay đổi lịch làm việc (sau 1.0, #74) giữa ngày không làm việc trôi ngay; việc trôi lúc 00:00 kế tiếp. (Trước #16 là "mốc đầu ngày"; mốc này đã bỏ theo ADR-0017.)
- **Ngày dự định nằm ngoài lịch làm việc** không được đếm; đếm bắt đầu từ ngày làm việc kế tiếp trong lịch.
- **Keep "4 tuần" đếm theo tuần ISO:** Keep ở tuần W thì không hỏi ở W+1 tới W+3, hỏi lại từ W+4.
- **Việc không được Keep / Let go** thì không được tính là Keep. (Trước #18 là "bỏ qua bước Keep / Let go"; bước đã bỏ cùng Weekly Settle.)
- **Rời Drift rồi quay lại** thì thời điểm Keep bị bỏ: việc quay lại là một lần chờ mới.
- **Khôi phục từ thùng rác** về cuối ngăn cũ, không về vị trí cũ.
- **Thả vào tab Lịch** tạo timebox đã đặt dài bằng Kế hoạch; Kế hoạch không đổi. (Bỏ "30 phút nếu trống" ở #15: Kế hoạch luôn có, mặc định 30 phút.)
- **Tab Hôm nay và tab Lịch** dùng chung ngày đang xem; rời màn rồi quay lại thì về hôm nay.
- **Mặc định mọi ngăn đều mở.**
- **Việc mới không khớp bộ lọc** vẫn hiện cho tới khi đổi bộ lọc hoặc rời màn.
- **Kéo khi đang lọc** đặt việc ngay sau việc đang hiện phía trên chỗ thả.
- **Nhân bản một việc ở Drift** thì bản sao cùng ngăn, ngay dưới bản gốc.
- **Xếp Nháp vào ngăn** xét mọi việc ở Nháp, kể cả việc vừa vào trong tuần.

**Sửa theo #18 (#62), đã duyệt theo đề xuất 05/12/2026 ở #62:**

- **App tính danh sách việc đến lượt hỏi Keep / Let go** và đưa qua tool `get_drift_review` (FR-DRIFT-30), thay vì chỉ để harness dặn. #18 giữ quy tắc chọn việc làm "hướng dẫn của harness"; tính ở app thì quy tắc kiểm được bằng test và không phụ thuộc mô hình. Tên tool và tham số ở [`mcp-local.md`](../mcp-local.md) mục 5.4.
- **"Tuần đang tổng kết" thành tuần hiện tại**, tuần chứa lúc agent đọc Drift (FR-DRIFT-30), vì không còn Weekly Settle.
- **FR-DRIFT-29 bỏ:** quy tắc ứng viên của thẻ kế hoạch ngày không còn chỗ dùng khi không có thẻ; #18 không nói tới quy tắc này. Nếu muốn giữ thì chuyển thành hướng dẫn của harness khi lập kế hoạch ngày.
- **Hoàn tác Keep** ở khối Đã thay đổi trả lại thời điểm Keep cũ (FR-DRIFT-31).
