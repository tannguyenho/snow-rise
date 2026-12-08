# Snow Rise — Mô tả dự án

> **Every morning, a fresh start.**
> Ứng dụng lập kế hoạch ngày và tuần giúp người bận rộn chậm lại, lên kế hoạch bình tĩnh và giữ cân bằng giữa công việc với cuộc sống.

Cập nhật: 05/12/2026 (#21) · Trạng thái: concept và prototype, chưa phát triển

---

## 1. Tổng quan

| Hạng mục | Nội dung |
|---|---|
| Tên sản phẩm | **Snow Rise** |
| Tagline | Every morning, a fresh start. |
| Màu brand | Cam |
| Biểu tượng | Sáu mũi tên hướng vào tâm, ghép thành hình bông tuyết |
| Thị trường | Hướng tới thị trường quốc tế. Bản 1.0 làm tiếng Việt trước; tiếng Anh thêm ở bản sau |
| Người dùng mục tiêu | Người có quá nhiều việc và khó cân bằng công việc với cuộc sống |
| Giá trị cốt lõi | Mỗi ngày dành thời gian chậm lại để bình tĩnh lập kế hoạch cho ngày và cho tuần |

## 2. Vấn đề và cơ hội

**Vấn đề**
- Danh sách việc lúc nào cũng dài hơn thời gian có trong ngày.
- Phần lớn app năng suất thúc người dùng làm *nhiều hơn*, nên công việc lấn dần sang buổi tối và cuối tuần.
- Việc chưa xong bị coi là thất bại, khiến người dùng thấy tội lỗi và căng thẳng.
- Thời gian cho cuộc sống (gia đình, sức khoẻ, nghỉ ngơi) không được lên kế hoạch như công việc, nên luôn bị hy sinh trước.

**Cơ hội và định vị**
- Sunsama đã chiếm hình ảnh "calm productivity". Sunsama có planning, shutdown, weekly planning và review, nên Snow Rise **không khác biệt nhờ luồng màn hình**.
- Bản 1.0 khác biệt ở bốn điểm:
  1. **Agent lập kế hoạch cùng người dùng, học theo thói quen**: người dùng trò chuyện với agent; agent ghi thẳng dữ liệu (xem lại và hoàn tác ở khối Đã thay đổi), ghi nhớ thói quen và tự chạy theo lịch chạy hợp với người dùng ([ADR-0023](../docs/adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md), [ADR-0025](../docs/adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md), [ADR-0026](../docs/adr/0026-lich-chay-va-ghi-nho-cua-agent.md)). Agent chạy trên Claude Code mà người dùng tự có, nên lập kế hoạch nhanh hơn, hợp từng người hơn, và app không phải trả chi phí mô hình (`docs/adr/0002-…`). Không có agent, app vẫn dùng đủ; agent chỉ giúp nhanh và cá nhân hơn.
  2. **App Windows native, dữ liệu nằm trên máy** (`docs/adr/0001-…`): chưa app "calm" nào vừa native Windows vừa local-first.
  3. **Mục tiêu đứng đầu ngày**: mục tiêu có thể kéo dài nhiều tuần, luôn nhìn thấy danh sách việc phục vụ nó; mỗi việc thuộc một channel, tức một mảng trong đời (công ty A, dự án cá nhân, gia đình…).
  4. **Không có cảm giác tội lỗi**: cuối ngày "tuyết phủ" lên những gì đã qua, việc chưa xong trôi sang hôm khác một cách nhẹ nhàng.
- **Hướng dài hạn (sau 1.0):** cuộc sống ngang hàng với công việc và được đo cân bằng; giới hạn sức chứa theo tinh thần "đủ là đủ"; Sun Arc.
- Ẩn dụ tuyết và mặt trời mọc tạo một thế giới hình ảnh riêng, dễ nhớ và chưa thấy app nào dùng.

## 3. Tên và thương hiệu

**Vì sao chọn Snow Rise**
- Dễ đọc, dễ nhớ, gần với "sunrise".
- Gợi một buổi sáng tuyết yên tĩnh, đúng với lúc lập kế hoạch đầu ngày.
- Chưa tìm thấy app hay thương hiệu nào trùng tên trên web và App Store. Kiểm tra pháp lý vẫn chưa làm.

**Cần tránh**
- Tên "Snow" đơn lẻ, vì trùng với app camera SNOW (hơn 200 triệu người dùng).
- Lưu ý đã có Snowpal, một app quản lý dự án.
- Các tên đã loại vì trùng: Margin, Evenday, Keel, Daywell, Harmony, Lento, Pausa, Calma, Mellow, Mora, Slowday, CalmPlan, Pause, Unwind, Snowday, Snowfall.

## 4. Concept: "Fresh snow, fresh start"

Mỗi ngày là một cánh đồng tuyết mới. Người dùng chỉ bước những bước vừa sức trong hôm đó. Cuối ngày, tuyết mới phủ lên con đường đã đi, nên ngày mai lại bắt đầu từ đầu, không mang theo cảm giác nợ nần.

Concept chạy qua các khoảnh khắc của ngày và tuần. **Bản 1.0 bỏ ba nhịp** ở mục 4.1, 4.3, 4.4 (ADR-0023, #18): tab Agent là khung trò chuyện tự do, agent giúp lập kế hoạch ngày, dời việc chưa xong, dọn Drift và tổng kết tuần khi người dùng nhờ hoặc khi tới lịch chạy. Các mục 4.1, 4.3, 4.4 dưới đây giữ làm ý tưởng cho bản sau; riêng Drift, Keep / Let go và mục tiêu vẫn có ở 1.0. Đầu ngày, cuối ngày, cuối tuần vẫn có lời nhắc: **Nhắc đầu ngày** gọi người dùng bắt đầu ngày; **Nhắc cuối ngày** và **Nhắc cuối tuần** mời tổng kết, bấm vào thì agent tổng kết cùng người dùng ([ADR-0028](../docs/adr/0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md), #21).

### 4.1 (Bỏ ở 1.0) Morning Rise — "Catch the snow" (đầu ngày)
- Agent cùng người dùng xem các mục tiêu đang theo đuổi.
- Đổ hết mọi việc trong đầu ra: agent ghi mỗi ý nghĩ thành một việc, như một bông tuyết rơi xuống.
- Người dùng chỉ "bắt" những việc vừa với hôm nay. Agent đề xuất kế hoạch ngày; người dùng duyệt, sửa hoặc bỏ.
- Việc không bắt sẽ trôi vào **Drift**, một danh sách chờ, không bị mất và không bị phạt. Drift chia thành sáu ngăn theo ý định (Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó) và có màn riêng "Lưu trữ".
- Màu: mỗi channel có một màu riêng chọn từ bảng 12 màu cố định; màu của việc là màu channel của nó. Channel không chia loại việc làm / đời sống (#15, `docs/adr/0016-…`).
- **Sau 1.0:** thanh sức chứa mặc định **6 giờ**, nhắc nhẹ khi vượt mức.

### 4.2 Hôm nay (trong ngày)
- Màn chính của ngày: mục tiêu đang theo đuổi, danh sách việc hôm nay (việc dở và việc tới hạn hiện ké ngay trong danh sách, không có khu riêng, `docs/adr/0015-…`), và một thanh bên có các tab Lịch, Mục tiêu, Lưu trữ (Drift), Tìm kiếm, Agent. Thanh bên của mỗi màn hiện bản gọn của các màn khác, không lặp lại màn đang mở.
- Mục tiêu chỉ hoàn thành khi người dùng tự bấm; mục tiêu đã hoàn thành chỉ còn hiện ở màn Hôm nay trong ngày nó được hoàn thành. Tab Mục tiêu xem theo tuần, mỗi mục tiêu là một card có việc và thời gian kế hoạch, thực tế.
- **Sau 1.0:**
  - **Sun Arc:** cả ngày vẽ thành đường đi của mặt trời từ 6:00 đến 22:00, các khối việc nằm trên cung, việc ngoài công việc phía hoàng hôn (cần thêm lại loại channel, [ADR-0016](../docs/adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md)), mặt trời di chuyển theo giờ thật.
  - **Sức chứa và quá tải:** thanh sức chứa (mặc định 6 giờ); khi tổng giờ làm vượt ngưỡng (prototype dùng 7 giờ), app hỏi một câu duy nhất: **"Việc nào có thể chờ?"** và người dùng có thể cho một việc trôi sang Drift.
  - **Thanh cân bằng** giữa work và life; cần thêm lại loại channel (`docs/adr/0016-…`).

### 4.3 (Bỏ ở 1.0) All Done — "Snow Path" (cuối ngày)
- Agent điểm lại những việc đã xong trong ngày.
- Việc chưa xong không bị gạch đỏ: với từng việc, agent hỏi dời sang lúc nào (ví dụ "Weekly report → Thứ Hai 9:00") hay cho trôi vào Drift.
- Tóm tắt ngày: số việc đã làm, thời gian kế hoạch và thời gian thực tế.
- Một nút khép lại ngày (bản ý tưởng trước gọi là **Let it snow**).
- **Sau 1.0:** bức tranh toàn cảnh với dấu chân đi qua những việc đã làm và các ngôi nhà ấm là phần đời sống; tách giờ làm và giờ sống.

### 4.4 (Bỏ ở 1.0) Weekly Settle — "Seven Hills" (cuối tuần)
- Tóm tắt tuần: giờ của từng ngày trong tuần, kế hoạch và thực tế. Ngày nghỉ hoàn toàn là **Snow Day**.
- Phần suy ngẫm: người dùng tự chấm mức cân bằng của tuần từ 1 đến 5, và trả lời "Điều gì cho bạn năng lượng?".
- Dọn Drift bằng hai nút **Keep** hoặc **Let go** cho việc ở các ngăn ngoài Nháp; agent đề xuất ngăn cho từng việc trong Nháp.
- Điểm lại các mục tiêu đang theo đuổi.
- Các việc đời sống của tuần sau được giữ chỗ trước tiên: gym, bữa tối gia đình, Snow Day.
- **Sau 1.0:** cả tuần vẽ thành 7 ngọn đồi, chiều cao đồi là độ đầy của ngày, ngày quá tải được tô đậm.

## 5. Nguyên tắc thiết kế

1. **Chậm có chủ đích:** chuyển động mềm, ít lựa chọn trên mỗi màn hình.
2. **Đủ là đủ, không cần nhiều hơn:** có giới hạn sức chứa, khuyến khích làm ít hơn.
3. **Đời sống ngang hàng công việc:** có channel riêng với màu riêng, được giữ chỗ trước, được đo cân bằng.
4. **Không phạt, không tội lỗi:** việc chưa xong không bị tô đỏ hay gạch đỏ, không có chuỗi ngày (streak) bị gãy. Màu đỏ chỉ dành cho lỗi, quá tải, quá hạn và thao tác xoá, theo `design/.rules/DESIGN-GUIDELINE.md`.
5. **Ít chữ:** mỗi màn hình chỉ một câu dẫn chính.

## 6. Tính năng riêng cho Windows

- Cửa sổ không có thanh tiêu đề của Windows, nút thu nhỏ, phóng to, đóng cùng tông với app. Sau 1.0: hiệu ứng Mica (Windows 11); màn lập kế hoạch đầu ngày mở toàn màn hình, kèm vòng tròn thở.
- **Widget nổi trên desktop:** hiển thị việc đang làm, Thực tế / Kế hoạch, cho dừng, chạy, xong và nghỉ (5–30 phút, chọn ở Cài đặt › Tập trung); không có nút chuyển việc (#17, #20).
- Icon ở khay hệ thống (tray), cộng một phím tắt mở cửa sổ Thêm việc nhanh (mặc định vào Drift) mà không cần mở app.

## 9. Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| (Bỏ ở 1.0) Nhịp | Khoảnh khắc có dẫn dắt để chậm lại, lập kế hoạch hoặc khép lại ngày, tuần. Bản 1.0 bỏ ba nhịp dưới đây (#18) |
| (Bỏ ở 1.0) Morning Rise | Khoảnh khắc lập kế hoạch đầu ngày |
| Drift | Danh sách chờ cho những việc không làm hôm nay |
| Hôm nay | Màn hình chính của ngày |
| Sun Arc | (Sau 1.0) Màn hình ngày hôm nay vẽ thành đường đi của mặt trời |
| (Bỏ ở 1.0) Snow Path | Màn tổng kết cuối ngày |
| (Bỏ ở 1.0) Let it snow | Thao tác khép lại một ngày |
| (Bỏ ở 1.0) Seven Hills / Weekly Settle | Màn tổng kết và lên kế hoạch tuần |
| Snow Day | Một ngày nghỉ trọn vẹn, không có việc làm |
