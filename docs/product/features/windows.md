# Nhóm Windows

Cập nhật: 15/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#68), sửa theo #22 (#76), sửa FR-WIN-02, 03, 09 theo #74 (#79), sửa FR-WIN-02, 09, 24 theo #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103); thêm cửa sổ hẹp theo #110, điểm suy ra đã duyệt (#148)

Flow, checklist nghiệm thu và FR của phần app chạm vào Windows: mở app, đóng xuống khay, thoát hẳn, icon khay, khung cửa sổ app, cửa sổ Thêm việc nhanh, phím tắt toàn cục, Cài đặt › Windows, tự khởi động và hành vi cửa sổ của widget nổi. Nguồn là comment kết quả grilling ở #20 (không có ADR mới), cùng [ADR-0014](../../adr/0014-mot-popup-them-viec-toi-gian-cho-moi-diem-vao.md) (một popup Thêm việc cho mọi điểm vào, kể cả cửa sổ Thêm việc nhanh) và [ADR-0022](../../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md) (timer tự dừng khi thoát app). Phần cửa sổ hẹp theo comment kết quả #110 và [ADR-0039](../../adr/0039-cua-so-hep-app-tu-thu-thanh-tam-theo-nguong-chung.md). Yêu cầu WIN-01 đến WIN-12 nằm ở [SRS mục 4](../SRS.md#4-yêu-cầu-riêng-cho-windows); cài đặt ở SRS mục 2.4; chỉ tiêu PERF-01, PERF-04, PERF-05, A11Y-04 ở SRS mục 5. Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Thêm việc nhanh, Chạy nền, Thoát hẳn, Widget nổi. Test case: [`tests/windows.md`](../tests/windows.md).

Cả nhóm là **Bắt buộc**, riêng phím tắt toàn cục bấm giờ là **Nên có**.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Mở app: Windows tự chạy, mở bằng tay, mở lần hai, ô "Chạy Snow Rise" của installer | Splash, nội dung và các bước của onboarding, đóng hay thoát giữa chừng: [`onboarding.md`](onboarding.md) FR-OB-01 đến 08, 26, 27. Installer NSIS, cài theo user, cài đè: UPD-01, UPD-03 |
| Đóng (×, Alt+F4) là chạy nền; thu nhỏ; thoát hẳn và những gì mất khi thoát | Timer tự dừng khi thoát: [`tap-trung.md`](tap-trung.md) FR-TT-18. Lượt agent bị ngắt khi thoát: [`agent.md`](agent.md) FR-AG-54. Lượt theo lịch đang chờ bị bỏ: FR-AG-50 |
| Icon khay, tooltip, bấm trái, menu chuột phải | Toast và thông báo Windows: [`thong-bao.md`](thong-bao.md) FR-TB-02 đến 06 |
| Khung cửa sổ app: lần đầu phóng to, nhớ vị trí, kích thước nhỏ nhất, ba nút – □ × tự vẽ, vùng kéo ở header | Bố cục từng màn, thanh trái, thanh bên: [`hom-nay.md`](hom-nay.md), [`bang-va-lich.md`](bang-va-lich.md), [`tap-trung.md`](tap-trung.md), PRD mục 5.1 |
| Cửa sổ hẹp, chung mọi màn: ngưỡng tự thu thanh trái và thanh bên, thanh mở dạng phủ, chỗ của khối – □ × ở header, chiều cao tối đa của popup, dialog, menu | Thu hai thanh bằng tay: [`hom-nay.md`](hom-nay.md) FR-HN-01. Phần ngày rộng tối thiểu 600: FR-HN-02. Số cột của Bảng, kiểu xem của Lịch ở cửa sổ hẹp: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-03, 16. Tập trung: [`tap-trung.md`](tap-trung.md) FR-TT-03 |
| Cửa sổ Thêm việc nhanh như một cửa sổ Windows: vị trí, lớp, focus, bấm ra ngoài, giữ nội dung | Popup Thêm việc bên trong (chip, ngày mặc định Drift, Enter, Esc, "Quản lý channel"): [`viec.md`](viec.md) mục 3.1, 3.2, FR-VIEC-07 |
| Phím tắt toàn cục; Cài đặt › Windows (ba dòng); tự khởi động | Khung Cài đặt và các mục khác: [`cai-dat.md`](cai-dat.md). Màn mở app ở Cài đặt › Chung: FR-CD-08. Cập nhật trong app: FR-CD-20 đến 27 |
| Hành vi cửa sổ của widget nổi: nền, kích thước, vị trí, kéo, nhớ vị trí, lớp, focus | Khi nào widget hiện, ẩn; nội dung, nút: [`tap-trung.md`](tap-trung.md) mục 3.13, FR-TT-27 đến 30. Cài đặt › Tập trung (thay mục Widget): [`cai-dat.md`](cai-dat.md) FR-CD-16 |
| | Hiệu ứng Mica: bỏ khỏi 1.0, sang sau 1.0 (WIN-07, #20). Không có FR, không có công tắc |

## 2. Bố cục

**Cửa sổ app** (không có thanh tiêu đề của Windows)

```
┌──────────────────────────────────────────────────────────────┬──────────┐
│ ≡ │ Hôm nay      [nút của màn]      ░░░░ vùng trống ░░░░░░░░ │ –  □  ×  │ ← khối nút tự vẽ
├───┴──────────────────────────────────────────────────────────┴──────────┤
│ Thanh trái │              Vùng chính               │   Thanh bên        │
│            │                                       │                    │
└────────────┴───────────────────────────────────────┴────────────────────┘
  ░ vùng trống của header: kéo cửa sổ, bấm đúp phóng to / khôi phục,
    bấm chuột phải mở menu hệ thống. Rê lên □ hiện Snap Layouts.
```

**Cửa sổ hẹp** (rộng 960, màn Hôm nay; hai thanh đã tự thu thành dải)

```
┌──┬─────────────────────────────────────────────┬──────────┬──┐
│≡ │ ‹ Hôm nay ›   ░░░░ vùng trống ░░░░░░░░░░░░░ │ –  □  ×  │  │ ← header chừa chỗ khối nút
├──┼──────────┬──────────────────────────────────┴──────────┼──┤
│▣ │ Mục tiêu │ Phần ngày (664, tối thiểu 600)              │▣ │
│▣ │ (192)    │                                             │▣ │
└──┴──────────┴─────────────────────────────────────────────┴──┘
 dải thanh trái                                     dải thanh bên
 bấm icon trên dải thanh bên: thanh bên mở dạng phủ đè lên vùng chính,
 dưới khối – □ ×; bấm ra ngoài hay Esc thì thu lại
```

**Menu chuột phải ở icon khay**

```
┌──────────────────┐
│ Mở Snow Rise     │
│ Thêm việc nhanh  │
│ ──────────────── │
│ Thoát            │
└──────────────────┘
  tooltip: "Snow Rise"
```

**Cài đặt › Windows**

```
┌──────────────────────────────────────────────────────┐
│ Tự khởi động                                  [ ●━ ] │
│ Phím Thêm việc nhanh                [ Ctrl+Alt+N   ] │
│ Phím bấm giờ                      [ Ctrl+Alt+Space ] │
│ Ctrl+Alt+Space đang được phần mềm khác dùng ←dòng đỏ │
└──────────────────────────────────────────────────────┘
  bấm vào ô phím: [ Nhấn tổ hợp phím… ]
```

**Màn hình chính, khi có widget và cửa sổ Thêm việc nhanh**

```
┌───────────────────────────────────────────────────────────┐
│                                       56 px               │
│                                    ┌────────────────┐     │
│                                    │ Viết báo cáo t…│ 40px│
│                                    │ 0:42:10 / 1g ⏸ │     │
│                                    └────────────────┘     │
│              ┌──────────────────────────┐                 │
│              │ Tiêu đề…                 │ ← Thêm việc     │
│              │ [Lưu trữ · Nháp] [30p] … │   nhanh, giữa   │
│              └──────────────────────────┘   màn hình chính│
├───────────────────────────────────────────────────────────┤
│ taskbar                                                   │
└───────────────────────────────────────────────────────────┘
```

## 3. Flow

### 3.1 Mở app

Theo WIN-01, WIN-04, PRD mục 5.4.

| Cách mở | Kết quả |
|---|---|
| Windows khởi động, app tự chạy | Chỉ có icon khay. Không mở cửa sổ app, widget hay Thêm việc nhanh |
| Mở bằng tay: menu Start, shortcut, mở lần hai khi app đang chạy | Cửa sổ app lên trước, ở màn mở app, mặc định Hôm nay ([`cai-dat.md`](cai-dat.md) FR-CD-08). App đang chạy thì không mở tiến trình mới (WIN-01) |
| Bấm trái icon khay, mục `Mở Snow Rise` | Mục 3.3 |
| Installer, ô "Chạy Snow Rise" ở bước cuối | App chạy như mở bằng tay; lần đầu thì vào onboarding |
| Chưa xong onboarding, mở bằng mọi cách trên (trừ tự chạy) | Cửa sổ app ở onboarding (PRD mục 5.4) |

- Về màn mở app như bấm mục đó ở thanh trái: chuỗi popup đang mở đóng; timer vẫn chạy (điểm 3).
- Cửa sổ đang thu nhỏ thì được khôi phục về kích thước trước đó. Cửa sổ đang hiện ở màn khác cũng về màn mở app (điểm 3).
- Installer: ô "Chạy Snow Rise" được chọn sẵn. Bấm Xong khi ô được chọn thì app chạy; hồ sơ chưa có thì cửa sổ app vào onboarding; cài đè lên bản cũ đã có hồ sơ thì vào màn mở app (điểm 4).

### 3.2 Đóng, thu nhỏ, thoát hẳn

Theo WIN-02, glossary **Chạy nền**, **Thoát hẳn**.

- **× hay Alt+F4** ở cửa sổ app: cửa sổ ẩn, app **chạy nền**. Không toast, không dòng báo, không thông báo Windows, kể cả lần đầu. Cửa sổ không còn nút trên taskbar; icon khay vẫn còn. Mục Đóng của menu hệ thống cũng vậy (điểm 5).
- Khi chạy nền, timer, bước trôi, nhắc, lịch chạy, đồng bộ Google vẫn chạy. Timer đang chạy thì widget hiện (FR-TT-27).
- **–**: thu nhỏ như mọi cửa sổ Windows, vẫn có nút trên taskbar.
- **Thoát hẳn** chỉ từ mục `Thoát` của menu khay. Không có phím, không hỏi lại, kể cả khi timer đang chạy, agent đang chạy lượt hay cửa sổ Thêm việc nhanh còn nội dung.
- Khi thoát hẳn:
  - mọi cửa sổ (app, widget, Thêm việc nhanh) đóng, icon khay mất, tiến trình tắt;
  - timer tự dừng theo FR-TT-18 (ADR-0022): lần chạy kết thúc lúc thoát, timebox đang diễn ra bị cắt;
  - nội dung đang viết ở cửa sổ Thêm việc nhanh mất; lần mở sau trống;
  - lượt agent đang chạy bị ngắt, thay đổi đã ghi giữ; mở lại app thì cuộc có dòng lỗi "Lượt bị ngắt vì Snow Rise đã thoát" kèm Thử lại (FR-AG-54); lượt theo lịch đang chờ bị bỏ (FR-AG-50);
  - phím tắt toàn cục, toast, lịch chạy không còn tác dụng (WIN-05, WIN-06).

### 3.3 Khay

Theo WIN-03.

- App đang chạy thì luôn có icon ở khay. Tooltip "Snow Rise". Icon không đổi theo timer hay trạng thái nào khác.
- **Bấm trái một lần:** cửa sổ app đang ẩn thì hiện, ở màn mở app (PRD mục 5.4, FR-CD-08); đang thu nhỏ thì khôi phục; rồi đưa lên trước và nhận focus. Cửa sổ đang hiện thì chỉ đưa lên trước, không ẩn, giữ màn đang xem (điểm 3). Bấm đúp cho cùng kết quả (điểm 6).
- **Bấm phải:** menu `Mở Snow Rise` · `Thêm việc nhanh` · ─ · `Thoát`.
  - `Mở Snow Rise`: như bấm trái.
  - `Thêm việc nhanh`: mở cửa sổ Thêm việc nhanh (mục 3.5), như phím tắt.
  - `Thoát`: thoát hẳn (mục 3.2).

### 3.4 Cửa sổ app

Theo WIN-12, PRD mục 5.1.

**Kích thước và vị trí** (cài đặt của máy, SRS mục 2.4):

1. Lần đầu mở (chưa có vị trí lưu), cửa sổ **phóng to**: chiếm vùng làm việc, vẫn thấy taskbar. Không phải toàn màn hình che taskbar.
2. Bấm khôi phục lần đầu: cửa sổ **1280×800**, ở giữa màn hình (điểm 7).
3. Từ đó app nhớ vị trí, kích thước và trạng thái phóng to; mở lại app thì dùng lại. Màn hình đã lưu không còn (rút màn hình phụ) thì cửa sổ ra giữa màn hình chính (điểm 8).
4. Kích thước nhỏ nhất **960×600** đơn vị logic (theo tỉ lệ hiển thị của Windows). Vùng làm việc nhỏ hơn (tỉ lệ cao trên màn hình nhỏ) thì chiều đó nhỏ nhất bằng vùng làm việc (điểm 1).

**Khung:**

- Không có thanh tiêu đề của Windows. Ba nút **– □ ×** do app vẽ, nằm trong một khối ở góc phải trên cửa sổ, cùng tông với app, ở mọi màn (WIN-12). Đang phóng to thì □ thành biểu tượng khôi phục (điểm 9).
- Header của mọi màn, kể cả Tập trung và Cài đặt, có vùng trống để:
  - kéo cửa sổ để di chuyển; kéo lên mép trên màn hình thì phóng to; kéo cửa sổ đang phóng to thì khôi phục;
  - bấm đúp để phóng to hay khôi phục;
  - bấm chuột phải để mở menu hệ thống của Windows.
- Rê chuột lên □ thì hiện Snap Layouts. Phím Win+mũi tên chạy như mọi cửa sổ. Kéo mép và góc cửa sổ để đổi kích thước (điểm 9).

**Cửa sổ hẹp** (ADR-0039, #110). Cửa sổ hẹp là lúc làm việc cạnh app khác (Snap nửa màn 1920 là 960; laptop phóng to là 1280–1536). Vùng chính luôn đọc được trọn; thanh trái và thanh bên nhường chỗ. Ba mốc thiết kế: 960, 1280, 1440.

1. **Ngưỡng chung**, theo bề rộng cửa sổ app (đơn vị logic): dưới **1304** app tự thu thanh trái thành dải icon; dưới **1168** thu cả thanh bên. Ngưỡng tính theo Hôm nay, màn chật nhất (phần ngày rộng tối thiểu 600, [`hom-nay.md`](hom-nay.md) FR-HN-02), và dùng chung cho bốn màn có thanh bên (Hôm nay, Bảng, Lịch, Lưu trữ), để đổi màn thì khung không nhảy. Cài đặt không có thanh bên, chỉ áp ngưỡng 1304 của thanh trái. Tập trung giữ luật riêng (FR-TT-03). Onboarding không có hai thanh.
2. **Tự thu là tạm:** không đổi cài đặt của máy (FR-HN-01), không toast, không dòng báo. Nới cửa sổ qua ngưỡng thì thanh về trạng thái đã lưu. App chỉ tự thu, không bao giờ tự mở một thanh người dùng đã thu.
3. **Thanh mở dạng phủ:** bấm icon tab trên thanh bên đang bị tự thu thì thanh bên mở dạng phủ đè lên vùng chính, đúng tab vừa bấm. Trên thanh trái đang bị tự thu, icon mục vẫn đổi màn như thường; chỉ nút mở rộng mới mở thanh trái dạng phủ, và chọn một mục trên thanh phủ thì đổi màn rồi thanh thu lại. Thanh phủ nằm dưới khối – □ ×, tách vùng chính bằng viền, không bóng. Thanh phủ giữ mở suốt lúc kéo việc và sau khi thả; bấm ra ngoài hay Esc thì thu lại. Cài đặt không đổi.
4. **Header:** khi thanh bên là dải, khối – □ × (khoảng 138) đè sang header vùng chính; header chừa trống phần đó, phần trống còn lại vẫn là vùng kéo cửa sổ.
5. **Popup, dialog, menu** giữ bề rộng cố định; chiều cao tối đa bằng chiều cao cửa sổ trừ 48 (lề trên và dưới); nội dung dài thì cuộn bên trong, hàng nút cuối luôn thấy. Onboarding làm như vậy với cột giữa.
6. **Chiều cao:** màn chính không có ngưỡng theo chiều cao: header của body giữ nguyên, danh sách cuộn.

### 3.5 Cửa sổ Thêm việc nhanh

Theo WIN-09, PERF-04, ADR-0014. Popup bên trong theo [`viec.md`](viec.md) mục 3.1, 3.2.

**Mở:**

1. Người dùng bấm phím Thêm việc nhanh (mặc định Ctrl+Alt+N) hoặc chọn `Thêm việc nhanh` ở menu khay, khi cửa sổ app đang hiện, có focus, thu nhỏ hay ẩn. Cửa sổ app có focus thì vẫn mở cửa sổ riêng, không mở popup trong cửa sổ app.
2. Cửa sổ hiện dưới 300 ms (PERF-04), ở giữa **màn hình chính** của Windows, không phụ thuộc màn hình đang có chuột hay cửa sổ app. Cửa sổ app không mở.
3. Cửa sổ nhận focus, con trỏ ở ô tiêu đề.

**Dáng và lớp:**

- Chỉ thấy popup Thêm việc, không có viền hay khung ngoài popup.
- Không kéo được, không nhớ vị trí.
- Không có nút trên taskbar, không có trong Alt+Tab (điểm 10).
- Nằm trên mọi cửa sổ, chỉ dưới widget.

**Khi đang mở:**

- Bấm phím (hay mục khay) lần nữa: đưa cửa sổ lên trước, con trỏ về ô tiêu đề, giữ nội dung; không mở cửa sổ thứ hai. Đang hỏi "Bỏ việc đang viết?" thì câu hỏi đóng như chọn không bỏ (điểm 11).
- **Bấm ra ngoài** (cửa sổ mất focus: bấm vào cửa sổ khác, desktop, taskbar, Alt+Tab): cửa sổ đóng, **giữ nội dung đang viết** (tiêu đề và mọi chip đã đổi) cho lần mở sau (điểm 12). Đang hỏi "Bỏ việc đang viết?" mà bấm ra ngoài cũng đóng và giữ. Bấm ra ngoài không lưu việc.
- Mở dropdown của chip (Channel, Mục tiêu, Ưu tiên, Kế hoạch) hay ô chọn ngày không tính là bấm ra ngoài. Dropdown và ô chọn ngày hiện đủ, không bị mép cửa sổ cắt (điểm 13).

**Đóng:**

| Thao tác | Kết quả |
|---|---|
| Enter | Lưu việc (FR-VIEC-07), cửa sổ đóng, lần mở sau trống |
| Ctrl+Enter | Lưu việc, cửa sổ ở lại với popup trống cho việc tiếp theo, như [`viec.md`](viec.md) mục 3.1 (điểm 12) |
| Esc | Theo [`viec.md`](viec.md) mục 3.1: chưa gõ gì thì đóng; đã gõ thì hỏi "Bỏ việc đang viết?", đồng ý thì đóng và bỏ nội dung, lần mở sau trống |
| Bấm ra ngoài, Alt+F4 | Đóng, giữ nội dung (điểm 23) |
| "Quản lý channel" | Theo [`viec.md`](viec.md) mục 3.2: nội dung bị xoá, cửa sổ app mở ở Cài đặt › Channel |
| Thoát hẳn | Nội dung mất |

- Đóng chỉ ẩn cửa sổ, giữ renderer cho lần sau (WIN-09). Cửa sổ chỉ được tạo lần đầu cần tới.

**Chưa xong onboarding:** phím Thêm việc nhanh, phím bấm giờ và mục khay `Thêm việc nhanh` đều mở cửa sổ app ở onboarding; không mở cửa sổ Thêm việc nhanh, không bật timer.

### 3.6 Phím tắt toàn cục và Cài đặt › Windows

Theo WIN-05, SRS mục 2.4.

**Cài đặt › Windows** có ba dòng theo thứ tự, cả ba là cài đặt của máy:

| Dòng | Mặc định |
|---|---|
| Tự khởi động (công tắc, mục 3.7) | Bật |
| Phím Thêm việc nhanh (ô phím) | Ctrl+Alt+N |
| Phím bấm giờ (ô phím; *Nên có*) | Ctrl+Alt+Space |

Hai phím không trùng phím trong app ở [`viec.md`](viec.md) mục 3.14, vì phím trong app không có Ctrl+Alt.

**Ô phím:**

1. Ô hiện tổ hợp đang dùng. Bấm vào ô thì ô ghi "Nhấn tổ hợp phím…" và chờ.
2. Nhấn một tổ hợp hợp lệ: lưu và đăng ký ngay, không có nút Lưu.
3. Esc: huỷ, ô về phím cũ. Bấm ra ngoài ô cũng huỷ (điểm 14).

- **Hợp lệ:** có Ctrl hoặc Alt (kèm Shift, Win được), cộng đúng một phím chính là chữ A–Z, số 0–9, F1–F12 hay Space. Alt+F4, Alt+Space và các tổ hợp đã có trong bảng phím trong app (Ctrl+D, Ctrl+Z, Ctrl+F, Ctrl+1 đến Ctrl+5) cũng không hợp lệ (điểm 2). Không hợp lệ thì ô không nhận, vẫn chờ, không báo.
- Trong lúc ô đang chờ, hai phím toàn cục của app tạm không có tác dụng, để ô nhận được tổ hợp. Nhấn đúng phím đang có của ô thì ô giữ nguyên, không báo (điểm 14).
- **Bị app khác chiếm** (Windows từ chối đăng ký): giữ phím cũ, dòng đỏ dưới ô "<phím> đang được phần mềm khác dùng", ví dụ "Ctrl+Alt+K đang được phần mềm khác dùng".
- **Trùng phím kia:** giữ phím cũ, dòng đỏ "Đang dùng cho Thêm việc nhanh" hay "Đang dùng cho bấm giờ".
- Dòng đỏ của một lần đổi mất khi đổi được phím hay khi rời Cài đặt › Windows (điểm 15).
- Không có nút tắt hay xoá phím; không có nút về mặc định (điểm 16). Mỗi phím luôn có một tổ hợp.

**Đăng ký phím:**

- Phím chạy khi app còn chạy: cửa sổ app ẩn ở khay, thu nhỏ, đang hiện hay có focus. Thoát hẳn thì phím không còn tác dụng (WIN-05).
- App đăng ký hai phím mỗi lần khởi động và mỗi lần mở Cài đặt › Windows.
- **Phím bị chiếm lúc khởi động:** không toast, không dialog, không thông báo Windows. Phím đó không có tác dụng; mục khay `Thêm việc nhanh` vẫn dùng được. Cài đặt › Windows có dòng đỏ "<phím> đang được phần mềm khác dùng" dưới ô đó. Dòng này ở lại tới khi một lần thử lại (khởi động, mở Cài đặt › Windows) đăng ký được, hay người dùng đổi sang phím khác (điểm 15).

**Phím bấm giờ** (*Nên có*), mặc định Ctrl+Alt+Space:

| Lúc bấm | Kết quả |
|---|---|
| Timer đang chạy | ⏸, như ⏸ trên dòng: dừng và lưu bản ghi (FR-TT-11) |
| Đang nghỉ | Tiếp tục công việc (FR-TT-26) |
| Chưa chạy, dòng chạy gần nhất (việc hay subtask) chưa xong | Timer chạy cho dòng đó theo FR-TT-10, timebox theo FR-BL-31. Khác ▶ trên dòng việc (FR-VIEC-72), phím không mở màn Tập trung |
| Chưa chạy, chưa có dòng chạy gần nhất, hay dòng đó đã xong, việc của nó đã xong, ở Drift hay thùng rác | Không làm gì, không báo; không tìm sang dòng khác |

- Không mở cửa sổ app, không mở màn Tập trung. Cửa sổ app đang có focus thì màn đang xem không đổi.
- Widget theo FR-TT-27: cửa sổ app không có focus thì widget hiện khi timer chạy.
- "Dòng chạy gần nhất", việc ở Drift hay thùng rác: điểm 17.

### 3.7 Tự khởi động

Theo WIN-04.

- Mặc định bật. App đăng ký với Windows ngay lần chạy đầu trên máy, trước khi xong onboarding (điểm 18).
- Tự chạy cùng Windows thì app chỉ nằm ở khay (mục 3.1).
- Mỗi lần mở Cài đặt › Windows, công tắc đọc trạng thái thật của Windows: người dùng tắt Snow Rise trong Task Manager (tab Ứng dụng khởi động) hay Windows Settings (Ứng dụng › Khởi động) thì công tắc hiện tắt.
- Bật trong app thì bật lại thật, kể cả xoá cờ tắt mà Task Manager hay Windows Settings đã đặt. Tắt trong app thì gỡ đăng ký.
- Windows từ chối bật hay tắt thì công tắc về trạng thái thật, không báo (điểm 18).

### 3.8 Cửa sổ widget

Theo WIN-08. Khi nào hiện, ẩn, nội dung và nút: [`tap-trung.md`](tap-trung.md) mục 3.13.

- **Hiện** khi timer đang chạy (hay đang nghỉ) và cửa sổ app mất focus, ở bất kỳ màn nào (FR-TT-27). Cửa sổ Thêm việc nhanh lấy focus cũng là cửa sổ app mất focus.
- **Dáng:** cửa sổ không viền, không thanh tiêu đề; nền đặc bo góc, không trong suốt; kích thước cố định, không kéo mép được (điểm 19). Tiêu đề dài thì cắt "…" trên một dòng.
- **Vị trí lần đầu:** góc phải trên của màn hình chính, mép phải widget cách mép phải **40 px**, mép trên cách mép trên **56 px** (điểm 19).
- **Kéo:** nhấn ở chỗ không có nút (tiêu đề, số giờ, nền) rồi di quá **4 px** là kéo; nhả ra không tính là bấm. Di không quá 4 px rồi nhả là bấm vào widget (FR-TT-29). Nhấn ở nút rồi rê thì không kéo (điểm 20).
- **Nhớ vị trí theo từng màn hình** (cài đặt của máy). Widget hiện trên màn hình của lần thả cuối, ở vị trí đã lưu cho màn hình đó. Màn hình đó không còn thì widget về vị trí lần đầu trên màn hình chính (điểm 21).
- Không kéo được ra ngoài vùng làm việc: thả mà một phần nằm ngoài thì widget được đẩy vào trong (điểm 21).
- **Focus:** không giành focus khi tự hiện; cửa sổ đang dùng giữ focus và con trỏ gõ. Không có trong Alt+Tab, không có nút trên taskbar. Bấm nút trên widget cũng không lấy focus của cửa sổ khác (điểm 22).
- **Lớp:** nằm trên mọi cửa sổ, kể cả app toàn màn hình và cửa sổ Thêm việc nhanh. Win+D (hiện desktop) không làm widget ẩn.
- Cửa sổ widget chỉ được tạo lần đầu cần tới; ẩn thì giữ renderer (WIN-09).

### 3.9 Prototype kỹ thuật

Làm ở milestone code, không chặn tài liệu này (#20). Prototype kiểm Tauri và Windows làm được các hành vi sau, trên Windows 11 x64:

| Sự kiện cần kiểm | FR |
|---|---|
| Bo góc của cửa sổ widget với nền đặc | FR-WIN-36 |
| Luôn trên của widget, kể cả trên app toàn màn hình; Thêm việc nhanh chỉ dưới widget | FR-WIN-18, FR-WIN-41 |
| `skipTaskbar`: widget và Thêm việc nhanh không có nút trên taskbar, không có trong Alt+Tab | FR-WIN-17, FR-WIN-40 |
| Win+D không làm widget ẩn | FR-WIN-41 |
| Thêm việc nhanh giành được focus khi app khác đang ở trên, và hiện dưới 300 ms | FR-WIN-16, FR-WIN-17 |
| Snap Layouts khi rê lên nút □ tự vẽ | FR-WIN-15 |
| Xoá cờ tắt tự khởi động mà Task Manager đặt | FR-WIN-34 |

FR không phụ thuộc kết quả prototype. Prototype cho thấy một hành vi không làm được thì mở lại quyết định ở một issue mới; FR giữ nguyên tới khi quyết định đó được chốt.

## 4. Checklist nghiệm thu

- [ ] **NT-WIN-01** Bật máy thì app tự chạy âm thầm ở khay; mở app từ Start hay shortcut thì thấy ngay màn mình chọn mở đầu (mặc định Hôm nay); cài xong chạy app được ngay từ installer.
- [ ] **NT-WIN-02** Đóng cửa sổ mà app vẫn chạy nền, không bị làm phiền; chỉ thoát hẳn khi chủ động chọn ở khay.
- [ ] **NT-WIN-03** Mở app, thêm việc nhanh hay thoát từ icon khay.
- [ ] **NT-WIN-04** Cửa sổ app có khung cùng tông với app mà vẫn kéo, phóng to, snap như mọi cửa sổ Windows; mở lại đúng chỗ, đúng cỡ lần trước.
- [ ] **NT-WIN-05** Ghi một việc từ bất kỳ đâu bằng phím tắt toàn cục; lỡ bấm ra ngoài thì không mất chữ đang viết.
- [ ] **NT-WIN-06** Đổi phím tắt toàn cục trong Cài đặt; thấy ngay trong Cài đặt khi phím bị app khác chiếm hay trùng nhau, mà không bị hộp thoại làm phiền.
- [ ] **NT-WIN-07** Bật, tắt tự khởi động trong app, và công tắc luôn khớp với Windows.
- [ ] **NT-WIN-08** Widget nổi luôn thấy được trên mọi cửa sổ mà không giành focus; đặt ở đâu thì nhớ ở đó.
- [ ] **NT-WIN-09** *Nên có:* bật, dừng timer bằng phím tắt toàn cục mà không mở app.
- [ ] **NT-WIN-10** Dùng app ở cửa sổ hẹp (Snap nửa màn) mà vùng chính vẫn đọc trọn; nới cửa sổ ra thì khung về như mình đã chọn.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**, trừ FR-WIN-32 là **Nên có**.

### Mở app

**FR-WIN-01** Windows khởi động và tự chạy app thì app chỉ có icon ở khay; không mở cửa sổ app, widget hay cửa sổ Thêm việc nhanh (WIN-04, #20).
Truy về: NT-WIN-01

**FR-WIN-02** Mở app bằng tay (menu Start, shortcut, mở lần hai khi app đang chạy) thì cửa sổ app hiện lên trước và nhận focus, ở màn mở app (FR-CD-08, mặc định Hôm nay), kể cả khi cửa sổ đang ẩn ở khay, đang thu nhỏ (khôi phục về kích thước trước đó) hay đang hiện ở màn khác. Về màn đó như bấm mục đó ở thanh trái: chuỗi popup đang mở đóng, nội dung đang viết trong popup Thêm việc của cửa sổ app mất, timer vẫn chạy. App đang chạy thì không mở tiến trình mới. Chưa xong onboarding thì cửa sổ ở đúng màn onboarding đang làm (FR-OB-26); màn Khôi phục dữ liệu đang hiện (DB hỏng) thì cửa sổ ở màn đó ([`du-lieu.md`](du-lieu.md) FR-DL-22). Chỗ khác trỏ tới FR-WIN-02 để mở cửa sổ ở một màn đã định (bấm thông báo Windows, PRD mục 5.4) thì cửa sổ ở màn đó, không theo màn mở app (WIN-01, PRD mục 5.4, #20, #74).
Truy về: NT-WIN-01

**FR-WIN-03** Bước cuối của installer có ô "Chạy Snow Rise", được chọn sẵn. Bấm Xong khi ô được chọn thì app chạy như mở bằng tay: hồ sơ chưa có thì cửa sổ app vào onboarding; cài đè lên bản đã có hồ sơ thì vào màn mở app (FR-CD-08). Bỏ chọn ô thì installer đóng, app không chạy (UPD-01, #20).
Truy về: NT-WIN-01

### Đóng, thu nhỏ, thoát

**FR-WIN-04** Bấm × ở khối nút, nhấn Alt+F4 hay chọn Đóng ở menu hệ thống của cửa sổ app thì cửa sổ ẩn và app chạy nền: không toast, không dòng báo, không thông báo Windows, kể cả lần đầu; cửa sổ không còn nút trên taskbar; icon khay vẫn còn. Cửa sổ chỉ ẩn, không huỷ WebView, để mở lại dưới 0,5 giây (PERF-01); RAM khi chạy nền theo PERF-05. Timer, bước trôi, nhắc, lịch chạy và đồng bộ Google vẫn chạy; timer đang chạy thì widget hiện theo FR-TT-27 (WIN-02, #20).
Truy về: NT-WIN-02

**FR-WIN-05** Bấm – thì cửa sổ app thu nhỏ như mọi cửa sổ Windows, vẫn có nút trên taskbar; bấm nút đó thì cửa sổ khôi phục (#20).
Truy về: NT-WIN-02

**FR-WIN-06** Thoát hẳn chỉ làm được từ mục `Thoát` ở menu khay. Không có phím thoát, không hỏi lại, kể cả khi timer đang chạy, agent đang chạy lượt hay cửa sổ Thêm việc nhanh còn nội dung. Thoát thì mọi cửa sổ (app, widget, Thêm việc nhanh) đóng, icon khay mất, tiến trình tắt (WIN-02, #20).
Truy về: NT-WIN-02, NT-WIN-03

**FR-WIN-07** Khi thoát hẳn: timer tự dừng theo FR-TT-18; nội dung đang viết ở cửa sổ Thêm việc nhanh mất, lần mở sau trống; lượt agent đang chạy bị ngắt theo FR-AG-54; lượt theo lịch đang chờ bị bỏ theo FR-AG-50. Sau khi thoát, phím tắt toàn cục, toast và lịch chạy không còn tác dụng (WIN-05, WIN-06, #20).
Truy về: NT-WIN-02

### Khay

**FR-WIN-08** App đang chạy thì luôn có icon ở khay, tooltip "Snow Rise". Icon không đổi theo timer hay trạng thái nào khác (WIN-03, #20).
Truy về: NT-WIN-03

**FR-WIN-09** Bấm trái icon khay một lần: cửa sổ app đang ẩn thì hiện ở màn mở app (FR-CD-08, mặc định Hôm nay); đang thu nhỏ thì khôi phục; rồi đưa lên trước và nhận focus. Cửa sổ đang hiện thì chỉ đưa lên trước, giữ màn đang xem, không ẩn. Bấm đúp cho cùng kết quả. Chưa xong onboarding thì cửa sổ ở đúng màn onboarding đang làm (FR-OB-26); màn Khôi phục dữ liệu đang hiện thì cửa sổ ở màn đó (FR-DL-22) (WIN-03, PRD mục 5.4, #20, #23).
Truy về: NT-WIN-03

**FR-WIN-10** Bấm phải icon khay mở menu `Mở Snow Rise` · `Thêm việc nhanh` · đường kẻ · `Thoát`, theo đúng thứ tự đó. `Mở Snow Rise` như bấm trái (FR-WIN-09); `Thêm việc nhanh` như phím Thêm việc nhanh (FR-WIN-16); `Thoát` thoát hẳn (FR-WIN-06) (WIN-03, #20).
Truy về: NT-WIN-03

### Cửa sổ app

**FR-WIN-11** Chưa có vị trí lưu thì cửa sổ app mở phóng to: chiếm vùng làm việc của màn hình chính, vẫn thấy taskbar, không phải toàn màn hình. Bấm khôi phục lần đầu thì cửa sổ thành 1280×800 đơn vị logic, ở giữa vùng làm việc. Chiều nào của vùng làm việc nhỏ hơn thì chiều đó của cửa sổ bằng vùng làm việc, nhưng không nhỏ hơn 960×600 (FR-WIN-13); ví dụ vùng làm việc 1366×720 thì cửa sổ 1280×720 (WIN-12, #20).
Truy về: NT-WIN-04

**FR-WIN-12** App nhớ vị trí, kích thước (khi không phóng to) và trạng thái phóng to của cửa sổ app, là cài đặt của máy; mở lại app thì dùng lại. Trạng thái thu nhỏ không được nhớ. Màn hình đã lưu không còn, hay vị trí đã lưu nằm ngoài mọi màn hình hiện có, thì cửa sổ ra giữa vùng làm việc của màn hình chính và giữ trạng thái phóng to. Mọi lần mở lại: chiều nào của kích thước đã lưu lớn hơn vùng làm việc thì chiều đó bằng vùng làm việc, nhưng không nhỏ hơn 960×600 (FR-WIN-13); cửa sổ nằm một phần ngoài vùng làm việc thì được đẩy vào trong (SRS mục 2.4, #20).
Truy về: NT-WIN-04

**FR-WIN-13** Cửa sổ app nhỏ nhất 960×600 đơn vị logic (theo tỉ lệ hiển thị của Windows). Chiều nào của vùng làm việc của màn hình đang chứa cửa sổ nhỏ hơn thì chiều đó nhỏ nhất bằng vùng làm việc; ví dụ 1920×1080 ở 200% (vùng làm việc 960×492) thì nhỏ nhất 960×492. Kéo mép hay góc không làm cửa sổ nhỏ hơn mức này. Giao diện không vỡ ở kích thước nhỏ nhất đó với tỉ lệ 100–200% (A11Y-04, PRD mục 5.1, #20).
Truy về: NT-WIN-04

**FR-WIN-14** Cửa sổ app không có thanh tiêu đề của Windows. Ba nút – □ × do app vẽ, trong một khối ở góc phải trên cửa sổ, cùng tông với app, có ở mọi màn (kể cả Tập trung và Cài đặt). Đang phóng to thì □ là biểu tượng khôi phục; bấm □ thì phóng to hay khôi phục (WIN-12, #20).
Truy về: NT-WIN-04

**FR-WIN-15** Header của mọi màn có vùng trống. Ở vùng đó: kéo để di chuyển cửa sổ; kéo lên mép trên màn hình thì phóng to; kéo cửa sổ đang phóng to thì khôi phục và đi theo chuột; bấm đúp thì phóng to hay khôi phục; bấm chuột phải thì mở menu hệ thống của Windows. Rê chuột lên □ thì hiện Snap Layouts, chọn một ô thì cửa sổ snap vào đó. Win+mũi tên snap như mọi cửa sổ. Kéo mép và góc cửa sổ để đổi kích thước (WIN-12, PRD mục 5.1, #20).
Truy về: NT-WIN-04

### Thêm việc nhanh

**FR-WIN-16** Phím Thêm việc nhanh (mặc định Ctrl+Alt+N) và mục khay `Thêm việc nhanh` mở cửa sổ Thêm việc nhanh khi cửa sổ app đang hiện, có focus, thu nhỏ hay ẩn. Cửa sổ app có focus thì vẫn mở cửa sổ riêng, không mở popup trong cửa sổ app; cửa sổ app không mở hay đổi màn. Cửa sổ hiện dưới 300 ms sau khi bấm phím (PERF-04). Popup bên trong theo FR-VIEC-07 (WIN-09, #20).
Truy về: NT-WIN-05

**FR-WIN-17** Cửa sổ Thêm việc nhanh hiện ở giữa màn hình chính của Windows, không phụ thuộc màn hình đang có chuột hay cửa sổ app. Cửa sổ không kéo được, không nhớ vị trí, không có viền hay khung ngoài popup Thêm việc, không có nút trên taskbar, không có trong Alt+Tab. Mở ra thì cửa sổ nhận focus, con trỏ ở ô tiêu đề (#20).
Truy về: NT-WIN-05

**FR-WIN-18** Cửa sổ Thêm việc nhanh nằm trên mọi cửa sổ, kể cả cửa sổ app, chỉ dưới widget (#20).
Truy về: NT-WIN-05

**FR-WIN-19** Bấm phím Thêm việc nhanh hay mục khay khi cửa sổ Thêm việc nhanh đang mở thì cửa sổ được đưa lên trước, con trỏ về ô tiêu đề, nội dung giữ nguyên; không mở cửa sổ thứ hai. Đang hỏi "Bỏ việc đang viết?" thì câu hỏi đóng như chọn không bỏ (#20).
Truy về: NT-WIN-05

**FR-WIN-20** Cửa sổ Thêm việc nhanh mất focus (bấm vào cửa sổ khác, desktop, taskbar, Alt+Tab) thì đóng mà không lưu việc, giữ nội dung đang viết (tiêu đề và mọi chip đã đổi) cho lần mở sau. Đang hỏi "Bỏ việc đang viết?" mà mất focus cũng đóng và giữ nội dung. Alt+F4 khi cửa sổ Thêm việc nhanh có focus cũng vậy. Ngoại lệ: chọn "Quản lý channel" thì nội dung bị xoá theo [`viec.md`](viec.md) mục 3.2, dù cửa sổ app nhận focus (#20).
Truy về: NT-WIN-05

**FR-WIN-21** Enter lưu việc theo FR-VIEC-07, cửa sổ đóng, lần mở sau trống. Ctrl+Enter lưu việc, cửa sổ ở lại với popup trống theo [`viec.md`](viec.md) mục 3.1. Esc theo [`viec.md`](viec.md) mục 3.1: chưa gõ gì thì đóng; đã gõ thì hỏi "Bỏ việc đang viết?", đồng ý thì đóng và bỏ nội dung, lần mở sau trống. "Quản lý channel" xoá nội dung theo [`viec.md`](viec.md) mục 3.2. Nội dung đang giữ mất khi thoát hẳn (FR-WIN-07) (#20).
Truy về: NT-WIN-05

**FR-WIN-22** Mở dropdown của chip (Channel, Mục tiêu, Ưu tiên, Kế hoạch) hay ô chọn ngày trong cửa sổ Thêm việc nhanh không làm cửa sổ đóng. Dropdown và ô chọn ngày hiện đủ, không bị mép cửa sổ cắt (#20).
Truy về: NT-WIN-05

**FR-WIN-23** Cửa sổ Thêm việc nhanh và cửa sổ widget chỉ được tạo lần đầu cần tới. Đã tạo thì đóng hay ẩn chỉ ẩn cửa sổ, giữ renderer cho lần sau (WIN-09, TC-SRS-17, #20).
Truy về: NT-WIN-05, NT-WIN-08

**FR-WIN-24** Chưa xong onboarding thì phím Thêm việc nhanh, phím bấm giờ và mục khay `Thêm việc nhanh` mở cửa sổ app ở đúng màn onboarding đang làm (FR-OB-26); không mở cửa sổ Thêm việc nhanh, không bật timer. Màn Khôi phục dữ liệu (DB hỏng) đang hiện thì cũng vậy: cửa sổ app mở ở màn đó ([`du-lieu.md`](du-lieu.md) FR-DL-22) (PRD mục 6.4, #20, #23).
Truy về: NT-WIN-05

### Phím tắt toàn cục và Cài đặt › Windows

**FR-WIN-25** Cài đặt › Windows có ba dòng theo thứ tự: Tự khởi động (công tắc, mặc định bật), Phím Thêm việc nhanh (ô phím, mặc định Ctrl+Alt+N), Phím bấm giờ (ô phím, mặc định Ctrl+Alt+Space). Cả ba là cài đặt của máy. Phím bấm giờ bị cắt khi lập milestone code thì không có dòng thứ ba (SRS mục 2.4, #20).
Truy về: NT-WIN-06, NT-WIN-07

**FR-WIN-26** Ô phím hiện tổ hợp đang dùng. Bấm vào ô thì ô ghi "Nhấn tổ hợp phím…" và chờ; nhấn một tổ hợp hợp lệ thì lưu và đăng ký ngay, không có nút Lưu; Esc hay bấm ra ngoài ô thì huỷ, ô về phím cũ. Trong lúc ô chờ, hai phím toàn cục của app, phím trong app, Alt+F4 và Alt+Space không có tác dụng: tổ hợp nhấn vào chỉ để ô xét (điểm 24); nhấn đúng phím đang có của ô thì ô giữ nguyên, không báo (#20).
Truy về: NT-WIN-06

**FR-WIN-27** Tổ hợp hợp lệ có Ctrl hoặc Alt (kèm Shift, Win được) cộng đúng một phím chính là chữ A–Z, số 0–9, F1–F12 hay Space. Alt+F4, Alt+Space và các tổ hợp đã có trong bảng phím trong app ở [`viec.md`](viec.md) mục 3.14 (Ctrl+D, Ctrl+Z, Ctrl+F, Ctrl+1 đến Ctrl+5) không hợp lệ. Tổ hợp không hợp lệ (chỉ có phím bổ trợ, không có Ctrl hay Alt, phím chính khác, hay thuộc danh sách vừa nêu) thì ô không nhận, vẫn chờ, không báo (#20).
Truy về: NT-WIN-06

**FR-WIN-28** Nhấn một tổ hợp hợp lệ mà Windows từ chối đăng ký vì app khác đang dùng thì ô giữ phím cũ, dưới ô có dòng đỏ "<phím> đang được phần mềm khác dùng"; phím cũ giữ nguyên trạng thái đăng ký. Nhấn tổ hợp đang dùng cho ô kia thì ô giữ phím cũ, dòng đỏ "Đang dùng cho Thêm việc nhanh" hay "Đang dùng cho bấm giờ". Dòng đỏ của lần đổi mất khi đổi được phím hay khi rời Cài đặt › Windows (WIN-05, #20).
Truy về: NT-WIN-06

**FR-WIN-29** Cài đặt › Windows không có nút tắt, xoá phím hay về mặc định; mỗi phím luôn có một tổ hợp (#20).
Truy về: NT-WIN-06

**FR-WIN-30** App đăng ký hai phím mỗi lần khởi động và mỗi lần mở Cài đặt › Windows. Phím bị app khác chiếm lúc khởi động thì không có toast, dialog hay thông báo Windows; phím đó không có tác dụng; mục khay `Thêm việc nhanh` vẫn dùng được; Cài đặt › Windows có dòng đỏ "<phím> đang được phần mềm khác dùng" dưới ô đó, ở lại tới khi một lần đăng ký lại thành công hay người dùng đổi phím (WIN-05, #20).
Truy về: NT-WIN-06

**FR-WIN-31** Phím tắt toàn cục chạy khi app còn chạy, kể cả khi cửa sổ app ẩn ở khay, thu nhỏ hay có focus. Thoát hẳn thì phím không còn tác dụng (WIN-05).
Truy về: NT-WIN-05, NT-WIN-06

**FR-WIN-32** (*Nên có*) Phím bấm giờ (mặc định Ctrl+Alt+Space): timer đang chạy thì ⏸ như ⏸ trên dòng (FR-TT-11); đang nghỉ thì Tiếp tục công việc (FR-TT-26); chưa chạy thì timer chạy cho dòng chạy gần nhất (việc hay subtask, tính cả lần chạy dưới 5 phút không thành bản ghi) theo FR-TT-10 và FR-BL-31. Chưa có dòng chạy gần nhất, hay dòng đó đã xong, việc của nó đã xong, đang ở Drift hay trong thùng rác, thì không làm gì, không báo; app không tìm sang dòng khác. Phím không mở cửa sổ app hay màn Tập trung; cửa sổ app đang có focus thì màn đang xem không đổi. Widget hiện theo FR-TT-27 (#20).
Truy về: NT-WIN-09

### Tự khởi động

**FR-WIN-33** Tự khởi động mặc định bật. Lần chạy đầu trên máy (chưa có cài đặt của máy), app đăng ký tự khởi động với Windows ngay, trước khi xong onboarding. Cài đè bản mới không bật lại khi người dùng đã tắt. Gỡ app thì gỡ đăng ký (WIN-04, SRS mục 2.4, #20).
Truy về: NT-WIN-07

**FR-WIN-34** Mỗi lần mở Cài đặt › Windows, công tắc Tự khởi động đọc trạng thái thật của Windows: Snow Rise bị tắt trong Task Manager hay Windows Settings thì công tắc hiện tắt. Bật công tắc thì app bật lại thật, kể cả xoá cờ tắt mà Task Manager hay Windows Settings đã đặt; tắt thì gỡ đăng ký. Windows từ chối bật hay tắt thì công tắc về trạng thái thật, không báo (WIN-04, #20).
Truy về: NT-WIN-07

### Cửa sổ widget

**FR-WIN-35** Widget hiện theo FR-TT-27, ở bất kỳ màn nào. Cửa sổ Thêm việc nhanh lấy focus cũng là cửa sổ app mất focus: timer đang chạy (hay đang nghỉ) thì widget hiện (#20).
Truy về: NT-WIN-08

**FR-WIN-36** Cửa sổ widget không viền, không thanh tiêu đề, nền đặc bo góc, không trong suốt. Kích thước cố định, kéo mép không đổi được. Tiêu đề dài thì cắt "…" trên một dòng, kích thước widget không đổi (WIN-08, #20).
Truy về: NT-WIN-08

**FR-WIN-37** Chưa có vị trí lưu thì widget hiện ở góc phải trên của màn hình chính: mép phải widget cách mép phải vùng làm việc 40 px, mép trên widget cách mép trên vùng làm việc 56 px, tính theo đơn vị logic (#20).
Truy về: NT-WIN-08

**FR-WIN-38** Nhấn chuột ở chỗ không có nút của widget (tiêu đề, số giờ, nền) rồi di quá 4 px thì widget đi theo chuột; nhả ra không tính là bấm, không mở cửa sổ app. Di không quá 4 px rồi nhả là bấm vào widget theo FR-TT-29. Nhấn ở một nút rồi rê thì widget không di chuyển; nhả ngoài nút thì không bấm nút đó (#20).
Truy về: NT-WIN-08

**FR-WIN-39** App nhớ vị trí widget theo từng màn hình, là cài đặt của máy. Widget hiện trên màn hình của lần thả cuối, ở vị trí đã lưu cho màn hình đó; màn hình đó không còn thì widget hiện ở vị trí lần đầu (FR-WIN-37) trên màn hình chính, vị trí đã lưu không bị xoá. Widget không ra ngoài vùng làm việc: thả mà một phần nằm ngoài, hay vị trí đã lưu ra ngoài sau khi đổi độ phân giải, thì widget được đẩy vào trong vùng làm việc của màn hình chứa phần lớn widget (SRS mục 2.4, #20).
Truy về: NT-WIN-08

**FR-WIN-40** Widget không giành focus khi tự hiện: cửa sổ đang có focus giữ focus và con trỏ gõ. Bấm các nút trên widget (⏸, ▶, Xong, Nghỉ, Tiếp tục công việc, ẩn widget) cũng không lấy focus của cửa sổ khác. Widget không có trong Alt+Tab, không có nút trên taskbar (WIN-08, #20).
Truy về: NT-WIN-08

**FR-WIN-41** Widget nằm trên mọi cửa sổ, kể cả app toàn màn hình và cửa sổ Thêm việc nhanh. Win+D (hiện desktop) không làm widget ẩn (WIN-08, TC-SRS-16, #20).
Truy về: NT-WIN-08

### Cửa sổ hẹp

**FR-WIN-42** Cửa sổ app rộng dưới 1304 đơn vị logic thì thanh điều hướng trái tự thu thành dải icon; rộng dưới 1168 thì thanh bên phải cũng tự thu thành dải icon. Ngưỡng chung cho bốn màn có thanh bên (Hôm nay, Bảng, Lịch, Lưu trữ): đổi màn ở cùng một bề rộng thì hai thanh không đổi trạng thái. Cài đặt chỉ áp ngưỡng 1304 của thanh trái. Tập trung theo FR-TT-03; onboarding không có hai thanh. Ngưỡng tính để phần ngày của Hôm nay rộng ít nhất 600 (FR-HN-02), theo công thức thanh trái + cột mục tiêu + thanh bên + 600 (ADR-0039, #110).
Truy về: NT-WIN-10

**FR-WIN-43** Tự thu (FR-WIN-42) không đổi trạng thái mở hay thu đã lưu ở cài đặt của máy (FR-HN-01) và không có toast, dòng báo hay thông báo nào. Cửa sổ rộng lại qua ngưỡng thì thanh về trạng thái đã lưu. App không bao giờ tự mở một thanh mà người dùng đã thu. Thoát hẳn khi cửa sổ hẹp rồi mở lại ở cửa sổ rộng thì thanh theo trạng thái đã lưu (ADR-0039, #110).
Truy về: NT-WIN-10

**FR-WIN-44** Bấm một icon tab trên thanh bên phải đang bị tự thu thì thanh bên mở dạng phủ đè lên vùng chính, đúng tab vừa bấm. Trên thanh trái đang bị tự thu, bấm icon một mục thì đổi sang màn đó như khi thanh do người dùng thu, không mở dạng phủ; chỉ nút mở rộng của thanh trái mới mở thanh trái dạng phủ, và chọn một mục trên thanh trái phủ thì đổi màn rồi thanh thu lại thành dải (điểm 25). Thanh phủ nằm dưới khối – □ ×, tách vùng chính bằng viền, không bóng; vùng chính không co lại. Thanh phủ giữ mở suốt lúc kéo một việc giữa thanh và vùng chính, và sau khi thả. Bấm ra ngoài thanh phủ hay nhấn Esc thì thanh thu lại thành dải. Mở hay thu thanh phủ không đổi cài đặt của máy (ADR-0039, #110).
Truy về: NT-WIN-10

**FR-WIN-45** Khi thanh bên phải là dải icon, khối – □ × (khoảng 138 đơn vị logic) nằm đè lên góc phải header của vùng chính: header chừa trống phần đó, không đặt nút hay nhãn bên dưới khối. Phần trống còn lại của header vẫn là vùng kéo cửa sổ theo FR-WIN-15 (ADR-0039, #110).
Truy về: NT-WIN-10

**FR-WIN-46** Popup, dialog và menu có bề rộng cố định, không co theo cửa sổ. Chiều cao tối đa bằng chiều cao cửa sổ trừ 48 (lề trên và dưới); nội dung cao hơn thì cuộn bên trong, hàng nút cuối luôn thấy. Màn onboarding làm như vậy với cột giữa: cột giữ bề rộng, nội dung cuộn bên trong (ADR-0039, #110).
Truy về: NT-WIN-10

**FR-WIN-47** Màn chính không có ngưỡng theo chiều cao: cửa sổ thấp thì header của body giữ nguyên, danh sách bên dưới cuộn (ADR-0039, #110).
Truy về: NT-WIN-10

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-WIN-01 | FR-WIN-01, 02, 03 |
| NT-WIN-02 | FR-WIN-04, 05, 06, 07 |
| NT-WIN-03 | FR-WIN-06, 08, 09, 10 |
| NT-WIN-04 | FR-WIN-11, 12, 13, 14, 15 |
| NT-WIN-05 | FR-WIN-16, 17, 18, 19, 20, 21, 22, 23, 24, 31 |
| NT-WIN-06 | FR-WIN-25, 26, 27, 28, 29, 30, 31 |
| NT-WIN-07 | FR-WIN-25, 33, 34 |
| NT-WIN-08 | FR-WIN-23, 35, 36, 37, 38, 39, 40, 41 |
| NT-WIN-09 | FR-WIN-32 |
| NT-WIN-10 | FR-WIN-42, 43, 44, 45, 46, 47 |

## 7. Điểm suy ra khi viết

Điểm 1–24 đã duyệt theo đề xuất ở #68. Điểm 25–33 (cửa sổ hẹp, nguồn #110 và ADR-0039): mọi điểm đã duyệt 15/12/2026 ở #148; điểm 25 khác câu nguồn, người dùng chọn theo đề xuất.

### Khác câu nguồn, cần quyết

25. **Thanh trái đang bị tự thu: bấm icon mục thì đổi màn, không mở dạng phủ.** Nguồn (#110, ADR-0039) ghi "bấm icon trên một thanh đang bị tự thu thì thanh mở dạng phủ". Áp nguyên câu cho thanh trái thì bấm icon Bảng trên dải không sang Bảng mà chỉ mở thanh phủ, phải bấm thêm lần nữa; khác hẳn dải do người dùng tự thu, nơi bấm icon là đổi màn. **Đề xuất:** icon mục trên dải thanh trái luôn đổi màn; chỉ nút mở rộng của thanh trái đang bị tự thu mới mở thanh trái dạng phủ; chọn một mục trên thanh phủ thì đổi màn và thanh thu lại. Thanh bên theo đúng câu nguồn. Người dùng chốt ở #148 theo đề xuất (FR-WIN-44).

### Điểm 1–24

Comment kết quả #20 ghi không có điểm suy ra từ phiên grilling; mọi điểm dưới đây phát sinh khi viết file này. Mỗi điểm ghi câu đề xuất in đậm và FR chứa nó. Điểm phát sinh ở nhóm Agent (lượt bị ngắt khi thoát hẳn) ghi ở [`agent.md`](agent.md) mục 7, điểm 50–52.

### Khác câu nguồn, đã quyết

Hai điểm dưới đây khác câu nguồn của #20; người dùng duyệt theo đề xuất ở #68, FR đã viết theo đề xuất.

1. **Kích thước nhỏ nhất ở tỉ lệ hiển thị cao.** #20 chốt "nhỏ nhất 960×600 (đơn vị logic)". Màn hình 1920×1080 ở tỉ lệ 175% chỉ có khoảng 1097×617 đơn vị logic, trừ taskbar 48 còn 1097×569; ở 200% còn 960×492. Cửa sổ 960×600 khi đó cao hơn vùng làm việc, mà A11Y-04 đòi giao diện không vỡ tới 200%. **Đề xuất:** nhỏ nhất là 960×600, hoặc bằng vùng làm việc của màn hình đang chứa cửa sổ nếu vùng đó nhỏ hơn; giao diện không vỡ ở kích thước đó. TC-WIN-11 bước 4 kiểm ở 200% (FR-WIN-13).
2. **Alt+F4 và Alt+Space làm phím tắt toàn cục.** Luật hợp lệ của #20 ("có Ctrl hoặc Alt… cộng chữ, số, F1–F12 hoặc Space") nhận cả Alt+F4 và Alt+Space. Đặt Alt+F4 làm phím Thêm việc nhanh thì Alt+F4 ở cửa sổ app vừa là chạy nền (FR-WIN-04) vừa mở Thêm việc nhanh (FR-WIN-16), và mọi app khác mất phím đóng cửa sổ; Alt+Space thì mất menu hệ thống (FR-WIN-15). Tương tự, luật nhận Ctrl+Z, Ctrl+F, Ctrl+D, Ctrl+1 đến Ctrl+5 của bảng phím trong app ([`viec.md`](viec.md) mục 3.14): đặt làm phím toàn cục thì phím trong app mất tác dụng; ADR-0014 cũng nêu lý do này khi bỏ Ctrl+T ("phím toàn cục chiếm phím đó ở mọi app"). **Đề xuất:** ô phím không nhận Alt+F4, Alt+Space và các tổ hợp đã có trong bảng phím trong app, như tổ hợp không hợp lệ. Các tổ hợp khác (kể cả Ctrl+C) theo đúng luật nguồn; người dùng tự đổi lại nếu chọn nhầm (FR-WIN-27).

### Mở app và khay

3. **Về Hôm nay khi mở bằng tay.** #20 ghi "mở bằng tay hay mở lần hai: cửa sổ lên trước, ở Hôm nay" và "khay: đang mở thì chỉ đưa lên trước". **Đề xuất:** menu Start, shortcut, mở lần hai luôn về Hôm nay, kể cả khi cửa sổ đang hiện ở màn khác, như bấm mục Hôm nay ở thanh trái: chuỗi popup đang mở đóng, nội dung đang viết trong popup Thêm việc của cửa sổ app mất, timer vẫn chạy. Bấm trái khay và `Mở Snow Rise`: cửa sổ đang ẩn thì về Hôm nay (PRD mục 5.4); đang hiện hay thu nhỏ thì chỉ khôi phục và đưa lên trước, giữ màn đang xem. Phương án khác: mọi cách mở đều giữ màn đang xem khi cửa sổ đang hiện. Dòng "Mở app những lần sau" ở PRD mục 5.4 đã sửa theo cách đọc này (FR-WIN-02, 09). Sửa ở #79: "Hôm nay" ở điểm này nay là màn mở app, chọn ở Cài đặt › Chung, mặc định Hôm nay (#74, FR-CD-08).
4. **Ô "Chạy Snow Rise" được chọn sẵn.** Cài đè lên bản đã có hồ sơ (UPD-03) thì app mở ở màn mở app (mặc định Hôm nay, #74), không vào onboarding. App chạy từ installer là mở bằng tay, nên có cửa sổ (FR-WIN-03).
5. **Mục Đóng ở menu hệ thống** (bấm chuột phải vùng trống của header, hay Alt+Space) như × và Alt+F4: chạy nền (FR-WIN-04).
6. **Bấm đúp icon khay** cho cùng kết quả với bấm một lần, không bật tắt cửa sổ (FR-WIN-09).

### Cửa sổ app

7. **1280×800 là đơn vị logic như 960×600; "giữa màn hình" là giữa vùng làm việc** (không tính taskbar). Chiều nào của vùng làm việc nhỏ hơn 1280×800 thì chiều đó bằng vùng làm việc, không nhỏ hơn 960×600; vùng làm việc nhỏ hơn cả 960×600 thì theo điểm 1 (FR-WIN-11).
8. **Nhớ vị trí:** trạng thái thu nhỏ không được nhớ, mở lại thì cửa sổ không thu nhỏ. Vị trí đã lưu nằm ngoài mọi màn hình hiện có (đổi độ phân giải, đổi thứ tự màn hình) xử lý như màn hình không còn. Kích thước đã lưu lớn hơn vùng làm việc (vd. sau khi hạ độ phân giải) thì chiều đó bằng vùng làm việc, không nhỏ hơn 960×600; cửa sổ nằm một phần ngoài vùng làm việc thì được đẩy vào trong (FR-WIN-12).
9. **□ thành biểu tượng khôi phục khi đang phóng to; kéo mép, góc để đổi kích thước; Win+mũi tên snap như mọi cửa sổ.** #20 chỉ liệt kê kéo, bấm đúp, kéo lên mép trên, Snap Layouts, menu hệ thống (FR-WIN-14, 15).

### Thêm việc nhanh

10. **Cửa sổ Thêm việc nhanh không có trong Alt+Tab**, như không có ở taskbar; Alt+Tab sang cửa sổ khác là bấm ra ngoài (FR-WIN-17, 20).
11. **Bấm phím khi đang hỏi "Bỏ việc đang viết?"**: câu hỏi đóng như chọn không bỏ, nội dung giữ, con trỏ về ô tiêu đề (FR-WIN-19).
12. **Nội dung giữ gồm tiêu đề và mọi chip đã đổi**, chỉ trong bộ nhớ, nên mất khi thoát hẳn như #20 chốt. **Ctrl+Enter** lưu rồi cửa sổ ở lại với popup trống, chip Ngày giữ, như popup Thêm việc trong app (FR-WIN-20, 21).
13. **Dropdown không bị cắt:** cửa sổ đủ lớn hay dropdown là một cửa sổ con, cách làm chốt ở milestone code (FR-WIN-22).

### Phím tắt toàn cục

14. **Bấm ra ngoài ô phím khi ô đang chờ là huỷ, như Esc.** Trong lúc ô chờ, hai phím toàn cục của app tạm không có tác dụng, không thì nhấn Ctrl+Alt+N vào ô Thêm việc nhanh sẽ mở cửa sổ Thêm việc nhanh. Nhấn đúng phím đang có của ô thì ô giữ nguyên, không báo trùng (FR-WIN-26).
15. **Dòng đỏ của một lần đổi** mất khi đổi được phím hay khi rời Cài đặt › Windows; dòng đỏ do phím bị chiếm lúc khởi động ở lại tới khi đăng ký lại được hay người dùng đổi phím. Phím Windows giữ riêng (Windows từ chối đăng ký) cũng báo "đang được phần mềm khác dùng" (FR-WIN-28, 30).
16. **Không có nút về mặc định**, cùng tinh thần "không có nút tắt hay xoá phím" của #20 (FR-WIN-29).
17. **"Dòng chạy gần nhất" của phím bấm giờ** là việc hay subtask có lần chạy kết thúc muộn nhất, kể cả lần kết thúc do tự dừng và lần dưới 5 phút không thành bản ghi (FR-TT-14). App nhớ dòng này riêng (SRS mục 2.2, dòng Timer đang chạy), không suy ra từ bản ghi. Dòng đó không chạy được thì không làm gì, không tìm sang dòng khác. Phím không mở màn Tập trung, khác ▶ trên dòng việc (FR-VIEC-72): #20 chỉ nói "không mở cửa sổ app", nên khi cửa sổ app đang hiện, màn đang xem cũng giữ nguyên. "Chưa xong" xét cả dòng đó và việc của nó: subtask chưa xong của một việc đã xong thì không chạy. Việc ở Drift hay thùng rác thì không làm gì (▶ không có ở Drift, FR-VIEC-72). Việc ở một ngày khác hôm nay thì ▶ xếp nó vào hôm nay, như ▶ trên dòng (FR-VIEC-72). Không làm gì thì không có âm thanh hay báo nào (FR-WIN-32).

### Tự khởi động

18. **"Lần chạy đầu" là lần đầu trên máy** (chưa có cài đặt của máy), nên cài đè không bật lại tự khởi động người dùng đã tắt. Gỡ app thì gỡ đăng ký tự khởi động (dữ liệu vẫn giữ, UPD-04). Windows từ chối bật hay tắt thì công tắc về trạng thái thật, không báo, theo "không dialog" của #20 (FR-WIN-33, 34).

### Cửa sổ widget

19. **40 px và 56 px tính theo đơn vị logic, từ mép vùng làm việc** (taskbar ở mép trên thì widget nằm dưới taskbar); "màn hình chính" là màn hình chính của Windows. Kích thước cố định của widget do design chốt (FR-WIN-36, 37).
20. **Di đúng 4 px rồi nhả là bấm.** Nhấn ở một nút rồi rê thì widget không di chuyển; nhả ngoài nút thì không bấm nút đó (FR-WIN-38).
21. **Nhớ vị trí theo màn hình:** widget hiện trên màn hình của lần thả cuối. Màn hình đó không còn thì về vị trí lần đầu trên màn hình chính, nhưng vị trí đã lưu không bị xoá: cắm lại màn hình thì widget về đó. Widget bị đẩy vào vùng làm việc của màn hình chứa phần lớn widget, kể cả khi đổi độ phân giải làm vị trí đã lưu ra ngoài (FR-WIN-39).
22. **Bấm nút trên widget không lấy focus**, để đang gõ ở app khác hay đang viết trong cửa sổ Thêm việc nhanh mà bấm ⏸ thì không mất chỗ gõ và cửa sổ Thêm việc nhanh không đóng. Ngoại lệ: bấm vào thân widget và ⚙ mở cửa sổ app nên cửa sổ app nhận focus (FR-TT-29). Widget không nhận phím (FR-WIN-40).

### Bổ sung sau review

23. **Alt+F4 khi cửa sổ Thêm việc nhanh có focus** như bấm ra ngoài: đóng, giữ nội dung. #20 không nói tới; theo tinh thần × hay Alt+F4 ở cửa sổ app chỉ ẩn, không làm mất gì (FR-WIN-04) (FR-WIN-20).

24. **Ô phím đang chờ nuốt mọi tổ hợp**, kể cả phím trong app (Ctrl+3 không đổi màn), Alt+F4 (cửa sổ app không ẩn) và Alt+Space (menu hệ thống không mở). Phát sinh khi áp điểm 2, đã duyệt ở #68 (FR-WIN-26).

### Cửa sổ hẹp (đã duyệt ở #148)

26. **Dải icon khoảng 56 (thanh trái) và 48 (thanh bên) là ước lượng** (điểm suy ra của #110). Đo lại khi vẽ component, rồi tính lại hai ngưỡng theo công thức thanh trái + cột mục tiêu + thanh bên + 600; FR-WIN-42 ghi công thức cạnh con số.
27. **Bảng ở khoảng 1170–1300 thu thanh trái dù chưa thật cần** (điểm suy ra của #110): cái giá của ngưỡng chung (FR-WIN-42).
28. **"Dưới 1304" là nhỏ hơn hẳn:** cửa sổ rộng đúng 1304 thì thanh trái không tự thu; đúng 1168 thì thanh bên không tự thu (FR-WIN-42).
29. **Nút mở rộng trên dải đang bị tự thu** mở thanh dạng phủ như bấm icon, không đổi cài đặt; nút thu trên thanh phủ chỉ đóng lớp phủ, như Esc (FR-WIN-44).
30. **Thanh phủ đang mở mà cửa sổ rộng lại qua ngưỡng** thì lớp phủ hết, thanh về trạng thái đã lưu (FR-WIN-43, 44).
31. **Esc đóng lớp trên cùng trước:** popup hay menu đang mở trên thanh phủ thì Esc đóng nó, thanh phủ vẫn mở (FR-WIN-44).
32. **Thoát hẳn khi cửa sổ hẹp rồi mở lại ở cửa sổ rộng** thì thanh theo trạng thái đã lưu, vì tự thu không ghi gì (FR-WIN-43).
33. **Header chừa chỗ khối – □ × cả khi người dùng tự thu thanh bên**, không chỉ khi app tự thu: nguồn ghi "khi thanh bên là dải", không phân biệt lý do (FR-WIN-45).
