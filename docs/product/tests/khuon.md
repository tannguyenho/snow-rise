# Khuôn test case

Cập nhật: 14/12/2026 · Trạng thái: bản nháp, chờ duyệt (#10), sửa theo #15, #16 (#51), #18 (#62), #20 (#68), #21 (#72), #22 (#76), #74 (#79), #23 (#83); sửa câu chữ theo #25 (#99); tên hiển thị theo #100 (#103)

File này quy định cách viết test case cho Snow Rise 1.0. Mọi file trong `tests/` theo khuôn này. Thuật ngữ theo [`context/GLOSSARY.md`](../../../context/GLOSSARY.md), mã yêu cầu theo [SRS mục 1.2](../SRS.md#12-quy-ước-mã).

Ô ghi "chờ #xx" do ticket đó điền.

---

## 1. File

| File | Chứa gì | Ai viết |
|---|---|---|
| `tests/<nhóm>.md` | Test case của một nhóm tính năng, cùng tên với `features/<nhóm>.md` | Ticket viết tài liệu của nhóm, sau khi grilling nhóm đó xong (#12–#23) |
| `tests/xuyen-nhom.md` | Kịch bản đi qua nhiều nhóm: trọn ngày, trọn tuần, mở lần đầu, mở lại sau nhiều ngày, qua nửa đêm, đổi timezone, an toàn dữ liệu | #10 |
| `tests/chung.md` | Test case `TC-SRS-xx` cho yêu cầu chung của SRS chưa được phủ ở `xuyen-nhom.md`: PERF, A11Y, WIN, SAFE, PRIV, TEST | #29 |

Một file test chia thành nhiều **kịch bản**. Kịch bản là một heading `###` gom các test case quanh một flow, không mang mã. Mỗi kịch bản có một test case cho đường chính, và thêm test case cho từng nhánh biên hay nhánh lỗi.

Cuối mỗi file có **bảng truy vết** (mục 8).

## 2. Mã

- Test case của nhóm: `TC-<NHÓM>-xx`, mã nhóm theo SRS, ví dụ `TC-VIEC-01`.
- Test case xuyên nhóm: `TC-XN-xx`.
- Test case cho yêu cầu chung của SRS: `TC-SRS-xx`.
- Số có hai chữ số, đánh tăng dần theo thứ tự xuất hiện trong file. Quá 99 thì dùng ba chữ số từ `100`, không đánh lại các mã cũ.
- Mã đã ghi thì không đánh lại. Bỏ một test case thì giữ heading, thêm "(bỏ)" và một dòng lý do.

## 3. Các trường

Mỗi test case gồm heading, bảng trường và bảng bước.

| Trường | Ghi gì | Bắt buộc |
|---|---|---|
| Heading | `#### TC-VIEC-01 · <tên ngắn, nói điều được kiểm>` | Có |
| Truy về | Mã FR hoặc mã yêu cầu chung của SRS (CLD, WIN, PERF…) mà test case kiểm. FR của nhóm chưa viết thì ghi "FR: chờ #xx" | Có |
| Dạng | **Chính** (đường đi bình thường), **Biên** (giá trị hay thời điểm ở rìa quy tắc), **Lỗi** (thao tác sai, môi trường hỏng) | Có |
| Ưu tiên | **P1** hoặc **P2** (mục 4) | Có |
| Cách chạy | **Unit**, **Tích hợp**, **Giao diện** hoặc **Thủ công** (mục 5) | Có |
| Tiền điều kiện | Bộ dữ liệu mẫu, đồng hồ, cài đặt khác mặc định, trạng thái app (đang mở, ở khay, đã thoát). Chỉ ghi những gì khác mặc định ở mục 6 | Có |
| Dữ liệu | Giá trị cụ thể nhập vào hoặc cần có sẵn: tiêu đề việc, ngày, giờ, hạn chót | Khi có |
| Các bước | Bảng `# · Bước · Kết quả mong đợi` (mục 7) | Có |
| Ghi chú | Lý do của một kết quả không hiển nhiên, nguồn quyết định (#7, ADR…) | Khi cần |

## 4. Ưu tiên

| Mức | Nghĩa | Chạy khi |
|---|---|---|
| **P1** | Smoke: đường chính của tính năng bắt buộc. Hỏng thì bản cài không dùng được hằng ngày | Mỗi bản cài thử |
| **P2** | Mọi test case còn lại | Trước khi phát hành 1.0 và trước mỗi bản cập nhật |

Mức Bắt buộc hay Nên có không ghi lại ở test case, mà suy ra từ FR nó truy về. Tiêu chí xong của PRD ("mọi tính năng Bắt buộc qua test case") nghĩa là mọi test case truy về FR Bắt buộc, cả P1 lẫn P2, đều qua. Một tính năng Nên có bị cắt khi lập milestone code thì test case của nó ghi thêm "(tạm hoãn)" ở heading.

## 5. Cách chạy

| Cách chạy | Dùng cho | Ví dụ |
|---|---|---|
| **Unit** | Logic nghiệp vụ Rust thuần (CLD-06), đồng hồ giả | Ngày làm việc, số ngày bị hoãn, trôi vào Drift, sinh instance, tuần ISO |
| **Tích hợp** | Tầng repository với SQLite thật, migration, xuất/nhập | Idempotent khi chạy lại (CLD-09), purge thùng rác, nhập file schema mới hơn |
| **Giao diện** | Tự động hoá trên cửa sổ app thật, đồng hồ giả, agent giả | Trọn một ngày, danh sách hôm nay, khối Đã thay đổi, Hoàn tác |
| **Thủ công** | Phần cần Windows thật hoặc mắt người | Toast, khay, phím tắt toàn cục, tự khởi động, installer, đo hiệu năng, trình đọc màn hình |

Quy tắc chọn:

- Quy tắc ngày giờ và dữ liệu tự sinh luôn có ít nhất một test case Unit hoặc Tích hợp, kể cả khi đã có test case Giao diện.
- Một test case Thủ công chỉ dùng khi không tự động hoá được, và ghi lý do ở Ghi chú.
- Công cụ tự động hoá (thư viện test Rust, driver giao diện) chọn khi lập milestone code, ghi ở `apps/docs/`. Tài liệu này không gọi tên công cụ.

## 6. Mặc định

Test case không ghi gì thì hiểu theo bảng này.

| Mục | Mặc định |
|---|---|
| Máy | Windows 11 x64, bản đã cài bằng installer (UPD-01) với test Thủ công; bản build test với test Giao diện |
| Timezone | `Asia/Ho_Chi_Minh` (UTC+7, không có giờ mùa hè) |
| Ngày làm việc | Ngày lịch 00:00–24:00 ([ADR-0017](../../adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)) |
| Giờ làm | 09:00–18:00, áp cho mọi ngày (bản 1.0 chỉ có một giờ làm, #74) |
| Lịch làm việc | Thứ Hai–Thứ Sáu |
| Tuần tham chiếu | T2 07/12/2026 – CN 13/12/2026 (ISO 2026-W50) |
| Giao diện | Sáng, thu phóng 100% |
| Cài đặt › Chung (trừ Giao diện), Tập trung | Theo mặc định của [`cai-dat.md`](../features/cai-dat.md) FR-CD-06, 16: màn mở app là Hôm nay; không ẩn việc đã xong; bấm ▶ thì vào màn Tập trung; thời lượng nghỉ 5 phút; hiện việc đang bấm giờ khi rời Snow Rise và tiếng chuông bật |
| Claude Code | Chưa kết nối: lần dò chưa đạt, tab Agent hiện khối hướng dẫn kết nối |
| Google Calendar | Chưa kết nối |
| Nhắc | Theo mặc định của Cài đặt › Thông báo ([`thong-bao.md`](../features/thong-bao.md) FR-TB-32 đến 36): mọi loại bật; Nhắc đầu ngày 07:00 và, với giờ làm 09:00–18:00, Nhắc cuối ngày 17:45 ở Thứ Hai–Thứ Sáu; Nhắc cuối tuần Chủ Nhật 20:00; Việc tới giờ và Sự kiện Google trước 15 phút. Cửa sổ app có focus thì lời nhắc là toast trong app |

**Cách ghi ngày giờ:** thứ viết tắt + ngày `vi-VN` + giờ 24h, ví dụ "T3 08/12/2026 09:00". Giờ không ghi timezone thì hiểu theo timezone hiện tại của hồ sơ. Khi test đổi timezone, ghi rõ cả hai, ví dụ "17:00 Hà Nội (19:00 Tokyo)".

**Đồng hồ:** "Đồng hồ: T3 08/12/2026 07:30" ở Tiền điều kiện nghĩa là đặt đồng hồ giả của bản build test (TEST-02). Bước "Đồng hồ tới T4 09/12/2026 00:00" nghĩa là cho đồng hồ chạy tới thời điểm đó, app vẫn mở. Test Thủ công không có đồng hồ giả thì đổi giờ của Windows và ghi điều đó ở Tiền điều kiện.

## 7. Viết bước và kết quả mong đợi

- Mỗi bước là một thao tác của người dùng hoặc một lần đồng hồ chạy tới. Mỗi bước có kết quả mong đợi riêng, kiểm được bằng mắt hoặc bằng dữ liệu.
- Kết quả mong đợi nói trạng thái sau thao tác: việc nằm ở đâu, ở trạng thái nào, ngày dự định là ngày nào, nhật ký ghi gì, bản ghi nào được tạo hay không được tạo. Không viết "hoạt động đúng" hay "hiện hợp lý".
- Ghi cả điều **không** được xảy ra khi đó là điểm mấu chốt, ví dụ "không có thông báo", "tool trả lỗi, dữ liệu không đổi", "không sinh instance thứ hai".
- Gọi thành phần giao diện theo vai trò và tên màn trong PRD (danh sách hôm nay, tab Agent, popup việc), không trích câu chữ trên nút, trừ câu đã chốt ở `design/.rules/UX-WRITING.md` (#25); câu chữ còn lại viết vào file ngôn ngữ lúc code.
- Dùng thuật ngữ của glossary: Việc, Drift (trên giao diện là "Lưu trữ"), việc dở, danh sách hôm nay, trôi vào Drift, instance, lần bỏ lỡ, ngày gốc, timebox.

## 8. Truy vết và độ phủ

- Mỗi FR có ít nhất một test case. FR Bắt buộc có ít nhất một test case Dạng Chính.
- Mỗi dòng checklist nghiệm thu (NT) được phủ qua các FR truy về nó.
- Test case không truy về FR hay yêu cầu chung nào là test case thừa: hoặc thiếu FR, hoặc bỏ test case.
- Cuối mỗi file có bảng:

```markdown
| FR / yêu cầu | Test case |
|---|---|
| FR-VIEC-01 | TC-VIEC-01, TC-VIEC-02 |
```

- Test case xuyên nhóm truy về nhiều nhóm. Khi một ticket nhóm viết xong FR, ticket đó thay các dòng "FR: chờ #xx" ở `xuyen-nhom.md` bằng mã FR thật.

## 9. Kết quả chạy

File test là đặc tả, không ghi kết quả chạy.

- Mỗi lần chạy trước phát hành mở một issue "Chạy test <phiên bản>", liệt kê các test case Thủ công dạng checklist. Test tự động báo kết quả qua công cụ của chúng.
- Test case không qua thì mở issue bug, tiêu đề bắt đầu bằng mã test case, ví dụ "TC-XN-08: việc dở trôi vào Drift hai lần".

## 10. Agent trong test

Theo [ADR-0002](../../adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md), test chỉ kiểm phần của app, không kiểm câu chữ của mô hình. Agent ghi thẳng, không có thẻ duyệt ([ADR-0025](../../adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), #18).

| Agent | Dùng cho | Cách hoạt động |
|---|---|---|
| **Giả** (mặc định) | Unit, Tích hợp, Giao diện | Lệnh thay cho `claude` (TEST-03) trả luồng stream-json dựng sẵn theo kịch bản: chữ, lần gọi tool, câu hỏi kèm lựa chọn, context, quota, skills, ID phiên, lỗi; chờ được n giây để lượt còn đang chạy. Nó ghi lại tham số dòng lệnh, thư mục làm việc và harness của mỗi lần được gọi. Cách ghi kịch bản: [`agent.md`](agent.md) |
| **Thật** | Một số test Thủ công, ghi rõ ở Tiền điều kiện | Claude Code đã cài và đăng nhập trên máy test |

Kết quả mong đợi khi có agent chỉ kiểm:

- tool nào được gọi, với dữ liệu nào; tool có từ chối đúng giới hạn cứng không;
- dữ liệu sau lượt;
- khối Đã thay đổi hiện đúng các dòng;
- nhật ký hoạt động ghi tác nhân là agent;
- Hoàn tác ở khối đưa mọi thứ về như trước;
- tham số app truyền cho `claude` ([ADR-0024](../../adr/0024-moi-truong-agent-chi-mcp-snow-rise.md)).

## 11. Bộ dữ liệu mẫu

Bộ dữ liệu mẫu là một file xuất JSON (CLD-13), nạp bằng chính tính năng nhập thay thế toàn bộ, vào app chưa có hồ sơ, nên không sinh bản sao lưu trước khi nhập ([`du-lieu.md`](../features/du-lieu.md) FR-DL-25, 27). File thật tạo khi lập milestone code; mục này chỉ chốt tên và nội dung khái quát.

| Tên | Nội dung | Dùng cho |
|---|---|---|
| **MAU-TRONG** | Hồ sơ vừa xong onboarding: hai channel "Công việc" (cam) và "Cá nhân" (xám) theo FR-OB-23, chưa có việc | Test bắt đầu từ trạng thái sạch |
| **MAU-TUAN** | Một tuần dùng bình thường trong tuần tham chiếu: 3–4 channel, mỗi channel một màu khác nhau trong bảng 12 màu; 2 mục tiêu (một Đang thực hiện, một Hoàn thành); việc ở đủ bốn trạng thái; việc dở; việc có hạn chót; một series hằng ngày và một series hằng tuần; timebox; bản ghi thời gian; việc trong thùng rác | Phần lớn test case |
| **MAU-5NAM** | Khoảng 20.000 việc trải trên 5 năm, kèm series, bản ghi thời gian và nhật ký tương ứng; trong đó 1.000 việc ở Drift, rải đủ sáu ngăn | PERF-06, PERF-08 |

Test case cần dữ liệu khác thì ghi "MAU-TUAN, thêm: …" ở Tiền điều kiện. Một bộ dữ liệu mới được dùng ở từ ba test case trở lên thì thêm vào bảng này.

## 12. Mẫu để chép

```markdown
### <Tên kịch bản>

<Một câu: kịch bản kiểm điều gì.>

#### TC-<NHÓM>-xx · <tên ngắn>

| | |
|---|---|
| Truy về | FR-<NHÓM>-xx |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TUAN. Đồng hồ: T3 08/12/2026 09:00 |
| Dữ liệu | |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | | |
```

## 13. Ví dụ

Ví dụ dưới đây minh hoạ khuôn, dựa trên quy tắc đã chốt ở #7. Mã test case trong ví dụ là giả định; test case thật ở `tests/viec.md`.

### Xong một việc chưa thuộc hôm nay

Kiểm quy tắc: xong một việc thì ngày dự định của nó thành ngày làm việc lúc bấm xong.

#### TC-VIEC-xx · Xong một việc trong Drift thì việc về hôm nay

| | |
|---|---|
| Truy về | FR-VIEC-18 |
| Dạng | Chính |
| Ưu tiên | P1 |
| Cách chạy | Giao diện |
| Tiền điều kiện | MAU-TRONG. Đồng hồ: T3 08/12/2026 10:00 |
| Dữ liệu | Việc "Gọi thợ sửa máy lạnh" trong Drift |

| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở tab Lưu trữ ở thanh bên, đánh dấu xong việc "Gọi thợ sửa máy lạnh" | Việc ở trạng thái Hoàn thành, ngày dự định 08/12/2026; việc không còn trong Drift |
| 2 | Mở popup của việc, xem nhật ký hoạt động | Có dòng ghi việc được hoàn thành, tác nhân là người dùng |
| 3 | Bỏ hoàn thành việc đó | Việc về Đã xếp ở ngày 08/12/2026, không quay lại Drift |

Ghi chú: bước 3 theo định nghĩa **Hoàn thành** trong glossary (#7).
