# Nhóm Onboarding

Cập nhật: 11/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#76); sửa FR-OB-08, 13, 20, 22, 23 theo #74 (#79); sửa FR-OB-01, 08, 09, 23 theo #23 (#83); sửa câu chữ theo #25 (#99)

Flow, checklist nghiệm thu và FR của Splash, năm màn onboarding (Splash, Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent), lúc tạo hồ sơ, đóng hay thoát giữa chừng, và file ngôn ngữ. Nguồn là comment kết quả grilling ở #22 và [ADR-0029](../../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md) (năm màn, hồ sơ chỉ tạo khi xong); prototype ở nhánh `prototype/onboarding`, file `apps/src/features/onboarding/prototype/onboarding.prototype.html`. Hồ sơ theo SRS CLD-05; cài đặt theo [SRS mục 2.4](../SRS.md#24-cài-đặt); kết nối Google dùng lại [`lich-google.md`](lich-google.md) FR-GC-03 đến 06; dò Claude Code dùng lại [`agent.md`](agent.md) FR-AG-01, 02. Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md) mục **Onboarding**, **Splash**, **Hồ sơ**. Test case: [`tests/onboarding.md`](../tests/onboarding.md).

Cả nhóm là **Bắt buộc**.

Câu chữ, màu và chuyển động trên giao diện trong file này là bản tạm, lấy theo #22 và prototype; design là chốt cuối cho tất cả. Câu chữ đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99. Câu chữ nằm trong file ngôn ngữ (mục 3.10), nên đổi chữ không đổi FR. Tên màn đặt theo mục đích của màn (#76).

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Splash: nội dung, bảng tip, lúc nào có, kéo dài bao lâu, ra đâu | Khởi động lạnh dưới 2 giây: PERF-02, [`tests/chung.md`](../tests/chung.md). Cách mở app (Start, mở lần hai, khay, tự chạy, installer): [`windows.md`](windows.md) FR-WIN-01, 02, 03, 09 |
| Năm màn onboarding, thứ tự, chấm tiến trình, "‹ Quay lại" | Khung cửa sổ app (lần đầu phóng to, ba nút – □ × tự vẽ): [`windows.md`](windows.md) FR-WIN-11 đến 14 |
| Màn Chọn giờ làm việc: thanh trượt, giá trị chọn sẵn, card Thời gian lập kế hoạch mỗi ngày; lưu thành giờ làm và giờ Nhắc đầu ngày | Giờ làm, lịch làm việc dùng ra sao: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-02. Sửa ở Cài đặt › Lịch: [`cai-dat.md`](cai-dat.md) FR-CD-10 đến 12. Nhắc đầu ngày báo lúc nào, Nhắc cuối ngày suy ra từ giờ làm: [`thong-bao.md`](thong-bao.md) FR-TB-08, 38 |
| Màn Kết nối lịch: kết nối Google trong onboarding, phần ghi lúc tạo hồ sơ | Luồng OAuth, scope, token, thiếu quyền, lịch Snow Rise, chọn lịch, kéo sự kiện: [`lich-google.md`](lich-google.md) FR-GC-03 đến 06. Phần kết nối ở Cài đặt › Lịch: FR-GC-02, 07, 14 |
| Màn Kết nối agent: dò Claude Code trong onboarding, Xong, Tiếp tục | Luật dò, tab Agent luôn hiện với khung trò chuyện hay khối hướng dẫn kết nối: [`agent.md`](agent.md) FR-AG-01, 02. Cuộc trống, câu gợi ý: FR-AG-09, 10. Mục Agent trong Cài đặt: [`cai-dat.md`](cai-dat.md) FR-CD-14 |
| Tạo hồ sơ, hai channel và cài đặt của hồ sơ khi xong onboarding | Màu channel, bảng 12 màu: [`viec.md`](viec.md) FR-VIEC-74. Mặc định của Cài đặt › Thông báo: [`thong-bao.md`](thong-bao.md) FR-TB-32 đến 36 |
| Đóng, thoát hẳn giữa chừng; cài đè, cài lại | Chạy nền, khay, thoát hẳn: [`windows.md`](windows.md) FR-WIN-04, 06, 07, 09. Phím tắt toàn cục khi chưa xong onboarding: FR-WIN-24. Tự khởi động: FR-WIN-33. Cài đè, gỡ app: UPD-03, UPD-04 |
| File ngôn ngữ `vi`, `en`; script kiểm khoá | Luật câu chữ và tên hiển thị tiếng Việt: `design/.rules/UX-WRITING.md` (#25) |
| | Khung Cài đặt, mục Lịch, mục Agent, Giao diện và Màn mở app ở mục Chung, đổi timezone: [`cai-dat.md`](cai-dat.md) |
| Chỗ của link "Khôi phục từ bản sao lưu" trên màn Giới thiệu | Link làm gì (hộp chọn file, kiểm file, hồ sơ lấy theo file, đường tạo hồ sơ thứ hai): [`du-lieu.md`](du-lieu.md) FR-DL-26, 27. Màn Khôi phục dữ liệu khi DB hỏng: FR-DL-22 đến 25 |

## 2. Bố cục

Mọi màn nằm trong cửa sổ app như mọi màn khác (FR-WIN-11 đến 14), không có thanh điều hướng trái và thanh bên phải. Nội dung là một cột ở giữa cửa sổ. Ba nút – □ × tự vẽ ở góc phải trên.

**Splash**

```
┌──────────────────────────────────────────────────── – □ × ┐
│                                                           │
│                          ╲ │ ╱                            │
│                         ─  ✳  ─      bông tuyết sáu mũi   │
│                          ╱ │ ╲       tên, chạy lặp        │
│                                                           │
│                        Snow Rise                          │
│                                                           │
│                                                           │
│        Nhấn Ctrl+Alt+N để thêm việc từ bất cứ đâu.        │  tip ngẫu nhiên
└───────────────────────────────────────────────────────────┘
```

**Giới thiệu**

```
┌──────────────────────────────────────────────────── – □ × ┐
│                   Snow Rise xin chào                      │
│       Đồng hành cùng bạn lên kế hoạch và theo dõi         │
│                công việc mỗi ngày.                        │
│                                                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │ ☀           │  │ ◎           │  │ ✦           │        │  cả ba gray; hover:
│  │ Xây dựng    │  │ Tập trung   │  │ Agent đồng  │        │  card đó chuyển động,
│  │             │  │             │  │             │        │  đổi sang màu
│  │ thói quen…  │  │ mục tiêu…   │  │ hành…       │        │
│  │ mô tả       │  │ mô tả       │  │ mô tả       │        │
│  └─────────────┘  └─────────────┘  └─────────────┘        │
│                                                           │
│                    [ Bắt đầu nào ]                        │  nút brand
│              Khôi phục từ bản sao lưu                     │  link (du-lieu.md)
│                       ● ○ ○ ○                             │
└───────────────────────────────────────────────────────────┘
```

**Chọn giờ làm việc**

```
┌──────────────────────────────────────────────────── – □ × ┐
│            Thời gian tập trung cho công việc?             │
│                                                           │
│                     08:00 – 18:00                         │  số lớn, tnum
│                                                           │
│   ───────────●━━━━━━━━━━━━━━━━━━━━━━━━━━━●──────────      │  thanh trượt hai đầu
│   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |    │  thang đo, khoảng đã
│   00       03       06       09       12       15  …  24  │  chọn sáng lên
│                                                           │
│   ┌───────────────────────────────────────────────────┐   │
│   │ Thời gian lập kế hoạch mỗi ngày      [ 07:00 ▾ ]  │   │  card, dropdown giờ
│   └───────────────────────────────────────────────────┘   │
│                                                           │
│              [ ‹ Quay lại ]   [ Tiếp tục ]                │
│                       ○ ● ○ ○                             │
└───────────────────────────────────────────────────────────┘
```

**Kết nối lịch**

```
┌──────────────────────────────────────────────────── – □ × ┐
│               Kết nối với lịch của bạn                    │
│   Thấy lịch họp ngay cạnh việc, và xem kế hoạch của bạn   │
│                  trên điện thoại.                         │
│                                                           │
│   ┌───────────────────────────────────────────────────┐   │
│   │ ▦  Google Calendar     [ Kết nối Google Calendar ] │   │  chưa kết nối
│   │ ▦  ◌ Đang chờ trình duyệt…                [ Huỷ ] │   │  đang chờ
│   │ ▦  ✓ ban@gmail.com                                │   │  đã kết nối
│   │ ▦  Thiếu quyền truy cập lịch          [ Thử lại ] │   │  thiếu quyền
│   └───────────────────────────────────────────────────┘   │  (một dòng mỗi lúc)
│                                                           │
│              [ ‹ Quay lại ]   [ Tiếp tục ]                │  mọi trạng thái
│                       ○ ○ ● ○                             │
└───────────────────────────────────────────────────────────┘
```

**Kết nối agent**

```
┌──────────────────────────────────────────────────── – □ × ┐
│               Kết nối với agent của bạn                   │
│   Snow Rise dùng Claude Code trên máy bạn để cùng bạn     │
│                      xếp ngày.                            │
│                                                           │
│   ┌───────────────────────────────────────────────────┐   │
│   │ ◌ Đang tìm Claude Code…                           │   │  đang dò
│   │ ✓ Đã tìm thấy Claude Code                         │   │  đạt
│   │ Chưa cài Claude Code                              │   │  không đạt
│   │ Cách cài                      [ Kiểm tra lại ]    │   │
│   └───────────────────────────────────────────────────┘   │
│                                                           │
│   đang dò:   [ ‹ Quay lại ]  [ Tiếp tục ]                 │
│   đạt:       [ ‹ Quay lại ]  [ Xong ]                     │
│   không đạt: [ ‹ Quay lại ]  [ Tiếp tục ]                 │
│                       ○ ○ ○ ●                             │
└───────────────────────────────────────────────────────────┘
```

## 3. Flow

### 3.1 Khi nào chạy

Nguồn: #22, ADR-0029, SRS CLD-05.

1. App khởi động có mở cửa sổ thì hiện Splash (mục 3.3).
2. Splash xong: DB hỏng thì vào màn Khôi phục dữ liệu ([`du-lieu.md`](du-lieu.md) FR-DL-22); chưa có hồ sơ thì vào màn Giới thiệu; đã có hồ sơ thì vào màn mở app, mặc định Hôm nay ([`cai-dat.md`](cai-dat.md) FR-CD-08).
3. Onboarding gồm năm màn theo thứ tự Splash, Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent; Splash còn có ở mọi lần khởi động có mở cửa sổ, không riêng onboarding. Bấm Xong hay Tiếp tục ở màn Kết nối agent thì app tạo hồ sơ (mục 3.8) và vào Hôm nay. Khôi phục từ bản sao lưu ở màn Giới thiệu thì hồ sơ lấy theo file, app bỏ qua các màn còn lại và vào màn mở app (FR-DL-27, #23).
4. Có hồ sơ là đã xong onboarding: chỉ khi chưa có dữ liệu (chưa có hồ sơ) thì onboarding mới chạy. Dữ liệu đã có hồ sơ (cài đè UPD-03, gỡ rồi cài lại khi dữ liệu còn UPD-04) thì không chạy onboarding.

### 3.2 Khung chung

Nguồn: #22, ADR-0029.

- Cửa sổ app bình thường, như mọi màn (FR-WIN-11 đến 14): lần đầu phóng to mà vẫn thấy taskbar, không phải toàn màn hình; ba nút – □ × tự vẽ. Không có thanh điều hướng trái, không có thanh bên phải.
- Sáng hay tối theo Windows.
- Bốn chấm tiến trình ở đáy màn Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent; chấm của màn đang xem đậm. Chấm chỉ để xem, không bấm được (điểm 13). Splash không có chấm.
- Màn Chọn giờ làm việc, Kết nối lịch, Kết nối agent có "‹ Quay lại" về màn trước. Màn Giới thiệu không có.
- Không có nút bỏ qua cả onboarding (điểm 3). Bước không bắt buộc (Kết nối lịch, Kết nối agent) đi tiếp bằng "Tiếp tục", không có nút "Bỏ qua" (điểm 17).
- Đi tới, quay lại giữa các màn thì lựa chọn còn nguyên: khoảng giờ làm, trạng thái kết nối Google (điểm 11).
- Phím tắt trong app (bảng ở [`viec.md`](viec.md) mục 3.14, vd. Ctrl+1 đến 5, N, F, ?, Ctrl+F, Ctrl+Z) không có tác dụng ở Splash và onboarding; Tab, Enter, Space, ←/→ vẫn điều khiển nút và thanh trượt (điểm 12). Phím tắt toàn cục và menu khay theo FR-WIN-24, 09 (mục 3.9).

### 3.3 Splash

Nguồn: #22, ADR-0029, PERF-02.

- Logo bông tuyết sáu mũi tên chạy lặp: mỗi mũi tên đi vào tâm rồi ra. Dưới logo là chữ "Snow Rise", không có "xin chào". Đáy màn là một tip.
- Tip lấy từ một bảng tip trong DB, chọn ngẫu nhiên mỗi lần (điểm 2). Bảng tip là dữ liệu của app, không thuộc hồ sơ, không vào file xuất; có sẵn từ lần chạy đầu, trước khi có hồ sơ. Thêm, sửa, xoá tip là sửa bảng trong DB, không sửa code; app không có màn chỉnh tip. Bộ có sẵn gồm 6 tip:
  1. "Nhấn Ctrl+Alt+N để thêm việc từ bất cứ đâu."
  2. "Việc chưa xong sẽ nhẹ nhàng sang hôm sau."
  3. "Kéo một việc vào lịch để giữ giờ cho nó."
  4. "Mỗi channel là một mảng trong đời bạn."
  5. "Việc chưa cần làm ngay cứ để vào Lưu trữ."
  6. "Đặt mục tiêu tuần để biết việc nào quan trọng nhất."
- Không có chấm tiến trình, không có nút.
- Windows bật giảm hiệu ứng động thì logo đứng yên (A11Y-03).

**Lúc nào có:**

| Cách mở | Splash |
|---|---|
| Mở bằng tay khi app chưa chạy: menu Start, shortcut, ô "Chạy Snow Rise" của installer | Có, ở mọi lần, không riêng lần đầu |
| Windows khởi động, app tự chạy (FR-WIN-01) | Không: không có cửa sổ |
| Mở lần hai khi app đang chạy, bấm icon hay mục khay, phím tắt toàn cục | Không: app không khởi động lại (điểm 1) |

**Kéo dài:** đúng thời gian app tải, không chờ thêm để đọc tip. Tải xong là sang màn kế (mục 3.1). Thời gian này nằm trong 2 giây của PERF-02.

### 3.4 Màn Giới thiệu

Nguồn: #22, ADR-0029; câu dẫn và mô tả card theo prototype (điểm 10).

- Tiêu đề "Snow Rise xin chào" (không chấm than, #25). Câu dẫn "Đồng hành cùng bạn lên kế hoạch và theo dõi công việc mỗi ngày." (app không xưng; người dùng chốt ở #99)
- Ba card, mỗi card một icon, một tiêu đề, một câu mô tả:

| Icon | Tiêu đề | Mô tả (bản tạm) |
|---|---|---|
| Mặt trời | Xây dựng thói quen lập kế hoạch mỗi ngày | Mỗi sáng chọn vài việc vừa sức cho hôm nay. Việc chưa xong nhẹ nhàng sang hôm sau. |
| Đích | Tập trung mục tiêu và đánh giá hiệu quả | Mục tiêu đứng đầu ngày. So kế hoạch với thực tế để biết thời gian đã đi đâu. |
| Lấp lánh | Agent đồng hành hỗ trợ triển khai | Trò chuyện để xếp ngày, dời việc, dọn Lưu trữ. Agent nhớ thói quen của bạn. |

- Ba card ban đầu cùng màu gray. Hover một card thì card đó chạy animation: chuyển động và đổi từ gray sang màu; rời chuột thì về gray. Hai card còn lại giữ gray. Màu và kiểu chuyển động chốt trên design. Windows bật giảm hiệu ứng động thì card đổi màu ngay, không chuyển động (A11Y-03). Card không bấm được (điểm 13).
- Nút brand "Bắt đầu nào" sang màn Chọn giờ làm việc.
- Dưới nút là link "Khôi phục từ bản sao lưu", cho máy mới: mở hộp chọn file ở thư mục sao lưu mặc định; file hợp lệ thì hồ sơ lấy theo file, bỏ qua các màn còn lại ([`du-lieu.md`](du-lieu.md) mục 3.9, ghi chú 08/12/2026 ở ADR-0029, #23).

### 3.5 Màn Chọn giờ làm việc

Nguồn: #22, ADR-0029, #16.

1. Tiêu đề "Thời gian tập trung cho công việc?". Không có dòng chữ dưới thanh trượt.
2. Số lớn "08:00 – 18:00" (chữ số đều nhau, tnum) phía trên một thanh trượt hai đầu từ 00:00 tới 24:00, bước 15 phút. Chọn sẵn 08:00–18:00.
3. Dưới thanh là thang đo giờ; vạch và nhãn nằm trong khoảng đã chọn sáng lên (DESIGN-TOKEN `border-selected`). Số lớn và thang đo đổi ngay khi kéo.
4. **Luật của thanh:**
   - hai đầu không vượt qua nhau; khoảng ngắn nhất 15 phút. Đầu trái chạy trong 00:00–23:45, đầu phải trong 00:15–24:00;
   - kéo một đầu, hoặc bấm vào thanh thì đầu gần chỗ bấm hơn nhảy tới nấc gần nhất (điểm 14);
   - bàn phím: Tab tới từng đầu, ← lùi 15 phút, → tiến 15 phút; tới giới hạn thì đứng yên (điểm 4).
5. Dưới thang đo là card "Thời gian lập kế hoạch mỗi ngày" có một dropdown giờ chẵn từ 00:00 tới 23:00 (24 giá trị), chọn sẵn 07:00 (điểm 25).
6. "‹ Quay lại" về màn Giới thiệu; "Tiếp tục" sang màn Kết nối lịch.

**Lưu:** khi hồ sơ được tạo (mục 3.8):

- khoảng trên thanh thành giờ làm, áp cho mọi ngày (không có giờ làm riêng từng ngày, #74). Sửa sau ở Cài đặt › Lịch (FR-CD-10 đến 12). Giờ Nhắc cuối ngày suy ra từ đây với mức mặc định (FR-TB-38): chọn 08:00–18:00 thì nhắc 17:45;
- giờ ở card thành giờ Nhắc đầu ngày: mỗi ngày làm việc nhắc đúng giờ đó, không tính theo giờ làm (FR-TB-08). Sửa sau ở Cài đặt › Thông báo (FR-TB-33).

**Ngày làm việc không hỏi:** lịch làm việc cố định Thứ Hai–Thứ Sáu, không sửa được ở bản 1.0, kể cả trong Cài đặt (ADR-0029, ghi chú 08/12/2026; #74).

### 3.6 Màn Kết nối lịch

Nguồn: #22, ADR-0029, #19.

- Tiêu đề "Kết nối với lịch của bạn". Câu dẫn "Thấy lịch họp ngay cạnh việc, và xem kế hoạch của bạn trên điện thoại."
- Một khung kết nối có icon lịch và một trong bốn trạng thái. Không có dòng chữ giải thích dưới trạng thái (điểm 15).

| Trạng thái | Trong khung |
|---|---|
| Chưa kết nối | "Google Calendar", nút "Kết nối Google Calendar" |
| Đang chờ trình duyệt | "Đang chờ trình duyệt…" kèm Huỷ |
| Đã kết nối | ✓ và tên tài khoản (tên lịch chính, FR-GC-04) |
| Thiếu quyền | "Thiếu quyền truy cập lịch" kèm "Thử lại" |

- Dưới khung, ở mọi trạng thái, có "‹ Quay lại" và "Tiếp tục". Bước này không bắt buộc, nên không có nút "Bỏ qua" (điểm 17).

1. Bấm "Kết nối Google Calendar": luồng như FR-GC-03. App mở trình duyệt mặc định tới trang của Google; khung ghi "Đang chờ trình duyệt…" kèm Huỷ, không giới hạn thời gian.
2. Huỷ, từ chối trên trang của Google, đổi mã thất bại: về chưa kết nối, không kèm chữ nào (điểm 5). Chỉ đóng tab trình duyệt thì app vẫn chờ, như FR-GC-03.
3. Thành công đủ ba scope: ✓ và tên tài khoản. Không hiện danh sách lịch, không có "Đồng bộ ngay", "Ngắt kết nối" (điểm 16). Lịch được chọn theo cờ `selected` (FR-GC-06), đổi ở Cài đặt › Lịch.
4. Thiếu scope: "Thiếu quyền truy cập lịch" kèm "Thử lại" (FR-GC-05). "Thử lại" chạy lại bước 1, xin lại đủ ba scope như "Kết nối lại".
5. Rời màn ("‹ Quay lại", "Tiếp tục") khi đang chờ trình duyệt thì như bấm Huỷ (điểm 17).
6. "Tiếp tục" sang màn Kết nối agent, dù đã kết nối hay chưa.

**Trước khi có hồ sơ** (ADR-0029, điểm 6):

- Kết nối xong thì app lưu ngay phần của máy: token trong Credential Manager, tài khoản và trạng thái kết nối trong cài đặt của máy (SRS mục 2.4).
- Phần của hồ sơ chưa được ghi: app chưa tạo lịch Snow Rise, chưa lưu ID của nó, chưa lưu lịch được chọn, chưa kéo sự kiện. Những việc đó làm lúc hồ sơ được tạo (mục 3.8).
- Vì phần của máy đã lưu, thoát hẳn rồi mở lại thì màn Kết nối lịch hiện trạng thái đã lưu: đã kết nối, hay thiếu quyền (điểm 7).

### 3.7 Màn Kết nối agent

Nguồn: #22, ADR-0029, #18.

1. Tiêu đề "Kết nối với agent của bạn". Câu dẫn "Snow Rise dùng Claude Code trên máy bạn để cùng bạn xếp ngày."
2. Vào màn từ màn Kết nối lịch thì app tự dò Claude Code theo luật của FR-AG-01: khung ghi "Đang tìm Claude Code…". Lúc dò có "‹ Quay lại" và "Tiếp tục" (điểm 22).
3. Không có nút "Kết nối": app không lưu kết nối nào với Claude Code (SRS mục 2.4).
4. **Đạt** (đã cài, đã đăng nhập, phiên bản không cũ hơn tối thiểu): ✓ "Đã tìm thấy Claude Code"; nút "‹ Quay lại", "Xong".
5. **Không đạt:** một dòng nói lý do, không có chữ giải thích thêm:

| Lý do | Dòng | Link "Cách cài" |
|---|---|---|
| Không tìm thấy lệnh `claude` | Chưa cài Claude Code | Có |
| Chưa đăng nhập | Chưa đăng nhập Claude Code | Không |
| Phiên bản cũ hơn tối thiểu | Cần cập nhật Claude Code | Có |

   - "Cách cài" mở trang hướng dẫn cài Claude Code trong trình duyệt mặc định; màn Kết nối agent giữ nguyên.
   - Trong khung có "Kiểm tra lại": dò lại, khung về "Đang tìm Claude Code…".
   - Nút dưới khung: "‹ Quay lại", "Tiếp tục".
6. "‹ Quay lại" về màn Kết nối lịch. Quay lại rồi vào lại thì dò lại (điểm 8).
7. Lần dò ở màn này là một lần dò của FR-AG-01, nên áp luật của FR-AG-02: tab Agent luôn hiện, là khung trò chuyện nếu lần dò gần nhất đạt, là khối hướng dẫn kết nối nếu chưa đạt (#74). Lần dò không gửi dữ liệu của app ra khỏi máy. Mở lại cửa sổ đang ẩn không phải "mở app" của FR-AG-01, vì app không khởi động lại.

**Xong** (chỉ có khi dò đạt):

1. App tạo hồ sơ (mục 3.8).
2. Cửa sổ vào Hôm nay; thanh bên mở ở tab Agent, một cuộc trống mới.
3. Cuộc trống có các câu gợi ý của FR-AG-10, trong đó "Lập kế hoạch hôm nay" thay bằng "Lập kế hoạch hôm nay cùng mình" (điểm 18). Chưa có gì được gửi: chỉ khi người dùng bấm câu gợi ý (gửi đúng câu đó như FR-AG-10) hay tự gõ rồi gửi thì lượt mới chạy (PRIV-02).
4. Cuộc trống theo FR-AG-09: chưa vào danh sách cho tới tin đầu tiên.

**Tiếp tục** (lúc đang dò hay dò không đạt): app tạo hồ sơ rồi vào Hôm nay như thường, không mở tab Agent. Tab Agent vẫn hiện ở thanh bên; nó là khung trò chuyện hay khối hướng dẫn kết nối theo lần dò gần nhất (FR-AG-02), không theo việc bấm Tiếp tục. Bấm lúc đang dò thì lần dò vẫn chạy xong và kết quả áp theo FR-AG-02 (điểm 22, #74).

### 3.8 Tạo hồ sơ

Nguồn: #22, ADR-0029, SRS CLD-05.

Bấm Xong hay Tiếp tục ở màn Kết nối agent thì app tạo, trong một lần ghi:

1. Hồ sơ mang UUID.
2. Hai channel theo thứ tự: "Công việc" màu orange (Cam, màu gần brand nhất trong bảng 12 màu), "Cá nhân" màu gray (điểm 9). Channel mới sau đó nhận màu theo thứ tự cấp màu của FR-VIEC-74.
3. Cài đặt của hồ sơ:
   - timezone theo Windows (CLD-03);
   - lịch làm việc Thứ Hai–Thứ Sáu;
   - giờ làm là khoảng chọn ở màn Chọn giờ làm việc, áp cho mọi ngày;
   - giờ Nhắc đầu ngày là giờ chọn ở card Thời gian lập kế hoạch mỗi ngày; phần còn lại của Cài đặt › Thông báo theo mặc định FR-TB-32 đến 36.
4. Google Calendar đang ở trạng thái đã kết nối thì app làm phần còn lại của FR-GC-06: chọn lịch theo cờ `selected`, tạo lịch phụ "Snow Rise", lưu ID của nó, kéo sự kiện của các lịch được chọn. Đang thiếu quyền thì không làm gì cho tới khi kết nối lại và cấp đủ (FR-GC-05).

Trước lúc đó không có hồ sơ, channel hay cài đặt của hồ sơ nào trong DB.

Đường tạo hồ sơ thứ hai là khôi phục từ bản sao lưu ở màn Giới thiệu: hồ sơ, kể cả UUID, lấy theo file; app không tạo hai channel và cài đặt ở trên (CLD-05, [`du-lieu.md`](du-lieu.md) FR-DL-27, #23).

Có hồ sơ bằng đường nào thì app cũng sao lưu ngay, nếu hôm nay chưa có bản tự động ([`du-lieu.md`](du-lieu.md) FR-DL-03, #83).

**Nhắc khi chưa có hồ sơ:** chưa có hồ sơ thì không có cài đặt nhắc, nên không có lời nhắc nào. Giờ nhắc đã qua lúc hồ sơ được tạo thì hôm đó không nhắc, không nhắc bù (FR-TB-05, 31) (điểm 19). Ví dụ: xong onboarding lúc 10:00 với giờ lập kế hoạch 07:00 thì không có Nhắc đầu ngày của hôm đó.

### 3.9 Đóng, thoát giữa chừng, cài lại

Nguồn: #22, ADR-0029, #20.

| Lúc chưa có hồ sơ, người dùng | Kết quả |
|---|---|
| Đóng cửa sổ (×, Alt+F4, Đóng ở menu hệ thống) | Cửa sổ ẩn xuống khay, app chạy nền như FR-WIN-04 |
| Mở lại sau khi đóng: bấm icon khay (FR-WIN-09), Start, shortcut, mở lần hai (FR-WIN-02), phím tắt toàn cục hay mục khay `Thêm việc nhanh` (FR-WIN-24) | Cửa sổ hiện ở đúng màn đang làm, còn nguyên lựa chọn; không có Splash. Màn Kết nối agent giữ kết quả dò đang có, không dò lại, vì app không khởi động lại (điểm 20) |
| Thoát hẳn từ menu khay | Lựa chọn mất. Lần mở sau: Splash, rồi Giới thiệu; giờ làm chọn sẵn lại 08:00–18:00. Kết nối Google đã làm (token, cài đặt của máy) vẫn còn, màn Kết nối lịch hiện đã kết nối |
| Khởi động lại Windows, app tự chạy | Chỉ icon khay (FR-WIN-01). Mở cửa sổ sau đó: vào Giới thiệu, không có Splash (điểm 21) |

- Tự khởi động được đăng ký ngay lần chạy đầu, trước khi xong onboarding (FR-WIN-33).
- Cài đè bản mới (UPD-03), hay gỡ rồi cài lại khi thư mục dữ liệu còn (UPD-04): đã có hồ sơ nên Splash xong vào thẳng màn mở app, mặc định Hôm nay (FR-CD-08).

### 3.10 File ngôn ngữ

Nguồn: #22; tổ chức file theo #25, [ADR app 0013](../../../apps/docs/adr/0013-file-ngon-ngu-yaml-theo-man-ten-khai-niem-mot-cho.md), quy ước chi tiết ở [`apps/docs/file-ngon-ngu.md`](../../../apps/docs/file-ngon-ngu.md). Mục đích: sau này sửa chữ hay thêm ngôn ngữ chỉ đụng file ngôn ngữ; người sửa câu chữ không cần đọc code.

- Code chỉ gọi khoá, không viết cứng chữ hiện lên giao diện. Mọi chuỗi giao diện nằm trong file `vi` và `en` cùng bộ khoá, kể cả:
  - Splash (trừ tip, nằm trong bảng tip ở DB, mục 3.3) và năm màn onboarding;
  - toast trong app, thông báo Windows;
  - menu khay, cửa sổ Thêm việc nhanh, widget nổi;
  - câu gợi ý ở tab Agent, lời nhắn tổng kết app tự gửi (FR-TB-15) (điểm 23).
- Chữ agent viết trong cuộc trò chuyện không tính.
- File nguồn là YAML, mỗi màn một file, nằm trong `apps/locales/vi/` và `apps/locales/en/`; hai thư mục có cùng các file và cùng bộ khoá.
- `chung.yaml` giữ tên hiển thị của các khái niệm (nhóm `ten`) và các nút dùng chung. Chuỗi gọi tên khái niệm bằng tham chiếu `$t(ten.…)`, vd. `$t(ten.drift)`, không chép chữ "Lưu trữ" vào từng chuỗi.
- Comment ngay trên chuỗi ở file `vi` ghi ngữ cảnh: chuỗi hiện ở đâu, dài tối đa bao nhiêu.
- Một script build đọc YAML, thay mọi tham chiếu, rồi ghi ra `vi.json`, `en.json` phẳng. App chỉ dùng JSON này, không đọc YAML lúc chạy.
- Thư mục `en` có đủ file và khoá; giá trị chưa cần dịch chuẩn.
- Một script kiểm báo lỗi và liệt kê từng chỗ khi: khoá có ở `vi` mà không có ở `en` hay ngược lại; một `$t(…)` trỏ tới khoá không có; các `$t(…)` tham chiếu vòng lẫn nhau.
- Bản 1.0 không có ô chọn ngôn ngữ, luôn hiện `vi`. Ngày giờ định dạng theo `vi-VN`.

## 4. Checklist nghiệm thu

- [ ] **NT-OB-01** Mỗi lần mở app, thấy logo và một mẹo dùng app trong lúc app tải, không phải chờ thêm; bộ mẹo thêm, sửa được mà không sửa code.
- [ ] **NT-OB-02** Lần đầu mở app, đi qua vài màn ngắn để hiểu app làm gì và thiết lập; quay lại màn trước được mà không mất lựa chọn.
- [ ] **NT-OB-03** Đọc được ba điều Snow Rise giúp mình trước khi bắt đầu.
- [ ] **NT-OB-04** Chọn giờ làm và giờ lập kế hoạch mỗi ngày bằng chuột hay bàn phím; lịch và lời nhắc theo các giờ đó ngay từ ngày đầu.
- [ ] **NT-OB-05** Kết nối Google Calendar ngay trong onboarding, hoặc đi tiếp và làm sau.
- [ ] **NT-OB-06** Biết máy đã sẵn sàng cho agent chưa; chưa thì biết vì sao và cách sửa; sẵn sàng thì bắt đầu lập kế hoạch cùng agent bằng một câu gợi ý.
- [ ] **NT-OB-07** Xong onboarding thì có sẵn hai channel và cài đặt theo lựa chọn của mình.
- [ ] **NT-OB-08** Đóng cửa sổ giữa chừng không mất gì; cài lại hay cập nhật app không phải làm lại onboarding.
- [ ] **NT-OB-09** Thấy mọi chữ của app bằng tiếng Việt, ngày giờ kiểu Việt Nam; đổi chữ hay thêm ngôn ngữ sau này chỉ cần sửa file ngôn ngữ.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Chung

**FR-OB-01** App khởi động có mở cửa sổ mà chưa có hồ sơ thì chạy onboarding: năm màn theo thứ tự Splash, Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent. Splash còn có ở mọi lần khởi động khác có mở cửa sổ (FR-OB-07). Đã có hồ sơ thì không chạy onboarding, kể cả sau khi cài đè (UPD-03) hay gỡ rồi cài lại khi dữ liệu còn (UPD-04). DB hỏng thì sau Splash là màn Khôi phục dữ liệu, không phải onboarding (FR-DL-22) (CLD-05, ADR-0029, #22, #23).
Truy về: NT-OB-02, NT-OB-08

**FR-OB-02** Onboarding nằm trong cửa sổ app như mọi màn (FR-WIN-11 đến 14): không phải toàn màn hình, có ba nút – □ × tự vẽ, không có thanh điều hướng trái và thanh bên phải. Sáng hay tối theo Windows (#22).
Truy về: NT-OB-02

**FR-OB-03** Màn Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent có bốn chấm tiến trình ở đáy, chấm thứ n đậm ở màn thứ n; chấm không bấm được. Splash không có chấm. Màn Chọn giờ làm việc, Kết nối lịch, Kết nối agent có "‹ Quay lại" về màn trước; màn Giới thiệu không có. Không có nút bỏ qua cả onboarding. Đi tới, quay lại giữa các màn thì khoảng giờ làm, giờ lập kế hoạch và trạng thái kết nối Google còn nguyên (#22, #76).
Truy về: NT-OB-02

**FR-OB-04** Ở Splash và onboarding, mọi phím tắt trong app ở bảng [`viec.md`](viec.md) mục 3.14 (vd. Ctrl+1 đến 5, N, F, ?, Ctrl+F, Ctrl+Z) không có tác dụng; Tab, Enter, Space, ←/→ vẫn điều khiển nút và thanh trượt. Phím tắt toàn cục và mục khay `Thêm việc nhanh` mở cửa sổ app ở onboarding như FR-WIN-24 (#22).
Truy về: NT-OB-02

### Splash

**FR-OB-05** Splash có logo bông tuyết sáu mũi tên chạy lặp (mũi tên đi vào tâm rồi ra), chữ "Snow Rise" dưới logo và một tip ở đáy; không có chấm tiến trình, không có nút. Windows bật giảm hiệu ứng động thì logo đứng yên (A11Y-03, #22).
Truy về: NT-OB-01

**FR-OB-06** Tip của Splash lấy từ bảng tip trong DB, chọn ngẫu nhiên mỗi lần trong các tip đang có. Bảng tip là dữ liệu của app, không thuộc hồ sơ, không vào file xuất, có sẵn từ lần chạy đầu; thêm, sửa, xoá tip bằng cách sửa bảng, không sửa code, không có màn chỉnh tip. Bộ có sẵn gồm sáu câu: "Nhấn Ctrl+Alt+N để thêm việc từ bất cứ đâu.", "Việc chưa xong sẽ nhẹ nhàng sang hôm sau.", "Kéo một việc vào lịch để giữ giờ cho nó.", "Mỗi channel là một mảng trong đời bạn.", "Việc chưa cần làm ngay cứ để vào Lưu trữ.", "Đặt mục tiêu tuần để biết việc nào quan trọng nhất." (#22, #76).
Truy về: NT-OB-01

**FR-OB-07** Splash hiện ở mọi lần app khởi động có mở cửa sổ (menu Start, shortcut, ô "Chạy Snow Rise" của installer khi app chưa chạy), không riêng lần đầu, và kéo dài đúng thời gian app tải, không chờ thêm; thời gian này nằm trong 2 giây của PERF-02. Không có Splash khi Windows tự chạy app (không có cửa sổ, FR-WIN-01), khi mở lần hai lúc app đang chạy, khi mở từ khay hay bằng phím tắt toàn cục (ADR-0029, #22).
Truy về: NT-OB-01

**FR-OB-08** Splash xong thì DB hỏng vào màn Khôi phục dữ liệu (FR-DL-22), chưa có hồ sơ vào màn Giới thiệu, đã có hồ sơ vào màn mở app (FR-CD-08, mặc định Hôm nay) (#22, #74, #23).
Truy về: NT-OB-01, NT-OB-02

### Màn Giới thiệu

**FR-OB-09** Màn Giới thiệu có tiêu đề "Snow Rise xin chào", câu dẫn "Đồng hành cùng bạn lên kế hoạch và theo dõi công việc mỗi ngày.", ba card theo thứ tự "Xây dựng thói quen lập kế hoạch mỗi ngày", "Tập trung mục tiêu và đánh giá hiệu quả", "Agent đồng hành hỗ trợ triển khai", mỗi card một icon và một câu mô tả theo mục 3.4, và nút brand "Bắt đầu nào" sang màn Chọn giờ làm việc; dưới nút là link "Khôi phục từ bản sao lưu" (FR-DL-26). Card không bấm được (ADR-0029, #22, #23).
Truy về: NT-OB-03

**FR-OB-10** Ba card ban đầu cùng màu gray. Hover một card thì card đó chạy animation chuyển động và đổi từ gray sang màu; rời chuột thì về gray; hai card còn lại giữ gray. Màu và kiểu chuyển động chốt trên design. Windows bật giảm hiệu ứng động thì card đổi màu ngay, không chuyển động (A11Y-03, #22, #76).
Truy về: NT-OB-03

### Màn Chọn giờ làm việc

**FR-OB-11** Màn Chọn giờ làm việc có tiêu đề "Thời gian tập trung cho công việc?", số lớn dạng "08:00 – 18:00" (tnum), một thanh trượt hai đầu từ 00:00 tới 24:00, bước 15 phút, chọn sẵn 08:00–18:00, và thang đo giờ dưới thanh; vạch và nhãn trong khoảng đã chọn sáng lên. Không có dòng chữ dưới thanh. Có "‹ Quay lại" về màn Giới thiệu và "Tiếp tục" sang màn Kết nối lịch (#22).
Truy về: NT-OB-04

**FR-OB-12** Hai đầu của thanh không vượt qua nhau, khoảng ngắn nhất 15 phút: đầu trái trong 00:00–23:45, đầu phải trong 00:15–24:00. Kéo một đầu, hoặc bấm vào thanh thì đầu gần chỗ bấm hơn tới nấc gần nhất. Mỗi đầu nhận focus bằng Tab; ← lùi, → tiến 15 phút, tới giới hạn thì đứng yên. Số lớn và thang đo đổi ngay theo (A11Y-01, #22).
Truy về: NT-OB-04

**FR-OB-13** Khi hồ sơ được tạo, khoảng đã chọn thành giờ làm, áp cho mọi ngày; lịch làm việc là Thứ Hai–Thứ Sáu, cố định, onboarding không hỏi ngày làm việc và Cài đặt không sửa được. Giờ Nhắc cuối ngày suy ra từ khoảng này theo FR-TB-38; giờ Nhắc đầu ngày lấy từ FR-OB-31. Sửa giờ làm sau ở Cài đặt › Lịch (FR-CD-10 đến 12) (SRS mục 2.4, ADR-0029, #16, #22, #74).
Truy về: NT-OB-04, NT-OB-07

**FR-OB-31** Dưới thang đo của màn Chọn giờ làm việc có card "Thời gian lập kế hoạch mỗi ngày" với một dropdown giờ chẵn từ 00:00 tới 23:00 (24 giá trị), chọn sẵn 07:00; mở và chọn được bằng chuột hay bàn phím. Khi hồ sơ được tạo, giờ đã chọn thành giờ Nhắc đầu ngày (FR-TB-08); sửa sau ở Cài đặt › Thông báo (FR-TB-33) (A11Y-01, #76).
Truy về: NT-OB-04, NT-OB-07

### Màn Kết nối lịch

**FR-OB-14** Màn Kết nối lịch có tiêu đề "Kết nối với lịch của bạn", câu dẫn "Thấy lịch họp ngay cạnh việc, và xem kế hoạch của bạn trên điện thoại." và một khung kết nối có icon lịch ở một trong bốn trạng thái: chưa kết nối ("Google Calendar", nút "Kết nối Google Calendar"), đang chờ trình duyệt ("Đang chờ trình duyệt…" kèm Huỷ), đã kết nối (✓ và tên tài khoản), thiếu quyền ("Thiếu quyền truy cập lịch" kèm "Thử lại"). Không có dòng chữ giải thích dưới trạng thái, không có danh sách lịch, "Đồng bộ ngay" hay "Ngắt kết nối" (#22).
Truy về: NT-OB-05

**FR-OB-15** Bấm "Kết nối Google Calendar" hay "Thử lại" chạy luồng của FR-GC-03 và xin đủ ba scope (FR-GC-04). Huỷ, từ chối trên trang của Google, đổi mã thất bại hay thoát hẳn app trong lúc chờ thì khung về chưa kết nối, không kèm chữ. Thành công đủ scope thì khung thành đã kết nối với tên lịch chính làm tên tài khoản (FR-GC-04). Thiếu scope thì khung thành thiếu quyền như FR-GC-05: app giữ token đã cấp, không tạo lịch Snow Rise, không kéo, không đẩy (#19, #22).
Truy về: NT-OB-05

**FR-OB-16** Dưới khung, ở mọi trạng thái, có "‹ Quay lại" về màn Chọn giờ làm việc và "Tiếp tục" sang màn Kết nối agent; không có nút "Bỏ qua". Rời màn Kết nối lịch bằng "‹ Quay lại" hay "Tiếp tục" khi đang chờ trình duyệt thì như bấm Huỷ (#22, #76).
Truy về: NT-OB-05

**FR-OB-17** Kết nối xong khi chưa có hồ sơ thì app lưu ngay token vào Credential Manager, tài khoản và trạng thái kết nối vào cài đặt của máy, nhưng chưa tạo lịch Snow Rise, chưa lưu lịch được chọn, chưa kéo sự kiện. Mở lại màn Kết nối lịch, kể cả sau khi thoát hẳn, thì khung hiện trạng thái đã lưu (đã kết nối hay thiếu quyền) (SRS mục 2.4, ADR-0029, #22).
Truy về: NT-OB-05

### Màn Kết nối agent

**FR-OB-18** Màn Kết nối agent có tiêu đề "Kết nối với agent của bạn", câu dẫn "Snow Rise dùng Claude Code trên máy bạn để cùng bạn xếp ngày." và một khung dò. Mỗi lần vào màn (từ màn Kết nối lịch) app dò Claude Code theo luật của FR-AG-01; trong lúc dò khung ghi "Đang tìm Claude Code…", nút dưới khung là "‹ Quay lại" và "Tiếp tục". Không có nút "Kết nối". "‹ Quay lại" về màn Kết nối lịch; quay lại rồi vào lại thì dò lại (ADR-0029, #22, #76).
Truy về: NT-OB-06

**FR-OB-19** Dò đạt thì khung ghi ✓ "Đã tìm thấy Claude Code", nút dưới khung là "‹ Quay lại" và "Xong". Không đạt thì khung có đúng một dòng lý do: "Chưa cài Claude Code" (không tìm thấy `claude`), "Chưa đăng nhập Claude Code", "Cần cập nhật Claude Code" (phiên bản cũ hơn tối thiểu); link "Cách cài" khi chưa cài hay cần cập nhật, mở trang hướng dẫn cài Claude Code trong trình duyệt mặc định; nút "Kiểm tra lại" trong khung dò lại; nút dưới khung là "‹ Quay lại" và "Tiếp tục" (#22, #76).
Truy về: NT-OB-06

**FR-OB-20** Lần dò ở màn Kết nối agent là một lần dò của FR-AG-01 và áp theo FR-AG-02: tab Agent luôn hiện, là khung trò chuyện khi lần dò gần nhất đạt, là khối hướng dẫn kết nối khi chưa đạt (#74). Lần dò không gửi dữ liệu của app ra khỏi máy (PRIV-02, #22).
Truy về: NT-OB-06

**FR-OB-21** Bấm Xong thì app tạo hồ sơ (FR-OB-23), cửa sổ vào Hôm nay, thanh bên mở ở tab Agent với một cuộc trống mới. Cuộc trống có các câu gợi ý của FR-AG-10, trong đó "Lập kế hoạch hôm nay" thay bằng "Lập kế hoạch hôm nay cùng mình". App không gửi gì; chỉ khi người dùng bấm câu gợi ý (gửi đúng câu đó như FR-AG-10) hay tự gõ rồi gửi thì lượt mới chạy. Cuộc chưa vào danh sách cho tới tin đầu tiên (FR-AG-09) (PRIV-02, ADR-0029, #22).
Truy về: NT-OB-06

**FR-OB-22** Bấm "Tiếp tục" ở màn Kết nối agent (lúc đang dò hay dò không đạt) thì app tạo hồ sơ (FR-OB-23) và cửa sổ vào Hôm nay như thường, không mở tab Agent. Tab Agent vẫn hiện ở thanh bên; lần dò gần nhất chưa đạt thì tab là khối hướng dẫn kết nối (FR-AG-02), không theo việc bấm Tiếp tục. Bấm lúc đang dò thì lần dò vẫn chạy xong và kết quả áp theo FR-AG-02 (ADR-0029, #22, #74, #76).
Truy về: NT-OB-06

### Tạo hồ sơ

**FR-OB-23** Ngoài đường khôi phục từ bản sao lưu ở màn Giới thiệu (hồ sơ lấy theo file, FR-DL-27), hồ sơ chỉ được tạo khi bấm Xong hay Tiếp tục ở màn Kết nối agent, trong một lần ghi gồm: hồ sơ mang UUID; hai channel theo thứ tự "Công việc" (orange) và "Cá nhân" (gray); channel tạo sau nhận màu theo FR-VIEC-74; cài đặt của hồ sơ gồm timezone theo Windows, lịch làm việc Thứ Hai–Thứ Sáu, giờ làm theo FR-OB-13, Cài đặt › Thông báo theo mặc định FR-TB-32 đến 36. Trước lúc đó DB không có hồ sơ, channel hay cài đặt của hồ sơ nào (CLD-05, ADR-0029, #22).
Truy về: NT-OB-07

**FR-OB-24** Lúc tạo hồ sơ mà Google Calendar đang ở trạng thái đã kết nối thì app làm phần còn lại của FR-GC-06: chọn lịch theo cờ `selected`, tạo lịch phụ "Snow Rise", lưu ID của nó vào cài đặt của hồ sơ, kéo sự kiện của các lịch được chọn. Đang thiếu quyền thì app không làm các việc đó cho tới khi kết nối lại và cấp đủ (FR-GC-05) (ADR-0029, #22).
Truy về: NT-OB-05, NT-OB-07

**FR-OB-25** Chưa có hồ sơ thì app không gửi lời nhắc nào. Giờ nhắc đã qua lúc hồ sơ được tạo thì hôm đó không nhắc, không nhắc bù (FR-TB-05, 31): xong onboarding lúc 10:00 với giờ lập kế hoạch 07:00 thì không có Nhắc đầu ngày hôm đó (#22).
Truy về: NT-OB-04, NT-OB-07

### Đóng, thoát giữa chừng

**FR-OB-26** Chưa có hồ sơ mà đóng cửa sổ (×, Alt+F4, Đóng ở menu hệ thống) thì cửa sổ ẩn xuống khay như FR-WIN-04. Mở lại bằng icon khay (FR-WIN-09), Start, shortcut, mở lần hai (FR-WIN-02), phím tắt toàn cục hay mục khay `Thêm việc nhanh` (FR-WIN-24) thì cửa sổ hiện ở đúng màn đang làm, còn nguyên khoảng giờ làm và trạng thái kết nối Google, không có Splash; ở màn Kết nối agent thì giữ kết quả dò đang có, không dò lại: mở lại cửa sổ đang ẩn không phải lần "mở app" của FR-AG-01 (ADR-0029, #22).
Truy về: NT-OB-08

**FR-OB-27** Chưa có hồ sơ mà thoát hẳn từ menu khay thì lựa chọn mất: lần mở sau có Splash rồi vào màn Giới thiệu, giờ làm chọn sẵn lại 08:00–18:00. Kết nối Google đã làm vẫn còn (FR-OB-17). Windows tự chạy app khi chưa có hồ sơ thì chỉ có icon khay (FR-WIN-01); mở cửa sổ sau đó thì vào màn Giới thiệu, không có Splash. Tự khởi động đã được đăng ký từ lần chạy đầu, trước khi xong onboarding (FR-WIN-33) (ADR-0029, #22).
Truy về: NT-OB-08

### File ngôn ngữ

**FR-OB-28** Code chỉ gọi khoá, không viết cứng chữ hiện lên giao diện. Mọi chuỗi giao diện, kể cả Splash (trừ tip, nằm trong bảng tip, FR-OB-06), onboarding, toast, thông báo Windows, menu khay, cửa sổ Thêm việc nhanh, widget nổi, câu gợi ý và lời nhắn tổng kết app tự gửi (FR-TB-15), nằm trong file ngôn ngữ `vi` và `en` cùng bộ khoá. Chữ agent viết trong cuộc trò chuyện không thuộc file ngôn ngữ. File nguồn là YAML, mỗi màn một file, trong `apps/locales/vi/` và `apps/locales/en/`; `chung.yaml` giữ tên hiển thị của khái niệm ở nhóm `ten`, và chuỗi gọi tên khái niệm bằng tham chiếu `$t(ten.…)`, không chép chữ; comment ngay trên chuỗi ở file `vi` ghi ngữ cảnh. Script build thay mọi tham chiếu và ghi ra `vi.json`, `en.json` phẳng; app chỉ đọc JSON đó (#25, ADR app 0013). Câu chữ ghi trong các FR của file này là bản tạm; câu chữ cuối chốt trên design, theo luật của `design/.rules/UX-WRITING.md` (#25), và chỉ đổi giá trị trong file ngôn ngữ, không đổi khoá (#22).
Truy về: NT-OB-09

**FR-OB-29** Thư mục `en` có đủ mọi file và khoá của thư mục `vi`; giá trị chưa cần dịch chuẩn. Một script kiểm báo lỗi và liệt kê từng chỗ: khoá có ở `vi` mà không có ở `en` hay ngược lại; `$t(…)` trỏ tới khoá không có; các `$t(…)` tham chiếu vòng lẫn nhau (#22, #25, ADR app 0013).
Truy về: NT-OB-09

**FR-OB-30** Bản 1.0 không có ô chọn ngôn ngữ, luôn hiện `vi`; ngày giờ định dạng theo `vi-VN` (#22).
Truy về: NT-OB-09

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-OB-01 | FR-OB-05, 06, 07, 08 |
| NT-OB-02 | FR-OB-01, 02, 03, 04, 08 |
| NT-OB-03 | FR-OB-09, 10 |
| NT-OB-04 | FR-OB-11, 12, 13, 25, 31 |
| NT-OB-05 | FR-OB-14, 15, 16, 17, 24 |
| NT-OB-06 | FR-OB-18, 19, 20, 21, 22 |
| NT-OB-07 | FR-OB-13, 23, 24, 25, 31 |
| NT-OB-08 | FR-OB-01, 26, 27 |
| NT-OB-09 | FR-OB-28, 29, 30 |

## 7. Điểm suy ra khi viết

Mọi điểm đã duyệt 08/12/2026 ở #76; điểm 2, 9, 13, 17, 22 đổi theo quyết định của người dùng (ghi ở từng điểm). Điểm 25 do người dùng thêm khi duyệt. Mỗi điểm ghi câu đã chốt in đậm và FR chứa nó.

### Từ comment kết quả của #22

Mười điểm suy ra ở cuối comment kết quả #22:

1. **Không có Splash khi mở lần hai lúc app đang chạy hay mở từ khay**, vì app không khởi động lại (FR-OB-07).
2. **Tip của Splash chọn ngẫu nhiên mỗi lần, từ một bảng tip trong DB.** Người dùng chọn 08/12/2026: bộ tip để ở DB ngay từ 1.0 để thêm, sửa được mà không sửa code; không có màn chỉnh tip (FR-OB-06).
3. **Không có nút bỏ qua cả onboarding**; màn Giới thiệu chỉ có "Bắt đầu nào". Onboarding chỉ chạy khi chưa có dữ liệu (FR-OB-01, 03, 09).
4. **Thanh trượt dùng được bằng phím ←/→, 15 phút một nấc** (FR-OB-12).
5. **Huỷ hay từ chối trên trang Google ở màn Kết nối lịch thì về chưa kết nối** (FR-OB-15).
6. **Kết nối Google xong trước khi có hồ sơ thì token lưu ngay** (cài đặt của máy); lịch Snow Rise, lựa chọn lịch chỉ ghi khi hồ sơ được tạo (FR-OB-17, 24).
7. **Thoát hẳn giữa chừng sau khi đã kết nối Google thì lần sau màn Kết nối lịch hiện đã kết nối** (FR-OB-17, 27). Đang thiếu quyền lúc thoát thì lần sau hiện thiếu quyền: xem điểm 24.
8. **Quay lại rồi vào lại màn Kết nối agent thì dò lại** (FR-OB-18).
9. **"Công việc" màu orange, "Cá nhân" màu gray.** Người dùng chọn 08/12/2026: "Công việc" dùng màu branding; màu brand (#ea580c) không có trong bảng 12 màu, nên dùng Cam (orange), màu gần nhất có trong bảng. Thay đề xuất "Công việc" gray, "Cá nhân" blue (FR-OB-23).
10. **Câu dẫn màn Giới thiệu, Kết nối lịch, Kết nối agent và mô tả ba card lấy theo prototype làm bản tạm**; design là chốt cuối cho mọi câu chữ (FR-OB-09, 14, 18).

### Phát sinh khi viết file này

11. **Lựa chọn còn nguyên khi đi tới, quay lại giữa các màn** trong một lần chạy; #22 chỉ nói tới lúc đóng cửa sổ (FR-OB-03).
12. **Phím tắt trong app không có tác dụng ở Splash và onboarding**, vì các màn chúng mở (Hôm nay, Bảng, popup Thêm việc…) chưa có khi chưa có hồ sơ (FR-OB-04).
13. **Chấm tiến trình và card ở màn Giới thiệu không bấm được**; nhảy màn chỉ bằng nút. Người dùng thêm 08/12/2026: ba card ban đầu cùng màu gray, hover card nào thì card đó chuyển động và đổi màu; thay "card nhấc nhẹ, icon chạy animation" (FR-OB-03, 09, 10).
14. **Bấm vào thanh trượt thì đầu gần chỗ bấm hơn nhảy tới nấc gần nhất**, theo prototype; #22 chỉ nói kéo và phím (FR-OB-12).
15. **Khung kết nối không có dòng chữ giải thích dưới trạng thái.** Prototype có "Chưa kết nối", "Đã kết nối · tài khoản mẫu" và "Cấp đủ quyền lịch để Snow Rise thấy sự kiện."; #22 chỉ liệt kê nút, ✓, tên tài khoản và "Thiếu quyền truy cập lịch" kèm "Thử lại", và ở #19 người dùng đã bỏ các dòng chữ giải thích của phần kết nối (FR-OB-14).
16. **Màn Kết nối lịch không có "Đồng bộ ngay" hay "Ngắt kết nối"**: #22 chỉ cho ✓ và tên tài khoản; muốn đổi tài khoản thì ngắt ở Cài đặt › Lịch sau khi xong onboarding (FR-OB-14).
17. **Rời màn Kết nối lịch khi đang chờ trình duyệt thì như bấm Huỷ**, để không có lượt chờ chạy ngầm khi người dùng đã ở màn khác. Người dùng sửa 08/12/2026: bước không bắt buộc đi tiếp bằng "Tiếp tục", không có nút "Bỏ qua"; áp cho màn Kết nối lịch ở mọi trạng thái và màn Kết nối agent. Thay "Bỏ qua" của #22 (FR-OB-16, 19, 22).
18. **Cuộc trống sau Xong có các câu gợi ý của FR-AG-10, trong đó "Lập kế hoạch hôm nay" thay bằng "Lập kế hoạch hôm nay cùng mình"**; bấm thì gửi đúng câu đó như FR-AG-10. Cuộc trống mở bằng + sau đó vẫn theo FR-AG-10; FR-AG-10 trỏ sang FR-OB-21. Người dùng chọn cách này 08/12/2026, không chọn "chỉ đúng một câu gợi ý" (FR-OB-21).
19. **Chưa có hồ sơ thì không có lời nhắc nào; giờ nhắc đã qua lúc tạo hồ sơ thì hôm đó không nhắc**, theo luật không nhắc bù của FR-TB-05 (FR-OB-25).
20. **Mở lại cửa sổ ở màn Kết nối agent thì giữ kết quả dò, không dò lại**; #22 chỉ cho "dò lại" khi quay lại rồi vào lại màn. Người dùng bấm "Kiểm tra lại" nếu cần (FR-OB-26).
21. **Windows tự chạy app khi chưa có hồ sơ** thì chỉ có icon khay như FR-WIN-01; mở cửa sổ sau đó vào thẳng Giới thiệu, không có Splash vì app đã tải xong (FR-OB-27).

### Bổ sung sau review

22. **Trong lúc dò ở màn Kết nối agent có "‹ Quay lại" và "Tiếp tục"**. Người dùng chọn 08/12/2026, thay đề xuất "chỉ có ‹ Quay lại" theo prototype. Bấm "Tiếp tục" lúc đang dò thì lần dò vẫn chạy xong, kết quả áp theo FR-AG-02 (FR-OB-18, 22).
23. **Câu gợi ý và lời nhắn tổng kết app tự gửi (FR-TB-15) nằm trong file ngôn ngữ**: chúng do app viết và hiện trên giao diện, dù lời nhắn tổng kết còn được gửi cho agent; #22 chỉ loại "chữ agent viết" (FR-OB-28).
24. **Thoát hẳn khi màn Kết nối lịch đang thiếu quyền thì lần sau màn Kết nối lịch hiện thiếu quyền**, vì trạng thái kết nối là cài đặt của máy đã lưu (FR-GC-05 giữ token); điểm 7 của #22 chỉ nói trường hợp đã kết nối (FR-OB-17).

### Người dùng thêm khi duyệt

25. **Màn Chọn giờ làm việc có card "Thời gian lập kế hoạch mỗi ngày", giờ của nó là giờ Nhắc đầu ngày.** Người dùng thêm 08/12/2026 ở #76: dropdown giờ chẵn 00:00–23:00, mặc định 07:00; nhắc ở mỗi ngày làm việc, đúng giờ đó, không tính theo giờ làm. Thay "Nhắc đầu ngày trước giờ bắt đầu của giờ làm" của #21 và "onboarding không hỏi giờ nhắc" của #22 (FR-OB-13, 31, FR-TB-08, 33, 38).
