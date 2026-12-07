# Phân tích kênh phân phối

**Phase:** 3 · Market Research (Wave 4, D1)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình. Thông tin về nền tảng (Microsoft Store, winget, thư mục plugin Claude, việc Microsoft To Do bị khai tử) lấy từ nguồn Tier 1–2 và khá chắc. Không có số lượng tìm kiếm thật cho từ khoá nào: chỉ có dữ liệu Google autocomplete (cho biết nhu cầu có tồn tại, không cho biết bao nhiêu). Số liệu về cộng đồng, creator và quảng cáo phần lớn là Tier 3.

> Quy ước nhãn: [Data] có nguồn · [Estimate] ước tính có lập luận · [Assumption] giả định chưa kiểm · [Opinion] nhận định của người nghiên cứu.
> Bản này kế thừa wave trước (GTM đối thủ, kênh chưa ai chiếm, quảng cáo trả phí lỗ) và không làm lại các phần đó.

---

## Phát hiện mới quan trọng nhất (đọc trước)

1. **Microsoft To Do bị khai tử đã được công bố chính thức ngày 18/11/2026**, áp dụng trên mọi nền tảng từ 30/06/2027. Người dùng tài khoản cá nhân được bảo "hãy chọn một app quản lý công việc khác". Microsoft không đưa phương án thay thế nào cho họ, và dữ liệu xuất ra không nhập được vào Planner hay app khác [Data, Tier 2: Windows Latest, PCWorld]. Todoist đã mở công cụ nhập từ To Do miễn phí cho mọi gói [Data, Tier 1: Todoist Help; Tier 2: BetaNews]. **Cửa sổ thời gian còn khoảng 7 tháng**, nghĩa là kênh "thay thế Microsoft To Do" có hạn dùng.
2. **Google autocomplete tiếng Việt có gợi ý "microsoft to do tiếng việt"**, "app to do list trên máy tính", "app to do list windows" và "phần mềm nhắc việc trên màn hình desktop" [Data, Tier 1: autocomplete chạy ngày 06/12/2026]. Như vậy có người Việt dùng To Do trên Windows đang tìm kiếm, mà chưa thấy bài tiếng Việt nào về việc To Do bị khai tử [Estimate].
3. **Thư mục plugin chính thức của Claude nhận cả MCP server local** (repo GitHub đóng gói MCP và skill). Cổng nộp bài GA từ 25/09/2026, chỉ dành cho người dùng gói Claude trả phí, việc được đưa vào thư mục chính thức do Anthropic quyết định [Data, Tier 1]. Điều này **sửa lại** kết luận của wave trước ("thư mục connector cần MCP remote"): connector cần remote, còn plugin thì không.
4. **Microsoft Store miễn phí đăng ký cho nhà phát triển cá nhân** (từ giữa năm 2025), có khoảng 250 triệu người dùng hằng tháng, nhận app Win32/MSIX, và có App Campaigns (quảng cáo trả phí, đang open beta) [Data, Tier 1: Windows Developer Blog 19/05/2025].

---

## Xếp hạng kênh (cho startup bootstrap một người)

### Tier 1: Tác động cao, chi phí thấp

#### 1. SEO tiếng Việt + bài "Microsoft To Do bị khai tử: chuyển sang đâu?"
- **Vì sao hợp:** Kết quả tìm kiếm tiếng Việt cho nhóm từ "app quản lý công việc cá nhân" đang do blog dịch máy của Lark và ClickUp chiếm, nội dung thiên về quản lý nhóm [Data, Tier 1: SERP ngày 06/12/2026]. Các từ ngách gắn với Windows ("phần mềm nhắc việc trên máy tính bằng tiếng việt", "trên màn hình desktop", "trên pc") khớp đúng với widget và app native của Snow Rise. Sự kiện To Do bị khai tử tạo ra một đợt nhu cầu mới mà SERP tiếng Việt chưa có câu trả lời [Estimate].
- **Độ phủ ước tính:** Không có số lượng tìm kiếm. Định tính: nhóm "app lập kế hoạch cá nhân" có ít nhất 10 biến thể autocomplete, cho thấy nhu cầu ở mức trung bình. Nhóm "nhắc việc trên máy tính" và "to do list windows" là ngách nhỏ nhưng ý định cao [Estimate].
- **CAC ước tính:** Gần 0 đồng tiền mặt. Chi phí thật là thời gian của founder, khoảng 4–6 giờ cho một bài trụ cột [Estimate].
- **Thời gian tới kết quả đầu:** 2–4 tháng cho từ khoá ngách độ khó thấp, 6+ tháng cho từ khoá chung [Estimate, theo kinh nghiệm SEO phổ biến; không có nguồn cho thị trường VN].
- **Cách bắt đầu:** (1) Landing page tiếng Việt có trang "Thay thế Microsoft To Do" và hướng dẫn chuyển dữ liệu. (2) Ba bài trụ cột: "Microsoft To Do bị khai tử 30/06/2027: chuyển sang đâu, giữ dữ liệu thế nào", "Phần mềm nhắc việc trên máy tính bằng tiếng Việt", "Cách lập kế hoạch tuần cho bản thân (không tạo cảm giác tội lỗi)". (3) Cân nhắc làm tính năng nhập file xuất từ To Do. Đây vừa là tính năng vừa là nội dung SEO [Opinion].

#### 2. Microsoft Store + winget (kênh có sẵn trên Windows)
- **Vì sao hợp:** Persona dùng Windows. Store miễn phí đăng ký cho cá nhân, nhận app Win32/MSIX, và theo tài liệu cũ của Microsoft thì app đóng gói MSIX được lưu trữ và ký số miễn phí [Data, Tier 1]. Việc ký số qua Store giúp né cảnh báo SmartScreen, vốn là rào cản lớn cho app indie trên Windows [Estimate]. Khi người dùng To Do đi tìm thay thế trong Store, Snow Rise có thể xuất hiện ở đó [Assumption].
- **Độ phủ ước tính:** Store có khoảng 250 triệu người dùng hằng tháng trên toàn cầu [Data]. Không có số riêng cho Việt Nam (KHOẢNG TRỐNG DỮ LIỆU).
- **CAC ước tính:** 0 đồng nếu chỉ đưa app lên. Store có thể thu phí phần trăm nếu bán qua Store; chưa kiểm mức phí áp dụng cho app này [Assumption].
- **Thời gian tới kết quả đầu:** 1–2 tuần để duyệt app, lượng tải tự nhiên từ tìm kiếm trong Store tới ngay nhưng nhỏ [Estimate].
- **Cách bắt đầu:** Đóng gói MSIX (Tauri hỗ trợ build ra MSI/NSIS, còn MSIX cần kiểm thêm: KHOẢNG TRỐNG), làm đủ bộ ảnh và artwork Store (đây là điều kiện để được cân nhắc đưa lên mục nổi bật [Data, Tier 1]), viết tên và mô tả tiếng Việt có từ khoá "lập kế hoạch", "nhắc việc", "to do". Song song nộp manifest lên `microsoft/winget-pkgs` bằng `wingetcreate new` (miễn phí, kiểm tự động rồi người duyệt) [Data, Tier 1].

#### 3. Group Facebook năng suất/Notion Việt Nam (đăng bài kiểu build-in-public, không quảng cáo)
- **Vì sao hợp:** Group "Notion Việt Nam" có hơn 84.000 thành viên (số từ năm 2021, nay có thể lớn hơn) [Data, Tier 3]. Đây đúng là tệp knowledge worker trẻ thích công cụ. Người Việt khám phá công cụ qua group và bạn bè (wave trước).
- **Độ phủ ước tính:** Một bài có giá trị (ví dụ "mình bỏ Notion để lập kế hoạch ngày vì…" kèm ảnh chụp) có thể đạt vài trăm đến vài nghìn lượt tiếp cận trong group lớn [Estimate].
- **CAC ước tính:** 0 đồng tiền mặt. Rủi ro là bị admin xoá bài hoặc chặn [Assumption].
- **Thời gian tới kết quả đầu:** Ngay tuần đầu (beta tester), nhưng không lặp lại nhiều lần được [Estimate].
- **Cách bắt đầu:** Đọc nội quy từng group (chưa đọc được nội quy cụ thể: KHOẢNG TRỐNG). Xin admin cho phép đăng bài "tìm 30 người dùng thử app lập kế hoạch tiếng Việt trên Windows". Trả công beta tester bằng bản trọn đời. Không đăng link bán hàng.

#### 4. Video ngắn tự quay (TikTok / YouTube Shorts / Reels) bằng tài khoản founder
- **Vì sao hợp:** 39% người Việt thường xem video review (wave trước). Creator năng suất tiếng Việt còn nhỏ: tài khoản lớn nhất tìm được là `notion.hung` với khoảng 11.500 follower [Data, Tier 3]. Nghĩa là chủ đề "lập kế hoạch ngày trên máy tính" bằng tiếng Việt ít cạnh tranh [Estimate].
- **Độ phủ ước tính:** Biến động rất lớn, mỗi video từ vài trăm tới hàng chục nghìn lượt xem [Estimate].
- **CAC ước tính:** 0 đồng. Tốn khoảng 1–2 giờ cho mỗi video quay màn hình [Estimate].
- **Thời gian tới kết quả đầu:** 4–8 tuần đăng đều (3 video/tuần) mới biết định dạng nào hợp [Estimate].
- **Cách bắt đầu:** Định dạng "lập kế hoạch tuần trong 60 giây", "mục tiêu đứng đầu ngày", "widget trên desktop Windows", "To Do bị khai tử, mình chuyển sang…". Tái dùng cùng một video cho cả ba nền tảng.

### Tier 2: Tác động vừa, chi phí vừa

#### 5. Micro-creator năng suất và người bán template Notion Việt Nam (affiliate + bản trọn đời)
- **Vì sao hợp:** Sunsama sống nhờ hơn 600 ambassador (wave trước). Ở Việt Nam không có creator lớn trong ngách này, nhưng có một lớp creator template Notion: Annie Hoang (career coach, đã giúp hơn 600 học viên), Huy Hoang (Notionking, có kênh YouTube), "Một đám mây" (template năng suất, có Facebook/Instagram/YouTube/TikTok), QuocHuyCreator, Thao [Data, Tier 1: trang creator trên notion.com]. Thêm TikTok `notion.hung` (khoảng 11.500 follower) [Data, Tier 3].
- **Mức hoa hồng tham chiếu:** Sunsama trả 100 USD mỗi khách nâng cấp, cookie 90 ngày, trả một lần [Data, Tier 3: aggregator]. Todoist trả tối đa 25% trong 12 kỳ thanh toán, cookie 90 ngày [Data, Tier 3]. Morgen có trang tài nguyên cho affiliate [Data, Tier 1].
- **Đề xuất:** 30–40% doanh thu năm đầu, hoặc 300.000đ cho mỗi bản trọn đời bán qua link [Opinion]. Với giá 399.000đ/năm thì mỗi khách mang về 120.000–160.000đ cho creator. Mức này nhỏ, nên phải kèm tặng bản trọn đời và nội dung dựng sẵn cho họ [Estimate].
- **CAC ước tính:** Bằng đúng mức hoa hồng, chỉ trả khi có doanh thu.
- **Thời gian tới kết quả đầu:** 1–2 tháng sau khi liên hệ [Estimate].
- **Cách bắt đầu:** Danh sách 10–15 creator, gửi tin nhắn kèm bản trọn đời miễn phí, không yêu cầu đăng bài. Hệ thống affiliate tối thiểu: mã giảm giá riêng cho từng người, đối soát bằng tay.

#### 6. Plugin Claude Code (thư mục chính thức + marketplace tự host)
- **Vì sao hợp:** Agent AI của Snow Rise chạy qua MCP local, và thư mục plugin nhận MCP local [Data, Tier 1]. Trang plugin có số liệu cài đặt và lượt xem listing [Data, Tier 1]. Người dùng cũng cài được thẳng từ repo GitHub bằng `/plugin install <tên> --marketplace <owner>/<repo>` [Data, Tier 1], nên không cần chờ duyệt mới phân phối được.
- **Độ phủ ước tính:** Wave trước ghi nhận thư mục chính thức có 342 plugin, tức mật độ cạnh tranh thấp. Nhưng tệp người dùng là lập trình viên nói tiếng Anh, lệch với persona VN chính [Estimate].
- **CAC ước tính:** 0 đồng. Cần gói Claude trả phí để nộp bài [Data].
- **Thời gian tới kết quả đầu:** Vài tuần duyệt (không có SLA công khai: KHOẢNG TRỐNG).
- **Cách bắt đầu:** Repo `snow-rise-claude-plugin` gồm MCP server và vài skill ("lập kế hoạch tuần với Snow Rise"), nộp tại `claude.ai/directory/manage`. Nếu bị từ chối thì vẫn phân phối qua marketplace tự host.

#### 7. AlternativeTo (tiếng Anh)
- **Vì sao hợp:** Trang Microsoft To Do trên AlternativeTo liệt kê 410 app thay thế, cập nhật ngày 21/11/2026 (ngay sau thông báo khai tử) [Data, Tier 3]. App indie như Super Productivity (376 like) hay Lunatask (51 like) vẫn đứng top [Data], nghĩa là lượt bình chọn từ cộng đồng đủ để lên.
- **CAC:** 0 đồng. **Thời gian:** 1–2 tuần để listing được duyệt [Estimate].
- **Cách bắt đầu:** Tạo listing, đánh dấu là thay thế cho Microsoft To Do, Sunsama, Akiflow, Morgen. Nhờ beta tester bấm like.

#### 8. Reddit (tiếng Anh): r/productivity, r/ClaudeAI, r/ClaudeCode, r/windowsapps
- **Vì sao hợp:** r/productivity có khoảng 4 triệu thành viên [Data, Tier 3]. r/ClaudeAI có khoảng 1,3 triệu thành viên, sidebar cho phép "giới thiệu dự án theo cách giúp người khác học hỏi" [Data, Tier 3]. r/windowsapps [Assumption: chưa kiểm nội quy].
- **Nội quy:** Chưa đọc trực tiếp được (Reddit chặn công cụ fetch: KHOẢNG TRỐNG). Thông lệ chung: nhiều sub chỉ cho tự quảng bá trong thread riêng hoặc ngày riêng, bài cần kể chuyện chứ không chào hàng [Data, Tier 3: Indie Hackers]. Có trường hợp tác giả bị cấm khỏi r/ClaudeAI vì tự quảng bá [Data, Tier 3].
- **CAC:** 0 đồng. **Thời gian:** Có kết quả ngay khi đăng, nhưng mỗi sub dùng được 1–2 lần.

### Tier 3: Đặt cược dài hạn

#### 9. SEO tiếng Anh ngách: "Microsoft To Do alternative for Windows", "daily planner app for Windows"
- Autocomplete tiếng Anh có "microsoft to do alternative free / reddit / open source", "daily planner app for windows free", "time blocking app for pc" [Data, Tier 1]. Hai cụm "local first planner" và "offline planner app windows" **không có gợi ý nào**, tức lượng tìm rất thấp [Data]. Nghĩa là "local-first" là điểm khác biệt để dùng trong bài viết, không phải từ khoá để nhắm.
- Từ khoá "Microsoft To Do alternative" đang bị chiếm bởi báo lớn (PCWorld, Windows Central, Neowin…) và Todoist [Data, Tier 2]. Độ khó cao [Estimate]. Đặt cược dài hạn khi ra bản tiếng Anh.

#### 10. Thư mục MCP (mcp.so, Smithery, Glama)
- mcp.so có hơn 20.000 server, Smithery hơn 6.000 [Data, Tier 3]. Glama lấy từ repo GitHub, mcp.so nhận bài qua GitHub issue, Smithery thiên về server hosted [Data, Tier 3]. Tệp người xem là dev đi tìm server chứ không phải người mua app lập kế hoạch. MCP của Snow Rise cũng cần cài app mới chạy. Giá trị chính là backlink và độ nhận diện [Opinion].

#### 11. Product Hunt
- Kết quả của indie năm 2026 không ổn định: có người được 21 điểm và 0 khách trả phí, có người được 400 lượt đăng ký nhưng chỉ 1 khách trả phí. Lượng truy cập tăng vọt rồi không cộng dồn [Data, Tier 3: Indie Hackers, dev.to]. Chỉ dùng một lần khi ra bản tiếng Anh, sau khi đã có nhóm người ủng hộ [Opinion].

#### 12. Danh sách awesome-tauri và cộng đồng Tauri
- `tauri-apps/awesome-tauri` có khoảng 3.600 sao, 419 mục, nhận app qua pull request [Data, Tier 3]. Lượng truy cập nhỏ, đổi lại được backlink và uy tín với dev. Chi phí 30 phút [Estimate].

#### 13. Spiderum (bài dài tiếng Việt)
- Hợp với kiểu câu chuyện "vì sao lập kế hoạch không nên gây tội lỗi". Chưa tìm được nội quy về giới thiệu sản phẩm (KHOẢNG TRỐNG). Nên viết thành bài suy ngẫm, chỉ nhắc app ở cuối [Opinion].

### Kênh nên tránh (và vì sao)

| Kênh | Vì sao tránh |
|---|---|
| Google Ads / Facebook Ads / TikTok Ads (trả phí) | Wave trước: CAC 130–210 USD lớn hơn LTV 60–100 USD. Ở VN dù click rẻ, phép tính vẫn âm. Ví dụ [Estimate]: CPC TikTok/Facebook 3.000đ, tỉ lệ landing→tải 10%, tải→trả phí 3% thì CAC khoảng 1.000.000đ, lớn hơn 399.000đ doanh thu năm đầu. |
| Microsoft Store App Campaigns | Là quảng cáo trả phí (open beta) [Data]. Chỉ thử với ngân sách rất nhỏ sau khi có tỉ lệ chuyển đổi trong Store [Opinion]. |
| Đăng bài quảng bá trên Tinhte | Thoả thuận dịch vụ của Tinhte **cấm quảng bá sản phẩm dưới mọi hình thức** [Data, Tier 1]. Muốn có mặt ở Tinhte thì phải nhờ người khác review độc lập [Opinion]. |
| Google Workspace Marketplace | Dành cho add-on chạy trong Gmail/Calendar/Docs trên web. Snow Rise là app desktop local-first nên không khớp mô hình [Opinion]. |
| Thư mục connector của Claude | Cần MCP remote, ngược với local-first (wave trước). Dùng thư mục plugin thay thế. |
| Từ khoá "Sunsama alternative" | Đã bão hoà (wave trước). Autocomplete "sunsama alternative windows" trả rỗng [Data]. |
| Mua đánh giá, spam group | Rủi ro bị chặn vĩnh viễn ở kênh mạnh nhất (group FB) [Opinion]. |

---

## Cơ hội SEO / nội dung

Phương pháp: Google autocomplete (client=firefox, hl=vi/gl=vn và hl=en/gl=us) chạy ngày 06/12/2026, cộng với đọc SERP qua tìm kiếm web. **Không có số lượng tìm kiếm nào**: Ahrefs Free Keyword Generator không hiện số khi lấy tự động. Độ khó là ước tính định tính dựa trên ai đang đứng top.

| # | Từ khoá (biến thể autocomplete) | Ngôn ngữ | Lượng tìm | Độ khó ước tính | Ai đang chiếm / ghi chú |
|---|---|---|---|---|---|
| 1 | phần mềm nhắc việc trên máy tính (… miễn phí, … bằng tiếng việt, … trên màn hình desktop, … trên pc) | VI | Không có số. Có 5+ biến thể nói rõ về máy tính | **Thấp–TB** | MISA AMIS (bài top-10), các trang tải phần mềm tiếng Anh. Khớp widget và app native. **Ưu tiên 1** |
| 2 | Microsoft To Do bị khai tử / thay thế Microsoft To Do / microsoft to do tiếng việt | VI | Không có số. "thay thế microsoft to do" chưa có gợi ý, còn "microsoft to do tiếng việt" có | **Thấp** (chưa thấy bài VN) | Cửa sổ tới 30/06/2027. **Ưu tiên 1, phải làm sớm** |
| 3 | app lập kế hoạch cá nhân (… miễn phí, … tiếng việt) | VI | Không có số. 10 biến thể | **TB–Cao** | Lark, ClickUp (blog dịch máy). Viết bài thật có ảnh chụp để thắng chất lượng |
| 4 | lập kế hoạch tuần cho bản thân / cách lập kế hoạch tuần | VI | Không có số | **Thấp–TB** | Lẫn nhiều nội dung mầm non. Khớp người dùng lập kế hoạch theo tuần |
| 5 | cách lập kế hoạch hàng ngày / cho 1 ngày / công việc hàng ngày | VI | Không có số | **TB** | Nội dung thông tin. Gắn "mục tiêu đứng đầu ngày" |
| 6 | time blocking là gì | VI | Không có số. Google tự gợi ý bản tiếng Việt | **Thấp** | SERP chủ yếu bài tiếng Anh (Asana, Atlassian, Toggl) nên có khoảng trống nội dung VN |
| 7 | app to do list trên máy tính / app to do list windows | VI | Không có số | **TB** | Bài liệt kê của ClickUp/Lark/Guru99 |
| 8 | app quản lý thời gian trên máy tính | VI | Không có số. Lẫn ý định "quản lý thời gian dùng điện thoại của con" | **TB** | Cần tiêu đề rõ "lập kế hoạch" để lọc ý định |
| 9 | microsoft to do alternative (free / reddit / open source) | EN | Không có số | **Cao** | PCWorld, Windows Central, Neowin, Todoist. Dài hạn |
| 10 | daily planner app for windows (free) / time blocking app for pc | EN | Không có số | **TB–Cao** | Zapier, Lark. Nhắm bằng trang "Windows-native" |
| (phụ) | claude code mcp google calendar / mcp server todo list | EN | Không có số. Có gợi ý | Thấp | Todoist MCP đang chiếm cụm "mcp server todo". Chỉ làm README hoặc bài kỹ thuật |

**Khoảng trống nội dung:**
- Không thấy bài tiếng Việt nào về việc Microsoft To Do bị khai tử và cách chuyển dữ liệu [Estimate, dựa trên tìm kiếm ngày 06/12/2026].
- SERP tiếng Việt về "quản lý công việc cá nhân" bị nội dung dịch máy chiếm và thiên về nhóm [Data]. Chưa ai viết về lập kế hoạch cá nhân theo tuần, theo mảng đời, không gây tội lỗi [Opinion].
- "time blocking là gì" có nhu cầu tiếng Việt nhưng nội dung đứng top là tiếng Anh [Data].
- Phía tiếng Anh, "local-first planner" không có lượng tìm [Data]. Đây là lý do để mua, không phải từ khoá để kéo traffic.

**Chiến lược nội dung:**
1. **Cụm "Windows + nhắc việc + To Do"**: một trang trụ cột "Thay thế Microsoft To Do trên Windows" cùng hướng dẫn chuyển dữ liệu, 2–3 bài vệ tinh (nhắc việc trên desktop, widget lập kế hoạch, to do list tiếng Việt). Cụm này nhắm người có ý định tải app.
2. **Cụm "phương pháp"**: time blocking là gì, lập kế hoạch tuần cho bản thân, lập kế hoạch ngày với một mục tiêu. Cụm này kéo traffic thông tin, chuyển thành người dùng qua mẫu tải về hoặc nút dùng thử.
3. **Mỗi bài thành một video ngắn** (kênh Tier 1 số 4) và một bài đăng group (Tier 1 số 3) để tái dùng nội dung.
4. Tiếng Anh để sau. Khi làm thì bắt đầu bằng trang "Snow Rise vs Microsoft To Do" và "Snow Rise vs Sunsama for Windows", theo mô hình trang so sánh của Musli (wave trước).

---

## Cơ hội đối tác

| Đối tác | Họ được gì | Ta được gì | Cách tiếp cận | Ưu tiên |
|---|---|---|---|---|
| Microsoft Store (đội biên tập) | App Windows native chất lượng, có tiếng Việt, ra đúng lúc To Do khai tử | Khả năng được lên mục nổi bật, lượt tải tự nhiên, ký số | Làm đủ artwork Store, cập nhật đều. Không có kênh xin feature công khai cho indie [Data: "không đảm bảo được chọn"] | **Cao** |
| Anthropic: thư mục plugin Claude | Plugin MCP local hữu ích cho nhóm dùng lập kế hoạch cá nhân | Listing trong `claude-plugins-official`, số liệu cài đặt | Nộp tại claude.ai/directory/manage (cần gói trả phí) | **Cao** (cho nhánh V7) |
| Creator template Notion VN (Annie Hoang, Notionking, Một đám mây, QuocHuyCreator, notion.hung…) | Hoa hồng 30–40%, bản trọn đời, chủ đề nội dung mới | Video review, tiếp cận tệp năng suất | Tin nhắn cá nhân, tặng bản trọn đời, không ép đăng | **Cao–TB** |
| Admin group "Notion Việt Nam" và group năng suất/freelancer | Nội dung giá trị cho group, mã giảm giá riêng cho thành viên | Được phép đăng bài, ghim bài | Xin phép trước, đề xuất tặng mã cho thành viên group | **TB** |
| winget (microsoft/winget-pkgs) | Thêm gói | Người dùng cài bằng `winget install`, xuất hiện trong WingetUI và các công cụ tương tự | Pull request bằng wingetcreate | **TB** (chi phí thấp) |
| AlternativeTo | Thêm listing | Lượng truy cập tiếng Anh từ trang Microsoft To Do (410 app thay thế) | Tự tạo listing | **TB** |
| Tauri (awesome-tauri, Discord showcase) | App mẫu thực tế | Backlink, uy tín với dev | Pull request, đăng ở kênh showcase [Assumption: kênh tồn tại] | **Thấp** |
| Thư mục MCP (mcp.so, Glama, Smithery) | Thêm server | Backlink | GitHub issue hoặc form | **Thấp** |
| Google Workspace Marketplace | Không khớp | Không có | Không làm | **Tránh** |

---

## Kế hoạch kênh 90 ngày đầu (giả định ra mắt bản tiếng Việt trước)

> Giả định ngày 1 là khi có bản beta ổn định. Mốc 30/06/2027 của To Do quyết định mọi thứ: nếu bắt đầu sau tháng 3/2027 thì ưu tiên số 1 là bài To Do.

### Tuần 1–4: Nền móng (trước ra mắt)
- Landing page tiếng Việt, có trang "Thay thế Microsoft To Do" và form đăng ký danh sách chờ.
- Viết 2 bài trụ cột: (1) To Do bị khai tử, chuyển sang đâu; (2) Phần mềm nhắc việc trên máy tính bằng tiếng Việt.
- Đóng gói MSIX, nộp Microsoft Store (đủ artwork, mô tả tiếng Việt), nộp manifest winget.
- Xin phép admin 2–3 group FB, đăng bài tìm 30 beta tester (thưởng bản trọn đời).
- Mở tài khoản TikTok/YouTube, bắt đầu 3 video ngắn/tuần quay màn hình.
- **Chỉ số:** 30 beta tester, 200 email chờ, app được duyệt trên Store [Estimate: mục tiêu, không phải dự báo].

### Tuần 5–8: Ra mắt tiếng Việt
- Ra mắt trên Store, đăng bài build-in-public "3 tháng làm app lập kế hoạch một mình" ở group FB (được admin duyệt) và Spiderum.
- Thêm 2 bài SEO: "time blocking là gì", "lập kế hoạch tuần cho bản thân".
- Liên hệ 10–15 creator/người bán template Notion, tặng bản trọn đời, mở affiliate bằng mã giảm giá.
- Tung tính năng hoặc hướng dẫn nhập dữ liệu từ To Do (nếu kịp) và quay video "chuyển từ To Do sang trong 2 phút".
- **Chỉ số:** 500 lượt tải, 3–5% chuyển sang trả phí, 2–3 creator đăng bài [Estimate].

### Tuần 9–12: Mở nhánh tiếng Anh nhẹ và tối ưu
- Nộp plugin Claude (MCP local + skill) lên thư mục chính thức, đồng thời mở marketplace tự host trên GitHub.
- Tạo listing AlternativeTo (thay thế To Do, Sunsama, Akiflow), pull request awesome-tauri, nộp mcp.so và Glama.
- Một bài kể chuyện trên r/ClaudeAI (dạng hướng dẫn "mình nối Claude Code với planner local qua MCP") và một bài trên r/productivity hoặc r/windowsapps theo đúng nội quy.
- Xem lại số liệu: kênh nào ra người trả phí thì nhân đôi. Quyết định có làm Product Hunt khi ra bản tiếng Anh đầy đủ hay không.
- **Chỉ số:** 1.500 lượt tải cộng dồn, 50 khách trả phí, 1 từ khoá ngách VN vào top 10 [Estimate].

---

## Khoảng trống dữ liệu

1. **Lượng tìm kiếm** cho mọi từ khoá VI/EN: không có số. Ahrefs free không hiển thị khi lấy tự động, và không được dùng Similarweb hay công cụ trả phí. Cần chạy tay Google Keyword Planner (cần tài khoản Ads) hoặc Ahrefs free trong trình duyệt.
2. **Nội quy tự quảng bá** cụ thể của group "Notion Việt Nam", Voz, Spiderum, r/productivity, r/ClaudeCode, r/windowsapps: chưa đọc trực tiếp được (Reddit chặn fetch).
3. **Số thành viên hiện tại** của group "Notion Việt Nam": chỉ có số 84.000 từ khoảng năm 2021.
4. **Creator năng suất lớn ở VN** (trên 100.000 follower): không tìm thấy. Có thể không tồn tại, hoặc công cụ tìm kiếm không phủ được TikTok.
5. **Thanh toán trên Microsoft Store ở VN** (giá VND, MoMo, phí Store cho app Win32 tự xử lý thanh toán): chưa có nguồn.
6. **Tỉ lệ người Việt dùng Microsoft To Do**: không có số. Chỉ có tín hiệu autocomplete "microsoft to do tiếng việt".
7. **Thời gian duyệt** plugin Claude và app Store: không có SLA công khai.
8. **Tauri xuất MSIX**: chưa kiểm hỗ trợ chính thức.
9. **CPC Google Ads ở VN** cho ngành phần mềm: không tìm được số riêng cho VN. Chỉ có trung bình toàn cầu 5,26 USD (2025) và CPC Facebook/TikTok VN từ blog agency.
10. **Chương trình affiliate của TickTick và Akiflow**: không tìm được.

---

## Cờ cảnh báo (Flags)

### Cờ đỏ
- **Cửa sổ To Do có hạn và đối thủ đã vào trước.** To Do tắt ngày 30/06/2027. Todoist đã có công cụ nhập miễn phí cho mọi gói, TickTick được báo chí gọi là "thay thế miễn phí mạnh nhất" [Data, Tier 2]. Nếu Snow Rise chưa phát hành trước khoảng tháng 4/2027 thì gần như lỡ đợt di cư.
- **Kênh cộng đồng VN có thể bị chặn vì quảng bá.** Tinhte cấm quảng bá sản phẩm dưới mọi hình thức [Data, Tier 1]. Group FB thường có luật tương tự [Assumption]. Bị chặn ở group lớn nhất thì mất kênh mạnh nhất. Bắt buộc làm theo kiểu "giá trị trước, xin phép admin".
- **Quảng cáo trả phí lỗ** ngay cả ở VN với click rẻ (xem phép tính ở bảng tránh). Không chi tiền quảng cáo trước khi biết tỉ lệ chuyển đổi thật.

### Cờ vàng
- **Hệ creator năng suất VN mỏng.** Tài khoản lớn nhất tìm được chỉ khoảng 11.500 follower. Mô hình 600 ambassador như Sunsama khó áp dụng ở VN. Founder phải tự làm creator.
- **Plugin Claude và Reddit lệch persona:** tệp là dev nói tiếng Anh, không phải knowledge worker VN. Kênh này hợp làm uy tín cho nhánh V7, không phải nguồn doanh thu chính lúc đầu.
- **SEO chậm:** 2–6 tháng mới có kết quả, có thể tới sau mốc To Do tắt. Phải đăng bài To Do sớm nhất có thể.
- **Thanh toán trong nước chưa rõ:** nếu Store không thu VND hoặc MoMo thì cần cổng thanh toán riêng (VNPay/MoMo/chuyển khoản), là việc thêm cho một người làm.
- **Không có số lượng tìm kiếm.** Mọi xếp hạng từ khoá ở đây là định tính. Cần kiểm lại bằng Keyword Planner trước khi đầu tư nội dung lớn.
- **Wave trước cần sửa một điểm:** "thư mục Claude cần MCP remote" chỉ đúng cho connector. Thư mục plugin nhận MCP local [Data, Tier 1].

---

## Nguồn

Ngày truy cập tất cả: 06/12/2026.

**Tier 1 (chính thức / dữ liệu gốc)**
- Windows Developer Blog: "Microsoft Store expands opportunities for Windows app developers" (19/05/2025): https://blogs.windows.com/windowsdeveloper/2025/05/19/microsoft-store-expands-opportunities-for-windows-app-developers/
- Microsoft Developer: Microsoft Store overview: https://developer.microsoft.com/microsoft-store/overview
- Microsoft Learn: Make your app easier to promote: https://msdn.microsoft.com/es-es/library/windows/apps/jj923071.aspx
- Microsoft Learn: Submit your manifest to the repository (winget): https://learn.microsoft.com/windows/package-manager/package/repository
- Claude changelog: Submit plugins to the Claude directory (25/09/2026): https://claude.com/changelog/claude-directory-submission-portal
- Claude Code Docs: Install and manage plugins: https://code.claude.com/docs/en/discover-plugins.md
- Claude Docs: Submit plugins: https://claude.com/docs/plugins/submit
- Todoist Help: Import your tasks from Microsoft To Do: https://www.todoist.com/help/todoist/get-started/import-your-tasks-from-microsoft-to-do-to-todoist-X3sj3sRcO
- Todoist Partner Programs: https://todoist.com:443/help/articles/todoist-partner-programs-t8t2hZ0Z
- Morgen Affiliate Asset Hub: https://www.morgen.so/pt/assets-hub
- Tinhte: Thoả thuận cung cấp & sử dụng dịch vụ: https://tinhte.vn/threads/thoa-thuan-cung-cap-va-su-dung-dich-vu.2864413/
- Notion: trang creator (Annie Hoang, Notionking, …): https://www.notion.com/@anniehoang · https://www.notion.com/en-gb/@yuhking · https://www.notion.com/vi/templates/creators
- Google Autocomplete (client=firefox, hl=vi gl=vn và hl=en gl=us), chạy ngày 06/12/2026: https://suggestqueries.google.com/complete/search
- GitHub: tauri-apps/awesome-tauri: https://github.com/tauri-apps/awesome-tauri
- GitHub: anthropics/claude-plugins-official: https://github.com/anthropics/claude-plugins-official

**Tier 2 (báo chí công nghệ uy tín)**
- Windows Latest: Microsoft is shutting down its free To Do app in 2027 (19/11/2026): https://www.windowslatest.com/2026/11/19/microsoft-is-killing-to-do-and-telling-you-to-choose-another-app/
- PCWorld: Microsoft is killing To Do, here's where to move your data: https://www.pcworld.com/article/3294529/microsoft-is-killing-to-do-heres-where-to-move-your-data.html
- Windows Central: Microsoft To Do headed to the Microsoft Graveyard: https://www.windowscentral.com/software-apps/microsoft-to-do-survived-years-of-neglect-but-its-now-headed-to-the-microsoft-graveyard
- Neowin: Microsoft is killing off To Do in 2027: https://neowin.net/news/microsoft-is-killing-off-to-do-in-2027-leaving-personal-users-without-a-replacement
- BetaNews: Todoist launches new import tool to help Microsoft To Do users: https://betanews.com/article/todoist-launches-new-import-tool-to-help-microsoft-to-do-users/
- Digital Trends: Microsoft is shutting down To Do with no free replacement: https://digitaltrends.com/computing/microsoft-is-shutting-down-to-do-with-no-free-replacement-for-personal-users

**Tier 3 (blog, aggregator, cộng đồng)**
- AlternativeTo: Microsoft To Do alternatives (cập nhật 21/11/2026): https://alternativeto.net/software/microsoft-to-do/
- Lark VN blog (đối thủ SERP): https://www.larksuite.com/vi_vn/blog/best-task-management-app
- ClickUp VN blog (đối thủ SERP): https://clickup.com/vi/blog/27617/daily-planner-apps
- MISA AMIS: Top 10+ phần mềm nhắc nhở công việc: https://amis.misa.vn/?p=73177
- Asana: What is time blocking: https://asana.com/resources/what-is-time-blocking
- Vietcetera: Notion có gì mà xôm thế? (nguồn số 84.000 thành viên): https://vietcetera.com/onboardy/notion-co-gi-ma-xom-the
- TikTok notion.hung: https://www.tiktok.com/@notion.hung
- AffiliateOtter: Sunsama affiliate: https://affiliate-otter.alt2-security.workers.dev/affiliate-programs/sunsama
- UpPromote: Todoist affiliate: https://uppromote.com/affiliate-directory/todoist/
- WordStream: Average cost per click 2025: https://www.wordstream.com/blog/average-cost-per-click
- 24hMoney: Chi phí quảng cáo Facebook: https://24hmoney.vn/news/chi-phi-quang-cao-tren-facebook-cach-tinh-toi-uu-hieu-qua-c53a2802920.html
- Megadigital: Chi phí chạy quảng cáo TikTok: https://megadigital.ai/vi/blog/chi-phi-chay-quang-cao-tiktok
- Sapo: Chi phí quảng cáo trên TikTok: https://www.sapo.vn/blog/chi-phi-quang-cao-tren-tiktok
- Geekflare: Where to submit your MCP server: https://geekflare.com/guides/mcp-server-directories/
- DEV Community: Glama clones your repo, Smithery proxies your HTTP, mcp.so wants a markdown line: https://dev.to/kfuras/glama-clones-your-repo-smithery-proxies-your-http-mcpso-wants-a-markdown-line-18f5
- The Hive Index: r/ClaudeAI: https://thehiveindex.com/communities/r-claudeai/
- The Decipherist: Banned from r/ClaudeAI: https://thedecipherist.com/articles/claudeai_banned_on_reddit/
- Indie Hackers: Post your app/startup on these subreddits: https://www.indiehackers.com/post/post-your-app-startup-on-these-subreddits-7ac09f1bee
- Indie Hackers: List of subreddits and their self-promotion days: https://www.indiehackers.com/post/list-of-subreddits-and-their-self-promotion-days-weeks-72c1129428
- Indie Hackers: 400 signups from Product Hunt, 1 paying customer: https://www.indiehackers.com/post/400-signups-from-product-hunt-1-paying-customer-what-4-days-taught-me-about-launch-vs-traction-7c0aacf745
- Indie Hackers: Launched on Product Hunt yesterday, honest results: https://www.indiehackers.com/post/launched-on-product-hunt-yesterday-honest-results-and-brutal-conclusions-bfda2bd1f0
- Product Hunt: Is launching on Product Hunt still worth it in 2026: https://www.producthunt.com/p/general/is-launching-on-product-hunt-still-worth-it-in-2026
