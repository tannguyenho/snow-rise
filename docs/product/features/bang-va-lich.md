# Nhóm Bảng và Lịch

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#51), sửa theo #17 (#58), sửa theo #19 (#65), sửa theo #22 (#76), sửa FR-BL-02, 28 theo #74 (#79); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa FR-BL-03, 16 theo #110 (#148); sửa theo kết quả prototype #115, #116 và #123

Flow, checklist nghiệm thu và FR của màn Bảng, màn Lịch, và các quy tắc chung về ngày đã qua, timebox, giờ làm. Nguồn là kết quả grilling ở #16 cùng bốn ADR:

- [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md): bỏ mốc đầu ngày, giờ làm;
- [ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md): timebox tạm;
- [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md): ngày đã qua nhận việc thả vào;
- [ADR-0020](../../adr/0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md): Bảng cuộn ngang liên tục.

Mô hình dữ liệu và ràng buộc chung nằm ở [`SRS.md`](../SRS.md); mâu thuẫn thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Ngày làm việc, Lịch làm việc, Timebox, Timebox đã đặt, Timebox tạm, Lần dự kiến, Danh sách hôm nay, Hiện ké. Test case: [`tests/bang-va-lich.md`](../tests/bang-va-lich.md).

Cả nhóm là **Bắt buộc**, kể cả bốn kiểu xem của Lịch và timebox tạm. Không có phần Nên có.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code. Các điểm #16 chưa nói thẳng nằm ở mục 7, đã duyệt (#51).

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Ngày làm việc là ngày lịch; giờ làm dùng ra sao | Màn Chọn giờ làm việc và các màn khác của onboarding: [`onboarding.md`](onboarding.md) FR-OB-11 đến 13. Chỉnh giờ làm ở Cài đặt › Lịch: [`cai-dat.md`](cai-dat.md) FR-CD-10 đến 12. Đổi timezone: FR-CD-28 đến 31 |
| Màn Bảng: cuộn, header, cột, kéo thả, phím | Dòng việc, ▶ / ⏸, popup Thêm việc, Chi tiết việc: [`viec.md`](viec.md) mục 3.1, 3.3, 3.15 |
| Ngày đã qua ở mọi chỗ hiện một ngày: hiển thị, nhận việc thả vào để log | Danh sách hôm nay, việc hiện ké, xếp ngầm: [`hom-nay.md`](hom-nay.md) mục 3.5–3.7 |
| Bộ lọc channel dạng `#Cá nhân +2 ×` (quy tắc chung cho mọi bộ lọc) | Bộ lọc của Lưu trữ, tab Hôm nay và tab Lịch ở màn Lưu trữ: [`drift.md`](drift.md) |
| Màn Lịch: kiểu xem, header, trục giờ, thanh bên có tab Hôm nay | Kết nối Google, chọn lịch, lỗi kết nối, đồng bộ, nút ↻ của timebox chưa đồng bộ: [`lich-google.md`](lich-google.md) FR-GC-01 đến 09, 14 đến 16, 21 đến 26; SRS mục 6 |
| Timebox đã đặt, timebox tạm, block, khối chồng, timebox khi chạy timer và khi xong việc | Màn Tập trung, timer, bản ghi thời gian, tự dừng: [`tap-trung.md`](tap-trung.md). Nhắc trước giờ bắt đầu của timebox đã đặt (Việc tới giờ): [`thong-bao.md`](thong-bao.md) FR-TB-18 đến 22 |
| Cách vẽ sự kiện Google trên lịch, popover sự kiện | Agent xếp lịch trong giờ làm, tránh giờ bận: [`agent.md`](agent.md) FR-AG-06, 28; tool `get_days`, `update_tasks`: [`mcp-local.md`](../mcp-local.md) |
| Kiểu xem Tháng; lần dự kiến trên lịch và danh sách | Design các màn này: ticket design gắn label `subframe` (tạo sau) |

## 2. Bố cục

**Bảng**

```
┌──────┬─────────────────────────────────────────────────────────────┬──────────┐
│      │ ‹ Hôm nay ›   [Bộ lọc]                                      │          │
│ Thanh├───────────────┬───────────────┬───────────────┬─────────────┤ Lịch ·   │
│ trái │ Thứ Ba        │ Thứ Tư        │ Thứ Năm       │ Thứ Sáu   … │ Mục tiêu │
│      │ 08/12         │ 09/12         │ 10/12         │ 11/12       │ · Lưu trữ│
│      │ ▓▓▓▓░░░░░░    │ ░░░░░░░░░░    │               │             │ · Tìm    │
│      │ + Thêm việc   │ + Thêm việc   │ + Thêm việc   │ + Thêm việc │ kiếm ·   │
│      │   05:30/02:10 │         03:00 │               │             │ Agent    │
│      │ ☐ Việc dở     │ ☐ Họp nhóm    │ (cột trống)   │             │          │
│      │ ☐ Viết báo cáo│ ☐ Đọc tài liệu│               │             │          │
│      │ ☑ Đọc email   │               │               │             │          │
└──────┴───────────────┴───────────────┴───────────────┴─────────────┴──────────┘
  hôm nay là cột đầu; cuộn ngang liên tục về hai phía
```

**Lịch, kiểu xem Tuần**

```
┌──────┬──────────────────────────────────────────────────────────────┬─────────┐
│      │ ‹ Tuần này ›  [Bộ lọc]           [Tuần ▾]  [Hiện lịch ▾]     │         │
│ Thanh├──────┬───────┬───────┬───────┬───────┬───────┬──────┬───────┤ Hôm nay │
│ trái │      │ T2 07 │ T3 08 │ T4 09 │ T5 10 │ T6 11 │ T7 12│ CN 13 │ ·       │
│      │      │ (dải sự kiện cả ngày)                         │       │ Mục tiêu│
│      │ 08:00│░░░░░░░│███████│       │       │       │      │       │ ·       │
│      │ 09:00│ ▒▒▒▒▒ │ ▓ Họp │ ┊tạm┊ │       │       │      │       │ Lưu trữ │
│      │ 10:00│       │──bây giờ──    │       │       │      │       │ · Tìm   │
│      │      │       │ ┊tạm┊ │       │       │       │      │       │ kiếm ·  │
└──────┴──────┴───────┴───────┴───────┴───────┴───────┴──────┴───────┴─────────┘
  ▓ timebox đã đặt (nền đặc) · ┊tạm┊ timebox tạm (chấm chấm) · ▒ sự kiện Google
  ░ ngoài giờ làm (tô nhạt)
```

**Lịch, kiểu xem Tháng**

```
‹ Tháng này ›  [Bộ lọc]                       [Tháng ▾]  [Hiện lịch ▾]
 Thứ Hai     Thứ Ba      Thứ Tư   …   Chủ Nhật
┌───────────┬───────────┬──────────    ┬───────────┐
│ 30 (nhạt) │ 1         │ 2            │ 6         │
│           │ ● Sinh nhật│ ● 09:00 Họp │           │
│           │ ● 08:00 A │ ● B          │           │
│           │ +2        │              │           │
└───────────┴───────────┴──────────    ┴───────────┘
  5 hàng tuần, hoặc 6 khi tháng trải trên 6 tuần
```

## 3. Flow

### 3.1 Ngày làm việc và giờ làm

Theo [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md).

- **Ngày làm việc** là ngày lịch 00:00–24:00 theo timezone của hồ sơ. Không còn mốc đầu ngày. Mọi quy tắc trước đây chạy "ở mốc đầu ngày" (sang ngày mới ở màn Hôm nay, trôi vào Drift, sinh lần, purge, hạn chót chỉ có ngày thành quá hạn) chạy lúc **00:00**.
- **Giờ làm** là khoảng bắt đầu – kết thúc, thuộc lịch làm việc. Bản 1.0 có một giờ làm áp cho mọi ngày, kể cả Thứ Bảy và Chủ Nhật; không còn giờ làm riêng từng thứ (#74, ghi chú 08/12/2026 ở ADR-0017).
- **Ngày làm việc** trong lịch làm việc cố định Thứ Hai–Thứ Sáu, không có chỗ sửa (#74).
- **Onboarding** có một màn riêng để chọn giờ làm: màn Chọn giờ làm việc, sau màn Giới thiệu; thanh trượt chọn sẵn 08:00–18:00 ([`onboarding.md`](onboarding.md) FR-OB-11 đến 13).
- **Cài đặt › Lịch:** chỉnh giờ làm bằng cùng thanh trượt đó, thả tay là lưu, áp ngay cho hôm nay ([`cai-dat.md`](cai-dat.md) FR-CD-10 đến 12).
- Giờ làm nằm trong một ngày: kết thúc sau bắt đầu ít nhất 15 phút, không quá 24:00. Thanh trượt không cho hai đầu vượt nhau, nên không có giá trị sai để báo lỗi.
- Giờ làm dùng cho: tô nhạt phần ngoài giờ làm trên lịch (mục 3.9), xếp hàng timebox tạm (mục 3.13), và agent lập kế hoạch ([`agent.md`](agent.md) FR-AG-06; giờ làm nằm trong kết quả của `get_days`, [`mcp-local.md`](../mcp-local.md)). Giờ làm không chặn thao tác nào của người dùng: kéo việc ra ngoài giờ làm vẫn được.

### 3.2 Bảng: cuộn và header

Theo [ADR-0020](../../adr/0020-bang-cuon-ngang-lien-tuc-hom-nay-o-cot-dau.md).

- Bảng là một dải cột ngày **cuộn ngang liên tục**, tải dần cả về trước lẫn về sau. Cột ngày rộng tối thiểu **280**; số cột thấy cùng lúc là số cột vừa vùng chính, các cột giãn đều cho kín, không có nửa cột thò ra ([ADR-0039](../../adr/0039-cua-so-hep-app-tu-thu-thanh-tam-theo-nguong-chung.md), #110). Ví dụ: 960 khi hai thanh đã tự thu: 3 cột; 1440 đủ hai thanh: 3; 1920: 5. Thanh tự thu ở cửa sổ hẹp: [`windows.md`](windows.md) FR-WIN-42.
- **Mở màn** thì hôm nay là cột đầu tiên. Rời màn rồi quay lại (từ thanh điều hướng) thì hôm nay lại là cột đầu. Thoát màn Tập trung là quay lại màn trước: Bảng hiện lại như lúc rời, như FR-HN-04.
- Ngày ngoài lịch làm việc là cột như mọi ngày.
- **Header** `‹ Hôm nay ›`:
  - nhãn là ngày của **cột đầu tiên** đang hiện: Hôm qua, Hôm nay, Ngày mai, xa hơn thì `08/12`;
  - ‹ › cuộn một ngày;
  - bấm nhãn thì mở lịch để chọn một ngày; ngày đó thành cột đầu;
  - cột đầu không phải hôm nay thì có thêm "Quay lại hôm nay";
  - bộ lọc channel (mục 3.7) áp cho mọi cột.
- Cuộn bằng chuột hay touchpad thì dừng lại khớp mép trái của một cột, để nhãn luôn nói đúng cột đầu.
- **Sang ngày mới (00:00) khi màn đang mở:** cột đầu đang là hôm nay thì Bảng dời để hôm nay mới là cột đầu; đang ở ngày khác thì giữ nguyên, nhãn tính lại. Đang kéo dở thì đợi thả xong. Popup đang mở giữ nguyên.

### 3.3 Bảng: một cột

Từ trên xuống, giống phần ngày của màn Hôm nay ([`hom-nay.md`](hom-nay.md) mục 3.4):

1. **Thứ** rồi **ngày** (`08/12`).
2. **Thanh tiến độ:** cùng quy tắc với Hôm nay (FR-HN-10). Cột trống thì ẩn thanh; tổng vẫn hiện như Hôm nay (FR-HN-18).
3. **`+ Thêm việc`** kèm tổng `Kế hoạch / Thực tế` của cột, tính như FR-HN-11. Thực tế bằng 0 thì chỉ hiện Kế hoạch. Bấm thì mở popup Thêm việc, ngày là ngày của cột.
4. **Nhóm chưa xong**, rồi **nhóm đã xong** (mờ, mới xong ở trên, luôn hiện).

- **Dòng việc** là dòng chung ([`viec.md`](viec.md) mục 3.15), rút gọn vì cột hẹp: design chọn cột nào ẩn (FR-VIEC-69). ▶ chỉ hiện khi hover, kể cả ở cột hôm nay; "▶ luôn hiện ở việc chưa xong đầu tiên" chỉ có ở màn Hôm nay (FR-VIEC-72).
- **Cột hôm nay** là đúng danh sách hôm nay ([`hom-nay.md`](hom-nay.md) mục 3.5), kể cả việc hiện ké, cùng thứ tự, cùng quy tắc xếp ngầm.
- **Mỗi việc chỉ có một dòng trên Bảng.** Việc dở đang hiện ké ở cột hôm nay thì không hiện ở cột ngày dự định của nó.
- **Kéo một việc tới hạn** (hạn chót hôm nay hay đã qua) từ cột hôm nay sang một cột sau: ngày dự định đổi, có toast Hoàn tác; việc rời cột hôm nay và nằm ở cột đích, tính vào tổng của cột đích, vì việc tới hạn có ngày dự định sau hôm nay không hiện ké (FR-HN-12, 13; điểm 54).
- **Cột ngày đã qua:** theo mục 3.6. Danh sách gồm mọi việc có ngày dự định là ngày đó, trừ việc dở đang hiện ké ở cột hôm nay.
- **Cột ngày tương lai:** việc có ngày dự định là ngày đó, kể cả việc tới hạn (việc này không hiện ké ở cột hôm nay).
- Lần dự kiến hiện như việc thường (mục 3.18).

### 3.4 Bảng: kéo thả

- **Trong cột:** đổi chỗ, chỉ trong nhóm của việc (như FR-HN-20). Trên cột hôm nay, kéo đổi chỗ một việc hiện ké là xếp ngầm nó vào hôm nay (FR-HN-15).
- **Sang cột khác** là dời có chủ đích ([`viec.md`](viec.md) mục 3.4): ngày dự định đổi, số ngày bị hoãn đếm lại, timebox chưa diễn ra bị gỡ, có toast Hoàn tác. Việc nằm đúng chỗ thả trong nhóm chưa xong; thả vào nhóm đã xong thì nằm cuối nhóm chưa xong.
- **Sang cột ngày đã qua:** việc thành Hoàn thành ở ngày đó (mục 3.6).
- **Việc đã xong** kéo sang cột khác: theo mục 3.6.
- **Tới mép trái hay mép phải** trong lúc kéo thì Bảng tự cuộn, nên kéo được sang tuần khác.
- **Sang thanh bên:**
  - tab Lịch: tạo timebox đã đặt ở giờ thả (mục 3.11); tab Lịch ở Bảng hiện hôm nay, nên việc của ngày khác được dời sang hôm nay;
  - tab Lưu trữ: việc vào Drift theo [`drift.md`](drift.md) mục 3.5; lần lặp không nhận;
  - card ở tab Mục tiêu: gắn việc vào mục tiêu đó (FR-MT-31).
- **Từ thanh bên vào một cột** (tab Lưu trữ, tab Mục tiêu, tab Tìm kiếm): việc nhận ngày của cột, nằm đúng chỗ thả, có toast Hoàn tác. Việc ở Drift thì rời Drift.

### 3.5 Bảng: phím

Phím chung ở [`viec.md`](viec.md) mục 3.14. Ở Bảng:

| Phím | Tác dụng |
|---|---|
| ↑ ↓ | Chọn việc trong cột, đi xuyên hai nhóm như Hôm nay |
| ← → | Sang cột kề, chọn việc ở cùng vị trí, hoặc việc cuối nếu cột kề ngắn hơn. Cột kề trống thì chính cột đó được chọn; từ một cột trống, ← → chọn việc đầu tiên của cột kề. Tới mép thì Bảng tự cuộn |
| Alt+↑ / Alt+↓ | Đổi chỗ trong cùng nhóm. Trên một việc hiện ké ở cột hôm nay thì xếp ngầm vào hôm nay |
| Alt+← / Alt+→ | Không có |
| N | Mở popup Thêm việc với ngày của cột đang chọn (cột của việc đang chọn, hoặc cột trống đang chọn); chưa chọn gì thì hôm nay. Cột ngày đã qua: không có tác dụng |
| Space | Xong / bỏ xong. Ở cột ngày đã qua không có tác dụng; dùng ô xong |
| T, D, F | Như màn Hôm nay (FR-HN-21) |

### 3.6 Ngày đã qua

Theo [ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md). Áp cho mọi chỗ hiện một ngày: cột Bảng; danh sách của màn Hôm nay khi xem ngày đã qua; tab Hôm nay và tab Lịch (ở mọi màn); màn Lịch, kể cả ô của kiểu xem Tháng.

**Hiển thị:**

- mờ một bậc: chữ, card, thứ và ngày, thanh tiến độ, block timebox;
- giữ nguyên layout: `+ Thêm việc` vẫn hiện nhưng bị disable, tổng `Kế hoạch / Thực tế` vẫn hiện;
- phím N không có tác dụng; kéo một khoảng giờ hay bấm vào giờ trống trên lịch không mở popup; ô của Tháng không có nút `+`.

**Nhận việc thả vào để log.** Việc thả vào một ngày đã qua thành **Hoàn thành ở ngày đó**:

- thả một việc vào một giờ: timebox đã đặt nằm đúng chỗ thả, dài bằng Kế hoạch; kéo một timebox sang thì timebox giữ độ dài;
- thời điểm hoàn thành là cuối timebox, nhưng không muộn hơn 23:59 của ngày đó (timebox kéo qua 00:00 thì lấy 23:59);
- thả vào danh sách (cột Bảng, danh sách Hôm nay, tab Hôm nay, ô Tháng): thời điểm hoàn thành là 23:59 của ngày đó;
- việc vào nhóm đã xong, theo thời điểm hoàn thành (mới ở trên); cùng thời điểm thì việc thả sau ở trên;
- Thực tế theo quy tắc cũ: không tạo bản ghi thời gian; việc chưa có bản ghi thì Kế hoạch được tính vào ngày đó (glossary **Thời gian thực tế**);
- có toast Hoàn tác; nhật ký ghi đổi ngày và hoàn thành;
- việc ở Drift rời Drift; lần lặp cũng nhận.

**Kéo một việc đã xong:**

- sang một ngày đã qua khác: vẫn Hoàn thành, ở ngày mới; thời điểm hoàn thành tính lại như trên;
- sang hôm nay hay một ngày tương lai: việc thành **chưa xong** (Đã xếp) ở ngày đó, hiểu là làm lại; nằm đúng chỗ thả trong nhóm chưa xong;
- có toast Hoàn tác.

Chỉ **kéo** mới đổi được ngày của việc đã xong. Chip Ngày của việc Hoàn thành vẫn khoá; phím T và D vẫn không có tác dụng với nó (FR-VIEC-19).

**Vẫn làm được ở ngày đã qua:** xong (theo FR-VIEC-18: việc Hoàn thành ở ngày bấm xong, tức hôm nay), bỏ xong (bằng ô xong), sửa trường, kéo đổi chỗ, kéo sang ngày khác; timebox vẫn kéo đổi giờ, co mép dưới, kéo sang ngày khác và gỡ được.

Kéo một việc đang chạy timer vào một ngày đã qua thì việc thành Hoàn thành, nên timer dừng và timebox đang diễn ra kết thúc như khi xong việc (mục 3.14).

**Google Calendar:** timebox đã có sự kiện trên lịch Snow Rise thì sự kiện đi theo khi timebox bị kéo sang ngày đã qua; timebox mới tạo ở ngày đã qua không được ghi lên Google (FR-GC-12). Mục này chỉ áp cho thao tác trong app: sự kiện bị kéo về một ngày đã qua ở bên Google thì app không dời việc và việc không thành Hoàn thành (FR-GC-19).

### 3.7 Bộ lọc channel

Quy tắc chung cho bộ lọc channel ở Hôm nay, Bảng, Lịch, và cho hai bộ lọc Channel, Ưu tiên của Lưu trữ.

```
Chưa lọc:          [Bộ lọc]
Một channel:       [#Cá nhân ×]
Nhiều channel:     [#Cá nhân +2 ×]
```

- Nút ghi `Bộ lọc` khi chưa lọc. Chọn một channel thì nút thành `#Cá nhân ×`, kèm chấm màu như dropdown channel (FR-VIEC-74); chọn nhiều thì `#Cá nhân +2 ×`, tên là channel đứng đầu theo thứ tự channel. Bấm phần tên thì mở lại danh sách chọn; bấm × thì bỏ lọc.
- Không còn dòng "Đang lọc · Bỏ lọc".
- Bộ lọc chỉ ẩn, không đổi vị trí của việc nào. Thanh tiến độ và tổng tính theo việc đang hiện (FR-HN-08).
- **Không lưu:** rời màn hay thoát hẳn app thì mất; ẩn cửa sổ xuống khay thì giữ. Mỗi màn có bộ lọc riêng. Riêng bộ lọc của Lưu trữ dùng chung giữa màn và tab Lưu trữ, nên đổi màn không làm mất, chỉ thoát hẳn app mới mất (FR-DRIFT-20).
- Lưu trữ có hai nút (Channel, Ưu tiên). Chưa lọc thì hai nút ghi tên bộ lọc, `Channel` và `Ưu tiên`, thay cho `Bộ lọc`, để phân biệt được.
- Bộ lọc của màn không áp cho các tab ở thanh bên.
- Trên Bảng, bộ lọc áp cho mọi cột. Trên Lịch, bộ lọc ẩn block timebox (đã đặt và tạm) và dòng việc ở Tháng của việc không khớp; sự kiện Google không có channel nên không bị lọc. Hàng tạm vẫn tính trên mọi việc của ngày (ADR-0018).
- Việc mới thêm khi đang lọc mà không khớp vẫn hiện cho tới khi đổi bộ lọc hoặc rời màn; kéo khi đang lọc theo FR-DRIFT-21.

### 3.8 Lịch: kiểu xem và header

- **Kiểu xem:** Ngày, 5 ngày, Tuần, Tháng. Chọn bằng nút chọn kiểu xem ở header. Kiểu xem là cài đặt của máy (SRS mục 2.4): mở lại app vẫn giữ. Mặc định là Tuần.
- **Cửa sổ hẹp** (ADR-0039, #110): kiểu xem không tự đổi theo bề rộng cửa sổ. Ở 960, Tuần vẫn 7 cột (khoảng 114 mỗi ngày); tiêu đề timebox dài cắt bằng "…", rê chuột lên block thì thấy đủ tiêu đề.
- **Ngày neo:** Lịch luôn neo một ngày. Mở màn (từ thanh điều hướng) thì ngày neo là hôm nay. Đổi kiểu xem thì giữ ngày neo: kiểu xem mới hiện ngày, tuần hay tháng chứa ngày neo.
- **Header theo kiểu xem:**

| Kiểu xem | Nhãn | ‹ › | "Quay lại …" |
|---|---|---|---|
| Ngày | Hôm qua, Hôm nay, Ngày mai, xa hơn `08/12` (như Hôm nay) | ± 1 ngày | "Quay lại hôm nay" |
| 5 ngày | Tuần trước, Tuần này, Tuần sau, xa hơn `07–11/12` | ± 1 tuần | "Quay lại tuần này" |
| Tuần | Tuần trước, Tuần này, Tuần sau, xa hơn `07–13/12` | ± 1 tuần | "Quay lại tuần này" |
| Tháng | Tháng trước, Tháng này, Tháng sau, xa hơn `12/2025` | ± 1 tháng | "Quay lại tháng này" |

- Khoảng ngày qua hai tháng ghi `28/12–03/01`.
- ‹ › dời ngày neo theo bước của kiểu xem; sang tháng ngắn hơn thì kẹp vào ngày cuối tháng (31/01 › 28/02 › 28/03). "Quay lại …" đặt ngày neo về hôm nay.
- Bấm nhãn thì mở lịch để chọn một ngày; ngày đó thành ngày neo.
- **5 ngày** luôn là Thứ Hai–Thứ Sáu của tuần ISO chứa ngày neo, không theo lịch làm việc. Ngày neo là Thứ Bảy hay Chủ Nhật thì hiện Thứ Hai–Thứ Sáu của tuần đó.
- **Tuần** là Thứ Hai–Chủ Nhật của tuần ISO.
- Kiểu xem nào cũng có bộ lọc channel (mục 3.7), nút chọn kiểu xem và menu `Hiện lịch` (FR-HN-25).
- Không có phím đổi kiểu xem ở 1.0. Phím N mở popup Thêm việc với hôm nay nếu hôm nay nằm trong khoảng đang xem, không thì với ngày đầu tiên của khoảng đang xem (kiểu xem Ngày: chính ngày đó; Tháng: ngày 1 của tháng; ở Tháng, khoảng đang xem là các ngày của tháng đó, không tính ô của tháng bên cạnh). Ngày đó đã qua thì N không có tác dụng.
- Rời màn rồi quay lại thì ngày neo về hôm nay, kiểu xem giữ. Thoát Tập trung thì Lịch hiện lại như lúc rời.
- **Sang ngày mới (00:00) khi màn đang mở:** ngày neo đang là hôm nay thì đi theo hôm nay mới; khác thì giữ, nhãn tính lại.

### 3.9 Lịch: trục giờ (Ngày, 5 ngày, Tuần)

- Trục **00:00–24:00**. Timebox lúc 01:00 nằm ở ngày của nó; không có dải "thuộc ngày hôm trước".
- Mỗi cột tô nhạt phần **ngoài giờ làm** của ngày đó (mục 3.1).
- Cột hôm nay có **vạch bây giờ**.
- **Mở màn** hay đổi kiểu xem: hôm nay nằm trong khoảng đang xem thì cuộn để thấy vạch bây giờ; không thì cuộn tới đầu giờ làm sớm nhất trong các ngày đang xem.
- ‹ ›, "Quay lại …" và chọn ngày neo giữ nguyên vị trí cuộn của trục giờ.
- **Lưới 5 phút:** kéo thả, kéo một khoảng giờ và co mép dưới đều bắt tới bậc 5 phút gần nhất. Timebox ngắn nhất 5 phút.
- **Dải trên cùng** chỉ có sự kiện Google cả ngày. Việc không có giờ không nằm ở dải này.
- **Offline** khi xem ngày ngoài phạm vi bản sao sự kiện (GC-08): timebox và việc vẫn hiện; đầu lịch có một dòng báo cần kết nối mạng để hiện sự kiện của những ngày này.

### 3.10 Lịch: thanh bên

- Thanh bên của màn Lịch có các tab **Hôm nay**, Mục tiêu, Lưu trữ, Tìm kiếm, Agent; không có tab Lịch. Thay quyết định "Lịch không có tab Hôm nay" của #15.
- **Tab Hôm nay** là đúng tab Hôm nay của màn Lưu trữ (FR-DRIFT-10): có ngày riêng, mặc định hôm nay, nút ‹ › và ô chọn ngày; khi xem hôm nay thì hiện đúng danh sách hôm nay, kể cả việc hiện ké. Ngày của tab không đi theo ngày neo của Lịch. Rời màn Lịch thì ngày của tab về hôm nay.
- Kéo việc từ tab Hôm nay, Mục tiêu, Lưu trữ hay Tìm kiếm vào một giờ trên lịch thì tạo timebox đã đặt (mục 3.11); vào một ô của Tháng thì việc nhận ngày đó, không có timebox.
- **Kéo một timebox ra thanh bên** (timebox đã đặt, hay khối tạm: khối tạm không có timebox nào để gỡ):
  - vào tab Lưu trữ: việc vào Drift, timebox chưa diễn ra bị gỡ, có toast Hoàn tác; lần lặp và việc Hoàn thành không nhận (FR-DRIFT-16);
  - vào tab Hôm nay: ngày của tab khác ngày dự định thì việc dời sang ngày đó (timebox chưa diễn ra bị gỡ, toast Hoàn tác); ngày của tab đã qua thì theo mục 3.6; việc đã xong thì theo mục 3.6 "Kéo một việc đã xong"; cùng ngày thì chỉ đổi vị trí trong danh sách, timebox giữ;
  - vào card ở tab Mục tiêu: gắn việc vào mục tiêu, timebox giữ.
- Kéo một timebox từ tab Lịch ở Bảng vào một cột thì như kéo nó vào tab Hôm nay: việc nhận ngày của cột.

### 3.11 Timebox đã đặt: tạo

**Bất biến:** timebox chưa diễn ra luôn nằm trong ngày dự định của việc.

- Một timebox thuộc ngày của giờ bắt đầu. Timebox kéo qua 00:00 (co mép dưới, hay timer chạy qua nửa đêm) vẫn hợp lệ: phần sau 00:00 vẽ tiếp ở đầu cột ngày hôm sau, và vẫn là của việc đó. Ở kiểu xem Ngày và tab Lịch, co mép dưới tới 24:00 thì dừng ở mép; muốn dài hơn thì dùng kiểu xem có ngày hôm sau.

- **Kéo một khoảng giờ** trên lịch: popup Thêm việc mở với ngày và giờ đó; Kế hoạch bằng độ dài khoảng kéo (FR-VIEC-03, 70); lưu thì việc có một timebox đã đặt đúng khoảng đó.
- **Bấm vào giờ trống:** popup Thêm việc mở với giờ bắt đầu là giờ bấm, làm tròn xuống bậc 5 phút; Kế hoạch theo quy tắc thường (FR-VIEC-70); lưu thì timebox bắt đầu ở giờ đó, dài bằng Kế hoạch.
- **Thả một việc vào một giờ** (từ danh sách, thanh bên, hay kéo block tạm): timebox đã đặt bắt đầu ở giờ thả, dài bằng Kế hoạch; Kế hoạch không đổi.
  - Ngày thả khác ngày dự định thì việc **dời** sang ngày đó (số ngày bị hoãn đếm lại, toast Hoàn tác); các timebox chưa diễn ra khác của việc bị gỡ.
  - Cùng ngày và việc đã có timebox đã đặt thì việc có **thêm một timebox**. Kế hoạch giữ nguyên lúc thả; lần sau người dùng co hay kéo dài một trong các timebox, Kế hoạch thành tổng mọi timebox (FR-VIEC-71), nên có thể tăng vọt.
  - Thả vào giờ đã qua (của hôm nay) thì timebox nằm đúng chỗ thả; việc vẫn chưa xong.
  - Thả vào một ngày đã qua: mục 3.6.
  - Việc đã xong thả vào một giờ của chính ngày nó xong: thêm timebox, việc vẫn xong, thời điểm hoàn thành không đổi. Thả vào một giờ của hôm nay (khi nó xong ở ngày khác) hay ngày tương lai: thành chưa xong theo mục 3.6, kèm timebox đã đặt ở giờ thả.
  - Tạo timebox mà không đổi ngày dự định thì không có toast; Ctrl+Z hoàn tác được. Mọi thao tác đổi ngày dự định hay cho vào Drift, kể cả thả từ thanh bên, có toast Hoàn tác ([`viec.md`](viec.md) mục 3.10).
- Timebox vẫn tạo khi trùng giờ bận (GC-09).
- Mọi cách tạo ở trên, ▶ (mục 3.14) và kéo thân một timebox tạm luôn tạo **timebox đã đặt**.

### 3.12 Timebox đã đặt: block và thao tác

- **Block** gồm tiêu đề, giờ bắt đầu – kết thúc, màu channel (nền đặc). Không có ô xong, không có ▶. Timebox chưa đồng bộ có thêm nút ↻ ở góc trên phải (FR-GC-15); tiêu đề chừa chỗ cho nút.
- Block nhỏ thì ẩn giờ trước, rồi ẩn tiêu đề; hover hiện tiêu đề. ↻ không bị ẩn.
- Timebox của việc đã xong hiện mờ khi `Việc đã hoàn thành` đang bật trong menu `Hiện lịch`, ẩn khi tắt (FR-HN-25).
- **Kéo thân** để đổi giờ, cùng ngày hay sang ngày khác. Sang ngày khác là dời việc sang ngày đó (toast Hoàn tác); các timebox chưa diễn ra khác của việc bị gỡ. Sang một ngày đã qua: mục 3.6.
- Kéo hay co timebox của một việc đã xong trong cùng ngày thì thời điểm hoàn thành không đổi.
- **Chỉ co mép dưới.** Mép trên không kéo được; muốn đổi giờ bắt đầu thì kéo thân. Co hay kéo dài thì Kế hoạch tính lại theo FR-VIEC-71.
- **Bấm** vào block: block thành đang chọn và mở Chi tiết việc. Đóng popup thì block vẫn đang chọn.
- **Bấm ↻** trên block thì chạy một lượt đồng bộ (FR-GC-16): block không thành đang chọn, Chi tiết việc không mở; nhấn ở ↻ rồi rê chuột thì block không di chuyển.
- **Delete** khi một timebox trên lịch đang chọn: gỡ timebox (không chuyển việc vào thùng rác như Delete trên dòng việc), có toast Hoàn tác; việc giữ ngày dự định. Kế hoạch không đổi.
- Kéo đổi giờ cùng ngày không có toast; Ctrl+Z hoàn tác được.
- Lịch Google: timebox đã đặt chưa diễn ra được ghi lên lịch Snow Rise (GC-11, FR-GC-12).

### 3.13 Timebox tạm

Theo [ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md). Timebox tạm là giờ app gợi ý cho việc chưa có giờ. Nó không phải dữ liệu: mỗi lần vẽ, app tính lại.

**Việc nào có timebox tạm:** việc chưa xong có ngày dự định là ngày đó và chưa có timebox đã đặt nào, kể cả lần dự kiến. Việc dở và việc hiện ké không có timebox tạm.

**Cách xếp hàng của một ngày:**

1. Lấy các việc trên theo thứ tự trong danh sách của ngày.
2. Điểm bắt đầu:
   - hôm nay: bây giờ, làm tròn lên bậc 5 phút; chưa tới giờ làm thì đầu giờ làm;
   - ngày tương lai: đầu giờ làm;
   - ngày đã qua: không có hàng tạm.
3. Lần lượt đặt mỗi việc vào chỗ trống sớm nhất từ điểm đang xét, đủ dài bằng Kế hoạch, không chồng lên timebox đã đặt (của mọi việc, kể cả việc đã xong) hay giờ bận Google (GC-09), và kết thúc không muộn hơn hết giờ làm. Khối không bị chia đôi. Điểm đang xét dời tới cuối khối vừa đặt.
4. Một việc không còn chỗ trước hết giờ làm thì không có timebox tạm (ADR-0018); điểm đang xét giữ nguyên và việc sau vẫn được xếp tiếp. Việc sau không lấp khe trống nằm trước điểm đang xét.

- Lịch Google đang ẩn trong `Hiện lịch` vẫn là giờ bận khi xếp hàng.
- Ngày ngoài lịch làm việc cũng có hàng tạm, theo cùng giờ làm của mọi ngày.

**Hiển thị:** giờ tạm **chỉ hiện trên lịch** (kể cả tab Lịch và ô Tháng). Block tạm có nền mờ dạng chấm chấm, viền màu channel, chữ tương phản. Dòng việc và chip Ngày chỉ hiện giờ của timebox đã đặt.

**Không phải dữ liệu:** không ghi lên Google, không phải giờ bận, không có trong file xuất, không có dòng nhật ký.

**Thao tác:**

- đổi thứ tự trong danh sách thì hàng đổi theo;
- **kéo thân** một khối tạm: nó thành timebox đã đặt ở chỗ thả (mục 3.11);
- **co mép dưới** một khối tạm: đổi Kế hoạch (bậc 5 phút, 5 phút–8 giờ); khối vẫn là tạm, các khối sau bị đẩy xuống;
- **bấm**: mở Chi tiết việc; Delete không có tác dụng;
- **▶** trên việc: khối dời về bây giờ và thành đã đặt (mục 3.14);
- một timebox đã đặt bị gỡ, hay một việc xong, thì các khối sau dồn lên; thời gian trôi thì cả hàng của hôm nay trôi theo.

### 3.14 Timebox và timer

- **Bây giờ trên lưới:** khi app đặt đầu mút timebox theo bây giờ, đầu timebox làm tròn **xuống** bậc 5 phút, cuối timebox làm tròn **lên** bậc 5 phút, để timebox luôn bao trọn lúc làm thật và không bao giờ bắt đầu sau bây giờ. Timebox ngắn nhất 5 phút. Ví dụ ▶ lúc 10:03 thì bắt đầu 10:00; xong lúc 10:06 thì kết thúc 10:10; timer quá giờ lúc 10:42 thì timebox dài tới 10:45.
- **▶ trên một việc** (danh sách, Chi tiết việc, phím F):
  - việc có timebox đã đặt đang diễn ra: timebox giữ nguyên;
  - việc có timebox đã đặt chưa bắt đầu ở hôm nay: timebox sớm nhất dời về bắt đầu từ bây giờ, giữ độ dài;
  - việc không có timebox nào đang diễn ra hay chưa bắt đầu (kể cả việc chỉ có timebox tạm): tạo timebox đã đặt từ bây giờ, dài bằng Kế hoạch;
  - việc của ngày khác được xếp vào hôm nay trước (FR-VIEC-72), nên timebox chưa diễn ra ở ngày cũ bị gỡ.
- **Timer chạy quá giờ** (bây giờ vượt cuối timebox đang diễn ra): timebox dài theo bây giờ cho tới khi timer dừng.
- **⏸ không cắt timebox.** Timebox giữ độ dài lúc bấm ⏸.
- **Tự dừng cắt timebox** (khoá màn hình, máy ngủ, thoát app, crash; [`tap-trung.md`](tap-trung.md) mục 3.9): timebox đang diễn ra kết thúc lúc dừng, cuối làm tròn lên; timebox đã đặt chưa bắt đầu giữ nguyên. Khác ⏸: tự dừng nghĩa là người dùng đã rời máy ([ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md), #17).
- **Xong việc**, dù có chạy timer hay không: timebox đang diễn ra của việc kết thúc lúc bấm xong, và các timebox đã đặt chưa bắt đầu của việc bị gỡ.
- **▶ ở một việc khác** khi việc này đang chạy timer: timer của việc này dừng; timebox đang diễn ra của nó kết thúc đúng ở đầu timebox của việc mới (cùng giá trị làm tròn xuống), để hai timebox không chồng nhau; các timebox đã đặt chưa bắt đầu của nó bị gỡ.
- Các cắt, gỡ, dời và kéo dài ở mục này **không đổi Kế hoạch** (ngoại lệ của FR-VIEC-71), không có toast; nhật ký ghi thay đổi timebox với tác nhân hệ thống.

### 3.15 Khối chồng giờ

- Các khối chồng giờ (timebox đã đặt, timebox tạm, sự kiện Google có giờ) **chia cột cạnh nhau**; khối bắt đầu sớm hơn ở bên trái, bắt đầu bằng nhau thì khối dài hơn ở bên trái.
- Không có cảnh báo chồng giờ.

### 3.16 Sự kiện Google

- Chỉ đọc: không kéo, không co, không xoá được trong app.
- Màu theo GC-06. Sự kiện đã từ chối thì ẩn (GC-09).
- Sự kiện cả ngày ở dải trên cùng (Ngày, 5 ngày, Tuần) hay đầu ô (Tháng).
- **Bấm** thì mở popover: tiêu đề, giờ, tên lịch, nơi hoặc link họp, "Mở trong Google Calendar" (mở trình duyệt).
- Sự kiện trên lịch Snow Rise là timebox của app, nên không vẽ thêm lần nữa như sự kiện Google.
- Chưa kết nối thì không có sự kiện Google. Lỗi kết nối: dòng báo đầu lịch, bản sao vẫn hiện (FR-GC-22). Bản sao và giờ bận: [`lich-google.md`](lich-google.md) FR-GC-10, 11.

### 3.17 Kiểu xem Tháng

- Hàng đầu là tên thứ, Thứ Hai tới Chủ Nhật. Bên dưới là các hàng tuần chứa ngày của tháng: 5 hàng, hoặc 6 khi tháng trải trên 6 tuần (ví dụ 11/2026). Tháng chỉ trải trên 4 tuần (ví dụ 02/2027) thì thêm tuần kế tiếp để vẫn đủ 5 hàng.
- Ô của tháng bên cạnh có số ngày nhạt, nội dung hiện như thường.
- **Mỗi ô là một danh sách**, từ trên xuống:
  1. sự kiện Google cả ngày, rồi sự kiện có giờ theo giờ bắt đầu;
  2. việc theo thứ tự trong danh sách của ngày (chung với Hôm nay và Bảng): chưa xong, rồi đã xong (mờ).
- **Mỗi dòng** là `● | giờ | tiêu đề`:
  - ● là màu channel với việc, màu lịch với sự kiện; dot **không bấm được**, ở Tháng không có cách đánh xong;
  - giờ là giờ bắt đầu của timebox đã đặt sớm nhất, không có thì giờ của timebox tạm, không có nữa thì ẩn; sự kiện cả ngày không có giờ.
- Ô hôm nay là danh sách hôm nay, kể cả việc hiện ké, cùng quy tắc xếp ngầm (kéo đổi chỗ một việc hiện ké là xếp nó vào hôm nay, FR-HN-15); mỗi việc một dòng như trên Bảng.
- Ô không đủ chỗ thì hiện `+n`. Bấm `+n` hay số ngày thì sang kiểu xem Ngày, ngày neo là ngày đó.
- Hover một ô thì hiện nút `+` mở popup Thêm việc với ngày đó; ô ngày đã qua không có nút này.
- Bấm một dòng việc thì mở Chi tiết việc; bấm một dòng sự kiện thì mở popover.
- **Kéo:** trong ô thì đổi chỗ (chỉ trong nhóm, như FR-HN-20); sang ô khác thì dời việc (timebox chưa diễn ra bị gỡ, toast Hoàn tác); sang ô ngày đã qua theo mục 3.6.
- Menu `Hiện lịch`: tắt Snow Rise thì ẩn mọi dòng việc; tắt `Việc đã hoàn thành` thì ẩn dòng việc đã xong.

### 3.18 Lần dự kiến

Theo ghi chú 04/12/2026 ở [ADR-0010](../../adr/0010-series-sinh-truoc-14-ngay-khong-bu-khong-ket-thuc.md).

- Lần dự kiến (ngày gốc xa hơn 14 ngày sau hôm nay) hiện **giống hệt** lần đã sinh ở Bảng, Lịch, Tháng: không mờ, tính vào tổng và thanh tiến độ, nằm trong hàng tạm.
- Series có "Vào lúc" thì lần dự kiến vẽ thành block đặc như timebox đã đặt, ở giờ đó.
- **Thao tác lên nó** (mở Chi tiết việc, xong, kéo, sửa trường, ▶) thì app sinh ngay lần đó thành việc thật, rồi áp thao tác (ghi chú ở ADR-0010).
- Vị trí: lần dự kiến đứng cuối nhóm chưa xong của ngày, nhiều lần thì series tạo trước ở trên; lần sinh ra giữ đúng chỗ đó. Block "Vào lúc" của lần dự kiến được hàng tạm né như timebox đã đặt.
- Thao tác bị từ chối (ví dụ kéo vào tab Lưu trữ) không sinh lần. Hoàn tác một thao tác đã làm sinh lần thì chỉ hoàn tác thao tác; lần đã sinh vẫn còn, vì sinh lần là thay đổi của hệ thống ([`viec.md`](viec.md) mục 3.10).
- Không lưu, không có trong file xuất cho tới khi được sinh.

### 3.19 Tab Lịch ở các màn

Tab Lịch ở Hôm nay, Bảng và Lưu trữ vẽ một ngày như kiểu xem Ngày của màn Lịch: trục 00:00–24:00, ngoài giờ làm tô nhạt, vạch bây giờ, lưới 5 phút, timebox đã đặt, timebox tạm, khối chồng, sự kiện Google. Ngày của tab giữ quy tắc cũ: ở Hôm nay theo ngày đang xem (FR-HN-24), ở Bảng là hôm nay, ở Lưu trữ có ngày riêng (FR-DRIFT-10). Ngày đã qua nhận việc thả vào (mục 3.6).

## 4. Checklist nghiệm thu

- [ ] **NT-BL-01** Một ngày là ngày lịch 00:00–24:00; chọn giờ làm một lần ở onboarding, chỉnh lại trong Cài đặt; giờ làm áp cho mọi ngày.
- [ ] **NT-BL-02** Mở Bảng là thấy hôm nay ở cột đầu và các ngày tới; cuộn liên tục về trước hay về sau, về lại hôm nay bằng một lần bấm.
- [ ] **NT-BL-03** Mỗi cột của Bảng cho thấy tiến độ, tổng Kế hoạch / Thực tế và việc của ngày đó; cột hôm nay giống hệt danh sách hôm nay.
- [ ] **NT-BL-04** Kéo việc trong cột, sang cột khác, sang tuần khác và ra thanh bên; đi giữa các cột và đổi chỗ trong cột bằng phím.
- [ ] **NT-BL-05** Ngày đã qua hiện mờ, giữ layout, và nhận việc thả vào để ghi lại việc đã làm.
- [ ] **NT-BL-06** Lọc theo channel bằng một nút cho thấy đang lọc gì, bỏ lọc bằng một lần bấm.
- [ ] **NT-BL-07** Xem lịch theo Ngày, 5 ngày, Tuần hay Tháng, chuyển qua lại mà không mất ngày đang xem.
- [ ] **NT-BL-08** Thấy cả ngày trên trục 00:00–24:00, biết đâu là giờ làm và bây giờ là mấy giờ.
- [ ] **NT-BL-09** Xếp giờ cho việc bằng kéo thả, rồi đổi giờ, đổi độ dài hay gỡ timebox ngay trên lịch.
- [ ] **NT-BL-10** Việc chưa có giờ tự hiện thành hàng giờ gợi ý theo thứ tự danh sách, không lẫn vào lịch Google hay giờ bận.
- [ ] **NT-BL-11** Chạy timer và xong việc thì timebox khớp với lúc làm thật mà không làm đổi Kế hoạch.
- [ ] **NT-BL-12** Thấy sự kiện Google cạnh timebox, đọc được chi tiết sự kiện; khối chồng giờ không che nhau.
- [ ] **NT-BL-13** Xem cả tháng với việc và sự kiện của từng ngày, kéo việc giữa các ngày.
- [ ] **NT-BL-14** Lần lặp ở xa hiện như việc thường và dùng được như việc thường.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Ngày làm việc và giờ làm

**FR-BL-01** Ngày làm việc là ngày lịch từ 00:00 tới 24:00 theo timezone của hồ sơ; không có cài đặt mốc đầu ngày. Mọi quy tắc chạy lúc sang ngày mới (màn tự sang ngày, trôi vào Drift, sinh lần, purge, hạn chót chỉ có ngày thành quá hạn) chạy lúc 00:00 (ADR-0017). Đổi timezone thì "sang ngày mới" theo FR-CD-30: lúc 00:00 theo timezone mới khi ngày lịch vượt ngày đang giữ, nên có 00:00 không sang ngày (#74).
Truy về: NT-BL-01

**FR-BL-02** Lịch làm việc có một giờ làm (bắt đầu – kết thúc) áp cho mọi ngày, kể cả Thứ Bảy và Chủ Nhật, và ngày làm việc cố định Thứ Hai–Thứ Sáu; không có giờ làm riêng từng thứ, không chọn được ngày làm việc (#74, thay "giờ làm cho từng thứ"). Onboarding chọn giờ làm ở màn Chọn giờ làm việc (FR-OB-11 đến 13); Cài đặt › Lịch chỉnh lại bằng cùng thanh trượt (FR-CD-10 đến 12). Giờ làm kết thúc sau giờ bắt đầu ít nhất 15 phút và không quá 24:00. Giờ làm không chặn thao tác nào của người dùng (ADR-0017).
Truy về: NT-BL-01

### Bảng

**FR-BL-03** Màn Bảng là một dải cột ngày cuộn ngang liên tục, tải dần cả về trước lẫn về sau. Mở màn từ thanh điều hướng thì hôm nay là cột đầu. Thoát màn Tập trung thì Bảng hiện lại như lúc rời. Cuộn bằng chuột hay touchpad thì dừng khớp mép trái của một cột. Ngày ngoài lịch làm việc là cột như mọi ngày (ADR-0020). Cột rộng tối thiểu 280; số cột thấy cùng lúc là số cột rộng 280 vừa vùng chính, các cột giãn đều cho kín vùng chính, không có nửa cột thò ra; ví dụ 960 khi hai thanh đã tự thu (FR-WIN-42): 3 cột, 1440 đủ hai thanh: 3, 1920 đủ hai thanh: 5 (ADR-0039, #110).
Truy về: NT-BL-02

**FR-BL-04** Header của Bảng có ‹ › cuộn một ngày và nhãn là ngày của cột đầu: "Hôm qua", "Hôm nay", "Ngày mai", hoặc `dd/MM`. Bấm nhãn thì mở lịch chọn ngày; ngày đó thành cột đầu. Cột đầu không phải hôm nay thì có "Quay lại hôm nay". Header có bộ lọc channel (FR-BL-14) áp cho mọi cột (ADR-0020).
Truy về: NT-BL-02

**FR-BL-05** Sang ngày mới khi Bảng đang mở: cột đầu đang là hôm nay thì Bảng dời để hôm nay mới là cột đầu; đang ở ngày khác thì giữ, nhãn tính lại. Đang kéo dở thì đợi thả xong; popup đang mở giữ nguyên.
Truy về: NT-BL-02

**FR-BL-06** Mỗi cột từ trên xuống: thứ và ngày `dd/MM`; thanh tiến độ theo FR-HN-10 (cột trống thì ẩn); `+ Thêm việc` kèm tổng `Kế hoạch / Thực tế` tính như FR-HN-11 (Thực tế bằng 0 thì chỉ hiện Kế hoạch), bấm thì mở popup Thêm việc với ngày của cột; nhóm chưa xong; nhóm đã xong (mờ, mới xong ở trên, luôn hiện). Cột trống thì ẩn thanh tiến độ, tổng vẫn hiện (FR-HN-18). Dòng việc là dòng chung, rút gọn (FR-VIEC-69); ▶ chỉ hiện khi hover, kể cả ở cột hôm nay (ADR-0020).
Truy về: NT-BL-03

**FR-BL-07** Cột hôm nay là đúng danh sách hôm nay (FR-HN-12), kể cả việc hiện ké, cùng thứ tự và cùng quy tắc xếp ngầm (FR-HN-15, 16). Mỗi việc chỉ có một dòng trên Bảng: việc đang hiện ké ở cột hôm nay không hiện ở cột ngày dự định của nó. Cột khác hôm nay gồm việc có ngày dự định là ngày đó, trừ việc đang hiện ké ở cột hôm nay. Kéo một việc tới hạn từ cột hôm nay sang cột sau thì ngày dự định đổi (toast Hoàn tác), việc rời cột hôm nay và nằm ở cột đích, vì việc tới hạn có ngày dự định sau hôm nay không hiện ké (FR-HN-12, 13) (ADR-0020).
Truy về: NT-BL-03

**FR-BL-08** Kéo trong một cột thì đổi chỗ, chỉ trong nhóm của việc. Kéo sang cột khác là dời có chủ đích: ngày dự định đổi, số ngày bị hoãn đếm lại, timebox chưa diễn ra bị gỡ, có toast Hoàn tác; việc nằm đúng chỗ thả trong nhóm chưa xong, thả vào nhóm đã xong thì nằm cuối nhóm chưa xong. Kéo tới mép trái hay phải thì Bảng tự cuộn (#16).
Truy về: NT-BL-04

**FR-BL-09** Kéo từ Bảng sang tab Lịch thì tạo timebox đã đặt ở giờ thả (FR-BL-24); việc của ngày khác hôm nay được dời sang hôm nay. Sang tab Lưu trữ thì việc vào Drift, có toast Hoàn tác (lần lặp và việc Hoàn thành không nhận, FR-DRIFT-16). Vào card ở tab Mục tiêu thì gắn mục tiêu (FR-MT-31). Thả từ tab Lưu trữ, Mục tiêu hay Tìm kiếm vào một cột thì việc nhận ngày của cột, đúng chỗ thả, có toast Hoàn tác; việc ở Drift rời Drift (#16).
Truy về: NT-BL-04

**FR-BL-10** Phím ở Bảng hoạt động như bảng mục 3.5, ngoài các phím chung của FR-VIEC-67: ↑ ↓ đi trong cột, xuyên hai nhóm; ← → sang cột kề, chọn việc cùng vị trí hoặc việc cuối, cột kề trống thì chọn chính cột đó, từ cột trống thì chọn việc đầu tiên của cột kề, tới mép thì tự cuộn; Alt+↑ ↓ đổi chỗ trong nhóm, trên việc hiện ké ở cột hôm nay thì xếp ngầm; không có Alt+← →; N mở Thêm việc với ngày của cột đang chọn, chưa chọn gì thì hôm nay, cột ngày đã qua thì không có tác dụng; Space ở cột ngày đã qua không có tác dụng; T, D, F như FR-HN-21 (#16).
Truy về: NT-BL-04

### Ngày đã qua

**FR-BL-11** Ở mọi chỗ hiện một ngày (cột Bảng, danh sách Hôm nay, tab Hôm nay, tab Lịch, màn Lịch kể cả ô Tháng), ngày đã qua mờ một bậc: chữ, card, thứ và ngày, thanh tiến độ, block timebox. Layout giữ nguyên: `+ Thêm việc` hiện nhưng bị disable, tổng vẫn hiện. Phím N không có tác dụng; kéo một khoảng giờ hay bấm vào giờ trống không mở popup; ô Tháng không có nút `+`. Việc trong ngày đó vẫn xong (theo FR-VIEC-18), bỏ xong (bằng ô xong), sửa, kéo đổi chỗ và kéo sang ngày khác được; timebox vẫn kéo, co, kéo sang ngày khác và gỡ được (ADR-0019; thay quy tắc ẩn `+ Thêm việc` của #15).
Truy về: NT-BL-05

**FR-BL-12** Ngày đã qua nhận việc thả vào, và việc thả vào thành Hoàn thành ở ngày đó, kể cả việc dở được kéo về đúng cột ngày dự định cũ của nó (#116). Thả một việc vào một giờ: timebox đã đặt nằm đúng chỗ thả, dài bằng Kế hoạch (kéo một timebox sang thì giữ độ dài); thời điểm hoàn thành là cuối timebox, nhưng không muộn hơn 23:59 của ngày đó. Thả vào danh sách: thời điểm hoàn thành là 23:59 của ngày đó. Việc đã xong ở chính ngày đó thì giữ thời điểm hoàn thành (FR-BL-24). Việc nằm trong nhóm đã xong theo thời điểm hoàn thành, cùng thời điểm thì việc thả sau ở trên. Kéo một việc đang chạy timer vào ngày đã qua thì timer dừng và timebox đang diễn ra kết thúc như khi xong việc (FR-BL-32). Không tạo bản ghi thời gian. Việc ở Drift rời Drift; lần lặp cũng nhận. Có toast Hoàn tác; một lần Hoàn tác đưa việc về đúng như trước khi thả. Sửa bên Google không theo FR này (FR-GC-19) (ADR-0019; thay "ngày đã qua không nhận việc thả vào" của #13, #15).
Truy về: NT-BL-05

**FR-BL-13** Kéo một việc đã xong sang một ngày đã qua khác thì việc vẫn Hoàn thành, ở ngày mới, thời điểm hoàn thành tính lại theo FR-BL-12. Kéo sang hôm nay hay một ngày tương lai thì việc thành Đã xếp, chưa xong, ở ngày đó, nằm đúng chỗ thả trong nhóm chưa xong. Có toast Hoàn tác. Chỉ kéo mới đổi được ngày của việc đã xong: chip Ngày vẫn khoá, T và D vẫn không có tác dụng (ADR-0019; thay "việc Hoàn thành không kéo sang ngày khác được" của #15).
Truy về: NT-BL-05

### Bộ lọc channel

**FR-BL-14** Bộ lọc channel ở Hôm nay, Bảng và Lịch, cùng hai bộ lọc của Lưu trữ, là một nút: chưa lọc thì ghi `Bộ lọc` (ở Lưu trữ ghi tên bộ lọc, `Channel` hay `Ưu tiên`); chọn một giá trị thì thành `#Cá nhân ×` (kèm chấm màu với channel); chọn nhiều thì `#Cá nhân +2 ×`, tên là giá trị đứng đầu theo thứ tự. Bấm phần tên thì mở lại danh sách chọn; bấm × thì bỏ lọc. Không có dòng "Đang lọc · Bỏ lọc". Bộ lọc chỉ ẩn, không đổi vị trí, và không áp cho các tab ở thanh bên; không lưu khi rời màn hay thoát app; giữ khi ẩn xuống khay. Mỗi màn có bộ lọc riêng; bộ lọc của Lưu trữ dùng chung giữa màn và tab, nên chỉ mất khi thoát hẳn app (FR-DRIFT-20) (#16; thay "Đang lọc · Bỏ lọc" ở FR-HN-08, FR-DRIFT-19).
Truy về: NT-BL-06

**FR-BL-15** Trên Lịch, bộ lọc ẩn block timebox (đã đặt và tạm) và dòng việc ở Tháng của việc không khớp; sự kiện Google không bị lọc. Hàng tạm vẫn tính trên mọi việc của ngày, nên khối của việc đang hiện không đổi chỗ khi lọc (ADR-0018).
Truy về: NT-BL-06

### Lịch: kiểu xem và trục giờ

**FR-BL-16** Màn Lịch có bốn kiểu xem: Ngày, 5 ngày (Thứ Hai–Thứ Sáu của tuần ISO, không theo lịch làm việc), Tuần (Thứ Hai–Chủ Nhật), Tháng. Kiểu xem là cài đặt của máy, mặc định Tuần, giữ khi thoát app. Đổi kiểu xem thì giữ ngày neo. Mở màn từ thanh điều hướng thì ngày neo là hôm nay; thoát Tập trung thì Lịch hiện lại như lúc rời. Không có phím đổi kiểu xem (#16). Kiểu xem không tự đổi theo bề rộng cửa sổ: ở 960, Tuần vẫn 7 cột; tiêu đề timebox không đủ chỗ thì cắt bằng "…", rê chuột lên block thì thấy đủ tiêu đề (ADR-0039, #110).
Truy về: NT-BL-07

**FR-BL-17** Header của Lịch có ‹ ›, nhãn, "Quay lại …" theo bảng mục 3.8 (khoảng qua hai tháng ghi `28/12–03/01`), bộ lọc channel, nút chọn kiểu xem và menu `Hiện lịch` (FR-HN-25). ‹ › dời ngày neo một ngày, một tuần hay một tháng (kẹp vào ngày cuối tháng); "Quay lại …" đặt ngày neo về hôm nay; bấm nhãn thì mở lịch chọn ngày neo. Phím N mở popup Thêm việc với hôm nay nếu hôm nay nằm trong khoảng đang xem, không thì với ngày đầu tiên của khoảng đang xem; ở Tháng, khoảng đang xem là các ngày của tháng đó, không tính ô của tháng bên cạnh; ngày đó đã qua thì N không có tác dụng. Sang ngày mới khi màn đang mở: ngày neo đang là hôm nay thì đi theo hôm nay mới (#16).
Truy về: NT-BL-07

**FR-BL-18** Kiểu xem Ngày, 5 ngày, Tuần có trục 00:00–24:00; phần ngoài giờ làm của mỗi ngày tô nhạt; cột hôm nay có vạch bây giờ. Mở màn hay đổi kiểu xem: hôm nay trong khoảng đang xem thì cuộn để thấy vạch bây giờ, không thì cuộn tới đầu giờ làm sớm nhất của các ngày đang xem. Kéo thả, kéo khoảng giờ và co đều bắt tới bậc 5 phút gần nhất; timebox ngắn nhất 5 phút. ‹ ›, "Quay lại …" và chọn ngày neo giữ vị trí cuộn (#16, ADR-0017).
Truy về: NT-BL-08

**FR-BL-19** Dải trên cùng của kiểu xem Ngày, 5 ngày, Tuần chỉ có sự kiện Google cả ngày. Offline khi xem ngày ngoài phạm vi bản sao sự kiện thì timebox và việc vẫn hiện, đầu lịch có một dòng báo cần kết nối mạng để hiện sự kiện của những ngày này (GC-08, #16).
Truy về: NT-BL-08, NT-BL-12

**FR-BL-20** Thanh bên của màn Lịch có các tab Hôm nay, Mục tiêu, Lưu trữ, Tìm kiếm, Agent. Tab Hôm nay giống tab Hôm nay của màn Lưu trữ (FR-DRIFT-10): ngày riêng, mặc định hôm nay, ‹ › và ô chọn ngày, không đi theo ngày neo; rời màn Lịch thì về hôm nay (#16; thay "Lịch không có tab Hôm nay" của #15).
Truy về: NT-BL-09

**FR-BL-21** Kéo một timebox (đã đặt, hay khối tạm) ra thanh bên: vào tab Lưu trữ thì việc vào Drift, timebox chưa diễn ra bị gỡ, có toast Hoàn tác, lần lặp và việc Hoàn thành không nhận; vào tab Hôm nay thì việc dời sang ngày của tab nếu khác ngày dự định (timebox chưa diễn ra bị gỡ, toast Hoàn tác), ngày đó đã qua thì theo FR-BL-12, việc đã xong thì theo FR-BL-13, cùng ngày thì chỉ đổi vị trí trong danh sách và timebox giữ; vào card ở tab Mục tiêu thì gắn mục tiêu, timebox giữ. Kéo một timebox từ tab Lịch ở Bảng vào một cột thì như vào tab Hôm nay của ngày đó (#16).
Truy về: NT-BL-09

**FR-BL-22** Tab Lịch ở Hôm nay, Bảng và Lưu trữ vẽ một ngày như kiểu xem Ngày (FR-BL-18, 23–33); ngày của tab giữ quy tắc của FR-HN-24 và FR-DRIFT-10; ở Bảng là hôm nay (#16).
Truy về: NT-BL-08, NT-BL-09

### Timebox đã đặt

**FR-BL-23** Timebox chưa diễn ra luôn nằm trong ngày dự định của việc; một timebox thuộc ngày của giờ bắt đầu, và timebox qua 00:00 vẽ tiếp phần sau 00:00 ở đầu cột ngày hôm sau. Mọi thao tác đặt một timebox vào ngày khác ngày dự định đều dời việc sang ngày đó (số ngày bị hoãn đếm lại, toast Hoàn tác) và gỡ các timebox chưa diễn ra khác của việc (#16).
Truy về: NT-BL-09

**FR-BL-24** Thả một việc vào một giờ thì tạo timebox đã đặt bắt đầu ở giờ thả, dài bằng Kế hoạch; Kế hoạch không đổi. Việc đã có timebox ở cùng ngày thì có thêm một timebox. Thả vào giờ đã qua của hôm nay thì timebox nằm đúng chỗ thả, việc vẫn chưa xong. Việc đã xong thả vào một giờ của chính ngày nó xong thì thêm timebox, việc vẫn xong, thời điểm hoàn thành không đổi; thả vào giờ của ngày khác thì theo FR-BL-12, 13, kèm timebox ở giờ thả. Tạo timebox mà không đổi ngày dự định thì không có toast; mọi thao tác đổi ngày dự định hay cho vào Drift có toast Hoàn tác. Timebox vẫn tạo khi trùng giờ bận (#16, GC-09).
Truy về: NT-BL-09

**FR-BL-25** Kéo một khoảng giờ trống thì mở popup Thêm việc với ngày và giờ đó, Kế hoạch bằng độ dài khoảng kéo (FR-VIEC-03). Bấm vào giờ trống thì mở popup với giờ bắt đầu là giờ bấm, làm tròn xuống bậc 5 phút, Kế hoạch theo FR-VIEC-70; lưu thì timebox dài bằng Kế hoạch. Ở ngày đã qua, hai thao tác này không mở popup (FR-BL-11) (#16).
Truy về: NT-BL-09

**FR-BL-26** Block timebox đã đặt có nền đặc màu channel, tiêu đề và giờ bắt đầu – kết thúc; không có ô xong, không có ▶. Block nhỏ thì ẩn giờ trước rồi ẩn tiêu đề; hover hiện tiêu đề. Timebox chưa đồng bộ có nút ↻ ở góc trên phải, không bị ẩn khi block nhỏ (FR-GC-15). Timebox của việc đã xong hiện mờ khi `Việc đã hoàn thành` bật, ẩn khi tắt (#16, FR-HN-25).
Truy về: NT-BL-09

**FR-BL-27** Kéo thân một timebox đã đặt thì đổi giờ, cùng ngày hay sang ngày khác (FR-BL-23), giữ độ dài; kéo cùng ngày không có toast, Ctrl+Z hoàn tác được. Chỉ co được mép dưới; Kế hoạch tính lại theo FR-VIEC-71; ở kiểu xem Ngày và tab Lịch, mép dưới dừng ở 24:00. Kéo hay co timebox của một việc đã xong trong cùng ngày thì thời điểm hoàn thành không đổi. Bấm vào timebox thì nó thành đang chọn và mở Chi tiết việc; nó vẫn đang chọn sau khi đóng popup. Bấm ↻ trên block thì theo FR-GC-16: không chọn block, không mở Chi tiết việc, không bắt đầu kéo. Delete khi một timebox đang chọn thì gỡ timebox (không chuyển việc vào thùng rác), có toast Hoàn tác; việc giữ ngày dự định, Kế hoạch không đổi (#16).
Truy về: NT-BL-09

### Timebox tạm

**FR-BL-28** Việc chưa xong có ngày dự định là một ngày, chưa có timebox đã đặt, không phải việc dở hay việc hiện ké, có timebox tạm theo hàng của ngày đó. Hàng xếp theo thứ tự danh sách; mỗi khối dài bằng Kế hoạch, đặt vào chỗ trống sớm nhất từ điểm đang xét, không chồng lên timebox đã đặt hay giờ bận Google (kể cả lịch đang ẩn), không qua hết giờ làm, không bị chia đôi. Điểm bắt đầu của hôm nay là bây giờ làm tròn lên bậc 5 phút, hoặc đầu giờ làm nếu chưa tới; của ngày tương lai là đầu giờ làm; ngày đã qua không có hàng. Một việc không vừa trước hết giờ làm thì không có timebox tạm; điểm đang xét giữ nguyên, việc sau vẫn được xếp, nhưng không lấp khe nằm trước điểm đang xét. Ngày ngoài lịch làm việc cũng có hàng, theo cùng giờ làm của mọi ngày (ADR-0018, #74).
Truy về: NT-BL-10

**FR-BL-29** Timebox tạm không được lưu, không ghi lên Google, không phải giờ bận, không có trong file xuất và nhật ký. Giờ tạm chỉ hiện trên lịch (màn Lịch, tab Lịch, ô Tháng), dạng block nền mờ chấm chấm, viền màu channel, chữ tương phản; dòng việc và chip Ngày chỉ hiện giờ của timebox đã đặt (ADR-0018).
Truy về: NT-BL-10

**FR-BL-30** Đổi thứ tự danh sách, gỡ một timebox đã đặt, xong một việc, đổi Kế hoạch hay thời gian trôi thì hàng tạm tính lại. Kéo thân một khối tạm thì nó thành timebox đã đặt ở chỗ thả. Co mép dưới một khối tạm thì đổi Kế hoạch của việc (bậc 5 phút, 5 phút–8 giờ), khối vẫn là tạm, các khối sau bị đẩy xuống. Bấm khối tạm thì mở Chi tiết việc; Delete không có tác dụng (ADR-0018).
Truy về: NT-BL-10

### Timebox và timer

**FR-BL-31** ▶ (hay F, hay Bắt đầu) trên một việc: có timebox đã đặt đang diễn ra thì giữ nguyên; có timebox đã đặt chưa bắt đầu ở hôm nay thì timebox sớm nhất dời về bắt đầu từ bây giờ, giữ độ dài; không có cả hai thì tạo timebox đã đặt từ bây giờ, dài bằng Kế hoạch. Đầu timebox đặt theo bây giờ làm tròn xuống bậc 5 phút. Việc của ngày khác được xếp vào hôm nay trước (FR-VIEC-72) (ADR-0018).
Truy về: NT-BL-11

**FR-BL-32** Timer chạy quá cuối timebox đang diễn ra thì timebox dài theo bây giờ. ⏸ không cắt timebox. Timer tự dừng (FR-TT-18, 19) thì timebox đang diễn ra kết thúc lúc dừng, timebox chưa bắt đầu giữ nguyên (ADR-0022). Xong việc, dù có chạy timer hay không, thì timebox đang diễn ra của việc kết thúc lúc bấm xong và các timebox đã đặt chưa bắt đầu của việc bị gỡ. ▶ ở một việc khác khi việc đang chạy timer thì timer của việc dừng, timebox đang diễn ra của nó kết thúc đúng ở đầu timebox của việc mới, và các timebox đã đặt chưa bắt đầu của nó bị gỡ. Đầu timebox đặt theo bây giờ làm tròn xuống, cuối timebox làm tròn lên bậc 5 phút; timebox ngắn nhất 5 phút. Các thay đổi ở FR-BL-31 và FR-BL-32 không đổi Kế hoạch, không có toast, nhật ký ghi với tác nhân hệ thống (ADR-0018; ngoại lệ của FR-VIEC-71).
Truy về: NT-BL-11

### Khối chồng và sự kiện Google

**FR-BL-33** Các khối chồng giờ (timebox đã đặt, timebox tạm, sự kiện Google có giờ) chia cột cạnh nhau: bắt đầu sớm hơn ở bên trái, bắt đầu bằng nhau thì dài hơn ở bên trái. Không có cảnh báo chồng giờ (#16, GC-09).
Truy về: NT-BL-12

**FR-BL-34** Sự kiện Google chỉ đọc: không kéo, co hay xoá được. Sự kiện đã từ chối thì ẩn. Bấm một sự kiện thì mở popover gồm tiêu đề, giờ, tên lịch, nơi hoặc link họp và "Mở trong Google Calendar". Sự kiện trên lịch Snow Rise không vẽ như sự kiện Google, vì đó là timebox của app (#16, GC-09, GC-10).
Truy về: NT-BL-12

### Kiểu xem Tháng

**FR-BL-35** Kiểu xem Tháng có hàng tên thứ (Thứ Hai tới Chủ Nhật) và các hàng tuần chứa ngày của tháng: 5 hàng, 6 khi tháng trải trên 6 tuần; tháng chỉ trải trên 4 tuần thì thêm tuần kế tiếp cho đủ 5. Ô của tháng bên cạnh có số ngày nhạt, nội dung hiện như thường (#16).
Truy về: NT-BL-13

**FR-BL-36** Mỗi ô Tháng là danh sách: sự kiện Google cả ngày, sự kiện có giờ theo giờ bắt đầu, rồi việc theo thứ tự danh sách của ngày (chưa xong, rồi đã xong mờ). Mỗi dòng là `● | giờ | tiêu đề`: ● màu channel hay màu lịch, không bấm được; giờ là giờ bắt đầu của timebox đã đặt sớm nhất, không có thì của timebox tạm, không có nữa thì ẩn. Ô hôm nay là danh sách hôm nay, kể cả việc hiện ké, mỗi việc một dòng; kéo đổi chỗ một việc hiện ké trong ô là xếp ngầm nó vào hôm nay (FR-HN-15). Không có cách đánh xong ở Tháng. Ô không đủ chỗ thì hiện `+n`; bấm `+n` hay số ngày thì sang kiểu xem Ngày với ngày đó. Hover ô thì có nút `+` mở Thêm việc với ngày đó (không có ở ngày đã qua). Bấm dòng việc mở Chi tiết việc, bấm dòng sự kiện mở popover. Tắt Snow Rise trong `Hiện lịch` thì ẩn dòng việc; tắt `Việc đã hoàn thành` thì ẩn dòng việc đã xong (#16).
Truy về: NT-BL-13

**FR-BL-37** Kéo dòng việc trong ô Tháng thì đổi chỗ trong nhóm; sang ô khác thì dời việc (timebox chưa diễn ra bị gỡ, toast Hoàn tác); sang ô ngày đã qua theo FR-BL-12, 13. Thả việc từ thanh bên vào ô thì việc nhận ngày đó, không có timebox, có toast Hoàn tác (#16).
Truy về: NT-BL-13

### Lần dự kiến

**FR-BL-38** Lần dự kiến hiện giống hệt lần đã sinh ở Bảng, Lịch và Tháng: không mờ, tính vào tổng và thanh tiến độ, có timebox tạm; series có "Vào lúc" thì vẽ thành block đặc ở giờ đó. Thao tác lên nó (mở Chi tiết việc, xong, kéo, sửa trường, ▶) thì app sinh ngay lần đó thành việc thật rồi áp thao tác (ghi chú ở ADR-0010); thao tác bị từ chối thì không sinh; Hoàn tác chỉ hoàn tác thao tác, lần đã sinh vẫn còn. Lần dự kiến không lưu, không có trong file xuất cho tới khi được sinh. Lần dự kiến đứng cuối nhóm chưa xong của ngày (series tạo trước ở trên); block "Vào lúc" của nó được hàng tạm né như timebox đã đặt (#16; FR-VIEC-33 trỏ về đây).
Truy về: NT-BL-14

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-BL-01 | FR-BL-01, 02 |
| NT-BL-02 | FR-BL-03, 04, 05 |
| NT-BL-03 | FR-BL-06, 07 |
| NT-BL-04 | FR-BL-08, 09, 10 |
| NT-BL-05 | FR-BL-11, 12, 13 |
| NT-BL-06 | FR-BL-14, 15 |
| NT-BL-07 | FR-BL-16, 17 |
| NT-BL-08 | FR-BL-18, 19, 22 |
| NT-BL-09 | FR-BL-20, 21, 22, 23, 24, 25, 26, 27 |
| NT-BL-10 | FR-BL-28, 29, 30 |
| NT-BL-11 | FR-BL-31, 32 |
| NT-BL-12 | FR-BL-19, 33, 34 |
| NT-BL-13 | FR-BL-35, 36, 37 |
| NT-BL-14 | FR-BL-38 |

## 7. Điểm suy ra khi viết

Duyệt 04/12/2026 (#51): giữ mọi điểm như đề xuất, kể cả điểm 12; điểm 54 đổi khi duyệt; điểm 64 giữ như cũ. Mỗi điểm ghi câu đề xuất và FR chứa nó.

### Từ mục 9 của comment kết quả #16

1. **Ô Tháng:** sự kiện Google ở trên (cả ngày trước, rồi theo giờ), việc ở dưới theo thứ tự danh sách (FR-BL-36).
2. **Việc đã xong kéo sang ngày tương lai** cũng thành chưa xong, như kéo sang hôm nay (FR-BL-13).
3. **Thả vào danh sách của ngày đã qua** thì thời điểm hoàn thành là 23:59 (FR-BL-12).
4. **Không có phím đổi kiểu xem** ở 1.0. Phím N ở Lịch: đề xuất ban đầu là "mở Thêm việc với ngày neo"; sửa khi review vì ngày neo không thấy trên màn ở 5 ngày, Tuần, Tháng. Nay N dùng hôm nay nếu hôm nay đang hiện, không thì ngày đầu tiên của khoảng đang xem (FR-BL-16, 17).

### Phát sinh khi viết file này

Ngày đã qua:

5. **Phím N, kéo khoảng giờ, bấm giờ trống và nút `+` của ô Tháng** đều không có tác dụng ở ngày đã qua, như `+ Thêm việc` bị disable. Space ở cột ngày đã qua không có tác dụng, như ở Hôm nay (#46 điểm 3) (FR-BL-10, 11, 25).
6. **Việc thả vào ngày đã qua** vào nhóm đã xong theo thời điểm hoàn thành; không tạo bản ghi thời gian (FR-BL-12).
7. **Chỉ kéo mới đổi ngày việc đã xong:** chip Ngày vẫn khoá, T và D vẫn không có tác dụng (FR-BL-13). FR-VIEC-19 sửa theo.
8. **Việc đã xong thả vào một giờ của chính ngày nó xong** thì thêm timebox và vẫn xong (FR-BL-24). Không thì một việc xong hôm nay, kéo vào giờ hôm nay để ghi lại lúc làm, sẽ thành chưa xong.

Bảng:

9. **Cuộn dừng khớp mép trái một cột**, để nhãn header luôn đúng cột đầu (FR-BL-03).
10. **Sang ngày mới khi Bảng mở:** cột đầu là hôm nay thì dời theo; khác thì giữ (FR-BL-05). Lịch làm giống vậy với ngày neo (FR-BL-17).
11. **← → khi cột kề trống** thì chọn chính cột đó, để N thêm được việc vào ngày trống bằng phím (FR-BL-10).
12. **Cột hôm nay xếp ngầm như danh sách hôm nay** (đổi một điểm đã duyệt ở #46; duyệt lại ở #51), kể cả sửa Kế hoạch hay Thực tế trên cột hôm nay của Bảng (FR-BL-07). Điểm 7 của #46 nói sửa từ Bảng không xếp ngầm, vì lúc đó việc dở còn nằm ở cột ngày cũ; nay việc dở chỉ còn ở cột hôm nay. FR-HN-15 sửa theo.

Bộ lọc:

13. **Tên trên nút** là channel đứng đầu theo thứ tự channel; bấm phần tên thì mở lại danh sách chọn (FR-BL-14). Lưu trữ có hai nút riêng (Channel, Ưu tiên), mỗi nút một ×.
14. **Mỗi màn một bộ lọc riêng**; Lưu trữ vẫn dùng chung giữa màn và tab, và chỉ mất khi thoát hẳn app (FR-BL-14).
15. **Sự kiện Google không bị lọc**, vì không có channel (FR-BL-15).

Lịch:

16. **Kiểu xem mặc định là Tuần** (FR-BL-16). Người dùng làm cả tuần và lập kế hoạch theo tuần.
17. **‹ › dời ngày neo** theo bước của kiểu xem, sang tháng ngắn hơn thì kẹp ngày cuối tháng; nhãn khoảng qua hai tháng ghi `28/12–03/01` (FR-BL-17).
18. **Cuộn lúc mở màn:** hôm nay trong khoảng đang xem thì tới vạch bây giờ, không thì tới đầu giờ làm sớm nhất (FR-BL-18).
19. **Timebox ngắn nhất 5 phút** (FR-BL-18).
20. **Tab Hôm nay ở Lịch có ngày riêng**, không theo ngày neo (FR-BL-20). #16 nói "đúng tab của màn Lưu trữ, có ngày riêng".
21. **Kéo block ra tab Hôm nay cùng ngày** thì chỉ đổi vị trí, timebox giữ; khác ngày thì dời (FR-BL-21).
22. **Bấm giờ trống:** giờ bắt đầu làm tròn xuống bậc 5 phút, Kế hoạch theo quy tắc thường (FR-BL-25).
23. **Bấm block thì block thành đang chọn**, để Delete có chỗ áp (FR-BL-27).
24. **Lịch Google đang ẩn vẫn là giờ bận** khi xếp hàng tạm (FR-BL-28), vì ẩn chỉ ảnh hưởng chỗ xem (FR-HN-25).
25. **Hàng tạm:** khối không chia đôi; việc không vừa trước hết giờ làm thì không có timebox tạm nhưng việc sau vẫn được xếp tiếp (đúng câu chữ ADR-0018); việc sau không lấp khe nằm trước điểm đang xét (FR-BL-28). Sửa khi review: bản đầu viết "việc không vừa thì nó và mọi việc sau nó không có", chặt hơn ADR.
26. **Delete trên khối tạm** không có tác dụng (FR-BL-30). Khối tạm không phải dữ liệu nên không có gì để gỡ.
27. **▶ trên việc có timebox chưa bắt đầu** dời timebox sớm nhất ở hôm nay; việc không có timebox đang diễn ra hay chưa bắt đầu thì timebox mới dài bằng Kế hoạch (FR-BL-31).
28. (gộp vào điểm 42)
29. **Bắt đầu bằng nhau thì khối dài hơn ở bên trái** (FR-BL-33).
30. **Sự kiện trên lịch Snow Rise** không vẽ lại như sự kiện Google (FR-BL-34).
31. **Tháng chỉ trải trên 4 tuần** (02/2027) thì thêm tuần kế tiếp cho đủ 5 hàng (FR-BL-35).
32. **Ô hôm nay của Tháng** là danh sách hôm nay, kể cả việc hiện ké, như cột hôm nay của Bảng (FR-BL-36).
33. **Menu `Hiện lịch` ở Tháng:** tắt Snow Rise thì ẩn dòng việc, tắt `Việc đã hoàn thành` thì ẩn dòng việc đã xong (FR-BL-36).
34. (bỏ khi review) Bản đầu viết "mở Chi tiết việc của lần dự kiến chỉ để xem thì không sinh lần", trái ghi chú ở ADR-0010 ("thao tác lên một lần dự kiến (mở, kéo, xong) thì app sinh ngay"). Nay theo ADR: mở là sinh (FR-BL-38).
35. **Giờ làm:** kết thúc sau bắt đầu ít nhất 15 phút (#74), không quá 24:00; không chặn thao tác của người dùng (FR-BL-02). Màn Chọn giờ làm việc của onboarding chọn sẵn 08:00–18:00 (#22, FR-OB-11).
36. **Timebox qua 00:00** thuộc ngày của giờ bắt đầu, phần sau 00:00 vẽ tiếp ở cột hôm sau (mục 3.11, FR-BL-23). Ví dụ: chạy timer lúc 23:55 cho việc có Kế hoạch 30 phút thì timebox là 23:55–00:25.
37. **Hai nút lọc của Lưu trữ** ghi `Channel` và `Ưu tiên` khi chưa lọc, thay cho `Bộ lọc`, để phân biệt hai nút (FR-BL-14, FR-DRIFT-19).
38. **"+ Mục tiêu" ở cột mục tiêu vẫn ẩn khi xem ngày đã qua** (FR-MT-11). ADR-0019 chỉ đổi `+ Thêm việc` từ ẩn sang disable; nút ở cuối cột mục tiêu nên ẩn đi không làm lệch layout.

Chốt khi đối chiếu với `tests/bang-va-lich.md`:

39. (bỏ ở #79) Bản đầu ghi "giờ riêng của một thứ thắng giờ làm chung". #74 bỏ giờ làm riêng từng thứ: một giờ làm cho mọi ngày (FR-BL-02, 28).
40. **Từ một cột trống, ← →** chọn việc đầu tiên của cột kề (FR-BL-10).
41. **‹ ›, "Quay lại …" và chọn ngày neo giữ vị trí cuộn** của trục giờ; kéo thả bắt tới bậc 5 phút **gần nhất** (FR-BL-18).
42. **Đầu mút timebox đặt theo bây giờ** (▶, timer quá giờ, xong việc, ▶ việc khác): đầu làm tròn xuống, cuối làm tròn lên bậc 5 phút; ngắn nhất 5 phút (FR-BL-31, 32). Ngoại lệ: ▶ ở một việc khác thì timebox cũ kết thúc đúng ở đầu timebox mới, để hai timebox không chồng nhau. Gộp điểm 28. Sửa khi review: bản đầu làm tròn "gần nhất", nên ▶ lúc 10:03 cho timebox bắt đầu 10:05, sau lúc bắt đầu làm thật.
43. **Kéo hay co timebox của việc đã xong trong cùng ngày** thì thời điểm hoàn thành không đổi (mục 3.12).
44. **Việc đã xong thả vào một giờ của ngày khác** thì theo FR-BL-12, 13, kèm timebox ở giờ thả (FR-BL-24).
45. **Toast:** tạo timebox không đổi ngày dự định thì không có toast; mọi thao tác đổi ngày dự định hay cho vào Drift, kể cả thả từ thanh bên và vào ô Tháng, có toast Hoàn tác (mục 3.11).
46. **Khối tạm kéo ra thanh bên** theo quy tắc của block (mục 3.10).
47. **Lần dự kiến:** đứng cuối nhóm chưa xong, series tạo trước ở trên; block "Vào lúc" của nó được hàng tạm né; thao tác bị từ chối không sinh lần; Hoàn tác không xoá lần đã sinh (FR-BL-38).
48. **Cột trống** của Bảng ẩn thanh tiến độ, tổng vẫn hiện như màn Hôm nay (FR-BL-06, FR-HN-18). Sửa khi review: bản đầu ẩn cả tổng, mâu thuẫn "ngày đã qua tổng vẫn hiện" (FR-BL-11).
49. **Nhiều việc thả vào ngày đã qua cùng lúc 23:59:** việc thả sau ở trên (mục 3.6).

Chốt khi review (#51):

50. **Thời điểm hoàn thành khi thả vào giờ của ngày đã qua** không muộn hơn 23:59 của ngày đó. Ví dụ thả việc 2 giờ vào 23:30 ngày 04/12 thì timebox 23:30–01:30, hoàn thành 04/12 23:59 (FR-BL-12).
51. **Kéo một timebox sang ngày đã qua giữ độ dài** của nó; thả một việc thì dài bằng Kế hoạch (FR-BL-12, 27).
52. **Xong việc không cần đang chạy timer:** xong lúc nào thì timebox đang diễn ra kết thúc lúc đó và timebox chưa bắt đầu bị gỡ (FR-BL-32), đúng câu chữ ADR-0018.
53. **Kéo một timebox vào tab Hôm nay đang xem ngày đã qua** theo FR-BL-12; việc đã xong theo FR-BL-13 (FR-BL-21).
54. **Kéo một việc tới hạn từ cột hôm nay sang cột sau** thì việc rời cột hôm nay và nằm ở cột đích. Đổi khi duyệt (#51): bản đề xuất giữ dòng việc ở cột hôm nay vì việc tới hạn luôn hiện ké ([ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)), nên người dùng thấy như không có gì xảy ra. Nay việc tới hạn có ngày dự định sau hôm nay không hiện ké, ở mọi chỗ và bất kể dời bằng cách nào; việc tới hạn ở Drift vẫn hiện ké (FR-HN-12, 13, FR-BL-07; ghi chú ở ADR-0015).
55. **Block timebox của ngày đã qua cũng mờ một bậc** (FR-BL-11). ADR-0019 chỉ liệt kê chữ, card, thứ và ngày, thanh tiến độ.
56. **Delete khi một timebox đang chọn** gỡ timebox, không chuyển việc vào thùng rác (FR-BL-27); `viec.md` mục 3.14 ghi ngoại lệ này.
57. **▶ trên Bảng chỉ hiện khi hover**, kể cả ở cột hôm nay; "▶ luôn hiện ở việc chưa xong đầu tiên" chỉ có ở màn Hôm nay (FR-BL-06, FR-VIEC-72).
58. **Ô hôm nay của Tháng xếp ngầm** như danh sách hôm nay (FR-BL-36, FR-HN-15).
59. **Kéo việc đang chạy timer vào ngày đã qua** thì timer dừng và timebox kết thúc như khi xong việc (FR-BL-12).
60. **Co mép dưới ở kiểu xem Ngày và tab Lịch** dừng ở 24:00 (FR-BL-27).
61. **Bộ lọc của màn không áp cho các tab ở thanh bên** (FR-BL-14).
62. **Kéo một timebox từ tab Lịch ở Bảng vào một cột** như kéo nó vào tab Hôm nay của ngày đó (FR-BL-21).
63. **Kế hoạch có thể tăng vọt** khi việc có nhiều timebox: thả thêm timebox không đổi Kế hoạch, nhưng lần co hay kéo dài sau đó tính Kế hoạch bằng tổng mọi timebox (FR-VIEC-71). Đây là hệ quả, không phải quy tắc mới.

Quyết khi duyệt:

64. **Ô xong ở ngày đã qua** theo FR-VIEC-18: việc Hoàn thành ở ngày bấm xong (hôm nay), không phải ngày đang xem. Vì vậy không có cách đánh dấu một lần bỏ lỡ là xong vào đúng ngày của nó, trừ khi kéo nó sang ngày khác rồi kéo về. Duyệt (#51): giữ như cũ, FR-VIEC-18 không đổi. Muốn ghi việc vào đúng ngày đã qua thì kéo thả (FR-BL-12).

**Sửa theo #17 (#58):** timer tự dừng thì timebox đang diễn ra bị cắt, khác ⏸ (ADR-0022; mục 3.14, FR-BL-32).

**Sửa theo #19 (#65):** block timebox chưa đồng bộ có nút ↻, không bị ẩn khi block nhỏ; bấm ↻ không chọn block, không mở Chi tiết việc, không kéo (mục 3.12, FR-BL-26, 27; FR-GC-15, 16). Ngày đã qua nhận thả để log chỉ áp cho thao tác trong app, không áp cho sửa bên Google (mục 3.6, FR-GC-19). Chỗ trỏ "#19" thay bằng [`lich-google.md`](lich-google.md).
