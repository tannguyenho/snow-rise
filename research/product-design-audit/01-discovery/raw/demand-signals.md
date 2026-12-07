# Tín hiệu nhu cầu, giá & sẵn lòng chi trả

**Phase:** 3 · Market Research (Wave 3, C2)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình về giá và thanh toán (nhiều nguồn tier 1–2, đối chiếu được). Thấp về nhu cầu tìm kiếm (không lấy được số Google Trends trực tiếp, phải dùng proxy) và về tỉ lệ trả tiền cho app năng suất ở Việt Nam (không có khảo sát công khai).

Quy ước nhãn: [Data] số liệu có nguồn · [Estimate] ước tính từ số liệu · [Assumption] giả định chưa kiểm · [Opinion] nhận định của người nghiên cứu. Tỉ giá dùng để quy đổi: 1 USD ≈ 26.000 VND [Assumption, khớp với mức quy đổi ChatGPT Plus $20 ≈ 520–550 nghìn đồng trong nguồn VN].

---

## Nhu cầu tìm kiếm

### Toàn cầu

- **"daily planner" có mùa vụ rõ, đỉnh tháng 1.** Theo phân tích Google Trends do Accio thu thập (nghiên cứu ngày 01/12/2026), "daily planner" đạt chỉ số 100 vào đầu năm 2026, đỉnh phụ tháng 9 (mùa tựu trường), đáy tháng 3–7 ở mức 12–13. [Data, tier 3] Cảnh báo: báo cáo này chủ yếu nói về planner giấy, không tách riêng app. Vẫn dùng được làm proxy cho thời điểm "người ta muốn lập kế hoạch".
- **Mùa vụ đầu năm được Google xác nhận ở cấp độ hành vi chung:** tháng 1 hàng năm các truy vấn về giải pháp năm mới, journaling, tập luyện đều tăng (Google blog, Think with Google). [Data, tier 1–2, nhưng không có số riêng cho planner app]
- **"time blocking", "Sunsama", "TickTick":** KHOẢNG TRỐNG DỮ LIỆU. Không lấy được chuỗi Google Trends qua WebFetch thường; không tìm thấy bài viết công khai 2025–2026 nêu số. [Opinion] Dựa trên số lượng bài so sánh "Sunsama vs Akiflow (2026)" và review dày đặc, nhóm từ khoá "daily planner app" có nhu cầu ổn định nhưng hẹp, chủ yếu là người làm tri thức ở Mỹ/châu Âu.
- **"Microsoft To Do alternative" là truy vấn đang tăng do sự kiện.** Microsoft công bố ngày 19/11/2026 khai tử To Do vào 30/06/2027, áp dụng cho cả tài khoản cá nhân, và hướng dẫn người dùng cá nhân "chọn app khác" (không có Planner cho tài khoản cá nhân, kể cả người trả Microsoft 365 Personal/Family). [Data, tier 2: Windows Latest, PCWorld, Neowin, 9to5Mac, The Next Web] Trong 2 tuần, đã có hàng loạt bài "Microsoft To Do alternative" (ClickUp, SaveDelete, LazyAdmin), Todoist ra công cụ import riêng (chạy cả bản miễn phí), TickTick ra hướng dẫn chuyển, Superlist (người sáng lập Wunderlist) định vị là nơi thay thế. [Data, tier 2] Số lượng tìm kiếm cụ thể: KHOẢNG TRỐNG DỮ LIỆU. [Estimate] Đột biến sẽ kéo dài đến 06/2027, có thể có đợt hai gần hạn chót.
- **Phản ứng người dùng tiêu cực với Microsoft** ("Do you actually hate your users?", Windows Latest 22/11/2026). [Data, tier 2] Nhóm người dùng bị bỏ rơi là người dùng Windows, quen app miễn phí, gắn với tài khoản Microsoft.

### Việt Nam

- **"app quản lý công việc", "lập kế hoạch", "TickTick", "Notion" trên Google Trends VN:** KHOẢNG TRỐNG DỮ LIỆU (không lấy được số).
- **Proxy nội dung:** kết quả tìm kiếm tiếng Việt cho "ứng dụng quản lý công việc 2026" bị chiếm gần hết bởi blog SEO của Lark, ClickUp, MISA AMIS, Base, Guru99 bản dịch. [Data, tier 3] [Opinion] Điều này cho thấy (1) có đủ lượng tìm kiếm tiếng Việt để các hãng lớn đầu tư dịch nội dung, (2) chưa có app năng suất cá nhân tiếng Việt nào chiếm được kết quả tự nhiên, (3) mảng tiếng Việt thiên về quản lý công việc nhóm/doanh nghiệp, không phải lập kế hoạch cá nhân.
- **Bối cảnh thói quen:** đa số SMB Việt Nam dùng Zalo làm không gian làm việc chính (Lark blog). [Data, tier 3, nguồn có lợi ích bán hàng]
- **Tiếng Việt và AI:** người Việt dùng 704 triệu giờ cho app AI trong 6 tháng đầu 2026 (gấp hơn 2 lần cùng kỳ), ưu tiên app hỗ trợ tiếng Việt tốt (Sensor Tower qua VnExpress). [Data, tier 2]

### Tóm tắt mùa vụ

[Estimate] Cửa sổ ra mắt tốt nhất: cuối tháng 12 đến hết tháng 1 (năm mới dương lịch), với Việt Nam thêm dịp trước/sau Tết Nguyên Đán (Tết 2027 rơi vào giữa tháng 2) và đợt tựu trường tháng 9. Sự kiện Microsoft To Do tạo thêm một cửa sổ từ nay đến 30/06/2027 riêng cho người dùng Windows.

---

## Tín hiệu ra mắt sản phẩm

| Sản phẩm | Nền tảng | Ngày | Đón nhận | Điểm rút ra |
|---|---|---|---|---|
| Hyperfocus 2 | macOS, local-first, có AI | 30/08/2026 | 312 upvote, 88 bình luận, #2 Product of the Day [Data, tier 2 hunted.space] | Ý tưởng "goals-first, ít việc hơn danh sách dài" rất gần Snow Rise và đón nhận tốt, nhưng **miễn phí**. Đối thủ trực tiếp về định vị, khác nền tảng (Mac). |
| PlainList | macOS (Windows sắp có), local-first, file text | ~07/2026 | 2 upvote, ~3 bình luận [Data, tier 2] | Mua một lần $19,99, "no account, no cloud, pay once". Thông điệp local-first + trả một lần không tự tạo traction trên PH. |
| CapyPlan (Capybara Daily Planner) | iOS | 11/02/2026 | 6 upvote, 1 bình luận [Data, tier 2] | Định vị "no-guilt, rollover không xấu hổ" gần nhất với Snow Rise, nhưng gần như không ai để ý. Thông điệp "calm/no-guilt" một mình không đủ. |
| MindDraft (AI Daily Planner) | Mobile | 05/02/2026 | KHOẢNG TRỐNG (không lấy số) | AI planner tràn ngập; AI không còn là điểm khác biệt. |
| Meridian | Open-source, local-first AI work journal | 2026 | #1 Product of the Day [Data, tier 2, tự đăng] | Open-source + local-first + AI có thể thắng ngày trên PH. |
| Workframe | macOS, local-first, Today list | 2026 | KHOẢNG TRỐNG | Thêm một local-first planner cho Mac; Windows vẫn bị bỏ ngỏ. |
| Planner có MCP/agent | — | — | Không tìm thấy launch nào nổi bật [Data: tìm không ra] | Khoảng trống định vị hoặc nhu cầu chưa hình thành. [Opinion] Nghiêng về "nhu cầu chưa hình thành". |

**Doanh thu tham chiếu (Indie Hackers và tương đương):**
- Sunsama, người dẫn đầu nhóm "calm daily planner": khoảng **$1,5 triệu ARR năm 2024**, ~9 người, có lãi từ 2022 (Doolpa/Getlatka). [Data, tier 3; cờ: dữ liệu 2024, ~2 năm] Sunsama tăng giá lần đầu sau 5 năm vào đầu 2026: $20→$22/tháng, $16→$17/tháng trả năm (usecarly). [Data, tier 3, khớp với giá chính thức đã có]
- Habit Pixel (habit tracker, solo dev): ra mắt 05/2025, đạt ~$840–1.000 MRR sau 8 tháng, 697 thuê bao (Indie Hackers). [Data, tier 3]
- [Opinion] Kể cả người dẫn đầu ngách cũng chỉ ở mức vài triệu đô ARR. Với một side project, mốc thực tế là vài trăm đến vài nghìn đô MRR, không phải hơn.

**Điểm rút ra chung:** [Opinion] Launch planner trên Product Hunt 2026 phân cực: sản phẩm miễn phí, có câu chuyện rõ (Hyperfocus) hoặc open-source (Meridian) thì lên top; sản phẩm trả tiền, thông điệp "calm/local-first/pay once" thì gần như vô hình. Snow Rise không nên kỳ vọng PH là kênh chính; nếu dùng PH thì góc "Windows-native, thay Microsoft To Do" có sức kéo hơn góc "calm".

---

## Bức tranh giá

Giá USD, lấy từ bối cảnh đã có (trang chính thức 06/12/2026), bổ sung TablePlus, Bear, Notion từ vòng này.

| Đối thủ | Miễn phí | Trả tháng | Trả năm (quy tháng) | Một lần/trọn đời | Mô hình |
|---|---|---|---|---|---|
| Sunsama | Không (chỉ trial) | $22 | $17 | Không | Thuê bao |
| Akiflow | Không | $34 | $19 | Không | Thuê bao |
| Morgen | Có (hạn chế) | $30 | $15 | Không | Freemium + thuê bao |
| Todoist Pro | Có | $7 | $5 | Không | Freemium |
| TickTick Premium | Có | — | $49,99/năm (~$4,2); **VN: 639.000đ/năm** trên App Store | Không | Freemium, có giá vùng |
| Notion Plus | Có | $12 | $10 | Không | Freemium (VN vẫn hiển thị USD) |
| Lunatask | Có | — | $72/năm ($6) | $300 | Freemium + trọn đời |
| Structured | Có | — | có | $99,99 | Freemium + trọn đời |
| Musli | — | — | — | $49 | Mua một lần (desktop, offline) |
| Clearing | — | — | — | $19,99→$29,99 | Mua một lần |
| PlainList | — | — | — | $19,99 | Mua một lần |
| Things 3 | — | — | — | $49,99 (Mac) | Mua một lần, không có Pro |
| Obsidian | Có | — | Sync/Publish thuê bao | Catalyst $25 | Lõi miễn phí, dịch vụ trả phí |
| TablePlus (tham chiếu ngoài ngách) | Bản giới hạn | — | — | $99 (1 máy), kèm 1 năm cập nhật | "Perpetual + 1 năm cập nhật" |
| Hyperfocus | Có (toàn bộ) | — | — | — | Miễn phí |

**Thống kê** [Estimate, tính từ bảng]:
- Nhóm daily planner cao cấp (Sunsama, Akiflow, Morgen): $15–34/tháng, trung vị trả năm ~$17/tháng (~$204/năm).
- Nhóm task manager đại chúng (Todoist, TickTick): $4–7/tháng.
- Nhóm mua một lần: $20–100, trung vị ~$49. Trọn đời của app có thuê bao: $100–300.
- RevenueCat 2026: trung vị Productivity $8/tháng, $34,80/năm (bối cảnh đã có).
- **Xu hướng:** giá cao cấp nhích lên (Sunsama tăng lần đầu sau 5 năm); song song, số app indie "trả một lần" và "trọn đời" tăng (one-time/lifetime tăng từ 6,4% lên 10,3% mô hình kiếm tiền của app giai đoạn 2023–2025; 35% app kết hợp thuê bao với một lần/trọn đời, theo các bài tổng hợp từ RevenueCat/Airbridge). [Data, tier 3, số tổng hợp chưa đối chiếu được với báo cáo gốc]

---

## Giá và WTP ở Việt Nam

### Bảng giá thuê bao tham chiếu (VND, giá chính thức tại VN)

| Dịch vụ | Giá tháng | Giá năm | Quy USD/tháng | % giá Mỹ [Estimate] | Nguồn |
|---|---|---|---|---|---|
| Google One Lite 30GB | 19.000đ | — | ~$0,73 | — | one.google.com (VN), tier 1 |
| Spotify Premium (khuyến mãi) | 33.000đ | — | ~$1,27 | — | spotify.com/vn, tier 1 |
| Google One Basic 100GB | 45.000đ | (tiết kiệm đến 16%) | ~$1,73 | ~87% ($1,99) | one.google.com (VN), tier 1 |
| YouTube Premium Lite | 49.000đ | — | ~$1,88 | — | VietnamNet, tier 2 |
| **Spotify Premium** | **59.000đ** | — | ~$2,27 | ~19% ($11,99) | spotify.com/vn, tier 1 |
| **YouTube Premium** | **79.000đ** | — | ~$3,04 | ~22% ($13,99) | VnExpress 06/10/2026, tier 2 |
| **TickTick Premium** | — | **639.000đ** (~53.000đ/tháng) | ~$2,05 | ~49% ($49,99/năm) | App Store VN, tier 1–2 |
| Microsoft 365 Personal | 210.000đ | 2.099.000đ (bán lẻ KM 1.690.000đ) | ~$6,7 | ~67% | microsoft.com/vi-vn, Di Động Việt, tier 1–2 |
| Google AI Pro | 489.000đ | — | ~$18,8 | ~94% ($19,99) | one.google.com (VN), tier 1 |
| ChatGPT Plus | ~520–550 nghìn (USD $20 + 5% VAT) | — | $20–21 | 100% | glbgpt, finhay, tier 3 |
| Notion Plus | Hiển thị USD ($10–12) | — | $10–12 | 100% | notion.com/vi/pricing, tier 1 |
| Canva Pro | KHOẢNG TRỐNG (trang giá chặn truy cập 403) | | | | |

**App Store Việt Nam:** bậc giá thấp nhất 25.000đ, rồi 49.000đ, 79.000đ (87 bậc, đến gần 25 triệu đồng). Phân tích PPP gợi ý thuê bao tháng ở VN nên ở bậc 49.000–79.000đ (appsops.store). [Data, tier 3]

**Điểm rút ra** [Estimate/Opinion]:
- Dịch vụ giải trí đại chúng định giá VN ở **~20% giá Mỹ** (Spotify, YouTube). App năng suất có giá vùng định ở **~50%** (TickTick). Phần mềm làm việc/AI giữ **70–100%** giá Mỹ (Microsoft 365, ChatGPT, Notion, Google AI Pro), và vẫn có người Việt trả.
- **Mốc tâm lý "dưới giá Spotify" (59.000đ/tháng)** là mức một app cá nhân dễ được chấp nhận. TickTick, đối thủ có tiếng Việt, là mốc so sánh trực tiếp: ~639.000đ/năm.

### Tỉ lệ trả tiền và chi tiêu

- **Tỉ lệ người Việt trả tiền cho app năng suất: KHOẢNG TRỐNG DỮ LIỆU.** Không có khảo sát công khai của Decision Lab, Q&Me hay Statista cho mảng này.
- Doanh thu in-app game VN 2025: $259 triệu; video streaming $23,2 triệu; short-drama $11,5 triệu (Adjust qua VnEconomy, 13/07/2026). [Data, tier 2] Không có số riêng cho Productivity.
- **Chi tiêu cho AI tăng nhanh:** người Việt chi $14,4 triệu cho app AI trong 6 tháng đầu 2026, gần gấp đôi cùng kỳ ($7,44 triệu). ChatGPT $7,15 triệu (20,4 triệu MAU); **Claude $1,71 triệu, 790 nghìn lượt tải, 470 nghìn MAU**, từ hạng 9 lên hạng 2 doanh thu (Sensor Tower qua VnExpress, 03/09/2026). [Data, tier 2] Đây là tín hiệu WTP mạnh nhất tìm được: người Việt sẵn lòng trả ~500 nghìn/tháng cho công cụ họ thấy giá trị rõ.
- [Estimate] Từ số MAU và doanh thu Claude, nhóm người Việt trả tiền Claude ước khoảng vài chục nghìn người. Đây là trần tự nhiên của tập người dùng có thể dùng tính năng agent AI của Snow Rise (cần Claude Code).
- Tâm lý tiêu dùng VN lạc quan nhất ASEAN 2025 (UOB ACSS, chỉ số 67 so với trung bình 54). [Data, tier 2]

### Thanh toán

- Ví điện tử chiếm 38% giá trị giao dịch TMĐT, chuyển khoản/VietQR 28%, COD 16%; độ phủ cá nhân MoMo 64%, ZaloPay 43% (Fungies, 27/11/2026). [Data, tier 3] MoMo ~31 triệu người dùng, >70% thị phần ví. [Data, tier 3]
- **MoMo, ZaloPay, VNPay không phải phương thức của Stripe**, nên các merchant of record (MoR) quốc tế dựa trên Stripe không nhận được. [Data, tier 3] Thẻ Visa/Mastercard/JCB do ngân hàng VN phát hành phổ biến và là cách chính để mua phần mềm xuyên biên giới. [Data, tier 3]
- **Paddle:** hỗ trợ tính giá và thu tiền bằng VND từ 2024 (developer.paddle.com changelog). [Data, tier 1] Việc người bán là cá nhân ở VN có được duyệt và nhận tiền về VN hay không: KHOẢNG TRỐNG DỮ LIỆU (trang trợ giúp trả 404; bài cộng đồng nói có dev nhận được duyệt nhanh nhưng không nêu quốc gia).
- **Lemon Squeezy: đang đóng.** Ngừng nhận store mới từ 16/11/2026, ngừng xử lý thanh toán 31/03/2027, khuyên chuyển sang Stripe Managed Payments; Stripe MoR chỉ nhận doanh nghiệp ở 37 nơi, **Việt Nam không nằm trong đó** (devtoolpicks). [Data, tier 3, cần xác minh bằng thông báo chính thức của Lemon Squeezy]
- **Polar.sh:** liệt kê Việt Nam là quốc gia nhận payout được hỗ trợ (polar.sh docs). [Data, tier 1]
- **Trong nước:** SePay, PayOS cho phép nhận chuyển khoản VietQR tự động xác nhận trong 5–10 giây, hỗ trợ cả tài khoản cá nhân, 50+ ngân hàng. [Data, tier 1–2] [Assumption] VietQR là chuyển khoản từng lần, **không có gia hạn tự động** như thẻ. Hệ quả: ở VN, gói tháng tự gia hạn khó vận hành; gói năm và trọn đời hợp hơn.
- Bộ Công an đề xuất phạt đến 50 triệu đồng việc bán lại tài khoản chia sẻ Netflix, Spotify, YouTube Premium (Tuổi Trẻ, 03/2026). [Data, tier 2]

### Crack và chia sẻ tài khoản

- Một chuỗi sửa laptop cho biết khách dùng phần mềm crack giảm từ ~80% (5 năm trước) xuống **30–40%** năm 2026; người Việt chuyển dần sang trả cho Office, Netflix, Spotify, YouTube Premium nhờ gói rẻ, gói gia đình, giảm giá sinh viên (VnExpress, 22/05/2026). [Data, tier 2, nhưng là số giai thoại từ một doanh nghiệp]
- 65% giới trẻ Việt truy cập nội dung lậu; VN dẫn đầu châu Á–Thái Bình Dương về vi phạm bản quyền nội dung số (CAP/AVIA, 08/2025). [Data, tier 2, ~16 tháng] Thiệt hại ~$348 triệu năm 2022. [Data, tier 2; cờ: dữ liệu 2022]
- 71% người dùng VN nói sẽ trả tiền cho dịch vụ hợp pháp nếu nền tảng lậu bị chặn (Vietnam News/VietnamPlus, 2025). [Data, tier 2]
- [Opinion] Với app desktop local-first, bẻ khoá kiểm tra license là chuyện dễ; Snow Rise nên coi crack là chi phí tất yếu, không đầu tư nhiều vào chống crack, và đặt giá đủ thấp để "trả cho tiện" thắng "đi tìm crack".

---

## Mua một lần vs thuê bao

### Bằng chứng

- **Thuê bao vẫn chiếm phần lớn doanh thu:** mô hình thuê bao tạo 45,4% doanh thu app dù chỉ 4% số app dùng (tổng hợp từ RevenueCat/Airbridge). [Data, tier 3]
- **Trả một lần/trọn đời đang tăng:** từ 6,4% lên 10,3% (2023→2025); 35% app dùng mô hình lai. [Data, tier 3]
- **Hệ số giá trọn đời so với giá năm** (RevenueCat, 12/11/2025): thường 2–12 lần; Moonly 2,1x, Jumpspeak 3,6x, Calm 5x, Waking Up 11,5x. Khuyến nghị: đặt giá trọn đời cao hơn LTV kỳ vọng, nhắm phân khúc cụ thể, cân nhắc bán trọn đời như đợt khuyến mãi có thời hạn. Cảnh báo chính: **trọn đời ăn mất nhóm khách trung thành có LTV cao nhất**. [Data, tier 1]
- **Kinopio (indie, một người):** thêm gói trọn đời năm 2022 vì người dùng liên tục xin; định giá ~3 lần giá năm (theo thời gian giữ chân trung bình), chỉ ~10% khách mới chọn; MRR thuê bao vẫn là nền, trọn đời tạo các đỉnh doanh thu bất thường. Tác giả coi đây là "financial engineering for good". [Data, tier 2 blog chính chủ; cờ: bài không ghi ngày rõ, có thể >18 tháng]
- **TablePlus:** "perpetual license" $99/máy, dùng mãi mãi, kèm 1 năm cập nhật; sau đó gia hạn để nhận bản mới hoặc giữ bản cũ vĩnh viễn, không tự gia hạn. [Data, tier 1]
- **Things 3:** mua một lần, không tier, không Pro, sống được nhiều năm trên Mac. [Data, tier 3]
- **Bear:** Bear 2 (2023) tăng giá chỉ cho khách mới, giữ giá cũ cho khách cũ (blog Bear, tier 1; cờ: 2023); 02/2026 thêm gói rẻ $2,99/tháng (costbench, tier 3).
- **Obsidian:** tăng giá Sync gây phản ứng vì phá "khế ước ngầm" rằng phần cốt lõi không bắt trả định kỳ (remio.ai, tier 3).
- **Subscription fatigue:** >50% người tiêu dùng đã huỷ ít nhất một thuê bao trong 12 tháng; số thuê bao trung bình mỗi hộ giảm 4,1→2,8 (tổng hợp, tier 3). Nhưng khảo sát Chargebee 2025 cho thấy 80% nói "subscription fatigue bị thổi phồng" và vẫn chọn thuê bao vì giá tốt, truy cập liên tục. [Data, tier 2–3, số mâu thuẫn, cần đọc báo cáo gốc]

### Rủi ro của gói trọn đời với Snow Rise

1. [Opinion] **Chi phí liên tục không biến mất:** Snow Rise local-first nên gần như không tốn server, nhưng kết nối Google Calendar (OAuth, xác minh app), ký code Windows, và bảo trì theo bản cập nhật Windows là chi phí định kỳ. Gói trọn đời không có "1 năm cập nhật" sẽ ràng buộc một người bảo trì vô hạn.
2. **Cannibalization:** người dùng trung thành nhất (đối tượng chính của app ritual hằng ngày) là người dễ mua trọn đời nhất. [Data: RevenueCat]
3. [Opinion] **Khó tăng giá về sau:** bài học Obsidian/Bear: đổi điều khoản với người đã trả là tốn uy tín.

### Mô hình lai đề xuất xem xét

- **"Trọn đời có kèm cập nhật lớn có thời hạn" (kiểu TablePlus):** trả một lần, dùng mãi bản đã mua, kèm 1–2 năm cập nhật; sau đó mua gia hạn cập nhật giá thấp. Đây là "sustainable lifetime". [Opinion]
- **Hoặc trọn đời thật, nhưng giá 2,5–3 lần giá năm (kiểu Kinopio)**, mở có thời hạn (early-bird, dịp năm mới/Tết). [Opinion, dựa trên Kinopio + RevenueCat]

---

## Đánh giá WTP và khoảng giá đề xuất cho Snow Rise

### Việt Nam (VND)

| Gói | Đề xuất | Khoảng chấp nhận được | Lý do |
|---|---|---|---|
| Miễn phí | Đủ dùng cho lập kế hoạch ngày và tuần cốt lõi | — | Cạnh tranh với TickTick/Todoist free và Hyperfocus free; người dùng Microsoft To Do quen miễn phí. |
| Pro tháng | **49.000đ** | 39.000–59.000đ | Trùng bậc App Store VN phổ biến (49.000đ), dưới Spotify (59.000đ). Chủ yếu làm mỏ neo giá; ít người chọn vì VietQR không tự gia hạn. [Estimate] |
| Pro năm | **399.000đ** (~33.000đ/tháng) | 349.000–499.000đ | Rẻ hơn rõ so với TickTick VN (639.000đ/năm), tương đương ~$15, ~38% giá năm quốc tế đề xuất, nằm giữa mức "giải trí ~20%" và "năng suất ~50%". [Estimate] |
| Trọn đời | **999.000đ** (early-bird **799.000đ** có thời hạn) | 799.000–1.290.000đ | ~2,5x giá năm (khung Kinopio ~3x, RevenueCat tối thiểu ~2x). Hợp với thanh toán VietQR một lần và tâm lý "mua đứt" của người dùng phần mềm desktop VN. Thấp hơn Microsoft 365 Personal một năm (~1,7–2,1 triệu). [Estimate/Opinion] |

### Quốc tế (USD)

| Gói | Đề xuất | Khoảng | Lý do |
|---|---|---|---|
| Pro tháng | **$5** | $4–6 | Ngang Todoist/TickTick; thấp hơn trung vị RevenueCat ($8). Snow Rise là side project, chưa có thương hiệu để đòi giá Sunsama. [Estimate] |
| Pro năm | **$39** | $35–49 | Gần trung vị năm RevenueCat ($34,80), dưới TickTick ($49,99). [Estimate] |
| Trọn đời | **$99** (early-bird $79) | $79–129 | Ngang Structured ($99,99), TablePlus ($99); ~2,5x giá năm; cao hơn nhóm "mua một lần" thuần ($20–49) vì có Google Calendar, widget, agent. [Estimate] |

### Lý do tổng thể

- [Opinion] Snow Rise không nên cạnh tranh ở mức giá Sunsama ($17–22/tháng): không có đội ngũ, không có thương hiệu, nền tảng Windows ít người trả tiền cho planner hơn Mac.
- [Opinion] Ở VN, **gói năm và trọn đời là sản phẩm chính**, gói tháng là mỏ neo. Ở quốc tế, giữ cả ba nhưng đẩy gói năm.
- [Opinion] Agent AI chạy trên Claude Code của người dùng: không nên tính phí riêng ở bản đầu vì tập người dùng có Claude ở VN rất nhỏ (ước vài chục nghìn); dùng làm điểm khác biệt cho Pro.
- [Assumption] Các mức trên chưa được kiểm bằng thử nghiệm giá. Nên kiểm bằng trang đặt trước (pre-order) hoặc khảo sát Van Westendorp trên 50–100 người dùng mục tiêu trước khi chốt.

---

## Điểm thẩm định thị trường

| Tiêu chí | Đánh giá | Căn cứ |
|---|---|---|
| Nhu cầu tìm kiếm toàn cầu | **Vừa** | Ổn định, có mùa vụ tháng 1; có đột biến do sự kiện Microsoft To Do đến 06/2027. Không có số trực tiếp. |
| Nhu cầu tìm kiếm Việt Nam | **Yếu–Vừa** | Có nội dung tiếng Việt do các hãng đầu tư SEO, nhưng thiên về quản lý công việc nhóm; không có số Trends. |
| Hoạt động cạnh tranh | **Mạnh (đông đúc)** | Nhiều launch planner 2026 (AI, local-first, calm, goals-first); đối thủ miễn phí mạnh (Hyperfocus, TickTick/Todoist free); Todoist, TickTick, Superlist đã nhảy vào giành người dùng Microsoft To Do. Khe trống: Windows-native + tiếng Việt. |
| Chi tiêu (WTP) toàn cầu | **Vừa** | Có người trả $17–34/tháng (Sunsama, Akiflow), nhưng ngách nhỏ (Sunsama ~$1,5M ARR); trung vị Productivity $8/tháng. |
| Chi tiêu (WTP) Việt Nam | **Yếu–Vừa** | Người Việt có trả cho công cụ thấy giá trị rõ (AI, Microsoft 365), crack giảm dần, nhưng không có số cho app năng suất; thanh toán định kỳ khó. |
| **Tổng thể** | **Vừa, nghiêng thận trọng** | Đủ để một side project đạt doanh thu nhỏ (vài trăm đến vài nghìn USD/tháng), khó vượt xa hơn nếu không có kênh phân phối. |

---

## Khoảng trống dữ liệu

1. Chuỗi Google Trends thực cho "daily planner app", "Sunsama", "TickTick", "Microsoft To Do alternative", "time blocking" (toàn cầu) và "app quản lý công việc", "lập kế hoạch", "TickTick", "Notion" (VN). Không lấy được qua WebFetch; nên tự mở trends.google.com để chụp.
2. Tỉ lệ người Việt trả tiền cho app năng suất; doanh thu in-app non-game theo hạng mục Productivity tại VN (báo cáo Adjust VN 2026 bị chặn 429).
3. Xếp hạng Microsoft Store Việt Nam và App Store/Play VN nhóm Productivity.
4. Canva Pro giá VND (trang chặn 403).
5. Paddle có duyệt người bán cá nhân cư trú ở VN và payout về ngân hàng VN không.
6. Lượng tải/đăng ký mà Todoist, TickTick nhận được từ người dùng Microsoft To Do sau 19/11/2026.
7. Doanh thu trọn đời so với thuê bao của Structured, Lunatask (không công bố).
8. Số người dùng Claude Code ở VN (chỉ có số app Claude di động).

---

## Cờ cảnh báo (Flags)

### Cờ đỏ

- **Lemon Squeezy đóng cửa (31/03/2027), và Stripe Managed Payments không nhận doanh nghiệp Việt Nam.** Nếu kế hoạch thanh toán dựa vào Lemon Squeezy thì phải đổi ngay. Lựa chọn còn lại: Paddle (cần xác minh nhận người bán VN), Polar.sh (liệt kê VN), và SePay/PayOS cho khách trong nước.
- **Thanh toán trong nước không có gia hạn tự động.** MoMo/ZaloPay/VNPay không qua Stripe; VietQR là chuyển khoản từng lần. Mô hình "Miễn phí + Pro tháng" ở VN sẽ có churn cơ học cao. [Assumption cần kiểm: MoMo có API trả định kỳ cho doanh nghiệp đăng ký, nhưng có thể không mở cho cá nhân]
- **Đối thủ miễn phí cùng định vị:** Hyperfocus (goals-first, local-first, AI, miễn phí, #2 PH) và các bản free mạnh của TickTick/Todoist làm khó việc thu phí phần cốt lõi.

### Cờ vàng

- Thông điệp "calm / no-guilt" một mình không tạo traction (CapyPlan 6 upvote; PlainList 2 upvote).
- Người dùng Microsoft To Do là cơ hội thật nhưng quen miễn phí và đang bị Todoist, TickTick, Superlist giành bằng công cụ import.
- Ngách daily planner cao cấp nhỏ: người dẫn đầu Sunsama ~$1,5M ARR (dữ liệu 2024).
- Crack phần mềm desktop ở VN vẫn 30–40% (số giai thoại); app local-first dễ bị bẻ khoá.
- Gói trọn đời có rủi ro ăn mất khách trung thành và ràng buộc bảo trì vô hạn cho một người.
- Tập người dùng dùng được agent AI (có Claude) ở VN rất nhỏ (Claude ~470 nghìn MAU, $1,71 triệu doanh thu H1/2026).
- Số liệu tổng hợp về tỉ trọng one-time/lifetime (6,4%→10,3%) và subscription fatigue đến từ bài tier 3, chưa đối chiếu với báo cáo gốc.
- Dữ liệu cũ hơn 18 tháng: thiệt hại vi phạm bản quyền 2022; Sunsama ARR 2024; Bear 2 (2023); bài Kinopio (không rõ ngày).

---

## Nguồn

Tier 1 = trang chính thức/tài liệu bên sở hữu; Tier 2 = báo chí/nền tảng dữ liệu uy tín; Tier 3 = blog, tổng hợp, bên có lợi ích. Ngày truy cập: 06/12/2026.

**Nhu cầu tìm kiếm và sự kiện Microsoft To Do**
- https://www.accio.com/business/daily-planner-trends · tier 3 · nghiên cứu 01/12/2026
- https://blog.google/products-and-platforms/products/search/new-year-new-searches-resolutions-bomb-cyclone-and-coachella/ · tier 1
- https://www.windowslatest.com/2026/11/19/microsoft-is-killing-to-do-and-telling-you-to-choose-another-app/ · tier 2 · 19/11/2026
- https://windowslatest.com/2026/11/22/do-you-actually-hate-your-users-people-are-fed-up-as-microsoft-keeps-killing-apps-they-love-from-mail-to-to-do-and-yours-could-be-next/ · tier 2 · 22/11/2026
- https://www.pcworld.com/article/3294529/microsoft-is-killing-to-do-heres-where-to-move-your-data.html · tier 2 · 11/2026
- https://9to5mac.com/2026/11/19/microsoft-to-do-is-retiring-including-mac-and-ios-apps · tier 2 · 19/11/2026
- https://thenextweb.com/news/microsoft-to-do-retiring-planner-personal-accounts-wunderlist · tier 2 · 11/2026
- https://neowin.net/news/microsoft-is-killing-off-to-do-in-2027-leaving-personal-users-without-a-replacement · tier 2 · 11/2026
- https://betanews.com/article/todoist-launches-new-import-tool-to-help-microsoft-to-do-users/ · tier 2 · 11/2026
- https://clickup.com/blog/microsoft-to-do-alternatives/ · tier 3 · 2026
- https://www.larksuite.com/vi_vn/blog/best-task-management-app · tier 3 · 2026
- https://amis.misa.vn/206881/phan-mem-quan-ly-cong-viec-hieu-qua/ · tier 3 · 2026

**Tín hiệu ra mắt và doanh thu indie**
- https://www.hunted.space/dashboard/hyperfocus-2 · tier 2 · 30/08/2026
- https://www.producthunt.com/products/hyperfocus-2 · tier 2
- https://www.producthunt.com/products/plainlist?launch=plainlist · tier 2 · ~07/2026
- https://www.producthunt.com/products/capybara-daily-planner-capyplan/launches · tier 2 · 11/02/2026
- https://www.producthunt.com/products/minddraft-ai-daily-planner-to-do/launches · tier 2 · 05/02/2026
- https://www.producthunt.com/p/meridian-16/meridian-finished-as-the-1-product-of-the-day-on-product-hunt · tier 2 · 2026
- https://www.producthunt.com/products/workframe · tier 2 · 2026
- https://www.doolpa.com/article/sunsama · tier 3 · (số ARR 2024)
- https://getlatka.com/companies/sunsama · tier 3
- https://www.usecarly.com/blog/did-sunsama-raise-prices/ · tier 3 · 29/09/2026
- https://www.indiehackers.com/post/from-0-to-1k-mrr-in-8-months-bootstrapping-habit-pixel-as-a-solo-dev-53d8687d15 · tier 3 · 2026

**Giá và WTP Việt Nam**
- https://www.spotify.com/vn-en/premium/ · tier 1
- https://vietnamnet.vn/en/cheaper-ad-free-youtube-plan-launches-in-vietnam-2544316.html · tier 2 · 2026
- https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-carriers-bundle-5g-plans-with-digital-subscriptions-5128890.html · tier 2 · 06/10/2026
- https://one.google.com/about/plans?gl=VN&hl=vi · tier 1
- https://www.notion.com/vi/pricing · tier 1
- https://www.microsoft.com/vi-vn/microsoft-365/p/microsoft-365-personal/cfq7ttc0k5bf · tier 1
- https://didongviet.vn/dchannel/microsoft-365-giam-den-600k-di-dong-viet/ · tier 3 · 12/2026
- https://www.finhay.com.vn/chatgpt-plus-gia-bao-nhieu · tier 3
- https://www.glbgpt.com/hub/th/chatgpt-plus-price-in-vietnam/ · tier 3 · 2026
- https://apps.apple.com/vn/app/id966085870 · tier 1 (TickTick, giá VN qua kết quả tìm kiếm)
- https://appsops.store/blog/ios-pricing-emerging-markets-southeast-asia-2026 · tier 3 · 2026 (chỉ đọc qua trích đoạn tìm kiếm; trang không phản hồi)
- https://en.vneconomy.vn/next-challenge-for-vietnams-mobile-app-market.htm · tier 2 · 13/07/2026
- https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-spend-1-7m-on-claude-7-1m-on-chatgpt-5115931.html · tier 2 · 03/09/2026
- https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-users-clock-700-million-hours-on-ai-apps-5105781.html · tier 2 · 08/2026
- https://www.uob.com.sg/asean-insights/articles/acss-2025-vietnam.page · tier 2 · 2025
- https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-turning-away-from-pirated-software-shared-accounts-5076552.html · tier 2 · 22/05/2026
- https://vietnamnet.vn/en/65-of-vietnamese-users-access-pirated-content-industry-at-risk-2428884.html · tier 2 · 05/08/2025
- https://vietnamnews.vn/economy/1722905/content-piracy-threatens-viet-nam-s-digital-economy-despite-user-awareness.html · tier 2 · 2025
- https://news.tuoitre.vn/vietnam-ministry-proposes-fines-for-resale-of-shared-netflix-spotify-accounts-103260324152957908.htm · tier 2 · 03/2026

**Thanh toán**
- https://fungies.io/how-to-accept-payments-in-vietnam-for-saas-ai-games-and-digital-products/ · tier 3 · 27/11/2026
- https://developer.paddle.com/changelog/2024/vietnamese-dong-vnd-supported-currency · tier 1 · 2024
- https://developer.paddle.com/concepts/sell/supported-countries-locales · tier 1
- https://docs.lemonsqueezy.com/help/getting-started/supported-countries · tier 1
- https://devtoolpicks.com/blog/lemon-squeezy-to-stripe-managed-payments-what-you-lose · tier 3 · 2026
- https://polar.sh/docs/merchant-of-record/supported-countries · tier 1
- https://wordpress.org/plugins/sepay-gateway/ · tier 2
- https://apps.odoo.com/apps/modules/18.0/payment_payos · tier 2
- https://gumroad.com/help/article/327-purchasing-power-parity · tier 1
- https://paritydeals.com/ · tier 3
- https://raycast.com/faq · tier 1 (không thấy giá theo vùng, chỉ giảm 50% sinh viên)

**Mua một lần vs thuê bao**
- https://www.revenuecat.com/blog/growth/lifetime-subscriptions · tier 1 · 12/11/2025
- https://pketh.org/lifetime-plans.html · tier 2 · (không rõ ngày, gói thêm từ 2022)
- https://www.tableplus.com/pricing · tier 1
- https://tableplus.com/blog/2019/09/tableplus-pricing-explained.html · tier 1 · 2019 (cờ: cũ, nhưng khớp trang giá hiện tại)
- https://blog.bear.app/2023/04/bear-2-will-have-a-new-price-only-for-new-customers/ · tier 1 · 04/2023 (cờ: cũ)
- https://costbench.com/changelog/bear-plan-added-2026-02/ · tier 3 · 02/2026
- https://www.remio.ai/post/obsidian-s-sync-pricing-hike-triggers-community-backlash · tier 3
- https://www.airbridge.io/en/blog/should-you-offer-a-lifetime-subscription · tier 3
- https://go.chargebee.com/rs/463-NSB-124/images/Chargebee-Global-Consumer-Insights-2025.pdf · tier 2 · 2025 (chưa đọc bản gốc)
- https://www.influencers-time.com/consumer-shift-2026-subscription-fatigue-boosts-one-time-buys/ · tier 3 · 2026
