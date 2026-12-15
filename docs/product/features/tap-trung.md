# Nhóm Chế độ tập trung

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#58); sửa theo #20 (#68); sửa FR-TT-01, 25, 26, 29, 30 theo #74 (#79); sửa FR-TT-18 theo #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); sửa theo kết quả prototype #115, #116 và #123

Flow, checklist nghiệm thu và FR của màn Tập trung, timer, bản ghi thời gian, popup Thời gian thực tế và nội dung của widget nổi. Nguồn là comment kết quả grilling ở #17, [ADR-0021](../../adr/0021-subtask-co-ke-hoach-va-timer.md) (subtask có Kế hoạch và timer, thay một phần [ADR-0012](../../adr/0012-subtask-la-thuc-the-rieng-mot-cap.md)) và [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md) (tự dừng, bản ghi không qua 00:00). Timebox đi theo timer theo [`bang-va-lich.md`](bang-va-lich.md) mục 3.14 và [ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md). Mô hình dữ liệu và ràng buộc chung nằm ở [`SRS.md`](../SRS.md); mâu thuẫn thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Chế độ tập trung, Bản ghi thời gian, Thời gian thực tế, Tự dừng, Widget nổi, Nghỉ, Subtask. Test case: [`tests/tap-trung.md`](../tests/tap-trung.md).

Cả nhóm là **Bắt buộc**. Không có phần Nên có.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Màn Tập trung: vào, ra, hàng việc, subtask, ghi chú, lịch của hôm nay ở mép phải, phím | Dòng việc và nút ▶ / ⏸ trên dòng: [`viec.md`](viec.md) mục 3.15, FR-VIEC-69, 72. ▶ luôn hiện ở danh sách hôm nay: [`hom-nay.md`](hom-nay.md) mục 3.8 |
| Timer: một timer, ▶ và ⏸, đổi dòng đang chạy, chuông khi chạm Kế hoạch | Timer dừng khi việc xong, dời, vào Drift, vào thùng rác: [`viec.md`](viec.md) mục 3.4, FR-VIEC-21 |
| Bản ghi thời gian: ngưỡng 5 phút, qua 00:00, gộp, tự dừng | Timebox khi ▶, ⏸, xong việc, chạy quá giờ: [`bang-va-lich.md`](bang-va-lich.md) mục 3.14, FR-BL-31, 32 |
| Dropdown Thực tế và popup Thời gian thực tế | Subtask trong Chi tiết việc (Kế hoạch, Thực tế, ▶): [`viec.md`](viec.md) mục 3.5, FR-VIEC-22, 76 |
| Nghỉ (thời lượng chọn ở Cài đặt › Tập trung) | Tổng Thực tế của ngày: [`hom-nay.md`](hom-nay.md) FR-HN-11. Thực tế của mục tiêu theo ngày: [`muc-tieu.md`](muc-tieu.md) mục 3.8 |
| Nội dung và nút của widget nổi | Cài đặt › Tập trung (vào màn khi bấm ▶, thời lượng nghỉ, hiện việc đang bấm giờ khi rời Snow Rise, tiếng chuông; thay mục Widget): [`cai-dat.md`](cai-dat.md) FR-CD-16 đến 18. Hành vi cửa sổ của widget (vị trí, kéo, luôn trên, nền, nhiều màn hình): [`windows.md`](windows.md) mục 3.8, FR-WIN-35 đến 41, WIN-08. Phím tắt toàn cục bấm giờ: FR-WIN-32 |

## 2. Bố cục

```
┌──┬────────────────────────────────────────────────────────────┬─┐
│≡ │ [⇤]                                                        │ │
│  │                                                            │ │
│Th│  ○ Viết báo cáo tuần    0:42:10 ▾   1g ▾   [⏸]   [Nghỉ]    │m│
│an│  ──────────────────────────────────────────────────────    │é│
│h │  ☐ Gom số liệu            0:20 ▾    30p ▾   ▶ (hover)      │p│
│  │  ☐ Viết phần kết luận     --:-- ▾  --:-- ▾                 │ │
│tr│  + Thêm bước                                               │p│
│ái│                                                            │h│
│  │  Ghi chú (sửa tại chỗ)                                     │ả│
│  │                                                            │i│
└──┴────────────────────────────────────────────────────────────┴─┘
 thu gọn                                       rê chuột hay H: lịch của hôm nay

Hết việc chưa xong:   Xong hết việc hôm nay
                      Phần còn lại của ngày là của bạn

Widget nổi:           ┌──────────────────────────┐
                      │ Viết báo cáo tuần        │
                      │ 0:42:10 / 1:00     [⏸]   │
                      └──────────────────────────┘
Hover ⏸:              [✓ Xong] [Nghỉ <n> phút] [⚙] [👁]   n: thời lượng nghỉ
```

## 3. Flow

### 3.1 Vào màn Tập trung

Màn Tập trung nằm trong cửa sổ app, không chuyển sang toàn màn hình (#17, thay "che cả taskbar" của PRD).

**Vào bằng ▶ (chạy timer):**

1. Người dùng bấm ▶ hay phím F trên một dòng việc, ▶ trên một subtask (màn Tập trung hay Chi tiết việc), hoặc Bắt đầu trong Chi tiết việc.
2. Timer chạy cho dòng đó (mục 3.6). Việc hiện ké hay việc của ngày khác được xếp vào hôm nay trước (FR-VIEC-72). Timebox theo FR-BL-31, cả khi bấm ▶ trên subtask (điểm 37, đã quyết ở #58).
3. Popup đang mở đóng lại; màn Tập trung mở với việc đó, con trỏ ở dòng đang chạy.

Cài đặt › Tập trung › "Vào màn Tập trung khi bấm ▶" đang tắt thì chỉ có bước 1, 2: popup đang mở vẫn mở, người dùng ở lại màn đang xem; widget hiện khi rời cửa sổ app như thường ([`cai-dat.md`](cai-dat.md) FR-CD-17, #74).

**Vào từ thanh trái hay Ctrl+4 (không chạy timer):**

- có timer chạy: màn hiện việc đang chạy;
- không có: màn hiện việc chưa xong đầu tiên của danh sách hôm nay mà không ở Drift, kể cả việc hiện ké; timer chưa chạy, ▶ sẵn ở hàng việc (điểm 9);
- danh sách hôm nay không còn việc như vậy, kể cả khi trống: màn chỉ có hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn" (#25), không có lịch mép phải (điểm 45).

**Vào bằng widget:** bấm vào widget thì cửa sổ app lên trước, ở màn Tập trung với việc đang chạy (mục 3.13).

Bộ lọc channel của Hôm nay, Bảng không áp cho màn này.

### 3.2 Khung màn và ra khỏi màn

- **Thanh trái thu gọn** thành dải icon khi vào màn. Nút mở rộng ở hàng trên cùng của dải thanh trái mở rộng hay thu gọn nó; header không có nút thứ hai cho việc này (người dùng chốt ở #114). Trạng thái này chỉ cho màn Tập trung: rời màn thì thanh trái về trạng thái đã lưu trong cài đặt của máy, và việc mở rộng ở đây không đổi cài đặt đó (điểm 10).
- **Không có thanh bên phải, không có nút thoát.** Header không có nút nào ở bên phải.
- **Esc** về màn trước, hiện lại đúng như lúc rời: ngày đang xem, bộ lọc, vị trí cuộn (FR-HN-04, FR-BL-03). Popup đã đóng lúc vào màn không mở lại (điểm 11). Đang gõ trong một ô nhập thì Esc rời ô nhập trước; đang có popup hay dropdown thì Esc đóng nó trước (điểm 12).
- **Ctrl+1 / 2 / 3 / 5** hay các mục của thanh trái sang màn khác như thường.
- Rời màn bằng cách nào thì **timer vẫn chạy**.

### 3.3 Hàng việc

```
○ | Tiêu đề | Thực tế ▾ | Kế hoạch ▾ | ▶ / ⏸ | Nghỉ
```

- Không có channel, ưu tiên, mục tiêu, hạn chót.
- **Ô xong:** xong việc (mục 3.5).
- **Tiêu đề** sửa tại chỗ, như trong Chi tiết việc (FR-VIEC-14; điểm 13).
- **Thực tế:** tổng Thực tế của việc (mọi bản ghi, kể cả bản ghi gắn subtask). Đang chạy thì nhảy giây, dạng `0:42:10`; không chạy thì hiện theo phút, làm tròn xuống (điểm 39); chưa có bản ghi thì `--:--`. Bấm thì mở dropdown Thực tế (mục 3.10).
- **Kế hoạch:** dropdown 5p–8g như mọi chỗ. Đổi Kế hoạch ở đây có cùng hệ quả như ở chỗ khác: hàng timebox tạm xếp lại (ADR-0018); timebox đã đặt của chính việc theo FR-VIEC-71; timebox đã đặt của việc khác không bị đẩy.
- **Việc đang hiện ké** (việc dở): đổi Kế hoạch hay Thực tế ở đây xếp ngầm việc vào hôm nay, như ở danh sách hôm nay (FR-HN-15; điểm 38).
- **▶ / ⏸:** chạy hay dừng timer ở mức việc (mục 3.6). Dòng đang chạy có ⏸, thời gian là chữ trung tính, không đổ nền màu (#123).
- **Nghỉ:** bắt đầu nghỉ (mục 3.12). Chỉ bấm được khi timer đang chạy (điểm 14).
- Thời gian ở hàng việc và subtask là số nhỏ, không phải đồng hồ cỡ lớn.

### 3.4 Subtask và ghi chú

Theo ADR-0021. Dưới hàng việc là danh sách subtask:

```
☐ | Tiêu đề | Thực tế ▾ | Kế hoạch ▾ | ▶ (khi hover)
```

- **Kế hoạch** tuỳ chọn, mặc định `--:--`; dropdown 5p–8g kèm "Bỏ". Kế hoạch của subtask **không cộng** vào Kế hoạch của việc.
- **Thực tế** là tổng bản ghi gắn subtask đó; `--:--` khi chưa có; subtask đang chạy thì nhảy giây như hàng việc (điểm 41). Bấm thì mở dropdown Thực tế của subtask (mục 3.10).
- **▶** hiện khi hover, luôn hiện ở subtask con trỏ đang chọn (điểm 40), và ở subtask đang chạy thì thành ⏸, thời gian chữ trung tính, không đổ nền màu (#123). ▶ subtask là chạy timer của việc, bản ghi gắn subtask (mục 3.6).
- **Kéo** để đổi chỗ. **"+ Thêm bước"** nhập tại chỗ; Enter tạo subtask và mở dòng nhập kế tiếp. Sửa tiêu đề tại chỗ, xoá bằng nút xoá khi hover, như Chi tiết việc (FR-VIEC-22; điểm 13).
- Subtask đã xong mờ, giữ chỗ trong danh sách.
- **Ghi chú** của việc nằm dưới subtask, sửa tại chỗ, lưu sau khi ngừng gõ 1 giây (FR-VIEC-14, 15).

### 3.5 Xong và dòng kế tiếp

- **Xong một subtask** (ô xong, Ctrl+Enter, Xong trên widget): subtask đang chạy thì timer dừng và lưu bản ghi. Con trỏ sang subtask chưa xong kế tiếp phía dưới; không còn thì về hàng việc, không quay lên subtask phía trên (điểm 42). Timer không tự chạy.
- **Xong việc:** timer của việc (nếu đang chạy) dừng và lưu bản ghi; timebox theo FR-BL-32. Không có toast, Ctrl+Z hoàn tác được, như FR-VIEC-53 (điểm 36, đã quyết ở #58). Màn sang việc chưa xong kế tiếp của danh sách hôm nay, theo quy tắc chọn ở mục 3.1: việc chưa xong đầu tiên đứng sau việc vừa xong; không có thì việc chưa xong đầu tiên của danh sách; không còn việc nào thì hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn" (điểm 15). Timer không tự chạy.
- Ctrl+Z lần xong việc thì việc chưa xong lại; màn vẫn ở việc đang hiện, không quay lại (điểm 16).
- Xong việc hay subtask không tự xong cái kia (glossary **Subtask**).
- Lần chạy kết thúc bằng xong việc hay xong subtask được lưu dù ngắn hơn 5 phút (mục 3.8).

### 3.6 Timer

- **Mỗi lúc một timer.** Timer chạy cho một việc, có thể gắn một subtask của việc đó.
- **▶** trên một dòng khi không có timer: timer chạy cho dòng đó.
- **▶ trên một dòng khác** khi timer đang chạy: lần chạy cũ dừng và lưu bản ghi, lần chạy mới bắt đầu; không hỏi, không toast.
  - Đổi giữa việc và subtask của nó, hay giữa hai subtask của cùng việc: timebox không đổi, vì vẫn là cùng một việc (ADR-0021).
  - Sang một việc khác: timebox theo FR-BL-32.
- **⏸** dừng và lưu bản ghi, **không cắt timebox** (FR-BL-32). Không có trạng thái tạm dừng: ▶ lại là lần chạy mới, bản ghi mới.
- **Hiển thị:** mọi chỗ hiện tổng Thực tế của việc, gồm cả phần đang chạy. Ở dòng việc của mọi danh sách, việc đang chạy có ⏸ kèm tổng Thực tế, chữ trung tính, không đổ nền màu (FR-VIEC-72, #123). Block trên Lịch không đổi cách vẽ. Tổng `Kế hoạch / Thực tế` của ngày (FR-HN-11) và của mục tiêu cũng tính phần đang chạy (điểm 17).
- **Xoá subtask đang chạy:** timer dừng và lưu bản ghi; bản ghi thành bản ghi ở mức việc như mọi bản ghi của subtask bị xoá (điểm 18).
- Timer cũng dừng khi việc xong, dời sang ngày khác, vào Drift, vào thùng rác hay bị bỏ lần này (FR-VIEC-21), và khi tự dừng (mục 3.9).

### 3.7 Chuông khi chạm Kế hoạch

- Khi timer đang chạy và tổng Thực tế của việc chạm Kế hoạch của việc: một tiếng chuông (kiểu chuông chùa), một lần.
- Không toast, không hộp thoại. Đồng hồ vẫn đếm lên, timer không dừng.
- Bấm ▶ khi Thực tế đã vượt Kế hoạch thì không kêu.
- Subtask chạm Kế hoạch của chính nó thì không kêu. Đang chạy một subtask mà tổng Thực tế của việc chạm Kế hoạch của việc thì kêu (điểm 19).
- Đổi Kế hoạch lên cao hơn Thực tế trong lúc chạy thì lần chạm mới lại kêu (điểm 19).
- Chuông theo âm lượng của Windows; tắt "Tiếng chuông" trong Cài đặt › Tập trung thì không phát (mục 3.14).

### 3.8 Bản ghi thời gian

Theo ADR-0022.

- **Lần chạy** từ ▶ tới lúc dừng (⏸, đổi dòng, xong, tự dừng, việc rời hôm nay) tạo một bản ghi nguồn timer, gắn việc và subtask đang chạy.
- **Ngưỡng 5 phút:** lần chạy dưới 5 phút không thành bản ghi, trừ khi kết thúc bằng xong việc hay xong subtask. Ngưỡng áp cho từng lần chạy, kể cả khi đổi giữa việc và subtask của nó: chạy việc 3 phút rồi bấm ▶ ở subtask thì 3 phút đó không được lưu (điểm 4 của #17).
- **Qua 00:00:** lần chạy qua 00:00 lưu thành hai bản ghi của cùng việc và cùng subtask, mỗi ngày một bản (ví dụ 23:30–00:00 và 00:00–00:30). Ngưỡng 5 phút xét trên cả lần chạy, trước khi tách: hai mảnh ngắn hơn 5 phút vẫn được lưu (điểm 20). Không tạo việc mới. Timebox qua 00:00 vẫn là một khối (FR-BL-23).
- **Ngày làm việc** của bản ghi lưu lúc tạo, không tính lại khi đổi timezone (SRS mục 2.3).
- **Gộp:** hai bản ghi của cùng việc và cùng subtask (hay cùng ở mức việc) chồng giờ thì gộp làm một. Khác subtask mà chồng giờ thì bản ghi vừa thao tác giữ nguyên, bản ghi kia bị cắt phần chồng; bị cắt hết thì bản ghi đó bị xoá (điểm 21, đã quyết ở #58).
- **Nhật ký:** thêm, sửa, xoá bản ghi ghi vào nhật ký hoạt động của việc. Bản ghi tạo từ timer ghi với tác nhân người dùng; bản ghi kết thúc do tự dừng ghi với tác nhân hệ thống (điểm 8 của #17). Chi tiết việc không có mục Bản ghi riêng.

### 3.9 Tự dừng

Timer dừng mà không cần bấm khi:

- khoá màn hình, kể cả Windows tự khoá;
- máy ngủ hoặc ngủ đông;
- thoát app (Thoát ở menu khay), tắt máy, khởi động lại, đăng xuất;
- nhập dữ liệu hay khôi phục từ bản sao lưu: timer dừng và lưu bản ghi như khi thoát app, trước khi app sao lưu dữ liệu đang có ([`du-lieu.md`](du-lieu.md) FR-DL-17);
- app bị tắt đột ngột hay crash: app ghi mốc "còn chạy" mỗi phút; lần mở sau, lần chạy kết thúc ở mốc cuối.

Khi tự dừng:

1. Bản ghi kết thúc đúng lúc dừng (hay ở mốc cuối, nếu crash). Ngưỡng 5 phút vẫn áp.
2. Timebox đang diễn ra của việc **bị cắt** ở đó: cuối làm tròn lên bậc 5 phút, không ngắn hơn 5 phút. Timebox đã đặt chưa bắt đầu giữ nguyên. Kế hoạch không đổi (ngoại lệ của FR-VIEC-71, như FR-BL-32).
3. Widget ẩn.
4. Mở khoá hay máy thức dậy thì timer **không** tự chạy lại; không có toast hay câu hỏi.

⏸ khác tự dừng: ⏸ là nghỉ ngắn rồi quay lại nên không cắt timebox; tự dừng nghĩa là người dùng đã rời máy.

Đóng cửa sổ xuống khay không phải thoát app: timer vẫn chạy, widget hiện (mục 3.13).

Đang nghỉ mà tự dừng thì nghỉ kết thúc luôn, không kêu chuông (điểm 5 của #17).

### 3.10 Dropdown Thực tế

Có ở Thực tế của việc (dòng việc, Chi tiết việc, hàng việc ở màn Tập trung) và Thực tế của subtask (Chi tiết việc, màn Tập trung). Việc ở Drift không có ô Thực tế, subtask của nó cũng không (#13).

```
5p · 10p · 15p · … · 8g        (mức ≤ Thực tế hiện tại thì mờ)
──────────────
08/12 09:00–09:45   45p        (3 bản ghi gần nhất)
07/12 14:00–14:30   30p
07/12 10:10–10:40   30p
──────────────
Sửa bản ghi…
```

- **Các mức 5p–8g** như dropdown Kế hoạch. Mức nhỏ hơn hoặc bằng Thực tế hiện tại bị mờ, không chọn được.
- **Chọn một mức là đặt thành mức đó:** app thêm một bản ghi nhập tay bằng phần chênh (mức đã chọn trừ Thực tế hiện tại), gắn subtask nếu là dropdown của subtask.
  - Bản ghi kết thúc lúc bây giờ; việc ở ngày đã qua thì kết thúc 23:59 của ngày dự định. Việc ở ngày tương lai thì bản ghi ở hôm nay.
  - Chồng bản ghi khác của việc thì bản ghi mới lùi về trước, kết thúc ở đầu bản ghi chồng, cho tới khi không chồng; không lùi qua 00:00 của ngày đó (điểm 22, đã quyết ở #58). Lùi tới 00:00 mà vẫn không đủ chỗ thì chọn mức đó không có tác dụng: không thêm bản ghi, Thực tế giữ nguyên (điểm 22).
  - Timer của việc đang chạy thì lần chạy dừng và lưu trước, phần chênh tính sau đó (điểm 23).
- **Không còn Clear** và không còn quy tắc "thay mọi bản ghi nhập tay" (#17 thay FR-VIEC-26 cũ). Muốn giảm Thực tế thì sửa hay xoá bản ghi trong popup.
- **3 bản ghi gần nhất** của việc (hay của subtask): ngày, giờ bắt đầu–kết thúc, thời lượng. Bấm một bản ghi thì mở popup Thời gian thực tế, lịch bên phải ở ngày của bản ghi đó (điểm 24). Chưa có bản ghi thì phần này ẩn.
- **Sửa bản ghi…** mở popup Thời gian thực tế (mục 3.11).

### 3.11 Popup Thời gian thực tế

```
Viết báo cáo tuần                                                    [×]
┌────────────────────────────────────────────┬──────────────────────┐
│ Ở mức việc                         1:15    │ ‹ Th 3, 08/12 ›      │
│  08/12  09:00  09:45  45p   [ngày] [🗑]    │ 09:00 ▇▇ (việc này)   │
│  07/12  14:00  14:30  30p   [ngày] [🗑]    │ 10:00 ░░ (việc khác)  │
│  + Thêm khoảng thời gian                   │ …                    │
│ Gom số liệu                        0:20    │                      │
│  08/12  10:00  10:20  20p   [ngày] [🗑]    │                      │
│  + Thêm khoảng thời gian                   │                      │
└────────────────────────────────────────────┴──────────────────────┘
```

- **Header:** tên việc. Mở từ dropdown của subtask thì vẫn là popup của việc, cuộn tới nhóm của subtask đó.
- **Bên trái:** bản ghi nhóm theo subtask, cộng một nhóm riêng cho bản ghi ở mức việc. Mỗi nhóm có tổng. Nhóm không có bản ghi vẫn hiện tên và nút thêm. Trong nhóm, bản ghi mới ở trên (điểm 25).
  - Mỗi dòng: ngày, bắt đầu, kết thúc, thời lượng, nút đổi ngày, nút xoá.
  - Sửa bắt đầu hay kết thúc thì thời lượng tính lại; sửa thời lượng thì kết thúc đổi theo.
  - Đổi ngày giữ giờ bắt đầu và kết thúc, chỉ đổi ngày (điểm 2 của #17).
  - Xoá không hỏi, có toast Hoàn tác.
  - "+ Thêm khoảng thời gian" ở mỗi nhóm tạo một bản ghi nhập tay 30 phút kết thúc lúc bây giờ (việc ở ngày đã qua: kết thúc 23:59 của ngày dự định), gắn subtask của nhóm, rồi người dùng sửa tại dòng (điểm 1 của #17).
- **Bên phải:** lịch một ngày có ‹ ›, trục 00:00–24:00 (điểm 43). Mở popup thì lịch ở ngày của bản ghi gần nhất; chưa có bản ghi thì hôm nay (điểm 24).
  - Bản ghi của việc này: kéo thân để đổi giờ, co hai mép, có icon xoá. Kéo chỉ trong ngày đang xem (điểm 2 của #17).
  - Bản ghi của việc khác vẽ mờ, không sửa được ở đây.
  - Không vẽ timebox (#17), không vẽ sự kiện Google (điểm 43).
- **Giới hạn của một bản ghi:** nằm trọn trong một ngày (không qua 00:00), không kết thúc sau bây giờ, ngắn nhất 1 phút; không chọn được ngày tương lai (điểm 26). Ngưỡng 5 phút chỉ áp cho lần chạy timer, không áp cho bản ghi nhập hay sửa tay.
- Bản ghi đang chạy (lần chạy chưa dừng) không hiện trong popup (điểm 27).
- Mọi thay đổi lưu ngay, gộp theo mục 3.8, ghi nhật ký, và hoàn tác được bằng Ctrl+Z.
- Đóng bằng × hay Esc.

### 3.12 Nghỉ

Có ở nút "Nghỉ" của màn Tập trung và "Nghỉ <n> phút" khi hover ⏸ của widget, với n là thời lượng nghỉ chọn ở Cài đặt › Tập trung: 5, 10, 15, 20 hay 30 phút, mặc định 5 (#74, thay "5 phút" cố định).

1. Timer dừng và lưu bản ghi như ⏸ (ngưỡng 5 phút vẫn áp). App nhớ dòng vừa chạy.
2. Đếm ngược n phút. Widget: tiêu đề thành "Nghỉ <n> phút", số đếm ngược thay cho `Thực tế / Kế hoạch`. Màn Tập trung: nút Nghỉ thành số đếm ngược kèm "Tiếp tục công việc"; hàng việc và subtask vẫn hiện (điểm 28).
3. "Tiếp tục công việc" (hover widget, hay nút ở màn Tập trung): nghỉ kết thúc, timer chạy lại dòng trước khi nghỉ, như ▶.
4. Hết n phút: chuông kêu; về dòng cũ ở trạng thái dừng, ▶ sẵn; không tự chạy. Người dùng đang ở trong app thì vẫn kêu, màn Tập trung về dòng cũ ở trạng thái dừng (điểm 6 của #17).

- Thời gian nghỉ không thành bản ghi. Đổi thời lượng nghỉ khi đang nghỉ thì lần nghỉ đang chạy giữ thời lượng cũ; thời lượng mới áp từ lần nghỉ sau (FR-CD-18).
- Bấm ▶ trên bất kỳ dòng nào trong lúc nghỉ: nghỉ kết thúc, không kêu chuông, timer chạy dòng đó (điểm 29).
- Đang nghỉ mà tự dừng thì nghỉ kết thúc, không kêu (mục 3.9).

### 3.13 Widget nổi

Nội dung và nút. Hành vi cửa sổ (vị trí, kéo, luôn trên, nền, nhiều màn hình, focus): [`windows.md`](windows.md) mục 3.8, FR-WIN-35 đến 41. Cửa sổ Thêm việc nhanh lấy focus cũng là cửa sổ app mất focus (FR-WIN-35).

- **Hiện** khi có timer chạy và cửa sổ app mất focus: sang app khác, thu nhỏ, đóng xuống khay; từ bất kỳ màn nào. Đang nghỉ cũng hiện như khi timer chạy (điểm 30).
- Đã hiện thì **ở lại** sau ⏸ hay Xong, ở trạng thái dừng với ▶.
- **Ẩn** khi:
  - cửa sổ app có focus lại;
  - timer tự dừng;
  - bấm 👁: ẩn tới lần timer chạy kế tiếp.
- Tắt "Hiện việc đang bấm giờ khi rời Snow Rise" thì widget không hiện (điểm 31).
- **Nội dung:**
  - tiêu đề là việc **hoặc** subtask đang chạy (không cả hai);
  - dưới là `0:00:00 / --:--`: Thực tế / Kế hoạch của dòng đó, nhảy giây; Kế hoạch chưa có thì `--:--`;
  - cuối là ⏸ khi đang chạy, ▶ khi đã dừng.
- **Hover ⏸** (hay ▶): ✓ Xong | Nghỉ <n> phút | ⚙ | 👁.
  - ✓ Xong: xong dòng đang hiện (việc hay subtask) theo mục 3.5; widget sang dòng kế tiếp, ở trạng thái dừng với ▶. Hết việc thì widget hiện một dòng "Xong hết việc hôm nay" (điểm 32).
  - Nghỉ <n> phút: mục 3.12. Chỉ có khi timer đang chạy.
  - ⚙: mở cửa sổ app ở Cài đặt › Tập trung (FR-CD-03).
  - 👁: ẩn widget.
- **Bấm vào widget** (ngoài các nút): cửa sổ app lên trước, ở màn Tập trung với việc của widget.
- Không có nút chuyển việc, không có Parallel.
- Widget đi theo việc đang chạy. Màn Tập trung đang hiện việc khác (mục 3.15) thì widget vẫn theo việc đang chạy.

### 3.14 Cài đặt › Tập trung

Thay mục Widget (#74). Bốn dòng theo thứ tự, cả bốn là cài đặt của máy; chi tiết ở [`cai-dat.md`](cai-dat.md) mục 3.7.

| Cài đặt | Mặc định | Tác dụng |
|---|---|---|
| Vào màn Tập trung khi bấm ▶ | Bật | Tắt thì ▶, F hay Bắt đầu chỉ chạy timer (mục 3.1) |
| Thời lượng nghỉ | 5 phút | 5, 10, 15, 20 hay 30 phút (mục 3.12) |
| Hiện việc đang bấm giờ khi rời Snow Rise | Bật | Tắt thì widget không tự hiện khi rời cửa sổ app |
| Tiếng chuông | Bật | Tắt thì không có chuông khi chạm Kế hoạch và khi hết giờ nghỉ |

### 3.15 Lịch của hôm nay ở mép phải

- Rê chuột vào mép phải của màn thì lịch của hôm nay trượt ra; rời chuột khỏi lịch thì ẩn. Phím H bật hay tắt lịch; mở bằng H thì ẩn khi bấm H lần nữa hay Esc (điểm 33).
- Lịch luôn là **hôm nay**: không có tiêu đề ngày, không có ‹ ›, không đổi ngày.
- Vẽ như tab Lịch kiểu xem Ngày (FR-BL-22): timebox đã đặt, timebox tạm, sự kiện Google; bấm sự kiện Google mở popover (điểm 3 của #17). Không kéo, co hay thả gì trên lịch này (điểm 34). Không có nút ↻ trên block chưa đồng bộ, không có dòng báo lỗi kết nối ([`lich-google.md`](lich-google.md) FR-GC-15, 22; #65).
- **Bấm một block** (timebox đã đặt hay tạm):
  - màn đổi sang việc đó;
  - timer đang chạy cho việc khác thì **vẫn chạy**; không có chip báo; widget vẫn theo việc cũ;
  - không có timer thì chỉ đổi việc.
- **Bấm ▶ trên việc đang hiện:** lần chạy cũ dừng và lưu bản ghi, việc mới chạy (mục 3.6).
- Việc không có block trên lịch hôm nay (việc dở, việc hiện ké, việc ngoài giờ làm không có timebox) không chọn được ở đây. Chủ ý: lập kế hoạch rồi mới tracking.
- Việc đang chạy timer có ⏸ ở hàng việc khi màn quay lại nó (chữ trung tính, #123); trên lịch, block không đổi.

### 3.16 Phím ở màn Tập trung

Phím chung ở [`viec.md`](viec.md) mục 3.14. Ở màn Tập trung:

| Phím | Tác dụng |
|---|---|
| ↑ ↓ | Chọn dòng: hàng việc và các subtask |
| Space | ▶ / ⏸ dòng đang chọn |
| Ctrl+Enter | Xong / bỏ xong dòng đang chọn |
| S | Thêm bước: mở dòng nhập ở cuối danh sách subtask |
| H | Bật / tắt lịch của hôm nay ở mép phải |
| N | Mở popup Thêm việc, ngày là hôm nay |
| Esc | Về màn trước (mục 3.2) |

Phím một chữ không có tác dụng khi con trỏ ở ô nhập (FR-VIEC-67).

Space và Esc ở màn này thay tác dụng của chúng trong bảng phím chung. Ctrl+Z, Ctrl+F, Ctrl+1–5 và ? chạy như bảng chung; T, D, F, Enter, 1–4, Ctrl+D, Delete, Alt+↑ ↓ không có tác dụng ở màn Tập trung (điểm 44).

## 4. Checklist nghiệm thu

- [ ] **NT-TT-01** Bấm ▶ trên một việc hay một subtask là bắt đầu làm và thấy ngay màn chỉ có việc đó, vẫn trong cửa sổ app.
- [ ] **NT-TT-02** Vào Tập trung từ thanh điều hướng thì thấy việc đang làm hoặc việc nên làm kế tiếp; hết việc thì thấy đã xong mọi việc.
- [ ] **NT-TT-03** Rời màn Tập trung là về đúng chỗ cũ, timer vẫn chạy.
- [ ] **NT-TT-04** Ở màn Tập trung sửa được Kế hoạch, Thực tế, subtask và ghi chú của việc mà không mở popup.
- [ ] **NT-TT-05** Chuyển sang một việc đã lên lịch hôm nay ngay trong màn Tập trung mà không làm dừng việc đang chạy.
- [ ] **NT-TT-06** Xong một việc hay subtask thì màn đưa sẵn dòng kế tiếp, không tự chạy timer.
- [ ] **NT-TT-07** Dừng và chạy lại timer bất cứ lúc nào; chỉ một timer chạy; thấy ngay việc nào đang chạy và đã làm bao lâu.
- [ ] **NT-TT-08** Biết lúc đã dùng hết thời gian dự kiến mà không bị cắt ngang.
- [ ] **NT-TT-09** Đo được thời gian của từng subtask mà Kế hoạch của việc không đổi.
- [ ] **NT-TT-10** Quên dừng timer rồi rời máy thì số Thực tế không phình ra; mỗi ngày chỉ tính giờ làm trong ngày đó; lần chạy vô tình không để lại bản ghi.
- [ ] **NT-TT-11** Sửa Thực tế nhanh bằng một mức, hoặc sửa từng bản ghi khi cần chính xác.
- [ ] **NT-TT-12** Theo dõi và điều khiển việc đang làm từ widget khi đang ở app khác.
- [ ] **NT-TT-13** Nghỉ một lúc (độ dài tự chọn) có đếm ngược và tiếng báo hết giờ, rồi quay lại việc bằng một lần bấm.
- [ ] **NT-TT-14** Làm các thao tác chính ở màn Tập trung bằng phím.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Vào và ra

**FR-TT-01** Bấm ▶ hay phím F trên một dòng việc, ▶ trên một subtask (màn Tập trung hay Chi tiết việc), hay Bắt đầu trong Chi tiết việc thì timer chạy cho dòng đó (FR-TT-10), popup đang mở đóng lại, và màn Tập trung mở với việc đó, con trỏ ở dòng đang chạy. Việc hiện ké hay việc của ngày khác được xếp vào hôm nay trước (FR-VIEC-72). Màn nằm trong cửa sổ app, không chuyển sang toàn màn hình. Cài đặt › Tập trung › "Vào màn Tập trung khi bấm ▶" đang tắt thì chỉ timer chạy: popup đang mở vẫn mở, người dùng ở lại màn đang xem (FR-CD-17) (#17, #74).
Truy về: NT-TT-01

**FR-TT-02** Vào màn Tập trung từ thanh điều hướng trái hay Ctrl+4 thì timer không chạy. Có timer đang chạy thì màn hiện việc đang chạy. Không có thì màn hiện việc chưa xong đầu tiên của danh sách hôm nay mà không ở Drift, kể cả việc hiện ké, với ▶ sẵn. Không còn việc như vậy (kể cả danh sách trống) thì màn chỉ có hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn" (#25). Bộ lọc channel của màn khác không áp cho màn này (#17).
Truy về: NT-TT-02

**FR-TT-03** Vào màn Tập trung thì thanh điều hướng trái thu gọn thành dải icon; nút mở rộng ở hàng trên cùng của dải thanh trái mở rộng hay thu gọn nó, header không có nút thứ hai cho việc này (người dùng chốt ở #114). Trạng thái này không ghi vào cài đặt của máy: rời màn thì thanh trái về trạng thái đã lưu (FR-HN-01). Màn không có thanh bên phải, không có nút thoát, header không có nút nào ở bên phải (#17).
Truy về: NT-TT-01

**FR-TT-04** Esc ở màn Tập trung về màn trước đó, hiện lại đúng như lúc rời (ngày đang xem, bộ lọc, vị trí cuộn; FR-HN-04, FR-BL-03); popup đã đóng lúc vào màn không mở lại. Con trỏ đang ở ô nhập thì Esc rời ô nhập trước; có popup hay dropdown thì Esc đóng nó trước. Ctrl+1/2/3/5 và thanh trái sang màn khác như thường. Rời màn bằng cách nào timer cũng chạy tiếp (#17).
Truy về: NT-TT-03

### Hàng việc, subtask, ghi chú

**FR-TT-05** Hàng việc ở màn Tập trung có theo thứ tự: ô xong, tiêu đề (sửa tại chỗ), Thực tế (dropdown), Kế hoạch (dropdown 5p–8g), ▶ / ⏸, Nghỉ. Không có channel, ưu tiên, mục tiêu, hạn chót. Thực tế là tổng mọi bản ghi của việc: đang chạy thì nhảy giây dạng `0:42:10`; không chạy thì theo phút, làm tròn xuống; chưa có bản ghi thì `--:--`. Dòng đang chạy có ⏸, thời gian chữ trung tính, không đổ nền màu (#123). Thời gian là số nhỏ (#17).
Truy về: NT-TT-04, NT-TT-07

**FR-TT-06** Đổi Kế hoạch ở màn Tập trung có cùng hệ quả như ở chỗ khác: hàng timebox tạm xếp lại (ADR-0018), timebox đã đặt của chính việc theo FR-VIEC-71, timebox đã đặt của việc khác không bị đẩy. Việc đang hiện ké thì đổi Kế hoạch hay Thực tế ở đây xếp ngầm nó vào hôm nay (FR-HN-15) (#17).
Truy về: NT-TT-04

**FR-TT-07** Dưới hàng việc là danh sách subtask, mỗi dòng: ô xong, tiêu đề, Thực tế (dropdown), Kế hoạch (dropdown 5p–8g kèm "Bỏ", mặc định `--:--`), ▶ khi hover và ở subtask con trỏ đang chọn. Subtask đang chạy luôn hiện ⏸, thời gian chữ trung tính (#123), Thực tế nhảy giây. Kéo để đổi chỗ; "+ Thêm bước" nhập tại chỗ, Enter tạo subtask và mở dòng nhập kế tiếp; sửa tiêu đề tại chỗ và xoá như Chi tiết việc (FR-VIEC-22). Subtask đã xong mờ, giữ chỗ (#17, ADR-0021).
Truy về: NT-TT-04, NT-TT-09

**FR-TT-08** Ghi chú của việc nằm dưới subtask, sửa tại chỗ, lưu sau khi ngừng gõ 1 giây, cùng quy tắc với FR-VIEC-14, 15 (#17).
Truy về: NT-TT-04

### Xong

**FR-TT-09** Xong một subtask (ô xong, Ctrl+Enter, Xong trên widget) thì timer đang chạy cho subtask đó dừng và lưu bản ghi; con trỏ sang subtask chưa xong kế tiếp phía dưới, không còn thì về hàng việc. Xong việc thì timer của việc dừng và lưu bản ghi, không có toast, Ctrl+Z hoàn tác được (FR-VIEC-53, 54; điểm 36), và màn sang việc chưa xong đầu tiên đứng sau nó trong danh sách hôm nay (bỏ qua việc ở Drift); không có thì việc chưa xong đầu tiên của danh sách; không còn việc nào thì hai dòng "Xong hết việc hôm nay" / "Phần còn lại của ngày là của bạn". Hoàn tác lần xong thì màn không quay lại. Không lần nào timer tự chạy (#17).
Truy về: NT-TT-06

### Timer

**FR-TT-10** Mỗi lúc chỉ một timer chạy, cho một việc và có thể gắn một subtask của việc đó. ▶ trên một dòng khi không có timer thì timer chạy cho dòng đó; timebox theo FR-BL-31, kể cả khi dòng là subtask. ▶ trên một dòng khác khi timer đang chạy thì lần chạy cũ dừng và lưu bản ghi, lần chạy mới bắt đầu, không hỏi, không toast. Đổi giữa việc và subtask của nó, hay giữa hai subtask của cùng việc, thì timebox không đổi; sang việc khác thì timebox theo FR-BL-32 (ADR-0021).
Truy về: NT-TT-07, NT-TT-09

**FR-TT-11** ⏸ dừng timer và lưu bản ghi, không cắt timebox (FR-BL-32). Không có trạng thái tạm dừng: ▶ lại là một lần chạy mới, bản ghi mới. Xoá subtask đang chạy thì timer dừng và lưu bản ghi trước (#17).
Truy về: NT-TT-07

**FR-TT-12** Thực tế của việc ở mọi chỗ là tổng mọi bản ghi của việc, gắn subtask hay không, cộng phần đang chạy; Thực tế của subtask là tổng bản ghi gắn nó, cộng phần đang chạy nếu nó đang chạy. Tổng Thực tế của ngày (FR-HN-11) và của mục tiêu cũng cộng phần đang chạy. Ở dòng việc, việc đang chạy có ⏸ kèm tổng Thực tế, chữ trung tính, không đổ nền màu (FR-VIEC-72, #123); block trên Lịch không đổi cách vẽ (#17, ADR-0021).
Truy về: NT-TT-07, NT-TT-09

**FR-TT-13** Timer đang chạy mà tổng Thực tế của việc chạm Kế hoạch của việc thì phát một tiếng chuông, một lần; không toast, đồng hồ vẫn đếm lên, timer không dừng. Bấm ▶ khi Thực tế đã vượt Kế hoạch thì không kêu. Subtask chạm Kế hoạch của nó thì không kêu. Đổi Kế hoạch lên trên Thực tế trong lúc chạy thì lần chạm mới lại kêu. Chuông theo âm lượng của Windows; tắt "Tiếng chuông" thì không phát (#17).
Truy về: NT-TT-08

### Bản ghi thời gian

**FR-TT-14** Mỗi lần chạy timer, từ ▶ tới lúc dừng, tạo một bản ghi nguồn timer gắn việc và subtask đang chạy. Lần chạy dưới 5 phút không tạo bản ghi, trừ khi kết thúc bằng xong việc hay xong subtask. Ngưỡng áp cho từng lần chạy, kể cả khi đổi giữa việc và subtask của nó (#17, ADR-0022).
Truy về: NT-TT-10

**FR-TT-15** Lần chạy qua 00:00 được lưu thành hai bản ghi của cùng việc và cùng subtask, mỗi ngày làm việc một bản; ngưỡng 5 phút xét trên cả lần chạy trước khi tách. Không tạo việc mới; timebox qua 00:00 vẫn là một khối (FR-BL-23). Ngày làm việc của bản ghi lưu lúc tạo (#17, ADR-0022).
Truy về: NT-TT-10

**FR-TT-16** Hai bản ghi của cùng việc và cùng subtask (hay cùng ở mức việc) chồng giờ thì gộp làm một. Khác subtask mà chồng giờ thì bản ghi vừa thao tác giữ nguyên, bản ghi kia bị cắt phần chồng, bị cắt hết thì bị xoá (#17).
Truy về: NT-TT-11

**FR-TT-17** Thêm, sửa, xoá bản ghi ghi vào nhật ký hoạt động của việc. Bản ghi từ timer ghi với tác nhân người dùng; bản ghi kết thúc do tự dừng ghi với tác nhân hệ thống. Chi tiết việc không có mục Bản ghi riêng (#17).
Truy về: NT-TT-11

### Tự dừng

**FR-TT-18** Timer tự dừng khi khoá màn hình (kể cả Windows tự khoá), máy ngủ hoặc ngủ đông, thoát app, tắt máy, khởi động lại, đăng xuất hay nhập dữ liệu (FR-DL-17). Lần chạy kết thúc đúng lúc đó và theo FR-TT-14. Timebox đang diễn ra của việc bị cắt ở đó, cuối làm tròn lên bậc 5 phút, không ngắn hơn 5 phút; timebox đã đặt chưa bắt đầu giữ nguyên; Kế hoạch không đổi. Widget ẩn. Mở khoá hay máy thức dậy thì timer không tự chạy lại, không có toast. Đóng cửa sổ xuống khay không làm timer dừng (ADR-0022).
Truy về: NT-TT-10

**FR-TT-19** Timer đang chạy thì app ghi mốc "còn chạy" mỗi phút. App bị tắt đột ngột hay crash thì lần mở sau, timer đã dừng ở mốc cuối: lần chạy kết thúc ở mốc cuối, theo FR-TT-14, và timebox đang diễn ra bị cắt như FR-TT-18 (ADR-0022; thay kết quả cũ của TC-XN-17).
Truy về: NT-TT-10

### Sửa Thực tế

**FR-TT-20** Bấm Thực tế của việc (dòng việc, Chi tiết việc, hàng việc ở màn Tập trung) hay của subtask (Chi tiết việc, màn Tập trung) thì mở dropdown: các mức 5p–8g, mức nhỏ hơn hoặc bằng Thực tế hiện tại bị mờ; 3 bản ghi gần nhất của việc hay subtask đó (ẩn khi chưa có); "Sửa bản ghi…". Không có Clear. Bấm một bản ghi hay "Sửa bản ghi…" thì mở popup Thời gian thực tế (FR-TT-22). Việc ở Drift và subtask của nó không có ô Thực tế (#17, #13).
Truy về: NT-TT-11

**FR-TT-21** Chọn một mức ở dropdown Thực tế thì Thực tế thành đúng mức đó: app thêm một bản ghi nhập tay bằng phần chênh, gắn subtask nếu là dropdown của subtask. Bản ghi kết thúc lúc bây giờ; việc ở ngày đã qua thì kết thúc 23:59 ngày dự định; việc ở ngày tương lai thì ở hôm nay. Chồng bản ghi khác của việc thì bản ghi mới lùi về trước tới khi không chồng, không qua 00:00 của ngày đó; lùi tới 00:00 mà vẫn không đủ chỗ thì chọn mức đó không có tác dụng. Timer của việc đang chạy thì lần chạy dừng và lưu trước. Không còn quy tắc thay mọi bản ghi nhập tay (#17, thay FR-VIEC-26 cũ).
Truy về: NT-TT-11

**FR-TT-22** Popup Thời gian thực tế có header là tên việc. Bên trái: bản ghi nhóm theo subtask cộng một nhóm cho bản ghi ở mức việc, mỗi nhóm có tổng và "+ Thêm khoảng thời gian", bản ghi mới ở trên; mỗi dòng có ngày, bắt đầu, kết thúc, thời lượng, đổi ngày, xoá. Sửa bắt đầu hay kết thúc thì thời lượng tính lại; sửa thời lượng thì kết thúc đổi theo; đổi ngày giữ giờ. Xoá không hỏi, có toast Hoàn tác. "+ Thêm khoảng thời gian" tạo bản ghi nhập tay 30 phút kết thúc lúc bây giờ (việc ở ngày đã qua: 23:59 ngày dự định), gắn subtask của nhóm. Mở từ subtask thì popup cuộn tới nhóm của subtask đó (#17).
Truy về: NT-TT-11

**FR-TT-23** Bên phải popup Thời gian thực tế là lịch một ngày có ‹ ›, mở ở ngày của bản ghi được bấm, hoặc ngày của bản ghi gần nhất, chưa có bản ghi thì hôm nay. Bản ghi của việc này kéo thân để đổi giờ, co hai mép, có icon xoá, chỉ trong ngày đang xem; bản ghi của việc khác mờ, không sửa được; không vẽ timebox và sự kiện Google (#17).
Truy về: NT-TT-11

**FR-TT-24** Một bản ghi sửa hay thêm tay nằm trọn trong một ngày, không kết thúc sau bây giờ, ngắn nhất 1 phút, không ở ngày tương lai; ngưỡng 5 phút không áp. Lần chạy chưa dừng không hiện trong popup. Mọi thay đổi trong popup lưu ngay, gộp theo FR-TT-16, ghi nhật ký (FR-TT-17) và hoàn tác được bằng Ctrl+Z (#17).
Truy về: NT-TT-11

### Nghỉ

**FR-TT-25** Nút Nghỉ ở màn Tập trung và "Nghỉ <n> phút" khi hover ⏸ của widget (n là thời lượng nghỉ, FR-CD-18) chỉ bấm được khi timer đang chạy. Bấm thì timer dừng và lưu bản ghi như ⏸, rồi đếm ngược n phút: widget đổi tiêu đề thành "Nghỉ <n> phút" và hiện số đếm ngược; ở màn Tập trung, nút Nghỉ thành số đếm ngược kèm "Tiếp tục công việc". Thời gian nghỉ không thành bản ghi; n là thời lượng nghỉ ở Cài đặt › Tập trung (5, 10, 15, 20 hay 30 phút, mặc định 5); đổi khi đang nghỉ thì áp từ lần nghỉ sau (#17, #74, thay "cố định 5 phút").
Truy về: NT-TT-13

**FR-TT-26** Trong lúc nghỉ, "Tiếp tục công việc" (hover widget hay nút ở màn Tập trung) kết thúc nghỉ và chạy timer cho dòng trước khi nghỉ. Bấm ▶ ở bất kỳ dòng nào thì nghỉ kết thúc, không kêu, timer chạy dòng đó. Hết thời lượng nghỉ thì chuông kêu (theo FR-TT-13 về âm lượng và cài đặt), cả khi người dùng đang ở trong app; widget và màn Tập trung về dòng cũ ở trạng thái dừng, không tự chạy. Đang nghỉ mà tự dừng thì nghỉ kết thúc, không kêu (#17).
Truy về: NT-TT-13

### Widget nổi

**FR-TT-27** Widget tự hiện khi timer đang chạy (hay đang nghỉ) và cửa sổ app mất focus (sang app khác, thu nhỏ, đóng xuống khay), từ bất kỳ màn nào. Đã hiện thì ở lại sau ⏸ hay Xong, ở trạng thái dừng. Widget ẩn khi cửa sổ app có focus lại, khi timer tự dừng, hay khi bấm 👁 (ẩn tới lần timer chạy kế tiếp). Tắt "Hiện việc đang bấm giờ khi rời Snow Rise" thì widget không hiện (#17).
Truy về: NT-TT-12

**FR-TT-28** Widget hiện tiêu đề của dòng đang chạy (việc hoặc subtask, không cả hai), dưới là `Thực tế / Kế hoạch` của dòng đó dạng `0:00:00 / --:--` nhảy giây, và ⏸ khi đang chạy, ▶ khi đã dừng. Widget đi theo việc đang chạy, kể cả khi màn Tập trung đang hiện việc khác (#17).
Truy về: NT-TT-12

**FR-TT-29** Hover ⏸ hay ▶ của widget hiện: ✓ Xong (xong dòng đang hiện theo FR-TT-09, widget sang dòng kế tiếp ở trạng thái dừng; hết việc thì một dòng "Xong hết việc hôm nay"), Nghỉ <n> phút (FR-TT-25), ⚙ (mở cửa sổ app ở Cài đặt › Tập trung, FR-CD-03), 👁 (ẩn widget). Bấm vào widget ngoài các nút thì cửa sổ app lên trước, ở màn Tập trung với việc của widget. Widget không có nút chuyển việc (#17).
Truy về: NT-TT-12

**FR-TT-30** Cài đặt › Tập trung (thay mục Widget, FR-CD-16) có hai công tắc "Hiện việc đang bấm giờ khi rời Snow Rise" và "Tiếng chuông", mặc định bật, là cài đặt của máy (SRS mục 2.4, #74). "Tiếng chuông" áp cho chuông chạm Kế hoạch và chuông hết giờ nghỉ (#17).
Truy về: NT-TT-08, NT-TT-12, NT-TT-13

### Lịch của hôm nay ở mép phải

**FR-TT-31** Ở màn Tập trung, rê chuột vào mép phải thì lịch của hôm nay trượt ra, rời chuột thì ẩn; phím H bật hay tắt lịch, mở bằng H thì Esc cũng ẩn. Lịch luôn là hôm nay, không có tiêu đề ngày hay ‹ ›, vẽ như tab Lịch kiểu xem Ngày (FR-BL-22) gồm timebox đã đặt, timebox tạm và sự kiện Google (bấm mở popover); không kéo, co hay thả được (#17). Lịch này không có nút ↻ của timebox chưa đồng bộ và không có dòng báo lỗi kết nối (FR-GC-15, 22).
Truy về: NT-TT-05

**FR-TT-32** Bấm một block timebox (đã đặt hay tạm) ở lịch mép phải thì màn đổi sang việc đó; timer đang chạy cho việc khác vẫn chạy, không có chip báo, widget vẫn theo việc cũ. Bấm ▶ trên việc đang hiện thì lần chạy cũ dừng và lưu bản ghi, việc mới chạy. Việc không có block trên lịch hôm nay không chọn được ở đây (#17).
Truy về: NT-TT-05

### Phím

**FR-TT-33** Ở màn Tập trung: ↑ ↓ chọn dòng (hàng việc và subtask); Space ▶ / ⏸ dòng đang chọn; Ctrl+Enter xong / bỏ xong dòng đang chọn; S mở dòng nhập subtask mới; H bật / tắt lịch mép phải; N mở popup Thêm việc với ngày hôm nay; Esc theo FR-TT-04. Space và Esc thay tác dụng ở bảng phím chung (FR-VIEC-67); T, D, F, Enter, 1–4, Ctrl+D, Delete, Alt+↑ ↓ không có tác dụng ở màn này. Phím một chữ không có tác dụng khi con trỏ ở ô nhập (#17).
Truy về: NT-TT-14

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-TT-01 | FR-TT-01, 03 |
| NT-TT-02 | FR-TT-02 |
| NT-TT-03 | FR-TT-04 |
| NT-TT-04 | FR-TT-05, 06, 07, 08 |
| NT-TT-05 | FR-TT-31, 32 |
| NT-TT-06 | FR-TT-09 |
| NT-TT-07 | FR-TT-05, 10, 11, 12 |
| NT-TT-08 | FR-TT-13, 30 |
| NT-TT-09 | FR-TT-07, 10, 12 |
| NT-TT-10 | FR-TT-14, 15, 18, 19 |
| NT-TT-11 | FR-TT-16, 17, 20, 21, 22, 23, 24 |
| NT-TT-12 | FR-TT-27, 28, 29, 30 |
| NT-TT-13 | FR-TT-25, 26, 30 |
| NT-TT-14 | FR-TT-33 |

## 7. Điểm suy ra khi viết

Mọi điểm đã duyệt 05/12/2026 ở #58.

**Bốn điểm khác câu chữ của #17, đã quyết 05/12/2026 ở #58:** giữ như đề xuất.

- Điểm 21: chỉ gộp khi cùng subtask (hay cùng ở mức việc); thay câu "bản ghi chồng giờ của cùng việc tự gộp" của #17.
- Điểm 22: bản ghi phần chênh lùi về trước khi chồng; thay "kết thúc lúc bây giờ" của #17 cho trường hợp đó. Lùi tới 00:00 mà vẫn không đủ chỗ thì chọn mức đó không có tác dụng.
- Điểm 36: xong việc ở màn Tập trung không có toast, như FR-VIEC-53; thay "có toast Hoàn tác như cũ" của #17.
- Điểm 37: ▶ subtask khi chưa có timer đặt timebox theo FR-BL-31; "timebox không đổi" của #17 chỉ áp khi đổi dòng.

Các điểm còn lại dưới đây được duyệt 05/12/2026 ở #58, giữ như đề xuất.

### Từ comment kết quả của #17

Tám điểm suy ra ở cuối comment kết quả #17, viết vào FR như đề xuất:

1. **"+ Thêm khoảng thời gian"** tạo bản ghi nhập tay 30 phút kết thúc lúc bây giờ (ngày đã qua: 23:59), người dùng sửa tại dòng (FR-TT-22).
2. **Đổi ngày một bản ghi** giữ giờ, chỉ đổi ngày; kéo trên lịch của popup chỉ trong ngày đang xem (FR-TT-22, 23).
3. **Lịch mép phải vẫn có sự kiện Google** (bấm mở popover); bấm block timebox tạm cũng đổi việc (FR-TT-31, 32).
4. **Ngưỡng 5 phút áp cho từng lần chạy**, kể cả khi đổi giữa việc và subtask; ngoại lệ "kết thúc bằng xong" áp cả cho xong subtask (FR-TT-14).
5. **Đang nghỉ mà tự dừng** thì nghỉ kết thúc, không kêu (FR-TT-26).
6. **Hết giờ nghỉ khi đang ở trong app** thì chuông vẫn kêu, màn về dòng cũ ở trạng thái dừng (FR-TT-26).
7. **Chuông theo âm lượng Windows**; tắt "Tiếng chuông" thì không phát (FR-TT-13, 30).
8. **Tác nhân trong nhật ký:** bản ghi từ timer là người dùng; kết thúc do tự dừng là hệ thống (FR-TT-17).

### Phát sinh khi viết file này

9. **Vào từ thanh trái khi không có timer** thì bỏ qua việc ở Drift hiện ké (chúng không có ▶), nhưng tính việc dở hiện ké (FR-TT-02).
10. **Thanh trái mở rộng ở màn Tập trung** không ghi vào cài đặt của máy; rời màn thì thanh về trạng thái đã lưu (FR-TT-03).
11. **Esc không mở lại popup** đã đóng lúc vào Tập trung từ Chi tiết việc (FR-TT-04).
12. **Esc đóng lớp trên cùng trước:** rời ô nhập, đóng popup hay dropdown, rồi mới về màn trước (FR-TT-04).
13. **Tiêu đề của việc và subtask sửa tại chỗ** ở màn Tập trung; subtask xoá được như ở Chi tiết việc (FR-TT-05, 07).
14. **Nghỉ chỉ bấm được khi timer đang chạy**, vì "Tiếp tục công việc" chạy lại dòng trước khi nghỉ (FR-TT-25).
15. **Việc kế tiếp sau khi xong** là việc chưa xong đầu tiên đứng sau việc vừa xong; không có thì quay lên đầu danh sách (FR-TT-09).
16. **Hoàn tác lần xong việc** không đưa màn quay lại việc đó (FR-TT-09).
17. **Tổng Thực tế của ngày và của mục tiêu cộng phần đang chạy**, như Thực tế của việc (FR-TT-12).
18. **Xoá subtask đang chạy** thì timer dừng và lưu bản ghi trước, rồi bản ghi thành bản ghi ở mức việc (FR-TT-11).
19. **Chuông:** đang chạy subtask mà tổng của việc chạm Kế hoạch thì kêu; đổi Kế hoạch lên cao hơn trong lúc chạy thì lần chạm mới lại kêu (FR-TT-13).
20. **Ngưỡng 5 phút với lần chạy qua 00:00** xét trên cả lần chạy; hai mảnh ngắn vẫn lưu (FR-TT-15).
21. **Bản ghi chồng giờ khác subtask** không gộp: bản ghi vừa thao tác giữ, bản ghi kia bị cắt phần chồng (FR-TT-16). Gộp hai bản ghi khác subtask sẽ làm mất thông tin subtask.
22. **Bản ghi phần chênh của dropdown chồng bản ghi khác** thì lùi về trước, không qua 00:00 (FR-TT-21). Không lùi thì nó gộp vào bản ghi vừa chạy và Thực tế không tăng như đã chọn. Lùi tới 00:00 mà vẫn không đủ chỗ (ví dụ chọn 30p lúc 00:10 khi đã có bản ghi 00:00–00:10) thì chọn mức đó không có tác dụng (duyệt ở #58).
23. **Chọn mức Thực tế khi timer của việc đang chạy** thì lần chạy dừng và lưu trước (FR-TT-21).
24. **Lịch của popup mở ở ngày nào:** ngày của bản ghi được bấm, hoặc ngày của bản ghi gần nhất, chưa có thì hôm nay. Bấm một trong 3 bản ghi ở dropdown thì mở popup (FR-TT-20, 23).
25. **Thứ tự trong nhóm của popup:** bản ghi mới ở trên; nhóm trống vẫn hiện để thêm (FR-TT-22).
26. **Giới hạn bản ghi sửa tay:** trong một ngày, không sau bây giờ, ngắn nhất 1 phút, không ở ngày tương lai; ngưỡng 5 phút không áp (FR-TT-24).
27. **Lần chạy chưa dừng không hiện trong popup** (FR-TT-24).
28. **Màn Tập trung khi nghỉ:** nút Nghỉ thành số đếm ngược kèm "Tiếp tục công việc", hàng việc vẫn hiện (FR-TT-25).
29. **▶ trong lúc nghỉ** kết thúc nghỉ, không kêu, chạy dòng được bấm (FR-TT-26).
30. **Widget hiện cả khi đang nghỉ** mà rời cửa sổ app, để thấy đếm ngược (FR-TT-27).
31. **Tắt "Hiện việc đang bấm giờ khi rời Snow Rise"** thì widget không hiện; không có cách mở widget bằng tay (FR-TT-27).
32. **Xong trên widget khi hết việc** thì widget hiện một dòng "Xong hết việc hôm nay", tức dòng 1 của màn hết việc; #25 chốt hai dòng cho màn, widget hẹp nên chỉ lấy dòng 1. Người dùng chốt ở #99 (FR-TT-29).
33. **Lịch mép phải mở bằng H** thì ẩn khi bấm H lần nữa hay Esc (FR-TT-31).
34. **Lịch mép phải chỉ để xem và chọn việc:** không kéo, co hay thả (FR-TT-31).
35. **Subtask của việc ở Drift giữ Kế hoạch** (như việc ở Drift giữ Kế hoạch), chỉ không có ▶ và Thực tế (FR-VIEC-76).
36. **Xong việc ở màn Tập trung không có toast**, Ctrl+Z hoàn tác được (FR-TT-09). Comment kết quả #17 ghi "xong việc có toast Hoàn tác như cũ", nhưng quy tắc hiện hành là xong và bỏ xong không có toast ở mọi chỗ (FR-VIEC-53, #14). File này theo FR-VIEC-53; cần xác nhận.
37. **▶ trên subtask khi chưa có timer** đặt timebox như ▶ trên việc (FR-BL-31); "timebox không đổi" của #17 chỉ áp khi đổi giữa việc và subtask (FR-TT-10).
38. **Màn Tập trung tính là danh sách hôm nay cho xếp ngầm:** đổi Kế hoạch hay Thực tế của việc dở đang hiện ở đây thì việc được xếp vào hôm nay (FR-TT-06, FR-HN-15). Không vậy thì Thực tế chọn ở đây thành bản ghi 23:59 của ngày cũ.
39. **Thực tế khi không chạy hiện theo phút, làm tròn xuống** (FR-TT-05).
40. **▶ luôn hiện ở subtask con trỏ đang chọn**, để "con trỏ sang dòng kế tiếp, sẵn ▶" có nghĩa (FR-TT-07).
41. **Thực tế của subtask đang chạy nhảy giây** như hàng việc (FR-TT-07).
42. **Con trỏ sau khi xong subtask** chỉ tìm xuống dưới, không quay lên (FR-TT-09).
43. **Lịch của popup Thời gian thực tế** có trục 00:00–24:00 và không vẽ sự kiện Google; #17 chỉ nói không vẽ timebox (FR-TT-23).
44. **Phím chung ở màn Tập trung:** Space, Esc theo bảng riêng; T, D, F, Enter, 1–4, Ctrl+D, Delete, Alt+↑ ↓ không có tác dụng (FR-TT-33).
45. **Màn "Xong hết việc hôm nay" không có lịch mép phải** (FR-TT-02).
