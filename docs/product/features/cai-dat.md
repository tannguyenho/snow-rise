# Nhóm Cài đặt

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#79); sửa FR-CD-03, 08, 13 theo #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Flow, checklist nghiệm thu và FR của màn Cài đặt: lối vào và khung, mười mục (Chung, Lịch, Channel, Thông báo, Agent, Windows, Tập trung, Dữ liệu, Thùng rác, Cập nhật), cập nhật app trong Cài đặt và đổi timezone. Nguồn là comment kết quả grilling ở #74, [ADR-0030](../../adr/0030-tu-cap-nhat-tu-github-releases.md) (tự cập nhật từ GitHub Releases), [ADR-0031](../../adr/0031-doi-timezone-hom-nay-khong-di-lui.md) (đổi timezone: hôm nay không đi lùi), cùng các dòng ghi chú 08/12/2026 ở cuối [ADR-0002](../../adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md) (tab Agent luôn hiện), [ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md) và [ADR-0029](../../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md) (một giờ làm cho mọi ngày, ngày làm việc cố định). Cài đặt và loại của nó (của hồ sơ, của máy) theo [SRS mục 2.4](../SRS.md#24-cài-đặt); timezone theo CLD-03; cập nhật theo UPD-03, PRIV-02, TEST-06. Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md) mục **Ngày làm việc**, **Lịch làm việc**, **Nghỉ**, **Thùng rác**, **Cài đặt của hồ sơ**, **Cài đặt của máy**. Test case: [`tests/cai-dat.md`](../tests/cai-dat.md).

Cả nhóm là **Bắt buộc**.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Lối vào ⚙, đường vào thẳng, khung màn Cài đặt, thứ tự mười mục, tự lưu, cách ra | Thanh điều hướng trái, thanh bên của các màn khác: [`hom-nay.md`](hom-nay.md) FR-HN-01, PRD mục 5.1 |
| Mục Chung: Giao diện, Mở vào màn (màn mở app), Ẩn việc đã xong ở Hôm nay | Cách mở app (Start, mở lần hai, khay, installer): [`windows.md`](windows.md) FR-WIN-02, 03, 09. Nhóm đã xong, thanh tiến độ của màn Hôm nay: [`hom-nay.md`](hom-nay.md) FR-HN-10, 11, 19 |
| Mục Lịch: phần giờ làm (thanh trượt), bố cục của mục | Phần kết nối Google của mục Lịch: [`lich-google.md`](lich-google.md) mục 3.1, FR-GC-01 đến 07, 25, 26. Giờ làm dùng ra sao (tô nhạt, timebox tạm): [`bang-va-lich.md`](bang-va-lich.md) FR-BL-02, 28. Thanh trượt ở onboarding: [`onboarding.md`](onboarding.md) FR-OB-11, 12 |
| Chỗ của mục Channel, Thông báo, Windows trong khung | Nội dung các mục đó: Channel [`viec.md`](viec.md) FR-VIEC-62, 63, 74; Thông báo [`thong-bao.md`](thong-bao.md) FR-TB-32 đến 37; Windows [`windows.md`](windows.md) FR-WIN-25 đến 30, 34 |
| Mục Agent: khối trạng thái dò, công tắc tắt mọi lịch chạy | Luật dò, tab Agent luôn hiện, khối hướng dẫn kết nối ở tab: [`agent.md`](agent.md) FR-AG-01, 02. Lịch chạy: FR-AG-48, 49. Màn Kết nối agent của onboarding: [`onboarding.md`](onboarding.md) FR-OB-18 đến 22 |
| Mục Tập trung: bốn dòng | Timer, màn Tập trung, nghỉ, widget dùng các cài đặt này ra sao: [`tap-trung.md`](tap-trung.md) FR-TT-01, 13, 25, 26, 27, 29, 30 |
| Chỗ của mục Dữ liệu trong khung | Nội dung mục Dữ liệu (thư mục sao lưu, danh sách bản sao lưu, xuất, nhập): [`du-lieu.md`](du-lieu.md) FR-DL-09 đến 14, 20 |
| Mục Thùng rác trong Cài đặt | Xoá, khôi phục, purge, popup chỉ đọc: [`viec.md`](viec.md) mục 3.9, FR-VIEC-17, 49 đến 52 |
| Mục Cập nhật: kiểm, tải, cài, giữ installer cũ | Installer NSIS, chữ ký số Windows, gỡ app: UPD-01, UPD-02, UPD-04. Migration, bản sao DB: CLD-12. Thoát hẳn: [`windows.md`](windows.md) FR-WIN-06, 07 |
| Đổi timezone: hôm nay không đi lùi, giờ hiển thị theo timezone mới | Timebox đã sinh giữ thời điểm, hạn chót chỉ có ngày giữ ngày: [ADR-0011](../../adr/0011-doi-timezone-timebox-giu-thoi-diem-han-chot-giu-ngay.md), SRS mục 2.3. Quy tắc lúc sang ngày: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-01. Lời nhắc một lần mỗi ngày: [`thong-bao.md`](thong-bao.md) FR-TB-31 |
| Bàn phím trong Cài đặt | Yêu cầu trợ năng chung A11Y-01 đến 05: [`tests/chung.md`](../tests/chung.md) |

## 2. Bố cục

Màn Cài đặt nằm trong vùng chính. Thanh điều hướng trái vẫn hiện, icon ⚙ ở cuối thanh đang chọn. Không có thanh bên phải. Cột danh sách mục ở bên trái, nội dung của mục đang chọn ở bên phải.

```
┌───────────┬──────────────┬──────────────────────────────────────────┐
│ Hôm nay   │ Chung      ◀ │ Giao diện          [ Theo hệ thống ▾ ]   │
│ Bảng      │ Lịch         │ Mở vào màn         [ Hôm nay ▾ ]         │
│ Lịch      │ Channel      │ Ẩn việc đã xong ở Hôm nay       [ ○ ]    │
│ Tập trung │ Thông báo    │                                          │
│ Lưu trữ   │ Agent        │                                          │
│           │ Windows      │                                          │
│           │ Tập trung    │                                          │
│           │ Dữ liệu      │                                          │
│           │ Thùng rác    │                                          │
│ ───────── │ Cập nhật     │                                          │
│ ⚙ (chọn)  │              │                                          │
└───────────┴──────────────┴──────────────────────────────────────────┘
 thanh trái   cột mục         nội dung mục
```

**Mục Lịch**

```
│ Giờ làm                                                  │
│                    09:00 – 18:00                         │  số lớn, tnum
│ ──────●━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━●──────        │  thanh trượt hai đầu
│ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |     │  như màn Chọn giờ
│ 00       03       06       09       12       15  …  24   │  làm việc
│ ──────────────────────────────────────────────────────── │
│ Google Calendar                                          │  phần kết nối:
│ ten@gmail.com                       [Ngắt kết nối]       │  lich-google.md
│ [↻ Đồng bộ ngay]                                         │  mục 2
│ ● Cá nhân                                       [x]      │
```

**Mục Agent**

```
│ ┌──────────────────────────────────────────────────────┐ │
│ │ ◌ Đang tìm Claude Code…                              │ │  đang dò
│ │ ✓ Đã tìm thấy Claude Code · 2.1.4                    │ │  đạt
│ │ Chưa cài Claude Code                                 │ │  chưa đạt
│ │ Cách cài                         [ Kiểm tra lại ]    │ │
│ └──────────────────────────────────────────────────────┘ │
│ Tắt mọi lịch chạy                                 [ ○ ]  │
```

**Mục Tập trung**

```
│ Vào màn Tập trung khi bấm ▶                       [ ● ]  │
│ Thời lượng nghỉ                            [ 5 phút ▾ ]  │
│ Hiện việc đang bấm giờ khi rời Snow Rise          [ ● ]  │
│ Tiếng chuông                                      [ ● ]  │
```

**Mục Thùng rác**

```
│ Gọi thợ sửa máy lạnh   #Cá nhân   Xoá 08/12 · còn 30 ngày  [Khôi phục] │
│ Viết báo cáo tuần      #Công việc Xoá 05/12 · còn 27 ngày  [Khôi phục] │
```

**Mục Cập nhật** (một dòng trạng thái mỗi lúc)

```
│ Snow Rise 1.0.2                                  [ Kiểm tra ]  │
│ ◌ Đang kiểm…                                                   │  đang kiểm
│ Có bản 1.0.3                                     [ Cập nhật ]  │  có bản mới
│ Đã là bản mới nhất                                             │  đã mới nhất
│ Đang tải bản 1.0.3   ████████░░░░ 64%                          │  đang tải
│                                                                │  offline (chưa từng kiểm được): không dòng nào
```

## 3. Flow

### 3.1 Cài đặt dùng làm gì

Nguồn: #74.

- Cài đặt hiếm khi mở và luôn mở có chủ đích, thường từ một đường vào thẳng. Vì vậy không có trang tổng quan, không có ô tìm kiếm.
- Bản 1.0 chỉ chứa cài đặt của các tính năng đã chốt, cộng bốn cài đặt mới ở mục Chung và mục Tập trung. Các cài đặt khác ghi ở PRD mục 7 "Sau 1.0".

### 3.2 Lối vào và khung

Nguồn: #74, PRD mục 5.1, 6.1.

1. **Lối vào** là icon ⚙ không chữ ở cuối thanh điều hướng trái. Thùng rác không còn trên thanh trái; nó là một mục của Cài đặt (mục 3.8).
2. Bấm ⚙ luôn mở mục **Chung**, không nhớ mục đã xem lần trước.
3. **Đường vào thẳng** mở đúng mục của nó:

| Đường vào | Mở |
|---|---|
| Mục "Quản lý channel" ở cuối dropdown channel (popup Thêm việc, Thêm mục tiêu, Chi tiết việc, Chi tiết mục tiêu, cửa sổ Thêm việc nhanh; FR-VIEC-61) | Mục Channel |
| Dòng cuối menu `Hiện lịch` (`Quản lý lịch…` hay `Kết nối Google Calendar…`) ở header tab Lịch của thanh bên và header màn Lịch (FR-GC-02) | Mục Lịch, cuộn tới phần kết nối Google |
| ⚙ khi hover ⏸ hay ▶ của widget nổi (FR-TT-29) | Cửa sổ app lên trước, ở mục Tập trung |
| Thông báo hay toast "Không sao lưu được dữ liệu" ([`du-lieu.md`](du-lieu.md) FR-DL-20) | Cửa sổ app lên trước, ở mục Dữ liệu |

4. **Khung:** Cài đặt mở trong vùng chính; thanh trái vẫn hiện với ⚙ đang chọn; không có thanh bên phải. Cột danh sách mục ở bên trái, mục đang chọn được tô; nội dung mục ở bên phải. Bấm một mục trong cột thì nội dung đổi sang mục đó.
5. **Mười mục** theo thứ tự: Chung, Lịch, Channel, Thông báo, Agent, Windows, Tập trung, Dữ liệu, Thùng rác, Cập nhật.
6. **Tự lưu:** mọi thay đổi được lưu và áp ngay lúc đổi. Không có nút Lưu hay Huỷ.
7. **Ra:**
   - bấm một mục của thanh trái, hay Ctrl+1 đến 5 (bảng phím ở [`viec.md`](viec.md) mục 3.14);
   - vào bằng đường vào thẳng thì nút lùi của chuột hoặc Alt+← về màn trước, hiện lại như lúc rời. Vào từ popup Thêm việc hay Thêm mục tiêu thì popup mở lại, trống (FR-VIEC-61); vào từ Chi tiết việc hay Chi tiết mục tiêu thì chuỗi popup đã đóng, không mở lại;
   - vào bằng ⚙ thì nút lùi của chuột và Alt+← không làm gì (điểm 9). Vào từ cửa sổ Thêm việc nhanh (FR-VIEC-61) cũng vậy, vì không có đường quay lại cửa sổ nhanh (điểm 28);
   - popup Chi tiết việc mở từ mục Thùng rác đang hiện thì nút lùi của chuột, Alt+← và Esc theo luật popup ([ADR-0005](../../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md)): đóng popup, chưa rời Cài đặt;
   - Esc không làm gì ở cấp màn. Esc vẫn đóng dialog hay dropdown đang mở (vd. dialog xoá channel, FR-VIEC-63) và huỷ ô phím đang chờ ở mục Windows (FR-WIN-26) (điểm 10).
8. Đổi mục trong cột rồi lùi thì vẫn về màn trước Cài đặt, không về mục đã xem trước (điểm 9).

### 3.3 Mục Chung

Nguồn: #74, SRS mục 2.4. Ba dòng theo thứ tự, cả ba là cài đặt của máy (điểm 2).

| Dòng | Giá trị | Mặc định |
|---|---|---|
| Giao diện | Theo hệ thống, Sáng, Tối | Theo hệ thống |
| Mở vào màn | Hôm nay, Bảng, Lịch | Hôm nay |
| Ẩn việc đã xong ở Hôm nay | Công tắc | Tắt |

**Giao diện:** Sáng và Tối áp ngay cho cửa sổ app, widget nổi và cửa sổ Thêm việc nhanh. Theo hệ thống đi theo chế độ màu ứng dụng của Windows, và đổi ngay khi Windows đổi (điểm 11). Onboarding, lúc chưa có cài đặt nào, luôn theo Windows (FR-OB-02).

**Màn mở app** (dòng "Mở vào màn" ở mục Chung; #100) áp khi mở app bằng tay (PRD mục 5.4):

| Cách mở | Màn mở ra |
|---|---|
| Menu Start, shortcut khi app chưa chạy (sau Splash, FR-OB-08), ô "Chạy Snow Rise" của installer (FR-WIN-03) | Màn mở app |
| Mở lần hai khi app đang chạy (FR-WIN-02) | Màn mở app, kể cả khi cửa sổ đang hiện ở màn khác |
| Bấm icon khay khi cửa sổ đang ẩn (FR-WIN-09) | Màn mở app |
| Bấm icon khay khi cửa sổ đang hiện hay thu nhỏ | Giữ màn đang xem (FR-WIN-09) |
| Bấm toast hay thông báo Windows | Theo PRD mục 5.4, không theo Màn mở app (điểm 1) |
| Vừa xong onboarding | Hôm nay (FR-OB-21, 22), không theo Màn mở app (điểm 1) |
| App tự mở lại sau khi cập nhật (mục 3.9) | Màn mở app, như mở bằng tay (điểm 27) |
| Nhập hay khôi phục dữ liệu xong, kể cả ở màn Khôi phục dữ liệu và khôi phục ở màn Giới thiệu của onboarding ([`du-lieu.md`](du-lieu.md) FR-DL-17, 25, 27) | Màn mở app (#23) |

- Mở ra màn mở app thì như bấm mục đó ở thanh trái: chuỗi popup đang mở đóng, nội dung đang viết trong popup Thêm việc mất, timer vẫn chạy (FR-WIN-02).

**Ẩn việc đã xong ở Hôm nay:**

- Bật thì nhóm đã xong không hiện ở màn Hôm nay khi xem hôm nay.
- Giữ nguyên, không ẩn gì: màn Hôm nay khi xem ngày đã qua hay ngày sắp tới; cột hôm nay ở Bảng (nhóm đã xong mờ, dưới nhóm chưa xong); tab Hôm nay ở thanh bên; màn Lịch và tab Lịch (timebox việc xong mờ, đúng giờ).
- Thanh tiến độ và tổng `Kế hoạch / Thực tế` của ngày vẫn tính việc đã xong như khi không ẩn (FR-HN-10, 11).
- Xong một việc thì việc rời danh sách ngay, không có toast (xong việc vốn không có toast, FR-VIEC-53); Ctrl+Z vẫn hoàn tác, việc về nhóm chưa xong (điểm 4).
- Mọi việc của hôm nay đã xong thì vùng danh sách trống, thanh tiến độ vẫn hiện đầy (điểm 12).

### 3.4 Mục Lịch

Nguồn: #74, ghi chú 08/12/2026 ở ADR-0017 và ADR-0029.

- Phần **giờ làm** ở trên, phần **kết nối Google** ở dưới. Phần kết nối theo [`lich-google.md`](lich-google.md) mục 3.1 (bốn trạng thái, danh sách lịch, "Đồng bộ ngay", "Ngắt kết nối").
- **Ngày làm việc** cố định Thứ Hai–Thứ Sáu ở bản 1.0, không có chỗ sửa. Một giờ làm áp cho mọi ngày, kể cả Thứ Bảy và Chủ Nhật. Không còn giờ làm riêng từng thứ (thay FR-BL-02 cũ).
- **Giờ làm** chỉnh bằng đúng thanh trượt của màn Chọn giờ làm việc ở onboarding (FR-OB-11, 12): số lớn dạng "09:00 – 18:00", thanh trượt hai đầu 00:00–24:00 bước 15 phút, thang đo giờ, khoảng đã chọn sáng lên. Hai đầu cách nhau tối thiểu 15 phút; kéo, bấm vào thanh và phím ←/→ như FR-OB-12. Không có trường hợp giờ không hợp lệ, nên không có dòng báo lỗi. Không có tiêu đề câu hỏi và card Thời gian lập kế hoạch mỗi ngày của màn onboarding (điểm 13).
- **Thả tay là lưu.** Mỗi lần nhấn ←/→ cũng lưu ngay (điểm 14).
- Giờ mới **áp ngay cho hôm nay**: giờ Nhắc cuối ngày tính lại theo giờ kết thúc mới (FR-TB-33, theo luật đổi giờ của FR-TB-31), vùng tô nhạt ngoài giờ làm trên lịch, hàng timebox tạm tính lại (FR-BL-28). Timebox đã đặt không đổi.
- **Nhắc đầu ngày** không theo giờ làm mà theo giờ lập kế hoạch mỗi ngày (FR-OB-31, FR-TB-08; #76); chỉnh ở mục Thông báo (FR-TB-33).

### 3.5 Mục Channel, Thông báo, Windows, Dữ liệu

Nguồn: #74. Bốn mục này chỉ được ráp vào khung; nội dung nằm ở file của nhóm khác.

| Mục | Nội dung |
|---|---|
| Channel | Thêm, đổi tên, đổi màu (bảng 12 màu), kéo sắp thứ tự, xoá kèm chọn channel nhận; channel cuối không xoá được: [`viec.md`](viec.md) FR-VIEC-62, 63, 74 |
| Thông báo | Sáu dòng, mỗi dòng một công tắc; ba dòng nhắc có ô chọn giờ, Việc tới giờ và Sự kiện Google có ô chọn lúc báo, dòng Agent chỉ có công tắc: [`thong-bao.md`](thong-bao.md) FR-TB-32 đến 37 |
| Windows | Tự khởi động, phím Thêm việc nhanh, phím bấm giờ: [`windows.md`](windows.md) FR-WIN-25 đến 30, 34 |
| Dữ liệu | Thư mục sao lưu, danh sách bản sao lưu, "Xuất…", "Nhập…": [`du-lieu.md`](du-lieu.md) FR-DL-09 đến 14, 20 |

### 3.6 Mục Agent và tab Agent

Nguồn: #74, ghi chú 08/12/2026 ở ADR-0002.

1. Mục Agent có **khối trạng thái dò** Claude Code, cùng khối với màn Kết nối agent của onboarding (FR-OB-19), không có nút dưới khung:
   - đang dò: "Đang tìm Claude Code…";
   - đạt: ✓ "Đã tìm thấy Claude Code" kèm phiên bản Claude Code đang cài (điểm 5);
   - chưa đạt: một dòng lý do ("Chưa cài Claude Code", "Chưa đăng nhập Claude Code", "Cần cập nhật Claude Code"), link "Cách cài" khi chưa cài hay cần cập nhật, nút "Kiểm tra lại".
2. Mở mục Agent thì app dò (FR-AG-01); "Kiểm tra lại" dò lại. Kết quả lần dò áp cho tab Agent ngay (FR-AG-02).
3. Dưới khối là công tắc **Tắt mọi lịch chạy**, cùng một cài đặt của máy với công tắc ở đầu mục Lịch chạy của tab Agent (FR-AG-48): đổi ở một chỗ thì chỗ kia đổi theo.
4. **Tab Agent luôn hiện** ở thanh bên, kể cả khi lần dò chưa đạt. Lần dò gần nhất chưa đạt thì tab hiện khối hướng dẫn kết nối (cùng khối ở bước 1) thay cho khung trò chuyện; mở tab lúc đó thì app dò lại, đạt thì khung trò chuyện hiện ngay. Thay luật ẩn tab của FR-AG-02 cũ. Chi tiết ở [`agent.md`](agent.md) mục 3.1.
5. Các đường lui trước đây theo "tab Agent đang ẩn" nay theo "lần dò gần nhất chưa đạt": Nhắc cuối ngày, Nhắc cuối tuần (FR-TB-17), "Tiếp tục" ở màn Kết nối agent khi chưa đạt (FR-OB-20, 22), lượt theo lịch chạy (FR-AG-49).

### 3.7 Mục Tập trung

Nguồn: #74. Thay mục Widget. Bốn dòng theo thứ tự, cả bốn là cài đặt của máy (SRS mục 2.4, điểm 2).

| Dòng | Giá trị | Mặc định | Tác dụng |
|---|---|---|---|
| Vào màn Tập trung khi bấm ▶ | Công tắc | Bật | Tắt thì ▶, F hay Bắt đầu chỉ chạy timer |
| Thời lượng nghỉ | 5, 10, 15, 20, 30 phút | 5 phút | Nghỉ ở màn Tập trung và widget đếm ngược theo thời lượng này |
| Hiện việc đang bấm giờ khi rời Snow Rise | Công tắc | Bật | Như FR-TT-27, 30 |
| Tiếng chuông | Công tắc | Bật | Như FR-TT-13, 26, 30 |

- **Vào màn Tập trung khi bấm ▶ đang tắt:** ▶ hay phím F trên dòng việc, ▶ trên subtask (ở Chi tiết việc), Bắt đầu trong Chi tiết việc chỉ chạy timer cho dòng đó (FR-TT-10). Popup đang mở vẫn mở, người dùng ở lại màn đang xem. Vào màn Tập trung từ thanh trái, Ctrl+4 hay bấm widget vẫn như cũ (FR-TT-02, 29). Sửa FR-TT-01.
- **Thời lượng nghỉ:** nút nghỉ ghi "Nghỉ" ở màn Tập trung, "Nghỉ <n> phút" khi hover widget, với n là thời lượng đã chọn; đang nghỉ thì tiêu đề widget là "Nghỉ <n> phút" (điểm 3). Đổi thời lượng khi đang nghỉ thì lần nghỉ đang chạy giữ thời lượng cũ, áp từ lần nghỉ sau (điểm 3). Sửa FR-TT-25.
- Nút ⚙ trên widget mở mục này (mục 3.2).

### 3.8 Mục Thùng rác

Nguồn: #74, [`viec.md`](viec.md) mục 3.9.

- Nội dung giữ nguyên màn Thùng rác cũ, chỉ đổi chỗ từ thanh trái vào Cài đặt: việc ở trạng thái Đã xoá trong 30 ngày, mới xoá ở trên; mỗi dòng có tiêu đề, channel, ngày xoá, "còn n ngày", nút Khôi phục (FR-VIEC-50, 51).
- Không có xoá vĩnh viễn hay "Dọn sạch".
- Bấm một việc thì mở popup Chi tiết việc ở chế độ chỉ đọc, chỉ có Khôi phục và đóng (FR-VIEC-17).
- Hai trạng thái: có việc, trống.
- Giữ Thùng rác vì đây là đường cứu duy nhất khi xoá nhầm mà phát hiện muộn: lịch sử Ctrl+Z mất khi thoát hẳn app (FR-VIEC-55).

### 3.9 Mục Cập nhật

Nguồn: #74, ADR-0030, UPD-03, PRIV-02.

- Mục hiện số phiên bản app đang chạy và nút "Kiểm tra", cộng một dòng trạng thái:

| Trạng thái | Dòng | Nút |
|---|---|---|
| Đang kiểm | "Đang kiểm…" | "Kiểm tra" disable |
| Có bản mới | "Có bản <số phiên bản>" | "Cập nhật" |
| Đã là bản mới nhất | "Đã là bản mới nhất" | |
| Đang tải | "Đang tải bản <số phiên bản>" kèm thanh tiến độ và phần trăm | "Kiểm tra" disable |
| Offline: chưa từng kiểm được | Không có dòng nào: chỉ số phiên bản và nút "Kiểm tra" | |

**Kiểm:**

1. Lần đầu mở app trong ngày (tiến trình khởi động, bằng tay hay tự chạy cùng Windows; mở lại cửa sổ đang ẩn không tính) thì app tự kiểm GitHub Releases của repo `tannguyenho/snow-rise` (điểm 15).
2. Bấm "Kiểm tra" thì kiểm lúc nào cũng được, kể cả khi hôm đó đã kiểm.
3. Chỉ tính bản ổn định: bỏ qua pre-release và draft. Bản ổn định mới nhất có số phiên bản lớn hơn bản đang chạy thì là có bản mới.
4. Không có chấm báo trên ⚙, không có toast, không có thông báo Windows. Người dùng chỉ thấy có bản mới khi mở mục Cập nhật.
5. Request tới GitHub không kèm dữ liệu nào của người dùng. Không có công tắc tắt kiểm tra (PRIV-02).
6. Lần kiểm không tới được GitHub (offline, lỗi mạng, lỗi của GitHub) thì không báo lỗi; mục hiện lại kết quả của lần kiểm được gần nhất, nên đang "Có bản …" thì nút "Cập nhật" vẫn còn. Chưa từng kiểm được thì ở trạng thái offline (điểm A). Lần kiểm hỏng không tính là đã kiểm trong ngày: lần mở app kế tiếp trong ngày kiểm lại (điểm 16).
7. App lưu thời điểm và kết quả (bản ổn định mới nhất đã thấy) của lần kiểm được gần nhất, là dữ liệu hệ thống của máy, không hiện ở giao diện, không vào file xuất. Mở app mà không kiểm (hôm đó đã kiểm được) thì mục hiện theo kết quả đã lưu (SRS mục 2.4, điểm 7).

**Cập nhật:**

1. Bấm "Cập nhật": app tải bản mới trong lúc vẫn chạy bình thường; mục hiện tiến độ. Rời Cài đặt hay đóng cửa sổ xuống khay không làm dừng lượt tải (điểm 17).
2. Tải xong và chữ ký updater đúng (mục Prototype kỹ thuật): app thoát hẳn như mục `Thoát` ở menu khay (FR-WIN-06, 07), không hỏi; timer tự dừng như FR-TT-18, lượt agent đang chạy bị ngắt (FR-AG-54).
3. Installer chạy mà người dùng không phải bấm gì. Cài xong, app tự mở lại như mở bằng tay: Splash, rồi màn mở app; không chạy onboarding vì đã có hồ sơ (CLD-05).
4. Dữ liệu giữ nguyên (UPD-04). Bản mới có schema mới thì migration chạy lúc mở lại, có bản sao DB trước migration (CLD-12).
5. **Hỏng:**
   - tải hỏng (mất mạng, file hỏng, chữ ký sai): app chạy tiếp ở bản cũ, mục về trạng thái có bản mới với nút "Cập nhật", không có dòng báo lỗi;
   - cài hỏng: bản cũ được mở lại như mở bằng tay, mục vẫn có nút "Cập nhật", không có dòng báo lỗi (điểm 18).
6. App giữ installer của bản đang chạy và bản ngay trước, xoá các bản cũ hơn (điểm 29). Không có nút quay lại bản trước; installer cũ chỉ dùng khi hỗ trợ một lỗi được báo, kèm bản sao DB trước migration (ADR-0030).
7. Cài đè bằng tay vẫn được, như trước (UPD-03, điểm 8).

**Prototype kỹ thuật** (milestone code, ADR-0030): kiểm trên Windows thật, trước khi chốt cách làm:

- installer chạy không cần bấm, cài theo user, không cần quyền admin (UPD-01);
- SmartScreen có chặn installer chạy ngầm không, vì bản 1.0 chưa ký số (UPD-02);
- app tự mở lại sau khi cài, và mở lại bản cũ khi cài hỏng;
- khoá ký updater: mỗi release có file mô tả bản mới và chữ ký, ký bằng khoá riêng của người phát hành; app chỉ cài bản có chữ ký khớp khoá công khai nằm trong app. Mất khoá riêng thì các bản đã cài không cập nhật được nữa, nên khoá phải được cất giữ ngoài repo.

### 3.10 Đổi timezone

Nguồn: #74, ADR-0031, CLD-03.

- Timezone đi theo Windows. Không hiện trong Cài đặt, không có thông báo khi đổi.
- **Giờ hiển thị** theo timezone mới ngay lúc đổi:
  - giờ làm, giờ của Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, giờ cố định của series là giờ địa phương `HH:mm`: 09:00 vẫn là 09:00 ở nơi mới;
  - timebox, hạn chót có giờ, sự kiện Google là thời điểm tuyệt đối: giờ hiện đổi theo, vd. timebox 14:00 Hà Nội hiện 16:00 ở Tokyo. Việc tới giờ và Sự kiện Google báo theo thời điểm đó, không theo `HH:mm`;
  - hạn chót chỉ có ngày giữ ngày; timebox đã sinh giữ thời điểm (ADR-0011, SRS mục 2.3).
- **Hôm nay** là ngày lớn hơn giữa ngày app đang giữ và ngày lịch theo timezone mới; không bao giờ đi lùi. Ngày đang giữ được lưu, nên thoát hẳn rồi mở lại vẫn giữ (điểm 26).
- **Ngày mới** bắt đầu lúc 00:00 theo timezone mới, ở lần đầu ngày lịch theo timezone mới lớn hơn ngày đang giữ. 00:00 không tồn tại vì giờ mùa hè thì ngày mới bắt đầu ở thời điểm đầu tiên có thật của ngày đó, vd. 01:00. Lúc đó các quy tắc sang ngày (màn tự sang ngày, trôi vào Drift, sinh lần, purge, hạn chót chỉ có ngày thành quá hạn) chạy như FR-BL-01.

| Tình huống | Hôm nay |
|---|---|
| Hà Nội 10:00 08/12 sang Tokyo (12:00 08/12) | Vẫn 08/12, kết thúc lúc 00:00 Tokyo |
| Hà Nội 23:00 08/12 sang Tokyo (01:00 09/12) | Sang 09/12 ngay lúc đổi; quy tắc sang ngày chạy luôn |
| Tokyo 05:00 09/12 sang Los Angeles (12:00 08/12) | Giữ 09/12 tới 00:00 ngày 10/12 giờ Los Angeles; ngày 09/12 dài khoảng 41 giờ (ADR-0031 ghi 43 giờ là tính nhầm, đã thêm ghi chú) |

- Mỗi lời nhắc của một ngày chỉ chạy một lần, kể cả khi ngày dài hơn 24 giờ (CLD-09, FR-TB-31): lời nhắc chạy lần đầu đồng hồ chạm giờ của nó trong ngày đang giữ; giờ đó lặp lại trong cùng ngày thì không chạy nữa (điểm 25).
- Mọi chỗ dùng "hôm nay" (màn Hôm nay, ngày dự định khi xong việc, ngày làm việc của bản ghi thời gian mới) dùng ngày đang giữ (điểm 19).

### 3.11 Bàn phím

Nguồn: A11Y-01, A11Y-05.

- Tab đi qua cột mục rồi các điều khiển của mục; ↑/↓ trong cột mục đổi mục; Enter hay Space bật công tắc, mở dropdown, bấm nút; thanh trượt giờ làm theo FR-OB-12 (điểm 20).
- Mọi công tắc, dropdown, nút có nhãn cho trình đọc màn hình (A11Y-05).
- Bản 1.0 không thêm yêu cầu trợ năng nào ngoài A11Y-01 đến 05: bỏ hai điểm đề xuất ở `tests/chung.md` (Esc trả focus về chỗ mở popup, Narrator đọc trạng thái mới khi xong việc) (#74).

## 4. Checklist nghiệm thu

- [ ] **NT-CD-01** Mở Cài đặt từ một chỗ cố định, hoặc thẳng tới đúng mục từ chỗ đang cần chỉnh; chỉnh xong là có hiệu lực, không phải bấm lưu, rồi quay lại chỗ cũ.
- [ ] **NT-CD-02** Chọn giao diện sáng, tối hay theo Windows; chọn màn thấy đầu tiên khi mở app; ẩn việc đã xong khỏi Hôm nay mà tiến độ ngày vẫn đúng.
- [ ] **NT-CD-03** Chỉnh giờ làm bằng thanh trượt; lịch và lời nhắc cuối ngày theo giờ mới ngay hôm nay.
- [ ] **NT-CD-04** Quản lý channel, lời nhắc, phím tắt toàn cục và tự khởi động ở cùng một chỗ.
- [ ] **NT-CD-05** Biết máy đã sẵn sàng cho agent chưa; chưa thì biết lý do và cách kết nối, ngay trong Cài đặt hay tab Agent; tắt được mọi lịch chạy.
- [ ] **NT-CD-06** Chọn bấm ▶ có mở màn Tập trung hay không, nghỉ bao lâu, có widget và chuông không.
- [ ] **NT-CD-07** Thấy và khôi phục việc đã xoá trong 30 ngày.
- [ ] **NT-CD-08** Biết có bản mới và cập nhật bằng một nút, không mất dữ liệu; cập nhật hỏng thì app vẫn chạy như cũ.
- [ ] **NT-CD-09** Sang múi giờ khác thì giờ trong app khớp đồng hồ nơi mình đang ở, ngày đang làm dở không lùi về hôm qua.
- [ ] **NT-CD-10** Dùng Cài đặt trọn vẹn bằng bàn phím.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Lối vào và khung

**FR-CD-01** Lối vào Cài đặt là icon ⚙ không chữ ở cuối thanh điều hướng trái. Thanh trái không có mục Thùng rác. Bấm ⚙ luôn mở mục Chung, không nhớ mục đã xem lần trước. Cài đặt không có trang tổng quan, không có ô tìm kiếm (PRD mục 5.1, #74).
Truy về: NT-CD-01

**FR-CD-02** Cài đặt mở trong vùng chính: thanh trái vẫn hiện, ⚙ đang chọn; không có thanh bên phải. Cột danh sách mục ở bên trái có mười mục theo thứ tự Chung, Lịch, Channel, Thông báo, Agent, Windows, Tập trung, Dữ liệu, Thùng rác, Cập nhật; mục đang chọn được tô; nội dung mục ở bên phải. Bấm một mục thì nội dung đổi sang mục đó (PRD mục 6.1, #74).
Truy về: NT-CD-01

**FR-CD-03** Đường vào thẳng mở đúng mục: "Quản lý channel" ở cuối dropdown channel mở mục Channel (FR-VIEC-61); `Quản lý lịch…` hay `Kết nối Google Calendar…` ở dòng cuối menu `Hiện lịch` (header tab Lịch, header màn Lịch) mở mục Lịch, cuộn tới phần kết nối Google (FR-GC-02); ⚙ của widget nổi đưa cửa sổ app lên trước ở mục Tập trung (FR-TT-29); thông báo hay toast "Không sao lưu được dữ liệu" đưa cửa sổ app lên trước ở mục Dữ liệu (FR-DL-20) (#74, #23).
Truy về: NT-CD-01

**FR-CD-04** Mọi thay đổi trong Cài đặt được lưu và áp ngay lúc đổi; không có nút Lưu hay Huỷ (#74).
Truy về: NT-CD-01

**FR-CD-05** Ra khỏi Cài đặt bằng một mục của thanh trái hay Ctrl+1 đến 5. Vào bằng đường vào thẳng thì nút lùi của chuột hoặc Alt+← về màn trước, hiện lại như lúc rời, kể cả khi đã đổi sang mục khác trong cột; popup Thêm việc, Thêm mục tiêu mở lại trống, chuỗi popup chi tiết không mở lại (FR-VIEC-61). Vào bằng ⚙ hay từ cửa sổ Thêm việc nhanh thì nút lùi của chuột và Alt+← không làm gì. Esc không làm gì ở cấp màn; Esc vẫn đóng dialog, dropdown đang mở và huỷ ô phím đang chờ (FR-WIN-26). Popup Chi tiết việc mở từ mục Thùng rác đang hiện thì nút lùi, Alt+← và Esc đóng popup theo ADR-0005, chưa rời Cài đặt (#74).
Truy về: NT-CD-01

### Mục Chung

**FR-CD-06** Mục Chung có ba dòng theo thứ tự: Giao diện (Theo hệ thống, Sáng, Tối; mặc định Theo hệ thống), Mở vào màn (màn mở app: Hôm nay, Bảng, Lịch; mặc định Hôm nay), Ẩn việc đã xong ở Hôm nay (công tắc, mặc định tắt). Cả ba là cài đặt của máy (SRS mục 2.4, #74).
Truy về: NT-CD-02

**FR-CD-07** Giao diện Sáng hay Tối áp ngay cho cửa sổ app, widget nổi và cửa sổ Thêm việc nhanh. Theo hệ thống đi theo chế độ màu ứng dụng của Windows và đổi ngay khi Windows đổi. Onboarding luôn theo Windows (FR-OB-02) (A11Y-02, #74).
Truy về: NT-CD-02

**FR-CD-08** Màn mở app áp khi mở app bằng tay: Splash xong lúc đã có hồ sơ (FR-OB-08), ô "Chạy Snow Rise" của installer (FR-WIN-03), mở lần hai khi app đang chạy (FR-WIN-02), bấm icon khay khi cửa sổ đang ẩn (FR-WIN-09), app tự mở lại sau khi cập nhật (FR-CD-25), và sau khi nhập hay khôi phục dữ liệu, kể cả ở màn Khôi phục dữ liệu và màn Giới thiệu của onboarding (FR-DL-17, 25, 27). Mở ra màn đó như bấm mục đó ở thanh trái. Không áp khi bấm toast hay thông báo Windows (theo PRD mục 5.4) và khi vừa xong onboarding bằng Xong hay Tiếp tục (vào Hôm nay, FR-OB-21, 22); khôi phục ở màn Giới thiệu không thuộc ngoại lệ này (PRD mục 5.4, #74, #23).
Truy về: NT-CD-02

**FR-CD-09** Ẩn việc đã xong ở Hôm nay đang bật thì nhóm đã xong không hiện ở màn Hôm nay khi xem hôm nay. Màn Hôm nay khi xem ngày khác, cột hôm nay ở Bảng, tab Hôm nay, màn Lịch và tab Lịch giữ nguyên. Thanh tiến độ và tổng `Kế hoạch / Thực tế` của ngày vẫn tính việc đã xong (FR-HN-10, 11). Xong một việc thì việc rời danh sách ngay, không có toast; Ctrl+Z hoàn tác thì việc về nhóm chưa xong. Mọi việc đã xong thì vùng danh sách trống và thanh tiến độ vẫn hiện, đầy (#74).
Truy về: NT-CD-02

### Mục Lịch

**FR-CD-10** Mục Lịch có phần giờ làm ở trên và phần kết nối Google ở dưới (FR-GC-01). Ngày làm việc cố định Thứ Hai–Thứ Sáu, không có chỗ sửa. Một giờ làm áp cho mọi ngày, kể cả Thứ Bảy và Chủ Nhật; không có giờ làm riêng từng thứ (SRS mục 2.4, ADR-0017, #74).
Truy về: NT-CD-03

**FR-CD-11** Phần giờ làm dùng đúng thanh trượt của màn Chọn giờ làm việc (FR-OB-11, 12): số lớn dạng "09:00 – 18:00", thanh trượt hai đầu 00:00–24:00 bước 15 phút, hai đầu cách nhau tối thiểu 15 phút, thang đo giờ; giá trị là giờ làm hiện tại. Không có câu hỏi tiêu đề và card Thời gian lập kế hoạch mỗi ngày của màn onboarding. Không có giờ làm không hợp lệ, không có dòng báo lỗi (#74).
Truy về: NT-CD-03

**FR-CD-12** Thả tay khỏi thanh trượt, hay mỗi lần nhấn ←/→, là lưu giờ làm mới và áp ngay cho hôm nay: giờ Nhắc cuối ngày tính lại theo giờ kết thúc mới theo luật đổi giờ của FR-TB-31, vùng tô nhạt ngoài giờ làm trên lịch và hàng timebox tạm tính lại (FR-BL-28). Timebox đã đặt không đổi. Giờ Nhắc đầu ngày không đổi theo giờ làm (FR-TB-08) (#74, #76).
Truy về: NT-CD-03

### Mục Channel, Thông báo, Windows, Dữ liệu

**FR-CD-13** Mục Channel có nội dung theo FR-VIEC-62, 63, 74; mục Thông báo theo FR-TB-32 đến 37; mục Windows theo FR-WIN-25 đến 30, 34. Mục Dữ liệu theo FR-DL-09 đến 14, 20 (#74, #23).
Truy về: NT-CD-04

### Mục Agent

**FR-CD-14** Mục Agent có khối trạng thái dò Claude Code, cùng khối với màn Kết nối agent (FR-OB-19) nhưng không có nút dưới khung: đang dò ("Đang tìm Claude Code…"); đạt (✓ "Đã tìm thấy Claude Code" kèm số phiên bản Claude Code); chưa đạt (một dòng lý do "Chưa cài Claude Code", "Chưa đăng nhập Claude Code" hay "Cần cập nhật Claude Code", link "Cách cài" khi chưa cài hay cần cập nhật, nút "Kiểm tra lại"). Mở mục Agent thì app dò (FR-AG-01); "Kiểm tra lại" dò lại; kết quả áp cho tab Agent ngay (FR-AG-02) (ADR-0002, #74).
Truy về: NT-CD-05

**FR-CD-15** Dưới khối trạng thái có công tắc "Tắt mọi lịch chạy", là cùng cài đặt của máy với công tắc ở đầu mục Lịch chạy của tab Agent (FR-AG-48); đổi ở chỗ này thì chỗ kia đổi theo (#74).
Truy về: NT-CD-05

### Mục Tập trung

**FR-CD-16** Mục Tập trung có bốn dòng theo thứ tự: Vào màn Tập trung khi bấm ▶ (công tắc, mặc định bật), Thời lượng nghỉ (5, 10, 15, 20, 30 phút; mặc định 5), Hiện việc đang bấm giờ khi rời Snow Rise và Tiếng chuông (công tắc, mặc định bật, như FR-TT-30). Cả bốn là cài đặt của máy. Không còn mục Widget (SRS mục 2.4, #74).
Truy về: NT-CD-06

**FR-CD-17** Vào màn Tập trung khi bấm ▶ đang tắt thì ▶ hay phím F trên dòng việc, ▶ trên subtask và Bắt đầu trong Chi tiết việc chỉ chạy timer cho dòng đó (FR-TT-10): popup đang mở vẫn mở, người dùng ở lại màn đang xem. Vào màn Tập trung từ thanh trái, Ctrl+4 hay bấm widget không đổi (FR-TT-01, 02) (#74).
Truy về: NT-CD-06

**FR-CD-18** Nghỉ ở màn Tập trung và widget đếm ngược theo Thời lượng nghỉ (FR-TT-25). Nút nghỉ ghi "Nghỉ" ở màn Tập trung, "Nghỉ <n> phút" khi hover widget, với n là thời lượng đã chọn; đang nghỉ thì tiêu đề widget là "Nghỉ <n> phút". Đổi thời lượng khi đang nghỉ thì lần nghỉ đang chạy giữ thời lượng cũ; thời lượng mới áp từ lần nghỉ sau (#74).
Truy về: NT-CD-06

### Mục Thùng rác

**FR-CD-19** Mục Thùng rác liệt kê việc ở trạng thái Đã xoá trong 30 ngày, mới xoá ở trên; mỗi dòng có tiêu đề, channel, ngày xoá, "còn n ngày", nút Khôi phục (FR-VIEC-50, 51). Không có xoá vĩnh viễn. Bấm một việc thì mở popup Chi tiết việc chỉ đọc (FR-VIEC-17). Có hai trạng thái: có việc, trống (#74).
Truy về: NT-CD-07

### Mục Cập nhật

**FR-CD-20** Mục Cập nhật hiện số phiên bản app đang chạy, nút "Kiểm tra" và một dòng trạng thái: đang kiểm ("Đang kiểm…", "Kiểm tra" disable); có bản mới ("Có bản <số phiên bản>" kèm nút "Cập nhật"); đã là bản mới nhất ("Đã là bản mới nhất"); đang tải ("Đang tải bản <số phiên bản>", thanh tiến độ và phần trăm, "Kiểm tra" disable); offline khi chưa từng kiểm được (không có dòng nào, chỉ số phiên bản) (ADR-0030, #74, #79).
Truy về: NT-CD-08

**FR-CD-21** Lần đầu app khởi động trong một ngày (bằng tay hay tự chạy cùng Windows; mở lại cửa sổ đang ẩn không tính), app tự kiểm GitHub Releases của repo `tannguyenho/snow-rise`. Bấm "Kiểm tra" thì kiểm lúc nào cũng được. Chỉ tính bản ổn định, bỏ qua pre-release và draft; bản ổn định mới nhất có số phiên bản lớn hơn bản đang chạy thì là có bản mới. Không có chấm báo trên ⚙, không có toast, không có thông báo Windows (UPD-03, ADR-0030, #74).
Truy về: NT-CD-08

**FR-CD-22** Request kiểm cập nhật không kèm dữ liệu nào của người dùng; không có công tắc tắt kiểm tra (PRIV-02, #74).
Truy về: NT-CD-08

**FR-CD-23** Lần kiểm không tới được GitHub thì không báo lỗi: mục hiện lại kết quả của lần kiểm được gần nhất, nên đang có bản mới thì nút "Cập nhật" vẫn còn; chưa từng kiểm được thì ở trạng thái offline (chỉ số phiên bản và nút "Kiểm tra"). Lần kiểm hỏng không tính là đã kiểm trong ngày. App lưu thời điểm và bản ổn định mới nhất của lần kiểm được gần nhất như dữ liệu hệ thống của máy, không hiện ở giao diện, không vào file xuất; mở app mà không kiểm thì mục hiện theo kết quả đã lưu (SRS mục 2.4, #74, #79).
Truy về: NT-CD-08

**FR-CD-24** Bấm "Cập nhật" thì app tải bản mới trong lúc vẫn chạy bình thường, mục hiện tiến độ; rời Cài đặt hay đóng cửa sổ xuống khay không dừng lượt tải. App chỉ cài bản có chữ ký updater khớp khoá công khai nằm trong app (UPD-03, ADR-0030, #74).
Truy về: NT-CD-08

**FR-CD-25** Tải xong thì app thoát hẳn như mục `Thoát` ở menu khay (FR-WIN-06, 07), không hỏi; timer tự dừng như FR-TT-18. Installer chạy không cần bấm; cài xong app tự mở lại như mở bằng tay (Splash, rồi màn mở app, FR-CD-08), không chạy onboarding. Dữ liệu giữ nguyên (UPD-04); migration chạy với bản sao DB trước migration (CLD-12) (ADR-0030, #74).
Truy về: NT-CD-08

**FR-CD-26** Tải hỏng (mất mạng, file hỏng, chữ ký sai) thì app chạy tiếp ở bản cũ, mục về có bản mới với nút "Cập nhật", không có dòng báo lỗi. Cài hỏng thì bản cũ được mở lại như mở bằng tay, mục vẫn có nút "Cập nhật", không có dòng báo lỗi (ADR-0030, #74).
Truy về: NT-CD-08

**FR-CD-27** App giữ installer của bản đang chạy và bản ngay trước, xoá các bản cũ hơn; không có nút quay lại bản trước. Cài đè bằng installer tải tay vẫn được (UPD-03, ADR-0030, #74).
Truy về: NT-CD-08

### Đổi timezone

**FR-CD-28** Timezone của hồ sơ đi theo Windows và tự cập nhật khi Windows đổi. Timezone không hiện trong Cài đặt; đổi timezone không có thông báo, toast hay dòng báo nào (CLD-03, ADR-0031, #74).
Truy về: NT-CD-09

**FR-CD-29** Đổi timezone thì mọi giờ hiện theo timezone mới ngay lúc đổi: giờ làm, giờ của Nhắc đầu ngày, cuối ngày, cuối tuần và giờ cố định của series giữ `HH:mm` địa phương; timebox, hạn chót có giờ và sự kiện Google giữ thời điểm, giờ hiện đổi theo (14:00 Hà Nội hiện 16:00 Tokyo), Việc tới giờ và Sự kiện Google báo theo thời điểm đó; hạn chót chỉ có ngày giữ ngày (ADR-0011, ADR-0031, SRS mục 2.3, #74).
Truy về: NT-CD-09

**FR-CD-30** Đổi timezone thì hôm nay là ngày lớn hơn giữa ngày app đang giữ và ngày lịch theo timezone mới; hôm nay không bao giờ lùi; ngày đang giữ được lưu, thoát hẳn rồi mở lại vẫn giữ. Ngày mới bắt đầu lúc 00:00 theo timezone mới, khi ngày lịch theo timezone mới lớn hơn ngày đang giữ; 00:00 không tồn tại vì giờ mùa hè thì ở thời điểm đầu tiên có thật của ngày, vd. 01:00. Lúc đó các quy tắc sang ngày chạy như FR-BL-01. Ví dụ: Hà Nội 23:00 08/12 đổi sang Tokyo (01:00 09/12) thì sang 09/12 ngay lúc đổi; Tokyo 05:00 09/12 đổi sang Los Angeles (12:00 08/12) thì hôm nay giữ 09/12 tới 00:00 ngày 10/12 giờ Los Angeles (CLD-03, ADR-0031, #74).
Truy về: NT-CD-09

**FR-CD-31** Mỗi lời nhắc của một ngày chỉ chạy một lần, kể cả khi ngày đó dài hơn 24 giờ vì đổi timezone: lời nhắc chạy lần đầu đồng hồ chạm giờ của nó trong ngày đang giữ, giờ đó lặp lại trong cùng ngày thì không chạy nữa (CLD-09, FR-TB-31). Mọi chỗ dùng "hôm nay" (màn Hôm nay, ngày dự định khi xong việc, ngày làm việc của bản ghi thời gian mới) dùng ngày đang giữ (ADR-0031, #74).
Truy về: NT-CD-09

### Bàn phím

**FR-CD-32** Cài đặt dùng được trọn bằng bàn phím: Tab đi qua cột mục rồi các điều khiển của mục, ↑/↓ trong cột mục đổi mục, Enter hay Space bật công tắc, mở dropdown, bấm nút; thanh trượt giờ làm theo FR-OB-12. Mọi công tắc, dropdown, nút có nhãn cho trình đọc màn hình (A11Y-01, A11Y-05).
Truy về: NT-CD-10

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-CD-01 | FR-CD-01, 02, 03, 04, 05 |
| NT-CD-02 | FR-CD-06, 07, 08, 09 |
| NT-CD-03 | FR-CD-10, 11, 12 |
| NT-CD-04 | FR-CD-13 |
| NT-CD-05 | FR-CD-14, 15 |
| NT-CD-06 | FR-CD-16, 17, 18 |
| NT-CD-07 | FR-CD-19 |
| NT-CD-08 | FR-CD-20, 21, 22, 23, 24, 25, 26, 27 |
| NT-CD-09 | FR-CD-28, 29, 30, 31 |
| NT-CD-10 | FR-CD-32 |

## 7. Điểm suy ra khi viết

Mọi điểm đã duyệt 08/12/2026 ở #79; điểm A đổi theo quyết định của người dùng (ghi ở điểm). Mỗi điểm ghi câu đã chốt in đậm và FR chứa nó.

### Khác câu nguồn

A. **Lần kiểm không tới được GitHub thì mục hiện lại kết quả của lần kiểm được gần nhất, nên nút "Cập nhật" vẫn còn; chỉ về offline khi chưa từng kiểm được.** Sửa câu "offline (chỉ số phiên bản)" của #74, để mạng chập chờn không làm mất nút "Cập nhật". Người dùng chốt ở #79 (FR-CD-20, 23).

### Từ comment kết quả của #74

Tám điểm suy ra ở cuối comment kết quả #74:

1. **Màn mở app không áp khi bấm toast hay thông báo** (vẫn theo PRD mục 5.4), **và không áp khi vừa xong onboarding** (FR-CD-08).
2. **Màn mở app, Ẩn việc đã xong, Vào màn Tập trung khi bấm ▶, Thời lượng nghỉ là cài đặt của máy**, như các cài đặt hiển thị khác (FR-CD-06, 16).
3. **Nút nghỉ ghi "Nghỉ" ở màn Tập trung, "Nghỉ <n> phút" khi hover widget.** Đổi thời lượng khi đang nghỉ thì áp từ lần nghỉ sau (FR-CD-18).
4. **Bật Ẩn việc đã xong thì xong một việc là việc rời danh sách ngay, không có toast**; Ctrl+Z vẫn hoàn tác (FR-CD-09).
5. **Mục Agent khi đạt hiện ✓ kèm phiên bản Claude Code** (FR-CD-14).
6. **Mục Cập nhật có các trạng thái đang kiểm, có bản mới, đã là bản mới nhất, đang tải (có tiến độ), offline (chỉ số phiên bản)** (FR-CD-20).
7. **Lần kiểm cập nhật gần nhất lưu như dữ liệu hệ thống của máy**, để biết đã kiểm trong ngày chưa. Khi viết thêm: lưu cả bản ổn định mới nhất đã thấy, để mở lại app trong ngày vẫn thấy "Cập nhật" (FR-CD-23).
8. **Cài đè bằng tay vẫn được**, như UPD-03 cũ (FR-CD-27).

### Phát sinh khi viết file này

9. **Vào Cài đặt bằng ⚙ thì nút lùi của chuột và Alt+← không làm gì; vào bằng đường vào thẳng rồi đổi mục trong cột thì lùi vẫn về màn trước Cài đặt**, không về mục trước: #74 chỉ cho lùi khi vào bằng đường vào thẳng, và Cài đặt không nhớ mục (FR-CD-05).
10. **Esc không làm gì ở cấp màn, nhưng vẫn đóng dialog, dropdown và huỷ ô phím đang chờ**, như mọi chỗ khác (FR-VIEC-63, FR-WIN-26) (FR-CD-05).
11. **Giao diện áp cho cả widget nổi và cửa sổ Thêm việc nhanh; Theo hệ thống đổi ngay khi Windows đổi**, không cần mở lại app (FR-CD-07).
12. **Bật Ẩn việc đã xong mà mọi việc đã xong thì vùng danh sách trống, thanh tiến độ vẫn hiện, đầy**: trạng thái "danh sách trống" (ẩn thanh tiến độ) chỉ dành cho ngày không có việc nào (FR-CD-09).
13. **Mục Lịch dùng số lớn, thanh trượt và thang đo của màn Chọn giờ làm việc, không có câu hỏi tiêu đề và card Thời gian lập kế hoạch mỗi ngày**: giờ lập kế hoạch đã có chỗ ở mục Thông báo (FR-TB-33) (FR-CD-11).
14. **Mỗi lần nhấn ←/→ trên thanh trượt là một lần lưu**, như thả tay (FR-CD-12).
15. **"Lần đầu mở app trong ngày" là lần đầu tiến trình khởi động trong ngày**, kể cả khi Windows tự chạy app; mở lại cửa sổ từ khay không tính, như "mở app" ở FR-AG-01. Hệ quả: app chạy liền nhiều ngày thì chỉ kiểm khi người dùng bấm "Kiểm tra"; app tự chạy cùng Windows lúc chưa có mạng thì lần kiểm hỏng, phải đợi lần khởi động sau. Giữ như vậy, theo đúng ADR-0030: cập nhật không bắt buộc. Người dùng chốt ở #79 (FR-CD-21).
16. **Lần kiểm hỏng không tính là đã kiểm trong ngày**: lần mở app kế tiếp trong ngày kiểm lại (FR-CD-23).
17. **Lượt tải chạy tiếp khi rời Cài đặt hay đóng cửa sổ xuống khay**, vì ADR-0030 nói app tải "trong lúc vẫn chạy bình thường" (FR-CD-24).
18. **Cài hỏng thì installer mở lại bản cũ**: app đã thoát lúc cài, nên "chạy tiếp ở bản cũ" của ADR-0030 nghĩa là bản cũ được mở lại như mở bằng tay (FR-CD-26).
19. **Mọi chỗ dùng "hôm nay" dùng ngày đang giữ**, kể cả ngày dự định khi xong việc và ngày làm việc của bản ghi thời gian mới, trong lúc ngày đang giữ lớn hơn ngày lịch nơi người dùng đứng (FR-CD-31).
20. **Bàn phím trong Cài đặt:** Tab qua cột mục rồi điều khiển, ↑/↓ đổi mục trong cột (FR-CD-32).
21. **Khối hướng dẫn kết nối ở tab Agent là cùng khối với mục Agent** (lý do, "Cách cài", "Kiểm tra lại"), và chiếm cả tab: không có header (+, ☰) và ô chat, vì không có agent thì không gửi được gì (FR-AG-02).
22. **Tab hiện khung trò chuyện hay khối hướng dẫn theo lần dò gần nhất** trong các dịp của FR-AG-01. Lần dò trước mỗi lần gửi khi mất đăng nhập (FR-AG-03) không đổi tab sang khối hướng dẫn: cuộc vẫn hiện dòng lỗi kèm hướng dẫn đăng nhập lại như trước (FR-AG-02, 03).
23. **Lịch chạy không chạy khi lần dò gần nhất chưa đạt**, thay "tab Agent đang ẩn" của FR-AG-49, theo cùng cách đổi đường lui của FR-TB-17 ở #74 (FR-AG-49).
24. **Bản build test thay được địa chỉ GitHub Releases bằng một GitHub giả chạy trên máy**, như TEST-05 cho Google, để test được các trạng thái của mục Cập nhật, mất mạng, file hỏng, chữ ký sai mà không phát hành bản thật. Bản phát hành không có cửa này. Người dùng chốt ở #79: thêm TEST-06 vào SRS mục 5.6 ([`tests/cai-dat.md`](../tests/cai-dat.md), FR-CD-20 đến 26).
25. **Lời nhắc chạy lần đầu đồng hồ chạm giờ của nó trong ngày đang giữ; giờ đó lặp lại trong cùng ngày (ngày dài hơn 24 giờ) thì không chạy nữa.** CLD-09 chỉ nói mỗi lời nhắc một lần. Người dùng chốt theo đề xuất ở #79 (FR-CD-31).
26. **Ngày đang giữ được lưu**, nên thoát hẳn app hay tắt máy trong lúc ngày đang giữ lớn hơn ngày lịch thì mở lại vẫn giữ, không lùi (FR-CD-30).
27. **App tự mở lại sau khi cập nhật thì mở ở màn mở app**, như mở bằng tay, vì người dùng chủ động bấm "Cập nhật" (FR-CD-08, 25).
28. **Vào Cài đặt từ cửa sổ Thêm việc nhanh thì lùi không làm gì**, như vào bằng ⚙, vì FR-VIEC-61 không có đường quay lại cửa sổ nhanh (FR-CD-05).
29. **App giữ installer của bản đang chạy và bản ngay trước**: installer bản đang chạy là bản "ngay trước" của lần cập nhật kế tiếp, nên phải giữ từ lúc cài. Người dùng chốt ở #79 (FR-CD-27).
