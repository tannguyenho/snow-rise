# Phân tích địa lý & thâm nhập thị trường
**Phase:** 3 · Market Research (Wave 4, D2)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–thấp. Số liệu nền tảng (Windows share, chi tiêu app, thuế hộ kinh doanh, Microsoft Store, Polar) có nguồn tier 1–2 mới. Quy mô thu tiền thực tế ở VN, việc Paddle có duyệt người bán cá nhân VN hay không, và số người dùng Microsoft To Do đều là khoảng trống dữ liệu. Các con số doanh thu đề xuất là ước tính.

> Không phải tư vấn pháp lý hay thuế. Mọi điểm về thuế và đăng ký kinh doanh cần kiểm lại với cơ quan thuế hoặc kế toán trước khi thu tiền.

---

## Thị trường mục tiêu: Việt Nam

### Quy mô và điều kiện chung

- **Kinh tế số:** e-Conomy SEA 2025 (Google, Temasek, Bain; công bố 12/11/2025) ước GMV kinh tế số VN 2025 là 39 tỷ USD, tăng từ 34 tỷ USD năm 2024, đứng thứ 2 Đông Nam Á sau Indonesia. Thanh toán số khoảng 178 tỷ USD, 30 triệu ví điện tử đang hoạt động. Báo cáo ghi 81% người dùng VN tương tác với AI hằng ngày. [Data, tier 2 qua báo VN dẫn lại báo cáo]
- **Chi tiêu app trên mobile:** Adjust (bản Spotlight Vietnam 2026, dẫn qua VnEconomy 13/07/2026): VN có 2,88 tỷ lượt tải app năm 2025, đứng thứ 11 thế giới. Doanh thu in-app của game 259 triệu USD, video streaming 23,2 triệu USD, short-drama 11,5 triệu USD. [Data, tier 2]. **Không tìm được** con số doanh thu in-app của nhóm năng suất (productivity) ở VN → KHOẢNG TRỐNG DỮ LIỆU.
- **Chi cho AI:** Sensor Tower (VnExpress 03/09/2026): H1/2026 người VN chi 7,15 triệu USD cho ChatGPT, 1,71 triệu USD cho Claude (đứng thứ 2 về doanh thu, tăng từ hạng 9 ở H1/2025), Claude có khoảng 470 nghìn MAU mobile. Riêng Q2/2026, tổng chi app AI 8,54 triệu USD, gần gấp đôi cả năm 2024 (4,99 triệu USD). [Data, tier 2]
- **Đông Nam Á:** Sensor Tower State of Mobile SEA 2026 (05/2026): doanh thu in-app toàn khu vực 2025 là 5,3 tỷ USD (+16,3%), 18,1 tỷ lượt tải. Sensor Tower nói 2025 là năm doanh thu app không phải game vượt game ở khu vực, nhưng bài công khai không chia theo nước. [Data, tier 1–2]
- **Thu nhập:** IMF dự báo GDP bình quân đầu người danh nghĩa 2025: VN khoảng 4.745 USD; 2026 khoảng 5.259 USD, vượt Indonesia (5.153 USD). [Data, tier 2 qua báo dẫn IMF]

### Mật độ khách hàng

- Persona chính (wave trước): knowledge worker đô thị 25–40 tuổi, có việc chính và mảng phụ; lõi ước 250–400 nghìn người [Estimate, thấp]. Nhóm này tập trung ở TP.HCM và Hà Nội [Assumption: hai thành phố chiếm phần lớn lao động chuyên môn bậc cao; chưa tìm được số chia theo tỉnh sau sáp nhập].
- Windows chiếm 87,3% desktop VN (wave trước), nên rào cản "chỉ có Windows" thấp ở VN. Nhưng 63,5% lưu lượng web từ mobile và việc thường giao qua Zalo: người dùng sẽ hỏi "có app điện thoại không".
- Nhóm có xác suất trả tiền cao nhất là người đã trả tiền cho công cụ số, ví dụ người đang trả Claude (cũng là điều kiện để dùng agent AI tuỳ chọn của Snow Rise). 470 nghìn MAU Claude mobile là trần trên rất lỏng; phần giao với persona chưa đo được. [Estimate]

### Cường độ cạnh tranh

- **Đối thủ quốc tế** đã có mặt: TickTick có tiếng Việt (639.000đ/năm), Todoist free, Notion, Google Calendar (wave trước). Todoist có nút nhập dữ liệu từ To Do (PCWorld, 11/2026) [Data, tier 2].
- **App do người Việt làm trong mảng năng suất cá nhân** (vòng 2):
  - **Habitify** (Unstatic, Hà Nội): app theo dõi thói quen, đi thẳng ra thị trường quốc tế, khoảng 1 triệu lượt tải và 21.000 USD/tháng vào khoảng 2020 với đội 20 người (blog của chính Habitify, tier 3, >18 tháng ⚑). Ước tính bên thứ ba gần đây thấp hơn nhiều (tier 3, không kiểm chứng được). Bài học [Opinion]: app năng suất do người Việt làm có thể sống được, nhưng doanh thu đến từ thị trường trả tiền quốc tế (iOS, Mac), không từ VN.
  - **Money Lover** (Finsify, Hà Nội): quản lý tài chính cá nhân, chọn quốc tế trước. Ở VN chỉ thu một lần cho tính năng cao cấp, không thu theo tháng; ở Mỹ mới đặt subscription tháng (Vietcetera 01/11/2018, tier 2, >18 tháng ⚑). Bài học [Opinion]: chính người làm app Việt thành công đã kết luận người dùng VN hợp mua một lần hơn trả tháng. Khớp với gói trọn đời 999.000đ của Snow Rise.
  - **Lịch vạn niên / Lịch Việt / Calenvi** và các app lịch âm: chiếm chỗ "app lịch" trên điện thoại người Việt, miễn phí kèm quảng cáo hoặc in-app (App Store, tier 2). Không cạnh tranh trực tiếp về lập kế hoạch nhưng là thói quen sẵn có.
  - **Mảng B2B**: Base.vn, 1Office, MISA, Lark, ClickUp chiếm SEO tiếng Việt cho "quản lý công việc" (wave trước). Đây là thị trường doanh nghiệp, không phải cá nhân.
  - **Không tìm được** startup Việt nào làm to-do / planner cá nhân cho desktop Windows có quy mô đáng kể, cũng không tìm được ca thất bại được ghi lại công khai → KHOẢNG TRỐNG DỮ LIỆU. [Opinion] Khoảng trống này vừa là cơ hội (không có đối thủ nội địa cùng hướng) vừa là tín hiệu (có thể vì thị trường trả tiền quá nhỏ).
- Đánh giá: cạnh tranh **trung bình**. Không có đối thủ Việt cùng hướng, nhưng TickTick và Todoist free đã đủ tốt cho phần lớn người dùng, và Notion chiếm nhóm thích tự dựng hệ thống. [Opinion]

### Pháp lý, thanh toán và thuế riêng của VN

- **Thuế hộ / cá nhân kinh doanh từ 2026:** bỏ thuế khoán; ngưỡng doanh thu không chịu thuế GTGT và TNCN nâng từ 100 triệu lên **500 triệu đồng/năm**. Doanh thu 500 triệu–3 tỷ được chọn tính thuế theo doanh thu hoặc theo thu nhập. (Thư Viện Pháp Luật, VCCI, Công văn 2353 và 2354/CT-CS 2026, Nghị định 68/2026/NĐ-CP; tier 1–2.) Với side project, doanh thu dưới 500 triệu/năm (≈ 19.000 USD) [Assumption: tỷ giá ~26.000đ/USD] thì không phải nộp GTGT/TNCN, nhưng vẫn phải khai doanh thu [Data: các bài hướng dẫn nhấn mạnh rủi ro không khai]. Chưa kiểm được thuế suất cụ thể cho "bán phần mềm" khi vượt ngưỡng, và phần mềm có thuộc diện không chịu GTGT hay không → KHOẢNG TRỐNG, cần kế toán xác nhận.
- **Cá nhân có cần đăng ký hộ kinh doanh không** khi nhận tiền từ nền tảng nước ngoài (Microsoft Store, Polar): chưa tìm được hướng dẫn chính thức cho đúng tình huống này → KHOẢNG TRỐNG.
- **Luật BVDLCN 91/2025/QH15** (hiệu lực 01/01/2026): nhẹ khi local-first, nặng khi có cloud (wave trước). Lợi thế local-first là thật ở VN.
- **VAT dịch vụ số nước ngoài 10%** từ 07/2026 (wave trước): nếu thu qua Merchant of Record nước ngoài (Paddle, Polar), bên MoR thu VAT này của người mua VN, làm giá thực tế khác giá niêm yết hoặc ăn vào biên.

---

## So sánh thị trường kế tiếp

Windows share: StatCounter desktop, tháng 11/2026 (Indonesia, Philippines, Thái Lan, Anh đọc trực tiếp ngày 06/12/2026; VN và Mỹ từ wave trước). Tiếng Anh: EF EPI 2025. GDP đầu người: IMF 2025.

| Thị trường | Windows share (desktop) | Sức chi | Ngôn ngữ | Cạnh tranh | Phù hợp với Snow Rise |
|---|---|---|---|---|---|
| **Việt Nam** | 87,3% | Thấp: GDP/người ~4.745 USD; quen dùng miễn phí, chuộng mua một lần | Tiếng Việt là lợi thế duy nhất không đối thủ lớn nào làm kỹ; EF EPI 500 (trung bình, hạng 64) | Trung bình: TickTick có tiếng Việt, Todoist/Notion free | **Cao để học và kiểm chứng sản phẩm, thấp về doanh thu** |
| **Indonesia** | 87,8% (OS X 5,8%) | Thấp: GDP/người ~5.060 USD | Bahasa bắt buộc; EF EPI 471 (thấp, hạng 80) | Chưa khảo sát | Thấp: phải bản địa hoá thêm một ngôn ngữ, không có lợi thế người bản xứ |
| **Philippines** | 87,2% | Thấp: GDP/người ~4.170 USD | Tiếng Anh tốt: EF EPI 569 (cao, hạng 28) | Chưa khảo sát; app quốc tế tiếng Anh vào thẳng | Trung bình: dùng được bản tiếng Anh, nhưng sức chi thấp nên giá phải theo khu vực |
| **Thái Lan** | 78,6% (Linux 10,7%, OS X 8%) | Trung bình: GDP/người ~8.060 USD | Tiếng Thái bắt buộc; EF EPI 402 (rất thấp, hạng 116) | Chưa khảo sát | Thấp: rào ngôn ngữ cao nhất |
| **Mỹ** | 64,4% | Cao; quen trả subscription (Money Lover đặt giá tháng ở Mỹ) | Tiếng Anh | Rất cao: Todoist, TickTick, Sunsama, Akiflow, Motion... | Trung bình: chỉ hợp ở ngách "người dùng Windows rời To Do" |
| **Anh** | 71,4% (OS X + macOS ~23%) | Cao | Tiếng Anh | Rất cao, như Mỹ | Trung bình: như Mỹ |

Nhận xét [Opinion]:
- Ở Đông Nam Á, Windows chiếm áp đảo ở mọi nước (78–88%), nên "chỉ có Windows" không phải điểm yếu ở khu vực này. Điểm yếu thật là **sức chi và ngôn ngữ**.
- Philippines là nước Đông Nam Á duy nhất vào được bằng bản tiếng Anh mà không phải dịch thêm. Indonesia và Thái Lan cần thêm một bản dịch nữa, không đáng với một người làm.
- Thị trường giàu (Mỹ, Anh) có ít người dùng Windows hơn tính theo tỷ lệ, nhưng mỗi người trả nhiều hơn khoảng 2,5 lần ($39 so với 399.000đ ≈ $15/năm). Chỗ vào hợp lý là nhóm phải rời Microsoft To Do trước 30/06/2027.

---

## Đề xuất thị trường đầu cầu

### Đầu cầu 1: Việt Nam, TP.HCM và Hà Nội, phân khúc "knowledge worker có mảng phụ và đã trả tiền cho công cụ AI"

**Cụ thể:** người 25–40 tuổi ở TP.HCM và Hà Nội, làm designer, developer, marketer, PM hoặc freelancer; có việc chính cộng ít nhất một mảng phụ (dự án ngoài, học, kinh doanh nhỏ); dùng laptop Windows cả ngày; đang trả Claude hoặc ChatGPT. Kênh tiếp cận [Assumption]: cộng đồng Facebook/Threads về năng suất, freelancer, cộng đồng người dùng Claude Code và AI ở VN, Zalo group nghề.

**Vì sao:**
1. Tiếng Việt là lợi thế duy nhất mà TickTick, Todoist, Sunsama không làm sâu (TickTick có bản dịch, không có văn phong và mảng đời của người Việt). [Opinion]
2. Windows 87,3% desktop VN: không mất người vì hệ điều hành.
3. Người đã trả cho AI là nhóm đã vượt rào "không trả tiền cho phần mềm", và là nhóm dùng được agent AI tuỳ chọn. Chi tiêu AI ở VN tăng nhanh (Q2/2026 gần gấp đôi cả năm 2024).
4. Founder ở VN: phỏng vấn, gặp người dùng, hiểu ngữ cảnh dễ nhất. Một người làm cần vòng phản hồi ngắn.
5. Doanh thu dưới 500 triệu/năm nằm trong ngưỡng không chịu GTGT/TNCN từ 2026, giảm gánh giấy tờ giai đoạn đầu.

**Thắng ở đây chứng minh gì:** chứng minh **sản phẩm** (mục tiêu đứng đầu ngày, channel theo mảng đời, không gây tội lỗi) giữ chân được người dùng, chứ **không** chứng minh mô hình doanh thu đủ sống. Phải nói rõ điều này để không đọc nhầm kết quả. [Opinion]

**Cột mốc định lượng** (đề xuất, cần founder chốt) [Estimate]:

| Mốc | Chỉ số | Ngưỡng "đi tiếp" |
|---|---|---|
| 3 tháng sau ra bản 1.0 | Người cài và mở ít nhất 3 ngày trong tuần đầu | ≥ 500 người |
| 3 tháng | Giữ chân tuần 4 (W4) trong số người đã đặt mục tiêu ngày ít nhất 1 lần | ≥ 25% |
| 6 tháng | Người trả tiền (bất kỳ gói) | ≥ 100 người (≈ 30–40 triệu đồng tổng thu, chủ yếu từ gói năm và trọn đời) |
| 6 tháng | Tỷ lệ chuyển đổi từ người dùng hoạt động sang trả tiền | ≥ 3% |
| 6 tháng | Số người tự nói "dùng thay TickTick/To Do/Notion" khi phỏng vấn | ≥ 10 người |

Phép tính trần doanh thu VN [Estimate, độ tin cậy thấp]: lõi 300 nghìn người × 5% biết đến app × 30% dùng thử × 5% trả tiền ≈ 225 người trả; nếu quy về ~400.000đ/người/năm thì khoảng 90 triệu đồng/năm. Kịch bản tốt (1.000 người trả) khoảng 400 triệu đồng/năm, vẫn dưới ngưỡng 500 triệu. **VN đủ để kiểm chứng sản phẩm, khó đủ để nuôi side project lâu dài.**

### Lộ trình mở rộng 1 → 2 → 3

**1. Việt Nam (từ khi ra 1.0, ưu tiên ngay):** như trên. Định giá thiên về gói năm và trọn đời vì thu tự gia hạn tháng ở VN khó (xem phần thu tiền) và người Việt chuộng mua một lần (bài học Money Lover).

**2. Nhóm người dùng Windows nói tiếng Anh phải rời Microsoft To Do (Mỹ, Anh, cộng thêm Philippines) — chỉ khi kịp trước khoảng 04/2027:**
- Microsoft công bố ngày 18/11/2026 là To Do ngừng trên mọi nền tảng ngày 30/06/2027. Tài khoản cá nhân **không có app thay thế** (tài khoản công việc chuyển sang Planner); dữ liệu không tự chuyển, Microsoft hứa có công cụ xuất trước hạn (PCWorld, Neowin, 9to5Mac 11/2026; tier 2).
- Đây là cửa sổ có thời hạn. Người dùng sẽ chuyển dần từ nay tới 06/2027, đa số chọn Todoist (có nút import To Do), TickTick, Google Tasks. Sau 30/06/2027, nhóm này đã chọn xong.
- Snow Rise khớp tự nhiên với người dùng To Do: "My Day" của To Do gần với "mục tiêu đứng đầu ngày"; app Windows native; local-first. [Opinion]
- **Điều kiện bắt buộc** để đáng làm: (a) bản tiếng Anh; (b) nhập dữ liệu từ file xuất của To Do; (c) có kênh thu tiền quốc tế chạy được (Microsoft Store hoặc Polar); (d) có mặt trên Microsoft Store, nơi người dùng Windows tìm app thay thế. Nếu bốn điều này không xong trước khoảng tháng 4/2027, **bỏ cửa sổ này**, không chạy theo. Một người làm không nên vừa ổn định bản VN vừa đua hạn chót quốc tế.
- Philippines đi kèm miễn phí vì dùng chung bản tiếng Anh, Windows 87,2%; nhưng giá $5/$39/$99 cao so với thu nhập ở đây → cân nhắc giá theo khu vực nếu Microsoft Store hoặc MoR hỗ trợ. [Opinion]

**3. Thị trường tiếng Anh rộng hơn (sau 06/2027):** định vị "calm planner cho Windows" cạnh Sunsama/Akiflow (đều thiên Mac và web, đắt). Chỉ làm khi bước 2 cho thấy người dùng quốc tế trả tiền với tỷ lệ ≥ 2–3%. Indonesia và Thái Lan: không đề xuất, vì phải thêm ngôn ngữ mà không có lợi thế bản xứ.

---

## Cách thu tiền khả thi cho một người ở Việt Nam

| Phương án | Trong nước / quốc tế | Phí | Điều kiện người bán | Tự gia hạn được không | Rủi ro |
|---|---|---|---|---|---|
| **Microsoft Store, dùng commerce của Microsoft** (bán app hoặc add-on subscription) | Cả hai | 15% cho app không phải game (Microsoft) | Đăng ký **miễn phí** từ 09/2025, xác minh CCCD + selfie (Microsoft Learn, cập nhật 29/10/2026). VN có trong danh sách quốc gia "Microsoft-managed" về thuế, nghĩa là Microsoft tính và nộp thuế người mua. Tài khoản cá nhân được mô tả cho người phát hành "không liên quan tới công việc kinh doanh" → bán app có thu tiền có thể phải mở tài khoản công ty | **Có** (subscription add-on của Store) [Assumption: chưa kiểm tài liệu add-on cho app Tauri/MSIX] | Ranh giới "cá nhân vs công ty" chưa rõ; chưa kiểm phương thức thanh toán người mua VN trên Store (thẻ quốc tế? ví?) → KHOẢNG TRỐNG; payout về ngân hàng VN chưa kiểm trực tiếp |
| **Microsoft Store, phát hành qua Store nhưng tự thu tiền** | Cả hai | 0% cho Microsoft với app không phải game; trả phí cổng mình chọn | Như trên | Phụ thuộc cổng tự chọn | Vẫn phải có cổng thu tiền khác (Polar hoặc VietQR) |
| **Polar.sh** (Merchant of Record) | Quốc tế (thu được cả người mua VN có thẻ quốc tế) | Gói Starter 5% + 0,50 USD; +1,5% thẻ ngoài Mỹ; payout: 2 USD/tháng có payout, 0,25% + 0,25 USD mỗi lần, phí xuyên biên giới ~1%; tranh chấp 15 USD (trang giá Polar, đọc 06/12/2026) | VN có trong danh sách nước nhận payout (qua Stripe Connect Express). Chưa rõ Stripe cho VN mở loại tài khoản "cá nhân" hay không → kiểm bằng công cụ của Stripe | **Có** (subscription) | Tổng phí cho đơn $5/tháng cao (~17–20%); phí cố định 0,50 USD ăn rất mạnh vào đơn 49.000đ (≈ 1,9 USD) → **không hợp để thu gói tháng VN**; Polar là startup, chính sách có thể đổi |
| **Paddle** (MoR) | Quốc tế; có thu bằng VND | Thường 5% + 0,50 USD [Assumption: mức niêm yết công khai, chưa kiểm lại hôm nay] | Paddle nhận người mua ở 200+ nước, có VND từ 2024. **Không tìm được** tài liệu xác nhận Paddle duyệt người bán cá nhân đặt tại VN; các bài kể bị từ chối nhiều lần vì yêu cầu khớp pháp nhân | Có | KHOẢNG TRỐNG: có thể bị từ chối; quy trình duyệt website và pháp nhân khắt khe |
| **Gumroad** | Quốc tế | 10% + phí xử lý [Assumption: mức niêm yết phổ biến, chưa kiểm hôm nay] | Payout qua PayPal hoặc ngân hàng nếu nước được hỗ trợ; PayPal VN nhận và rút được tiền; chưa xác nhận VN có trong danh sách payout ngân hàng của Gumroad | Có (membership) | Phí cao nhất; trải nghiệm license cho app desktop kém hơn Polar/Paddle |
| **SePay / PayOS (VietQR)** | Trong nước | Phí thấp, theo gói của cổng [chưa kiểm bảng giá cụ thể] | Có webhook xác nhận chuyển khoản, tích hợp được để kích hoạt license tự động; điều kiện mở tài khoản cho cá nhân/hộ kinh doanh chưa kiểm | **Không** tự trừ tiền: mỗi kỳ người mua phải tự chuyển khoản lại (wave trước; tài liệu SePay/PayOS chỉ nói gia hạn khi nhận được tiền) | Gói tháng 49.000đ sẽ rơi rụng mạnh vì mỗi tháng phải nhắc chuyển khoản; nên chỉ bán gói năm và trọn đời qua kênh này |
| **Chuyển khoản tay + gửi mã kích hoạt** | Trong nước | 0 | Không cần gì | Không | Tốn công một người làm; không mở rộng được; chỉ hợp giai đoạn 50–100 khách đầu |

Gợi ý tổ hợp [Opinion]:
- **VN, giai đoạn đầu:** VietQR qua SePay hoặc PayOS cho **gói năm 399.000đ và trọn đời 999.000đ**, kích hoạt tự động bằng webhook. Gói tháng 49.000đ chỉ bật khi có kênh tự gia hạn (Microsoft Store) hoặc bỏ hẳn ở VN.
- **Quốc tế:** Microsoft Store (commerce của Microsoft, 15%, Microsoft lo thuế) là phương án đơn giản nhất cho một người, đồng thời là kênh phân phối cho nhóm rời To Do. Polar làm phương án dự phòng cho bán ngoài Store.
- Doanh thu dưới 500 triệu/năm: không phải nộp GTGT/TNCN theo quy định 2026, nhưng vẫn cần khai. Hỏi kế toán trước khi nhận tiền nước ngoài về tài khoản cá nhân.

---

## Rủi ro khi thâm nhập

1. **Trần doanh thu VN thấp** [Estimate]: kịch bản giữa ~90 triệu đồng/năm, kịch bản tốt ~400 triệu đồng/năm. Nếu kỳ vọng side project tự nuôi được, VN một mình không đủ.
2. **Thói quen miễn phí và crack:** BSA từng ghi 78% phần mềm cài trên máy tính ở VN không có giấy phép (tier 2, số cũ >18 tháng ⚑). Tín hiệu mới tích cực hơn: một chuỗi sửa laptop nói tỷ lệ khách dùng phần mềm lậu giảm từ ~80% còn 30–40% trong 5 năm (VnExpress 22/05/2026, tier 3 vì là phát biểu của một doanh nghiệp). App local-first, kích hoạt offline **dễ bị bẻ khoá** hơn app cloud.
3. **Mobile:** 63,5% lưu lượng web VN từ mobile, việc giao qua Zalo. Không có app điện thoại là lý do bỏ đi phổ biến nhất có thể gặp. [Assumption]
4. **Tin app nước ngoài hơn app Việt:** chưa có khảo sát trực tiếp → KHOẢNG TRỐNG. Tín hiệu gián tiếp: Habitify và Money Lover chọn đi quốc tế trước; người dùng VN trả tiền cho ChatGPT/Claude (thương hiệu ngoài). [Opinion] Một app Việt cần thiết kế "cao cấp" để vượt định kiến; hướng Snow Luxe đã chọn hợp với điều này.
5. **Cửa sổ To Do đóng nhanh:** Todoist có sẵn nút import, TickTick đã được báo chí gợi ý. Nếu Snow Rise ra bản tiếng Anh sau 06/2027, lợi thế thời điểm mất.
6. **Phân tán sức một người:** làm song song bản VN, bản tiếng Anh, Microsoft Store, hai kênh thanh toán là quá tải. Rủi ro lớn nhất không phải thị trường mà là năng lực thực thi.
7. **Thanh toán quốc tế phụ thuộc bên thứ ba:** Lemon Squeezy đã ngừng (31/03/2027), Stripe chưa nhận VN, Paddle chưa rõ. Polar và Microsoft Store là hai cửa còn lại; nếu một bên đổi chính sách thì mất kênh.
8. **Giá tháng 49.000đ quá nhỏ cho phí cố định:** qua MoR quốc tế, phí cố định 0,50 USD chiếm ~25% đơn hàng.

---

## Khoảng trống dữ liệu

- Doanh thu in-app nhóm năng suất (productivity) tại VN và từng nước Đông Nam Á (báo cáo Sensor Tower bản đầy đủ phải trả phí).
- Chi tiêu cho phần mềm desktop cá nhân ở VN (ngoài mobile và AI): không tìm được nguồn.
- Paddle có duyệt người bán cá nhân hoặc hộ kinh doanh đặt tại VN hay không.
- Stripe Connect Express (đường payout của Polar) có mở loại tài khoản "individual" cho VN hay không.
- Microsoft Store: tài khoản cá nhân có được bán app thu tiền không; phương thức người mua VN dùng trên Store; payout về ngân hàng VN.
- Thuế suất áp cho thu nhập bán phần mềm của cá nhân khi vượt 500 triệu; phần mềm có thuộc diện không chịu GTGT không; cá nhân nhận tiền từ nền tảng nước ngoài có phải đăng ký hộ kinh doanh không.
- Số người dùng Microsoft To Do (cá nhân) trên Windows; tỷ lệ ở Mỹ, Anh, Philippines, VN.
- Startup Việt làm to-do/planner desktop từng thất bại: không có ghi chép công khai.
- Khảo sát mức độ tin app Việt so với app nước ngoài.
- Phân bố lao động tri thức theo thành phố (TP.HCM, Hà Nội) sau sáp nhập tỉnh.
- Mật độ cạnh tranh tại Philippines, Indonesia, Thái Lan (chưa khảo sát).

---

## Cờ cảnh báo (Flags)

### Cờ đỏ

- 🔴 **VN một mình khó nuôi side project:** trần doanh thu ước tính vài chục tới vài trăm triệu đồng/năm. Cần chốt từ đầu là VN dùng để kiểm chứng sản phẩm, không phải nguồn thu chính. [Estimate]
- 🔴 **Gói tháng VN gần như không thu được:** VietQR không tự gia hạn, còn MoR quốc tế thì phí cố định ăn ~25% đơn 49.000đ. Đề xuất bỏ gói tháng ở VN hoặc chỉ bán qua Microsoft Store.
- 🔴 **Hạn To Do 30/06/2027:** nếu muốn bắt nhóm này, bản tiếng Anh + import To Do + Microsoft Store phải xong khoảng 04/2027. Không kịp thì bỏ hẳn, đừng nửa vời.

### Cờ vàng

- 🟡 Paddle chưa rõ nhận người bán VN; Polar phụ thuộc Stripe Connect cho VN.
- 🟡 Tài khoản Microsoft Store cá nhân được mô tả cho phát hành "không liên quan kinh doanh": có thể phải mở tài khoản công ty để bán, kéo theo đăng ký pháp nhân.
- 🟡 Thiếu app mobile ở thị trường 63,5% mobile.
- 🟡 App local-first dễ bị crack; cần cơ chế license nhẹ nhưng đừng làm phiền người dùng trung thực.
- 🟡 Số liệu văn hoá trả tiền (BSA 78%, Money Lover, Habitify) đều cũ hơn 18 tháng.
- 🟡 Thuế: dưới 500 triệu/năm không nộp GTGT/TNCN nhưng vẫn phải khai; quy định 2026 mới, có nhiều công văn hướng dẫn, dễ thay đổi.

---

## Nguồn (URL đầy đủ, tier, ngày)

| # | Nguồn | Tier | Ngày nguồn | Ngày truy cập |
|---|---|---|---|---|
| 1 | StatCounter, Desktop OS share Indonesia: https://gs.statcounter.com/os-market-share/desktop/indonesia | 1 | 11/2026 | 06/12/2026 |
| 2 | StatCounter, Desktop OS share Philippines: https://gs.statcounter.com/os-market-share/desktop/philippines | 1 | 11/2026 | 06/12/2026 |
| 3 | StatCounter, Desktop OS share Thailand: https://gs.statcounter.com/os-market-share/desktop/thailand | 1 | 11/2026 | 06/12/2026 |
| 4 | StatCounter, Desktop OS share United Kingdom: https://gs.statcounter.com/os-market-share/desktop/united-kingdom | 1 | 11/2026 | 06/12/2026 |
| 5 | Sensor Tower, State of Mobile Southeast Asia 2026: https://sensortower.com/blog/state-of-mobile-southeast-asia-2026 | 1 | 05/2026 | 06/12/2026 |
| 6 | Mobile Marketing Reads, SEA app revenue $5.3B 2025: https://www.mobilemarketingreads.com/southeast-asia-mobile-app-revenue-reaches-5-3b-as-downloads-hit-18-1-billion-in-2025/ | 2 | 12/05/2026 | 06/12/2026 |
| 7 | e27, Sensor Tower: non-gaming apps overtake SEA: https://e27.co/sensortower-non-gaming-mobile-apps-have-taken-over-sea-as-revenue-generating-genre-20251029/ (chỉ đọc được tóm tắt, trang chặn) | 2 | 29/10/2025 | 06/12/2026 |
| 8 | Sensor Tower, Southeast Asia mobile gaming 2025: https://sensortower.com/blog/southeast-asia-mobile-gaming-2025 | 1 | 2025 | 06/12/2026 |
| 9 | VnEconomy, Next challenge for Vietnam's mobile app market (dẫn Adjust): https://en.vneconomy.vn/next-challenge-for-vietnams-mobile-app-market.htm | 2 | 13/07/2026 | 06/12/2026 |
| 10 | VnExpress, Vietnamese spend $1.7M on Claude, $7.1M on ChatGPT (dẫn Sensor Tower): https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-spend-1-7m-on-claude-7-1m-on-chatgpt-5115931.html | 2 | 03/09/2026 | 06/12/2026 |
| 11 | VIR, Vietnam's digital economy to touch $39 billion in 2025 (e-Conomy SEA 2025): https://vir.com.vn/vietnams-digital-economy-to-touch-39-billion-in-2025-141430.html | 2 | 11/2025 | 06/12/2026 |
| 12 | Vietstock, SEA digital economy to surpass $300 billion: https://en.vietstock.vn/2025/11/southeast-asias-digital-economy-to-surpass-300-billion-in-gmv-in-2025-38-624533.htm | 2 | 11/2025 | 06/12/2026 |
| 13 | VietnamNet, Vietnam's GDP surpasses Philippines (dẫn IMF): https://vietnamnet.vn/en/vietnam-s-gdp-surpasses-philippines-closes-in-on-thailand-2551637.html | 2 | 2026 | 06/12/2026 |
| 14 | Republika, IMF: GDP per kapita Vietnam diproyeksi salip Indonesia: https://ekonomi.republika.co.id/berita/tnung8502/imf-pdb-per-kapita-vietnam-diproyeksi-salip-indonesia-tahun-ini | 2 | 02/11/2026 | 06/12/2026 |
| 15 | Wikipedia, EF English Proficiency Index (tổng hợp EF EPI 2025): https://en.wikipedia.org/wiki/EF_English_Proficiency_Index | 3 | 2025 | 06/12/2026 |
| 16 | Tuổi Trẻ, Vietnam returns to moderate English proficiency group: https://news.tuoitre.vn/vietnam-returns-to-global-moderate-english-proficiency-group-ef-103251120163417603.htm | 2 | 20/11/2025 | 06/12/2026 |
| 17 | Microsoft Learn, Open a Microsoft Store developer account: https://learn.microsoft.com/en-us/windows/apps/publish/partner-center/open-a-developer-account | 1 | 29/10/2026 | 06/12/2026 |
| 18 | Windows Developer Blog, Free developer registration for individual developers: https://blogs.windows.com/windowsdeveloper/2025/09/10/free-developer-registration-for-individual-developers-on-microsoft-store/ | 1 | 10/09/2025 | 06/12/2026 |
| 19 | PC Gamer, Windows Store devs can keep 100% of revenue unless games: https://www.pcgamer.com/au/windows-store-devs-can-keep-100-of-their-revenue-unless-theyre-making-games | 2 | 2021 ⚑ | 06/12/2026 |
| 20 | Microsoft Learn, Tax details for commercial marketplace publishers: https://learn.microsoft.com/en-us/partner-center/marketplace/tax-details-marketplace | 1 | không ghi | 06/12/2026 |
| 21 | Polar, Supported countries: https://polar.sh/docs/merchant-of-record/supported-countries | 1 | không ghi | 06/12/2026 |
| 22 | Polar, Pricing: https://polar.sh/resources/pricing | 1 | không ghi | 06/12/2026 |
| 23 | Paddle, Supported countries and locales: https://developer.paddle.com/concepts/sell/supported-countries-locales | 1 | không ghi | 06/12/2026 |
| 24 | Paddle, Bill for items in Vietnamese Dong: https://developer.paddle.com/changelog/2024/vietnamese-dong-vnd-supported-currency | 1 | 2024 | 06/12/2026 |
| 25 | DEV Community, Paddle rejected my SaaS 3 times: https://dev.to/pavelbuild/paddle-rejected-my-saas-3-times-heres-what-they-check-that-isnt-in-their-docs-5dnn | 3 | không rõ | 06/12/2026 |
| 26 | Dodo Payments, Merchant of Record in Vietnam (blog của nhà cung cấp): https://dodopayments.com/blogs/merchant-of-record-vietnam | 3 | 12/02/2025 | 06/12/2026 |
| 27 | Gumroad Help, Getting paid: https://gumroad.com/help/article/13-getting-paid | 1 | không ghi | 06/12/2026 (chỉ qua tóm tắt tìm kiếm) |
| 28 | SePay, Payment Gateway: https://developer.sepay.vn/en/cong-thanh-toan/gioi-thieu | 1 | không ghi | 06/12/2026 (chỉ qua tóm tắt tìm kiếm) |
| 29 | Thư Viện Pháp Luật, Hộ kinh doanh doanh thu bao nhiêu thì được miễn thuế: https://thuvienphapluat.vn/hoi-dap-phap-luat/ho-kinh-doanh-doanh-thu-bao-nhieu-thi-duoc-mien-thue-tu-ngay-0172026-138072395.html | 2 | 2026 | 06/12/2026 |
| 30 | VCCI, Hướng dẫn kê khai và nộp thuế cho hộ, cá nhân kinh doanh từ 2026: https://www.vcci.com.vn/news/huong-dan-ke-khai-va-nop-thue-cho-ho-ca-nhan-kinh-doanh-tu-nam-2026 | 2 | 2026 | 06/12/2026 |
| 31 | Thư Viện Pháp Luật, Công văn 2354/CT-CS 2026: https://thuvienphapluat.vn/cong-van/Thue-Phi-Le-Phi/Cong-van-2354-CT-CS-2026-quan-ly-thue-ho-kinh-doanh-ca-nhan-kinh-doanh-701903.aspx | 1 (văn bản) | 2026 | 06/12/2026 |
| 32 | MISA meInvoice, Nghị định 68/2026/NĐ-CP về thuế hộ kinh doanh: https://meinvoice.vn/tin-tuc/44997/nghi-dinh-68-2026-nd-cp-ve-thue-ho-kinh-doanh/ | 2 | 2026 | 06/12/2026 |
| 33 | Habitify Blog, From 0 to 1M downloads and $21,000/month: https://habitify.me/blog/from-0-in-6-months-to-1m-downloads-and-21-000-month-the-story-of-habitify-the-habit-tracker-app | 3 | ~2020 ⚑ | 06/12/2026 |
| 34 | Vietcetera, Money Lover: A Vietnamese built fintech app going global: https://vietcetera.com/en/money-lover-a-vietnamese-built-fintech-mobile-app-going-global | 2 | 01/11/2018 ⚑ | 06/12/2026 |
| 35 | Báo Đầu tư, Tỷ lệ sử dụng phần mềm lậu tại Việt Nam (BSA): https://baodautu.vn/ty-le-su-dung-phan-mem-lau-tai-viet-nam-da-giam-3-so-voi-ba-nam-truoc-d45670.html | 2 | ~2016 ⚑ | 06/12/2026 |
| 36 | VnExpress, Vietnamese turning away from pirated software, shared accounts: https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-turning-away-from-pirated-software-shared-accounts-5076552.html | 2 (dữ liệu bên trong tier 3) | 22/05/2026 | 06/12/2026 |
| 37 | PCWorld, Microsoft is killing To Do, here's where to move your data: https://www.pcworld.com/article/3294529/microsoft-is-killing-to-do-heres-where-to-move-your-data.html | 2 | 11/2026 | 06/12/2026 |
| 38 | Neowin, Microsoft is killing off To Do in 2027: https://neowin.net/news/microsoft-is-killing-off-to-do-in-2027-leaving-personal-users-without-a-replacement | 2 | 11/2026 | 06/12/2026 |
| 39 | 9to5Mac, Microsoft To Do is retiring: https://9to5mac.com/2026/11/19/microsoft-to-do-is-retiring-including-mac-and-ios-apps | 2 | 19/11/2026 | 06/12/2026 |
| 40 | App Store, Lịch Việt: https://apps.apple.com/us/app/l%E1%BB%8Bch-vi%E1%BB%87t-l%E1%BB%8Bch-v%E1%BA%A1n-ni%C3%AAn-2021/id585253443 | 2 | không ghi | 06/12/2026 |

Ghi chú: ⚑ = dữ liệu cũ hơn 18 tháng tính tới 06/12/2026. Số liệu VN Windows 87,3%, Mỹ 64,4%, 63,5% web từ mobile, persona, đối thủ, Lemon Squeezy, Stripe, VAT 10%, Luật BVDLCN lấy từ các wave trước, không kiểm lại trong lượt này. Không dùng Similarweb hay provider trả phí của Firecrawl/Alexandria.
