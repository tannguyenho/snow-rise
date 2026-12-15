# Nhóm Hôm nay

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#46), sửa theo #16 (#51), sửa theo #17 (#58), sửa theo #19 (#65), sửa FR-HN-10, 11, 19 theo #74 (#79); sửa theo #24 (#95); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa FR-HN-01, 02 theo #110 (#148); sửa theo kết quả prototype #115, #116 và #123

Flow, checklist nghiệm thu và FR của màn Hôm nay. Nguồn là kết quả grilling ở #15 cùng comment bổ sung sau review PR #48, [ADR-0014](../../adr/0014-mot-popup-them-viec-toi-gian-cho-moi-diem-vao.md) (popup Thêm việc), [ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md) (danh sách hôm nay, hiện ké) và [ADR-0016](../../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md) (màu channel). Các quy tắc do #16 thay (sang ngày lúc 00:00, ngày đã qua, bộ lọc dạng nút, cột hôm nay của Bảng) theo [`bang-va-lich.md`](bang-va-lich.md), [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md), [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md) và [ADR-0020](../../adr/0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md); danh sách ở mục 7. Mô hình dữ liệu và ràng buộc chung nằm ở [`SRS.md`](../SRS.md); mâu thuẫn thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Danh sách hôm nay, Hiện ké, Việc dở, Hạn chót, Thời lượng dự kiến, Channel. Test case: [`tests/hom-nay.md`](../tests/hom-nay.md).

Cả nhóm là **Bắt buộc**, kể cả xem ngày khác, bộ lọc channel, thanh tiến độ, icon khi hover và Alt+↑ ↓ (#15). Không có phần Nên có.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code. Các điểm #15 chưa nói thẳng đã được duyệt ở #46; danh sách ở mục 7.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Khung cửa sổ: thu gọn thanh điều hướng trái và thanh bên | Dòng việc (cột, nút ▶ / ⏸, icon khi hover, bấm trên dòng): [`viec.md`](viec.md) mục 3.15, FR-VIEC-69, 72, 73 |
| Header của body: xem ngày khác, bộ lọc channel | Cột mục tiêu (nội dung, theo ngày đang xem): [`muc-tieu.md`](muc-tieu.md) mục 3.3, FR-MT-11 đến 13 |
| Phần ngày: thứ và ngày, thanh tiến độ, thanh thêm việc và tổng Kế hoạch / Thực tế | Popup Thêm việc, Chi tiết việc, ngày mặc định khi thêm: [`viec.md`](viec.md) mục 3.1, 3.3 |
| Danh sách hôm nay: thành phần, việc hiện ké, xếp vào hôm nay, thứ tự, hai nhóm | Tab Lưu trữ, tab Hôm nay ở màn Lưu trữ, việc vào Drift: [`drift.md`](drift.md). Bảng, màn Lịch, tab Hôm nay ở màn Lịch: [`bang-va-lich.md`](bang-va-lich.md). Tab Hôm nay ở màn Lưu trữ và ở màn Lịch, cột hôm nay của Bảng hiện đúng danh sách ở file này |
| Xem ngày khác, sang ngày mới (00:00) khi màn đang mở | Quy tắc chung của ngày đã qua, bộ lọc dạng nút, cách vẽ timebox và sự kiện trên tab Lịch: [`bang-va-lich.md`](bang-va-lich.md) mục 3.6, 3.7, 3.19. Màn Tập trung, timer, bản ghi thời gian: [`tap-trung.md`](tap-trung.md). Kết nối Google, lỗi kết nối, timebox chưa đồng bộ: [`lich-google.md`](lich-google.md) FR-GC-02, 15, 16, 22 |
| Kéo thả giữa danh sách và thanh bên; tab Lịch ở Hôm nay và menu `Hiện lịch` | Mục Channel trong Cài đặt: [`viec.md`](viec.md) mục 3.12. Màu và token: #47 |
| Phím riêng của màn Hôm nay | Agent, kể cả khi agent đổi nhiều việc trong một lượt: [`agent.md`](agent.md) FR-AG-26, 29 |

## 2. Bố cục

```
┌──────┬─────────────────────────────────────────────────────────┬────────────┐
│      │ ‹ Hôm nay ›   [Bộ lọc]                                  │            │
│ Thanh├────────────────┬────────────────────────────────────────┤ Thanh bên  │
│ trái │ ○ Mục tiêu 1   │ Thứ Ba                                 │ Lịch ·     │
│      │ ○ Mục tiêu 2   │ 08/12                                  │ Mục tiêu · │
│      │ + Mục tiêu     │ ▓▓▓▓▓▓░░░░░░░░░  (thanh tiến độ)       │ Lưu trữ ·  │
│      │                │ + Thêm việc               05:30 / 02:10│ Tìm kiếm · │
│      │ (cột mục tiêu) │ ☐ Việc dở hiện ké                      │ Agent      │
│      │                │ ☐ Việc quá hạn  [Quá hạn]              │            │
│      │                │ ☐ Việc của hôm nay                     │            │
│      │                │ ☑ Việc đã xong (mờ)                    │            │
└──────┴────────────────┴────────────────────────────────────────┴────────────┘
```

## 3. Flow

### 3.1 Khung cửa sổ

- Cửa sổ có ba phần: thanh điều hướng trái, vùng chính (body) và thanh bên phải (PRD mục 5.1).
- **Cả hai thanh thu gọn được** thành một dải icon. Không có phím tắt. Trạng thái mở hay thu của mỗi thanh là cài đặt của máy (SRS mục 2.4), giữ khi thoát app; mặc định cả hai thanh mở.
- Body của Hôm nay có hai phần: cột mục tiêu bên trái (rộng cố định, không thu gọn, [`muc-tieu.md`](muc-tieu.md) mục 3.3) và phần ngày. Header của body nằm trên cùng.
- **Cửa sổ hẹp** ([ADR-0039](../../adr/0039-cua-so-hep-app-tu-thu-thanh-tam-theo-nguong-chung.md), #110): phần ngày rộng tối thiểu 600 (tính cả lề), đủ mọi cột của hàng việc, tiêu đề không dưới 136. Thiếu chỗ thì app tự thu tạm thanh trái rồi thanh bên, không bóp hàng việc; cột mục tiêu giữ rộng. Ở 960, khi hai thanh đã thu, phần ngày rộng 664. Ngưỡng và thanh mở dạng phủ: [`windows.md`](windows.md) mục 3.4, FR-WIN-42 đến 45.

### 3.2 Header: xem ngày khác

```
Ở hôm nay:     ‹ Hôm nay ›
Ở ngày khác:   ‹ 12/09 | Quay lại hôm nay ›
```

- **Nhãn** là Hôm qua, Hôm nay, Ngày mai; xa hơn thì ngày dạng `08/12`. ‹ › lùi hoặc tiến một ngày.
- **Bấm nhãn** thì mở lịch để chọn một ngày bất kỳ.
- **Ở ngày khác hôm nay** có thêm "Quay lại hôm nay"; bấm thì về hôm nay.
- Header không có số đếm việc hay tổng thời gian.
- Ngày đang xem quyết định danh sách việc, cột mục tiêu (FR-MT-11) và tab Lịch (mục 3.12).
- **Rời màn rồi quay lại** (sang màn khác ở thanh trái, rồi về Hôm nay) thì về hôm nay. Mở và đóng popup không tính là rời màn.
- **Thoát màn Tập trung** (Esc, FR-TT-04; màn không có nút thoát, #17) là quay lại màn trước, không phải rời màn rồi vào lại: Hôm nay hiện lại như lúc rời, kể cả ngày đang xem và bộ lọc channel. Quy tắc "về hôm nay" ở trên chỉ áp khi vào lại màn từ thanh điều hướng.

### 3.3 Bộ lọc channel

- Nằm cạnh header. Chọn được nhiều channel; mỗi channel trong danh sách chọn kèm chấm màu như dropdown channel (#15 mục 9, FR-VIEC-74).
- **Là một nút** theo quy tắc chung của bộ lọc ([`bang-va-lich.md`](bang-va-lich.md) mục 3.7, FR-BL-14):
  - chưa lọc thì ghi `Bộ lọc`;
  - chọn một channel thì thành `#Cá nhân ×`, kèm chấm màu của channel; chọn nhiều thì `#Cá nhân +2 ×`, tên là channel đứng đầu theo thứ tự channel;
  - bấm phần tên thì mở lại danh sách chọn; bấm × thì bỏ mọi channel đã chọn;
  - không có dòng "Đang lọc · Bỏ lọc" (#16; thay cách hiện của #15).
- **Chỉ áp cho danh sách việc**, cả hai nhóm và cả việc hiện ké. Không áp cho cột mục tiêu.
- Thanh tiến độ và tổng Kế hoạch / Thực tế tính theo việc đang hiện; việc đã xong bị ẩn theo FR-CD-09 mà thuộc channel đang lọc vẫn tính. Lọc ra không việc nào thì danh sách trống và thanh tiến độ ẩn (mục 3.4).
- **Không lưu:** rời màn (mục 3.2) hoặc thoát hẳn app thì mất. Đổi ngày đang xem và ẩn cửa sổ xuống khay thì giữ.
- Theo cách của bộ lọc ở Lưu trữ (FR-DRIFT-20, 21):
  - việc mới thêm khi đang lọc mà không khớp bộ lọc vẫn hiện cho tới khi đổi bộ lọc hoặc rời màn;
  - kéo hay Alt+↑ ↓ khi đang lọc: việc nằm ngay sau việc đang hiện phía trên chỗ thả, hoặc đầu nhóm nếu không có việc nào phía trên; việc bị ẩn giữ nguyên vị trí.

### 3.4 Phần ngày

Từ trên xuống:

1. **Thứ** ("Thứ Ba"), rồi **ngày** ("08/12") của ngày đang xem. Cạnh thứ và ngày không có chip việc đang chạy timer; việc đang chạy chỉ hiện ở dòng việc của nó (⏸, mục 3.8, #123).
2. **Thanh tiến độ:**
   - không có chữ số; phần đã đầy là số việc đã xong trên số việc đang hiện, kể cả việc hiện ké và việc đã xong; việc đã xong bị ẩn bởi "Ẩn việc đã xong ở Hôm nay" ([`cai-dat.md`](cai-dat.md) FR-CD-09) vẫn tính như đang hiện;
   - rỗng là màu xám; mỗi lần xong một việc thì phần xanh lá đầy lên có hiệu ứng, bỏ xong thì rút lại;
   - mở màn, đổi ngày hay sang ngày mới (00:00) thì thanh hiện ngay ở mức hiện tại, không chạy từ 0;
   - Windows tắt hiệu ứng động thì thanh đổi mức không có hiệu ứng (A11Y-03);
   - danh sách không có việc nào thì ẩn thanh; nhóm đã xong đang ẩn mà mọi việc đã xong thì thanh vẫn hiện, đầy.
3. **Thanh thêm việc:** `+ Thêm việc` rộng hết hàng; bấm vào thì mở popup Thêm việc (ADR-0014, không gõ tại chỗ); phím N làm giống vậy. Ngày mặc định là ngày đang xem ([`viec.md`](viec.md) mục 3.1). Việc mới vào **cuối** nhóm chưa xong (FR-VIEC-06).
   - Cuối thanh là tổng `Kế hoạch / Thực tế` của ngày, ví dụ `05:30 / 02:10`. Thực tế bằng 0 thì chỉ hiện Kế hoạch.
   - **Kế hoạch** là tổng Kế hoạch của các việc đang hiện, kể cả việc đã xong (việc đã xong bị ẩn theo FR-CD-09 vẫn tính) và việc hiện ké.
   - **Thực tế** là tổng bản ghi thời gian **thuộc ngày đó** của các việc đang hiện, kể cả việc đã xong bị ẩn theo FR-CD-09. Việc đã xong mà chưa có bản ghi nào thì tính Kế hoạch của nó vào ngày xong (glossary **Thời gian thực tế**). Việc dở hiện ké có bản ghi ở ngày cũ thì bản ghi đó không tính vào hôm nay. Lần chạy qua 00:00 đã tách thành hai bản ghi, mỗi ngày một bản ([ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md)), nên mỗi ngày chỉ tính phần của nó. Timer đang chạy thì phần đang chạy cũng được cộng (FR-TT-12).
   - Ở ngày đã qua, `+ Thêm việc` vẫn hiện nhưng bị disable, để giữ layout; tổng vẫn hiện (FR-BL-11, ADR-0019; thay quy tắc ẩn nút của #15).
4. **Danh sách**, gồm hai nhóm (mục 3.7). Danh sách trống thì để trống, không có câu gợi ý.

### 3.5 Danh sách hôm nay

Theo [ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md). Màn Hôm nay không có khu Cần xử lý.

**Gồm:**

- việc có ngày dự định hôm nay, kể cả instance của hôm nay và việc đã xong hôm nay;
- việc dở (Đã xếp, chưa xong, ngày dự định trước hôm nay);
- việc chưa xong có hạn chót hôm nay hoặc đã qua mà chưa xếp vào hôm nay (**việc tới hạn**), kể cả việc ở Drift. Việc tới hạn có ngày dự định sau hôm nay thì không hiện ké, chỉ nằm ở ngày đó (điểm 54 của [`bang-va-lich.md`](bang-va-lich.md), #51; thay "kể cả việc ở một ngày sau" của #15).

Hai loại sau chỉ **hiện ké**: ngày dự định hay ngăn Drift giữ nguyên. Vì dữ liệu không đổi, mọi quy tắc của #7 vẫn đúng: số ngày bị hoãn, trôi vào Drift sau ngày thứ 4, lần bỏ lỡ. Agent cũng đọc chúng như việc hiện ké, ở trường `carried` của `get_days` ([`mcp-local.md`](../mcp-local.md) mục 5.1).

- **Mỗi việc chỉ hiện một dòng.** Việc có ngày dự định hôm nay chỉ nằm trong danh sách như việc của hôm nay, kể cả khi quá hạn.
- **Lần bỏ lỡ** không bao giờ hiện ké, kể cả khi có hạn chót đã qua. Instance chưa xong của ngày trước vẫn là việc dở và hiện ké cho tới khi lần kế tiếp của series tới ngày gốc (glossary **Instance**). Lần kế tiếp tính theo ngày của quy tắc lặp, kể cả ngày đã "Bỏ lần này": series hằng tuần bỏ lần 14/12 thì lần 07/12 chưa xong vẫn thành lần bỏ lỡ từ 14/12 (#115).
- **Vị trí:** đầu nhóm chưa xong, việc cũ nhất ở trên. "Cũ" tính theo ngày dự định với việc dở, theo ngày của hạn chót với việc tới hạn không phải việc dở; bằng nhau thì việc tạo trước ở trên.
- **Dấu hiệu:**
  - việc dở không có dấu gì riêng, không có nhãn "Dời n ngày";
  - hạn chót đã qua: tag **Quá hạn**;
  - hạn chót hôm nay chưa qua: `Hạn 17:00`, hoặc `Hạn hôm nay` nếu hạn chỉ có ngày; không có màu nhấn;
  - việc ở Drift giữ nhãn "Lưu trữ · <ngăn>", không có ▶ và ô Thực tế, kể cả khi hover (#13).
- **Việc hiện ké rời danh sách** khi được xếp vào hôm nay (thành việc của hôm nay, mục 3.6), xong, bị xoá, hoặc hết điều kiện hiện ké:
  - việc tới hạn: đổi hạn chót sang sau hôm nay, bỏ hạn chót, hay dời sang một ngày sau hôm nay (#51; thay "bị dời sang ngày sau thì vẫn hiện ké" của #15). Việc tới hạn cho vào Drift thì **vẫn hiện ké**;
  - việc dở không tới hạn: dời sang ngày khác, cho vào Drift, hoặc trôi vào Drift. Trôi vào Drift không có thông báo, nên việc lặng lẽ biến khỏi danh sách ([ADR-0007](../../adr/0007-viec-do-troi-vao-drift-o-moc-dau-ngay.md)).
- **Không có thao tác hàng loạt** trên giao diện (không có "Đưa tất cả vào hôm nay / vào Drift"); chỉ agent làm hàng loạt.
- Tab Hôm nay ở màn Lưu trữ (FR-DRIFT-10) và tab Hôm nay ở màn Lịch (FR-BL-20), khi đang xem hôm nay, hiện đúng danh sách này và có cùng hành vi. Cột hôm nay của Bảng cũng hiện đúng danh sách này, cùng thứ tự (FR-BL-07).

### 3.6 Xếp vào hôm nay

Xếp vào hôm nay là đổi ngày dự định của việc thành hôm nay; số ngày bị hoãn đếm lại từ đầu. Việc ở Drift thì rời Drift.

**Xếp ngầm.** Người dùng làm việc với một việc hiện ké ngay trên danh sách thì việc được xếp ngầm vào hôm nay:

- kéo đổi chỗ nó trong nhóm chưa xong, hoặc Alt+↑ / Alt+↓;
- bấm ▶ hoặc phím F (mở Tập trung, FR-VIEC-72);
- bấm nút Bắt đầu trong Chi tiết việc;
- sửa Kế hoạch hay Thực tế của nó.

Sửa Kế hoạch hay Thực tế chỉ xếp ngầm khi sửa từ danh sách hôm nay: trên dòng việc, hoặc trong Chi tiết việc mở từ danh sách hôm nay. Danh sách hôm nay ở đây gồm màn Hôm nay, cột hôm nay của Bảng (FR-BL-07), ô hôm nay của kiểu xem Tháng (FR-BL-36), tab Hôm nay ở màn Lưu trữ, tab Hôm nay ở màn Lịch, và màn Tập trung khi nó hiện một việc hiện ké (FR-TT-06; điểm 38 của `tap-trung.md`, duyệt ở #58). Sửa cùng việc đó từ Tìm kiếm hay popup chi tiết mục tiêu thì ngày dự định không đổi (#16; sửa điểm 7 ở mục 7).

- Xếp ngầm **không có toast**; Ctrl+Z hoàn tác được. Một lần Ctrl+Z đưa việc về đúng như trước thao tác: ngày dự định hay ngăn và vị trí cũ, cùng giá trị Kế hoạch, Thực tế vừa sửa.
- Nhật ký ghi "Xếp vào hôm nay".
- **Vị trí:** việc rời khối hiện ké và nằm ngay dưới khối, đầu các việc của hôm nay (khối là một mốc; người dùng chốt ở #116), trừ khi kéo thì nằm theo chỗ thả (mục 3.7).
- Việc ở Drift hiện ké không có ▶ và ô Thực tế, nên chỉ xếp ngầm được bằng kéo, Alt+↑ ↓ và sửa Kế hoạch.
- Đổi trường khác (Ưu tiên, channel, mục tiêu, tiêu đề, ghi chú, subtask, hạn chót) không xếp ngầm.

**Phím T** trên một việc hiện ké cũng xếp việc vào hôm nay, nhưng **có toast** Hoàn tác; việc rời khối hiện ké và nằm ngay dưới khối, đầu các việc của hôm nay (khối là một mốc; người dùng chốt ở #116) (mục 3.7).

**Xong** một việc hiện ké thì việc Hoàn thành ở hôm nay (FR-VIEC-18), không có toast.

**Việc của ngày khác** (xem ngày khác ở mục 3.9, hay ở cột khác hôm nay của Bảng, Tìm kiếm): bấm ▶, phím F hay nút Bắt đầu thì việc được xếp vào hôm nay như việc hiện ké (FR-VIEC-72).

### 3.7 Thứ tự và hai nhóm

- **Nhóm chưa xong** ở trên; **nhóm đã xong** ở dưới, mờ, mới xong ở trên, luôn hiện, không thu gọn. Ngoại lệ: Cài đặt › Chung › "Ẩn việc đã xong ở Hôm nay" đang bật thì nhóm đã xong không hiện khi xem hôm nay; xong một việc thì việc rời danh sách, không có toast, Ctrl+Z hoàn tác được ([`cai-dat.md`](cai-dat.md) FR-CD-09, #74).
- Xong một việc thì việc lên đầu nhóm đã xong. Bỏ xong thì việc về cuối nhóm chưa xong.
- Thứ tự của **nhóm chưa xong** do người dùng kéo. Nhóm đã xong xếp theo thời điểm hoàn thành, không kéo đổi chỗ, Alt+↑ ↓ không có tác dụng (#116). Thả sang nhóm kia thì không có gì đổi.
- Việc có timebox không tự nhảy theo giờ; không có nút sắp xếp.
- **Alt+↑ / Alt+↓** đổi chỗ việc đang chọn với việc ngay trên hay ngay dưới trong nhóm chưa xong; ở đầu hay cuối nhóm thì không có tác dụng (FR-VIEC-67).
- **Việc vừa bắt đầu hiện ké** (lúc sang ngày mới, hay khi hạn chót được đổi về hôm nay hoặc trước đó) chen vào **khối hiện ké** theo tuổi, để cả khối giữ "cũ nhất ở trên" (mục 3.5), kể cả khi bắt đầu hiện ké giữa ngày (#115).
- **Khối hiện ké là một mốc** (#116): việc của hôm nay kéo lên trên khối được và giữ chỗ đó trong ngày; không chen được vào giữa khối, kéo một việc của hôm nay vào giữa khối thì việc nằm ngay dưới khối. Kéo một việc hiện ké ra khỏi khối thì việc được xếp ngầm (mục 3.6) và nằm theo chỗ thả; thả vào giữa khối thì sau khi xếp ngầm việc nằm ngay dưới khối. Xếp ngầm không qua kéo (sửa Kế hoạch, ▶, Bắt đầu, Alt+↑ ↓) và phím T thì app tự xếp: việc rời khối, nằm ngay dưới khối, đầu các việc của hôm nay (mục 3.6; người dùng chốt ở #116). Mỗi ngày mới, khối xếp lại theo tuổi ở đầu nhóm chưa xong.
- Ngày đã qua và ngày tương lai cũng kéo đổi chỗ và Alt+↑ ↓ được, trong nhóm chưa xong.
- Kéo đổi chỗ và Alt+↑ ↓ hoàn tác được bằng Ctrl+Z (FR-VIEC-54, #116).

### 3.8 Dòng việc và ▶ ở danh sách hôm nay

Dòng việc là dòng chung của mọi danh sách ([`viec.md`](viec.md) mục 3.15). Trong danh sách hôm nay:

- ▶ luôn hiện, không cần hover, ở việc chưa xong đầu tiên và ở việc đã có Thực tế; các việc khác hiện ▶ khi hover (FR-VIEC-72). Quy tắc "luôn hiện" này chỉ có ở màn Hôm nay; cột hôm nay của Bảng và tab Hôm nay chỉ hiện ▶ khi hover (FR-BL-06).
- Việc đang chạy timer thì chỗ ▶ thành ⏸ kèm tổng Thực tế của việc; ⏸ và thời gian là chữ trung tính, không đổ nền màu (#123; thay nền xanh lá của #17); khi đó ▶ của việc chưa xong đầu tiên chỉ hiện lúc hover.
- Không có ▶ ở việc đã xong và việc ở Drift, kể cả khi hiện ké.

### 3.9 Xem ngày khác

- **Ngày đã qua** (quy tắc chung ở [`bang-va-lich.md`](bang-va-lich.md) mục 3.6, ADR-0019):
  - danh sách gồm mọi việc có ngày dự định là ngày đó, kể cả việc dở, lần bỏ lỡ và việc đã xong; không có việc hiện ké;
  - mờ một bậc: chữ, card, thứ và ngày, thanh tiến độ; layout giữ nguyên (FR-BL-11);
  - xem và sửa được: xong, bỏ xong, dời, sửa trường, kéo đổi chỗ. Space không có tác dụng, xong / bỏ xong bằng ô xong;
  - không thêm việc: `+ Thêm việc` vẫn hiện nhưng bị disable (tổng vẫn hiện), phím N không có tác dụng;
  - **nhận việc thả vào** để ghi lại việc đã làm: việc thành Hoàn thành ở ngày đó, thời điểm hoàn thành là 23:59 của ngày đó, và nằm trong nhóm đã xong theo thời điểm hoàn thành (FR-BL-12; thay "không nhận việc thả vào" của #15). Chi tiết ở mục 3.11;
  - "+ Mục tiêu" ở cột mục tiêu ẩn (FR-MT-11).
- **Ngày tương lai:** danh sách gồm việc có ngày dự định là ngày đó; thêm việc được, ngày mặc định là ngày đang xem; nhận việc thả vào.
- Việc hiện ké chỉ có ở hôm nay. Ở ngày khác hôm nay, ▶ chỉ hiện khi hover; bấm ▶ thì việc được xếp vào hôm nay (mục 3.6).
- Cột mục tiêu đi theo ngày đang xem (FR-MT-11). Tab Lịch đi theo ngày đang xem (mục 3.12).

### 3.10 Sang ngày mới (00:00) khi màn đang mở

Ngày làm việc là ngày lịch, nên ngày mới bắt đầu lúc 00:00 (FR-BL-01, ADR-0017; thay mốc đầu ngày của #15).

- **Đang xem hôm nay:** màn tự sang ngày mới, không thông báo. Danh sách tính lại: việc chưa xong của hôm qua thành việc dở, hiện ké ở đầu nhóm chưa xong; việc trôi vào Drift rời danh sách; instance của ngày mới vào danh sách. Thanh tiến độ hiện ngay ở mức mới.
- **Đang xem ngày khác:** giữ nguyên ngày đang xem; nhãn header tính lại theo hôm nay mới. Ngày đang xem trở thành hôm nay (ví dụ đang xem "Ngày mai") thì màn hiện danh sách hôm nay, kể cả việc hiện ké.
- **Popup đang mở** thì giữ nguyên.
- **Đang kéo dở** thì đợi thả xong mới cập nhật danh sách.

### 3.11 Kéo thả với thanh bên

**Thả vào danh sách** (từ tab Lưu trữ, tab Mục tiêu, tab Tìm kiếm):

- việc nhận ngày đang xem, nằm đúng chỗ thả trong nhóm chưa xong; thả vào nhóm đã xong thì nằm cuối nhóm chưa xong;
- **ở ngày đã qua:** việc thành Hoàn thành ở ngày đó, thời điểm hoàn thành là 23:59 của ngày đó, nằm trong nhóm đã xong theo thời điểm hoàn thành (mới ở trên). Không tạo bản ghi thời gian. Việc ở Drift rời Drift; lần lặp cũng nhận (FR-BL-12; thay "ngày đã qua không nhận việc thả vào" của #15);
- **việc đã xong** (ví dụ từ tab Tìm kiếm) theo FR-BL-13: thả vào ngày đã qua thì vẫn Hoàn thành, ở ngày đó, thời điểm hoàn thành tính lại như trên; thả vào hôm nay hay ngày tương lai thì thành chưa xong (Đã xếp) ở ngày đó, nằm đúng chỗ thả trong nhóm chưa xong (#16; thay "việc Hoàn thành không nhận" của #15);
- việc đổi ngày dự định thì có toast Hoàn tác, như kéo sang ngày khác ([`viec.md`](viec.md) mục 3.10).

**Kéo từ danh sách:**

- sang tab Lịch: tạo timebox (mục 3.12);
- sang tab Lưu trữ: việc vào Drift theo [`drift.md`](drift.md) mục 3.5; lần lặp và việc Hoàn thành không nhận;
- vào một mục tiêu ở cột mục tiêu hay một card ở tab Mục tiêu: gắn việc vào mục tiêu đó (FR-MT-31);
- việc đã xong kéo sang ngày khác theo FR-BL-13 (ở màn Hôm nay: kéo sang tab Lịch hay tab Hôm nay của ngày khác; ở Bảng, màn Lịch: kéo sang cột, ô hay giờ khác); chỉ kéo mới đổi được ngày của việc đã xong, chip Ngày vẫn khoá (#16; thay "việc Hoàn thành không kéo sang ngày khác được" của #15).

### 3.12 Tab Lịch ở Hôm nay

- Không có ‹ › riêng; đi theo ngày đang xem của body.
- **Vẽ một ngày như kiểu xem Ngày của màn Lịch:** trục 00:00–24:00, ngoài giờ làm tô nhạt, vạch bây giờ, lưới 5 phút, timebox đã đặt, timebox tạm, khối chồng, sự kiện Google ([`bang-va-lich.md`](bang-va-lich.md) mục 3.19, FR-BL-22).
- **Thả việc vào một giờ** thì tạo timebox đã đặt bắt đầu ở giờ thả, dài bằng Kế hoạch (FR-BL-24). Ngày đang xem khác ngày dự định của việc thì việc dời sang ngày đó (FR-BL-23). Việc đã xong thả vào một giờ của chính ngày nó xong thì thêm timebox, việc vẫn xong (FR-BL-24).
- **Ở ngày đã qua**, tab mờ một bậc và nhận việc thả vào: timebox đã đặt nằm đúng chỗ thả, việc thành Hoàn thành ở ngày đó, thời điểm hoàn thành là cuối timebox nhưng không muộn hơn 23:59 (FR-BL-12; thay "ngày đã qua không nhận việc thả vào" của #15). Việc đã xong ở chính ngày đó thì thêm timebox và giữ thời điểm hoàn thành (FR-BL-24). Kéo một khoảng giờ hay bấm vào giờ trống không mở popup (FR-BL-11).
- **Menu `Hiện lịch`** ở header của tab:
  - Snow Rise (timebox);
  - từng lịch Google đang đồng bộ;
  - `Việc đã hoàn thành`: bật thì timebox của việc đã xong hiện mờ, tắt thì ẩn;
  - cuối menu là `Quản lý lịch…`, mở phần kết nối Google của mục Lịch trong Cài đặt; chưa kết nối Google thì là `Kết nối Google Calendar…` (FR-GC-02).
- Ẩn một lịch chỉ ảnh hưởng chỗ xem; agent vẫn tránh giờ bận. Lựa chọn ẩn / hiện là cài đặt của máy (SRS mục 2.4), dùng chung cho tab Lịch ở mọi màn và màn Lịch. Mặc định mọi mục đều bật.
- Chưa kết nối, lỗi kết nối (dòng báo đầu lịch) và timebox chưa đồng bộ (nút ↻ trên block): [`lich-google.md`](lich-google.md) FR-GC-02, 15, 16, 22.

### 3.13 Phím ở màn Hôm nay

Phím chung ở [`viec.md`](viec.md) mục 3.14. Ở màn Hôm nay:

| Phím | Tác dụng |
|---|---|
| N | Mở popup Thêm việc, ngày là ngày đang xem. Ở ngày đã qua không có tác dụng |
| ↑ ↓ | Chọn việc, đi xuyên hai nhóm: từ việc cuối nhóm chưa xong, ↓ sang việc đầu nhóm đã xong |
| Alt+↑ / Alt+↓ | Đổi chỗ trong cùng nhóm (mục 3.7). Trên một việc hiện ké thì xếp ngầm vào hôm nay |
| Space | Xong / bỏ xong. Ở ngày đã qua không có tác dụng; dùng ô xong |
| T | Dời vào hôm nay. Trên một việc hiện ké: xếp vào hôm nay, có toast; việc rời khối hiện ké, nằm ngay dưới khối (mục 3.6, 3.7). Trên việc đã có ngày dự định hôm nay: không có tác dụng |
| D | Cho vào Drift, vào cuối Nháp; trên việc dở hiện ké cũng vậy, việc rời danh sách nếu không tới hạn. Trên một lần lặp là Bỏ lần này. Không có tác dụng với việc đã ở Drift |
| F | Như ▶: chạy timer và mở Tập trung; trên việc hiện ké hay việc của ngày khác thì xếp việc vào hôm nay. Không có tác dụng với việc ở Drift |

## 4. Checklist nghiệm thu

- [ ] **NT-HN-01** Mở app là thấy mọi việc cần làm hôm nay trong một danh sách: việc của hôm nay, việc dở và việc tới hạn, không phải xử lý một khu riêng nào.
- [ ] **NT-HN-02** Việc dở và việc tới hạn chỉ hiện ké, dữ liệu giữ nguyên cho tới khi người dùng xếp chúng vào hôm nay; làm việc với chúng ngay trên danh sách là xếp được, không bị hỏi.
- [ ] **NT-HN-03** Sắp thứ tự danh sách bằng kéo hoặc phím; việc xong xuống nhóm đã xong, bỏ xong thì quay lại.
- [ ] **NT-HN-04** Thấy tiến độ và tổng Kế hoạch / Thực tế của ngày, không có số đếm việc.
- [ ] **NT-HN-05** Thêm việc vào ngày đang xem bằng một nút hoặc phím N.
- [ ] **NT-HN-06** Xem và sửa được một ngày khác, về lại hôm nay bằng một lần bấm.
- [ ] **NT-HN-07** Lọc danh sách theo channel bằng một nút cho thấy đang lọc gì, bỏ lọc bằng một lần bấm; bộ lọc tự mất khi rời màn.
- [ ] **NT-HN-08** Màn tự sang ngày mới lúc 00:00 mà không làm gián đoạn việc đang làm.
- [ ] **NT-HN-09** Kéo việc giữa danh sách và thanh bên để xếp ngày, xếp giờ, cho vào Drift, gắn mục tiêu, hay ghi lại việc đã làm vào một ngày đã qua.
- [ ] **NT-HN-10** Thu gọn được hai thanh của cửa sổ, và cửa sổ nhớ trạng thái đó.
- [ ] **NT-HN-11** Tab Lịch cạnh danh sách đi theo ngày đang xem, chọn được lịch nào hiện.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Khung cửa sổ

**FR-HN-01** Thanh điều hướng trái và thanh bên phải đều thu gọn được thành một dải icon bằng nút trên thanh; không có phím tắt. Trạng thái mở hay thu của mỗi thanh là cài đặt của máy, dùng chung cho mọi màn, giữ khi thoát hẳn rồi mở lại app; mặc định cả hai thanh mở (#15). Ngoại lệ: màn Tập trung tự thu gọn thanh trái và không có thanh bên, mà không đổi cài đặt này (FR-TT-03, #17); cửa sổ hẹp thì app tự thu tạm hai thanh, cũng không đổi cài đặt này ([`windows.md`](windows.md) FR-WIN-42, 43, #110).
Truy về: NT-HN-10

**FR-HN-02** Body của màn Hôm nay gồm header ở trên, cột mục tiêu bên trái (rộng cố định, không thu gọn, FR-MT-11) và phần ngày. Phần ngày từ trên xuống: thứ và ngày, thanh tiến độ, thanh thêm việc, danh sách (#15). Phần ngày rộng tối thiểu 600 (tính cả lề): hàng việc đủ mọi cột, tiêu đề không dưới 136; cửa sổ hẹp thì hai thanh tự thu theo FR-WIN-42, hàng việc không bị bóp. Cột mục tiêu giữ rộng cố định ở mọi bề rộng cửa sổ; ở 960, khi hai thanh đã thu, phần ngày rộng 664 (ADR-0039, #110).
Truy về: NT-HN-01

### Header và ngày khác

**FR-HN-03** Header của body có nút ‹ › lùi hoặc tiến một ngày và nhãn ngày đang xem: "Hôm qua", "Hôm nay", "Ngày mai", hoặc ngày dạng `dd/MM` với ngày xa hơn. Bấm nhãn thì mở lịch để chọn một ngày. Ở ngày khác hôm nay, header có thêm "Quay lại hôm nay"; bấm thì về hôm nay. Header không có số đếm việc hay tổng thời gian. Phần ngày ghi thứ (ví dụ "Thứ Ba") rồi ngày `dd/MM` của ngày đang xem (#15).
Truy về: NT-HN-06

**FR-HN-04** Rời màn Hôm nay sang một màn khác ở thanh trái rồi quay lại thì màn về hôm nay. Mở và đóng popup không làm đổi ngày đang xem. Thoát màn Tập trung bằng Esc (FR-TT-04) là quay lại màn trước, không tính là rời màn: Hôm nay hiện lại như lúc rời, kể cả ngày đang xem và bộ lọc channel (#46).
Truy về: NT-HN-06

**FR-HN-05** Ở ngày đã qua, danh sách gồm mọi việc có ngày dự định là ngày đó, kể cả việc dở, lần bỏ lỡ và việc đã xong; không có việc hiện ké. Chữ, card, thứ và ngày, thanh tiến độ mờ một bậc (FR-BL-11). Việc trong đó xong, bỏ xong, dời, sửa và kéo đổi chỗ được; Space không có tác dụng; xong / bỏ xong bằng ô xong. `+ Thêm việc` vẫn hiện nhưng bị disable, tổng Kế hoạch / Thực tế vẫn hiện; phím N không có tác dụng. Danh sách nhận việc thả vào: việc thành Hoàn thành ở ngày đó, thời điểm hoàn thành 23:59, theo FR-BL-12 (#15; #16, ADR-0019; thay quy tắc ẩn `+ Thêm việc` và "không nhận việc thả vào" của #15).
Truy về: NT-HN-06

**FR-HN-06** Ở ngày tương lai, danh sách gồm việc có ngày dự định là ngày đó; không có việc hiện ké. Thêm việc được, ngày mặc định là ngày đang xem; danh sách nhận việc thả vào (#15).
Truy về: NT-HN-06

### Sang ngày mới

**FR-HN-07** Sang ngày mới lúc 00:00 (FR-BL-01) khi màn Hôm nay đang mở và đang xem hôm nay thì màn tự sang ngày mới, không có thông báo: danh sách tính lại theo FR-HN-12, thanh tiến độ hiện ngay ở mức mới. Đang xem ngày khác thì giữ nguyên ngày đang xem, nhãn header tính lại; ngày đang xem trở thành hôm nay thì màn hiện danh sách hôm nay, kể cả việc hiện ké. Popup đang mở giữ nguyên. Đang kéo dở thì danh sách cập nhật sau khi thả (#15; ADR-0017 thay mốc đầu ngày bằng 00:00).
Truy về: NT-HN-08

### Bộ lọc channel

**FR-HN-08** Bộ lọc channel cạnh header chọn được nhiều channel; mỗi channel trong danh sách chọn kèm chấm màu như dropdown channel (FR-VIEC-74). Bộ lọc là một nút theo FR-BL-14: chưa lọc thì ghi `Bộ lọc`; chọn một channel thì thành `#Cá nhân ×` kèm chấm màu; chọn nhiều thì `#Cá nhân +2 ×`, tên là channel đứng đầu theo thứ tự channel. Bấm phần tên thì mở lại danh sách chọn; bấm × thì bỏ mọi channel đã chọn. Đang lọc thì danh sách chỉ hiện việc thuộc các channel đã chọn, ở cả hai nhóm và cả việc hiện ké; cột mục tiêu không bị lọc. Thanh tiến độ và tổng Kế hoạch / Thực tế tính theo việc đang hiện (#15; #16 thay "Đang lọc · Bỏ lọc" bằng nút).
Truy về: NT-HN-07

**FR-HN-09** Bộ lọc không lưu: rời màn (FR-HN-04) hay thoát hẳn app thì mất. Đổi ngày đang xem và ẩn cửa sổ xuống khay thì bộ lọc giữ nguyên. Việc mới thêm khi đang lọc mà không khớp bộ lọc vẫn hiện cho tới khi đổi bộ lọc hoặc rời màn. Kéo hay Alt+↑ ↓ khi đang lọc: việc nằm ngay sau việc đang hiện phía trên chỗ thả, hoặc đầu nhóm nếu không có việc nào phía trên; việc bị ẩn giữ nguyên vị trí. (Ba câu sau theo FR-DRIFT-20, 21.)
Truy về: NT-HN-07

### Thanh tiến độ, thêm việc và tổng

**FR-HN-10** Thanh tiến độ không có chữ số. Phần đầy là số việc đã xong trên số việc đang hiện, kể cả việc hiện ké và việc đã xong; việc đã xong bị ẩn theo FR-CD-09 vẫn tính như đang hiện. Xong một việc thì phần đầy tăng có hiệu ứng; bỏ xong thì rút lại. Mở màn, đổi ngày hay sang ngày mới thì thanh hiện ngay ở mức hiện tại, không chạy từ 0. Windows tắt hiệu ứng động thì thanh đổi mức không có hiệu ứng (A11Y-03). Danh sách không có việc nào thì ẩn thanh; nhóm đã xong đang ẩn mà mọi việc đã xong thì thanh vẫn hiện, đầy (#15, #74).
Truy về: NT-HN-04

**FR-HN-11** Thanh thêm việc có nút `+ Thêm việc` rộng hết hàng; bấm nút hoặc phím N thì mở popup Thêm việc (ADR-0014), ngày mặc định là ngày đang xem. Việc mới nằm cuối nhóm chưa xong (FR-VIEC-06). Cuối thanh là tổng `Kế hoạch / Thực tế` dạng `hh:mm / hh:mm` của các việc đang hiện (việc đã xong bị ẩn theo FR-CD-09 vẫn tính như đang hiện): Kế hoạch tính cả việc đã xong và việc hiện ké; Thực tế là tổng bản ghi thời gian thuộc ngày đang xem, cộng Kế hoạch của việc đã xong vào ngày đó mà chưa có bản ghi nào, cộng phần đang chạy của timer nếu đang xem hôm nay (FR-TT-12). Bản ghi không qua 00:00 (FR-TT-15). Thực tế bằng 0 thì chỉ hiện Kế hoạch (#15, #17).
Truy về: NT-HN-04, NT-HN-05

### Danh sách hôm nay

**FR-HN-12** Danh sách hôm nay gồm việc có ngày dự định hôm nay (kể cả instance của hôm nay và việc đã xong), cộng các việc hiện ké: việc dở, và việc chưa xong có hạn chót hôm nay hoặc đã qua mà ngày dự định không phải hôm nay, kể cả việc ở Drift. Việc như vậy mà ngày dự định sau hôm nay thì không hiện ké, chỉ nằm ở ngày đó (#51; thay "kể cả việc ở một ngày sau" của #15). Mỗi việc chỉ hiện một dòng; việc có ngày dự định hôm nay mà quá hạn chỉ nằm trong danh sách như việc của hôm nay. Lần bỏ lỡ không bao giờ hiện ké, kể cả khi có hạn chót đã qua. Màn không có khu Cần xử lý (ADR-0015). Tab Hôm nay ở màn Lưu trữ (FR-DRIFT-10) và ở màn Lịch (FR-BL-20), khi đang xem hôm nay, cùng cột hôm nay của Bảng (FR-BL-07) hiện đúng danh sách này.
Truy về: NT-HN-01

**FR-HN-13** Việc hiện ké giữ nguyên ngày dự định hay ngăn Drift và vị trí trong ngăn; không có thay đổi dữ liệu nào tự xảy ra vì nó hiện ké. Việc rời danh sách khi được xếp vào hôm nay, xong, bị xoá, hoặc hết điều kiện ở FR-HN-12: việc tới hạn đổi hạn chót sang sau hôm nay, bỏ hạn chót hay bị dời sang một ngày sau hôm nay; việc dở không tới hạn bị dời sang ngày khác, cho vào Drift hay trôi vào Drift (không có thông báo). Việc có hạn chót hôm nay hoặc đã qua bị cho vào Drift thì vẫn hiện ké (ADR-0015; thay phần hiện ké của FR-DRIFT-25). #51 thay "bị dời sang ngày sau thì vẫn hiện ké" của #15.
Truy về: NT-HN-02

**FR-HN-14** Việc hiện ké là một khối ở đầu nhóm chưa xong (việc của hôm nay kéo lên trên khối được, FR-HN-20), việc cũ nhất ở trên: cũ tính theo ngày dự định với việc dở, theo ngày của hạn chót với việc tới hạn không phải việc dở; bằng nhau thì việc tạo trước ở trên. Việc dở không có dấu gì riêng và không có nhãn đếm ngày bị hoãn. Hạn chót đã qua thì có tag "Quá hạn"; hạn chót hôm nay chưa qua thì hiện `Hạn <giờ>`, hoặc `Hạn hôm nay` nếu hạn chỉ có ngày, không có màu nhấn. Việc ở Drift hiện ké có nhãn "Lưu trữ · <ngăn>", không có ▶ và ô Thực tế, kể cả khi hover (#15; thay phần hiện ké của FR-DRIFT-25).
Truy về: NT-HN-01

**FR-HN-15** Một việc đang hiện ké được xếp ngầm vào hôm nay (ngày dự định thành hôm nay, số ngày bị hoãn đếm lại, việc ở Drift thì rời Drift) khi người dùng kéo đổi chỗ nó trong nhóm chưa xong, bấm Alt+↑ ↓ trên nó, bấm ▶ hoặc F, bấm Bắt đầu trong Chi tiết việc, hay sửa Kế hoạch hoặc Thực tế của nó. Sửa Kế hoạch hay Thực tế chỉ xếp ngầm khi sửa từ danh sách hôm nay (dòng việc, hoặc Chi tiết việc mở từ danh sách), ở màn Hôm nay, cột hôm nay của Bảng (FR-BL-07), ô hôm nay của kiểu xem Tháng, tab Hôm nay ở màn Lưu trữ, tab Hôm nay ở màn Lịch hay màn Tập trung (FR-TT-06); sửa từ Tìm kiếm hay popup chi tiết mục tiêu thì không. Xếp ngầm không có toast, hoàn tác được bằng Ctrl+Z, và nhật ký ghi "Xếp vào hôm nay". Một lần Ctrl+Z đưa việc về đúng như trước thao tác, cả ngày dự định hay ngăn và vị trí cũ lẫn giá trị vừa sửa. Việc rời khối hiện ké và nằm ngay dưới khối, đầu các việc của hôm nay, trừ khi kéo thì nằm theo chỗ thả; thả vào giữa khối hiện ké thì việc nằm ngay dưới khối (FR-HN-20, #116). Việc ở Drift hiện ké không có ▶ và ô Thực tế; sửa Kế hoạch của nó cũng xếp nó vào hôm nay. Đổi các trường khác không xếp ngầm (#15, ADR-0015; chuyển từ FR-VIEC-75 và phần hiện ké của FR-DRIFT-17; #16 thêm cột hôm nay của Bảng và tab Hôm nay ở màn Lịch).
Truy về: NT-HN-02

**FR-HN-16** Phím T trên một việc hiện ké xếp việc vào hôm nay, có toast Hoàn tác, việc rời khối hiện ké và nằm ngay dưới khối, đầu các việc của hôm nay (khối là một mốc, FR-HN-20; người dùng chốt ở #116). Xong một việc hiện ké thì việc Hoàn thành ở hôm nay (FR-VIEC-18), không có toast (#15).
Truy về: NT-HN-02

**FR-HN-17** Giao diện không có thao tác hàng loạt trên các việc hiện ké (không có "Đưa tất cả vào hôm nay" hay "Đưa tất cả vào Drift"); chỉ agent làm hàng loạt (#15).
Truy về: NT-HN-01

**FR-HN-18** Danh sách trống thì để trống, không có câu gợi ý, và thanh tiến độ ẩn; nút `+ Thêm việc` vẫn hiện, ở ngày đã qua thì bị disable (#15; FR-BL-11, ADR-0019 thay quy tắc ẩn nút).
Truy về: NT-HN-01

### Thứ tự và hai nhóm

**FR-HN-19** Danh sách có hai nhóm: chưa xong ở trên; đã xong ở dưới, mờ, mới xong ở trên, luôn hiện, không thu gọn. Xong một việc thì việc lên đầu nhóm đã xong; bỏ xong thì việc về cuối nhóm chưa xong. Ngoại lệ: "Ẩn việc đã xong ở Hôm nay" đang bật thì nhóm đã xong không hiện khi xem hôm nay, theo FR-CD-09 (#15, #74).
Truy về: NT-HN-03

**FR-HN-20** Thứ tự trong nhóm chưa xong do người dùng kéo; nhóm đã xong xếp theo FR-HN-19, không kéo đổi chỗ, Alt+↑ ↓ không có tác dụng (#116). Thả sang nhóm kia thì không có gì đổi. Alt+↑ / Alt+↓ đổi chỗ việc đang chọn với việc ngay trên hay ngay dưới trong nhóm chưa xong; ở đầu hay cuối nhóm thì không có tác dụng. Việc có timebox không tự sắp theo giờ; không có nút sắp xếp. Việc vừa bắt đầu hiện ké, lúc sang ngày mới hay giữa ngày, chen vào khối hiện ké theo thứ tự của FR-HN-14 (#115). Khối hiện ké là một mốc: việc của hôm nay kéo lên trên khối được và giữ chỗ đó trong ngày; không chen được vào giữa khối, thả vào giữa khối thì việc nằm ngay dưới khối; mỗi ngày mới khối xếp lại theo tuổi ở đầu nhóm (#116). Ngày đã qua và ngày tương lai cũng kéo và Alt+↑ ↓ được, trong nhóm chưa xong. Kéo đổi chỗ và Alt+↑ ↓ hoàn tác được bằng Ctrl+Z (FR-VIEC-54, #116).
Truy về: NT-HN-03

**FR-HN-21** Phím ở màn Hôm nay hoạt động như bảng mục 3.13, ngoài các phím chung của FR-VIEC-67: ↑ ↓ đi xuyên hai nhóm; Space không có tác dụng ở ngày đã qua; D trên việc dở hiện ké cho việc vào cuối Nháp, trên một lần lặp là Bỏ lần này, không có tác dụng với việc đã ở Drift; F trên việc hiện ké hay việc của ngày khác xếp việc vào hôm nay.
Truy về: NT-HN-03

### Kéo thả với thanh bên

**FR-HN-22** Thả một việc từ tab Lưu trữ, tab Mục tiêu hay tab Tìm kiếm vào danh sách thì việc nhận ngày đang xem và nằm đúng chỗ thả trong nhóm chưa xong; thả vào nhóm đã xong thì nằm cuối nhóm chưa xong. Việc đổi ngày dự định thì có toast Hoàn tác. Ở ngày đã qua, việc thả vào thành Hoàn thành ở ngày đó, thời điểm hoàn thành 23:59, nằm trong nhóm đã xong theo thời điểm hoàn thành (FR-BL-12). Việc đã xong thả vào theo FR-BL-13: ở ngày đã qua thì vẫn Hoàn thành, ở ngày đó; ở hôm nay hay ngày tương lai thì thành chưa xong (Đã xếp), đúng chỗ thả trong nhóm chưa xong (#15; #16, ADR-0019; thay "ngày đã qua không nhận việc thả vào" và "việc Hoàn thành không được nhận").
Truy về: NT-HN-09

**FR-HN-23** Kéo một việc từ danh sách sang tab Lịch thì tạo timebox (FR-HN-24); sang tab Lưu trữ thì việc vào Drift theo `drift.md` mục 3.5, lần lặp và việc Hoàn thành không được nhận; vào một mục tiêu ở cột mục tiêu hay một card ở tab Mục tiêu thì việc được gắn vào mục tiêu đó (FR-MT-31). Việc đã xong kéo sang tab Lịch thì thêm timebox, việc vẫn xong (FR-BL-24); kéo sang ngày khác theo FR-BL-13 (#15; #16, ADR-0019 thay "việc Hoàn thành không kéo sang ngày khác được").
Truy về: NT-HN-09

### Tab Lịch

**FR-HN-24** Tab Lịch ở Hôm nay không có ‹ › riêng, luôn hiện ngày đang xem của body, và vẽ ngày đó như kiểu xem Ngày của màn Lịch (FR-BL-22). Thả một việc vào một giờ thì tạo timebox đã đặt bắt đầu ở giờ thả, dài bằng Kế hoạch (FR-BL-24); ngày đang xem khác ngày dự định của việc thì việc dời sang ngày đó (FR-BL-23). Ở ngày đã qua, tab nhận việc thả vào: việc thành Hoàn thành ở ngày đó, thời điểm hoàn thành là cuối timebox nhưng không muộn hơn 23:59 (FR-BL-12); việc đã xong ở chính ngày đó thì thêm timebox và giữ thời điểm hoàn thành (FR-BL-24). Lỗi kết nối Google có dòng báo đầu tab (FR-GC-22); timebox chưa đồng bộ có nút ↻ (FR-GC-15) (#15; #16, ADR-0019 thay "ngày đã qua không nhận việc thả vào").
Truy về: NT-HN-11

**FR-HN-25** Header của tab Lịch có menu `Hiện lịch` gồm Snow Rise (timebox), từng lịch Google đang đồng bộ và `Việc đã hoàn thành` (bật thì timebox của việc đã xong hiện mờ, tắt thì ẩn); cuối menu là `Quản lý lịch…` mở phần kết nối Google của mục Lịch trong Cài đặt, hoặc `Kết nối Google Calendar…` khi chưa kết nối (FR-GC-02). Ẩn một lịch chỉ ảnh hưởng chỗ xem, agent vẫn tránh giờ bận. Lựa chọn là cài đặt của máy, dùng chung cho tab Lịch ở mọi màn và màn Lịch; mặc định mọi mục bật (#15).
Truy về: NT-HN-11

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-HN-01 | FR-HN-02, 12, 14, 17, 18 |
| NT-HN-02 | FR-HN-13, 15, 16 |
| NT-HN-03 | FR-HN-19, 20, 21 |
| NT-HN-04 | FR-HN-10, 11 |
| NT-HN-05 | FR-HN-11 |
| NT-HN-06 | FR-HN-03, 04, 05, 06 |
| NT-HN-07 | FR-HN-08, 09 |
| NT-HN-08 | FR-HN-07 |
| NT-HN-09 | FR-HN-22, 23 |
| NT-HN-10 | FR-HN-01 |
| NT-HN-11 | FR-HN-24, 25 |

## 7. Điểm suy ra khi viết

### Đã chốt ở #15

Ba điểm suy ra của #15 đã được xác nhận ở comment bổ sung sau review PR #48, nên viết thẳng vào FR:

- Việc được xếp ngầm rời khối hiện ké, nằm ngay dưới khối, trừ khi kéo thì nằm theo chỗ thả (FR-HN-15).
- Bấm ▶, phím F hay nút Bắt đầu trên một việc của ngày khác hôm nay thì việc được xếp vào hôm nay (FR-VIEC-72, FR-HN-21).
- Màu mặc định của channel mới (FR-VIEC-74).

Hai điểm khác ở mục 13 của #15 đã có câu chốt ở mục 1 và 12 của cùng comment: phím T trên việc hiện ké xếp vào hôm nay; việc ở Drift hiện ké không có ▶. Bộ lọc channel dùng chấm màu như dropdown đã chốt ở mục 9 của cùng comment (FR-VIEC-74).

### Chốt khi review PR #50

- **Thoát màn Tập trung** là quay lại màn trước: Hôm nay hiện lại như lúc rời, kể cả ngày đang xem và bộ lọc. Không phải ngoại lệ của "rời màn rồi quay lại thì về hôm nay", vì quy tắc đó chỉ áp khi vào lại màn từ thanh điều hướng (FR-HN-04).

### Duyệt ở #46

Duyệt 04/12/2026: giữ mọi điểm như đề xuất, trừ điểm 3 (đổi khi duyệt).

Điểm từ mục 13 của #15:

1. **↑ ↓ đi xuyên hai nhóm** chưa xong / đã xong (mục 3.13, FR-HN-21).
2. **D trên việc dở hiện ké** cho việc vào cuối Nháp; trên một lần lặp là Bỏ lần này (mục 3.13, FR-HN-21).
3. **Space ở ngày đã qua** không có tác dụng; xong / bỏ xong bằng ô xong (mục 3.9, FR-HN-05, 21). Đề xuất ban đầu là "Space vẫn xong / bỏ xong được", bị bỏ khi duyệt.
4. **"Quản lý channel" trong cửa sổ Thêm việc nhanh:** đóng cửa sổ, nội dung đang viết bị xoá, mở cửa sổ app ở Cài đặt › Channel; không có đường quay lại cửa sổ nhanh. Ghi ở [`viec.md`](viec.md) mục 3.2 và FR-VIEC-61, vì thuộc popup Thêm việc.

Điểm phát sinh khi viết file này:

5. **Thứ tự giữa các việc hiện ké:** "cũ" theo ngày dự định với việc dở, theo ngày của hạn chót với việc tới hạn không phải việc dở; bằng nhau thì việc tạo trước ở trên (FR-HN-14).
6. **Việc của hôm nay kéo lên trên việc hiện ké được** và giữ chỗ đó; việc vừa bắt đầu hiện ké thì chen vào khối hiện ké theo tuổi (FR-HN-20; sửa theo prototype #115, #116).
7. **Sửa Kế hoạch hay Thực tế chỉ xếp ngầm khi sửa từ danh sách hôm nay.** Sửa cùng việc dở từ Bảng (ở cột ngày cũ của nó), Tìm kiếm hay popup chi tiết mục tiêu thì ngày dự định không đổi (FR-HN-15). Không có giới hạn này thì sửa Kế hoạch một việc dở ở cột Thứ Hai trên Bảng sẽ kéo nó sang hôm nay. Sửa theo #16: việc dở nay chỉ hiện ở cột hôm nay của Bảng (ADR-0020), nên cột đó xếp ngầm như danh sách hôm nay.
8. **Một lần Ctrl+Z** hoàn tác cả xếp ngầm lẫn giá trị vừa sửa (FR-HN-15).
9. **Phím N ở ngày đã qua** không có tác dụng, như nút `+ Thêm việc` bị ẩn (FR-HN-05). Sửa theo #16: nút nay hiện nhưng bị disable (FR-BL-11); phím N vẫn không có tác dụng.
10. **Ngày đã qua và ngày tương lai kéo đổi chỗ được** và Alt+↑ ↓ được (FR-HN-20).
11. **Bộ lọc channel** giữ khi đổi ngày đang xem và khi ẩn xuống khay; việc mới không khớp vẫn hiện; kéo khi đang lọc theo FR-DRIFT-21 (FR-HN-09).
12. **Lần bỏ lỡ có hạn chót đã qua** cũng không hiện ké (FR-HN-12).
13. **Tab Lịch ở ngày đã qua** không nhận việc thả vào (FR-HN-24). Đã thay bởi ADR-0019 (#16): nay nhận, việc thả vào thành Hoàn thành ở ngày đó (FR-BL-12).
14. **Menu `Hiện lịch`** mặc định bật mọi mục (FR-HN-25).
15. **Sang ngày mới (00:00) khi đang xem ngày mai:** ngày đó trở thành hôm nay, màn hiện danh sách hôm nay kèm việc hiện ké (FR-HN-07). Ban đầu viết "qua mốc đầu ngày"; ADR-0017 (#16) bỏ mốc đầu ngày.
16. **Thanh tiến độ đếm theo số việc**, không theo thời lượng (FR-HN-10). #15 nói "mỗi lần xong một việc thì phần xanh lá đầy lên" và "mẫu số là mọi việc đang hiện".

### Sửa theo #16 (#51)

Sửa 04/12/2026 theo [`bang-va-lich.md`](bang-va-lich.md); không đánh lại số FR:

- Bỏ mốc đầu ngày, sang ngày mới lúc 00:00 (ADR-0017): mục 3.4, 3.7, 3.10; FR-HN-07, 10; NT-HN-08.
- Ngày đã qua mờ một bậc, `+ Thêm việc` disable thay vì ẩn, nhận việc thả vào và việc thành Hoàn thành (ADR-0019, FR-BL-11, 12): mục 3.4, 3.9, 3.11, 3.12; FR-HN-05, 18, 22, 24.
- Việc đã xong kéo hay thả sang ngày khác theo FR-BL-13: mục 3.11; FR-HN-22, 23.
- Bộ lọc dạng nút `Bộ lọc` / `#Cá nhân +2 ×` (FR-BL-14): mục 2, 3.3; FR-HN-08; NT-HN-07.
- Cột hôm nay của Bảng và tab Hôm nay ở màn Lịch hiện danh sách hôm nay và xếp ngầm như nó (FR-BL-07, 20; điểm 12 của `bang-va-lich.md` mục 7): mục 3.5, 3.6; FR-HN-12, 15.
- Tab Lịch vẽ như kiểu xem Ngày của màn Lịch (FR-BL-22): mục 3.12; FR-HN-24.
- Việc tới hạn có ngày dự định sau hôm nay không hiện ké (điểm 54 của `bang-va-lich.md`, đổi khi duyệt ở #51; ghi chú ở ADR-0015): mục 3.5; FR-HN-12, 13.

### Sửa theo #17 (#58)

Sửa 05/12/2026 theo [`tap-trung.md`](tap-trung.md); không đánh lại số FR:

- Màn Tập trung không có nút thoát, chỉ Esc (FR-TT-04): mục 3.2; FR-HN-04.
- ⏸ trên dòng việc kèm tổng Thực tế, chữ trung tính, không đổ nền màu: mục 3.8 (#123).
- Bản ghi qua 00:00 tách làm hai (ADR-0022), tổng của ngày cộng phần đang chạy: mục 3.4; FR-HN-11.
