# Nhóm Dữ liệu

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100, điểm 31 đã duyệt (#103)

Flow, checklist nghiệm thu và FR của bản sao lưu, xuất, nhập và khôi phục: sao lưu tự động, mục Dữ liệu trong Cài đặt, sao lưu lỗi, màn Khôi phục dữ liệu khi DB hỏng, khôi phục ở màn Giới thiệu của onboarding. Nguồn là comment kết quả grilling ở #23, [ADR-0032](../../adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md) (bản sao lưu là file xuất do app tự làm; nhập không hỏi, app tự sao lưu trước) và dòng ghi chú 08/12/2026 cuối [ADR-0029](../../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md) (link khôi phục ở màn Giới thiệu, đường tạo hồ sơ thứ hai). Định dạng và nội dung file theo SRS CLD-13; hồ sơ theo CLD-05; schema theo CLD-12; DB hỏng theo SAFE-02; thư mục sao lưu là cài đặt của máy theo [SRS mục 2.4](../SRS.md#24-cài-đặt). Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md) mục **Bản sao lưu**, **Khôi phục**, **Hoàn tác**, **Hồ sơ**, **Cài đặt của hồ sơ**, **Cài đặt của máy**. Test case: [`tests/du-lieu.md`](../tests/du-lieu.md).

Cả nhóm là **Bắt buộc**.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Định dạng và nội dung của file xuất và bản sao lưu | Mô hình dữ liệu, cài đặt nào của hồ sơ, của máy: SRS mục 2.2, 2.4, CLD-08. Bảng tip không vào file: [`onboarding.md`](onboarding.md) FR-OB-06 |
| Sao lưu tự động: lúc nào, thư mục, tên file, giữ 7 bản | Bản sao file DB trước migration (việc nội bộ, không phải bản sao lưu): CLD-12, [`cai-dat.md`](cai-dat.md) FR-CD-25. Transaction, tắt máy đột ngột: SAFE-01 |
| Nội dung mục Dữ liệu trong Cài đặt | Khung Cài đặt, thứ tự mười mục, tự lưu: [`cai-dat.md`](cai-dat.md) FR-CD-01 đến 05. Mục Cập nhật mà lỗi schema mở tới: FR-CD-20 |
| Xuất; nhập và khôi phục từ ba lối vào; kiểm file; các bước khi nhập | Timer dừng và lưu bản ghi: [`tap-trung.md`](tap-trung.md) FR-TT-18. Dừng lượt, hàng chờ: [`agent.md`](agent.md) FR-AG-17, 21 đến 24, 50. Lịch sử Hoàn tác: [`viec.md`](viec.md) FR-VIEC-53 đến 56. Màn mở app: [`cai-dat.md`](cai-dat.md) FR-CD-08 |
| Sau khi nhập: lịch sử Hoàn tác, nhắc, lịch chạy, hàng chờ | Google Calendar sau khi nhập: [`lich-google.md`](lich-google.md) FR-GC-28. Nhắc tối đa một lần: [`thong-bao.md`](thong-bao.md) FR-TB-31. Bước trôi, sinh lần: [`drift.md`](drift.md) FR-DRIFT-27, [`viec.md`](viec.md) FR-VIEC-32. Purge: CLD-04 |
| Sao lưu lỗi: thông báo, dòng đỏ, thử lại | Sáu loại thông báo có công tắc, báo bằng thông báo Windows hay toast: [`thong-bao.md`](thong-bao.md) FR-TB-01, 02, 03 |
| DB hỏng: màn Khôi phục dữ liệu | Kiểm DB mỗi lần mở app: SAFE-02. Splash: [`onboarding.md`](onboarding.md) FR-OB-05 đến 08. Phím tắt toàn cục khi chưa xong onboarding: [`windows.md`](windows.md) FR-WIN-24 |
| Khôi phục ở màn Giới thiệu của onboarding | Năm màn onboarding, tạo hồ sơ khi bấm Xong hay Tiếp tục: [`onboarding.md`](onboarding.md) FR-OB-01, 09, 23 |
| Agent không xuất, nhập, khôi phục | Quyền và ba giới hạn cứng của agent: [`agent.md`](agent.md) FR-AG-26, 27. Danh sách tool của MCP local: [`mcp-local.md`](../mcp-local.md) mục 4 |
| | Khôi phục một việc từ thùng rác: [`viec.md`](viec.md) FR-VIEC-50, 51 |

## 2. Bố cục

**Cài đặt › Dữ liệu** (nội dung mục, khung theo [`cai-dat.md`](cai-dat.md) mục 2)

```
│ Thư mục sao lưu                                                   │
│ C:\Users\an\Documents\Snow Rise\Sao lưu                           │
│ Không ghi được vào thư mục này                                    │  dòng đỏ, chỉ khi lần
│ [ Đổi… ]  [ Mở thư mục ]                                          │  sao lưu gần nhất lỗi
│ ───────────────────────────────────────────────────────────────── │
│ 08/12/2026 09:00                                    [ Khôi phục ] │  bản sao lưu của
│ 07/12/2026 08:41                                    [ Khôi phục ] │  thư mục đang chọn,
│ 06/12/2026 00:00                                    [ Khôi phục ] │  mới ở trên
│ …                                                                 │
│ ───────────────────────────────────────────────────────────────── │
│ [ Xuất… ]  [ Nhập… ]                                              │
```

**Khôi phục dữ liệu** (cửa sổ app không có thanh điều hướng trái và thanh bên phải)

```
┌──────────────────────────────────────────────────── – □ × ┐
│                                                           │
│                 Không mở được dữ liệu                     │  một dòng tiêu đề
│                                                           │
│                    08/12/2026 09:00                       │  bản mới nhất
│                     [ Khôi phục ]                         │  nút brand
│                     Chọn bản khác…                        │  link
│                                                           │
│           Không mở được bản sao lưu này                   │  dòng đỏ, khi lỗi
│                     Bắt đầu mới                           │  link, chỉ sau lần lỗi
└───────────────────────────────────────────────────────────┘

Không có bản nào:                  Không mở được dữ liệu
                                      [ Chọn bản sao lưu… ]
                                       Bắt đầu mới
```

**Màn Giới thiệu** (onboarding, [`onboarding.md`](onboarding.md) mục 2): thêm một link dưới nút "Bắt đầu nào", trên bốn chấm tiến trình.

```
│                    [ Bắt đầu nào ]                        │
│              Khôi phục từ bản sao lưu                     │  link
│           Không mở được bản sao lưu này                   │  dòng đỏ, khi lỗi
│                       ● ○ ○ ○                             │
```

## 3. Flow

### 3.1 Dữ liệu dùng làm gì

Nguồn: #23, ADR-0032.

- Bản sao lưu phục vụ ba tình huống: đổi máy hay cài lại Windows; DB hỏng (SAFE-02); dữ liệu bị sửa sai hàng loạt mà vài ngày sau mới phát hiện, khi Hoàn tác và khối Đã thay đổi không còn giúp được. Xuất để xử lý ngoài app chỉ là lợi ích phụ.
- Người dùng không phải nghĩ tới sao lưu: bật sẵn, không có công tắc, không có nút "Sao lưu ngay". Họ chỉ thấy nó khi có lỗi (mục 3.7) hay khi cần lấy dữ liệu lại.
- App chỉ có **một đường lấy dữ liệu lại**: nhập một file, thay thế toàn bộ. Khôi phục một bản sao lưu là nhập nó. Ba lối vào cùng dùng đường này: Cài đặt › Dữ liệu (mục 3.6), màn Khôi phục dữ liệu (mục 3.8), link ở màn Giới thiệu của onboarding (mục 3.9).

### 3.2 File xuất và bản sao lưu

Nguồn: #23, ADR-0032, CLD-13.

- **Định dạng:** một file JSON có ghi phiên bản schema. Bản sao lưu và file xuất cùng định dạng; khác nhau ở chỗ ai làm và tên file.
- **Gồm** mọi dữ liệu của hồ sơ:
  - hồ sơ và UUID của nó, trừ thời điểm chạy gần nhất của bước trôi (dữ liệu hệ thống, SRS mục 2.2), nên sau khi nhập bước trôi coi như chưa có lần chạy trước (điểm 29);
  - việc ở mọi trạng thái, kể cả việc trong thùng rác chưa purge; subtask, series, timebox, nhật ký hoạt động;
  - mục tiêu, channel, bản ghi thời gian;
  - bản ghi đã xoá mà chưa purge (CLD-04);
  - cuộc trò chuyện với agent, gồm khối Đã thay đổi và hàng chờ (FR-AG-24); ghi nhớ; lịch chạy;
  - cài đặt của hồ sơ (timezone, lịch làm việc, giờ làm, Cài đặt › Thông báo, ID lịch Snow Rise, lịch Google được chọn; SRS mục 2.4).
- **Không gồm:**
  - cài đặt của máy: giao diện, màn mở app, phím tắt toàn cục, tự khởi động, vị trí cửa sổ và widget, thư mục sao lưu, kết nối Google, công tắc tắt mọi lịch chạy, model và effort gần nhất…;
  - token OAuth (CLD-11), sự kiện ngoài, bảng tip (FR-OB-06);
  - dữ liệu hệ thống của máy: lần kiểm cập nhật (FR-CD-23), các lời nhắc đã tới giờ (FR-TB-31), lần sao lưu tự động và lần báo lỗi sao lưu gần nhất (mục 3.3, 3.7) (điểm 7).
- **Bản sao file DB trước migration** (CLD-12) là việc nội bộ của app, không phải bản sao lưu: không nằm trong thư mục sao lưu, không hiện trong danh sách (ADR-0032).

### 3.3 Sao lưu tự động

Nguồn: #23, ADR-0032, SRS mục 2.4, 5.4.

1. **Bật sẵn** từ lần mở app đầu tiên. Không có công tắc tắt, không có "Sao lưu ngay". Onboarding không có bước chọn thư mục.
2. **Chưa có hồ sơ** (đang onboarding, đang ở màn Khôi phục dữ liệu) thì không có gì để sao lưu: app không sao lưu. Ngay khi app có hồ sơ (bấm Xong hay Tiếp tục ở màn Kết nối agent, khôi phục ở màn Giới thiệu hay ở màn Khôi phục dữ liệu), nếu hôm nay chưa có bản tự động, app sao lưu ngay; bản này là bản tự động của hôm nay, nên ngay ngày đầu đã có một bản (điểm 8).
3. **Thư mục** mặc định `Documents\Snow Rise\Sao lưu`, trong thư mục Documents của Windows (kể cả khi Windows chuyển Documents lên OneDrive). Là cài đặt của máy; đổi ở Cài đặt › Dữ liệu (mục 3.4). App tạo thư mục mặc định khi chưa có; thư mục người dùng tự chọn mà không còn thì là lỗi (mục 3.7) (điểm 9).
4. **Mỗi ngày lịch tối đa một bản tự động**, làm ở ba lúc, nếu hôm nay chưa có bản tự động:
   - ngay khi app có hồ sơ (bước 2);
   - lúc app khởi động (bằng tay hay tự chạy cùng Windows; mở lại cửa sổ đang ẩn không tính);
   - lúc qua 00:00 khi app đang chạy, kể cả ở khay. Máy ngủ qua 00:00 thì làm lúc máy thức (điểm 3).
   
   Ngày không mở app thì không có bản, không làm bù. "Hôm nay" là ngày app đang giữ ([`cai-dat.md`](cai-dat.md) FR-CD-31). App nhớ ngày của bản tự động gần nhất, là dữ liệu hệ thống của máy (điểm 7).
5. **Bản thêm:** ngoài bản tự động, app còn sao lưu ngay khi đổi thư mục (mục 3.4) và ngay trước mỗi lần nhập (mục 3.6). Bản khi đổi thư mục, nếu hôm nay chưa có bản tự động, tính là bản tự động của hôm nay; bản trước khi nhập thì không (điểm 10).
6. **Tên file** `Snow Rise <yyyy-MM-dd> <HH-mm>.json` theo giờ lúc làm, ví dụ `Snow Rise 2026-12-08 09-00.json`. Có giờ để bản trước khi nhập không trùng tên bản tự động cùng ngày. Hai bản trong cùng một phút thì bản sau thêm số: `Snow Rise 2026-12-08 09-00 (2).json` (điểm 11).
7. **Giữ 7 bản mới nhất** trong thư mục đang chọn, không tính theo ngày lịch: bỏ app 10 ngày thì 7 bản cũ còn nguyên. Mới hay cũ xét theo ngày giờ trong tên. Mọi bản đúng mẫu tên đều tính, kể cả bản trước khi nhập và bản của máy khác dùng chung thư mục (điểm 1). Lần dọn ngay sau bản trước khi nhập không xoá file đang được nhập, kể cả khi nó là bản cũ nhất; lần sao lưu sau mới xoá nó (điểm 28).
8. **Chỉ xoá file do app tạo**, nhận theo mẫu tên ở bước 6. File khác trong thư mục (file xuất `Snow Rise 2026-12-08.json`, file của người dùng) không bị đụng tới, không vào danh sách. App chỉ xoá bản cũ sau khi bản mới đã ghi xong (điểm 12).
9. **Chạy nền:** không làm chậm thao tác (PERF-03 vẫn đạt), không có toast hay dấu hiệu nào khi thành công. Bản sao lưu là dữ liệu ở đúng một thời điểm, kể cả khi người dùng hay agent ghi trong lúc app đang sao lưu. File đang ghi dở không mang tên đúng mẫu, nên không bao giờ hiện trong danh sách hay bị nhập nhầm (điểm 12).

Ví dụ giữ 7 bản:

| Thư mục trước | Sự kiện | Thư mục sau |
|---|---|---|
| 7 bản 01/12 … 07/12 | Mở app T3 08/12 09:00 | Thêm `2026-12-08 09-00`; xoá bản 01/12 |
| 7 bản 02/12 … 08/12 | Không mở app tới T6 18/12, mở lúc 08:30 | Thêm `2026-12-18 08-30`; xoá bản 02/12. Còn 03/12 … 08/12 và 18/12 |
| 7 bản 02/12 … 08/12 09-00 | T3 08/12 10:15 nhập một file | Thêm `2026-12-08 10-15` (bản trước khi nhập); xoá bản 02/12 |

### 3.4 Cài đặt › Dữ liệu

Nguồn: #23, PRD mục 6.1.

1. Mục có ba phần theo thứ tự: **Thư mục sao lưu**; **danh sách bản sao lưu**; **"Xuất…" và "Nhập…"** ở cuối. Không có công tắc, không có "Sao lưu ngay", không có chữ giải thích.
2. **Thư mục sao lưu:** nhãn, đường dẫn đầy đủ, nút "Đổi…" và "Mở thư mục". Lần sao lưu gần nhất lỗi thì có dòng đỏ dưới đường dẫn (mục 3.7).
3. **"Đổi…"** mở hộp chọn thư mục của Windows, mở ở thư mục đang chọn:
   - chọn một thư mục khác: app lưu ngay (FR-CD-04), sao lưu ngay một bản vào thư mục mới; bản cũ ở lại thư mục cũ, không chuyển, không xoá; giữ 7 bản và danh sách từ đó chỉ áp cho thư mục mới;
   - huỷ hộp, hay chọn lại đúng thư mục đang dùng: không đổi gì, không sao lưu (điểm 13);
   - bản sao lưu ngay vào thư mục mới mà lỗi thì vẫn giữ thư mục mới, có dòng đỏ như mục 3.7 (điểm 13).
4. **"Mở thư mục"** mở File Explorer ở thư mục sao lưu. Thư mục không còn thì toast lỗi "Không tìm thấy thư mục", không mở gì (điểm 14).
5. **Danh sách:** mọi file đúng mẫu tên (mục 3.3 bước 6) trong thư mục đang chọn, mới ở trên. Mỗi dòng có ngày giờ dạng `08/12/2026 09:00` và nút "Khôi phục". Ngày giờ lấy theo tên file, app không mở file để đọc; file hỏng chỉ lộ ra lúc bấm Khôi phục (điểm 2). Hai bản cùng phút hiện hai dòng cùng ngày giờ, bản có số (làm sau) ở trên. Thư mục không có bản nào hay không còn thì danh sách trống, không có chữ (điểm 15).
6. Đang mở mục Dữ liệu mà app sao lưu xong (qua 00:00, đổi thư mục) thì danh sách cập nhật ngay (điểm 15).

### 3.5 Xuất

Nguồn: #23.

1. Bấm "Xuất…" thì hộp lưu file của Windows mở ở Documents, tên sẵn `Snow Rise <yyyy-MM-dd>.json` theo hôm nay, ví dụ `Snow Rise 2026-12-08.json`, chỉ nhận đuôi `.json`.
2. Huỷ hộp: không có gì.
3. Bấm Lưu: app ghi file theo mục 3.2. Tên đã có thì hộp của Windows hỏi ghi đè như mọi app (điểm 16).
4. Xong thì toast "Đã xuất" kèm nút "Mở thư mục"; bấm nút thì File Explorer mở ở thư mục chứa file, file được chọn sẵn (điểm 16).
5. Ghi lỗi (không có quyền, ổ đầy) thì toast lỗi "Không xuất được", không có file dở nào ở lại (điểm 16).
6. File xuất không phải bản sao lưu: tên không có giờ, nên kể cả khi lưu vào thư mục sao lưu nó không vào danh sách và không bị luật 7 bản xoá.

### 3.6 Nhập và khôi phục

Nguồn: #23, ADR-0032, CLD-12, CLD-13.

**Lối vào ở Cài đặt › Dữ liệu:**

- "Khôi phục" trên một dòng của danh sách: nhập bản sao lưu đó.
- "Nhập…": hộp mở file của Windows, mở ở Documents, chỉ hiện file `.json` (điểm 17); chọn file thì làm đúng việc của Khôi phục với file đó.
- Không có dialog xác nhận nào. Chọn xong là nhập. Lưới an toàn là bản sao lưu app làm ở bước 3 dưới đây.

**Kiểm file trước khi đụng tới dữ liệu:**

1. App đọc trọn file và kiểm: đúng là file Snow Rise, đọc được trọn vẹn, phiên bản schema.
2. Không phải file Snow Rise, hay file hỏng: báo "Không mở được bản sao lưu này".
3. Schema mới hơn app: báo "Cần bản Snow Rise mới hơn để mở bản sao lưu này" (CLD-12).
4. Schema cũ hơn: app tự nâng lên schema hiện tại rồi nhập; người dùng không thấy gì khác.
5. Lỗi ở bước 2, 3 thì dữ liệu giữ nguyên, không tạo bản sao lưu, timer và lượt agent không dừng.
6. Lỗi hiện ở đâu:
   - ở Cài đặt: toast lỗi, không có dialog. Toast của lỗi schema mới hơn có nút "Cập nhật" mở Cài đặt › Cập nhật (FR-CD-20);
   - ở màn Khôi phục dữ liệu và màn Giới thiệu: dòng đỏ trên màn, không có nút, kể cả lỗi schema mới hơn. Muốn mở file đó thì cài bản mới bằng installer (UPD-03). Người dùng chốt ở #83.

**File hợp lệ, theo thứ tự:**

1. Timer đang chạy dừng và lưu bản ghi thời gian, như khi thoát app ([`tap-trung.md`](tap-trung.md) FR-TT-18).
2. Lượt agent đang chạy dừng như bấm Dừng (FR-AG-17): chữ đã hiện giữ, dữ liệu agent đã ghi giữ, có khối Đã thay đổi. Hàng chờ của mọi cuộc bị bỏ, kể cả lượt theo lịch đang chờ (FR-AG-50).
3. App sao lưu dữ liệu đang có vào thư mục sao lưu (mục 3.3). Bản này chứa bản ghi thời gian vừa lưu và phần agent vừa ghi. Bản này lỗi thì app dừng ở đây: không nhập, dữ liệu không bị thay (timer, lượt agent và hàng chờ đã dừng hay bỏ ở bước 1, 2 thì giữ như vậy), toast lỗi "Không sao lưu được dữ liệu hiện có nên chưa nhập", dòng đỏ ở mục Dữ liệu như mục 3.7 (điểm 18).
4. App thay toàn bộ dữ liệu bằng file, nhận luôn UUID hồ sơ trong file (CLD-13). Cài đặt của máy giữ nguyên.
5. App về màn mở app ([`cai-dat.md`](cai-dat.md) FR-CD-08, mặc định Hôm nay), không ở lại Cài đặt. Popup đang mở đóng.

Trong lúc nhập, các nút của mục Dữ liệu disable (điểm 17).

**Sau khi nhập:**

- Lịch sử Hoàn tác (toast, Ctrl+Z; FR-VIEC-53 đến 56) bị xoá.
- Nhắc tính lại theo cài đặt của hồ sơ vừa nhập. Lời nhắc đã tới giờ hôm nay vẫn tính là đã tới giờ (dữ liệu hệ thống của máy, FR-TB-31), nên không báo lại; lời nhắc có giờ còn tới thì báo theo giờ mới (điểm 6).
- Lịch chạy tính lại theo file: lần kế tiếp theo lịch của file, không chạy bù (FR-AG-50).
- Hàng chờ có trong file ở trạng thái tạm ngưng, như sau khi mở lại app (FR-AG-24) (điểm 19).
- Bước trôi và sinh lần chạy như khi mở app (FR-DRIFT-27, FR-VIEC-32); bước trôi coi như chưa có lần chạy trước ([`drift.md`](drift.md) mục 3.10). Việc trong thùng rác đã quá 30 ngày bị purge ở lần dọn kế tiếp (CLD-04) (điểm 4).
- Timezone của hồ sơ theo Windows ngay sau khi nhập (CLD-03); khác timezone trong file thì như đổi timezone ([`cai-dat.md`](cai-dat.md) FR-CD-28 đến 30) (điểm 20).
- Google Calendar theo [`lich-google.md`](lich-google.md) FR-GC-28.
- Không có toast "Đã nhập" hay thông báo nào (điểm 21).

### 3.7 Sao lưu lỗi

Nguồn: #23, ADR-0032.

1. Bản sao lưu tự động hay bản khi đổi thư mục không ghi được (thư mục không còn, không có quyền ghi, ổ đầy): app gửi thông báo "Không sao lưu được dữ liệu", dòng 2 là đường dẫn thư mục (điểm 22).
2. Mỗi ngày tối đa một lần thông báo, dù app thử lại và lỗi nhiều lần trong ngày. App nhớ ngày đã báo, là dữ liệu hệ thống của máy (điểm 7).
3. Không có công tắc ở Cài đặt › Thông báo; thông báo này không thuộc sáu loại của FR-TB-01. Báo bằng thông báo Windows hay toast theo luật của FR-TB-02, 03: cửa sổ app có focus thì là toast 6 giây (điểm C).
4. Bấm thông báo hay toast thì cửa sổ app hiện ở Cài đặt › Dữ liệu (PRD mục 5.4). Đây là một đường vào thẳng của Cài đặt: nút lùi của chuột hay Alt+← về màn trước ([`cai-dat.md`](cai-dat.md) FR-CD-03, 05) (điểm 27).
5. Mục Dữ liệu có dòng đỏ dưới đường dẫn, như dòng đỏ của phím bị chiếm ở Cài đặt › Windows ([`windows.md`](windows.md) FR-WIN-30): "Không ghi được vào thư mục này". Dòng đỏ hiện mỗi khi lần sao lưu gần nhất lỗi, không cần bấm thông báo (điểm 23).
6. Lần sao lưu lỗi không tính là bản của hôm nay. App thử lại ở lần mở app và lần qua 00:00 kế tiếp; đổi thư mục cũng là một lần thử (mục 3.4). Lần sao lưu sau thành công thì dòng đỏ mất.
7. Bản trước khi nhập lỗi thì không có thông báo này: lỗi hiện ngay bằng toast của lần nhập (mục 3.6 bước 3).

### 3.8 DB hỏng: màn Khôi phục dữ liệu

Nguồn: #23, SAFE-02, ADR-0032.

1. Mỗi lần app khởi động đều kiểm DB (SAFE-02). DB hỏng thì app không ghi đè: file DB hỏng được đổi tên (kèm ngày giờ) và giữ lại cạnh chỗ cũ, không xoá, trong mọi trường hợp, kể cả khi người dùng khôi phục hay bấm "Bắt đầu mới".
2. Sau Splash là màn **Khôi phục dữ liệu** thay cho màn mở app. Cửa sổ không có thanh điều hướng trái, không có thanh bên phải, như onboarding.
3. **Có bản sao lưu** trong thư mục sao lưu (cài đặt của máy, không nằm trong DB): một dòng tiêu đề "Không mở được dữ liệu", không có đoạn giải thích; ngày giờ của bản mới nhất (theo tên, mục 3.4); nút "Khôi phục"; link "Chọn bản khác…" mở hộp chọn file ở thư mục sao lưu.
4. **Không có bản nào** (thư mục trống hay không còn): chỉ dòng tiêu đề, nút "Chọn bản sao lưu…" (hộp chọn file mở ở thư mục sao lưu, không còn thì ở Documents) và link "Bắt đầu mới".
5. Bấm "Khôi phục", hay chọn một file: app kiểm file như mục 3.6. Trong lúc khôi phục, nút đổi thành "Đang khôi phục…" và disable, link ẩn. Không có bản sao lưu trước khi nhập, vì không có dữ liệu đọc được; file DB hỏng đã giữ lại ở bước 1 (điểm 24).
6. **Lỗi:** dòng đỏ trên màn, dưới nút ("Không mở được bản sao lưu này" hay "Cần bản Snow Rise mới hơn để mở bản sao lưu này"), không có nút. Từ lần lỗi đầu, link "Bắt đầu mới" hiện thêm dưới dòng đỏ, để người dùng không bị kẹt khi mọi bản đều hỏng. Người dùng chốt ở #83.
7. **Khôi phục xong:** vào màn mở app (FR-CD-08). Dữ liệu và hồ sơ theo file; sau khi nhập như mục 3.6.
8. **"Bắt đầu mới":** chạy onboarding như máy mới, từ màn Giới thiệu (không có Splash lần nữa); hồ sơ mới được tạo khi xong (FR-OB-23). Cài đặt của máy giữ, kể cả kết nối Google và thư mục sao lưu (điểm 5).
9. **Lúc màn đang hiện:** không có hồ sơ, nên không nhắc, không chạy lịch chạy, không sao lưu. Đóng cửa sổ thì ẩn xuống khay như FR-WIN-04; mở lại thì vẫn ở màn này. Windows tự chạy app thì chỉ có icon khay; mở cửa sổ thì vào màn này, không có Splash. Phím tắt toàn cục và mục khay `Thêm việc nhanh` mở cửa sổ app ở màn này, như FR-WIN-24 khi chưa xong onboarding (điểm 25).

### 3.9 Máy mới: khôi phục ở onboarding

Nguồn: #23, ghi chú 08/12/2026 ở ADR-0029, CLD-05.

1. Màn Giới thiệu có link "Khôi phục từ bản sao lưu", dưới nút "Bắt đầu nào" (điểm 26).
2. Bấm link thì hộp chọn file của Windows mở ở thư mục sao lưu mặc định `Documents\Snow Rise\Sao lưu`; thư mục chưa có thì mở ở Documents (điểm 26). Huỷ hộp: ở lại màn Giới thiệu.
3. App kiểm file như mục 3.6. Lỗi thì dòng đỏ dưới link, không có nút; người dùng ở lại màn Giới thiệu, chọn file khác hay bấm "Bắt đầu nào".
4. File hợp lệ: hồ sơ lấy theo file, kể cả UUID. Đây là đường tạo hồ sơ thứ hai, bên cạnh Xong hay Tiếp tục ở màn Kết nối agent (CLD-05). App không tạo hai channel mặc định hay cài đặt mặc định của FR-OB-23. Không có bản sao lưu trước khi nhập, vì chưa có dữ liệu.
5. App bỏ qua các màn còn lại, vào màn mở app (FR-CD-08, mặc định Hôm nay), không vào tab Agent.
6. **Google:** kết nối là cài đặt của máy, nên máy mới chưa có. Người dùng kết nối sau ở Cài đặt › Lịch; FR-GC-28 chạy ở lần kết nối thành công đó. Kết nối đã làm ở một lần chạy onboarding trước (FR-OB-27) thì còn, và FR-GC-28 chạy ngay.
7. **Claude Code:** app đã dò lúc khởi động (FR-AG-01); tab Agent theo lần dò đó (FR-AG-02).

### 3.10 Agent

Nguồn: #23, ADR-0032.

- MCP local không có tool xuất, nhập, khôi phục hay đổi thư mục sao lưu. Agent không làm được các việc này, kể cả khi người dùng yêu cầu trong chat; thư mục sao lưu là cài đặt, vốn đã thuộc giới hạn cứng của FR-AG-27.
- Agent không đọc được nội dung file trong thư mục sao lưu qua app.

## 4. Checklist nghiệm thu

- [ ] **NT-DL-01** Không phải nghĩ tới sao lưu: ngay từ ngày đầu, app tự giữ bản sao lưu của khoảng một tuần gần nhất, mà không làm chậm việc đang làm.
- [ ] **NT-DL-02** Thấy thư mục sao lưu, đổi nó sang chỗ khác (vd. thư mục đồng bộ lên cloud), mở nó, và thấy các bản sao lưu đang có.
- [ ] **NT-DL-03** Xuất toàn bộ dữ liệu, kể cả cuộc trò chuyện với agent, ra một file.
- [ ] **NT-DL-04** Lấy lại toàn bộ dữ liệu từ một bản sao lưu hay một file bằng một lần bấm; chọn nhầm thì vẫn quay lại được dữ liệu ngay trước đó.
- [ ] **NT-DL-05** Chọn nhầm file hỏng, file không phải của Snow Rise hay của bản app mới hơn thì biết ngay, dữ liệu không đổi.
- [ ] **NT-DL-06** Biết khi sao lưu không chạy được và sửa được ngay từ chỗ báo.
- [ ] **NT-DL-07** DB hỏng thì lấy lại dữ liệu từ bản sao lưu ngay lúc mở app, không mất file DB cũ; không lấy được thì vẫn bắt đầu mới được.
- [ ] **NT-DL-08** Sang máy mới, lấy dữ liệu từ bản sao lưu ngay ở màn đầu tiên, không phải làm lại onboarding.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### File xuất và bản sao lưu

**FR-DL-01** File xuất và bản sao lưu là một file JSON cùng định dạng, có ghi phiên bản schema. Khôi phục một bản sao lưu là nhập nó, thay thế toàn bộ; app chỉ có một đường lấy dữ liệu lại, dùng chung cho Cài đặt › Dữ liệu, màn Khôi phục dữ liệu và màn Giới thiệu của onboarding. Bản sao lưu phục vụ ba tình huống: đổi máy hay cài lại Windows (FR-DL-26, 27), DB hỏng (FR-DL-22 đến 25), dữ liệu bị sửa sai mà vài ngày sau mới phát hiện (FR-DL-07, 14); xuất để xử lý ngoài app chỉ là lợi ích phụ (CLD-13, ADR-0032, #23).
Truy về: NT-DL-01, NT-DL-03, NT-DL-04

**FR-DL-02** File gồm mọi dữ liệu của hồ sơ: hồ sơ và UUID (trừ thời điểm chạy gần nhất của bước trôi); việc ở mọi trạng thái, kể cả việc trong thùng rác chưa purge, subtask, series, timebox, nhật ký hoạt động; mục tiêu, channel, bản ghi thời gian; bản ghi đã xoá mà chưa purge; cuộc trò chuyện với agent (kể cả khối Đã thay đổi và hàng chờ), ghi nhớ, lịch chạy; cài đặt của hồ sơ. File không gồm cài đặt của máy, token, sự kiện ngoài, bảng tip và dữ liệu hệ thống của máy (lần kiểm cập nhật, lời nhắc đã tới giờ, lần sao lưu và lần báo lỗi sao lưu gần nhất) (CLD-11, CLD-13, #23).
Truy về: NT-DL-03

### Sao lưu tự động

**FR-DL-03** Sao lưu tự động bật sẵn từ lần mở app đầu tiên; không có công tắc tắt, không có nút "Sao lưu ngay", onboarding không có bước chọn thư mục. Chưa có hồ sơ (đang onboarding, đang ở màn Khôi phục dữ liệu) thì app không sao lưu. Ngay khi app có hồ sơ (bấm Xong hay Tiếp tục ở màn Kết nối agent, khôi phục ở màn Giới thiệu hay ở màn Khôi phục dữ liệu), nếu hôm nay chưa có bản tự động, app sao lưu ngay; bản này là bản tự động của hôm nay (ADR-0032, #23; sao lưu ngay khi có hồ sơ: người dùng chốt ở #83).
Truy về: NT-DL-01

**FR-DL-04** Mỗi ngày lịch có tối đa một bản tự động, làm lúc app khởi động (bằng tay hay tự chạy cùng Windows; mở lại cửa sổ đang ẩn không tính) hoặc lúc qua 00:00 khi app đang chạy (kể cả ở khay), nếu hôm nay chưa có bản tự động. Máy ngủ qua 00:00 thì làm lúc máy thức. Bản ngay khi app có hồ sơ theo FR-DL-03. Ngày không mở app thì không có bản, không làm bù. Hôm nay là ngày app đang giữ (FR-CD-31). App nhớ ngày của bản tự động gần nhất như dữ liệu hệ thống của máy. Bản khi đổi thư mục (FR-DL-10) tính là bản tự động của hôm nay nếu hôm nay chưa có; bản trước khi nhập (FR-DL-17) thì không (ADR-0032, #23).
Truy về: NT-DL-01

**FR-DL-05** Thư mục sao lưu mặc định là `Documents\Snow Rise\Sao lưu` trong thư mục Documents của Windows; là cài đặt của máy. App tạo thư mục mặc định khi chưa có; thư mục người dùng tự chọn mà không còn thì là lỗi theo FR-DL-19 (SRS mục 2.4, #23).
Truy về: NT-DL-01, NT-DL-02

**FR-DL-06** Bản sao lưu tên `Snow Rise <yyyy-MM-dd> <HH-mm>.json` theo ngày giờ của đồng hồ máy lúc làm, vd. `Snow Rise 2026-12-08 09-00.json`. Đã có file cùng tên (hai bản trong cùng một phút) thì bản sau thêm số: `Snow Rise 2026-12-08 09-00 (2).json`, `(3)`… Mẫu tên gồm cả phần số này (#23).
Truy về: NT-DL-01

**FR-DL-07** Thư mục đang chọn giữ 7 bản mới nhất, xét theo ngày giờ trong tên, không theo ngày lịch; mọi file đúng mẫu tên của FR-DL-06 đều tính, kể cả bản trước khi nhập và bản của máy khác dùng chung thư mục. Sau mỗi lần ghi xong một bản, app xoá các bản đúng mẫu tên cũ hơn bản thứ 7; lần dọn ngay sau bản trước khi nhập không xoá file đang được nhập. App không đụng tới file không đúng mẫu tên (file xuất, file khác của người dùng) và không xoá bản cũ khi bản mới chưa ghi xong (ADR-0032, #23).
Truy về: NT-DL-01

**FR-DL-08** Sao lưu chạy nền: thao tác của người dùng vẫn đạt PERF-03 trong lúc app sao lưu với dữ liệu MAU-5NAM; không có toast hay dấu hiệu nào khi thành công. Bản sao lưu là dữ liệu ở đúng một thời điểm, kể cả khi có ghi trong lúc sao lưu. File đang ghi dở không mang tên đúng mẫu. Bản sao file DB trước migration (CLD-12) không nằm trong thư mục sao lưu và không hiện trong danh sách (SRS mục 5.4, ADR-0032, #23).
Truy về: NT-DL-01

### Cài đặt › Dữ liệu

**FR-DL-09** Mục Dữ liệu có theo thứ tự: phần Thư mục sao lưu (nhãn, đường dẫn đầy đủ, nút "Đổi…" và "Mở thư mục"); danh sách bản sao lưu; nút "Xuất…" và "Nhập…" ở cuối. Không có công tắc, nút "Sao lưu ngay" hay chữ giải thích. Thay đổi tự lưu (FR-CD-04) (PRD mục 6.1, #23).
Truy về: NT-DL-02

**FR-DL-10** "Đổi…" mở hộp chọn thư mục của Windows ở thư mục đang chọn. Chọn một thư mục khác thì app lưu ngay và sao lưu ngay một bản vào thư mục mới; bản cũ ở lại thư mục cũ, không chuyển, không xoá; luật 7 bản (FR-DL-07) và danh sách (FR-DL-12) từ đó chỉ áp cho thư mục mới. Bản vào thư mục mới lỗi thì vẫn giữ thư mục mới và có dòng đỏ theo FR-DL-20. Huỷ hộp, hay chọn lại thư mục đang dùng, thì không đổi gì và không sao lưu (SRS mục 2.4, #23).
Truy về: NT-DL-02

**FR-DL-11** "Mở thư mục" mở File Explorer ở thư mục sao lưu. Thư mục không còn thì toast lỗi "Không tìm thấy thư mục", không mở gì (#23).
Truy về: NT-DL-02

**FR-DL-12** Danh sách gồm mọi file đúng mẫu tên của FR-DL-06 trong thư mục đang chọn, mới ở trên. Mỗi dòng có ngày giờ lấy theo tên file, dạng `08/12/2026 09:00`, và nút "Khôi phục"; app không mở file để dựng danh sách. Hai bản cùng phút thì bản có số (làm sau) ở trên. Thư mục không có bản nào hay không còn thì danh sách trống, không có chữ. Đang mở mục mà app vừa sao lưu xong thì danh sách cập nhật ngay (#23).
Truy về: NT-DL-02, NT-DL-04

### Xuất

**FR-DL-13** "Xuất…" mở hộp lưu file của Windows ở Documents, tên sẵn `Snow Rise <yyyy-MM-dd>.json` theo hôm nay (vd. `Snow Rise 2026-12-08.json`), đuôi `.json`. Huỷ hộp thì không có gì. Lưu thì app ghi file theo FR-DL-01, 02; tên đã có thì hộp của Windows hỏi ghi đè. Xong thì toast "Đã xuất" kèm nút "Mở thư mục", mở File Explorer ở thư mục chứa file, file được chọn sẵn. Ghi lỗi thì toast lỗi "Không xuất được" và không để lại file dở. File xuất không vào danh sách bản sao lưu và không bị luật 7 bản xoá, kể cả khi lưu trong thư mục sao lưu (#23).
Truy về: NT-DL-03

### Nhập và khôi phục

**FR-DL-14** Ở Cài đặt › Dữ liệu, "Khôi phục" trên một dòng nhập bản sao lưu của dòng đó; "Nhập…" mở hộp mở file của Windows ở Documents, chỉ hiện file `.json`, và nhập file được chọn như Khôi phục. Không có dialog xác nhận: chọn xong là nhập. Huỷ hộp thì không có gì (ADR-0032, #23).
Truy về: NT-DL-04

**FR-DL-15** Trước khi đụng tới dữ liệu, app đọc trọn file và kiểm: là file Snow Rise, đọc được trọn vẹn, phiên bản schema. Không phải file Snow Rise hay file hỏng thì báo "Không mở được bản sao lưu này". Schema mới hơn app thì báo "Cần bản Snow Rise mới hơn để mở bản sao lưu này" (CLD-12). Schema cũ hơn thì app tự nâng rồi nhập. Lỗi thì dữ liệu giữ nguyên, không tạo bản sao lưu, timer và lượt agent đang chạy không dừng (CLD-12, ADR-0032, #23).
Truy về: NT-DL-05

**FR-DL-16** Lỗi của FR-DL-15 ở Cài đặt hiện bằng toast lỗi, không có dialog; toast của lỗi schema mới hơn có nút "Cập nhật" mở Cài đặt › Cập nhật (FR-CD-20). Ở màn Khôi phục dữ liệu và màn Giới thiệu, lỗi là dòng đỏ trên màn, không có nút, kể cả lỗi schema mới hơn (#23; không có nút: người dùng chốt ở #83).
Truy về: NT-DL-05

**FR-DL-17** File hợp lệ thì app làm theo thứ tự: (1) timer đang chạy dừng và lưu bản ghi thời gian như khi thoát app (FR-TT-18); (2) lượt agent đang chạy dừng như bấm Dừng (FR-AG-17), hàng chờ của mọi cuộc bị bỏ, kể cả lượt theo lịch đang chờ (FR-AG-50); (3) app sao lưu dữ liệu đang có vào thư mục sao lưu, bản này chứa bản ghi vừa lưu, đặt tên theo FR-DL-06 và tính vào 7 bản; (4) app thay toàn bộ dữ liệu bằng file, nhận UUID hồ sơ trong file, giữ nguyên cài đặt của máy; (5) app về màn mở app (FR-CD-08), không ở lại Cài đặt, popup đang mở đóng. Bước 3 lỗi thì app dừng ở đó: không nhập, dữ liệu không bị thay (bước 1, 2 đã làm thì giữ), toast lỗi "Không sao lưu được dữ liệu hiện có nên chưa nhập", mục Dữ liệu có dòng đỏ theo FR-DL-20. Trong lúc nhập, các nút của mục Dữ liệu disable (CLD-13, ADR-0032, #23).
Truy về: NT-DL-04

**FR-DL-18** Sau khi nhập: lịch sử Hoàn tác (FR-VIEC-53 đến 56) bị xoá; nhắc tính lại theo cài đặt vừa nhập, lời nhắc đã tới giờ hôm nay vẫn tính là đã tới giờ nên không báo lại (FR-TB-31); lịch chạy tính lại theo file, không chạy bù (FR-AG-50); hàng chờ có trong file ở trạng thái tạm ngưng (FR-AG-24); bước trôi và sinh lần chạy như khi mở app (FR-DRIFT-27, FR-VIEC-32), bước trôi coi như chưa có lần chạy trước; việc trong thùng rác đã quá 30 ngày bị purge ở lần dọn kế tiếp (CLD-04); timezone của hồ sơ theo Windows, khác timezone trong file thì như đổi timezone (FR-CD-28 đến 30); Google Calendar theo FR-GC-28. Không có toast hay thông báo "Đã nhập" (#23).
Truy về: NT-DL-04

### Sao lưu lỗi

**FR-DL-19** Bản tự động hay bản khi đổi thư mục không ghi được (thư mục không còn, không có quyền ghi, ổ đầy) thì app báo "Không sao lưu được dữ liệu", dòng 2 là đường dẫn thư mục, tối đa một lần mỗi ngày dù lỗi nhiều lần. Báo bằng thông báo Windows hay toast 6 giây theo luật của FR-TB-02, 03: cửa sổ app có focus thì là toast (người dùng chốt ở #83). Không có công tắc ở Cài đặt › Thông báo. Bản trước khi nhập lỗi thì không có thông báo này (FR-DL-17) (ADR-0032, #23).
Truy về: NT-DL-06

**FR-DL-20** Bấm thông báo hay toast "Không sao lưu được dữ liệu" thì cửa sổ app hiện ở Cài đặt › Dữ liệu, là một đường vào thẳng của Cài đặt (FR-CD-03, 05). Lần sao lưu gần nhất lỗi thì mục Dữ liệu có dòng đỏ "Không ghi được vào thư mục này" dưới đường dẫn, như FR-WIN-30, kể cả khi người dùng không bấm thông báo; lần sao lưu sau thành công thì dòng đỏ mất (PRD mục 5.4, #23).
Truy về: NT-DL-06

**FR-DL-21** Lần sao lưu lỗi không tính là bản của hôm nay: app thử lại ở lần mở app và lần qua 00:00 kế tiếp (FR-DL-04); đổi thư mục cũng là một lần thử (FR-DL-10) (#23).
Truy về: NT-DL-06

### DB hỏng: màn Khôi phục dữ liệu

**FR-DL-22** App khởi động mà DB hỏng (SAFE-02) thì không ghi đè: file DB hỏng được đổi tên kèm ngày giờ và giữ lại, không xoá, trong mọi trường hợp. Sau Splash là màn Khôi phục dữ liệu thay cho màn mở app, trong cửa sổ không có thanh điều hướng trái và thanh bên phải. Lúc màn này hiện, app không nhắc, không chạy lịch chạy, không sao lưu; đóng cửa sổ thì ẩn xuống khay (FR-WIN-04) và mở lại vẫn ở màn này; Windows tự chạy app thì chỉ có icon khay, mở cửa sổ thì vào màn này, không có Splash; phím tắt toàn cục và mục khay `Thêm việc nhanh` mở cửa sổ app ở màn này, như FR-WIN-24 (SAFE-02, #23).
Truy về: NT-DL-07

**FR-DL-23** Thư mục sao lưu có bản thì màn có một dòng tiêu đề "Không mở được dữ liệu", không có đoạn giải thích; ngày giờ của bản mới nhất (theo FR-DL-12); nút "Khôi phục"; link "Chọn bản khác…" mở hộp chọn file của Windows ở thư mục sao lưu (#23).
Truy về: NT-DL-07

**FR-DL-24** Thư mục sao lưu không có bản nào hay không còn thì màn chỉ có dòng tiêu đề, nút "Chọn bản sao lưu…" (hộp chọn file mở ở thư mục sao lưu, không còn thì ở Documents) và link "Bắt đầu mới" (#23).
Truy về: NT-DL-07

**FR-DL-25** Bấm "Khôi phục" hay chọn một file thì app kiểm file theo FR-DL-15; trong lúc khôi phục nút thành "Đang khôi phục…" và disable, link ẩn. Lỗi thì dòng đỏ dưới nút theo FR-DL-16, và từ lần lỗi đầu có thêm link "Bắt đầu mới" dưới dòng đỏ (người dùng chốt ở #83). File hợp lệ thì app thay dữ liệu theo FR-DL-17 bước 4 và 5, không có bản sao lưu trước khi nhập, rồi áp FR-DL-18; vào màn mở app. "Bắt đầu mới" chạy onboarding từ màn Giới thiệu như máy mới, hồ sơ mới tạo khi xong (FR-OB-23); cài đặt của máy giữ nguyên, kể cả kết nối Google và thư mục sao lưu (#23).
Truy về: NT-DL-07

### Máy mới: khôi phục ở onboarding

**FR-DL-26** Màn Giới thiệu có link "Khôi phục từ bản sao lưu" dưới nút "Bắt đầu nào". Bấm link thì hộp chọn file của Windows mở ở thư mục sao lưu mặc định (FR-DL-05), chưa có thì ở Documents. Huỷ hộp thì ở lại màn Giới thiệu (ADR-0029, #23).
Truy về: NT-DL-08

**FR-DL-27** App kiểm file theo FR-DL-15; lỗi thì dòng đỏ dưới link theo FR-DL-16, người dùng ở lại màn Giới thiệu. File hợp lệ thì hồ sơ lấy theo file, kể cả UUID (đường tạo hồ sơ thứ hai, CLD-05): app không tạo hai channel và cài đặt mặc định của FR-OB-23, không có bản sao lưu trước khi nhập, áp FR-DL-18, bỏ qua các màn còn lại và vào màn mở app (FR-CD-08, mặc định Hôm nay). Chưa kết nối Google thì người dùng kết nối sau ở Cài đặt › Lịch và FR-GC-28 chạy ở lần kết nối thành công đó; kết nối đã làm ở lần onboarding trước (FR-OB-27) thì FR-GC-28 chạy ngay. Tab Agent theo lần dò lúc khởi động (FR-AG-01, 02) (CLD-05, ADR-0029, #23).
Truy về: NT-DL-08

### Agent

**FR-DL-28** MCP local không có tool xuất, nhập, khôi phục hay đổi thư mục sao lưu; agent không làm được các việc này, kể cả khi người dùng yêu cầu trong chat (ADR-0032, #23).
Truy về: NT-DL-04

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-DL-01 | FR-DL-01, 03, 04, 05, 06, 07, 08 |
| NT-DL-02 | FR-DL-05, 09, 10, 11, 12 |
| NT-DL-03 | FR-DL-01, 02, 13 |
| NT-DL-04 | FR-DL-01, 12, 14, 17, 18, 28 |
| NT-DL-05 | FR-DL-15, 16 |
| NT-DL-06 | FR-DL-19, 20, 21 |
| NT-DL-07 | FR-DL-22, 23, 24, 25 |
| NT-DL-08 | FR-DL-26, 27 |

## 7. Điểm suy ra khi viết

Mọi điểm đã duyệt 08/12/2026 ở #83; điểm C và 8 đổi theo quyết định của người dùng (ghi ở điểm). Mỗi điểm ghi câu đã chốt in đậm và FR chứa nó.

### Khác câu nguồn, đã quyết

A. **Màn Khôi phục dữ liệu có bản sao lưu: từ lần khôi phục lỗi đầu, link "Bắt đầu mới" hiện thêm dưới dòng đỏ.** Theo đúng #23 thì "Bắt đầu mới" chỉ có khi không có bản nào, nên mọi bản đều hỏng là người dùng kẹt ở màn này. Người dùng chốt ở #83 (FR-DL-25).

B. **Ở màn Khôi phục dữ liệu và màn Giới thiệu, lỗi schema mới hơn chỉ là dòng đỏ, không có nút.** #23 cho lỗi này nút mở Cài đặt › Cập nhật, nhưng hai màn đó chưa có dữ liệu và không vào được Cài đặt. Ca này hiếm, vì bản sao lưu thường do chính bản app đó hay bản cũ hơn làm; muốn mở file thì cài bản mới bằng installer (UPD-03). Người dùng chốt ở #83 (FR-DL-16).

C. **Thông báo "Không sao lưu được dữ liệu" theo luật của FR-TB-02, 03: cửa sổ app có focus thì là toast 6 giây, như mọi thông báo khác.** Sửa câu "thông báo Windows" của #23, ADR-0032 và PRD nhóm 12: lỗi thường xảy ra lúc mở app, khi cửa sổ vừa mở và đang có focus. Người dùng chốt ở #83 (FR-DL-19, 20).

### Từ comment kết quả của #23

1. **Hai máy dùng chung một thư mục sao lưu** (vd. cùng OneDrive lúc chuyển máy) **thì danh sách hiện bản của cả hai máy, 7 bản tính chung** (FR-DL-07, 12).
2. **Ngày giờ trên dòng danh sách lấy theo tên file; file hỏng chỉ lộ ra lúc bấm Khôi phục** (FR-DL-12, 23).
3. **Máy ngủ qua 00:00 thì sao lưu lúc máy thức** (FR-DL-04).
4. **Khôi phục bản cũ thì việc trong thùng rác đã quá 30 ngày bị purge ở lần dọn kế tiếp** (FR-DL-18).
5. **"Bắt đầu mới" ở màn Khôi phục dữ liệu chạy onboarding như máy mới; kết nối Google (cài đặt của máy) vẫn giữ** (FR-DL-25).
6. **Lời nhắc đã tới giờ trong ngày không báo lại sau khi nhập**: các lần đã tới giờ là dữ liệu hệ thống của máy, không nằm trong file nên không bị thay. Khép ghi chú ở TC-TB-31 (FR-DL-18).

### Phát sinh khi viết file này

7. **Ngày của bản tự động gần nhất và ngày đã báo lỗi sao lưu là dữ liệu hệ thống của máy**, không hiện ở giao diện, không vào file, như lần kiểm cập nhật (FR-CD-23). Cần để biết hôm nay đã có bản tự động chưa, vì bản trước khi nhập cùng mẫu tên mà không tính (FR-DL-02, 04, 19; thêm dòng ở SRS mục 2.4).
8. **Chưa có hồ sơ thì không sao lưu; ngay khi app có hồ sơ (xong onboarding, khôi phục ở màn Giới thiệu hay ở màn Khôi phục dữ liệu) mà hôm nay chưa có bản tự động thì app sao lưu ngay, và đó là bản tự động của hôm nay.** Nhờ vậy ngay ngày đầu đã có một bản. Đề xuất ban đầu là đợi tới 00:00 hay lần mở app kế tiếp; người dùng chốt sao lưu ngay ở #83 (FR-DL-03, 04).
9. **App tạo thư mục mặc định khi chưa có; thư mục người dùng tự chọn mà không còn thì là lỗi**, không tự tạo lại. Tự tạo lại thư mục đã chọn (vd. ổ USB vừa rút, ổ mạng chưa kết nối) sẽ ghi bản sao lưu vào chỗ người dùng không ngờ (FR-DL-05).
10. **Bản sao lưu khi đổi thư mục tính là bản tự động của hôm nay nếu hôm nay chưa có; bản trước khi nhập thì không**: ADR-0032 gọi bản trước khi nhập là "bản thêm". Nhờ vậy đổi sang thư mục mới sau một lần lỗi thì không phải đợi tới 00:00 (FR-DL-04).
11. **Hai bản trong cùng một phút thì bản sau thêm số `(2)`**: #23 thêm giờ vào tên để bản trước khi nhập không trùng bản tự động, nhưng nhập ngay trong phút app vừa sao lưu vẫn trùng. Ghi đè thì có thể ghi đè chính file người dùng vừa chọn để nhập (FR-DL-06).
12. **App chỉ xoá bản cũ sau khi bản mới ghi xong; file đang ghi dở không mang tên đúng mẫu; bản sao lưu là dữ liệu ở đúng một thời điểm** (FR-DL-07, 08).
13. **Đổi thư mục: hộp chọn mở ở thư mục đang chọn; huỷ hay chọn lại đúng thư mục thì không sao lưu; bản vào thư mục mới lỗi thì vẫn giữ thư mục mới, có dòng đỏ**: người dùng đã chủ động chọn, dòng đỏ cho họ biết ngay (FR-DL-10).
14. **"Mở thư mục" khi thư mục không còn thì toast lỗi "Không tìm thấy thư mục"** (FR-DL-11).
15. **Danh sách trống thì không có chữ; hai bản cùng phút thì bản có số ở trên; danh sách cập nhật ngay khi app vừa sao lưu** (FR-DL-12).
16. **Xuất: chỉ đuôi `.json`; tên đã có thì hộp của Windows hỏi ghi đè; "Mở thư mục" của toast chọn sẵn file; ghi lỗi thì toast lỗi "Không xuất được", không để file dở** (FR-DL-13).
17. **"Nhập…" mở ở Documents, chỉ hiện file `.json`; trong lúc nhập các nút của mục Dữ liệu disable** (FR-DL-14, 17).
18. **Bản sao lưu trước khi nhập lỗi thì không nhập**: bản này là lưới an toàn duy nhất thay cho dialog xác nhận (ADR-0032), nên nhập khi không có nó là mất dữ liệu thật. Timer và lượt agent đã dừng ở bước 1, 2 thì vẫn dừng (FR-DL-17).
19. **Hàng chờ có trong file ở trạng thái tạm ngưng sau khi nhập**, như sau khi mở lại app; hàng chờ là dữ liệu của cuộc nên nằm trong file (FR-DL-02, 18).
20. **Sau khi nhập, timezone của hồ sơ theo Windows; khác timezone trong file thì như đổi timezone**, theo CLD-03 (FR-DL-18).
21. **Nhập xong không có toast "Đã nhập"**: màn mở app hiện dữ liệu mới là đủ (FR-DL-18).
22. **Thông báo sao lưu lỗi có dòng 2 là đường dẫn thư mục** (FR-DL-19). Báo bằng toast khi cửa sổ có focus: xem điểm C.
23. **Dòng đỏ ở mục Dữ liệu hiện mỗi khi lần sao lưu gần nhất lỗi, không cần bấm thông báo** (FR-DL-20).
24. **Khôi phục ở màn Khôi phục dữ liệu không có bản sao lưu trước khi nhập**: không có dữ liệu đọc được; file DB hỏng giữ lại là lưới an toàn. Nút thành "Đang khôi phục…" trong lúc khôi phục (FR-DL-25).
25. **Lúc màn Khôi phục dữ liệu hiện thì không nhắc, không chạy lịch chạy, không sao lưu; đóng cửa sổ, tự chạy cùng Windows, phím tắt toàn cục theo luật của lúc chưa xong onboarding** (FR-OB-26, 27, FR-WIN-24) (FR-DL-22).
26. **Link "Khôi phục từ bản sao lưu" nằm dưới nút "Bắt đầu nào"; hộp chọn file mở ở Documents khi thư mục mặc định chưa có** (FR-DL-26).
27. **Bấm thông báo "Không sao lưu được dữ liệu" là một đường vào thẳng của Cài đặt**, như ⚙ của widget: nút lùi của chuột hay Alt+← về màn trước. Thêm một dòng vào bảng đường vào thẳng của [`cai-dat.md`](cai-dat.md) mục 3.2 và FR-CD-03 (FR-DL-20).

### Bổ sung sau review

28. **Lần dọn ngay sau bản trước khi nhập không xoá file đang được nhập**: khôi phục bản cũ nhất thì luật 7 bản sẽ xoá chính bản vừa khôi phục, và người dùng không quay lại được nó nữa. Thư mục có 8 bản tới lần sao lưu sau (FR-DL-07).
29. **Thời điểm chạy gần nhất của bước trôi không vào file**: SRS mục 2.2 lưu nó ở Hồ sơ, còn [`drift.md`](drift.md) mục 3.10 coi như chưa có lần chạy trước sau khi nhập (FR-DL-02, 18).
30. **Ngày giờ trong tên file theo đồng hồ của máy lúc làm; "hôm nay chưa có bản" xét theo ngày app đang giữ (FR-CD-31).** Sau khi đổi sang timezone lùi giờ, bản của hôm nay có thể mang ngày trong tên sớm hơn bản trước; danh sách và luật 7 bản vẫn xét theo tên. Ca này hiếm và chỉ đổi thứ tự một bản (FR-DL-04, 06, 07).

### Tên hiển thị theo #100 (đã duyệt 14/12/2026 ở #103)

31. **Mọi file dữ liệu người dùng chọn để nhập, kể cả file xuất, đều gọi là "bản sao lưu" trên giao diện**: "Chọn bản sao lưu…", "Không mở được bản sao lưu này", "Cần bản Snow Rise mới hơn để mở bản sao lưu này". File xuất cùng định dạng với bản sao lưu (glossary **Bản sao lưu**), và #100 chốt không dùng chữ "file" hay "tệp" trên giao diện (FR-DL-15, 24, 25, 27).
