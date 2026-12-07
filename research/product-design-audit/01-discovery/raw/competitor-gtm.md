# Phân tích Go-to-Market của đối thủ

**Phase:** 3 · Market Research (Wave 2, B3)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình. Cơ cấu kênh traffic của Sunsama, Akiflow, Morgen, Motion lấy từ Similarweb tháng 10/2026 (ước tính của bên thứ ba, tier 2, nhưng cùng một phương pháp nên so sánh chéo được). Giá và trial lấy từ trang chính chủ. Số liệu doanh thu indie phần lớn là tier 3 hoặc do founder tự công bố. Thiếu dữ liệu về creator năng suất người Việt và về GTM của TickTick.

Quy ước nhãn: [Data] số liệu có nguồn · [Estimate] ước tính suy ra từ số liệu · [Assumption] giả định chưa kiểm · [Opinion] nhận định của người viết. Tier nguồn: 1 = chính chủ hoặc dữ liệu đo trực tiếp, 2 = bên thứ ba uy tín hoặc công cụ đo, 3 = blog, Reddit, bài tổng hợp.

---

## Tổng quan nhanh: các nhóm có lượng truy cập web tới từ đâu (Similarweb, tháng 10/2026, mọi thiết bị)

| Domain | Lượt truy cập/tháng | Trực tiếp | Tìm kiếm tự nhiên | Tìm kiếm trả phí | YouTube (tự nhiên) | Mạng xã hội trả phí / Display | Gen AI (ChatGPT…) |
|---|---|---|---|---|---|---|---|
| usemotion.com | 511.885 | 67,8% | 14,5% (+0,9% AI Mode, +0,7% Bing) | 4,1% | 0,9% | 0,6% / 2,8% | — |
| sunsama.com | 361.469 | 58,2% | 12,9% | **9,7%** | 2,1% | — | 1,9% |
| morgen.so | 261.721 | 27,3% | **53,6%** (+2,7% ảnh, +1,6% Brave, +1,3% AI Mode, +0,8% Bing ≈ 60%) | 2,4% | — | — | 1,0% |
| akiflow.com | 175.987 | 49,2% | 21,3% | 6,2% | **5,4%** | 3,1% / 1,3% | 1,6% |

[Data] Nguồn: Similarweb qua Firecrawl/Alexandria, `channels/share`, 10/2026 (tier 2). Lưu ý: "trực tiếp" bao gồm người dùng cũ mở app web, nên lượng truy cập của các app có web app (Sunsama, Motion) bị thổi phồng so với lượng khách mới.

[Opinion] Ba cách đi khác nhau hiện rõ: **Sunsama** trả tiền cho tìm kiếm và creator; **Morgen** sống nhờ SEO nội dung (gần 60% lượng truy cập là tìm kiếm tự nhiên); **Akiflow** dựa vào YouTube và quảng cáo trên mạng xã hội. Không ai trong nhóm này đi bằng cộng đồng mở theo kiểu Obsidian.

---

## Sunsama — GTM

- **Kênh thu hút chính:** creator/ambassador. Theo case study của SARAL, sau 4 năm Sunsama có **600+ ambassador đang hoạt động**, đóng góp "một phần đáng kể doanh thu năm" [Data, tier 3, nguồn là nhà cung cấp công cụ nên có thiên lệch]. SponsorRadar đếm được 40 video YouTube được tài trợ trên 12 kênh, trung bình 3,3 video mỗi creator, tức creator quay lại làm nhiều lần [Data, tier 2, 11/2026].
- **Bước ngoặt:** năm 2021 Sunsama sống chủ yếu nhờ quảng cáo Facebook. Sau iOS 14.5 hiệu quả quảng cáo giảm, doanh thu chững lại vì "phải đấu giá với Notion". Họ chuyển tiền quảng cáo sang khuếch đại truyền miệng sẵn có: người dùng tự chụp màn "Done for the day" để đăng [Data, tier 3].
- **Hoa hồng:** gần **50% giá năm** cho mỗi khách được giới thiệu, đặt cược rằng khách ở lại đủ lâu để có lãi. Có tầng VIP cho 5–7 creator tốt nhất mỗi tháng [Data, tier 3]. Một người có thể quản lý 600 creator bán thời gian (15 giờ/tuần) nhờ công cụ.
- **Phân khúc tìm ra nhờ creator:** cộng đồng ADHD. Một creator mắc ADHD tự nói về Sunsama, sau đó Sunsama hợp tác với kênh "How to ADHD". Đây là phân khúc mà lúc ấy chưa đối thủ nào nhắm tới [Data, tier 3].
- **Cách bán:** tự phục vụ hoàn toàn. Trial 14 ngày, **không cần thẻ**, đủ tính năng, hết trial không tự trừ tiền [Data, tier 1]. Giá $22/tháng hoặc $17/tháng trả năm ($204/năm). Năm 2026 tăng giá lần đầu sau 5 năm [Data, tier 3 (blog Morgen)]. Có gói Enterprise (SSO, SCIM) liên hệ qua email.
- **Giá như công cụ GTM:** "Pricing Manifesto" công khai: không có gói miễn phí vĩnh viễn, không bán trọn đời, giá số tròn, huỷ dễ, "yêu rồi mới trả" [Data, tier 1]. Bản manifesto này chính là nội dung marketing: khách khen trên Twitter vì trial không cần thẻ. Affiliate được tặng trial mở rộng 30 ngày qua link riêng [Data, tier 3].
- **Giới thiệu bạn:** trang trợ giúp ghi tặng 1 tháng miễn phí ($22) cho mỗi người được giới thiệu nâng cấp; blog Morgen (04/2026) ghi $25 tín dụng cho cả hai bên. Hai nguồn lệch nhau [Data, tier 1 và 3].
- **Quảng cáo trả phí:** vẫn chạy. Tìm kiếm trả phí chiếm 9,7% lượng truy cập, cao nhất nhóm. Quảng cáo Meta mới nhất dùng câu chuyện "hỗn loạn → bình tĩnh", trích Wirecutter (NYT) "Best Scheduling Tool" [Data, tier 2–3].
- **Nội dung và mạng xã hội:** YouTube tự nhiên 2,1%, X 1,5%, ChatGPT 1,9% [Data]. Trang chủ đã có đoạn cấu hình **MCP server** (`api.sunsama.com/mcp`) [Data, tier 1].
- **Product Hunt:** #1 Product of the Day ngày 14/03/2018 [Data, tier 2; cờ: dữ liệu >18 tháng].

## Akiflow — GTM

- **Kênh thu hút chính:** YouTube tự nhiên 5,4% (cao nhất nhóm) cộng mạng xã hội trả phí 3,1%, display 1,3%, tìm kiếm trả phí 6,2% [Data, Similarweb 10/2026]. Akiflow là app duy nhất trong nhóm chi tiền đáng kể cho cả ba loại quảng cáo.
- **Product Hunt:** dùng nhiều lần. Akiflow 3.0 đạt #1 ngày và #5 tuần (13/01/2022); đạt #4 ngày 30/06/2026; 1,2K người theo dõi [Data, tier 2]. Bài học: một sản phẩm có thể launch lại trên Product Hunt mỗi khi ra phiên bản lớn.
- **Cách bán:** **không có gói miễn phí**. Trial 7 ngày, **bắt buộc thẻ**, tự gia hạn [Data, tier 3, nhiều nguồn khớp nhau]. Giá $34/tháng hoặc $19/tháng trả năm ($228). Có các gói "Believer" giảm giá nếu cam kết dài hạn. Black Friday giảm 63% [Data, tier 1].
- **Giới thiệu bạn:** cả hai bên nhận $25 tín dụng [Data, tier 1].
- **Rủi ro thương hiệu:** trên Reddit có phàn nàn khó huỷ trial và bị trừ tiền. Morgen khai thác điểm này ngay trong trang so sánh "Morgen vs Akiflow" [Data, tier 3].

## Motion — GTM

- **Chuyển từ B2C sang B2B dẫn dắt bởi sản phẩm cộng với đội sales:** tháng 05/2025 Motion ra gói "AI Employees" cho doanh nghiệp nhỏ. Theo các nguồn thứ cấp, gói này đạt hơn **$10M ARR trong khoảng 4 tháng**, với hơn 10.000 khách doanh nghiệp. Tháng 09/2025 Motion gọi $60M ở mức định giá $550M [Data, tier 2–3: TechCrunch, GetLatka; cờ: >12 tháng]. Đội ngũ giảm từ 67 người (10/2024) xuống khoảng 50 (09/2025).
- **Kênh hiện tại:** 67,8% lượng truy cập là trực tiếp, tìm kiếm tự nhiên 14,5%, trả phí 4,1%, display 2,8% [Data, Similarweb 10/2026]. YouTube chỉ còn 0,9%. Trước đây Motion nổi nhờ YouTuber năng suất, nhưng kênh này đã mờ dần [Opinion; KHOẢNG TRỐNG DỮ LIỆU: không có số lịch sử để so].
- **Cách bán và giá:** Pro AI $19 và Business AI $29 mỗi seat mỗi tháng nếu trả năm (đã kiểm 10–11/2026) [Data, tier 3, nhiều nguồn khớp nhau]. Trang giá không ghi rõ độ dài trial [Data, tier 3]. Trên r/UseMotion có bài tố khách cũ bị tính giá gấp 3 khách mới [Data, tier 3].
- **Ý nghĩa cho Snow Rise:** Motion đã rời phân khúc cá nhân. Họ để lại một khoảng trống ở nhóm người dùng cá nhân thích "AI tự xếp lịch", nhưng cũng cho thấy rằng ở phân khúc cá nhân, tiền không đủ lớn để nuôi một startup gọi vốn mạo hiểm [Opinion].

## Morgen — GTM

- **Kênh thu hút chính: SEO nội dung.** Khoảng 60% lượng truy cập tới từ tìm kiếm tự nhiên, cao nhất nhóm, trong khi tìm kiếm trả phí chỉ 2,4% [Data, Similarweb 10/2026].
- **Kiểu nội dung:** trang "giá của đối thủ" (ví dụ "Sunsama Pricing (2026)"), danh sách "11 best Sunsama alternatives", trang so sánh "Morgen vs Akiflow", và các trang theo phân khúc như "ADHD productivity apps", "aesthetic calendar app". Người viết là nhân viên marketing chuyên về SEO cho startup gọi vốn [Data, tier 1]. Các trang này xếp hạng cho chính từ khoá thương hiệu của đối thủ.
- **Cách bán:** trial 14 ngày **không cần thẻ**, cộng đảm bảo hoàn tiền 30 ngày. Gói Individual $15/tháng trả năm hoặc $30/tháng trả theo tháng [Data, tier 1–2]. Giảm 50% khi trả năm là đòn bẩy chính.
- **Affiliate:** 15% hoa hồng **trọn đời khách**, cookie 45 ngày, trả theo quý [Data, tier 1].
- **Tích hợp:** có Morgen MCP (beta), tích hợp Notion, Todoist, ClickUp, Linear, Obsidian; mỗi tích hợp có một landing page riêng (`/notion-integration`, `/obsidian-integration`…) để lấy SEO [Data, tier 1].

## Todoist (Doist) — GTM

- **Lịch sử kênh:** ra mắt năm 2007 bằng **một dòng trên blog cá nhân** của founder, sau đó gửi lên Digg và Reddit. Không chạy quảng cáo. Thu phí Premium ngay vài tuần đầu để trả tiền server [Data, tier 2: podcast SaaS Club, lời founder; cờ: dữ liệu rất cũ].
- **Quy mô:** tự thân, không có đội sales. ARR >$10M năm 2020 với giá khoảng $5/tháng [Data, tier 2: GetLatka, lời founder; cờ >18 tháng]. Khoảng $20M ARR năm 2024; một nguồn tier 3 ước $20–26,5M ARR giai đoạn 2023–2025 và $100M doanh thu cộng dồn. LTV mỗi khách khoảng $100 (founder ước, 2020).
- **Cách bán:** freemium. Pro $5/tháng trả năm. Giảm **50% cho học sinh, sinh viên và giáo viên** [Data, tier 3]. Chương trình partner (ambassador, affiliate, reseller) qua PartnerStack, hoa hồng tới 25% [Data, tier 1].
- **Kênh hiện tại:** KHOẢNG TRỐNG DỮ LIỆU (không đo Similarweb cho todoist.com để tiết kiệm credit). [Assumption] Phần lớn tới từ thương hiệu, cửa hàng ứng dụng và các bài "best to-do app" trên Zapier, The Verge.

## TickTick — GTM

- **Cách bán:** freemium rất hào phóng (có Pomodoro, theo dõi thói quen, xem lịch). Premium $35,99/năm hoặc $3,99/tháng [Data, tier 3, nhiều nguồn khớp nhau]. Trên Reddit có tin giá $35,99 chỉ là khuyến mãi, giá mới $49,99/năm [Data, tier 3, chưa kiểm].
- **Kênh:** KHOẢNG TRỐNG DỮ LIỆU. Không tìm thấy case study GTM. [Assumption] TickTick tăng trưởng nhờ cửa hàng ứng dụng (ASO), mức giá thấp và việc có mặt trên mọi nền tảng, kể cả Windows. TickTick thường được liệt kê trong các bài "best planner for Windows" (2sync, 2026).
- **Ý nghĩa:** TickTick đặt mức giá tham chiếu thấp nhất cho "planner có trả phí" (khoảng $3/tháng). Người dùng Việt so giá thường neo vào TickTick hoặc gói miễn phí của Notion [Opinion].

## Super Productivity (mã nguồn mở) — GTM

- **Kênh:** GitHub. **24.372 sao, 2.434 fork, 560 người đóng góp**, giấy phép MIT, commit gần nhất 05/12/2026 [Data, tier 1, GitHub API]. Phân phối trên Windows, macOS, Linux, Android, iOS.
- **Doanh thu:** chỉ có GitHub Sponsors. Khoảng 135 sponsor (9 người hiển thị cộng "+126"). Mục tiêu công khai là 500 sponsor hằng tháng để founder làm toàn thời gian, tức hiện chưa đủ sống [Data, tier 1].
- **Bài học:** mã nguồn mở cộng định vị "riêng tư, offline-first" thu hút người dùng rất tốt nhưng chuyển thành tiền rất kém. Đây là một cận dưới cho mô hình miễn phí thuần [Opinion].

## Đối thủ mới nổi cần theo dõi (phát hiện trong lúc nghiên cứu)

- **Musli** (musli.day): planner desktop cho **macOS, Windows, Linux**, đồng bộ hai chiều với Google Calendar, chạy offline, có icon ở khay hệ thống Windows. Bán **$49 một lần**, hoàn tiền trong 14 ngày, thanh toán qua Polar.sh [Data, tier 1, trang cập nhật 21/11/2026]. GTM gần như chỉ dựa vào **SEO trang so sánh**: "Sunsama alternative", "Musli vs Sunsama", tương tự cho Akiflow, Motion, Reclaim, Fantastical, Morgen. Doanh thu: KHOẢNG TRỐNG DỮ LIỆU. **Đây là đối thủ có hình dạng sản phẩm gần Snow Rise nhất** (desktop, Windows, Google Calendar, local-first).
- **Open Sunsama** (opensunsama.com): planner mã nguồn mở, có time blocking, quảng bá là "works with any AI agent". Đã xếp hạng cho "best Sunsama alternatives" và "daily planner for solopreneurs" [Data, tier 1, bài đăng 01/2026, sửa 23/11/2026]. Họ nhắm đúng cách định vị "planner + agent AI" mà Snow Rise định dùng.

---

## Case indie/solo

### Structured (Leo Mehlig, Đức): solo dev, từ một app cho bạn bè tới 15 triệu lượt tải

- **Từ 0 tới người trả tiền đầu tiên:** làm khi đang học khoa học máy tính ở Berlin, ban đầu vì bạn bè lập kế hoạch bằng giấy. Viết bằng SwiftUI, sau đó được App Store **feature lần đầu** [Data, tier 1–2: Apple, X của Structured].
- **Mô hình:** Pro mua **một lần** (về sau có thêm gói thuê bao) [Data, tier 3].
- **Số liệu:** tháng 06/2022 có hơn 2 triệu lượt tải và **gần $900.000 doanh thu**, bản địa hoá gần 30 ngôn ngữ, được Apple chọn vào App Store Foundations Program dành cho dev solo [Data, tier 2–3; cờ >18 tháng]. Năm 2026: hơn 15 triệu lượt tải, 500.000 người dùng Pro (theo website) [Data, tier 3].
- **Bài học cho Snow Rise:** kênh lớn nhất của Structured là **cửa hàng ứng dụng biên tập** (App Store feature) cộng **bản địa hoá**. Trên Windows, kênh tương đương là Microsoft Store, nơi có đội biên tập và các bộ sưu tập, nhưng lượng người tìm app ở đó nhỏ hơn nhiều [Opinion].

### Obsidian: cộng đồng và plugin thay cho marketing

- **Mô hình:** app miễn phí. Tiền tới từ Sync, Publish, **Catalyst** ($25 mua một lần, đổi lấy quyền dùng bản beta sớm, huy hiệu và kênh riêng) và giấy phép Commercial ($50/người/năm). Từ 2025 giấy phép Commercial trở thành **tuỳ chọn** [Data, tier 1].
- **Hệ quả của việc bỏ bắt buộc:** một phân tích trên Reddit ước Obsidian mất 14,5–46% người mua giấy phép Commercial [Data, tier 3, phương pháp chưa kiểm].
- **Kênh:** cộng đồng plugin, forum, Discord. Hệ sinh thái plugin sinh ra nội dung kiểu "Obsidian plugins replaced 4 of my paid apps" (How-To Geek) mà Obsidian không tốn đồng nào [Data, tier 2]. Wave 1 ghi nhận Obsidian khoảng $25M ARR, tự thân.
- **Bài học:** Catalyst cho thấy người dùng sẵn trả tiền một lần **để ủng hộ và để được dùng sớm**, không cần tính năng khoá. Mô hình này hợp với giai đoạn đầu của Snow Rise, trước khi có gói Pro rõ ràng [Opinion].

### Todoist: một dòng trên blog

- Một founder sinh viên, ra mắt bằng một bài blog, Digg, Reddit; thu phí từ tuần đầu. Bị bỏ bê 4 năm mà vẫn còn 200.000 người dùng. Sau khi founder quay lại làm toàn thời gian, chỉ vài tháng doanh thu đã đủ trả lương cho anh ấy [Data, tier 2; cờ: rất cũ]. Founder nói rõ cách này **"bây giờ rất khó lặp lại"**, hiện phải giỏi marketing.

### Musli: case indie desktop đang chạy (2026)

- Desktop, Windows, Google Calendar, $49 một lần, checkout qua Polar.sh. Chiến lược nội dung là 12 trang "X alternative" và "Musli vs X" [Data, tier 1]. MRR: KHOẢNG TRỐNG DỮ LIỆU. Đáng theo dõi như "đối thủ chuẩn" về GTM cho Snow Rise ở thị trường tiếng Anh.

### Build in public: KHOẢNG TRỐNG DỮ LIỆU một phần

- Không tìm được case planner solo 2024–2026 nào công bố MRR công khai theo kiểu build in public. Các case trên Indie Hackers và Starter Story có MRR từ $5,4K (5 tháng, không quảng cáo) tới $14K/tháng thuộc ngành khác (workflow automation, app builder) [Data, tier 3]. Llama Life (planner cho ADHD, founder solo) có câu chuyện founder mạnh nhưng không công bố MRR.

---

## Kênh cho Việt Nam và cộng đồng Claude/MCP

### Việt Nam

- **Cộng đồng Notion Việt Nam** (Facebook group): đạt 10K thành viên chỉ trong 4 tháng đầu (ngày cụ thể: KHOẢNG TRỐNG). Group có bài bán template, thử thách "7 ngày học Notion", vlog dựng hệ thống to-do và time tracking, voucher cho thành viên [Data, tier 3]. Đây là nơi tụ tập đúng tệp "thích tự tổ chức cuộc sống" của Snow Rise.
- **Người bán template Notion và page năng suất cá nhân** (ví dụ một page "Chinh Productivity" chia sẻ "7 bước lập kế hoạch bằng Notion") [Data, tier 3]. Họ là đối tác affiliate tiềm năng tự nhiên vì đã có khán giả tin tưởng.
- **App Việt:** "LockDay", một app nhắc việc của dev Việt hiện danh sách việc lên màn khoá, được page "Thích Quảng Cáo" đăng với tiêu đề "đang viral" [Data, tier 3, không đọc được toàn bài]. Cho thấy kênh **page cộng đồng hoặc page review công nghệ Việt** có thể đẩy một app do dev Việt làm.
- **SEO tiếng Việt:** kết quả tìm "app quản lý công việc cá nhân" bị chiếm bởi bài tổng hợp của các nhà bán phần mềm B2B (1Office, FastWork, Optimi) [Data, tier 3]. [Estimate] Từ khoá kiểu "app lập kế hoạch ngày" hoặc "time blocking là gì" bằng tiếng Việt gần như không có nội dung chất lượng từ chính các app planner. Độ cạnh tranh thấp, nhưng lượng tìm kiếm cũng thấp (KHOẢNG TRỐNG: chưa đo volume).
- **YouTuber năng suất người Việt:** KHOẢNG TRỐNG DỮ LIỆU. Không định danh được kênh cụ thể qua tìm kiếm. Cần nghiên cứu thủ công trên YouTube và TikTok.

### Cộng đồng Claude Code / MCP

- **Quy mô kênh:** 39% trong hơn 15.000 lập trình viên chuyên nghiệp nói đã dùng Claude Code ở chỗ làm (khảo sát JetBrains, 05–07/2026) [Data, tier 2]. Gói npm của Claude Code đạt 562,7 triệu lượt tải (tới 06/10/2026) [Data, tier 3].
- **Thư mục:** Claude Connectors Directory có **1.002 connector và 342 plugin** (22/10/2026). Glama có 108.273 server (22/10) đến 113.204 (31/10). mcpservers.org có hơn 9.800 mục, đăng miễn phí hoặc trả $39. Smithery đóng dịch vụ hosting từ 31/10/2026 [Data, tier 2–3].
- **Điều kiện vào Claude Connectors Directory:** phải là **MCP server từ xa** (HTTPS), nộp qua developer portal, mỗi tool cần `title` và annotation `readOnlyHint`/`destructiveHint` [Data, tier 1]. Snow Rise chạy local-first, nên khó vào mục connector. **Mục plugin của Claude Code** (342 plugin) phù hợp hơn [Estimate].
- **Mức bão hoà:** Glama hơn 100K server, nên đăng chung chung sẽ chìm. Thư mục plugin chính thức (342) còn thưa [Estimate]. Sunsama và Morgen **đã có MCP**, vì vậy "có MCP" không còn là khác biệt. Khác biệt phải là "agent lập kế hoạch chạy trong Claude Code của bạn, dữ liệu nằm trên máy bạn" [Opinion].
- **Reddit r/ClaudeAI:** có các bài tổng hợp plugin được quan tâm (ví dụ "28 official Claude Code plugins…") [Data, tier 3]. Số thành viên: KHOẢNG TRỐNG DỮ LIỆU.

---

## Bản đồ cơ hội kênh

CAC ước tính tính cho mỗi người dùng trả tiền, bằng USD, chỉ tính tiền mặt; thời gian của founder ghi riêng. Tất cả là [Estimate], trừ dòng tìm kiếm trả phí lấy benchmark từ Wave 1.

| Kênh | Mức bão hoà đối thủ | Cơ hội cho Snow Rise | CAC ước tính |
|---|---|---|---|
| SEO/Nội dung (tiếng Anh) | **Cao.** Morgen sống nhờ kênh này; Musli, Open Sunsama, Griply, NotePlan, Bond đều có trang "Sunsama alternatives" | Trung bình. Ngách "**planner for Windows**", "local-first / offline planner", "Claude Code planner" còn mỏng. Đừng cạnh tranh ở "Sunsama alternative" | ~$0 tiền mặt; 4–8 giờ cho mỗi bài; mất 6–12 tháng mới có kết quả |
| SEO/Nội dung (tiếng Việt) | **Thấp.** SERP bị nhà bán phần mềm B2B chiếm | **Cao.** Có thể chiếm từ khoá "lập kế hoạch ngày", "time blocking", "lập kế hoạch tuần" | ~$0; volume nhỏ (chưa đo) |
| Tìm kiếm trả phí | Cao. Sunsama 9,7%, Akiflow 6,2%, Motion 4,1% traffic | **Thấp.** Lỗ theo benchmark | $130–210 (Wave 1) so với LTV $60–100 |
| Mạng xã hội / Cộng đồng (Reddit, X) | Trung bình. Đối thủ chỉ có 1–2% traffic từ X | Trung bình. Bài founder kể chuyện trên r/productivity, r/ADHD, r/Windows; tránh spam | ~$0–10 |
| YouTube / creator | **Cao** với tiếng Anh. Sunsama có 600+ ambassador, hoa hồng khoảng 50% giá năm | Thấp với tiếng Anh vì không trả nổi mức hoa hồng của Sunsama. **Trung bình–cao với creator Việt nhỏ** (micro-creator Notion/năng suất) | Tiếng Anh: khoảng $80–100 (theo mức của Sunsama). Creator Việt: khoảng $5–20 nếu trả bằng affiliate |
| Product Hunt / launch | Trung bình. Akiflow launch nhiều lần | Trung bình. Một lần launch có thể đưa được vài trăm tới vài nghìn lượt truy cập; Windows-first và agent Claude là góc mới. Có thể launch lại mỗi bản lớn | ~$0; tốn công chuẩn bị 1–2 tuần |
| Microsoft Store | **Thấp.** Sunsama, Akiflow, Motion không coi đây là kênh chính; app trong Store chủ yếu là app nhỏ | Trung bình. Miễn phí đăng ký, giữ 100% nếu tự thanh toán; người tìm "daily planner" trong Store ít nhưng ít cạnh tranh; có cơ hội được biên tập chọn (giống Structured trên App Store) | ~$0 |
| Thư mục MCP / Claude | Glama bão hoà (>100K); thư mục plugin Claude Code còn thưa (342) | **Cao cho tệp sớm.** Đúng người dùng Claude Code. Là kênh ngách mà các đối thủ calm planner chưa đứng ở vị trí plugin | ~$0 ($39 nếu muốn badge mcpservers.org) |
| Cộng đồng Việt (Notion VN, group năng suất, page công nghệ) | **Rất thấp.** Không đối thủ quốc tế nào bản địa hoá tiếng Việt | **Cao nhất.** Tiếng Việt trước là lợi thế độc quyền | ~$0–5 |
| Outbound | Motion dùng cho B2B | **Không phù hợp.** B2C với giá vài USD | Rất cao, bỏ qua |
| Đối tác (template seller, tích hợp) | Morgen có landing page cho từng tích hợp; Todoist có reseller | Trung bình. Người bán template Notion Việt; các trang tích hợp Google Calendar | Hoa hồng 20–30% doanh thu |
| PLG (referral, thứ người dùng muốn khoe) | Trung bình. Sunsama dùng màn "Done for the day"; Sunsama, Akiflow tặng tín dụng khi giới thiệu | **Cao.** Thiết kế một màn "khoe được" (kết tuần, kết ngày) và tặng 1 tháng Pro khi giới thiệu | Bằng giá trị 1 tháng Pro |

---

## Điểm rút ra chính

**Cái gì hiệu quả**
1. **Truyền miệng được khuếch đại bằng creator** (Sunsama) thắng sau khi quảng cáo Meta mất hiệu quả. Nhưng nó cần biên lợi nhuận lớn để trả khoảng 50% giá năm. Snow Rise không có biên đó ở thị trường tiếng Anh [Opinion dựa trên Data].
2. **SEO trang so sánh và trang giá của đối thủ** (Morgen) mang lại khoảng 60% lượng truy cập với chi phí quảng cáo gần 0. Chiến thuật này đã bị sao chép tràn lan (Musli, Open Sunsama, Griply, NotePlan), nên từ khoá "Sunsama alternative" đã đỏ [Data, Estimate].
3. **Trial không cần thẻ cộng chính sách giá minh bạch** (Sunsama, Morgen) tự nó đã là nội dung marketing. Ngược lại, trial bắt buộc thẻ của Akiflow bị đối thủ lấy làm điểm tấn công [Data].
4. **Kênh cửa hàng biên tập cộng bản địa hoá** (Structured) là đường đi của solo dev tới quy mô lớn [Data].
5. **Phân khúc tìm ra nhờ creator** (ADHD) thường giá trị hơn phân khúc định sẵn. Câu chuyện "calm, không tội lỗi" của Snow Rise rất hợp với tệp ADHD và tệp burnout [Opinion].

**Kênh chưa khai thác**
- **Tiếng Việt:** không đối thủ nào có mặt. Cộng đồng Notion VN và người bán template là kênh sẵn có.
- **Plugin cho Claude Code:** chưa calm planner nào định vị là "agent lập kế hoạch chạy trong Claude Code". Sunsama và Morgen mới dừng ở một MCP server từ xa.
- **Microsoft Store và "planner cho Windows":** đối thủ đều là app web đóng gói (Electron) và không đầu tư cho Store.

**Thắng ở đâu với ngân sách gần 0** [Opinion]
- Thứ tự gợi ý: (1) cộng đồng Việt và SEO tiếng Việt → (2) plugin Claude Code cùng các thư mục MCP, kèm bài trên r/ClaudeAI → (3) Microsoft Store cộng các trang SEO tiếng Anh ở ngách "Windows / local-first / Claude Code" → (4) Product Hunt khi có bản tiếng Anh ổn định.
- Dùng **giá làm nội dung** theo kiểu manifesto của Sunsama, viết bằng ngôn ngữ "calm": không bẫy thẻ, huỷ một chạm, không thông báo gây tội lỗi.
- Cân nhắc **gói "ủng hộ sớm" mua một lần** kiểu Catalyst hoặc Musli thay cho gói Pro thuê bao ngay từ đầu. Tệp indie desktop đang ưa trả một lần (Musli $49), còn người dùng Việt nhạy cảm với thuê bao bằng USD [Assumption].
- Thiết kế **một màn "khoe được"** (ví dụ tổng kết tuần) làm động cơ truyền miệng, như màn "Done for the day" của Sunsama.

---

## Khoảng trống dữ liệu

- Similarweb cho todoist.com, ticktick.com, super-productivity.com, musli.day: chưa đo (tốn credit).
- Doanh thu hoặc MRR của Musli, Open Sunsama, Llama Life: không công khai.
- Case planner solo build in public 2024–2026 có MRR công khai: không tìm thấy.
- Danh sách và quy mô YouTuber hoặc TikToker năng suất người Việt: chưa định danh.
- Quy mô các group năng suất Việt hiện tại (Notion Việt Nam: chỉ biết mốc 10K thành viên lúc 4 tháng tuổi, không có ngày).
- Volume từ khoá tiếng Việt ("app lập kế hoạch", "time blocking") và tiếng Anh ("daily planner app windows"): chưa đo bằng DataForSEO hoặc Moz.
- Số thành viên r/ClaudeAI; lượng cài trung bình của một plugin Claude Code.
- Độ dài trial hiện tại của Motion; chương trình affiliate hiện tại của Akiflow và Motion.
- Quảng cáo đang chạy (Meta Ad Library, Google Ads Transparency) của Akiflow và Motion: chưa xem trực tiếp.
- Lượng người dùng thật tìm "planner" trong Microsoft Store.

## Cờ cảnh báo (Flags)

**Cờ đỏ**
- **Musli** là đối thủ trực diện mới (desktop Windows, Google Calendar, offline, $49 một lần), đã có sẵn bộ trang SEO so sánh tiếng Anh từ 11/2026. Snow Rise cần một khác biệt rõ ngoài "desktop + Google Calendar", ví dụ tiếng Việt, agent Claude Code, tinh thần không tội lỗi.
- **Open Sunsama** đã chiếm định vị "planner chạy với mọi agent AI", lại là mã nguồn mở và miễn phí. Sunsama và Morgen đã có MCP. Lợi thế "có agent AI" của Snow Rise đang bị thu hẹp nhanh.
- **Quảng cáo trả phí lỗ** theo benchmark (CAC $130–210 so với LTV $60–100). Ngay cả Sunsama cũng phải rời bỏ Meta sau iOS 14.5. Không nên dựa vào kênh này.

**Cờ vàng**
- Số liệu của Sunsama về ambassador lấy từ case study của nhà cung cấp công cụ (SARAL), có thiên lệch bán hàng.
- Số liệu Todoist (2020) và Structured (2022) đã hơn 18 tháng; số Product Hunt của Sunsama là từ 2018.
- Similarweb có độ chính xác thấp với site dưới 5K người dùng mỗi tháng, và "trực tiếp" bao gồm người dùng app web hiện có.
- Kênh Claude Code giới hạn trong tệp lập trình viên hoặc người rành công nghệ, có thể lệch so với persona "calm productivity" phổ thông.
- Tệp tiếng Việt trả tiền thấp: giá Pro phải neo theo TickTick (khoảng $3/tháng) hoặc thấp hơn, nên LTV nhỏ và mọi kênh có CAC tiền mặt khó có lãi.
- Bỏ bắt buộc giấy phép Commercial khiến Obsidian có thể mất 14,5–46% người mua. Doanh thu kiểu "ủng hộ tự nguyện" thì bấp bênh.

## Nguồn

| # | URL | Tier | Ngày truy cập / ngày dữ liệu |
|---|---|---|---|
| 1 | Similarweb `channels/share` cho sunsama.com, akiflow.com, morgen.so, usemotion.com (qua Firecrawl Alexandria) — https://www.similarweb.com | 2 | Dữ liệu 10/2026; truy cập 06/12/2026 |
| 2 | https://www.getsaral.com/customer-stories/sunsama | 3 (nhà cung cấp) | 06/12/2026 (bài khoảng 06/2025) |
| 3 | https://sponsorradar.com/brands/sunsama | 2 | 06/12/2026 (dữ liệu 11/2026) |
| 4 | https://runneth.com/library/sunsama | 3 | 06/12/2026 |
| 5 | https://help.sunsama.com/docs/billing/overview/referral-program/ | 1 | 06/12/2026 |
| 6 | https://help.sunsama.com/docs/billing/overview/ | 1 | 06/12/2026 |
| 7 | https://www.sunsama.com/pricing | 1 | 06/12/2026 |
| 8 | https://www.sunsama.com/ | 1 | 06/12/2026 |
| 9 | https://dhruvirzala.com/sunsama-discount-code/ | 3 | 06/12/2026 |
| 10 | https://www.lindy.ai/blog/akiflow-pricing | 3 | 06/12/2026 |
| 11 | https://akiflow.com/pricing | 1 | 06/12/2026 |
| 12 | https://product.akiflow.com/help/articles/2105844-referrals | 1 | 06/12/2026 |
| 13 | https://www.producthunt.com/products/akiflow | 2 | 06/12/2026 |
| 14 | https://www.reddit.com/r/ProductivityApps/comments/1b3jmu7/definitive_answer_akiflow_is_the_best_todo_list/ | 3 | 06/12/2026 |
| 15 | https://www.morgen.so/morgen-vs-akiflow | 1 (bên có lợi ích) | 06/12/2026 |
| 16 | https://getlatka.com/blog/motion-revenue-valuation | 2 | 06/12/2026 (dữ liệu 09/2025) |
| 17 | https://ai-founder-atlas.pages.dev/cases/motion/ | 3 | 06/12/2026 |
| 18 | https://yespress.io/harry-qi | 3 | 06/12/2026 |
| 19 | https://www.taskade.com/blog/ai-schedule-generators | 3 | 06/12/2026 (giá kiểm 07/11/2026) |
| 20 | https://www.reddit.com/r/UseMotion/comments/1p94uxr/beware_motion_is_charging_existing_customers_3x/ | 3 | 06/12/2026 |
| 21 | https://www.morgen.so/blog-posts/sunsama-pricing | 1 (Morgen) / 3 (về Sunsama) | 06/12/2026 (bài 06/04/2026) |
| 22 | https://www.morgen.so/affiliate-program | 1 | 06/12/2026 |
| 23 | https://saasclub.io/podcast/amir-salihefendic-doist-part1/ | 2 | 06/12/2026 (phỏng vấn cũ, >18 tháng) |
| 24 | https://getlatka.com/blog/doist-arr | 2 | 06/12/2026 (dữ liệu 2020–2024) |
| 25 | https://www.operatorbook.dev/stories/todoist-revenue-100m-number-founder-calls-boring | 3 | 06/12/2026 |
| 26 | https://www.todoist.com/help/account-and-billing/plans/todoist-partner-programs-t8t2hZ0Z | 1 | 06/12/2026 |
| 27 | https://lifestack.ai/blog/ticktick-pricing | 3 | 06/12/2026 |
| 28 | https://www.reddit.com/r/ticktick/comments/1vhfp2s/ticktick_price_increase_soon/ | 3 | 06/12/2026 |
| 29 | https://github.com/super-productivity/super-productivity (GitHub API qua Alexandria) | 1 | 06/12/2026 |
| 30 | https://github.com/sponsors/johannesjo | 1 | 06/12/2026 |
| 31 | https://musli.day/morgen-alternative | 1 | 06/12/2026 (trang cập nhật 21/11/2026) |
| 32 | https://opensunsama.com/blog/best-sunsama-alternatives | 1 (bên có lợi ích) | 06/12/2026 (sửa 23/11/2026) |
| 33 | https://indiemakerlist.com/p/leo-mehlig/ | 3 | 06/12/2026 |
| 34 | https://apps.apple.com/ca/iphone/story/id1596158592 | 1 | 06/12/2026 |
| 35 | https://obsidian.md/pricing | 1 | 06/12/2026 |
| 36 | https://academy.techpresso.co/reviews/is-obsidian-worth-it | 3 | 06/12/2026 |
| 37 | https://www.reddit.com/r/ObsidianMD/comments/1shm3ym/1_year_later_data_on_how_making_commercial_use/ | 3 | 06/12/2026 |
| 38 | https://www.producthunt.com/products/sunsama/alternatives | 2 | 06/12/2026 |
| 39 | https://griply.app/compare/sunsama-alternatives | 3 | 06/12/2026 |
| 40 | https://2sync.com/blog/best-planner-apps | 3 | 06/12/2026 |
| 41 | https://zapier.com/blog/best-windows-to-do-list-apps/ | 2 | 06/12/2026 |
| 42 | https://www.facebook.com/groups/notionvietnamcommunity/ | 3 | 06/12/2026 |
| 43 | https://www.facebook.com/groups/notionvietnamcommunity/posts/1535838673474756/ | 3 | 06/12/2026 (ngày bài: không rõ) |
| 44 | https://www.facebook.com/thichquangcao/posts/1624745915689235/ (LockDay) | 3 | 06/12/2026 (chỉ đọc được đoạn trích) |
| 45 | https://1office.vn/ung-dung-quan-ly-cong-viec-ca-nhan | 3 | 06/12/2026 |
| 46 | https://claude.com/docs/connectors/building/submission | 1 | 06/12/2026 |
| 47 | https://fastero.com/blog/mcp-registry | 3 | 06/12/2026 (dữ liệu 22/10/2026) |
| 48 | https://www.apideck.com/blog/mcp-server-directories | 3 | 06/12/2026 (dữ liệu 31/10/2026) |
| 49 | https://linklyhq.com/blog/mcp-server-directories | 3 | 06/12/2026 |
| 50 | https://www.gradually.ai/en/claude-code-statistics/ | 3 (trích JetBrains, tier 2) | 06/12/2026 |
| 51 | https://www.reddit.com/r/ClaudeAI/comments/1r4tk3u/there_are_28_official_claude_code_plugins_most/ | 3 | 06/12/2026 |
