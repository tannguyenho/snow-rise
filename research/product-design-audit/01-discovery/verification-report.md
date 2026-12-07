# Báo cáo kiểm chứng: snow-rise (audit)
*Tạo lúc: 06/12/2026*

**Phạm vi:** 5 file tổng hợp Phase 3 trong `01-discovery/` (market-analysis, competitor-landscape, target-audience, industry-trends, confidence-dashboard), đối chiếu với 11 file thô trong `01-discovery/raw/`, `00-intake/brief.md` và `00-intake/brainstorm.md`. Phase 4–8 chưa chạy. Không tìm kiếm web thêm.

## Tóm tắt (số Critical / Warning / Info)

| Mức | Số lượng |
|---|---|
| Critical | 2 |
| Warning | 13 |
| Info | 6 |

Phép tính chính chép đúng từ file thô: SAM từ trên xuống (1,38 tỷ × 50% × 25% × 50% ≈ 86 triệu USD), SOM (1.500 × 3% × 6 USD × 12 ≈ 3,2 nghìn USD), LTV (6 / 6–10% = 60–100 USD), CAC (52 / 25–40% ≈ 130–210 USD), trần Việt Nam (225 người trả × 400.000đ ≈ 90 triệu đồng). Lỗi nặng nhất không nằm ở chép số mà ở chỗ **bỏ sót hai đối thủ bị file thô gắn cờ đỏ**. Hai đối thủ này làm yếu đúng hai khuyến nghị định vị quan trọng nhất của bản tổng hợp.

## Vấn đề nghiêm trọng

### C1. Bỏ sót Open Sunsama, trong khi bản tổng hợp kết luận "kho kế hoạch cho mọi agent" là hướng phòng thủ tốt

- **File:** `competitor-landscape.md` (Ma trận, Đánh giá rủi ro nền tảng, Cờ cảnh báo); `industry-trends.md` (mục "Điều này có ý nghĩa gì", ý 2).
- **Mục:** Ma trận đối thủ; Khuyến nghị chiến lược; Cờ đỏ.
- **Vấn đề:** `raw/competitor-gtm.md` gắn **cờ đỏ** cho Open Sunsama: mã nguồn mở, miễn phí, quảng bá là "works with any AI agent", đã lên hạng cho "best Sunsama alternatives" (dòng 85, 199). Bản tổng hợp không nhắc Open Sunsama ở bất kỳ đâu. Trong khi đó `competitor-landscape.md` viết "Snow Rise là kho việc + MCP cho agent: đây là phần V2 nên giữ", và `industry-trends.md` viết "Hướng kho kế hoạch cho mọi agent (phần V2) là phòng thủ tốt… agent đa năng ghi được lịch nhưng không có chỗ lưu việc". Hai kết luận này trái với dữ liệu thô: đã có một sản phẩm miễn phí đứng đúng ô "planner cho mọi agent".
- **Đề xuất sửa:** Thêm Open Sunsama vào ma trận (giá miễn phí, mã nguồn mở, agent: "any AI agent", đe doạ ít nhất Trung bình–Cao). Đưa nó vào Cờ đỏ của `competitor-landscape.md`. Viết lại ý 2 của `industry-trends.md` và dòng OpenAI/Anthropic trong bảng rủi ro nền tảng: "kho kế hoạch cho agent" không còn trống, nên hướng V2 chỉ có giá trị nếu đi cùng Windows native, tiếng Việt và calm, không đứng một mình. Hạ mức tin cậy của khuyến nghị V2.

### C2. Bỏ sót cờ đỏ Hyperfocus, và dùng phép so sánh Hyperfocus với CapyPlan làm bằng chứng chính cho khác biệt "mục tiêu đứng đầu ngày"

- **File:** `competitor-landscape.md` (GTM, Khác biệt hoá, Liên kết); `target-audience.md` (Kết luận thứ bậc nỗi đau, Liên kết); `confidence-dashboard.md` (dòng Hyperfocus).
- **Mục:** Khác biệt hoá thế nào; Thứ bậc nỗi đau; Độ tin cậy theo khẳng định.
- **Vấn đề:**
  1. `raw/demand-signals.md` gắn **cờ đỏ** "Đối thủ miễn phí cùng định vị: Hyperfocus (goals-first, local-first, AI, miễn phí, #2 PH)" và gọi nó là "đối thủ trực tiếp về định vị" (dòng 39, 226). Bản tổng hợp không đưa Hyperfocus vào ma trận đối thủ hay Cờ đỏ, mà chỉ dùng nó làm bằng chứng *ủng hộ* goals-first.
  2. Phép so sánh 312 upvote với 6 upvote bị nhiễu bởi nhiều biến khác nhau: Hyperfocus **miễn phí**, chạy macOS, là bản 2 và có câu chuyện rõ; CapyPlan chạy iOS. Chính file thô kết luận Product Hunt "phân cực: miễn phí… thì lên top; trả tiền… gần như vô hình" (dòng 52). Vì thế số upvote không tách được tác động của thông điệp goals-first khỏi tác động của giá. Mẫu chỉ có n = 1 mỗi bên.
  3. Kết luận "mục tiêu đứng đầu ngày là tín hiệu mạnh hơn 'không tội lỗi'" và "P1 yếu về hành vi mua" dựa một phần vào phép so sánh này, trong khi bảng tin cậy vẫn ghi mức Trung bình.
- **Đề xuất sửa:** Thêm Hyperfocus vào ma trận (macOS, miễn phí, goals-first, local-first, AI) và vào Cờ đỏ: "goals-first đã có đối thủ miễn phí". Bỏ hoặc viết lại câu so sánh 312/6 thành "chưa tách được tác động của giá". Hạ dòng Hyperfocus trong `confidence-dashboard.md` xuống **Thấp**. Kết luận P1 yếu nên dựa vào bằng chứng hành vi bỏ app (C1) thay vì Product Hunt.

## Cảnh báo

| # | File | Vấn đề | Đề xuất sửa |
|---|---|---|---|
| W1 | `competitor-landscape.md`, `market-analysis.md` | **Musli bị hạ từ cờ đỏ (B3) xuống cờ vàng**, đe doạ chỉ "Trung bình", mà không nêu lý do. Bản đồ định vị đặt Musli vào ô "Trên máy + Năng suất, kỷ luật" dù ma trận ghi điểm yếu của Musli là "Không rõ". Kết luận "ô calm + trên máy trống trên Windows" và câu "chưa có ai chiếm Windows với giọng calm" (market-analysis, Thời điểm) dựa vào cách xếp chưa có bằng chứng này | Đưa Musli về Cờ đỏ, hoặc ghi rõ lý do hạ. Ghi chú ở bản đồ rằng giọng điệu của Musli chưa kiểm. Kết luận khoảng trống nên dựa vào trục tiếng Việt, là trục có bằng chứng chắc |
| W2 | `competitor-landscape.md` | **Super Productivity bị cờ đỏ ở B2** (miễn phí, có trên Microsoft Store, có daily planner và timeboxing, +883 sao/30 ngày, trùng nhóm người dùng Claude Code). Bản tổng hợp chỉ xếp đe doạ Trung bình và không có trong Cờ cảnh báo | Thêm vào Cờ đỏ hoặc Cờ vàng kèm lý do hạ mức |
| W3 | `target-audience.md`, `market-analysis.md` | **Nhiều cờ đỏ khác ở file thô bị hạ mức hoặc mất.** (a) C1: "người dùng To Do quen miễn phí, cần đa thiết bị và list chung" là đỏ, bản tổng hợp ghi vàng. (b) D2: "Việt Nam một mình khó nuôi side project" và "gói tháng ở VN gần như không thu được" là đỏ, market-analysis gộp thành một cờ vàng. (c) D1: "kênh cộng đồng VN có thể bị chặn vì quảng bá" là đỏ, bản tổng hợp không có cờ. (d) C2: Lemon Squeezy là đỏ, bản tổng hợp ghi vàng | Đưa lại các cờ này với đúng mức, hoặc thêm một dòng giải thích vì sao hạ (ví dụ: Snow Rise chưa phụ thuộc Lemon Squeezy) |
| W4 | `market-analysis.md` (Tóm tắt pháp lý) | **Bỏ sót rủi ro Limited Use** (gửi dữ liệu Google Calendar cho Claude là vùng xám, A3 xếp mức Trung bình và có trong cờ của A3). **Nhãn hiệu** bị ghi "Chưa biết, tìm web không thấy xung đột", trong khi A3 xếp Trung bình vì chữ "SNOW" đông trong nhóm phần mềm. Google OAuth ghi Thấp, A3 ghi Thấp–trung bình | Thêm dòng Limited Use (Trung bình) vào bảng và Cờ vàng. Sửa dòng nhãn hiệu thành Trung bình, nêu lý do "SNOW" đông |
| W5 | `market-analysis.md`, `confidence-dashboard.md` | **Đọc sai quota Claude Pro.** A3 ước Pro chạy được khoảng 5–30 lượt mỗi khung 5 giờ, còn **nhu cầu** của Snow Rise là 3–6 lượt/ngày, nên "vừa trong Pro với người dùng nhẹ". Bản tổng hợp viết "Pro ước 3–6 lượt/ngày" và "Pro chạy được 3–6 lượt", tức biến con số nhu cầu thành sức chứa. Kết luận cuối không đổi, nhưng con số sẽ bị Phase 6 và Phase 7 dùng sai | Viết lại: "Nhu cầu 3–6 lượt/ngày; Pro ước 5–30 lượt mỗi khung 5 giờ nếu không dùng Claude vào việc khác [Estimate, thấp]; 1,5–3 lượt/ngày nếu quỹ credit quay lại" |
| W6 | `market-analysis.md`, `confidence-dashboard.md` | **SOM có độ tin cậy không khớp giữa các file:** market-analysis ghi Thấp, dashboard ghi Thấp–Trung bình. Lý do nâng mức là "2 cách tính độc lập hội tụ", nhưng hai cách đo hai phạm vi khác nhau (A1 là toàn cầu, D2 chỉ Việt Nam) và đều là chuỗi giả định dùng cùng họ benchmark chuyển đổi 3–5%. Khớp số là trùng hợp, không phải xác nhận độc lập | Thống nhất SOM ở mức **Thấp**. Ghi rõ hai cách tính có phạm vi khác nhau và cùng dựa vào giả định |
| W7 | `competitor-landscape.md`, `industry-trends.md` | **Vốn của Akiflow lệch giữa hai file:** ~2,3M (B1, Crunchbase) và ~1,9 triệu USD (A2, Dealroom). Motion ghi ~75M nhưng không nhắc A2 đã đánh dấu mâu thuẫn 75M/65M | Ghi khoảng "1,9–2,3M (nguồn lệch)" ở cả hai file. Ghi Motion "65–75M (mâu thuẫn)" |
| W8 | Cả 4 file nội dung | **Khẳng định định lượng thiếu nhãn.** Ma trận đối thủ (16M+, 50M+, ~24k sao, 197 sao, 248k người dùng, ARR ~50M, vốn) chỉ có dòng nguồn ở cuối bảng. Cột "Dẫn tới trả tiền?" trong bảng nỗi đau (HN 883 điểm, 231 vote) và bảng kênh (84k, ~11.500 follower, 410 app, hoa hồng 30–40%) cũng thiếu nhãn. market-analysis ghi "6 lần đổi lớn" và "~3–15 nghìn người" không có nhãn, trong khi A3 ghi "ít nhất 6 lần" là [Opinion] | Thêm cột hoặc chú thích nhãn cho ma trận và bảng. Gắn [Estimate] cho 3–15 nghìn, [Opinion] hoặc [Data, T1/T2] cho "ít nhất 6 lần" |
| W9 | `market-analysis.md`, `competitor-landscape.md`, `target-audience.md` | **Dữ liệu cũ hơn 18 tháng không đánh dấu ⚠.** Cờ đỏ "trần 1–3 triệu USD ARR" ở Tóm tắt điều hành dựa vào doanh thu Sunsama từ Latka 2023 và 10/2024. Ma trận ghi "ARR ước 1,5–3M" cũng không có ⚠. Ngoài ra còn tỉ lệ doanh nghiệp lớn 71,8% của Mordor (số năm 2024), Fitbit bỏ streak (2023), Kinopio (không rõ ngày, C2 đã đánh cờ) và thu nhập TCTK 2024 | Thêm ⚠ cho từng mục. Riêng trần doanh thu, ghi "dựa trên ước lượng T3 2023–2025" ngay trong cờ đỏ |
| W10 | `confidence-dashboard.md` | **Độ tin cậy cao hơn bằng chứng.** (a) Lemon Squeezy được ghi Cao, nhưng chỉ có nguồn T2/T3 nhắc lại cùng một thông báo, chưa đọc thông báo gốc, nên 4+ nguồn này không độc lập. (b) "Chính sách Anthropic đổi lớn 6 lần" được ghi Cao, nhưng A3 gắn nhãn [Opinion] và một số thay đổi chỉ thấy ở trang tổng hợp (A3, Khoảng trống 5). Cột tuổi dữ liệu ghi "01–06/2026", trong khi danh sách của A3 có cả mốc 07/10 | (a) Đọc thông báo gốc của Lemon Squeezy, nếu không đọc được thì hạ xuống Trung bình–Cao. (b) Ghi "ít nhất 6", mức Trung bình–Cao, tuổi dữ liệu "01–10/2026" |
| W11 | `target-audience.md`, `competitor-landscape.md` so với `00-intake/brainstorm.md` | **Mâu thuẫn giữa các phase chưa được sửa.** Brainstorm dùng câu "không đối thủ nào có giá theo vùng cho Đông Nam Á" làm bằng chứng cho V1. Phase 3 lại cho thấy TickTick bán ở VN 639.000đ/năm, khoảng 49% giá Mỹ, tức là đã có giá theo vùng. Bản tổng hợp không ghi lại điều chỉnh này | Thêm một dòng ở `competitor-landscape.md` (Khuyến nghị, hoặc dòng TickTick trong bảng điểm yếu) sửa khẳng định của brainstorm. Lợi thế "giá VN" so với TickTick không còn là khác biệt |
| W12 | `market-analysis.md`, `industry-trends.md` | **Khoảng trống quan trọng ở file thô bị bỏ.** market-analysis không có "CAC của kênh tự nhiên cho app desktop" (A1, Khoảng trống 7), dù toàn bộ chiến lược phân phối dựa vào kênh tự nhiên. Nghĩa vụ thuế của cá nhân nhận tiền từ nền tảng nước ngoài (A3 #11, D2) chỉ nằm trong bảng, không ở mục Khoảng trống. industry-trends bỏ khoảng trống "không có dữ liệu kiệt sức hay lập kế hoạch riêng của Việt Nam" (A2 #5) | Thêm ba mục này vào mục Khoảng trống dữ liệu của file tương ứng |
| W13 | `market-analysis.md`, `industry-trends.md` | **Trích số chọn lọc.** Hai file dùng con số Gallup toàn cầu "40% căng thẳng hằng ngày" làm lực đẩy, nhưng không nói rằng Đông Nam Á có mức căng thẳng hằng ngày **25%, thấp nhất các vùng** (A2, dòng 135). Thông tin này làm yếu lập luận "kiệt sức" cho thị trường đầu cầu | Thêm số Đông Nam Á cạnh số toàn cầu. Với Việt Nam, dựa chủ yếu vào ICC 2026 và nói rõ mẫu nhỏ (211) |

## Thông tin

- **I1.** `market-analysis.md` và `confidence-dashboard.md`: câu "ba báo cáo khớp nhau" cho TAM hẹp tính cả hai nguồn T3 (Verified Market Research, Global Growth Insights) mà chỉ đọc được bản tóm tắt. Các hãng báo cáo bán lẻ thường dùng chung dữ liệu, nên ba nguồn này chưa chắc độc lập. Nên ghi chú điều này. Mức Trung bình vẫn chấp nhận được.
- **I2.** `target-audience.md` (Liên kết chiến lược) viết khoảng giá đề xuất "ngang TickTick ở VN". Thực tế giá đề xuất rẻ hơn khoảng 30–40%: 399.000đ so với 639.000đ/năm, 49.000đ so với 69.000đ/tháng. Nên sửa chữ.
- **I3.** `market-analysis.md`: bảng SOM ghi "~3 nghìn USD ARR", còn Cờ đỏ ghi "~3–4 nghìn". Nên thống nhất một cách ghi.
- **I4.** `00-intake/brief.md` (ngoài phạm vi chính): mục Đã có ghi "FR của 10/12 nhóm", nhưng Cờ vàng ghi "12 nhóm tính năng có FR và test case". Nên sửa cho khớp.
- **I5.** `industry-trends.md`: con số "~44% lượt huỷ do giá" bị A2 đánh dấu "chưa kiểm trực tiếp" (chỉ lấy từ bài tóm tắt). Nên ghi chú điều này ở bản tổng hợp.
- **I6.** Hai cờ vàng ở file thô chưa có trong bản tổng hợp. (a) Crack phần mềm desktop ở VN còn 30–40%, và app local-first dễ bị bẻ khoá (C2, D2). (b) Gói trọn đời có thể ăn mất khách trung thành và buộc một người bảo trì vô hạn (C2). Cả hai liên quan trực tiếp tới mô hình V7, nên đưa vào Cờ vàng của `market-analysis.md` hoặc `target-audience.md`.

## Checklist kiểm chứng

- [ ] 1. Mọi khẳng định định lượng có nhãn [Data]/[Estimate]/[Assumption]/[Opinion]: không đạt (W8).
- [ ] 2. Không có mâu thuẫn nội bộ giữa các file (chỉ số, khẳng định, mức tin cậy): không đạt (W6, W7, I3).
- [ ] 3. Mức tin cậy nhất quán với tier và số nguồn: không đạt (C2, W6, W10).
- [ ] 4. Mọi file có mục Khoảng trống dữ liệu và chứa đủ khoảng trống quan trọng từ file thô: mục có ở cả 5 file, nhưng thiếu khoảng trống quan trọng (W12).
- [ ] 5. Mọi file có Cờ đỏ/Cờ vàng, không bỏ sót rủi ro rõ: mục có ở cả 5 file, nhưng bỏ sót hoặc hạ mức cờ đỏ (C1, C2, W1–W4, I6).
- [ ] 6. Dữ liệu cũ hơn 18 tháng (trước 06/2025) được đánh dấu: không đạt (W9).
- [ ] 7. Không dùng trùng nguồn làm "xác nhận độc lập": không đạt (W6, W10a, I1).
- [ ] 8. Số và kết luận ở bản tổng hợp khớp với file thô: các phép tính chính đúng, nhưng có một chỗ đọc sai (W5) và hai kết luận trái dữ liệu thô (C1, C2).
- [ ] 9. Nhất quán với brief và brainstorm: phần lớn nhất quán (hướng V0 + V1 + V7, agent không phải lý do mua chính, căng thẳng giữa tiếng Việt trước và cửa sổ To Do đã được nêu), nhưng chưa sửa khẳng định sai của brainstorm về giá theo vùng (W11).
- [x] 10. Đủ dữ liệu cho Phase 4 (Strategy): đạt có điều kiện. Đã có định vị, đối thủ, persona, khoảng giá, kênh và rủi ro nền tảng. Cần sửa C1, C2 trước khi chốt định vị. Nên chạy Phase 3.7 (ghi lại 5+ cuộc trò chuyện của founder) trước Phase 4, vì ẩn số then chốt số 1 nằm ở đó.
- [ ] 11. Kiểm tra giữa các phase với đầu ra Phase 4–8 (chiến lược, thương hiệu, MVP, tài chính, thí nghiệm dùng đúng số và cờ của Phase 3): **Chưa áp dụng**, vì Phase 4–8 chưa chạy.

---

## Kết quả sửa (06/12/2026)

Founder chọn sửa cả Critical lẫn Warning. Claude đã tự kiểm C1, C2 trong file thô trước khi sửa.

- **C1 (đã sửa):** thêm Open Sunsama vào ma trận, bản đồ, Cờ đỏ của `competitor-landscape.md`; viết lại dòng rủi ro nền tảng OpenAI/Anthropic và ý 2 của `industry-trends.md` (V2 giảm rủi ro nhưng không tạo khác biệt, độ tin cậy Thấp); thêm dòng vào `confidence-dashboard.md`.
- **C2 (đã sửa):** thêm Hyperfocus vào ma trận, bản đồ, Cờ đỏ; bỏ phép so sánh 312/6 làm bằng chứng, ghi "chưa tách được tác động của giá"; dòng dashboard hạ xuống Thấp; kết luận P1 ở `target-audience.md` dựa vào bằng chứng hành vi bỏ app.
- **W1–W13 (đã sửa):** Musli về Cờ đỏ, ghi chú giọng điệu chưa kiểm, khoảng trống dựa vào trục tiếng Việt; Super Productivity vào Cờ đỏ; khôi phục các cờ đỏ thô (To Do quen miễn phí, VN khó nuôi side project, gói tháng VN, kênh cộng đồng bị chặn; Lemon Squeezy giữ vàng kèm lý do); thêm Limited Use, nhãn hiệu Trung bình; sửa quota Pro (nhu cầu 3–6 lượt/ngày, sức chứa ước 5–30 lượt/khung 5 giờ); SOM thống nhất Thấp; vốn Akiflow 1,9–2,3M, Motion 65–75M; thêm chú thích nhãn cho ma trận, bảng nỗi đau, bảng kênh, bảng GTM; thêm ⚠ cho dữ liệu cũ; sửa khẳng định "không ai có giá theo vùng" (TickTick VN ~49% giá Mỹ); thêm ba khoảng trống (CAC kênh tự nhiên, thuế, dữ liệu kiệt sức VN); thêm số Gallup Đông Nam Á 25%.
- **W10:** đã đọc thông báo gốc của Lemon Squeezy (blog và docs chính thức), nên giữ mức Cao với nguồn T1. "Ít nhất 6 lần đổi" hạ xuống Trung bình–Cao, tuổi dữ liệu 01–10/2026.
- **Info:** sửa câu "ngang TickTick" thành rẻ hơn ~38%; SOM ghi thống nhất "~3–4 nghìn USD"; brief ghi "12 nhóm Bắt buộc, 10 nhóm đã có FR"; thêm cờ vàng crack phần mềm.
