# Nhóm Thông báo

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, điểm suy ra đã duyệt (#72), sửa theo #22 (#76), sửa FR-TB-08, 14, 17 theo #74 (#79), sửa FR-TB-01 theo #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

Flow, checklist nghiệm thu và FR của sáu loại thông báo: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, Việc tới giờ, Sự kiện Google, Agent; chỗ báo (thông báo Windows hay toast), giờ nhắc, khi nào không nhắc, bấm vào thì mở đâu, tổng kết bằng agent và Cài đặt › Thông báo. Nguồn là comment kết quả grilling ở #21 và [ADR-0028](../../adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md) (ba lời nhắc ngày, tuần quay lại, tổng kết bằng agent), cùng dòng ghi chú 05/12/2026 ở cuối [ADR-0023](../../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md) và [ADR-0026](../../adr/0026-lich-chay-va-ghi-nho-cua-agent.md). Cài đặt ở [SRS mục 2.4](../SRS.md#24-cài-đặt); giới hạn thông báo của Windows ở WIN-06; dữ liệu rời máy khi tổng kết ở PRIV-02. Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md) mục **Thông báo**: Thông báo Windows, Toast, Việc tới giờ, Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần. Test case: [`tests/thong-bao.md`](../tests/thong-bao.md).

Cả nhóm là **Bắt buộc**.

Câu chữ trên giao diện trong file này là nhãn làm việc, đã soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md) (#25) ở #99; câu chữ cuối viết vào file ngôn ngữ lúc code.

---

## 1. Phạm vi

| Thuộc nhóm này | Thuộc nhóm khác |
|---|---|
| Sáu loại thông báo; báo bằng thông báo Windows hay toast; âm thanh, Không làm phiền, trùng phút, không nhắc bù | Lúc báo, nội dung và chỗ mở của thông báo kết quả lượt agent: [`agent.md`](agent.md) mục 3.18, FR-AG-52, 53. File này chỉ thêm công tắc Agent. Thông báo "Không sao lưu được dữ liệu" (không có công tắc): [`du-lieu.md`](du-lieu.md) FR-DL-19, 20 |
| Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần: ngày, giờ, điều kiện, chữ, bấm vào | Lịch làm việc và giờ làm: SRS mục 2.4, [`bang-va-lich.md`](bang-va-lich.md) FR-BL-02; chỉnh giờ làm ở Cài đặt › Lịch: [`cai-dat.md`](cai-dat.md) FR-CD-10 đến 12. Lịch chạy của agent: [`agent.md`](agent.md) FR-AG-49 |
| Tổng kết bằng agent khi bấm Nhắc cuối ngày, cuối tuần: mở cuộc mới, tự gửi lời nhắn, đường lui khi không có agent | Một lượt, hàng chờ, lỗi, harness (gồm tổng kết ngày): [`agent.md`](agent.md) FR-AG-03, 06, 18, 21. Dò Claude Code, tab Agent khi chưa kết nối: FR-AG-01, 02 |
| Việc tới giờ: timebox nào được nhắc, nút Bắt đầu | Timebox đã đặt, timebox tạm: [`bang-va-lich.md`](bang-va-lich.md) FR-BL-23, 28, 31. Timer, ▶, màn Tập trung, widget: [`tap-trung.md`](tap-trung.md) FR-TT-01, 10, 25, 27, [`viec.md`](viec.md) FR-VIEC-72 |
| Sự kiện Google: sự kiện nào được nhắc | Bản sao sự kiện ngoài, lịch được chọn, sự kiện đã từ chối: [`lich-google.md`](lich-google.md) FR-GC-10, 11. Menu `Hiện lịch`: [`hom-nay.md`](hom-nay.md) FR-HN-25 |
| Khi đang có timer chạy; đặt, đổi giờ sát giờ nhắc; tối đa một lần | Mở cửa sổ app ở Hôm nay: [`windows.md`](windows.md) FR-WIN-02. Khay, chạy nền, thoát hẳn: FR-WIN-04, 06, 07 |
| Cài đặt › Thông báo (sáu dòng) | Khung Cài đặt và các mục khác: [`cai-dat.md`](cai-dat.md) FR-CD-01 đến 05, 13. Màn Chọn giờ làm việc ở onboarding, không nhắc khi chưa có hồ sơ: [`onboarding.md`](onboarding.md) FR-OB-11, 13, 25, 31 |
| | Nhắc hạn chót: không có. Việc tới hạn đã hiện ké kèm "Quá hạn" ([ADR-0015](../../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md), [`hom-nay.md`](hom-nay.md)); nhắc thêm thành spam (#21) |
| | Màn Tổng kết ngày; agent đặt chữ thông báo thay chữ mặc định: Sau 1.0 (PRD mục 7) |

## 2. Bố cục

**Thông báo Windows** (Windows vẽ, ở góc màn hình; app chỉ đưa hai dòng chữ và nút)

```
┌──────────────────────────────────────────┐
│ Snow Rise                                │
│ Viết báo cáo tuần                        │  dòng 1
│ 09:00 – 09:30 · sau 15 phút              │  dòng 2
│ [ Bắt đầu ]                              │  chỉ Việc tới giờ có nút
└──────────────────────────────────────────┘
```

**Toast** (trong cửa sổ app, cùng chỗ toast của agent, 6 giây, không âm thanh)

```
┌────────────────────────────────────────────┐
│ Viết báo cáo tuần                          │
│ 09:00 – 09:30 · sau 15 phút    [ Bắt đầu ] │
└────────────────────────────────────────────┘
┌────────────────────────────────────────────┐   toast mới nằm trên
│ Mỗi sáng, một khởi đầu mới                 │   (điểm 7)
│ Dành vài phút lên kế hoạch cho hôm nay?    │
└────────────────────────────────────────────┘
```

**Cài đặt › Thông báo**

```
┌───────────────────────────────────────────────────────────────┐
│ Nhắc đầu ngày      [ 07:00                        ▾ ]  [ ●━ ] │
│ Nhắc cuối ngày     [ Trước 15 phút                ▾ ]  [ ●━ ] │
│ Nhắc cuối tuần     [ Chủ Nhật ▾ ]  [ 20:00 ▾ ]         [ ●━ ] │
│ ───────────────────────────────────────────────────────────── │
│ Việc tới giờ       [ Trước 15 phút                ▾ ]  [ ●━ ] │
│ Sự kiện Google     [ Trước 15 phút                ▾ ]  [ ●━ ] │
│ Agent                                                  [ ●━ ] │
└───────────────────────────────────────────────────────────────┘
  tắt công tắc: ô của dòng đó mờ (disable), giữ giá trị
```

## 3. Flow

### 3.1 Sáu loại

Nguồn: #21, ADR-0028. Ba lời nhắc ngày, tuần chỉ là thông báo: không có bước, không có thẻ, không phải nhịp (ADR-0023 vẫn đúng).

| Loại | Lúc nhắc (mặc định) | Dòng 1 | Dòng 2 | Nút | Bấm thông báo Windows |
|---|---|---|---|---|---|
| Nhắc đầu ngày | Ngày làm việc, lúc 07:00 | Mỗi sáng, một khởi đầu mới | Dành vài phút lên kế hoạch cho hôm nay? | Không | Cửa sổ app ở Hôm nay |
| Nhắc cuối ngày | Ngày làm việc có dữ liệu, trước 15 phút giờ kết thúc của giờ làm | Khép lại hôm nay | Nhìn lại hôm nay cùng agent? | Không | Tổng kết bằng agent (mục 3.6) |
| Nhắc cuối tuần | Chủ Nhật 20:00, tuần có dữ liệu | Nhìn lại tuần 07 – 13/12 | Tổng kết tuần rồi cùng lên kế hoạch tuần tới? | Không | Tổng kết bằng agent, rồi lên kế hoạch tuần tới |
| Việc tới giờ | Trước 15 phút giờ bắt đầu của timebox đã đặt | Tiêu đề việc | 09:00 – 09:30 · sau 15 phút | Bắt đầu | Cửa sổ app ở Hôm nay, popup Chi tiết việc mở sẵn |
| Sự kiện Google | Trước 15 phút giờ bắt đầu của sự kiện có giờ | Tên sự kiện | 10:00 – 11:00 · sau 15 phút | Không | Cửa sổ app ở Hôm nay |
| Agent | Lượt xong, cần trả lời, lượt theo lịch lỗi | Theo FR-AG-52 | | Không | Theo FR-AG-53 |

- Không nhắc hạn chót (mục 1).
- Ngoài sáu loại này, app chỉ còn thông báo "Không sao lưu được dữ liệu" của nhóm Dữ liệu. Nó không có công tắc ở Cài đặt › Thông báo, và báo bằng thông báo Windows hay toast theo mục 3.2 ([`du-lieu.md`](du-lieu.md) FR-DL-19, #23, #83).
- Giờ nhắc của ba lời nhắc ngày, tuần là giờ lặp trong ngày, tính theo timezone hiện tại (SRS mục 2.3). Việc tới giờ và Sự kiện Google tính từ thời điểm bắt đầu của timebox hay sự kiện; giờ trên dòng 2 hiện theo timezone hiện tại (điểm 5).

### 3.2 Báo ở đâu

Nguồn: #21, WIN-06.

| Người dùng đang | Báo |
|---|---|
| Không ở cửa sổ app: cửa sổ thu nhỏ, ẩn ở khay, hay một cửa sổ khác có focus (kể cả cửa sổ Thêm việc nhanh) | Thông báo Windows |
| Ở trong cửa sổ app (cửa sổ có focus), ở bất kỳ màn nào, kể cả Tập trung | Toast 6 giây, cùng chỗ với toast của agent (FR-AG-52) |

- Thông báo Windows dùng âm mặc định của Windows. Toast không có âm thanh.
- Không làm phiền hay Focus của Windows: app vẫn gửi thông báo Windows, Windows quyết hiện hay không. App không có nút "Tạm tắt thông báo". Toast trong app vẫn hiện, vì người dùng đang ở trong app (điểm 8).
- Ở màn Tập trung vẫn nhắc như thường, trừ luật khi đang có timer chạy (mục 3.9).
- **Trùng phút:** mỗi lời nhắc một thông báo, không gộp. Nhiều toast cùng lúc thì toast mới nằm trên toast cũ, mỗi toast tự ẩn sau 6 giây của nó (điểm 7).
- Bấm thân hay nút của toast không làm toast biến mất; toast vẫn tự ẩn sau 6 giây kể từ lúc hiện (điểm 7). Vì vậy người dùng bấm lại được chính toast đó (mục 3.6).
- **Không nhắc bù:** lúc tới giờ nhắc mà app đã thoát hẳn, máy ngủ hay máy tắt thì lời nhắc đó bị bỏ. Mở lại app hay máy thức dậy sau đó không nhắc, kể cả khi timebox hay sự kiện đang diễn ra (WIN-06, như TC-XN-08 bước 7).
- **Trung tâm thông báo:** thông báo Windows không được bấm thì Windows đưa vào Trung tâm thông báo. Bấm thân hay nút của nó ở đó không có tác dụng, app không báo lỗi (WIN-06). App không tự gỡ thông báo cũ khỏi Trung tâm thông báo.

### 3.3 Nhắc đầu ngày

Nguồn: #21, ADR-0028, #76.

1. Chỉ ngày thuộc lịch làm việc. Nhắc đúng giờ đã chọn ở Cài đặt (mục 3.12): một giờ chẵn từ 00:00 tới 23:00, mặc định 07:00, chọn lần đầu ở card "Thời gian lập kế hoạch mỗi ngày" của onboarding (FR-OB-31). Không tính theo giờ làm: đổi giờ làm không đổi giờ nhắc (điểm 30).
2. Luôn nhắc, kể cả khi danh sách hôm nay trống.
3. Dòng 1 "Mỗi sáng, một khởi đầu mới", dòng 2 "Dành vài phút lên kế hoạch cho hôm nay?" (#25). Toast cùng chữ.
4. Không có nút, không có nút mở agent.
5. Bấm thông báo Windows: cửa sổ app hiện ở Hôm nay, lên trước như FR-WIN-02; luôn là Hôm nay, không theo Màn mở app ([`cai-dat.md`](cai-dat.md) FR-CD-08). Bấm toast: sang màn Hôm nay như bấm mục Hôm nay ở thanh trái (điểm 9).


### 3.4 Nhắc cuối ngày

Nguồn: #21, ADR-0028. Mục đích: tổng kết hôm nay đã làm gì và retro để làm tốt hơn, không phải dọn việc chưa xong.

1. Chỉ ngày thuộc lịch làm việc. Giờ nhắc tính theo giờ kết thúc của giờ làm ngày đó trừ mức đã chọn. Ví dụ giờ làm 08:00–17:00: nhắc 16:45. Giờ làm kết thúc 24:00 mà chọn "Lúc kết thúc giờ làm" thì nhắc 23:59; giờ nhắc sớm hơn 00:00 thì nhắc 00:00 (điểm 12).
2. Chỉ nhắc khi hôm nay có ít nhất một trong ba:
   - một bản ghi thời gian thuộc ngày làm việc hôm nay;
   - một việc có ngày dự định hôm nay, kể cả instance và việc đã xong;
   - một việc xong hôm nay.

   Việc chỉ hiện ké (việc dở, việc tới hạn) không tính. Việc trong thùng rác không tính. Điều kiện xét lúc báo; không đạt thì hôm đó không nhắc, kể cả khi sau đó mới có dữ liệu (điểm 13).
3. Dòng 1 "Khép lại hôm nay", dòng 2 "Nhìn lại hôm nay cùng agent?" (#25). Không có nút.
4. Bấm: tổng kết bằng agent (mục 3.6).

### 3.5 Nhắc cuối tuần

Nguồn: #21, ADR-0028.

1. Người dùng chọn Thứ Sáu, Thứ Bảy hoặc Chủ Nhật và một giờ (bước 15 phút); mặc định Chủ Nhật 20:00. Không bám giờ làm, không xét lịch làm việc.
2. **Tuần tổng kết** là tuần ISO (Thứ Hai–Chủ Nhật) chứa ngày nhắc.
3. Chỉ nhắc khi tuần tổng kết có dữ liệu theo cùng ba điều kiện của Nhắc cuối ngày, xét trên cả 7 ngày của tuần, kể cả ngày sau ngày nhắc (điểm 28).
4. Dòng 1 "Nhìn lại tuần" kèm khoảng của tuần tổng kết, vd. "Nhìn lại tuần 07 – 13/12"; tuần qua hai tháng ghi "Nhìn lại tuần 28/12 – 03/01" (điểm 5). Dòng 2 "Tổng kết tuần rồi cùng lên kế hoạch tuần tới?" (#25). Không có nút.
5. Trùng giờ với Nhắc cuối ngày (vd. Thứ Sáu 16:45): hai thông báo riêng. Trùng giờ với một lịch chạy của agent: cũng hai thông báo, app không gộp (ADR-0028).
6. Bấm: tổng kết bằng agent (mục 3.6), rồi lên kế hoạch tuần tới.

### 3.6 Tổng kết bằng agent

Nguồn: #21, ADR-0028. Bấm Nhắc cuối ngày hay Nhắc cuối tuần khi **lần dò gần nhất đạt** (tab Agent là khung trò chuyện, FR-AG-02):

1. Tab Agent mở **một cuộc mới**:
   - từ thông báo Windows: cửa sổ app hiện ở Hôm nay (FR-WIN-02), tab Agent ở thanh bên mở cuộc mới;
   - từ toast: tab Agent của màn đang xem mở cuộc mới; màn không có thanh bên (Tập trung, Cài đặt) thì sang Hôm nay, như FR-AG-53.
2. App tự gửi lời nhắn như tin của người dùng; lời nhắn hiện trong cuộc:
   - cuối ngày: "Tổng kết hôm nay giúp mình: đã làm được gì, Kế hoạch so với Thực tế, và mai nên làm khác đi thế nào."
   - cuối tuần: "Tổng kết tuần vừa rồi giúp mình, rồi cùng mình lên kế hoạch tuần tới."

   Lời nhắn xưng "mình" như giọng agent (#25).

   Chữ cố định: không có chỗ sửa trong Cài đặt, và khi nằm ở hàng chờ cũng không sửa được (điểm 15). Tiêu đề cuộc tự đặt theo FR-AG-38.
3. Model và effort của cuộc là lựa chọn gần nhất, như mọi cuộc mới (FR-AG-15, điểm 14).
4. Cuộc được tạo và vào danh sách ngay lúc bấm. Lượt chạy theo FR-AG-21: không có lượt nào chạy thì chạy ngay; đang có lượt khác chạy thì lời nhắn vào hàng chờ của cuộc mới. Ở hàng chờ, lời nhắn tổng kết bỏ được bằng × nhưng không sửa được; bỏ rồi thì cuộc không còn tin nào và bị bỏ khỏi danh sách như cuộc trống (FR-AG-09) (điểm 15, 29).
5. Lượt chạy như mọi lượt người dùng gửi: agent ghi thẳng, có khối Đã thay đổi, báo kết quả theo FR-AG-52. Tốn quota, dữ liệu rời máy như khi chat (PRIV-02). Harness có phần tổng kết ngày và tổng kết tuần (FR-AG-06).
6. Lỗi mất đăng nhập, hết giới hạn dùng, lỗi khác: báo trong cuộc theo FR-AG-18; mất đăng nhập kèm hướng dẫn theo FR-AG-03.

**Bấm lại** chính lời nhắc đó (toast còn trên màn hình): mở lại cuộc đã tạo, không tạo cuộc mới, không gửi lần hai. Cuộc đó đã bị xoá, hay bị bỏ vì lời nhắn bị bỏ khỏi hàng chờ, thì chỉ mở tab Agent ở cuộc đang mở (điểm 16, 29).

**Không có agent** (lần dò gần nhất chưa đạt: chưa cài Claude Code, chưa đăng nhập hay bản cũ; tab Agent hiện khối hướng dẫn kết nối, FR-AG-02; thay "tab Agent đang ẩn", #74):

- Nhắc cuối ngày: mở Hôm nay (thông báo Windows: như FR-WIN-02; toast: như bấm mục Hôm nay ở thanh trái).
- Nhắc cuối tuần: mở màn Lịch, kiểu xem Tuần, ở tuần tổng kết. Kiểu xem của màn Lịch đổi thành Tuần và được lưu như khi người dùng tự chọn (FR-BL-16, điểm 17).
- Không gửi gì, không tạo cuộc.

Lần dò gần nhất đạt mà Claude Code đã mất đăng nhập vẫn đi đường agent: lượt lỗi trong cuộc theo FR-AG-03 (điểm 1).

### 3.7 Việc tới giờ

Nguồn: #21.

1. Nhắc ở giờ bắt đầu của mỗi **timebox đã đặt** của việc chưa xong, trừ mức đã chọn. Timebox đã đặt bằng mọi cách: kéo thả, chip Ngày kèm giờ, ▶, lập lịch cứng ("Vào lúc"), agent đặt, hay giờ đổi từ Google (FR-GC-17). Việc có hai timebox trong ngày thì mỗi timebox một lần nhắc (điểm 19).
2. Không nhắc timebox tạm ([ADR-0018](../../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)), việc không có timebox đã đặt, lúc timebox kết thúc.
3. Nhắc cả ngày ngoài lịch làm việc (điểm 3).
4. Dòng 1 tiêu đề việc; dòng 2 giờ của timebox, vd. "09:00 – 09:30". Nhắc trước giờ thì thêm "· sau 15 phút" theo mức ("· sau 5 phút", …, "· sau 1 giờ"); mức Đúng giờ thì không thêm.
5. **Thông báo Windows** có nút **Bắt đầu**:
   - bấm Bắt đầu: timer chạy cho việc (FR-TT-10), timebox theo FR-BL-31, như ▶; không mở cửa sổ app, không mở màn Tập trung. Widget tự hiện theo FR-TT-27;
   - bấm thân: cửa sổ app hiện ở Hôm nay (FR-WIN-02), popup Chi tiết việc của việc đó mở sẵn.
6. **Toast** cùng chữ, có nút **Bắt đầu** như ▶ (FR-VIEC-72): timer chạy và màn Tập trung mở. Bấm thân toast: sang Hôm nay, popup Chi tiết việc mở (điểm 10).
7. Không có nút Báo lại hay Bỏ qua.

**Bắt đầu khi tình hình đã đổi** (điểm 4, 11):

| Lúc bấm Bắt đầu | Kết quả |
|---|---|
| Việc đã xong, ở Drift hay trong thùng rác | Không làm gì, không báo |
| Timer đang chạy cho chính việc đó | Không làm gì |
| Timer đang chạy cho việc khác (chạy sau lúc nhắc) | Đổi dòng đang chạy sang việc này như ▶ (FR-TT-10) |

### 3.8 Sự kiện Google

Nguồn: #21, GC-08, GC-09.

1. App đọc bản sao sự kiện ngoài trong DB (FR-GC-10), nên vẫn nhắc khi offline hay khi kết nối đang lỗi.
2. Nhắc mọi sự kiện có giờ của lịch được chọn, kể cả sự kiện "Rảnh" và "Vắng mặt" (điểm 18). Sự kiện lặp nhắc từng lần.
3. Không nhắc:
   - sự kiện cả ngày;
   - sự kiện "nơi làm việc";
   - sự kiện đã từ chối (FR-GC-11);
   - sự kiện thuộc lịch đang ẩn ở menu `Hiện lịch` (FR-HN-25);
   - sự kiện trên lịch Snow Rise: đó là timebox, đã có Việc tới giờ.
4. Nhắc cả ngày ngoài lịch làm việc (điểm 3).
5. Dòng 1 tên sự kiện (trống thì "(Không có tiêu đề)", điểm 26); dòng 2 "10:00 – 11:00", nhắc trước giờ thì thêm "· sau 15 phút". Không có nút.
6. Bấm thông báo Windows: cửa sổ app ở Hôm nay (FR-WIN-02). Bấm toast: sang Hôm nay (điểm 9).

### 3.9 Khi đang có timer chạy

Nguồn: #21. **Có timer chạy** gồm cả lúc đang nghỉ (FR-TT-25).

- **Việc tới giờ:** không nhắc, kể cả khi việc đang chạy đã lố giờ timebox của nó. Lời nhắc bị bỏ hẳn, không lùi. Việc đang chạy timer cũng không được nhắc. Lý do: người dùng đang cần tập trung.
- **Nhắc đầu ngày, cuối ngày, cuối tuần:** lùi tới lúc không còn timer chạy (dừng, xong, tự dừng, hết giờ nghỉ mà không chạy tiếp), nếu lúc đó vẫn trong ngày của giờ nhắc; qua 00:00 thì bỏ.
  - Nhiều lời nhắc cùng lùi thì báo cùng lúc, mỗi cái một thông báo, theo thứ tự giờ nhắc gốc (điểm 20).
  - Điều kiện có dữ liệu của cuối ngày, cuối tuần xét lúc báo (điểm 13).
  - Timer tự dừng vì máy ngủ, thoát hẳn hay tắt máy thì lời nhắc đang lùi bị bỏ như lỡ giờ; tự dừng vì khoá màn hình thì báo ngay lúc đó bằng thông báo Windows (điểm 20).
- **Sự kiện Google và Agent:** vẫn báo như thường.

### 3.10 Đặt hay đổi giờ sát giờ nhắc

Nguồn: #21. Áp cho Việc tới giờ và Sự kiện Google.

- Chỉ nhắc khi giờ nhắc muộn hơn lúc timebox được đặt hay đổi giờ bắt đầu, hay lúc app nhận sự kiện (hay nhận giờ mới của nó) qua một lượt kéo (điểm 22). Đặt sát giờ thì không nhắc. Ví dụ: 08:50 kéo một việc vào 09:00, mức trước 15 phút, giờ nhắc 08:45 đã qua: không nhắc, kể cả lúc 09:00.
- Đổi giờ bắt đầu sau khi đã nhắc: nhắc lại theo giờ mới, theo luật trên. Chỉ co mép dưới (đổi giờ kết thúc) không phải đổi giờ: không nhắc lại; chưa nhắc thì dòng 2 lấy giờ kết thúc mới (điểm 21).
- Đổi mức nhắc trước ở Cài đặt: lời nhắc chưa tới theo mức mới; giờ nhắc mới đã qua thì bỏ; đã nhắc thì không nhắc lại (điểm 21).
- Trước giờ nhắc mà timebox bị gỡ, việc xong, việc vào Drift, vào thùng rác (kể cả instance bị "Bỏ lần này", FR-VIEC-43), hay sự kiện bị xoá, bị từ chối, thuộc lịch bị bỏ chọn: không nhắc. Lịch đang ẩn xét lúc tới giờ nhắc (mục 3.8).

### 3.11 Tối đa một lần

Nguồn: #21, ADR-0028.

- Nhắc đầu ngày, Nhắc cuối ngày tối đa một lần mỗi ngày; Nhắc cuối tuần một lần mỗi tuần ISO.
- Đổi giờ làm, lịch làm việc, giờ Nhắc đầu ngày, mức Nhắc cuối ngày, thứ hay giờ của Nhắc cuối tuần:
  - đã nhắc rồi mà giờ mới muộn hơn: hôm đó (tuần đó) không nhắc lại;
  - chưa nhắc mà giờ mới đã qua: hôm đó bỏ;
  - chưa nhắc mà giờ mới còn tới: nhắc ở giờ mới.
- Lời nhắc đã tới giờ mà bị bỏ (không có dữ liệu, lùi qua 00:00) cũng tính là lần của ngày đó (điểm 23).
- App nhớ lời nhắc ngày, tuần đã tới giờ, nên thoát rồi mở lại app hay tắt rồi bật công tắc cũng không nhắc lần hai. Đây là dữ liệu hệ thống của máy, không vào file xuất (điểm 2).

### 3.12 Cài đặt › Thông báo

Nguồn: #21, SRS mục 2.4. Khung Cài đặt và các mục khác: [`cai-dat.md`](cai-dat.md).

- Sáu dòng chia hai nhóm: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần · Việc tới giờ, Sự kiện Google, Agent. Hai nhóm ngăn bằng một đường kẻ, không có tiêu đề nhóm, không có chữ giải thích (điểm 25).
- Mỗi dòng một công tắc, mặc định bật. Là cài đặt của hồ sơ. Đổi gì thì lưu và áp ngay.

| Dòng | Ô chọn | Mặc định |
|---|---|---|
| Nhắc đầu ngày | Dropdown giờ 00:00–23:00, bước 1 giờ | 07:00, hay giờ chọn ở onboarding (FR-OB-31) |
| Nhắc cuối ngày | Lúc kết thúc giờ làm · Trước 15 phút · Trước 30 phút · Trước 1 giờ | Trước 15 phút |
| Nhắc cuối tuần | Dropdown thứ: Thứ Sáu · Thứ Bảy · Chủ Nhật; ô giờ 00:00–23:45, bước 15 phút | Chủ Nhật 20:00 |
| Việc tới giờ | Đúng giờ · Trước 5 phút · Trước 10 phút · Trước 15 phút · Trước 30 phút · Trước 1 giờ | Trước 15 phút |
| Sự kiện Google | Như Việc tới giờ. Dòng luôn hiện, kể cả khi chưa kết nối Google Calendar | Trước 15 phút |
| Agent | Chỉ công tắc. Tắt thì không có cả thông báo Windows lẫn toast của agent (FR-AG-52) | Bật |

- Với mặc định: Nhắc đầu ngày 07:00; giờ làm 08:00–17:00 thì Nhắc cuối ngày 16:45.
- Tắt công tắc: ô của dòng đó disable, giữ giá trị. Từ lúc tắt, loại đó không báo, kể cả lời nhắc đang lùi. Bật lại thì chỉ những lời nhắc có giờ nhắc sau lúc bật mới báo, không nhắc bù (điểm 24).
- Không có "Tắt tất cả".
- Onboarding chỉ hỏi giờ Nhắc đầu ngày, ở card "Thời gian lập kế hoạch mỗi ngày" của màn Chọn giờ làm việc (FR-OB-31). Giờ Nhắc cuối ngày suy ra từ giờ làm chọn ở màn đó (#16, #22, FR-OB-13) với mức mặc định.

### 3.13 Prototype kỹ thuật

Làm ở milestone code, không chặn tài liệu này (#21). Prototype kiểm Tauri và Windows làm được các hành vi sau, trên Windows 11 x64, với bản đã cài (WIN-06):

| Sự kiện cần kiểm | FR |
|---|---|
| Hạn hết (expiration): thông báo Việc tới giờ và Sự kiện Google tự mất khỏi Trung tâm thông báo khi timebox hay sự kiện đã bắt đầu | FR-TB-06 |
| Bấm thân hay nút của thông báo đã vào Trung tâm thông báo không có tác dụng và không làm app báo lỗi | FR-TB-06 |
| Nút Bắt đầu chạy timer mà không đưa cửa sổ app lên, kể cả khi cửa sổ đang ẩn ở khay | FR-TB-20 |
| Thông báo dùng âm mặc định; Không làm phiền của Windows chặn được thông báo của app | FR-TB-03 |
| Hai thông báo cùng phút hiện riêng, Windows không gộp | FR-TB-04 |

FR không phụ thuộc kết quả prototype. Hạn hết làm không được thì thông báo cũ nằm lại trong Trung tâm thông báo và bấm vào không có tác dụng, như FR-TB-06. Hành vi khác làm không được thì mở lại quyết định ở một issue mới; FR giữ nguyên tới khi quyết định đó được chốt.

## 4. Checklist nghiệm thu

- [ ] **NT-TB-01** Được báo ở đúng chỗ mình đang nhìn: ngoài app thì thông báo Windows, trong app thì toast im lặng; Không làm phiền của Windows vẫn được tôn trọng.
- [ ] **NT-TB-02** Mỗi ngày làm việc được nhắc bắt đầu ngày ở giờ lập kế hoạch mình chọn; bấm là vào Hôm nay.
- [ ] **NT-TB-03** Cuối một ngày làm việc có làm gì đó thì được nhắc tổng kết; bấm là agent tổng kết ngày cùng mình, không có agent thì về Hôm nay.
- [ ] **NT-TB-04** Cuối tuần được nhắc tổng kết tuần rồi lên kế hoạch tuần tới cùng agent; không có agent thì thấy cả tuần trên Lịch.
- [ ] **NT-TB-05** Được nhắc trước giờ bắt đầu một việc đã xếp giờ, và bắt đầu timer ngay từ thông báo.
- [ ] **NT-TB-06** Được nhắc trước sự kiện có giờ của Google Calendar, kể cả khi offline; không bị nhắc sự kiện đã từ chối hay lịch đang ẩn.
- [ ] **NT-TB-07** Đang chạy timer thì không bị nhắc sang việc khác; lời nhắc ngày, tuần chờ tới lúc mình dừng.
- [ ] **NT-TB-08** Không bị nhắc thừa: không nhắc lặp, không nhắc bù, không nhắc việc đã đổi hay đã bỏ; đổi giờ thì được nhắc theo giờ mới.
- [ ] **NT-TB-09** Bật, tắt và chọn giờ nhắc cho từng loại trong Cài đặt; onboarding chỉ hỏi giờ lập kế hoạch mỗi ngày.

## 5. Yêu cầu chức năng

Mọi FR ở đây là **Bắt buộc**.

### Chung

**FR-TB-01** App có đúng sáu loại thông báo có công tắc ở Cài đặt › Thông báo: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, Việc tới giờ, Sự kiện Google, Agent (FR-AG-52). Ngoài ra chỉ có thông báo "Không sao lưu được dữ liệu", không có công tắc (FR-DL-19). Không nhắc hạn chót. Ba lời nhắc ngày, tuần chỉ là thông báo: không mở bước, thẻ hay màn riêng nào (ADR-0028).
Truy về: NT-TB-01

**FR-TB-02** Lúc báo, cửa sổ app không có focus (thu nhỏ, ẩn ở khay, hay một cửa sổ khác có focus, kể cả cửa sổ Thêm việc nhanh) thì app gửi thông báo Windows; cửa sổ app có focus thì hiện toast 6 giây, cùng chỗ với toast của agent, ở mọi màn kể cả Tập trung. Thông báo Agent theo thêm luật của FR-AG-52 (đang xem đúng cuộc thì không báo) (#21).
Truy về: NT-TB-01

**FR-TB-03** Thông báo Windows có hai dòng chữ của loại đó và dùng âm mặc định của Windows. Toast có cùng hai dòng chữ và không có âm thanh. Không làm phiền hay Focus của Windows đang bật thì app vẫn gửi, Windows quyết hiện hay không; toast trong app vẫn hiện. App không có nút tạm tắt thông báo (#21).
Truy về: NT-TB-01

**FR-TB-04** Nhiều lời nhắc trùng phút thì mỗi cái một thông báo Windows hay một toast, không gộp. Toast mới nằm trên toast cũ; mỗi toast tự ẩn sau 6 giây kể từ lúc hiện; bấm thân hay nút của toast không làm nó ẩn sớm (#21).
Truy về: NT-TB-01

**FR-TB-05** Lúc tới giờ nhắc mà app đã thoát hẳn, máy ngủ hay máy tắt thì lời nhắc đó bị bỏ. Mở lại app hay máy thức dậy không gửi lời nhắc nào có giờ nhắc đã qua, kể cả khi timebox hay sự kiện đang diễn ra (WIN-06, #21).
Truy về: NT-TB-08

**FR-TB-06** Bấm thân hay nút của một thông báo Windows đã vào Trung tâm thông báo thì không có tác dụng: không mở cửa sổ app, không chạy timer, không gửi gì, không báo lỗi. App không tự gỡ thông báo cũ khỏi Trung tâm thông báo, ngoài hạn hết ở mục 3.13 nếu prototype làm được (WIN-06, #21).
Truy về: NT-TB-08

**FR-TB-07** Giờ nhắc của Nhắc đầu ngày, cuối ngày, cuối tuần là giờ trong ngày, tính theo timezone hiện tại. Giờ nhắc của Việc tới giờ và Sự kiện Google tính từ thời điểm bắt đầu của timebox hay sự kiện. Giờ trên dòng 2 hiện theo timezone hiện tại, dạng 24h (SRS mục 2.3).
Truy về: NT-TB-02, NT-TB-05, NT-TB-06

### Nhắc đầu ngày

**FR-TB-08** Nhắc đầu ngày chỉ có ở ngày thuộc lịch làm việc, đúng giờ đã chọn (FR-TB-33). Giờ làm không đổi giờ nhắc. Luôn nhắc, kể cả khi danh sách hôm nay trống (#21, #76).
Truy về: NT-TB-02

**FR-TB-09** Nhắc đầu ngày có dòng 1 "Mỗi sáng, một khởi đầu mới", dòng 2 "Dành vài phút lên kế hoạch cho hôm nay?", không có nút. Bấm thông báo Windows thì cửa sổ app hiện ở Hôm nay như FR-WIN-02. Bấm toast thì sang màn Hôm nay như bấm mục Hôm nay ở thanh trái. Không mở tab Agent (#21, #25).
Truy về: NT-TB-02

### Nhắc cuối ngày

**FR-TB-10** Nhắc cuối ngày chỉ có ở ngày thuộc lịch làm việc, ở giờ kết thúc của giờ làm ngày đó trừ mức đã chọn, và chỉ khi lúc báo hôm nay có ít nhất một: bản ghi thời gian thuộc ngày làm việc hôm nay; việc không trong thùng rác có ngày dự định hôm nay (kể cả instance, kể cả việc đã xong); việc xong hôm nay. Việc chỉ hiện ké không tính. Không đạt thì hôm đó không nhắc, kể cả khi sau đó mới có dữ liệu. Giờ nhắc rơi ra ngoài ngày đó thì kẹp vào trong ngày: sớm hơn 00:00 thì 00:00, từ 24:00 trở đi thì 23:59 (#21, ADR-0028).
Truy về: NT-TB-03

**FR-TB-11** Nhắc cuối ngày có dòng 1 "Khép lại hôm nay", dòng 2 "Nhìn lại hôm nay cùng agent?", không có nút. Bấm thì tổng kết bằng agent theo FR-TB-14 đến 17 (#21, #25).
Truy về: NT-TB-03

### Nhắc cuối tuần

**FR-TB-12** Nhắc cuối tuần ở thứ và giờ đã chọn (FR-TB-34), không bám giờ làm, không xét lịch làm việc. Tuần tổng kết là tuần ISO chứa ngày nhắc. Chỉ nhắc khi lúc báo tuần tổng kết có dữ liệu theo ba điều kiện của FR-TB-10, xét trên cả 7 ngày của tuần (#21, ADR-0028).
Truy về: NT-TB-04

**FR-TB-13** Nhắc cuối tuần có dòng 1 "Nhìn lại tuần" kèm khoảng của tuần tổng kết, dạng "Nhìn lại tuần 07 – 13/12", tuần qua hai tháng dạng "Nhìn lại tuần 28/12 – 03/01"; dòng 2 "Tổng kết tuần rồi cùng lên kế hoạch tuần tới?"; không có nút. Trùng giờ với Nhắc cuối ngày hay với một lịch chạy thì là hai thông báo riêng. Bấm thì tổng kết bằng agent theo FR-TB-14 đến 17 (#21, ADR-0028, #25).
Truy về: NT-TB-04

### Tổng kết bằng agent

**FR-TB-14** Bấm Nhắc cuối ngày hay Nhắc cuối tuần khi lần dò gần nhất đạt (FR-AG-02) thì tab Agent mở một cuộc mới: từ thông báo Windows, cửa sổ app hiện ở Hôm nay (FR-WIN-02) và tab Agent ở thanh bên mở cuộc đó; từ toast, tab Agent của màn đang xem mở cuộc đó, màn không có thanh bên (Tập trung, Cài đặt) thì sang Hôm nay, như FR-AG-53 (#21, ADR-0028).
Truy về: NT-TB-03, NT-TB-04

**FR-TB-15** App tự gửi một lời nhắn với vai người dùng vào cuộc mới; cuộc được tạo và vào danh sách ngay lúc bấm: cuối ngày "Tổng kết hôm nay giúp mình: đã làm được gì, Kế hoạch so với Thực tế, và mai nên làm khác đi thế nào."; cuối tuần "Tổng kết tuần vừa rồi giúp mình, rồi cùng mình lên kế hoạch tuần tới.". Lời nhắn xưng "mình" như giọng agent (#25). Chữ cố định, không có chỗ sửa trong Cài đặt. Tiêu đề cuộc theo FR-AG-38; model và effort là lựa chọn gần nhất như mọi cuộc mới (FR-AG-15). Lượt chạy theo FR-AG-21: đang có lượt khác chạy thì lời nhắn vào hàng chờ của cuộc mới; ở đó nó bỏ được bằng × nhưng không sửa được (khác FR-AG-22), và bỏ rồi thì cuộc không còn tin nào nên bị bỏ khỏi danh sách như cuộc trống (FR-AG-09). Lượt được ghi, báo kết quả và báo lỗi như lượt người dùng gửi (FR-AG-18, 52); mất đăng nhập theo FR-AG-03 (#21, ADR-0028, PRIV-02).
Truy về: NT-TB-03, NT-TB-04

**FR-TB-16** Bấm lại chính lời nhắc đó khi toast còn trên màn hình thì tab Agent mở lại cuộc đã tạo ở lần bấm đầu, theo chỗ mở của FR-TB-14; không tạo cuộc mới, không gửi lời nhắn lần hai. Cuộc đó đã bị xoá, hay bị bỏ vì lời nhắn bị bỏ khỏi hàng chờ, thì chỉ mở tab Agent ở cuộc đang mở (#21).
Truy về: NT-TB-03, NT-TB-04, NT-TB-08

**FR-TB-17** Bấm Nhắc cuối ngày hay Nhắc cuối tuần khi lần dò gần nhất chưa đạt (FR-AG-02; thay "tab Agent đang ẩn", #74) thì app không tạo cuộc, không gửi gì. Nhắc cuối ngày mở Hôm nay (thông báo Windows như FR-WIN-02, toast như bấm mục Hôm nay ở thanh trái). Nhắc cuối tuần mở màn Lịch, kiểu xem Tuần, ở tuần tổng kết; kiểu xem đổi thành Tuần và được lưu như FR-BL-16. Lần dò gần nhất đạt mà Claude Code mất đăng nhập thì vẫn theo FR-TB-14, 15 (#21, ADR-0028).
Truy về: NT-TB-03, NT-TB-04

### Việc tới giờ

**FR-TB-18** Việc tới giờ nhắc một lần cho mỗi timebox đã đặt của việc chưa xong, ở giờ bắt đầu của timebox trừ mức đã chọn (FR-TB-35), cả ở ngày ngoài lịch làm việc. Timebox đặt bằng cách nào cũng vậy: kéo thả, chip Ngày kèm giờ, ▶, lập lịch cứng, agent, hay giờ đổi từ Google (FR-GC-17). Không nhắc timebox tạm, việc không có timebox đã đặt, và không nhắc lúc timebox kết thúc (#21, ADR-0018).
Truy về: NT-TB-05

**FR-TB-19** Việc tới giờ có dòng 1 là tiêu đề việc, dòng 2 là giờ của timebox dạng "09:00 – 09:30"; nhắc trước giờ thì thêm "· sau <mức>", vd. "· sau 15 phút", "· sau 1 giờ"; mức Đúng giờ thì không thêm. Có đúng một nút, Bắt đầu; không có nút Báo lại hay Bỏ qua (#21).
Truy về: NT-TB-05

**FR-TB-20** Bấm Bắt đầu trên thông báo Windows của Việc tới giờ thì timer chạy cho việc đó theo FR-TT-10, timebox theo FR-BL-31, mà không mở hay đưa cửa sổ app lên và không mở màn Tập trung; widget hiện theo FR-TT-27. Bấm thân thông báo thì cửa sổ app hiện ở Hôm nay (FR-WIN-02) với popup Chi tiết việc của việc đó mở sẵn (#21).
Truy về: NT-TB-05

**FR-TB-21** Toast của Việc tới giờ có cùng chữ và nút Bắt đầu. Bấm Bắt đầu thì như ▶ trên dòng việc (FR-VIEC-72): timer chạy và màn Tập trung mở với việc đó; công tắc "Vào màn Tập trung khi bấm ▶" đang tắt thì chỉ timer chạy (FR-CD-17, #74). Bấm thân toast thì sang Hôm nay với popup Chi tiết việc của việc đó mở (#21).
Truy về: NT-TB-05

**FR-TB-22** Lúc bấm Bắt đầu (thông báo Windows hay toast) mà việc đã xong, ở Drift hay trong thùng rác, hoặc timer đang chạy cho chính việc đó, thì không làm gì, không báo. Timer đang chạy cho một việc khác thì Bắt đầu đổi dòng đang chạy sang việc này như ▶ (FR-TT-10) (#21).
Truy về: NT-TB-05

### Sự kiện Google

**FR-TB-23** Sự kiện Google đọc bản sao sự kiện ngoài trong DB (FR-GC-10), nên vẫn nhắc khi offline hay khi kết nối đang lỗi. Nhắc mỗi sự kiện có giờ của lịch được chọn, kể cả "Rảnh" và "Vắng mặt", mỗi lần của sự kiện lặp, ở giờ bắt đầu trừ mức đã chọn (FR-TB-35), cả ở ngày ngoài lịch làm việc. Không nhắc sự kiện cả ngày, sự kiện nơi làm việc, sự kiện đã từ chối (FR-GC-11), sự kiện thuộc lịch đang ẩn ở menu `Hiện lịch` (FR-HN-25) lúc tới giờ nhắc, và sự kiện trên lịch Snow Rise (#21, GC-08, GC-09).
Truy về: NT-TB-06

**FR-TB-24** Sự kiện Google có dòng 1 là tên sự kiện (trống thì "(Không có tiêu đề)"), dòng 2 là giờ dạng "10:00 – 11:00", nhắc trước giờ thì thêm "· sau <mức>"; không có nút. Bấm thông báo Windows thì cửa sổ app hiện ở Hôm nay (FR-WIN-02); bấm toast thì sang màn Hôm nay như bấm mục Hôm nay ở thanh trái (#21).
Truy về: NT-TB-06

### Khi đang có timer chạy

**FR-TB-25** Có timer chạy (kể cả đang nghỉ, FR-TT-25) lúc tới giờ nhắc của một Việc tới giờ thì lời nhắc đó bị bỏ, không lùi, kể cả khi việc đang chạy đã lố giờ timebox của nó. Việc đang chạy timer không được nhắc (#21).
Truy về: NT-TB-07

**FR-TB-26** Có timer chạy (kể cả đang nghỉ) lúc tới giờ Nhắc đầu ngày, cuối ngày hay cuối tuần thì lời nhắc lùi tới lúc không còn timer chạy và không đang nghỉ, nếu lúc đó vẫn trong ngày của giờ nhắc; qua 00:00 thì bỏ. Nhiều lời nhắc cùng lùi thì báo cùng lúc, mỗi cái một thông báo, theo thứ tự giờ nhắc gốc. Điều kiện có dữ liệu của FR-TB-10, 12 xét lúc báo. Timer tự dừng vì máy ngủ, thoát hẳn hay tắt máy thì lời nhắc đang lùi bị bỏ; tự dừng vì khoá màn hình thì lời nhắc báo ngay lúc đó (#21, ADR-0028).
Truy về: NT-TB-07

**FR-TB-27** Sự kiện Google và Agent vẫn báo khi có timer chạy hay đang nghỉ (#21).
Truy về: NT-TB-07

### Đặt và đổi giờ

**FR-TB-28** Việc tới giờ và Sự kiện Google chỉ nhắc khi giờ nhắc muộn hơn lúc timebox được đặt hay đổi giờ bắt đầu, hay lúc một lượt kéo đưa sự kiện (hay giờ bắt đầu mới của nó) vào bản sao. Giờ nhắc đã qua lúc đó thì không nhắc, kể cả khi giờ bắt đầu còn ở tương lai (#21).
Truy về: NT-TB-08

**FR-TB-29** Đổi giờ bắt đầu của timebox hay sự kiện sau khi đã nhắc thì nhắc lại theo giờ mới, theo FR-TB-28. Chỉ đổi giờ kết thúc thì không nhắc lại; chưa nhắc thì dòng 2 lấy giờ kết thúc mới. Đổi mức nhắc trước ở Cài đặt: lời nhắc chưa tới tính theo mức mới, giờ nhắc mới đã qua thì bỏ, lời nhắc đã báo thì không báo lại (#21).
Truy về: NT-TB-08

**FR-TB-30** Trước giờ nhắc mà timebox bị gỡ, việc xong, việc vào Drift, việc vào thùng rác (kể cả instance bị Bỏ lần này, FR-VIEC-43), hay sự kiện bị xoá, bị từ chối, thuộc lịch bị bỏ chọn, hay Google Calendar bị ngắt kết nối, thì không nhắc. Lịch bị ẩn ở menu `Hiện lịch` xét lúc tới giờ nhắc (FR-TB-23): ẩn rồi hiện lại trước giờ nhắc thì vẫn nhắc (#21).
Truy về: NT-TB-08

### Tối đa một lần

**FR-TB-31** Nhắc đầu ngày, Nhắc cuối ngày tối đa một lần mỗi ngày; Nhắc cuối tuần tối đa một lần mỗi tuần ISO. Lời nhắc đã tới giờ, dù đã báo hay bị bỏ (không có dữ liệu, lùi qua 00:00), là lần của ngày (tuần) đó. Đổi giờ làm, lịch làm việc, giờ Nhắc đầu ngày, mức Nhắc cuối ngày, thứ hay giờ cuối tuần: đã tới giờ rồi thì hôm đó (tuần đó) không nhắc lại dù giờ mới muộn hơn; chưa tới giờ mà giờ mới đã qua thì bỏ lần đó; giờ mới còn tới thì nhắc ở giờ mới. App nhớ các lần đã tới giờ, là dữ liệu hệ thống của máy, không vào file xuất; thoát rồi mở lại app không làm nhắc lần hai (#21, ADR-0028).
Truy về: NT-TB-08

### Cài đặt › Thông báo

**FR-TB-32** Cài đặt › Thông báo có sáu dòng theo thứ tự Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, đường kẻ, Việc tới giờ, Sự kiện Google, Agent; không có tiêu đề nhóm, không có chữ giải thích, không có "Tắt tất cả". Mỗi dòng có một công tắc, mặc định bật. Mọi giá trị là cài đặt của hồ sơ, lưu và áp ngay khi đổi. Dòng Sự kiện Google luôn hiện, kể cả khi chưa kết nối Google Calendar (SRS mục 2.4, #21).
Truy về: NT-TB-09

**FR-TB-33** Dòng Nhắc đầu ngày có dropdown giờ chẵn từ 00:00 tới 23:00 (24 giá trị), mặc định 07:00; giá trị lúc tạo hồ sơ là giờ chọn ở màn Chọn giờ làm việc của onboarding (FR-OB-31). Dòng Nhắc cuối ngày có ô chọn "Lúc kết thúc giờ làm · Trước 15 phút · Trước 30 phút · Trước 1 giờ", mặc định Trước 15 phút: giờ làm 08:00–17:00 thì nhắc 16:45 (#21, #76).
Truy về: NT-TB-09

**FR-TB-34** Dòng Nhắc cuối tuần có dropdown thứ (Thứ Sáu, Thứ Bảy, Chủ Nhật) và ô giờ chọn trong 00:00–23:45, bước 15 phút; mặc định Chủ Nhật 20:00 (#21).
Truy về: NT-TB-09

**FR-TB-35** Dòng Việc tới giờ và dòng Sự kiện Google mỗi dòng có ô chọn "Đúng giờ · Trước 5 phút · Trước 10 phút · Trước 15 phút · Trước 30 phút · Trước 1 giờ", mặc định Trước 15 phút (#21).
Truy về: NT-TB-09

**FR-TB-36** Dòng Agent chỉ có công tắc. Tắt thì lượt agent không có thông báo Windows lẫn toast (FR-AG-52) (#21).
Truy về: NT-TB-09

**FR-TB-37** Tắt công tắc của một dòng thì ô chọn của dòng đó disable mà giữ giá trị, và từ lúc đó loại đó không báo, kể cả lời nhắc đang lùi (FR-TB-26). Bật lại thì chỉ những lời nhắc có giờ nhắc sau lúc bật mới báo; lời nhắc có giờ đã qua không được báo bù (#21).
Truy về: NT-TB-09

**FR-TB-38** Onboarding chỉ hỏi một giờ nhắc: giờ Nhắc đầu ngày, ở card "Thời gian lập kế hoạch mỗi ngày" (FR-OB-31). Giờ Nhắc cuối ngày suy ra từ giờ làm chọn ở màn Chọn giờ làm việc (FR-OB-11, 13) với mức mặc định: chọn 08:30–17:30 thì nhắc cuối ngày 17:15. Chưa có hồ sơ thì không nhắc (FR-OB-25) (#21, #22, #76).
Truy về: NT-TB-09

## 6. Truy vết checklist → FR

| NT | FR |
|---|---|
| NT-TB-01 | FR-TB-01, 02, 03, 04 |
| NT-TB-02 | FR-TB-07, 08, 09 |
| NT-TB-03 | FR-TB-10, 11, 14, 15, 16, 17 |
| NT-TB-04 | FR-TB-12, 13, 14, 15, 16, 17 |
| NT-TB-05 | FR-TB-07, 18, 19, 20, 21, 22 |
| NT-TB-06 | FR-TB-07, 23, 24 |
| NT-TB-07 | FR-TB-25, 26, 27 |
| NT-TB-08 | FR-TB-05, 06, 16, 28, 29, 30, 31 |
| NT-TB-09 | FR-TB-32, 33, 34, 35, 36, 37, 38 |

## 7. Điểm suy ra khi viết

Mọi điểm đã duyệt theo đề xuất 05/12/2026 ở #72. Mỗi điểm ghi câu đề xuất in đậm và FR chứa nó.

### Khác câu nguồn, đã quyết

1. **Đường agent hay đường lui theo tab Agent đang hiện hay ẩn (cách viết trước #74).** #72 ghi "Có Claude Code mà chưa đăng nhập vẫn đi đường agent", nhưng FR-AG-01, 02 coi chưa đăng nhập lúc mở app là dò không đạt, nên tab Agent ẩn và không có tab để mở cuộc. Người dùng chọn 05/12/2026 (phiên viết #72): tab Agent đang hiện (cách viết trước #74) thì đi đường agent, kể cả khi Claude Code mất đăng nhập giữa chừng (lượt lỗi theo FR-AG-03); tab ẩn (chưa cài, chưa đăng nhập hay bản cũ lúc mở app) thì đi đường lui. FR-AG-02 giữ nguyên (FR-TB-14, 17). Sửa ở #79: tab Agent nay luôn hiện (#74), nên "tab đang hiện" đọc là lần dò gần nhất đạt, "tab ẩn" là lần dò gần nhất chưa đạt.

### Từ comment kết quả của #21

Năm điểm suy ra ở cuối comment kết quả #21, viết vào FR như đề xuất:

2. **App nhớ lời nhắc ngày, tuần đã tới giờ** để không nhắc lần hai sau khi mở lại app; là dữ liệu hệ thống của máy, không vào file xuất (FR-TB-31).
3. **Việc tới giờ và Sự kiện Google nhắc cả ngày ngoài lịch làm việc**; chỉ ba lời nhắc ngày, tuần giới hạn theo lịch làm việc, riêng cuối tuần theo thứ đã chọn (FR-TB-18, 23).
4. **Bấm Bắt đầu khi việc đã xong** trong lúc thông báo còn hiện thì không làm gì. Đang có timer của việc khác (chạy sau lúc nhắc) thì Bắt đầu đổi dòng đang chạy như ▶ (FR-TB-22).
5. **Giờ nhắc theo timezone hiện tại; tuần qua hai tháng ghi "28/12 – 03/01"** (FR-TB-07, 13).
6. **Toast của ba lời nhắc ngày, tuần không có nút** (FR-TB-09, 11, 13); bấm vào chạy như bấm thông báo Windows nhưng mở ở màn đang xem, như FR-AG-53. "Màn đang xem" áp cho đường agent (FR-TB-14); Nhắc đầu ngày và đường lui thì sang Hôm nay hay màn Lịch (điểm 9, 17).

### Phát sinh khi viết file này

7. **Toast mới nằm trên toast cũ, mỗi toast ẩn sau 6 giây của nó; bấm không làm toast ẩn sớm.** #21 cho "bấm lại chính lời nhắc đó (toast còn trên màn hình)", nên toast phải còn sau lần bấm đầu (FR-TB-04).
8. **Toast trong app vẫn hiện khi Không làm phiền của Windows đang bật**: người dùng đang ở trong app, và #21 chỉ giao thông báo Windows cho Windows xử lý (FR-TB-03).
9. **Bấm thông báo Windows mở cửa sổ app ở Hôm nay như FR-WIN-02** (khôi phục, đưa lên trước, chuỗi popup đóng); **bấm toast thì sang Hôm nay như bấm mục Hôm nay ở thanh trái**. #21 chỉ nói "mở Hôm nay" (FR-TB-09, 17, 24).
10. **Bấm thân toast của Việc tới giờ** thì sang Hôm nay với popup Chi tiết việc mở, như thông báo Windows; điểm 5 của #21 chỉ nói toast của ba lời nhắc ngày, tuần (FR-TB-21).
11. **Bắt đầu không làm gì khi việc ở Drift, trong thùng rác, hay đang chạy timer** của chính việc đó, như việc đã xong; ▶ không có ở việc đã xong và việc ở Drift (FR-VIEC-72) (FR-TB-22).
12. **Giờ Nhắc cuối ngày kẹp vào trong ngày đó**: rơi vào ngày hôm trước (vd. giờ làm 00:00–00:30, nhắc trước 1 giờ) thì nhắc lúc 00:00; rơi vào 24:00 (giờ làm kết thúc 24:00, "Lúc kết thúc giờ làm") thì nhắc 23:59. Để lời nhắc vẫn thuộc đúng ngày làm việc (FR-TB-10). Nhắc đầu ngày không cần kẹp: giờ của nó là một giờ trong ngày (điểm 30).
13. **Điều kiện có dữ liệu xét lúc báo**, kể cả khi lời nhắc bị lùi; không đạt thì hôm đó (tuần đó) không nhắc, kể cả khi sau đó mới có dữ liệu. Việc trong thùng rác không tính (FR-TB-10, 12, 26).
14. **"Model và effort mặc định của tab Agent" đọc là lựa chọn gần nhất của máy**, vì FR-AG-15 cho mọi cuộc mới lấy lựa chọn đó. Cách đọc khác là "Mặc định của Claude Code" và "Mặc định" (không truyền tham số), vì "Mặc định" cũng là tên một lựa chọn ở dropdown. Người dùng chọn lựa chọn gần nhất 05/12/2026 ở #72 (FR-TB-15).
15. **Lời nhắn tổng kết nằm ở hàng chờ thì không sửa được, chỉ bỏ được bằng ×**, theo "Chữ cố định, không sửa được" của #21; khác tin chờ thường ở FR-AG-22. Cho bỏ vì nếu không, người dùng không có cách gỡ một lời nhắn bấm nhầm (FR-TB-15).
16. **Bấm lại khi cuộc đã tạo đã bị xoá** thì chỉ mở tab Agent ở cuộc đang mở, không tạo, không gửi; vẫn giữ "không gửi lần hai" của #21 (FR-TB-16).
17. **Đường lui của Nhắc cuối tuần đổi kiểu xem đã lưu của màn Lịch thành Tuần**, như người dùng tự chọn (FR-BL-16). "Tuần vừa rồi" là tuần tổng kết, kể cả khi bấm sau 00:00 sang tuần mới (FR-TB-17).
18. **Sự kiện "Vắng mặt" có giờ vẫn được nhắc**: #21 liệt kê những gì không nhắc, và "Vắng mặt" không có trong danh sách (FR-TB-23).
19. **Mỗi timebox đã đặt một lần nhắc**, nên việc có hai timebox trong ngày được nhắc hai lần (FR-TB-18).
20. **Lời nhắc cùng lùi báo cùng lúc theo thứ tự giờ gốc.** Timer tự dừng vì máy ngủ, thoát hẳn, tắt máy thì app không còn chạy để báo, nên lời nhắc đang lùi bị bỏ như lỡ giờ; tự dừng vì khoá màn hình thì app vẫn chạy nên báo ngay bằng thông báo Windows (FR-TB-26).
21. **"Đổi giờ" là đổi giờ bắt đầu**: co mép dưới không nhắc lại. Đổi mức nhắc trước ở Cài đặt không nhắc lại lời nhắc đã báo, giờ nhắc mới đã qua thì bỏ (FR-TB-29).
22. **"Lúc app nhận sự kiện" là lúc một lượt kéo đưa sự kiện, hay giờ bắt đầu mới của nó, vào bản sao.** App cần ghi thời điểm đó cho mỗi sự kiện trong bản sao (FR-TB-28).
23. **Lời nhắc ngày, tuần đã tới giờ mà bị bỏ cũng tính là lần của ngày (tuần) đó**, để đổi giờ sau đó không sinh lần thứ hai (FR-TB-31).
24. **Bật lại công tắc không nhắc bù; tắt công tắc bỏ cả lời nhắc đang lùi** (FR-TB-37).
25. **Hai nhóm ngăn bằng đường kẻ, không có tiêu đề nhóm**, theo "không chữ giải thích" của #21. Ô giờ của Nhắc cuối tuần chọn trong 00:00–23:45 (FR-TB-32, 34).
26. **Sự kiện không có tên** hiện "(Không có tiêu đề)" ở dòng 1 (FR-TB-24).
27. **Cửa sổ Thêm việc nhanh có focus thì cửa sổ app không có focus**, nên báo bằng thông báo Windows, như FR-WIN-35 với widget (FR-TB-02).

### Bổ sung sau review

28. **"Tuần đó có dữ liệu" xét trên cả 7 ngày của tuần tổng kết, kể cả ngày sau ngày nhắc** (vd. nhắc Thứ Sáu mà chỉ có việc xếp Thứ Bảy vẫn nhắc), vì #21 nói "xét trên cả tuần" (FR-TB-12).
29. **Cuộc tổng kết được tạo và vào danh sách ngay lúc bấm**, kể cả khi lời nhắn còn ở hàng chờ. Lời nhắn bị bỏ khỏi hàng chờ thì cuộc không còn tin nào và bị bỏ như cuộc trống (FR-AG-09); bấm lại lời nhắc khi đó như khi cuộc đã bị xoá (FR-TB-15, 16).

### Đổi sau #76

30. **Nhắc đầu ngày ở giờ lập kế hoạch người dùng chọn, không tính theo giờ làm.** Người dùng chọn 08/12/2026 ở #76: màn Chọn giờ làm việc của onboarding có card "Thời gian lập kế hoạch mỗi ngày", dropdown giờ chẵn 00:00–23:00, mặc định 07:00; giờ đó là giờ Nhắc đầu ngày ở mỗi ngày làm việc, sửa ở Cài đặt › Thông báo. Thay "trước giờ bắt đầu của giờ làm" với mức Lúc bắt đầu giờ làm, Trước 15, 30 phút, 1 giờ của #21, và "onboarding không hỏi giờ nhắc" (FR-TB-08, 33, 38).
