# Nhóm Google Calendar

Cập nhật: 11/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#65), sửa theo #22 (#76), sửa FR-GC-01 theo #74 (#79), sửa FR-GC-28 theo #23 (#83); sửa theo #24 (#95); sửa câu chữ theo #25 (#99)

Flow, checklist nghiệm thu và FR của kết nối Google Calendar: phần kết nối của mục Lịch trong Cài đặt, kết nối và kết nối lại, chọn lịch, kéo sự kiện về, ghi timebox lên lịch Snow Rise, timebox chưa đồng bộ, sửa bên Google, lỗi kết nối, ngắt kết nối, vòng đời lịch Snow Rise. Nguồn là comment kết quả grilling ở #19 và #11, [ADR-0003](../../adr/0003-ket-noi-google-calendar-tren-may-lich-rieng.md) (kết nối chạy trên máy, ghi vào lịch riêng; kể cả ghi chú 05/12/2026 ở cuối) và [ADR-0027](../../adr/0027-vong-doi-lich-snow-rise.md) (vòng đời lịch Snow Rise). Yêu cầu GC-01 đến GC-17 nằm ở [SRS mục 6](../SRS.md#6-tích-hợp-google-calendar); mô hình dữ liệu ở SRS mục 2.2, 2.4, CLD-11, CLD-13. Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md): Sự kiện ngoài, Lịch Snow Rise, Lỗi kết nối, Chưa đồng bộ, Timebox, Timebox đã đặt, Timebox tạm. Test case: [`tests/lich-google.md`](../tests/lich-google.md).

Cả nhóm là **Bắt buộc**. Không có phần Nên có.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code. Các điểm nguồn chưa nói thẳng nằm ở mục 7, đã duyệt ở #65.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Phần kết nối Google của mục Lịch trong Cài đặt: bốn trạng thái, danh sách lịch, "Đồng bộ ngay", "Ngắt kết nối" | Phần giờ làm của mục Lịch: [`cai-dat.md`](cai-dat.md) FR-CD-10 đến 12; giờ làm dùng ra sao: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-02. Khung Cài đặt và các mục khác: [`cai-dat.md`](cai-dat.md). Kết nối ở màn Kết nối lịch của onboarding: [`onboarding.md`](onboarding.md) FR-OB-14 đến 17, 24 |
| Dòng cuối menu `Hiện lịch` (`Kết nối Google Calendar…`, `Quản lý lịch…`) và việc nó mở | Các mục còn lại của menu `Hiện lịch`, ẩn hiện từng lịch: [`hom-nay.md`](hom-nay.md) FR-HN-25 |
| Kết nối, kết nối lại, thiếu scope, nhận ra tài khoản | Trạng thái phát hành của OAuth app, giới hạn 100 người dùng: GC-04 (không có hành vi trong app) |
| Chọn lịch, lịch mới, lịch biến mất bên Google | Cách vẽ sự kiện Google trên lịch, popover, khối chồng: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-19, 33, 34, 36 |
| Lượt kéo, đẩy ngay, timebox chưa đồng bộ và nút ↻ | Cách vẽ, kéo, co block timebox: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-26, 27 (block nhường chỗ cho ↻ theo FR-GC-15) |
| Bản sao sự kiện ngoài, giờ bận | Agent tránh giờ bận: [`agent.md`](agent.md) FR-AG-28; tool đọc giờ bận `get_days`, lỗi `overlaps_busy`: [`mcp-local.md`](../mcp-local.md). Hàng timebox tạm né giờ bận: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-28 |
| Ghi timebox lên lịch Snow Rise, sửa bên Google, lỗi kết nối, ngắt kết nối | Việc nào có timebox, khi nào timebox bị gỡ: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-23, 32, [`viec.md`](viec.md) FR-VIEC-20, 49, 51 |
| Lịch Snow Rise bị xoá bên Google, kết nối lại, đối chiếu sau khi nhập dữ liệu | Flow nhập dữ liệu và khôi phục từ bản sao lưu (chọn file, thay thế toàn bộ): [`du-lieu.md`](du-lieu.md) FR-DL-14 đến 18, gọi FR-GC-28 sau khi nhập; khôi phục ở màn Giới thiệu của onboarding: FR-DL-27 |
| | Nhắc trước sự kiện Google: [`thong-bao.md`](thong-bao.md) FR-TB-23, 24 |

## 2. Bố cục

**Phần kết nối của mục Lịch trong Cài đặt** (dưới phần lịch làm việc)

```
Chưa kết nối                       Đang chờ trình duyệt
┌──────────────────────────────┐   ┌──────────────────────────────┐
│ [Kết nối Google Calendar]    │   │ Đang chờ trình duyệt…  [Huỷ] │
└──────────────────────────────┘   └──────────────────────────────┘

Đã kết nối                                  Lỗi kết nối
┌──────────────────────────────────────┐   ┌──────────────────────────────────────┐
│ ten@gmail.com        [Ngắt kết nối]  │   │ ten@gmail.com        [Ngắt kết nối]  │
│ [↻ Đồng bộ ngay]                     │   │ Lỗi kết nối          [Kết nối lại]   │
│ ● Cá nhân                       [x]  │   └──────────────────────────────────────┘
│ ● Công ty                       [x]  │     (không có danh sách lịch)
│ ● Sinh nhật                     [ ]  │
└──────────────────────────────────────┘
  không có dòng lịch Snow Rise, không có "Đồng bộ lúc…"
```

**Lịch khi lỗi kết nối, timebox chưa đồng bộ** (màn Lịch kiểu xem Ngày; tab Lịch giống vậy)

```
┌─────────────────────────────────────────────────────┐
│ Lỗi kết nối Google Calendar          [Kết nối lại]  │  ← dòng báo đầu lịch
├──────┬──────────────────────────────────────────────┤
│ 09:00│ ▓ Viết báo cáo            ↻ │ ▒ Họp khách    │
│      │ ▓ 09:00–10:00               │ ▒              │
│ 10:00│                             │                │
└──────┴──────────────────────────────────────────────┘
  ↻ ở góc trên phải block timebox chưa đồng bộ · ▒ sự kiện Google (bản sao vẫn hiện)
```

**Menu `Hiện lịch`** (header tab Lịch, header màn Lịch)

```
Chưa kết nối                   Đã kết nối, hoặc lỗi kết nối
┌──────────────────────────┐   ┌──────────────────────────┐
│ [x] Snow Rise            │   │ [x] Snow Rise            │
│ [x] Việc đã hoàn thành   │   │ [x] Cá nhân              │
│ Kết nối Google Calendar… │   │ [x] Công ty              │
└──────────────────────────┘   │ [x] Việc đã hoàn thành   │
                               │ Quản lý lịch…            │
                               └──────────────────────────┘
```

## 3. Flow

### 3.1 Phần kết nối của mục Lịch

- Cài đặt có mục **Lịch**: phần giờ làm ở trên ([`cai-dat.md`](cai-dat.md) mục 3.4), phần kết nối Google ở dưới. Không còn mục "Google Calendar" riêng (#19).
- Phần kết nối có bốn trạng thái:

| Trạng thái | Hiện gì |
|---|---|
| Chưa kết nối | Nút "Kết nối Google Calendar" |
| Đang chờ trình duyệt | "Đang chờ trình duyệt…" và nút Huỷ |
| Đã kết nối | Tên tài khoản và "Ngắt kết nối"; nút "Đồng bộ ngay"; danh sách lịch (chấm màu, tên, ô chọn) |
| Lỗi kết nối | Tên tài khoản và "Ngắt kết nối"; chữ "Lỗi kết nối" và nút "Kết nối lại" thay chỗ "Đồng bộ ngay"; không có danh sách lịch (điểm 3) |

- Không có dòng "Đồng bộ lúc…", không có dòng mô tả dưới nút nào.
- **Điểm vào khác:** dòng cuối menu `Hiện lịch` (header tab Lịch ở thanh bên, header màn Lịch) là `Kết nối Google Calendar…` khi chưa kết nối, `Quản lý lịch…` khi đã kết nối hay đang lỗi kết nối (điểm 28). Bấm thì mở Cài đặt ở mục Lịch, cuộn tới phần kết nối. Phần còn lại của menu giữ như FR-HN-25: các lịch đang được chọn mới có dòng trong menu.

### 3.2 Kết nối lần đầu

Theo GC-02, GC-03, GC-06, GC-10, GC-11.

1. Người dùng bấm "Kết nối Google Calendar". App mở trình duyệt mặc định (không dùng WebView) với trang đăng nhập của Google; trang luôn hiện màn chọn tài khoản. Client ID nằm sẵn trong app.
2. Phần kết nối thành "Đang chờ trình duyệt…" kèm Huỷ, không giới hạn thời gian.
3. Người dùng chọn tài khoản, đi qua màn "Google chưa xác minh ứng dụng này" (GC-04) và màn đồng ý ba scope. App không có dòng nhắc trước về màn chưa xác minh.
4. Google chuyển về `http://127.0.0.1:<cổng ngẫu nhiên>`; app đổi mã bằng PKCE `S256`, đọc trường `scope` của phản hồi, cất refresh token vào Credential Manager.
5. App đọc danh sách lịch, lấy ID và tên của lịch chính (`primary: true`) làm tài khoản. Không xin thêm scope.
6. Phần kết nối thành **Đã kết nối** ngay: tên tài khoản, danh sách lịch với các lịch đang bật trong Google Calendar (cờ `selected`) được chọn sẵn. Nút "Đồng bộ ngay" xoay cho tới khi app:
   - tạo lịch phụ "Snow Rise" theo timezone của hồ sơ, màu do Google chọn (điểm 8), và lưu ID của nó (cài đặt của hồ sơ, SRS mục 2.4);
   - ghi mọi timebox đã đặt chưa diễn ra thành sự kiện (mục 3.6);
   - kéo xong sự kiện của các lịch được chọn (mục 3.4).

**Nhánh:**

- **Huỷ** trong lúc chờ, hoặc thoát hẳn app trong lúc chờ (điểm 4): phần kết nối về lại nút "Kết nối Google Calendar". Cổng loopback đóng; người dùng đi tiếp trong trình duyệt thì trang báo lỗi của trình duyệt, app không nhận.
- **Từ chối** trên màn của Google: phần kết nối về lại nút kết nối, không kèm chữ nào.
- **Đổi mã thất bại** (mạng đứt sau khi người dùng đồng ý): như từ chối (điểm 22).
- **Bỏ tick một scope:** kết nối ở trạng thái lỗi kết nối với câu "Thiếu quyền truy cập lịch" (mục 3.8). App không tạo lịch, không kéo, không đẩy. Token đã cấp được giữ, không thu hồi (điểm 2). Thiếu `calendar.calendarlist.readonly` thì app không đọc được lịch chính, nên phần kết nối không có tên tài khoản (điểm 31).
- **Offline:** nút "Kết nối Google Calendar" không bị disable; trình duyệt tự báo không có mạng, app ở "Đang chờ trình duyệt…" cho tới khi người dùng Huỷ (điểm 22).
- Kết nối lần đầu bằng tài khoản đang có sẵn một lịch "Snow Rise" cũ (ví dụ của một lần kết nối trước, lúc ngắt đang lỗi kết nối): app vẫn tạo lịch mới; lịch cũ hiện trong danh sách như lịch thường, không được chọn (GC-16). Ở lần đầu app chưa có ID nào để so, nên nhận lịch cũ theo tên "Snow Rise" (điểm 30).

### 3.3 Chọn lịch

Theo GC-06.

- Danh sách gồm mọi lịch trong danh sách lịch của tài khoản, trừ lịch Snow Rise đang dùng. App nhận lịch Snow Rise đang dùng bằng ID đã lưu, không bằng tên: người dùng đổi tên nó bên Google thì app không đổi lại (điểm 9), và một lịch "Snow Rise" khác (lịch cũ còn sót) hiện như lịch thường, không được chọn kể cả ở lần kết nối đầu (GC-16; điểm 30).
- Mỗi dòng: chấm màu (màu lịch của Google), tên, ô chọn.
- Lần kết nối đầu, app chọn theo cờ `selected` của Google. Sau đó chỉ người dùng đổi lựa chọn. Lịch mới thêm bên Google mặc định không được chọn.
- **Bật một lịch:** app kéo sự kiện của lịch đó ngay; lịch có dòng trong menu `Hiện lịch`, đang bật. Offline thì ô chọn vẫn đổi, sự kiện tới ở lượt có mạng kế tiếp (điểm 23).
- **Tắt một lịch:** app xoá bản sao sự kiện của lịch đó ngay, kể cả khi offline; dòng của nó rời menu `Hiện lịch`; sự kiện của nó thôi là giờ bận.
- **Lịch được chọn biến mất bên Google** (bị xoá, huỷ theo dõi, bị thu hồi chia sẻ): lượt kéo kế tiếp bỏ nó khỏi lựa chọn, xoá bản sao sự kiện của nó và dòng của nó trong menu `Hiện lịch`, không báo. Lịch đó xuất hiện lại thì là lịch mới, không được chọn.
- Màu sự kiện theo màu lịch, hoặc màu riêng của sự kiện nếu có.

### 3.4 Lượt kéo

Theo GC-07, GC-08 và ghi chú 05/12/2026 ở ADR-0003.

**Khi nào app chạy một lượt:**

- khi mở app;
- khi cửa sổ hiện lại từ khay;
- mỗi 5 phút khi app đang chạy, kể cả khi ở khay;
- khi máy có mạng lại;
- khi người dùng bấm "Đồng bộ ngay", hoặc ↻ trên một timebox chưa đồng bộ (mục 3.7).

**Một lượt gồm** (điểm 13): đọc danh sách lịch (lịch mới, lịch biến mất, lịch Snow Rise còn không); đọc lịch Snow Rise và áp các sửa bên Google (mục 3.9); làm mới bản sao sự kiện của các lịch được chọn; rồi đẩy mọi timebox chưa đồng bộ. Mỗi lúc chỉ có một lượt; bấm "Đồng bộ ngay" hay ↻ khi đang có lượt thì không chạy thêm lượt.

- Đang chạy lượt thì icon trên nút "Đồng bộ ngay" xoay, không có chữ.
- **Offline:** bỏ qua lượt, không báo; nút "Đồng bộ ngay" bị disable.
- Google trả 5xx, hết hạn mức (429), hay mạng đứt giữa lượt: dừng lượt như offline, không báo; phần chưa đẩy được giữ cờ "cần đẩy" (GC-05).
- Hạn mức của Google: 600 request mỗi phút cho mỗi người dùng, 10.000 mỗi phút cho cả project.

**Bản sao sự kiện ngoài** (GC-08): từ ngày đầu tháng trước tới hết 3 tháng tới, làm mới ở mỗi lượt; sự kiện lặp bung thành từng lần. Xem ngày ngoài phạm vi thì app tải khi cần; offline thì đầu lịch có dòng báo cần mạng (FR-BL-19). Bản sao là dữ liệu dẫn xuất: mỗi sự kiện có UUID riêng, nguồn và ID của Google nằm ở trường riêng (CLD-11); không có trong file xuất (CLD-13); xoá khi ngắt kết nối.

### 3.5 Giờ bận

Theo GC-09.

- Sự kiện người dùng đã từ chối thì không hiện, không phải giờ bận.
- Sự kiện cả ngày không chặn giờ.
- Sự kiện có giờ là **bận**, trừ sự kiện "Rảnh" (`transparency: transparent`) và sự kiện "nơi làm việc" (`workingLocation`). Sự kiện "Vắng mặt" (`outOfOffice`) là bận.
- Lịch đang ẩn trong menu `Hiện lịch` vẫn là giờ bận; lịch không được chọn thì không, vì app không có bản sao của nó.
- Giờ bận dùng cho: agent không đặt timebox chồng lên, trừ khi người dùng yêu cầu rõ (FR-AG-28), hàng timebox tạm né (FR-BL-28). Người dùng tự kéo chồng vẫn được; lập lịch cứng vẫn tạo timebox đúng giờ (FR-VIEC-35). Timebox tạm không phải giờ bận.
- Cách vẽ trên lịch: [`bang-va-lich.md`](bang-va-lich.md) mục 3.15, 3.16.

### 3.6 Ghi timebox lên lịch Snow Rise

Theo GC-11, GC-13.

- **Mốc của luật ghi và luật sửa bên Google** là giờ kết thúc: timebox kết thúc sau bây giờ, kể cả timebox đang diễn ra, xử lý như timebox chưa diễn ra; timebox đã kết thúc là timebox đã qua (điểm 10). Mốc này chỉ dùng trong nhóm này; nghĩa của "chưa diễn ra" ở FR-BL-32, FR-DRIFT-28 (tách riêng timebox đang diễn ra) không đổi.
- Mỗi timebox đã đặt kết thúc sau bây giờ là một sự kiện trên lịch Snow Rise, cùng giờ, mang tiêu đề việc. Sự kiện không mang ghi chú, subtask, channel, màu hay mục tiêu.
- Không ghi: timebox tạm; lần dự kiến chưa được sinh (FR-BL-38); timebox đã qua chưa có sự kiện (kể cả timebox vừa tạo ở một ngày đã qua để log việc, FR-BL-12, và timebox đã mất liên kết), chừng nào nó còn là timebox đã qua. App không ghi bù. Timebox đó bị kéo thành chưa diễn ra thì được ghi như mọi timebox.
- **Timebox đã có sự kiện** thì sự kiện đi theo mọi thay đổi của timebox trong app, kể cả khi timebox đã qua: kéo sang ngày đã qua (FR-BL-12), timer kéo dài hay cắt (FR-BL-32) (điểm 11).
- **Đổi tiêu đề việc** thì mọi sự kiện của việc đó được ghi lại tiêu đề mới (điểm 12).
- **App xoá sự kiện** khi timebox bị gỡ: Delete trên block, dời việc hay cho vào Drift (FR-VIEC-20), xong việc gỡ timebox chưa bắt đầu (FR-BL-32); và khi việc vào thùng rác (FR-VIEC-49). Timebox đã qua được giữ lại thì sự kiện cũng giữ.
- **App ghi lại sự kiện** khi khôi phục việc từ thùng rác (FR-VIEC-51), và khi Hoàn tác (FR-VIEC-53) hay hoàn tác ở khối Đã thay đổi (FR-AG-31) đưa một timebox chưa diễn ra trở lại.
- Việc đã xong mà còn timebox chưa diễn ra (thả việc đã xong vào giờ sau của chính ngày nó xong, FR-BL-24) thì sự kiện vẫn nằm trên Google (điểm 7).
- Không có nút tắt việc ghi timebox. Người dùng muốn không thấy thì ẩn lịch Snow Rise trong Google.

**Đẩy:**

- Có mạng thì app đẩy ngay sau mỗi thay đổi, gộp các thay đổi trong **2 giây** (điểm 1). Lần đẩy này không làm xoay nút "Đồng bộ ngay" (điểm 14).
- Timebox đổi mà chưa đẩy được (offline, lỗi tạm thời, lỗi kết nối) mang cờ "cần đẩy", tức là **chưa đồng bộ**. Lượt có mạng kế tiếp đẩy trạng thái hiện tại của nó lên. App không lưu từng lệnh sửa, nên đây không phải hàng đợi lệnh.
- Timebox bị gỡ hay việc bị xoá khi offline thì sự kiện được xoá ở lượt có mạng kế tiếp.
- Offline không chặn thao tác nào.

### 3.7 Timebox chưa đồng bộ

Theo GC-13.

- Block timebox chưa đồng bộ có **nút ↻ ở góc trên phải**, ở kiểu xem Ngày, 5 ngày, Tuần của màn Lịch và ở tab Lịch (mọi màn). Dòng việc ở kiểu xem Tháng không có. Lịch ở mép phải màn Tập trung không có (điểm 17).
- ↻ không có tooltip, không có chữ; nhãn cho trình đọc màn hình là "Đồng bộ lại".
- ↻ hiện khi lần đẩy thất bại, hoặc khi timebox đổi lúc đang offline hay lỗi kết nối. Lần đẩy ngay của một timebox chưa có ↻ thì ↻ không hiện trong 2 giây gộp và lúc đang đẩy (điểm 14). Timebox đã có ↻ thì giữ ↻ cho tới khi đẩy được, kể cả khi người dùng sửa tiếp; trong lúc lượt chạy thì ↻ xoay. Chưa kết nối thì không có ↻.
- Block nhỏ ẩn giờ trước, rồi tiêu đề (FR-BL-26); ↻ không bị ẩn (điểm 15).
- **Bấm ↻:** chạy một lượt như "Đồng bộ ngay" (mục 3.4), đẩy mọi timebox chưa đồng bộ.
  - Không mở Chi tiết việc, không làm block thành đang chọn, không bắt đầu kéo khối; nhấn ở ↻ rồi rê chuột thì block không di chuyển (điểm 16).
  - Đang chạy lượt thì mọi ↻ đang hiện cùng xoay.
  - Đẩy được thì ↻ của timebox đó biến mất.
  - Offline: icon thôi xoay và nằm lại, không báo.
  - Đang lỗi kết nối: bấm ↻ là chạy flow "Kết nối lại" (mục 3.8).
- Không có phím riêng cho ↻; thao tác cùng tác dụng bằng bàn phím là "Đồng bộ ngay" ở mục Lịch (A11Y-01, điểm 17).

### 3.8 Lỗi kết nối và kết nối lại

Theo GC-05, GC-16.

**Gây ra lỗi kết nối:** Google từ chối refresh token (`invalid_grant`: người dùng thu hồi quyền, token 6 tháng không dùng, tài khoản có quá 100 token cho cùng client); lỗi 403 do quyền bị thu hồi; kết nối thiếu scope (mục 3.2). **Không phải lỗi kết nối:** 5xx, 429, mạng đứt (mục 3.4).

**Khi lỗi kết nối:**

- App ngừng kéo, ngừng đẩy. Dữ liệu của hồ sơ không bị ảnh hưởng.
- Phần kết nối của mục Lịch: tên tài khoản và "Ngắt kết nối"; chữ "Lỗi kết nối" và nút "Kết nối lại"; không có danh sách lịch (điểm 3).
- Màn Lịch (mọi kiểu xem) và tab Lịch (mọi màn), không kể lịch mép phải màn Tập trung, có **một dòng báo ở đầu lịch**, cùng kiểu dòng báo cần mạng của FR-BL-19, kèm nút "Kết nối lại". Câu là "Lỗi kết nối Google Calendar"; thiếu scope thì "Thiếu quyền truy cập lịch" (điểm 21). Dòng báo không có nút đóng; nó mất khi kết nối lại thành công hay khi ngắt kết nối. Hai dòng báo cùng hiện (offline và lỗi kết nối) thì dòng lỗi kết nối ở trên; có mạng thì ngày ngoài phạm vi bản sao không có dòng báo cần mạng, vì lý do thiếu sự kiện là lỗi kết nối (điểm 21).
- Không có thông báo Windows hay toast về lỗi. Lời nhắc Sự kiện Google vẫn có, vì đọc bản sao ([`thong-bao.md`](thong-bao.md) FR-TB-23).
- Bản sao sự kiện ngoài vẫn hiện; menu `Hiện lịch` vẫn liệt kê các lịch được chọn; agent vẫn tránh giờ bận theo bản sao. Timebox đổi trong lúc này mang cờ "cần đẩy" và hiện ↻.

**Kết nối lại** (nút ở phần kết nối, ở dòng báo, hay ↻) chạy như kết nối lần đầu (mục 3.2): trình duyệt, màn chọn tài khoản, "Đang chờ trình duyệt…" kèm Huỷ, xin lại đủ ba scope. Trong lúc chờ, dòng báo đầu lịch vẫn nằm đó (điểm 27). Huỷ, từ chối hay đổi mã thất bại thì về lại lỗi kết nối; vẫn thiếu scope thì vẫn lỗi kết nối với câu "Thiếu quyền truy cập lịch".

"Kết nối lại" ở GC-16 là thao tác này, đi từ lỗi kết nối. Sau "Ngắt kết nối" thì lần kết nối sau luôn là lần đầu (GC-14) (điểm 26).

- **Cùng tài khoản** (so ID lịch chính): lịch Snow Rise cũ còn truy cập được thì dùng tiếp; không thì tạo lịch mới như mục 3.10. Rồi app chạy một lượt (mục 3.4), nên sửa bên Google trong lúc lỗi kết nối vẫn được so theo luật "lần sửa sau cùng thắng". Lựa chọn lịch giữ nguyên; chưa từng có lựa chọn (lần đầu đã thiếu scope, hay lần đầu không đọc được tài khoản) thì chọn theo cờ `selected` (điểm 33). Tài liệu Google không nói app có còn quyền vào lịch cũ sau khi token bị thu hồi rồi cấp lại hay không, nên cả hai nhánh đều phải chạy được (ADR-0027).
- **Tài khoản khác:** coi như kết nối lần đầu. App xoá bản sao sự kiện của tài khoản cũ, chọn lịch theo cờ `selected`, tạo lịch Snow Rise mới, bỏ ID sự kiện cũ trên timebox và ghi lại các timebox chưa diễn ra. Lịch trên tài khoản cũ nằm lại.
- Lịch Snow Rise cũ còn sót trên tài khoản hiện như lịch thường, không được chọn. Không báo.

### 3.9 Sửa bên Google

Theo GC-12. Mỗi lượt đọc cả lịch Snow Rise và so từng sự kiện với timebox của nó.

**Timebox chưa diễn ra:**

| Bên Google | App làm |
|---|---|
| Đổi giờ trong cùng ngày làm việc | Timebox đổi theo. Kế hoạch không đổi |
| Chuyển sang hôm nay hay một ngày tương lai khác | Việc được dời có chủ đích sang ngày đó (số ngày bị hoãn đếm lại), timebox lấy giờ mới; các timebox chưa diễn ra khác của việc bị gỡ như FR-BL-23 (điểm 18). Kế hoạch không đổi |
| Chuyển về một giờ đã qua trong hôm nay | Đổi theo như thường; việc vẫn chưa xong (như FR-BL-24) |
| Chuyển về một ngày trước hôm nay | App không dời việc, việc không thành Hoàn thành; lượt đó trả sự kiện về giờ cũ |
| Xoá sự kiện | App gỡ timebox; việc giữ ngày dự định |
| Đổi tiêu đề hay nội dung khác | App bỏ qua và ghi đè lại ngay trong lượt đó (điểm 20) |

**Timebox đã qua:**

| Bên Google | App làm |
|---|---|
| Đổi giờ, kể cả sang ngày khác | App bỏ qua; lượt đó ghi đè lại sự kiện theo timebox |
| Xoá sự kiện | Timebox giữ nguyên, chỉ mất liên kết; app không ghi lại sự kiện |

- Ngày đã qua nhận việc thả vào để log ([ADR-0019](../../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md), FR-BL-12) chỉ áp cho thao tác trong app. Sửa bên Google không bao giờ làm việc thành Hoàn thành hay đổi ngày của việc về một ngày đã qua (#19).
- Sự kiện của một việc đã xong chuyển sang hôm nay hay ngày tương lai khác: việc thành chưa xong ở ngày đó, như kéo việc đã xong trong app (FR-BL-13) (điểm 19). Đổi giờ trong cùng ngày thì thời điểm hoàn thành không đổi (FR-BL-27).
- **Hai bên cùng sửa** giữa hai lượt: lần sửa sau cùng thắng, so `updated` của sự kiện với `updated_at` của timebox. Luật của timebox đã qua và của ngày trước hôm nay ở trên đứng trước luật này.
- Mỗi thay đổi nhận từ Google ghi vào nhật ký hoạt động của việc với tác nhân "hệ thống", nguồn Google Calendar. Không có toast; thay đổi không vào lịch sử Hoàn tác, và Ctrl+Z tới một thao tác trước đó của việc này thì báo như FR-VIEC-56.

### 3.10 Lịch Snow Rise bị xoá bên Google

Theo GC-15, ADR-0027.

- Lượt kéo thấy lịch Snow Rise đã mất (404, 410, hoặc không còn trong danh sách lịch) thì **không gỡ timebox nào**: luật xoá sự kiện ở mục 3.9 chỉ áp cho từng sự kiện.
- App tạo lại lịch ngay trong lượt đó, tối đa một lần mỗi lượt, lưu ID mới và ghi lại mọi timebox chưa diễn ra. Timebox đã qua mất liên kết, không ghi lại.
- Không báo, không ghi nhật ký hoạt động, vì không việc nào đổi (điểm 6).
- Người dùng đổi tên hay ẩn lịch Snow Rise bên Google thì app không làm gì (điểm 9).

### 3.11 Ngắt kết nối

Theo GC-14, ADR-0027.

1. Người dùng bấm "Ngắt kết nối". Không hỏi, không có dòng mô tả.
2. App xoá lịch Snow Rise trên Google, thu hồi token với Google, xoá token trong Credential Manager.
3. App xoá bản sao sự kiện ngoài, ID sự kiện và cờ "cần đẩy" trên timebox, lựa chọn lịch và ID lịch Snow Rise.
4. Phần kết nối về lại nút "Kết nối Google Calendar". Menu `Hiện lịch` chỉ còn Snow Rise và `Việc đã hoàn thành`, dòng cuối là `Kết nối Google Calendar…`. Mọi ↻ và dòng báo lỗi kết nối biến mất.

- Timebox trong app giữ nguyên. Kết nối lần sau là lần đầu: lịch Snow Rise mới, ghi lại timebox chưa diễn ra.
- **Offline:** nút "Ngắt kết nối" bị disable.
- **Đang lỗi kết nối** do `invalid_grant` hay 403: chỉ dọn trên máy (bước 3, xoá token); lịch Snow Rise nằm lại trên Google vì app không còn quyền.
- **Đang lỗi kết nối do thiếu scope:** token vẫn còn hiệu lực, nên app vẫn thu hồi token và xoá lịch Snow Rise nếu có và còn quyền; không xoá được thì lịch nằm lại. Rồi dọn trên máy như bước 3 (điểm 32).
- **Đang chạy lượt:** lượt dừng; phần đã ghi lên Google nằm trên lịch sắp bị xoá (điểm 5).
- **Xoá lịch trên Google thất bại giữa chừng** (mạng đứt sau khi bấm): app vẫn dọn trên máy như khi lỗi kết nối; lịch nằm lại (điểm 24).
- Đang chờ trình duyệt thì không có nút "Ngắt kết nối".

### 3.12 Nhập dữ liệu

Theo GC-17, ADR-0027. Flow nhập (chọn file, thay thế toàn bộ) ở [`du-lieu.md`](du-lieu.md) mục 3.6. Khôi phục từ bản sao lưu là nhập, nên cũng theo mục này.

- Kết nối Google là cài đặt của máy nên giữ nguyên qua lần nhập; ID lịch Snow Rise và lịch được chọn là cài đặt của hồ sơ nên lấy theo file.
- Ngay sau khi nhập, hoặc ở lần kết nối thành công kế tiếp nếu lúc nhập chưa kết nối hay đang lỗi kết nối (điểm 25):
  1. Lịch Snow Rise trong file có trên tài khoản đang kết nối thì dùng nó, không thì tạo mới. File không có ID lịch Snow Rise cũng là "không có" (điểm 25). Lịch Snow Rise đang dùng trước khi nhập, nếu khác, thì app xoá.
  2. App đối chiếu một lần, lấy dữ liệu vừa nhập làm chuẩn: sự kiện trên lịch Snow Rise không khớp timebox nào thì xoá; timebox chưa diễn ra mà sự kiện không còn thì ghi lại. Không áp luật "sự kiện bị xoá thì gỡ timebox" của mục 3.9, vì file có thể cũ hơn lịch trên Google.
  3. Lịch được chọn trong file mà tài khoản không có thì bỏ; không còn lịch nào thì chọn theo cờ `selected`.
- Không báo.

## 4. Checklist nghiệm thu

- [ ] **NT-GC-01** Kết nối một tài khoản Google từ Cài đặt hay từ menu `Hiện lịch`, chọn đúng tài khoản trong trình duyệt, huỷ được khi đang chờ.
- [ ] **NT-GC-02** Chọn lịch Google nào được đồng bộ; lịch mới thêm hay lịch biến mất bên Google không làm phiền.
- [ ] **NT-GC-03** Thấy sự kiện Google tự cập nhật mà không phải làm gì, kể cả khi offline; agent (trừ khi mình yêu cầu) và giờ gợi ý không xếp chồng lên giờ bận.
- [ ] **NT-GC-04** Timebox hiện trên lịch Snow Rise của Google ngay sau khi đặt, và biến mất khi gỡ.
- [ ] **NT-GC-05** Đổi giờ hay xoá sự kiện timebox trên Google thì app đổi theo, mà không làm hỏng những ngày đã qua.
- [ ] **NT-GC-06** Biết timebox nào chưa lên được Google và đồng bộ lại bằng một lần bấm.
- [ ] **NT-GC-07** Biết khi kết nối hỏng hay thiếu quyền, kết nối lại ngay từ lịch; app vẫn dùng bình thường trong lúc đó.
- [ ] **NT-GC-08** Ngắt kết nối bằng một lần bấm, không mất timebox nào, không để lại kế hoạch cũ trên Google.
- [ ] **NT-GC-09** Lịch Snow Rise tự hồi phục khi bị xoá bên Google, khi kết nối lại hay sau khi nhập dữ liệu, không mất timebox nào.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Phần kết nối và điểm vào

**FR-GC-01** Mục Lịch trong Cài đặt có phần giờ làm ở trên (FR-CD-10) và phần kết nối Google ở dưới; không có mục "Google Calendar" riêng. Phần kết nối có bốn trạng thái: chưa kết nối (nút "Kết nối Google Calendar"); đang chờ trình duyệt ("Đang chờ trình duyệt…" và Huỷ); đã kết nối (tên tài khoản, "Ngắt kết nối", "Đồng bộ ngay", danh sách lịch); lỗi kết nối (tên tài khoản nếu app đã đọc được, "Ngắt kết nối", chữ "Lỗi kết nối", "Kết nối lại" thay chỗ "Đồng bộ ngay", không có danh sách lịch). Không có dòng "Đồng bộ lúc…" hay dòng mô tả nào (GC-02, GC-05, GC-06, #19).
Truy về: NT-GC-01

**FR-GC-02** Dòng cuối menu `Hiện lịch` (header tab Lịch, header màn Lịch) là `Kết nối Google Calendar…` khi chưa kết nối, `Quản lý lịch…` khi đã kết nối hay lỗi kết nối; bấm thì mở Cài đặt ở mục Lịch, cuộn tới phần kết nối. Menu có một dòng cho mỗi lịch đang được chọn, kể cả khi lỗi kết nối; chưa kết nối thì chỉ có Snow Rise và `Việc đã hoàn thành`. Phần còn lại của menu theo FR-HN-25 (GC-02, #19).
Truy về: NT-GC-01

### Kết nối

**FR-GC-03** Bấm "Kết nối Google Calendar" thì app mở trình duyệt mặc định (không dùng WebView) tới trang đăng nhập của Google với màn chọn tài khoản (`prompt=select_account`), client ID nằm sẵn trong app, nhận mã qua `http://127.0.0.1:<cổng ngẫu nhiên>` và đổi mã bằng PKCE `S256`. Trong lúc chờ, phần kết nối ghi "Đang chờ trình duyệt…" kèm Huỷ, không giới hạn thời gian. Huỷ, thoát hẳn app trong lúc chờ, từ chối trên màn của Google, hay đổi mã thất bại thì phần kết nối về lại nút kết nối, không kèm chữ nào. Không có dòng nhắc trước về màn "chưa xác minh". Nút không bị disable khi offline (GC-02, GC-04, #19).
Truy về: NT-GC-01

**FR-GC-04** App chỉ xin ba scope `calendar.calendarlist.readonly`, `calendar.events.readonly`, `calendar.app.created`. App nhận ra tài khoản bằng ID của lịch chính (`primary: true`) và hiện tên lịch đó làm tên tài khoản. Refresh token chỉ nằm trong Credential Manager, không nằm trong DB, log hay file xuất (GC-02, GC-03, CLD-11, WIN-10).
Truy về: NT-GC-01

**FR-GC-05** Phản hồi token thiếu một trong ba scope thì kết nối ở trạng thái lỗi kết nối với câu "Thiếu quyền truy cập lịch" (FR-GC-22): app không tạo lịch Snow Rise, không kéo, không đẩy cho tới khi kết nối lại và cấp đủ. Token đã cấp được giữ, không thu hồi; "Kết nối lại" xin lại đủ ba scope. Thiếu `calendar.calendarlist.readonly` thì phần kết nối không có tên tài khoản (GC-02, GC-05).
Truy về: NT-GC-07

**FR-GC-06** Kết nối lần đầu thành công thì phần kết nối thành đã kết nối ngay, danh sách lịch hiện ngay với các lịch có cờ `selected` được chọn sẵn, và nút "Đồng bộ ngay" xoay cho tới khi app đã tạo lịch phụ "Snow Rise" (timezone của hồ sơ, màu do Google chọn), lưu ID của nó, ghi mọi timebox đã đặt chưa diễn ra (FR-GC-12) và kéo xong sự kiện của các lịch được chọn. Kết nối ở màn Kết nối lịch của onboarding (chưa có hồ sơ) thì phần kết nối không có danh sách lịch hay "Đồng bộ ngay", và các bước chọn lịch, tạo lịch Snow Rise, kéo sự kiện làm lúc hồ sơ được tạo (FR-OB-17, 24). Tài khoản có sẵn một lịch tên "Snow Rise" thì app vẫn tạo lịch mới, và lịch cũ không được chọn dù cờ `selected` là có (GC-06, GC-10, GC-11, GC-16).
Truy về: NT-GC-01, NT-GC-04

### Chọn lịch

**FR-GC-07** Danh sách lịch gồm mọi lịch của tài khoản trừ lịch Snow Rise đang dùng, nhận bằng ID đã lưu; lịch "Snow Rise" khác hiện như lịch thường. Mỗi dòng có chấm màu, tên, ô chọn. Bật một lịch thì app kéo sự kiện của nó ngay (offline thì ở lượt có mạng kế tiếp) và lịch có dòng trong menu `Hiện lịch`. Tắt thì app xoá bản sao sự kiện của nó ngay, kể cả khi offline; dòng của nó rời menu `Hiện lịch` và sự kiện của nó thôi là giờ bận (GC-06, #19).
Truy về: NT-GC-02

**FR-GC-08** Sau lần kết nối đầu, chỉ người dùng đổi lựa chọn lịch; lịch mới thêm bên Google mặc định không được chọn. Màu sự kiện theo màu lịch của Google, hoặc màu riêng của sự kiện nếu có. Lịch đang được chọn biến mất bên Google thì lượt kéo kế tiếp bỏ nó khỏi lựa chọn, xoá bản sao sự kiện và dòng của nó trong menu `Hiện lịch`, không báo; xuất hiện lại thì nó không được chọn (GC-06, #19).
Truy về: NT-GC-02

### Lượt kéo và sự kiện ngoài

**FR-GC-09** App chạy một lượt khi mở app, khi cửa sổ hiện lại từ khay, mỗi 5 phút khi đang chạy (kể cả ở khay), khi máy có mạng lại, khi bấm "Đồng bộ ngay" và khi bấm ↻. Một lượt đọc danh sách lịch, đọc lịch Snow Rise và áp sửa bên Google (FR-GC-17 đến 20), làm mới bản sao sự kiện, rồi đẩy mọi timebox chưa đồng bộ. Mỗi lúc một lượt; bấm khi đang có lượt thì không chạy thêm. Đang chạy lượt thì icon nút "Đồng bộ ngay" xoay, không có chữ. Offline thì bỏ qua lượt, không báo, nút "Đồng bộ ngay" bị disable. 5xx, 429 hay mạng đứt giữa lượt thì dừng lượt, không báo, phần chưa đẩy giữ cờ "cần đẩy" (GC-05, GC-07, ADR-0003).
Truy về: NT-GC-03

**FR-GC-10** App giữ bản sao sự kiện của các lịch được chọn từ ngày đầu tháng trước tới hết 3 tháng tới, làm mới ở mỗi lượt, sự kiện lặp bung thành từng lần; ngày ngoài phạm vi thì tải khi xem (FR-BL-19). Mỗi bản sao có UUID riêng, nguồn và ID của Google ở trường riêng không làm khoá; bản sao không có trong file xuất và bị xoá khi ngắt kết nối. Offline thì bản sao vẫn hiện (GC-08, CLD-11, CLD-13).
Truy về: NT-GC-03

**FR-GC-11** Sự kiện đã từ chối không hiện và không phải giờ bận. Sự kiện cả ngày không phải giờ bận. Sự kiện có giờ là giờ bận, trừ sự kiện "Rảnh" (`transparent`) và "nơi làm việc" (`workingLocation`); "Vắng mặt" (`outOfOffice`) là bận. Lịch ẩn trong menu `Hiện lịch` vẫn là giờ bận. Agent không đặt timebox chồng lên giờ bận, trừ khi người dùng yêu cầu rõ (FR-AG-28); hàng timebox tạm né giờ bận (FR-BL-28); người dùng tự kéo chồng và lập lịch cứng vẫn tạo timebox đúng giờ (FR-BL-24, FR-VIEC-35) (GC-09).
Truy về: NT-GC-03

### Ghi timebox

**FR-GC-12** Mỗi timebox đã đặt kết thúc sau bây giờ (kể cả đang diễn ra) là một sự kiện trên lịch Snow Rise, cùng giờ, tiêu đề là tiêu đề việc, không mang ghi chú, subtask, channel, màu hay mục tiêu. Timebox tạm và lần dự kiến chưa sinh không được ghi. Timebox đã kết thúc chưa có sự kiện (kể cả timebox tạo ở ngày đã qua theo FR-BL-12, hay đã mất liên kết) không được ghi chừng nào nó còn đã kết thúc; kéo thành chưa diễn ra thì được ghi. Timebox đã có sự kiện thì sự kiện đi theo mọi thay đổi của timebox trong app, kể cả khi timebox đã qua. Đổi tiêu đề việc thì mọi sự kiện của việc được ghi tiêu đề mới. Không có nút tắt việc ghi timebox (GC-11, ADR-0003).
Truy về: NT-GC-04

**FR-GC-13** Timebox bị gỡ (Delete trên block, dời việc, cho vào Drift, xong việc gỡ timebox chưa bắt đầu) hay việc vào thùng rác thì app xoá sự kiện tương ứng; timebox đã qua được giữ lại thì sự kiện cũng giữ. Khôi phục việc (FR-VIEC-51), Hoàn tác (FR-VIEC-53) hay hoàn tác ở khối Đã thay đổi (FR-AG-31) đưa timebox chưa diễn ra trở lại thì app ghi lại sự kiện. Việc đã xong còn timebox chưa diễn ra thì sự kiện vẫn nằm trên Google (GC-11, FR-VIEC-20, 49, FR-BL-32).
Truy về: NT-GC-04

**FR-GC-14** Có mạng thì app đẩy ngay sau mỗi thay đổi của timebox, gộp các thay đổi trong 2 giây; lần đẩy này không làm xoay nút "Đồng bộ ngay". Timebox đổi mà không đẩy được (offline, 5xx, 429, mạng đứt, lỗi kết nối) mang cờ "cần đẩy" (chưa đồng bộ); lượt có mạng kế tiếp đẩy trạng thái hiện tại của nó. Timebox bị gỡ hay việc bị xoá khi offline thì sự kiện được xoá ở lượt có mạng kế tiếp. Offline không chặn thao tác nào (GC-13, ADR-0003).
Truy về: NT-GC-04, NT-GC-06

### Timebox chưa đồng bộ

**FR-GC-15** Block timebox chưa đồng bộ có nút ↻ ở góc trên phải ở kiểu xem Ngày, 5 ngày, Tuần của màn Lịch và ở tab Lịch; dòng việc ở kiểu xem Tháng và lịch mép phải của màn Tập trung không có. ↻ không có tooltip, không có chữ, nhãn cho trình đọc màn hình là "Đồng bộ lại". ↻ hiện khi lần đẩy của timebox thất bại hay khi timebox đổi lúc offline hoặc lỗi kết nối; lần đẩy ngay của timebox chưa có ↻ thì không hiện ↻ trong 2 giây gộp và lúc đang đẩy; timebox đã có ↻ thì giữ ↻ tới khi đẩy được; chưa kết nối thì không có. Block nhỏ ẩn giờ rồi tiêu đề trước, ↻ không bị ẩn (GC-13, FR-BL-26).
Truy về: NT-GC-06

**FR-GC-16** Bấm ↻ thì chạy một lượt (FR-GC-09), đẩy mọi timebox chưa đồng bộ; không mở Chi tiết việc, không làm block thành đang chọn, không bắt đầu kéo khối, kể cả khi nhấn ở ↻ rồi rê chuột. Đang chạy lượt thì mọi ↻ đang hiện cùng xoay; timebox đẩy được thì mất ↻; offline thì icon thôi xoay và nằm lại, không báo. Đang lỗi kết nối thì bấm ↻ chạy flow "Kết nối lại" (FR-GC-23) (GC-13).
Truy về: NT-GC-06

### Sửa bên Google

**FR-GC-17** Sự kiện của một timebox chưa diễn ra đổi giờ trong cùng ngày làm việc thì timebox đổi theo. Chuyển sang hôm nay hay một ngày tương lai khác thì việc được dời có chủ đích sang ngày đó (số ngày bị hoãn đếm lại), timebox lấy giờ mới và các timebox chưa diễn ra khác của việc bị gỡ (như FR-BL-23); việc đã xong thì thành chưa xong ở ngày đó (như FR-BL-13). Chuyển về một giờ đã qua trong hôm nay thì đổi theo, việc vẫn chưa xong. Kế hoạch không đổi trong mọi trường hợp này (GC-12).
Truy về: NT-GC-05

**FR-GC-18** Sự kiện của một timebox chưa diễn ra bị xoá bên Google thì app gỡ timebox, việc giữ ngày dự định. Đổi tiêu đề hay nội dung khác của sự kiện thì app bỏ qua và ghi đè lại trong lượt đó (GC-12).
Truy về: NT-GC-05

**FR-GC-19** Sự kiện của một timebox chưa diễn ra bị chuyển về một ngày trước hôm nay thì app không dời việc, việc không thành Hoàn thành, và lượt đó trả sự kiện về giờ cũ; luật thả vào ngày đã qua (FR-BL-12) không áp cho sửa bên Google. Sự kiện của một timebox đã qua đổi giờ (kể cả sang ngày khác) thì app bỏ qua và ghi đè lại; bị xoá thì timebox giữ nguyên, chỉ mất liên kết, app không ghi lại sự kiện (GC-12, #19).
Truy về: NT-GC-05

**FR-GC-20** Hai bên cùng sửa giữa hai lượt thì lần sửa sau cùng thắng, so `updated` của sự kiện với `updated_at` của timebox; luật của FR-GC-19 đứng trước luật này. Mỗi thay đổi nhận từ Google ghi vào nhật ký hoạt động với tác nhân "hệ thống", nguồn Google Calendar; không có toast, không vào lịch sử Hoàn tác (FR-VIEC-56) (GC-12).
Truy về: NT-GC-05

### Lỗi kết nối và kết nối lại

**FR-GC-21** Kết nối chuyển sang lỗi kết nối khi Google trả `invalid_grant`, khi gặp 403 do quyền bị thu hồi, và khi thiếu scope (FR-GC-05); 5xx, 429 và mạng đứt không phải lỗi kết nối (FR-GC-09). Khi lỗi kết nối, app ngừng kéo và đẩy; dữ liệu của hồ sơ không đổi; phần kết nối hiện như FR-GC-01 (GC-05).
Truy về: NT-GC-07

**FR-GC-22** Khi lỗi kết nối, màn Lịch (mọi kiểu xem) và tab Lịch (mọi màn) có một dòng báo ở đầu lịch, cùng kiểu dòng báo của FR-BL-19, câu "Lỗi kết nối Google Calendar" hoặc "Thiếu quyền truy cập lịch" khi thiếu scope, kèm nút "Kết nối lại". Dòng báo không đóng được, mất khi kết nối lại thành công hay ngắt kết nối; cùng hiện với dòng báo cần mạng thì nằm trên. Dòng báo cần mạng của FR-BL-19 chỉ hiện khi offline: có mạng mà lỗi kết nối thì ngày ngoài phạm vi bản sao chỉ có dòng báo lỗi kết nối. Lịch ở mép phải màn Tập trung không có dòng báo này (FR-TT-31). Không có thông báo Windows, không có toast. Bản sao sự kiện vẫn hiện và vẫn là giờ bận; timebox đổi trong lúc này mang cờ "cần đẩy" và hiện ↻ (GC-05).
Truy về: NT-GC-07

**FR-GC-23** "Kết nối lại" (ở phần kết nối, ở dòng báo, hay ↻ khi lỗi kết nối) chạy flow của FR-GC-03, xin đủ ba scope; trong lúc chờ, dòng báo vẫn nằm. Huỷ, từ chối hay đổi mã thất bại thì về lại lỗi kết nối; vẫn thiếu scope thì vẫn lỗi kết nối với câu thiếu quyền. Thành công với cùng tài khoản (so ID lịch chính): lịch Snow Rise cũ còn truy cập được thì dùng tiếp, không thì tạo lịch mới và ghi lại timebox chưa diễn ra như FR-GC-27; lựa chọn lịch giữ nguyên, chưa từng có lựa chọn thì chọn theo cờ `selected`; rồi app chạy một lượt (FR-GC-09). Không báo (GC-16, ADR-0027).
Truy về: NT-GC-07, NT-GC-09

**FR-GC-24** "Kết nối lại" thành công với một tài khoản khác thì coi như kết nối lần đầu: app xoá bản sao sự kiện của tài khoản cũ, chọn lịch theo cờ `selected`, tạo lịch Snow Rise mới, bỏ ID sự kiện cũ trên timebox và ghi lại các timebox chưa diễn ra; lịch trên tài khoản cũ nằm lại. Không báo (GC-16, ADR-0027).
Truy về: NT-GC-07

### Ngắt kết nối

**FR-GC-25** Bấm "Ngắt kết nối" thì app không hỏi, xoá lịch Snow Rise trên Google, thu hồi token với Google, xoá token trong Credential Manager, xoá bản sao sự kiện ngoài, ID sự kiện và cờ "cần đẩy" trên timebox, lựa chọn lịch và ID lịch Snow Rise. Timebox trong app giữ nguyên. Phần kết nối về nút "Kết nối Google Calendar"; menu `Hiện lịch` theo FR-GC-02 khi chưa kết nối; mọi ↻ và dòng báo lỗi kết nối biến mất. Lần kết nối sau là lần đầu (FR-GC-06) (GC-14, ADR-0027).
Truy về: NT-GC-08

**FR-GC-26** Offline thì nút "Ngắt kết nối" bị disable. Đang lỗi kết nối do `invalid_grant` hay 403 thì app chỉ dọn trên máy (mọi thứ ở FR-GC-25 trừ xoá lịch và thu hồi token); lịch Snow Rise nằm lại trên Google. Đang lỗi kết nối do thiếu scope thì app vẫn thu hồi token và xoá lịch Snow Rise nếu có và còn quyền (không xoá được thì lịch nằm lại), rồi dọn trên máy như FR-GC-25. Đang chạy lượt thì lượt dừng. Xoá lịch trên Google thất bại giữa chừng thì app vẫn dọn trên máy như khi lỗi kết nối (GC-14, ADR-0027).
Truy về: NT-GC-08

### Vòng đời lịch Snow Rise

**FR-GC-27** Lượt kéo thấy lịch Snow Rise đã mất (404, 410, hoặc không còn trong danh sách lịch) thì không gỡ timebox nào; app tạo lại lịch ngay trong lượt đó, tối đa một lần mỗi lượt, lưu ID mới, ghi lại mọi timebox chưa diễn ra; timebox đã qua mất liên kết. Không báo, không ghi nhật ký hoạt động. App nhận lịch bằng ID: người dùng đổi tên hay ẩn lịch bên Google thì app không làm gì (GC-15, ADR-0027).
Truy về: NT-GC-09

**FR-GC-28** Sau khi nhập dữ liệu, kể cả khôi phục từ bản sao lưu (FR-DL-17, 25, 27), kết nối Google giữ nguyên; ID lịch Snow Rise và lịch được chọn lấy theo file. Ngay sau khi nhập, hoặc ở lần kết nối thành công kế tiếp nếu lúc nhập chưa kết nối hay đang lỗi kết nối, app: dùng lịch Snow Rise trong file nếu có trên tài khoản, không thì tạo mới (file không có ID cũng vậy), và xoá lịch Snow Rise đang dùng trước khi nhập nếu khác; đối chiếu một lần lấy dữ liệu vừa nhập làm chuẩn (sự kiện không khớp timebox nào thì xoá, timebox chưa diễn ra thiếu sự kiện thì ghi lại, không gỡ timebox nào); bỏ lịch được chọn mà tài khoản không có, không còn lịch nào thì chọn theo cờ `selected`. Không báo (GC-17, ADR-0027).
Truy về: NT-GC-09

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-GC-01 | FR-GC-01, 02, 03, 04, 06 |
| NT-GC-02 | FR-GC-07, 08 |
| NT-GC-03 | FR-GC-09, 10, 11 |
| NT-GC-04 | FR-GC-06, 12, 13, 14 |
| NT-GC-05 | FR-GC-17, 18, 19, 20 |
| NT-GC-06 | FR-GC-14, 15, 16 |
| NT-GC-07 | FR-GC-05, 21, 22, 23, 24 |
| NT-GC-08 | FR-GC-25, 26 |
| NT-GC-09 | FR-GC-23, 27, 28 |

## 7. Điểm suy ra khi viết

Mọi điểm đã duyệt theo đề xuất 05/12/2026 ở #65. Mỗi điểm ghi câu đề xuất và FR chứa nó.

### Khác câu nguồn

Phát hiện khi review, đánh số tiếp theo danh sách bên dưới. Đã duyệt theo đề xuất; FR và SRS sửa theo (GC-02, GC-06, GC-14).

30. **Lịch "Snow Rise" cũ ở lần kết nối đầu.** GC-06 chọn sẵn theo cờ `selected` ở lần kết nối đầu; GC-16 và ADR-0027 nói lịch Snow Rise cũ còn sót "mặc định không được chọn". Lúc đó app chưa lưu ID nào, nên chỉ nhận ra lịch cũ bằng tên. **Đề xuất:** ở lần kết nối đầu, lịch tên đúng "Snow Rise" không được chọn dù cờ `selected` là có; điểm 9 (nhận bằng ID, không bằng tên) chỉ áp cho lịch Snow Rise đang dùng. Phương án khác: lần đầu theo `selected`, lịch cũ có thể được chọn và sự kiện cũ của nó thành giờ bận (FR-GC-06, 07; GC-06).
31. **Thiếu scope `calendar.calendarlist.readonly`.** GC-02 nhận ra tài khoản bằng lịch chính "trong danh sách lịch", mà đọc danh sách lịch cần đúng scope này. **Đề xuất:** thiếu scope này thì phần kết nối không có tên tài khoản, chỉ "Lỗi kết nối", "Ngắt kết nối", "Kết nối lại"; dòng báo vẫn là "Thiếu quyền truy cập lịch"; "Kết nối lại" thành công mới so cùng hay khác tài khoản. Nếu trước đó đã có tài khoản (kết nối lại mà bỏ tick) thì giữ tên cũ (FR-GC-01, 05; GC-02).
32. **Ngắt kết nối khi lỗi kết nối do thiếu scope.** GC-14: "Đang lỗi kết nối thì chỉ dọn trên máy; lịch Snow Rise nằm lại trên Google vì app không còn quyền". Với thiếu scope thì token vẫn còn hiệu lực và có thể vẫn còn quyền xoá lịch. Theo câu nguồn thì token hợp lệ nằm lại trên Google. **Đề xuất:** thiếu scope thì vẫn thu hồi token, và xoá lịch Snow Rise nếu có và còn quyền; chỉ `invalid_grant` và 403 mới chỉ dọn trên máy (FR-GC-26; GC-14, ghi chú vào ADR-0027).

### Từ comment kết quả của #19

Chín điểm suy ra ở cuối comment kết quả #19, viết vào FR như đề xuất:

1. **"Gộp các thay đổi trong vài giây"** lấy 2 giây (FR-GC-14).
2. **Thiếu scope thì giữ token đã cấp**, không thu hồi; "Kết nối lại" xin lại đủ ba scope (FR-GC-05).
3. **Đang lỗi kết nối, mục Lịch vẫn hiện tên tài khoản và "Ngắt kết nối"**; không hiện danh sách lịch (FR-GC-01).
4. **Thoát app trong lúc "Đang chờ trình duyệt…"** thì huỷ lần kết nối đó (FR-GC-03).
5. **Ngắt kết nối giữa lúc đang chạy lượt:** lượt dừng, phần đã ghi lên Google nằm trên lịch sắp bị xoá (FR-GC-26).
6. **Tạo lại lịch Snow Rise không ghi nhật ký hoạt động**, vì không việc nào đổi (FR-GC-27).
7. **Việc đã xong mà còn timebox chưa diễn ra** thì sự kiện vẫn nằm trên Google theo GC-11 (FR-GC-13).
8. **Lịch Snow Rise tạo theo timezone của hồ sơ**; màu do Google tự chọn (FR-GC-06).
9. **App không đổi tên lịch Snow Rise** khi người dùng đổi tên nó bên Google; app nhận lịch bằng ID (FR-GC-07, 27).

### Phát sinh khi viết file này

Ghi timebox và lượt:

10. **Luật ghi và luật sửa bên Google dùng mốc giờ kết thúc:** timebox kết thúc sau bây giờ, kể cả timebox đang diễn ra, được ghi và xử lý như chưa diễn ra; timebox đã kết thúc là đã qua. Để timebox đang làm vẫn hiện trên điện thoại. Mốc này không định nghĩa lại "chưa diễn ra" của nhóm khác (FR-BL-32, FR-DRIFT-28 tách riêng timebox đang diễn ra). Sửa khi review: bản đầu định nghĩa lại từ dùng chung (FR-GC-12, 19).
11. **Timebox đã có sự kiện thì sự kiện đi theo mọi thay đổi trong app, kể cả khi đã qua**: kéo timebox sang ngày đã qua để log (ADR-0019), timer kéo dài hay cắt timebox. Timebox đã qua chưa có sự kiện (mới tạo ở ngày đã qua, hay mất liên kết) thì không ghi ("không ghi bù") chừng nào nó còn đã qua; kéo nó thành chưa diễn ra thì ghi. Sửa khi review. Cùng hướng với GC-12: với timebox đã qua, app là chuẩn và ghi đè Google (FR-GC-12).
12. **Đổi tiêu đề việc thì ghi lại tiêu đề của mọi sự kiện của việc**, vì sự kiện mang tiêu đề việc (GC-11); offline thì các timebox đó thành chưa đồng bộ (FR-GC-12).
13. **Một lượt đọc trước rồi đẩy sau**, để luật "lần sửa sau cùng thắng" so được hai bên trước khi ghi; mỗi lúc một lượt, bấm khi đang chạy không thêm lượt (FR-GC-09).
14. **Lần đẩy ngay không xoay nút "Đồng bộ ngay"**, và ↻ không hiện trong 2 giây gộp hay lúc đang đẩy; ↻ chỉ hiện khi đẩy thất bại hoặc khi đổi lúc offline hay lỗi kết nối. Không thì mỗi lần kéo timebox, ↻ nháy lên rồi tắt. Timebox đã có ↻ thì giữ ↻ tới khi đẩy được và xoay trong lúc lượt chạy (sửa khi review: hai FR từng cho hai kết quả) (FR-GC-14, 15, 16).

Nút ↻:

15. **Block nhỏ ẩn giờ rồi tiêu đề trước, ↻ không bị ẩn** (FR-GC-15). Kích thước tối thiểu của vùng bấm do design chốt. FR-BL-26 sửa theo.
16. **Bấm ↻ không làm block thành đang chọn** (thêm vào "không mở Chi tiết việc, không kéo khối" của #19), để Delete ngay sau đó không gỡ nhầm timebox; mọi ↻ đang hiện cùng xoay, vì một lượt đẩy mọi timebox chưa đồng bộ (FR-GC-16). FR-BL-27 sửa theo.
17. **↻ và dòng báo lỗi kết nối không có ở lịch mép phải màn Tập trung** (GC-13 liệt kê đủ chỗ có nút; lịch đó không kéo, co, thả được). FR-TT-31 sửa theo. Không có phím riêng cho ↻; bằng bàn phím thì dùng "Đồng bộ ngay" ở mục Lịch (A11Y-01) (FR-GC-15).

Sửa bên Google:

18. **Sự kiện chuyển sang ngày khác bên Google gỡ các timebox chưa diễn ra khác của việc**, như mọi thao tác đặt timebox vào ngày khác (FR-BL-23); không có toast, vì thay đổi từ Google không vào lịch sử Hoàn tác (FR-GC-17).
19. **Sự kiện của việc đã xong chuyển sang hôm nay hay ngày tương lai khác** thì việc thành chưa xong ở ngày đó, như kéo việc đã xong trong app (FR-BL-13). Trường hợp hiếm: việc đã xong chỉ còn timebox chưa diễn ra khi được thả vào giờ sau của chính ngày nó xong. Phương án khác: trả sự kiện về giờ cũ như ngày đã qua, để Google không đổi được trạng thái xong (FR-GC-17).
20. **Đổi tiêu đề bên Google thì app ghi đè ngay trong lượt đó**, không đợi lượt sau, nên timebox không hiện ↻ vì chuyện này (FR-GC-18).

Lỗi kết nối và kết nối:

21. **Câu của dòng báo khi token chết** là "Lỗi kết nối Google Calendar" (nhãn làm việc; #19 chỉ cho câu thiếu scope). Dòng báo không có nút đóng; có ở mọi kiểu xem của màn Lịch, kể cả Tháng, và ở tab Lịch mọi màn; cùng hiện với dòng báo cần mạng (FR-BL-19) thì nằm trên; có mạng mà lỗi kết nối thì không hiện dòng báo cần mạng, để không báo sai lý do (FR-GC-22).
22. **Nút "Kết nối Google Calendar" không disable khi offline** (#19 chỉ disable "Đồng bộ ngay" và "Ngắt kết nối"); trình duyệt tự báo không có mạng. **Đổi mã thất bại** sau khi người dùng đã đồng ý thì về lại nút kết nối, không chữ, như từ chối (FR-GC-03).
23. **Bật một lịch khi offline:** ô chọn vẫn đổi, sự kiện tới ở lượt có mạng kế tiếp; tắt khi offline thì xoá bản sao ngay (FR-GC-07).
24. **Xoá lịch trên Google thất bại giữa chừng lúc ngắt kết nối** (mạng đứt sau khi bấm): app vẫn dọn trên máy như khi lỗi kết nối, lịch nằm lại (FR-GC-26).
25. **Nhập dữ liệu khi đang lỗi kết nối** thì đối chiếu ở lần kết nối thành công kế tiếp, như khi chưa kết nối. **File không có ID lịch Snow Rise** (hồ sơ trong file chưa từng kết nối) cũng là "không có trên tài khoản": app tạo lịch mới và xoá lịch đang dùng, đúng câu chữ GC-17. Phương án khác: dùng tiếp lịch đang dùng, đỡ một lần xoá và tạo lịch (FR-GC-28).
26. **"Kết nối lại" ở GC-16 là thao tác đi từ lỗi kết nối.** Sau "Ngắt kết nối", lần kết nối sau luôn là lần đầu (GC-14), vì lịch cũ đã bị xoá; nhánh "dùng tiếp lịch cũ" chỉ chạy khi kết nối lại từ lỗi kết nối. Vì vậy ngắt kết nối xoá cả ID lịch Snow Rise (GC-14 không liệt kê ID này); ngắt lúc đang lỗi kết nối thì lần sau tạo lịch mới, lịch cũ nằm lại thành lịch thường (FR-GC-23, 24, 25).
27. **Trong lúc chờ trình duyệt của "Kết nối lại"**, dòng báo đầu lịch vẫn nằm; Huỷ thì về lại lỗi kết nối (FR-GC-23).
28. **Menu `Hiện lịch` khi lỗi kết nối** vẫn liệt kê các lịch được chọn và dòng cuối là `Quản lý lịch…`, vì bản sao vẫn hiện (FR-GC-02).
33. **Kết nối lại mà chưa từng có lựa chọn lịch** (lần đầu đã thiếu scope) thì chọn theo cờ `selected` như GC-06, không để trống. Thêm khi review (FR-GC-23).

Test:

29. **Google giả cho test Giao diện.** Đề xuất thêm vào SRS một yêu cầu TEST-05: bản build test trỏ được địa chỉ OAuth và API của Google sang một Google giả chạy trên máy (như TEST-03 với lệnh `claude`), giả được mất mạng và có mạng lại. Không có nó thì mọi test Giao diện ở `tests/lich-google.md` phải chạy Thủ công với tài khoản Google thật, và các nhánh 5xx, 429, `invalid_grant`, 410 khó dựng tay. Đã thêm TEST-05 vào SRS mục 5.6.
