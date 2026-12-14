# Snow Rise 1.0: SRS

Cập nhật: 08/12/2026 · Trạng thái: bản nháp, chờ duyệt (#9)

Tài liệu này ghi các yêu cầu chung cho cả app: quy ước, mô hình dữ liệu khái niệm, ràng buộc sẵn sàng cloud, yêu cầu riêng cho Windows và yêu cầu phi chức năng. Vấn đề, tính năng và màn hình nằm ở [`PRD.md`](PRD.md). Flow, checklist nghiệm thu và FR của từng nhóm nằm ở `features/<nhóm>.md`. Thuật ngữ theo [`context/GLOSSARY.md`](../../context/GLOSSARY.md).

SRS chỉ mô tả hành vi và dữ liệu, không viết API hay hợp đồng IPC. Ngoại lệ duy nhất là [`mcp-local.md`](mcp-local.md), hợp đồng tool cho agent (#24).

Ô ghi "chờ #xx" do ticket đó điền.

---

## 1. Phạm vi và quy ước

### 1.1 Phạm vi

| Nằm ở SRS | Nằm ở `features/<nhóm>.md` |
|---|---|
| Thực thể, thuộc tính chính, quan hệ, cách lưu thời gian | Flow, nhánh, trường hợp biên của từng tính năng |
| Ràng buộc dữ liệu áp dụng cho mọi nhóm (CLD) | Checklist nghiệm thu và FR của nhóm |
| Yêu cầu Windows và phi chức năng (NFR) | Quy tắc nghiệp vụ riêng của nhóm |

Mâu thuẫn giữa một file nhóm và SRS thì SRS thắng, cho tới khi SRS được sửa.

### 1.2 Quy ước mã

**Mã nhóm** viết hoa, không dấu:

| Nhóm | Mã | Nhóm | Mã |
|---|---|---|---|
| Việc | VIEC | Agent | AG |
| Drift | DRIFT | Google Calendar | GC |
| Mục tiêu | MT | Windows | WIN |
| Hôm nay | HN | Thông báo | TB |
| Bảng và Lịch | BL | Onboarding | OB |
| Chế độ tập trung | TT | Cài đặt | CD |
| Dữ liệu | DL | | |

Nhóm 11 của PRD (Cài đặt và onboarding) chia hai file: `features/onboarding.md` mã OB (#22) và `features/cai-dat.md` mã CD (#74).

**Trong `features/<nhóm>.md`:**

- Mỗi dòng checklist nghiệm thu mang một mã, ví dụ `- [ ] **NT-VIEC-01** …`.
- Mỗi FR mang một mã, ví dụ `FR-VIEC-01`, kèm dòng "Truy về: NT-VIEC-03".
- Nhiều FR có thể truy về cùng một dòng checklist. FR không truy về dòng nào là FR thừa.

**Yêu cầu chung trong SRS** đặt tiền tố theo loại:

| Tiền tố | Loại |
|---|---|
| CLD | Ràng buộc sẵn sàng cloud |
| WIN | Yêu cầu riêng cho Windows |
| PERF | Hiệu năng |
| A11Y | Khả năng tiếp cận |
| UPD | Cài đặt và cập nhật app |
| SAFE | An toàn dữ liệu local |
| PRIV | Quyền riêng tư |
| TEST | Khả năng kiểm thử |
| GC | Tích hợp Google Calendar |

Mã WIN và GC của SRS đánh số từ 01. FR của nhóm dùng `FR-WIN-xx`, `FR-GC-xx`, nên hai loại mã không trùng nhau.

**Test case** dùng mã `TC-<NHÓM>-xx`, ví dụ `TC-VIEC-01`; test case xuyên nhóm dùng `TC-XN-xx`; test case cho yêu cầu chung của SRS dùng `TC-SRS-xx` (#29). Khuôn ở [`tests/khuon.md`](tests/khuon.md) (#10).

**Giữ mã ổn định:** mã đã ghi thì không đánh lại số. Bỏ một yêu cầu thì giữ dòng và ghi "(bỏ)", không xoá.

### 1.3 Mức ưu tiên

Dùng ba mức của PRD: **Bắt buộc**, **Nên có**, **Sau 1.0** ([PRD mục 4](PRD.md#4-tính-năng-theo-nhóm)). Yêu cầu trong SRS không ghi mức là bắt buộc.

## 2. Mô hình dữ liệu khái niệm

Mô hình ở mức khái niệm: tên thực thể, thuộc tính chính và quan hệ. Tên bảng, kiểu cột và index do code quyết định; schema và quy ước ở [`apps/docs/database.md`](../../apps/docs/database.md) (#84).

### 2.1 Sơ đồ

```mermaid
erDiagram
    Channel ||--o{ Viec : "chứa"
    Channel ||--o{ MucTieu : "chứa"
    MucTieu |o--o{ Viec : "gom"
    MucTieu |o--o{ Series : "gắn trong mẫu"
    Series ||--o{ Viec : "sinh instance"
    Series ||--o{ NgayNgoaiLe : "bỏ qua"
    Channel ||--o{ Series : "chứa"
    Viec ||--o{ Subtask : "có"
    Viec ||--o{ Timebox : "xếp giờ"
    Viec ||--o{ BanGhiThoiGian : "đã làm"
    Viec ||--o{ NhatKyHoatDong : "ghi lại"
    CuocTroChuyen ||--o{ TinNhan : "gồm"
    CuocTroChuyen ||--o{ ThayDoiCuaAgent : "Đã thay đổi"
    LichChay |o--o{ CuocTroChuyen : "mỗi lượt một cuộc"
```

Cả file dữ liệu thuộc về một Hồ sơ, nên sơ đồ không vẽ quan hệ tới Hồ sơ (CLD-05).

### 2.2 Thực thể

Mọi thực thể có `id` (UUIDv7), `created_at`, `updated_at`; thực thể xoá được có thêm `deleted_at` (CLD-01, CLD-02, CLD-04).

| Thực thể | Thuộc tính chính | Ghi chú |
|---|---|---|
| **Hồ sơ** | Cài đặt của hồ sơ (mục 2.4); thời điểm chạy gần nhất của bước trôi vào Drift (dữ liệu hệ thống, không hiện ở giao diện) | Đúng một bản ghi mỗi máy |
| **Channel** | tên, màu (một trong 12 màu của bảng màu channel), thứ tự | App tạo sẵn "Công việc" (cam) và "Cá nhân" (xám) khi xong onboarding (FR-OB-23). Không có loại; màu là dữ liệu của hồ sơ, có trong file xuất, không ghi lên Google (#15, [ADR-0016](../adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)). Channel mới nhận màu đầu tiên trong bảng chưa channel nào dùng; xám đứng đầu bảng; hết màu thì quay vòng |
| **Tip** | chữ (`vi`, `en`) | Tip hiện ở Splash. Dữ liệu của app, không thuộc hồ sơ, không vào file xuất; có sẵn 6 tip từ lần chạy đầu. Thêm, sửa, xoá tip bằng cách sửa bảng, không sửa code, không có màn chỉnh (FR-OB-06, #76) |
| **Mục tiêu** | tiêu đề, ghi chú, channel (đúng một), tuần bắt đầu (ngày Thứ Hai của tuần ISO), trạng thái (Mới tạo / Đang thực hiện / Hoàn thành), đã từng có việc, thời điểm hoàn thành, thứ tự | Chỉ người dùng hoặc agent đặt Hoàn thành, agent khi người dùng yêu cầu hoặc đã dặn ([ADR-0025](../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)); không tự hoàn thành. Gắn việc vào mục tiêu Hoàn thành thì mở lại, trừ lần lặp do series tự sinh. Mở lại thì về Đang thực hiện, hoặc Mới tạo nếu chưa từng có việc. Xoá mục tiêu bằng `deleted_at`, không vào Thùng rác; việc chỉ bỏ liên kết (#14, [ADR-0004](../adr/0004-muc-tieu-hoan-thanh-bang-tay-theo-tuan.md)) |
| **Việc** | tiêu đề, ghi chú, channel (đúng một), mục tiêu (không hoặc một), thời lượng dự kiến (luôn có, mặc định 30 phút, #15), priority (luôn có, mặc định Trung bình), hạn chót (thời điểm nếu có giờ, ngày nếu chỉ có ngày), trạng thái (Đã xếp / Drift / Hoàn thành / Đã xoá), ngày dự định (trống khi ở Drift), ngăn (chỉ khi ở Drift, mặc định Nháp), thời điểm vào ngăn, thời điểm Keep gần nhất, thứ tự trong danh sách, thứ tự trong mục tiêu, thời điểm hoàn thành, trạng thái trước khi xoá (gồm ngăn) | Ngăn, thời điểm vào ngăn và thời điểm Keep dùng để chọn việc agent hỏi Keep / Let go khi dọn Drift (#13, #18). Instance có thêm series và ngày gốc; instance tách khỏi series thì bỏ liên kết series, ngày gốc thành ngày ngoại lệ. Instance không bao giờ ở trạng thái Drift: logic nghiệp vụ từ chối mọi đường chuyển (kéo, agent, kể cả thao tác hàng loạt của agent) (#12, #15). Khôi phục từ thùng rác dùng "trạng thái trước khi xoá". Trong DB, Đã xoá là dấu `deleted_at` chứ không phải một giá trị trạng thái: xoá giữ nguyên trạng thái và ngăn, nên trạng thái trước khi xoá không cần cột riêng ([ADR app 0011](../../apps/docs/adr/0011-da-xoa-khong-phai-trang-thai.md)) |
| **Subtask** | tiêu đề, đã xong, thứ tự, Kế hoạch (tuỳ chọn, 5 phút–8 giờ) | Thực thể riêng, không phải việc con: một cấp, tối đa 100 mỗi việc, không có ngày, channel hay timebox. Kế hoạch của subtask không cộng vào Kế hoạch của việc; bản ghi thời gian có thể gắn subtask ([ADR-0021](../adr/0021-subtask-co-ke-hoach-va-timer.md), #17). Xoá subtask thì bản ghi của nó thành bản ghi ở mức việc. Xoá subtask vẫn gắn `deleted_at` nhưng không hiện ở thùng rác (CLD-04, #12) |
| **Series** | quy tắc lặp (loại, mỗi N, các thứ, ngày hoặc thứ n trong tháng, ngày trong năm), mẫu (tiêu đề, ghi chú, channel, mục tiêu, thời lượng, priority, subtask), giờ cố định (tuỳ chọn, lập lịch cứng), đã dừng | Không có điều kiện kết thúc. Dừng lặp bỏ các lần chưa ai đụng tới từ ngày mai; series đã dừng không bật lại, bật lặp trên một lần của nó là tạo series mới. Instance được sinh thật từ hôm nay tới hết 14 ngày sau hôm nay; không sinh bù ngày đã qua (#12) |
| **Ngày ngoại lệ** | series, ngày gốc | Series không bao giờ sinh lại instance cho ngày này |
| **Timebox** | việc, bắt đầu, kết thúc, sự kiện đã ghi trên lịch Snow Rise (nguồn + ID ngoài, nếu có), cần đẩy lên Google | Chỉ lưu timebox đã đặt; timebox tạm suy ra lúc vẽ, không lưu (mục 2.5, [ADR-0018](../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)). Timebox chưa diễn ra luôn nằm trong ngày dự định của việc (#16). Ghi và nhận thay đổi từ Google: GC-11 đến GC-13 |
| **Bản ghi thời gian** | việc, subtask (tuỳ chọn), bắt đầu, kết thúc, nguồn (timer / nhập tay), ngày làm việc | Nằm trọn trong một ngày làm việc: lần chạy qua 00:00 lưu thành hai bản ghi ([ADR-0022](../adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md), #17). Ngày làm việc lưu lúc tạo, không tính lại. Lần chạy timer dưới 5 phút không thành bản ghi, trừ khi kết thúc bằng xong việc hay xong subtask. Bản ghi chồng giờ của cùng việc và cùng subtask (hay cùng ở mức việc) thì gộp làm một; khác subtask thì bản ghi vừa thao tác giữ nguyên, bản ghi kia bị cắt phần chồng (FR-TT-16, #58) |
| **Timer đang chạy** | việc, subtask (tuỳ chọn), thời điểm bắt đầu, mốc "còn chạy" gần nhất | Tối đa một. Mốc ghi mỗi phút; app tắt đột ngột thì lần mở sau dừng timer ở mốc cuối. Timer tự dừng khi khoá màn hình, máy ngủ, thoát app hay tắt máy (ADR-0022). App nhớ thêm dòng chạy gần nhất (việc, subtask), kể cả lần chạy dưới 5 phút, cho phím bấm giờ (FR-WIN-32, #68) |
| **Nhật ký hoạt động** | việc, thời điểm, loại thay đổi, giá trị trước và sau, tác nhân (người dùng / agent / hệ thống) | Chỉ thêm, không sửa, không dùng cho đồng bộ |
| **Cuộc trò chuyện** | tiêu đề (tự đặt theo tin nhắn đầu, đổi được), ID phiên Claude Code để nói tiếp, model, effort, lịch chạy (nếu cuộc do lịch chạy tạo), hàng chờ (các tin chưa gửi, theo thứ tự; tạm ngưng hay không), context window của lượt gần nhất | Giữ tới khi người dùng xoá (`deleted_at`, không vào Thùng rác). Bản 1.0 bỏ các nhịp, bỏ cả bản ghi theo ngày / tuần và mốc đời sống ([ADR-0023](../adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md), #18) |
| **Tin nhắn** | cuộc, vai (người dùng / agent / hệ thống), nội dung, thời điểm, các tool đọc đã gọi, câu hỏi kèm lựa chọn (nếu agent hỏi lại), lỗi (nếu lượt lỗi) | Chỉ thêm |
| **Thay đổi của agent** | cuộc, lượt, thứ tự trong lượt, đối tượng (việc, mục tiêu, channel, lịch chạy, ghi nhớ), giá trị trước và sau, đã hoàn tác | Dữ liệu của khối Đã thay đổi; hoàn tác được tới khi đối tượng bị đổi tiếp (ADR-0025) |
| **Lịch chạy** | tên, giờ trong ngày, các thứ trong tuần, lời nhắn gửi agent, model, effort, bật/tắt, lần chạy gần nhất (thời điểm, kết quả, cuộc) | Tối đa 10. Giờ theo timezone hiện tại ([ADR-0026](../adr/0026-lich-chay-va-ghi-nho-cua-agent.md)) |
| **Ghi nhớ** | nội dung (tối đa 500 ký tự), tác giả (người dùng / agent) | Tối đa 100. Agent đọc ở mỗi lượt (ADR-0026) |
| **Kết nối lịch ngoài** | tài khoản Google (ID lịch chính), trạng thái (đã kết nối / lỗi kết nối), lịch Snow Rise, lịch được chọn | Một tài khoản (GC-01). Thiếu scope cũng là lỗi kết nối (GC-02, GC-05). Phần nào là cài đặt của máy, phần nào của hồ sơ: mục 2.4 |
| **Sự kiện ngoài** | lịch, tiêu đề, bắt đầu, kết thúc (hoặc ngày, nếu là sự kiện cả ngày), màu, rảnh/bận, phản hồi của mình, loại sự kiện, nguồn + ID ngoài | Bản sao dẫn xuất, không phải dữ liệu nghiệp vụ: không xuất, xoá khi ngắt kết nối (GC-08) |

Chuỗi popup đã đi qua (việc ↔ mục tiêu, [ADR-0005](../adr/0005-popup-viec-va-muc-tieu-thay-cho-nhau.md)) chỉ nằm trong bộ nhớ, mất khi đóng popup, không ghi nhật ký (#14).

Lịch sử Hoàn tác chỉ nằm trong bộ nhớ, tối đa 20 thao tác, mất khi thoát hẳn app; không lưu xuống DB. Lịch sử gồm cả thao tác trên mục tiêu: tạo, sửa trường, hoàn thành, mở lại, đổi thứ tự, xoá (#14), và đổi màu channel (#15). Mỗi mục nhớ trạng thái của việc (hoặc mục tiêu) ngay sau thao tác; nếu sau đó hệ thống, Google hay agent đã đổi việc thì không hoàn tác, chỉ báo và bỏ mục đó (#12). Thay đổi của agent không nằm trong lịch sử này: chúng lưu trong DB và hoàn tác ở khối Đã thay đổi (ADR-0025, #18).

### 2.3 Thời gian

Ba kiểu lưu theo CLD-02:

| Kiểu | Áp dụng cho | Cách lưu |
|---|---|---|
| Thời điểm tuyệt đối | hạn chót có giờ, timebox, bản ghi thời gian, timer, `created_at` / `updated_at` / `deleted_at`, thời điểm hoàn thành | UTC |
| Ngày làm việc (ngày lịch 00:00–24:00, [ADR-0017](../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)) | ngày dự định, hạn chót chỉ có ngày, ngày gốc, ngày ngoại lệ, ngày làm việc của bản ghi thời gian, tuần bắt đầu của mục tiêu (ngày Thứ Hai của tuần) | Ngày thuần `YYYY-MM-DD`, không đổi khi đổi timezone |
| Giờ lặp trong ngày | giờ làm, giờ cố định của series, giờ nhắc | `HH:mm` địa phương, diễn giải theo timezone hiện tại |

- **Hạn chót** có hai dạng (#12):
  - **Có giờ:** thời điểm tuyệt đối. Đổi timezone thì giờ hiển thị đổi theo, ví dụ 17:00 ở Hà Nội thành 19:00 ở Tokyo.
  - **Chỉ có ngày:** lưu ngày thuần như ngày dự định, không đổi khi đổi timezone. Việc thành quá hạn khi ngày đó kết thúc, tức lúc 00:00 của ngày lịch hôm sau theo timezone hiện tại. Không bỏ qua ngày nghỉ: hạn chót Thứ Sáu quá hạn lúc 00:00 Thứ Bảy (#16, ADR-0017).
- **Giờ cố định của series** (lập lịch cứng) quy ra thời điểm lúc sinh lần, theo timezone hiện tại và luật giờ của ngày gốc. Timebox đã sinh giữ thời điểm đó khi người dùng đổi timezone; chỉ lần sinh sau đó theo timezone mới (#31).
- **Ngày làm việc của bản ghi thời gian** lưu lúc tạo. Sau đó đổi timezone thì số liệu của ngày cũ vẫn đứng yên.
- **Tuần** bắt đầu từ Thứ Hai theo ISO 8601. Cho chọn ngày đầu tuần là việc sau 1.0.
- **Hiển thị** theo `vi-VN`: giờ 24h, ngày dạng `02/12/2026`.

### 2.4 Cài đặt

| Cài đặt | Loại | Ghi chú |
|---|---|---|
| Timezone | của hồ sơ | Theo Windows, tự cập nhật; mọi giờ theo timezone mới ngay lúc đổi; hôm nay không đi lùi, sang ngày lúc 00:00 theo timezone mới ([ADR-0031](../adr/0031-doi-timezone-hom-nay-khong-di-lui.md)). Không hiện trong Cài đặt, không có thông báo khi đổi (#74) |
| Lịch làm việc | của hồ sơ | Bản 1.0: ngày làm việc cố định Thứ Hai–Thứ Sáu, không đổi được; giờ làm (bắt đầu – kết thúc) là một khoảng áp cho mọi ngày, kể cả Thứ Bảy và Chủ Nhật. Onboarding hỏi giờ làm, chọn sẵn 08:00–18:00; chỉnh ở Cài đặt › Lịch bằng thanh trượt hai đầu, bước 15 phút, áp ngay cho hôm nay (#16, #22, #74). Chọn ngày làm việc và giờ làm riêng từng ngày là việc sau 1.0. Được tạo cùng hồ sơ khi xong onboarding ([ADR-0029](../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md)). Không còn mốc đầu ngày (ADR-0017) |
| Giờ và bật/tắt từng loại nhắc | của hồ sơ | Cài đặt › Thông báo, mỗi loại một công tắc, mặc định bật (#21, [ADR-0028](../adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md)). Nhắc đầu ngày: một giờ chẵn 00:00–23:00, mặc định 07:00, chọn lần đầu ở màn Chọn giờ làm việc của onboarding (#76). Nhắc cuối ngày: lúc kết thúc giờ làm, trước 15 phút, 30 phút hay 1 giờ, mặc định trước 15 phút. Nhắc cuối tuần: Thứ Sáu, Thứ Bảy hay Chủ Nhật và một giờ (bước 15 phút), mặc định Chủ Nhật 20:00. Việc tới giờ và Sự kiện Google: đúng giờ, trước 5, 10, 15, 30 phút hay 1 giờ, mặc định trước 15 phút. Agent: chỉ công tắc. Tắt thì giữ giá trị đã chọn |
| Phím tắt toàn cục | của máy | Phím mở cửa sổ Thêm việc nhanh, mặc định Ctrl+Alt+N (#12); phím bấm giờ (*Nên có*), mặc định Ctrl+Alt+Space. Đổi ở Cài đặt › Windows, hai phím không trùng nhau (#20) |
| Tự khởi động | của máy | Mặc định bật, đăng ký với Windows ngay lần chạy đầu; Cài đặt › Windows đọc trạng thái thật của Windows (WIN-04, #20) |
| Vị trí cửa sổ, widget; thanh điều hướng trái và thanh bên mở hay thu | của máy | Mỗi thanh một trạng thái (#15). Cửa sổ app: vị trí, kích thước, phóng to hay không; widget: vị trí theo từng màn hình (#20) |
| Lịch nào đang hiện ở tab Lịch và màn Lịch | của máy | Menu `Hiện lịch`: Snow Rise, từng lịch Google đang đồng bộ, Việc đã hoàn thành. Dùng chung cho tab Lịch ở mọi màn và màn Lịch. Chỉ ảnh hưởng chỗ xem, agent vẫn tránh giờ bận; khác với lịch được chọn để đồng bộ ở GC-06 (#15) |
| Kiểu xem của màn Lịch | của máy | Ngày, 5 ngày, Tuần hoặc Tháng; mở lại app vẫn giữ (#16). Mặc định Tuần là điểm suy ra, đã duyệt ở #51 (FR-BL-16) |
| Ngăn nào của Lưu trữ đang thu gọn | của máy | Dùng chung cho màn Lưu trữ và tab Lưu trữ. Bộ lọc của Lưu trữ không lưu: mở lại app thì hết lọc (#13) |
| Hiện việc đang bấm giờ khi rời Snow Rise, tiếng chuông | của máy | Cài đặt › Tập trung, mở từ nút cài đặt trên widget; cả hai mặc định bật. Chuông kêu khi Thực tế chạm Kế hoạch và khi hết giờ nghỉ (#17, #74) |
| Vào màn Tập trung khi bấm ▶; thời lượng nghỉ | của máy | Cài đặt › Tập trung. Công tắc mặc định bật; tắt thì ▶ chỉ chạy timer. Thời lượng nghỉ 5, 10, 15, 20 hay 30 phút, mặc định 5 (#74) |
| Màn mở app; ẩn việc đã xong ở Hôm nay | của máy | Cài đặt › Chung. Màn mở app: Hôm nay, Bảng hay Lịch, mặc định Hôm nay. Ẩn việc đã xong: mặc định tắt, chỉ áp ở màn Hôm nay khi xem hôm nay (#74) |
| Thư mục sao lưu | của máy | Đường dẫn chỉ đúng trên máy này. Mặc định `Documents\Snow Rise\Sao lưu`, đổi ở Cài đặt › Dữ liệu; đổi thì bản cũ ở lại thư mục cũ, app sao lưu ngay một bản vào thư mục mới ([ADR-0032](../adr/0032-sao-luu-la-file-xuat-tu-dong-nhap-khong-hoi.md), #23) |
| Ngày của bản sao lưu tự động gần nhất; ngày đã báo lỗi sao lưu | của máy | Dữ liệu hệ thống, không hiện ở giao diện, không vào file xuất. Để biết hôm nay đã có bản tự động chưa (bản trước khi nhập cùng mẫu tên mà không tính) và chỉ báo lỗi một lần mỗi ngày ([`features/du-lieu.md`](features/du-lieu.md) FR-DL-04, 19; điểm suy ra đã duyệt ở #83) |
| Kết nối Claude Code | của máy | Không lưu gì của Claude Code, chỉ dò lại mỗi lần (khi mở app, khi vào màn Kết nối agent của onboarding, khi mở Cài đặt › Agent, khi mở tab Agent lúc chưa đạt, khi bấm "Kiểm tra lại"; #74) |
| Model và effort gần nhất | của máy | Cuộc mới và lịch chạy mới lấy lựa chọn này (#18) |
| Tắt mọi lịch chạy | của máy | Công tắc trong danh sách lịch chạy; tắt thì không lượt theo lịch nào chạy trên máy này (#18) |
| Giao diện sáng / tối / theo hệ thống | của máy | Mỗi máy chọn riêng; Cài đặt › Chung, mặc định Theo hệ thống (#74) |
| Lần kiểm cập nhật gần nhất; installer của bản ngay trước | của máy | Dữ liệu hệ thống, không hiện ở giao diện. Mỗi ngày app tự kiểm một lần, lúc mở app lần đầu trong ngày; chỉ giữ installer của bản ngay trước ([ADR-0030](../adr/0030-tu-cap-nhat-tu-github-releases.md)) |
| Kết nối Google | của máy | Tài khoản (ID lịch chính, GC-02) và trạng thái; token nằm trong Credential Manager của máy |
| Lịch Google được chọn để hiển thị | của hồ sơ | GC-06 |
| Lịch Snow Rise trên Google | của hồ sơ | ID của lịch app đã tạo để ghi timebox (GC-10) |

Cài đặt mới do ticket nhóm chốt thì thêm vào bảng này, kèm loại.

### 2.5 Dữ liệu suy ra, không lưu

Tính lại mỗi khi cần, không lưu thành cột (CLD-10):

- Việc dở, quá hạn, lần bỏ lỡ, danh sách hôm nay (gồm việc hiện ké, #15, [ADR-0015](../adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md)).
- Lần dự kiến của series (xa hơn 14 ngày tới). Hiện giống lần đã sinh; thao tác lên nó thì app sinh lần đó (#16).
- Timebox tạm: hàng giờ gợi ý cho việc chưa có timebox đã đặt, xếp theo thứ tự danh sách của ngày, trong giờ làm ([ADR-0018](../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)).
- Số ngày bị hoãn, tính theo lịch làm việc hiện tại cho cả những ngày đã qua; không lưu lịch sử của lịch làm việc (#13).
- Thời gian thực tế của một việc (tổng mọi bản ghi thời gian, kể cả bản ghi gắn subtask) và của một subtask (tổng bản ghi gắn nó).
- Tổng Kế hoạch, tổng Thực tế và Thực tế theo từng ngày của một mục tiêu. Việc đã xong chưa có bản ghi thì lấy Kế hoạch; việc chưa xong chưa có bản ghi tính 0 (#14).
- Mọi số tổng kết và tóm tắt ngày, tuần.

Trôi vào Drift thì khác: đó là thay đổi trạng thái thật, được lưu và ghi nhật ký (CLD-09). Việc chỉ trôi lúc sang ngày mới (00:00, ADR-0017). Dòng nhật ký mang thời điểm trôi: mốc muộn hơn giữa 00:00 ngay sau ngày thứ 4 của số ngày bị hoãn và 00:00 đầu tiên sau lần chạy trước của bước trôi, không phải lúc app chạy bước trôi; `updated_at` vẫn theo đồng hồ máy (CLD-07, #13). Để tính được, app lưu thời điểm chạy gần nhất của bước trôi ở Hồ sơ (mục 2.2); giá trị này được lưu, không thuộc danh sách suy ra ở trên (#35).

## 3. Ràng buộc sẵn sàng cloud

Nguồn: [ADR-0001](../adr/0001-ban-1-0-local-kien-truc-san-sang-cloud.md), kết quả issue #5, cập nhật theo #6 và #7. Bản 1.0 chỉ giữ bất biến dữ liệu tối thiểu mà mọi mô hình đồng bộ sau này đều cần. Không chọn thuật toán đồng bộ, không dựng khung đồng bộ.

- **CLD-01 Định danh.** Mọi bản ghi nghiệp vụ có một UUIDv7 sinh trên máy lúc tạo, không bao giờ đổi và không dùng lại. Bản ghi tham chiếu nhau bằng UUID, không dùng số tự tăng.
- **CLD-02 Thời gian.** Lưu theo ba kiểu ở mục 2.3. Timezone lưu theo tên IANA. Mọi bản ghi có `created_at` và `updated_at`.
- **CLD-03 Timezone của Hồ sơ.** Là cài đặt của hồ sơ, đi theo Windows và tự cập nhật khi Windows đổi. Mọi giờ hiện theo timezone mới ngay lúc đổi. Hôm nay là ngày lớn hơn giữa ngày app đang giữ và ngày lịch theo timezone mới, nên không bao giờ đi lùi; ngày mới bắt đầu lúc 00:00 theo timezone mới, hoặc ở thời điểm đầu tiên có thật của ngày nếu 00:00 không tồn tại vì đổi giờ mùa hè (ADR-0031, #74; thay "có hiệu lực từ ngày làm việc kế tiếp").
- **CLD-04 Xoá.** Xoá là gắn `deleted_at`, kể cả bản ghi không hiện ở thùng rác: subtask bị xoá, lần lặp bị bỏ khi series đổi quy tắc hoặc dừng lặp, việc bị hoàn tác lúc vừa tạo (#12). Xoá hẳn (purge) chỉ do bước dọn dẹp chạy 30 ngày sau `deleted_at`, chung một thời hạn cho mọi bản ghi (#7, #12). Chỉ việc hiện ở thùng rác.
- **CLD-05 Hồ sơ.** Mỗi máy có đúng một Hồ sơ mang UUID. Hồ sơ được tạo khi người dùng xong onboarding (bấm Xong hoặc Tiếp tục ở màn Kết nối agent), hoặc lấy theo file khi khôi phục từ bản sao lưu ở màn Giới thiệu của onboarding (#23), không phải lúc app chạy lần đầu; dữ liệu đã có hồ sơ (cài đè, cài lại sau khi gỡ, UPD-04) thì không chạy onboarding ([ADR-0029](../adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md), #22). Bản ghi nghiệp vụ không có `owner_id`: cả file dữ liệu thuộc về Hồ sơ. Khi có tài khoản, lần đăng nhập đầu gắn Hồ sơ với tài khoản và tải toàn bộ dữ liệu lên.
- **CLD-06 Ranh giới lưu trữ.** Chỉ một tầng repository trong crate `core` (`apps/crates/core/`, không phụ thuộc Tauri, [ADR app 0001](../../apps/docs/adr/0001-cargo-workspace-crate-core-tach-tauri.md)) được đụng tới SQLite. Frontend chỉ gọi command. Logic nghiệp vụ (ngày làm việc, trôi vào Drift, sinh instance…) viết bằng Rust thuần, không phụ thuộc chuyện dữ liệu ở local hay trên cloud. Bộ đồng bộ sau này chỉ cắm vào tầng lưu trữ.
- **CLD-07 Một tiến trình ghi.** Chỉ tiến trình chính được ghi DB. Widget, khay và cửa sổ Thêm việc nhanh đều đi qua tiến trình này (`single-instance`); MCP local nối tới nó qua named pipe (SAFE-05). Tầng repository tự đặt `created_at` / `updated_at` / `deleted_at` theo đồng hồ máy; `updated_at` tính theo cả bản ghi.
- **CLD-08 Hai loại cài đặt.** Cài đặt của hồ sơ lưu trong DB như dữ liệu nghiệp vụ, sau này được đồng bộ. Cài đặt của máy lưu riêng, không bao giờ đồng bộ (mục 2.4).
- **CLD-09 Dữ liệu tự sinh idempotent.** Có khoá tự nhiên được ràng buộc duy nhất:
  - Instance: duy nhất theo (series, ngày gốc).
  - Trôi vào Drift, sinh instance và purge thùng rác chạy lại bao nhiêu lần cũng cho cùng một kết quả, kể cả khi app tắt nhiều ngày rồi mở lại.
- **CLD-10 Số tổng hợp chỉ tính lại, không lưu.** Chỉ lưu những gì người dùng tự nhập (mục 2.5).
- **CLD-11 Nguồn ngoài.** Bản ghi lấy từ Google Calendar giữ UUID riêng và lưu nguồn + ID ngoài thành một trường riêng, không dùng làm khoá. Token OAuth nằm trong Windows Credential Manager, không nằm trong DB. Sự kiện ngoài là bản sao dẫn xuất, không phải dữ liệu nghiệp vụ: không xuất, không đồng bộ cloud, xoá khi ngắt kết nối (#11).
- **CLD-12 Schema và migration.** DB có số phiên bản schema; migration chạy tuần tự. App tự giữ một bản sao file DB trước mỗi lần migration. Gặp DB hay file nhập có schema mới hơn thì từ chối và báo cần cập nhật app. File nhập của bản cũ hơn được nâng cấp bằng chính các migration ([ADR app 0005](../../apps/docs/adr/0005-migration-tu-viet-nang-file-xuat-qua-migration.md), #84).
- **CLD-13 Xuất và nhập.** Xuất toàn bộ dữ liệu nghiệp vụ và cài đặt của hồ sơ ra một file JSON có ghi phiên bản schema; gồm cả bản ghi đã xoá mà chưa purge, không gồm cài đặt của máy, token, sự kiện ngoài và bảng tip. Nhập theo kiểu thay thế toàn bộ, nhận luôn UUID Hồ sơ trong file. File gồm cả cuộc trò chuyện, ghi nhớ và lịch chạy của agent. Bản sao lưu dùng đúng định dạng này; khôi phục là nhập (ADR-0032). Kiểm file trước khi đụng tới dữ liệu; file của schema cũ hơn thì tự nâng rồi nhập. Flow: [`features/du-lieu.md`](features/du-lieu.md) (#23).

**Cố ý không làm ở 1.0:**

1. Tài khoản, đăng nhập, server, đồng bộ, nhiều hồ sơ trên một máy.
2. Thuật toán đồng bộ, hàng đợi lệnh, `version` / `baseVersion`, vector clock, CRDT.
3. Lịch sử thay đổi, nhật ký kiểm toán, event log dùng cho đồng bộ. Nhật ký hoạt động của từng việc là tính năng cho người dùng đọc, không thuộc mục này.
4. Dấu thời gian theo từng trường; xử lý đồng hồ máy bị lệch.
5. Cột `owner_id` trên bản ghi nghiệp vụ.
6. Nhập kiểu gộp; xuất CSV.
7. Migration ngược.
8. Chọn timezone khác với Windows.
9. Lưu số tổng hợp.

## 4. Yêu cầu riêng cho Windows

Nguồn: kết quả issue #4 (Tauri 2.13, plugin chính thức 2.x). Flow chi tiết ở [`features/windows.md`](features/windows.md), test case ở [`tests/windows.md`](tests/windows.md). Flow chốt ở #20.

- **WIN-01 Một phiên bản app.** Mở app lần hai thì đưa cửa sổ đang có lên trước, không mở tiến trình mới (`single-instance`).
- **WIN-02 Chạy nền.** Đóng cửa sổ (×, Alt+F4) thì ẩn xuống khay, app vẫn chạy, không báo gì. Thoát hẳn chỉ từ menu khay, không hỏi (#20).
- **WIN-03 Khay.** Bấm trái icon khay thì mở cửa sổ app. Menu chuột phải: Mở Snow Rise, Thêm việc nhanh (mở cửa sổ Thêm việc nhanh, #12), Thoát (#20).
- **WIN-04 Tự khởi động.** Bật mặc định, tắt được trong Cài đặt. Tự chạy cùng Windows thì app chỉ nằm ở khay, không mở cửa sổ (#20). Người dùng tắt trong Windows Settings hay Task Manager thì Cài đặt phản ánh đúng.
- **WIN-05 Phím tắt toàn cục.** Chạy khi app còn ở khay. Phím bị app khác chiếm thì báo và cho chọn phím khác. App thoát hẳn thì phím không còn tác dụng.
- **WIN-06 Toast.** Toast chỉ gửi được khi app đang chạy, vì Windows không lên lịch toast cho app desktop và không đánh thức app đã tắt. Nút trên toast chỉ nhận bấm khi toast còn trên màn hình. Toast cần app đã cài đặt, không chạy từ bản build thô. Vì vậy mọi lời nhắc lỡ giờ (app thoát hẳn, máy ngủ, máy tắt) đều bỏ, không nhắc bù; bấm thông báo đã vào Trung tâm thông báo thì không có tác dụng, app không báo lỗi. Prototype kỹ thuật ở milestone code kiểm thêm hạn hết (expiration) để thông báo tự mất khi timebox hay sự kiện đã bắt đầu (#21).
- **WIN-07 Mica** (bỏ, sau 1.0, #20). Chỉ trên Windows 11. Windows tự về màu đặc khi cửa sổ mất focus, tắt hiệu ứng trong suốt hoặc bật tiết kiệm pin; giao diện phải đọc được ở cả hai trạng thái.
- **WIN-08 Widget nổi.** Cửa sổ phụ không viền, luôn nằm trên, không hiện ở taskbar. Nền đặc bo góc; không dùng nền trong suốt ở 1.0 (#20).
- **WIN-09 Nhiều cửa sổ.** Mỗi cửa sổ (chính, widget, Thêm việc nhanh) thêm một renderer WebView2. Cửa sổ chỉ tạo khi cần; đã tạo thì đóng chỉ ẩn đi, giữ renderer cho lần sau (#20).
- **WIN-10 Bí mật.** Token và khoá chỉ nằm trong Windows Credential Manager.
- **WIN-11 Phiên bản Windows.** Bản 1.0 chính thức hỗ trợ Windows 11 x64. Windows 10 không được kiểm thử nhưng cũng không bị chặn cài. ARM64 là việc sau 1.0.
- **WIN-12 Khung cửa sổ tự vẽ.** Cửa sổ app không có thanh tiêu đề của Windows; nút thu nhỏ, phóng to và đóng do app vẽ. Vẫn giữ các hành vi của Windows: kéo để di chuyển, bấm đúp để phóng to, kéo lên mép trên để phóng to, Snap Layouts khi rê lên nút phóng to, menu hệ thống khi bấm chuột phải (#20).

## 5. Yêu cầu phi chức năng

### 5.1 Hiệu năng

Đo trên máy của người làm sản phẩm, bằng bản đã cài (không phải bản dev).

- **PERF-01** Mở lại cửa sổ từ khay mất dưới 0,5 giây. Để đạt mức này, đóng cửa sổ chỉ ẩn đi, không huỷ WebView.
- **PERF-02** Khởi động lạnh tới khi dùng được màn Hôm nay mất dưới 2 giây.
- **PERF-03** Giao diện phản hồi dưới 100 ms khi thêm, sửa, kéo hay xong một việc.
- **PERF-04** Cửa sổ Thêm việc nhanh hiện dưới 300 ms sau khi bấm phím tắt toàn cục.
- **PERF-05** Khi chạy nền ở khay, tổng RAM (tính cả WebView2) dưới 250 MB.
- **PERF-06** Vẫn đạt PERF-02 và PERF-03 với lượng dữ liệu tương đương 5 năm dùng, khoảng 20.000 việc.
- **PERF-07** Lúc agent chạy, giao diện vẫn thao tác được bình thường.
- **PERF-08** Drift có 1.000 việc thì màn Lưu trữ mở dưới 300 ms và cuộn mượt. Drift không giới hạn số việc. Dữ liệu nằm trong một file SQLite, không chia theo tháng (#13).

### 5.2 Khả năng tiếp cận

- **A11Y-01** Mọi thao tác chính làm được bằng bàn phím, và luôn thấy rõ ô đang được chọn.
- **A11Y-02** Độ tương phản đạt WCAG 2.2 AA ở cả giao diện sáng lẫn tối.
- **A11Y-03** Windows bật "giảm hiệu ứng động" thì app tắt chuyển động, kể cả hiệu ứng đầy lên của thanh tiến độ ở Hôm nay (#15).
- **A11Y-04** Giao diện không vỡ ở mức phóng to 100–200%.
- **A11Y-05** Nút và ô nhập có nhãn cho trình đọc màn hình. Bản 1.0 chưa kiểm thử trọn flow với Narrator.

### 5.3 Cài đặt và cập nhật app

- **UPD-01** Đóng gói bằng installer NSIS, cài theo user, không cần quyền admin. Toast chỉ chạy với app đã cài (WIN-06), nên bản dùng riêng vẫn phải có installer.
- **UPD-02** Bản 1.0 chưa ký số; chấp nhận cảnh báo SmartScreen khi cài.
- **UPD-03** Cập nhật trong app từ GitHub Releases (ADR-0030, #74): mỗi ngày app tự kiểm một lần lúc mở app lần đầu trong ngày, và khi bấm "Kiểm tra" ở Cài đặt › Cập nhật; chỉ lấy bản ổn định. Bấm "Cập nhật" thì app tải bản mới trong lúc vẫn chạy, tải xong thì thoát hẳn, installer chạy không cần bấm, cài xong app tự mở lại. Tải hay cài hỏng thì app chạy tiếp ở bản cũ. Dữ liệu giữ nguyên, migration tự chạy (CLD-12). Cài đè bằng tay vẫn được. Thay "cập nhật bằng tay".
- **UPD-04** Gỡ app không xoá dữ liệu.
- Chữ ký số là việc sau 1.0. Bản cập nhật ký bằng khoá riêng của updater, khác chữ ký số Windows (ADR-0030).

### 5.4 An toàn dữ liệu local

Một số yêu cầu đã có ở CLD:

- xoá để lại dấu vết (CLD-04);
- một tiến trình ghi (CLD-07);
- token nằm ngoài DB (CLD-11);
- giữ bản sao trước mỗi lần migration (CLD-12).

App cũng tự sao lưu mỗi ngày lịch một bản vào thư mục sao lưu và giữ 7 bản mới nhất; ngay trước mỗi lần nhập, app sao lưu dữ liệu đang có ([PRD nhóm 12](PRD.md#4-tính-năng-theo-nhóm), ADR-0032, #23). Sao lưu chạy nền, không làm chậm thao tác của người dùng.

- **SAFE-01** Mỗi thao tác của người dùng chạy trong một transaction. Tắt máy đột ngột thì mất nhiều nhất thao tác đang làm dở, DB không bị hỏng.
- **SAFE-02** Mỗi lần mở app đều kiểm tra DB. DB hỏng thì app không ghi đè: file DB hỏng được đổi tên và giữ lại, app hiện màn Khôi phục dữ liệu, đề nghị khôi phục từ bản sao lưu mới nhất (#23).
- **SAFE-03** File DB không mã hoá. Dữ liệu được bảo vệ nhờ tài khoản Windows, và BitLocker nếu máy bật.
- **SAFE-04** Log lưu trên máy, xoay vòng, không chứa nội dung việc (tiêu đề, ghi chú).
- **SAFE-05** MCP local không mở cổng mạng nào, kể cả cổng loopback, và mọi thao tác ghi đều đi qua tiến trình chính (CLD-07). Tiến trình MCP nối tới tiến trình chính qua named pipe mà chỉ user Windows hiện tại mở được. Mỗi lượt có một token riêng; lệnh mang token sai hay token của lượt đã kết thúc thì bị từ chối. Tiến trình chính chỉ nhận lệnh có trong hợp đồng tool ([`mcp-local.md`](mcp-local.md)) và kiểm luật ở đó, nên client giả cũng không vượt được giới hạn cứng ([ADR-0034](../adr/0034-gioi-han-cung-cua-agent-la-khong-co-tool.md), ADR app 0012, #24).
- **SAFE-06 Nội dung từ bên ngoài.** Chữ của agent (FR-AG-16), tiêu đề sự kiện Google và mọi chữ agent ghi vào việc, mục tiêu đều có thể chứa mã hay lệnh chèn lấy từ trang web, lịch hay dữ liệu đã có. Giao diện hiện chúng như chữ:
  - Markdown được render, HTML thô thì không: thẻ HTML hiện thành chữ.
  - Link chỉ mở khi người dùng bấm, bằng trình duyệt mặc định; webview không điều hướng đi đâu. Chỉ nhận `http`, `https`, `mailto`.
  - Không tự tải ảnh hay tài nguyên nào từ mạng.
  - Webview chỉ nạp tài nguyên đóng gói trong app.

  Lý do: mã chạy được trong webview gọi được command của app, vượt qua giới hạn cứng của tool (ADR-0025); URL ảnh tự tải mang được dữ liệu ra khỏi máy, trái PRIV-02 (#82).
- **SAFE-07 Bí mật phát hành.** Repo `tannguyenho/snow-rise` để public (ADR-0030). Khoá riêng ký updater và client secret của OAuth client Google không nằm trong repo, kể cả lịch sử git; bản build lấy chúng từ biến môi trường hay secret của CI. Khoá riêng có ít nhất một bản sao lưu ngoài máy build, vì mất khoá thì các bản đã cài không cập nhật được nữa. Client secret vẫn nằm trong bản cài: Google không coi secret của client "Desktop app" là bí mật, nên an toàn của kết nối dựa vào PKCE và redirect loopback (mục 6), không dựa vào secret (#82).

### 5.5 Quyền riêng tư

- **PRIV-01** App không gửi dữ liệu sử dụng ra khỏi máy, không có telemetry. Muốn thêm thì phải mở lại ADR-0001.
- **PRIV-02** Dữ liệu chỉ rời máy qua hai đường người dùng chủ động bật: Google Calendar (sau khi kết nối) và agent (khi người dùng chat với agent, kể cả khi bấm Nhắc cuối ngày hay Nhắc cuối tuần để app gửi lời nhắn tổng kết (ADR-0028), hoặc khi một lịch chạy đang bật tới giờ; Claude Code của người dùng gửi nội dung lên Anthropic theo điều khoản của họ, ADR-0026). Thay "mỗi lần người dùng bấm chạy" (#18). Kiểm tra cập nhật (ADR-0030) gửi một request tới GitHub Releases, không kèm dữ liệu nào của người dùng; không có công tắc tắt (#74).

### 5.6 Khả năng kiểm thử

Cần để viết và chạy test theo [`tests/khuon.md`](tests/khuon.md) (#10).

- **TEST-01** Logic nghiệp vụ lấy thời điểm hiện tại và timezone từ một nguồn đồng hồ truyền vào, không gọi thẳng đồng hồ hệ thống. Nhờ vậy test Unit và Tích hợp đặt được bất kỳ thời điểm nào.
- **TEST-02** Có một bản build test, không phát hành, cho phép đặt và cho chạy đồng hồ giả, đặt timezone giả, nạp bộ dữ liệu mẫu. Bản phát hành không có các cửa này.
- **TEST-03** Đường dẫn tới lệnh `claude` thay được trong bản build test, để test dùng agent giả trả về kịch bản dựng sẵn thay cho Claude Code.
- **TEST-04** Bản phát hành ghi vào log thời gian của các phép đo PERF-01 đến PERF-04 và PERF-08, tính từ lúc nhận thao tác tới khung hình đầu tiên hiện kết quả. Log chỉ có tên phép đo và số mili giây, không có nội dung việc (SAFE-04). Cách đo ở [`tests/chung.md`](tests/chung.md) (#29).
- **TEST-05** Địa chỉ OAuth và Calendar API của Google thay được trong bản build test, để test dùng một Google giả chạy trên máy thay cho Google thật: giả được trang đồng ý, lỗi theo kịch bản (`invalid_grant`, 403, 404, 410, 5xx, 429), mất mạng và có mạng lại. Mô tả ở [`tests/lich-google.md`](tests/lich-google.md) (#65).
- **TEST-06** Địa chỉ GitHub Releases mà app kiểm và tải bản mới thay được trong bản build test, để test dùng một GitHub giả chạy trên máy thay cho GitHub thật: giả được danh sách release (ổn định, pre-release, draft), trả chậm, mất mạng, file tải hỏng, chữ ký sai, và ghi lại mọi request nhận được. Mô tả ở [`tests/cai-dat.md`](tests/cai-dat.md) (#79).

## 6. Tích hợp Google Calendar

Nguồn: kết quả issue #11 và #19, [ADR-0003](../adr/0003-ket-noi-google-calendar-tren-may-lich-rieng.md), [ADR-0027](../adr/0027-vong-doi-lich-snow-rise.md). Tài liệu Google đọc ngày 02/12/2026 và 05/12/2026. Flow, màn hình và trạng thái lỗi nằm ở [`features/lich-google.md`](features/lich-google.md), test case ở [`tests/lich-google.md`](tests/lich-google.md) (#65).

- **GC-01 Một tài khoản.** App kết nối đúng một tài khoản Google. Muốn xem lịch của tài khoản khác thì chia sẻ lịch đó sang tài khoản đã kết nối. Nhiều tài khoản để sau 1.0.
- **GC-02 Đăng nhập.**
  - Client loại "Desktop app" thuộc project Google Cloud của Snow Rise. Client ID nằm sẵn trong app; không cho người dùng nhập client ID riêng.
  - App mở trình duyệt mặc định (không dùng WebView), nhận mã qua redirect loopback `http://127.0.0.1:<cổng ngẫu nhiên>` và đổi mã bằng PKCE `S256`. Trình duyệt luôn hiện màn chọn tài khoản (`prompt=select_account`), để người dùng không kết nối nhầm tài khoản đang đăng nhập sẵn (#19).
  - Nút "Kết nối Google Calendar" nằm ở mục Lịch trong Cài đặt. Dòng cuối menu `Hiện lịch` (ở header tab Lịch và màn Lịch) là `Kết nối Google Calendar…` hoặc `Quản lý lịch…`, mở thẳng phần kết nối của mục đó. Trong lúc chờ trình duyệt, mục ghi "Đang chờ trình duyệt…" kèm nút Huỷ, không giới hạn thời gian. Người dùng từ chối trên màn của Google thì mục về lại nút kết nối, không kèm chữ nào (#19).
  - Màn đồng ý của Google cho bỏ tick từng scope. App đọc trường `scope` của phản hồi token; thiếu một trong ba scope của GC-03 thì kết nối ở trạng thái "lỗi kết nối" (GC-05), không tạo lịch, không kéo, không đẩy, cho tới khi người dùng kết nối lại và cấp đủ (#19).
  - App nhận ra tài khoản bằng ID của lịch chính (`primary: true`) trong danh sách lịch, và hiện tên của lịch đó (thường là email). Không xin thêm scope (#19). Thiếu scope `calendar.calendarlist.readonly` thì app không đọc được lịch chính: phần kết nối không có tên tài khoản, hoặc giữ tên đã đọc được trước đó (#65).
  - Không có server của Snow Rise ở giữa. Refresh token nằm trong Credential Manager (CLD-11, WIN-10).
- **GC-03 Scope.** App xin ba scope và không xin scope ghi trên lịch khác:
  - `calendar.calendarlist.readonly`: đọc danh sách lịch;
  - `calendar.events.readonly`: đọc sự kiện của các lịch được chọn;
  - `calendar.app.created`: tạo lịch Snow Rise và ghi sự kiện vào đó.
- **GC-04 Trạng thái phát hành.**
  - OAuth app để ở External, In production, chưa xác minh.
  - Người dùng thấy màn "Google chưa xác minh ứng dụng này" khi kết nối.
  - Tối đa 100 người dùng trong cả vòng đời project, không đặt lại được.
  - Không dùng chế độ Testing, vì ở chế độ đó refresh token hết hạn sau 7 ngày.
  - Xác minh với Google là việc sau 1.0, làm trước khi số người dùng chạm giới hạn.
- **GC-05 Token chết.** Google từ chối refresh token (`invalid_grant`) khi người dùng thu hồi quyền, khi token 6 tháng không dùng, hoặc khi một tài khoản có quá 100 token cho cùng một client. Lúc đó kết nối chuyển sang "lỗi kết nối" và app ngừng kéo, ngừng đẩy cho tới khi người dùng kết nối lại. Dữ liệu của hồ sơ không bị ảnh hưởng. Lỗi thiếu quyền (403 do quyền bị thu hồi) và kết nối thiếu scope (GC-02) cũng là lỗi kết nối (#19):
  - Mục Lịch trong Cài đặt hiện "Lỗi kết nối" và nút "Kết nối lại" thay chỗ "Đồng bộ ngay". Màn Lịch và tab Lịch có một dòng báo ở đầu lịch, cùng kiểu dòng báo của GC-08, kèm nút "Kết nối lại"; thiếu scope thì câu là "Thiếu quyền truy cập lịch". Không có thông báo Windows hay toast về lỗi; lời nhắc Sự kiện Google vẫn có vì đọc bản sao (#21).
  - Bản sao sự kiện ngoài vẫn hiện, agent vẫn tránh giờ bận theo bản sao đó. Timebox đổi trong lúc này mang cờ "cần đẩy".
  - Google trả 5xx, hết hạn mức (429) hay mạng đứt giữa lượt thì không phải lỗi kết nối: xử lý như offline, bỏ qua lượt, không báo; phần chưa đẩy được giữ cờ "cần đẩy".
- **GC-06 Chọn lịch.**
  - Lần kết nối đầu, app chọn sẵn những lịch đang bật trong Google Calendar (cờ `selected`), trừ lịch tên "Snow Rise": đó là lịch Snow Rise cũ còn sót (GC-16), và lúc này app chưa có ID nào để nhận ra nó (#65).
  - Sau đó chỉ người dùng đổi lựa chọn. Lịch mới thêm bên Google mặc định không được chọn.
  - Màu lấy theo màu lịch của Google, và theo màu riêng của sự kiện nếu có.
  - Mục Lịch trong Cài đặt, khi đã kết nối, gồm: tên tài khoản và nút "Ngắt kết nối"; nút "Đồng bộ ngay"; danh sách lịch của tài khoản (chấm màu, tên, ô chọn), không có lịch Snow Rise. Không có dòng "Đồng bộ lúc…". Bật một lịch thì app kéo sự kiện của lịch đó ngay; tắt thì xoá bản sao sự kiện của lịch đó (#19).
  - Lịch đang được chọn biến mất bên Google (bị xoá, huỷ theo dõi, bị thu hồi chia sẻ) thì lượt kéo kế tiếp bỏ nó khỏi lựa chọn, xoá bản sao sự kiện của nó và dòng của nó trong menu `Hiện lịch`, không báo. Xuất hiện lại thì nó là lịch mới, mặc định không được chọn (#19).
- **GC-07 Kéo thay đổi về.** Kênh push (`watch`) của Google cần một địa chỉ HTTPS công khai, nên app tự kéo:
  - khi mở app;
  - khi cửa sổ hiện lại từ khay;
  - mỗi 5 phút khi app đang chạy, kể cả khi ở khay;
  - khi máy có mạng lại (#19);
  - khi người dùng bấm "Đồng bộ ngay" ở mục Lịch trong Cài đặt, hoặc nút ↻ trên một timebox chưa đồng bộ (GC-13).

  Máy offline thì bỏ qua lượt đó, không báo lỗi; nút "Đồng bộ ngay" bị disable. Đang chạy lượt thì icon trên nút "Đồng bộ ngay" xoay, không có chữ (#19). Hạn mức của Google là 600 request mỗi phút cho mỗi người dùng và 10.000 mỗi phút cho cả project.
- **GC-08 Sự kiện ngoài.**
  - App giữ bản sao sự kiện của các lịch được chọn, từ ngày đầu tháng trước tới hết 3 tháng tới, và làm mới ở mỗi lượt kéo. Sự kiện lặp được bung thành từng lần.
  - Xem ngày ngoài phạm vi đó thì app tải khi cần. Nếu offline, timebox và việc vẫn hiện (dữ liệu local), chỉ thiếu sự kiện Google; đầu lịch có một dòng báo cần kết nối mạng để hiện sự kiện của những ngày này (#16).
  - Bản sao là dữ liệu dẫn xuất (CLD-11, CLD-13).
- **GC-09 Hiển thị và giờ bận.**
  - Sự kiện người dùng đã từ chối thì không hiện.
  - Sự kiện cả ngày không chặn giờ.
  - Sự kiện có giờ là **bận**, trừ hai loại: sự kiện đánh dấu "Rảnh" (`transparency: transparent`) và sự kiện "nơi làm việc" (`workingLocation`). Sự kiện "Vắng mặt" (`outOfOffice`) là bận.
  - Agent không xếp timebox chồng lên giờ bận: tool từ chối và trả các khoảng bận bị chồng. Chỉ khi người dùng yêu cầu rõ thì agent mới xếp chồng (#24). Người dùng tự xếp chồng vẫn được; trên lịch, các khối chồng giờ chia cột cạnh nhau (#16). Lập lịch cứng vẫn tạo timebox đúng giờ cố định.
  - Timebox tạm không phải giờ bận và né giờ bận khi xếp hàng (ADR-0018).
- **GC-10 Lịch Snow Rise.** Lần kết nối đầu, app tạo một lịch phụ tên "Snow Rise" và chỉ ghi vào lịch đó. App không bao giờ tạo, sửa hay xoá sự kiện trên lịch nào khác. App tự quản vòng đời của lịch này (GC-14 đến GC-17, ADR-0027). Lần kết nối đầu, danh sách lịch hiện ngay, nút "Đồng bộ ngay" xoay cho tới khi app tạo xong lịch, ghi xong timebox và kéo xong sự kiện (#19).
- **GC-11 Ghi timebox.**
  - Mỗi timebox đã đặt chưa diễn ra được ghi thành một sự kiện mang tiêu đề việc. Timebox tạm không bao giờ được ghi (ADR-0018). Sự kiện không mang ghi chú, subtask, channel hay mục tiêu.
  - Lúc mới kết nối, app ghi các timebox chưa diễn ra đang có. Timebox đã qua thì không ghi bù.
  - Timebox bị gỡ (#7) hoặc việc bị xoá thì app xoá sự kiện tương ứng. Timebox đã qua được giữ lại thì sự kiện cũng giữ.
  - Bản 1.0 không có nút tắt việc ghi timebox. Người dùng muốn không thấy thì ẩn lịch Snow Rise trong Google.
- **GC-12 Sửa trên Google.** Mỗi lượt kéo đọc cả lịch Snow Rise:
  - Sự kiện đổi giờ trong cùng ngày làm việc: timebox đổi theo.
  - Sự kiện chuyển sang ngày làm việc khác: việc được dời có chủ đích sang ngày đó (số ngày bị hoãn đếm lại, #7) và timebox lấy giờ mới.
  - Sự kiện bị xoá: app gỡ timebox, việc giữ ngày dự định.
  - Đổi tiêu đề hay nội dung khác: app bỏ qua, lượt đẩy sau ghi đè lại.
  - Sự kiện chưa diễn ra bị kéo về một ngày trước hôm nay: app không dời việc, lượt đẩy sau trả sự kiện về giờ cũ. Kéo về một giờ đã qua trong hôm nay thì đổi theo như thường (#19).
  - Sự kiện của timebox đã qua: đổi giờ thì app bỏ qua, lượt đẩy sau ghi đè lại; bị xoá thì timebox giữ nguyên, chỉ mất liên kết, app không ghi lại sự kiện (#19).
  - Hai bên cùng sửa giữa hai lượt kéo: lần sửa sau cùng thắng, so `updated` của Google với `updated_at` của timebox.
  - Mỗi thay đổi nhận từ Google được ghi vào nhật ký hoạt động với tác nhân "hệ thống", kèm nguồn Google Calendar.
- **GC-13 Đẩy và timebox chưa đồng bộ.** Có mạng thì app đẩy ngay mỗi lần timebox đổi, gộp các thay đổi trong vài giây (#19). Timebox đã đổi mà chưa đẩy được thì mang cờ "cần đẩy" (**chưa đồng bộ**). Lượt kéo có mạng kế tiếp đẩy trạng thái hiện tại của timebox lên. App không lưu từng lệnh sửa, nên đây không phải hàng đợi lệnh nằm trong danh sách "cố ý không làm" ở mục 3. Offline không chặn thao tác nào.
  - Khối timebox chưa đồng bộ có nút ↻ ở góc trên phải, ở kiểu xem Ngày, 5 ngày, Tuần của màn Lịch và ở tab Lịch; dòng việc ở kiểu xem Tháng không có. Không tooltip, không chữ; nhãn cho trình đọc màn hình là "Đồng bộ lại". Chưa kết nối thì không có nút này (#19).
  - Bấm ↻ thì chạy một lượt như "Đồng bộ ngay", đẩy mọi timebox chưa đồng bộ; không mở Chi tiết việc, không bắt đầu kéo khối. Đang chạy lượt thì icon xoay; đẩy được thì nút biến mất; offline thì icon thôi xoay và nằm lại, không báo. Đang lỗi kết nối thì bấm ↻ là chạy flow "Kết nối lại" (#19).
- **GC-14 Ngắt kết nối.** Nút "Ngắt kết nối" ở mục Lịch trong Cài đặt; không hỏi, không có dòng mô tả. App xoá lịch Snow Rise trên Google, thu hồi token với Google, xoá token trong Credential Manager, xoá bản sao sự kiện ngoài (CLD-11), xoá ID sự kiện và cờ "cần đẩy" trên timebox, xoá lựa chọn lịch. Timebox trong app giữ nguyên. Kết nối lại được coi như lần đầu. Offline thì nút bị disable. Đang lỗi kết nối do `invalid_grant` hay 403 thì chỉ dọn trên máy; lịch Snow Rise nằm lại trên Google vì app không còn quyền (ADR-0027, #19). Lỗi kết nối do thiếu scope thì token vẫn còn hiệu lực: app vẫn thu hồi token, và xoá lịch Snow Rise nếu có và còn quyền (#65).
- **GC-15 Lịch Snow Rise bị xoá bên Google.** Google không khôi phục được lịch đã xoá. Lượt kéo thấy lịch Snow Rise đã mất (404, 410, hoặc không còn trong danh sách lịch) thì không gỡ timebox nào: luật xoá sự kiện ở GC-12 chỉ áp dụng cho từng sự kiện. App tạo lại lịch ngay trong lượt đó, tối đa một lần mỗi lượt, ghi lại mọi timebox chưa diễn ra, không báo (ADR-0027, #19).
- **GC-16 Kết nối lại.** Cùng tài khoản (so ID lịch chính, GC-02): lịch Snow Rise cũ còn truy cập được thì dùng tiếp và đẩy các timebox chưa đồng bộ; không truy cập được thì tạo lịch mới như GC-15. Tài khoản khác: coi như kết nối lần đầu; app xoá bản sao sự kiện của tài khoản cũ, chọn lịch theo GC-06, tạo lịch Snow Rise mới, bỏ ID sự kiện cũ trên timebox và ghi lại các timebox chưa diễn ra; lịch trên tài khoản cũ nằm lại. Lịch Snow Rise cũ còn sót trên một tài khoản hiện như lịch thường, mặc định không được chọn. Không báo (ADR-0027, #19).
- **GC-17 Nhập dữ liệu.** Nhập thay thế toàn bộ (CLD-13): kết nối Google là cài đặt của máy nên giữ nguyên; ID lịch Snow Rise và lịch được chọn là cài đặt của hồ sơ nên lấy theo file. Ngay sau khi nhập, hoặc ở lần kết nối kế tiếp nếu lúc nhập chưa kết nối (ADR-0027, #19):
  1. Lịch Snow Rise trong file có trên tài khoản đang kết nối thì dùng nó, không thì tạo mới. Lịch Snow Rise đang dùng trước khi nhập, nếu khác, thì app xoá.
  2. App đối chiếu một lần, lấy dữ liệu vừa nhập làm chuẩn: sự kiện trên lịch Snow Rise không khớp timebox nào thì xoá; timebox chưa diễn ra mà sự kiện không còn thì ghi lại, không gỡ timebox như GC-12.
  3. Lịch được chọn trong file mà tài khoản không có thì bỏ; không còn lịch nào thì chọn theo GC-06.

## 7. Nguồn

| Phần | Nguồn |
|---|---|
| Tích hợp Google Calendar | ADR-0003, ADR-0027, #11, #19 |
| Ràng buộc sẵn sàng cloud | ADR-0001, #5 |
| Vòng đời việc, thùng rác, trôi vào Drift | #7 |
| Thuộc tính việc, subtask, series và lập lịch cứng, Hoàn tác, tìm kiếm, phím tắt thêm việc nhanh | #12 |
| Ngăn của Drift, màn Lưu trữ, Keep / Let go, thời điểm ghi trôi vào Drift | #13 |
| Bỏ mốc đầu ngày, giờ làm, timebox tạm và đã đặt, kiểu xem Lịch, ngày đã qua nhận thả để log | #16, ADR-0017, ADR-0018, [ADR-0019](../adr/0019-ngay-da-qua-nhan-tha-de-log-viec-thanh-hoan-thanh.md) |
| Danh sách hôm nay, màu channel, thời lượng dự kiến mặc định 30 phút, cài đặt thu gọn thanh và ẩn hiện lịch | #15, ADR-0015, ADR-0016 |
| Timer, bản ghi thời gian, subtask có Kế hoạch, widget nổi | #17, ADR-0021, ADR-0022 |
| Danh sách tính năng, nhóm | #6, PRD |
| Khả năng của Tauri trên Windows | #4 |
| Agent qua Claude Code | [ADR-0002](../adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md) |
| Cuộc trò chuyện, thay đổi của agent, lịch chạy, ghi nhớ, PRIV-02 | #18, ADR-0023, [ADR-0024](../adr/0024-moi-truong-agent-chi-mcp-snow-rise.md), ADR-0025, ADR-0026 |
| Quy ước mã, kiểu lưu hạn chót, tuần, phân loại cài đặt, Windows, NFR | #9 |
| Mã test case, khả năng kiểm thử | #10 |
| Cách đo hiệu năng, log thời gian (TEST-04) | #29 |
| Loại nhắc, giờ nhắc, giới hạn toast | #21, ADR-0028 |
| Cài đặt, lịch làm việc 1.0, đổi timezone, cập nhật trong app | #74, ADR-0030, ADR-0031 |
