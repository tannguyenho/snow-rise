# Hồ sơ đối tượng mục tiêu

**Phase:** 3 · Market Research (Wave 3, C3)
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình-thấp. Quy mô lao động tri thức có số liệu chính thức (TCTK, T1). Còn quy mô freelancer số, số người dùng Microsoft To Do, số người dùng Claude Code ở Việt Nam và hành vi chọn app năng suất của người Việt thì không có khảo sát công khai. Các phần đó là ước tính hoặc giả định, cần kiểm bằng phỏng vấn.

Quy ước: [Data] số liệu có nguồn · [Estimate] suy ra từ số liệu · [Assumption] giả định chưa kiểm · [Opinion] nhận định của agent. Tier nguồn: T1 chính thức hoặc từ chính chủ, T2 báo chí hoặc hãng nghiên cứu uy tín, T3 blog hoặc tổng hợp không rõ nguồn. ⚑ = dữ liệu cũ hơn 18 tháng (trước 06/06/2025).

---

## Quy mô từng nhóm A–E

| Nhóm | Ước tính số người | Cách tính | Nguồn | Độ tin cậy |
|---|---|---|---|---|
| **A.** Knowledge worker Việt Nam dùng Windows, làm nhiều mảng, 25–40 tuổi, ở HN/HCM | **~250–400 nghìn** (lõi). Toàn bộ lao động tri thức: ~7,3 triệu | [Data] Năm 2024 có 51,9 triệu người có việc làm. Trong đó nhóm "Chuyên môn kỹ thuật bậc cao" chiếm 7,5% (3,90 triệu), bậc trung 3,1% (~1,6 triệu), nhân viên văn phòng 2,5% (1,3 triệu), nhà lãnh đạo 0,9% (~0,47 triệu). Cộng lại ~7,3 triệu. → [Assumption] khoảng 50% ở tuổi 25–40, tức ~3,6 triệu → [Assumption] ~35% ở HN và HCM, tức ~1,3 triệu → [Assumption] ~80% làm việc trên PC hoặc laptop Windows (87,3% desktop ở Việt Nam chạy Windows), tức ~1,0 triệu → [Estimate] 25–40% "làm nhiều mảng" (có việc phụ hoặc thu nhập thứ hai), suy từ khảo sát Anphabe (xem ghi chú) | TCTK, Báo cáo Điều tra LĐVL 2024 (T1); StatCounter (T1 cho số đo của chính nó); Anphabe qua VnExpress và Lao Động (T2) | Trung bình ở tầng 7,3 triệu. Thấp ở tầng lõi, vì ba lần lọc là giả định |
| **B.** Freelancer hoặc người làm cho nhiều công ty (designer, dev, marketer) ở Việt Nam | **~100–300 nghìn** [Estimate] | Không có số chính thức: ILO xác nhận Việt Nam "chưa có thống kê chính thức về việc làm trên nền tảng số". Con số "33 triệu lao động tự do" là lao động phi chính thức nói chung (xe ôm, bán hàng...), **không dùng được**. Ước tính: khoảng 5–8% trong 3,9 triệu người thuộc nhóm chuyên môn bậc cao làm freelance toàn thời gian hoặc bán thời gian trong các nghề số → 200–300 nghìn, rồi trừ phần dùng Mac (nhiều designer dùng Mac) | ILO 09/2024 ⚑ (T1); VietnamNet (T2); Anphabe 2022 ⚑ (T2) | Thấp |
| **C.** Founder hoặc quản lý SME Việt Nam | ~1–2 triệu người quản lý; nhóm làm việc tri thức có lẽ **~200–400 nghìn** | [Data] Cuối 2025 có hơn 1 triệu doanh nghiệp đang hoạt động, 97–98% là SME. → [Assumption] mỗi doanh nghiệp có 1–2 người quản lý chủ chốt → [Assumption] ~20% là doanh nghiệp dịch vụ hoặc tri thức, có thói quen làm việc trên máy tính | TCTK "Bức tranh doanh nghiệp 2025" (T1); VCCI (T2) | Thấp. Ngoài ra nhu cầu của nhóm này lệch sản phẩm (xem Anti-persona) |
| **D.** Người dùng Windows quốc tế rời Microsoft To Do (khai tử 30/06/2027, tài khoản cá nhân không có thay thế) | **KHOẢNG TRỐNG DỮ LIỆU** về số tuyệt đối. Có lẽ vài triệu người dùng tài khoản cá nhân trên toàn cầu [Estimate rất thô] | Microsoft không công bố MAU của To Do. Mốc gần nhất: Wunderlist có hơn 13 triệu người dùng trước khi bị mua năm 2015 ⚑. Microsoft xác nhận Planner không có cho tài khoản cá nhân, kể cả M365 Personal và Family. Phần Snow Rise với tới được (người dùng tiếng Anh, chỉ cần desktop) phụ thuộc vào thời điểm có bản tiếng Anh | Thurrott, Neowin, Windows Latest, TNW (T2); TechCrunch 2019 ⚑ (T2) | Rất thấp về quy mô. Cao về việc sự kiện đã xảy ra |
| **E.** Người dùng Claude Code không phải lập trình viên, muốn agent giúp lập kế hoạch | Toàn cầu: **~0,6–2 triệu** [Estimate]. Việt Nam: **~3–15 nghìn** [Estimate] | Toàn cầu: các nguồn T3 cho số người dùng Claude Code mâu thuẫn nhau (2 triệu "active" vào 07/2026; 6,8 triệu WAU vào 08/2026). Anthropic (T1, 06/2026) cho biết ~30% session đến từ nghề không phải phần mềm, và "planning and exploring" chiếm 14% session → 30% × 2–6,8 triệu. Việt Nam: theo Sensor Tower, H1/2026 app Claude có ~470 nghìn MAU trên mobile và người Việt chi 1,71 triệu USD trong app. Chia 1,71 triệu USD cho 6 tháng và ~20 USD/tháng → ~14 nghìn gói trả phí qua mobile mỗi tháng (chưa tính mua trên web). [Assumption] 30–100% số đó dùng Claude Code, rồi lấy 30% là người không lập trình | Anthropic Research (T1); VnExpress dẫn Sensor Tower (T2); Cryptobriefing, Second Talent (T3) | Thấp |

**Ghi chú tính toán:**
- Anphabe (2022 ⚑, mẫu là người dùng nền tảng của Anphabe): 14% làm freelance toàn thời gian, 26% bán thời gian, 13% vừa có việc toàn thời gian vừa có việc bán thời gian. Anphabe (2024, theo Lao Động): trong số người có từ hai nguồn thu nhập trở lên, 55,1% có nguồn thứ hai đến từ kinh tế làm việc tự do. Mẫu của Anphabe thiên về lao động văn phòng trẻ ở thành thị, nên con số 25–40% cho nhóm A là ước lượng thận trọng [Estimate].
- Thu nhập: thu nhập bình quân năm 2025 là 8,4 triệu đồng/tháng. Nhóm "Chuyên môn kỹ thuật bậc cao" có thu nhập bình quân 12,1 triệu đồng/tháng (2024) [Data, T1].

**Kết luận về quy mô [Opinion]:** A là nhóm lớn nhất có số liệu chắc. B là tập con giao với A (người làm nhiều mảng), không phải nhóm tách rời. E và D nhỏ hoặc chưa đo được, nhưng có động lực mạnh và dễ tìm thấy.

---

## Persona chính

**Chọn: giao của A và B: "người làm nhiều mảng" ở đô thị Việt Nam.** Đây là knowledge worker có việc chính và ít nhất một mảng phụ (freelance, dự án cá nhân, việc gia đình cần lên kế hoạch). Lý do chọn: nhóm này lớn nhất trong các nhóm có số liệu, và "channel" của Snow Rise khớp trực tiếp với nỗi đau "nhiều mảng đời" của họ.

| Mục | Nội dung |
|---|---|
| **Tên (hư cấu)** | Nguyễn Minh Thư, 29 tuổi |
| **Vai trò** | Senior UI/UX designer full-time, kiêm freelance cho 1–2 khách mỗi quý |
| **Công ty** | Công ty phần mềm outsource khoảng 200 người ở Quận 3, TP.HCM (hư cấu). Khách freelance là một startup F&B và một agency |
| **Nhân khẩu học** | 25–35 tuổi, đại học, độc thân hoặc mới lập gia đình, thu nhập chính 18–30 triệu đồng/tháng, freelance thêm 5–15 triệu [Assumption, dựa trên mức 12,1 triệu bình quân của nhóm chuyên môn bậc cao, T1]. Dùng laptop Windows của công ty và một laptop cá nhân, cùng một điện thoại Android hoặc iPhone |
| **Mục tiêu** | (1) Không trễ hạn ở cả việc chính lẫn việc freelance. (2) Giữ ranh giới, có buổi tối và một phần cuối tuần cho bản thân và gia đình. (3) Biết mỗi ngày việc nào quan trọng nhất. (4) Kiếm thêm mà không kiệt sức |
| **Nỗi bực bội** | Việc nằm rải rác: task công ty trong Jira hoặc Zalo, việc freelance trong tin nhắn Messenger hoặc Zalo, việc nhà trong đầu. Không nhìn được tổng thể ngày và tuần. Làm cuối tuần thành mặc định: 55% độc giả VnExpress nói "rất thường xuyên" phải làm cuối tuần [Data, T2, khảo sát độc giả, không đại diện]. Có văn hoá "không dám về đúng giờ": 13% người được hỏi xong việc rồi vẫn ở lại vì sợ bị đánh giá [Data, T2, 08/2026]. Notion mạnh nhưng phải tự dựng hệ thống, mất công duy trì: Vietcetera nhắc "cần chút thời gian để làm quen" ⚑. App to-do mang lại cảm giác tội lỗi khi danh sách tồn đọng [Assumption] |
| **Công cụ hiện tại** | Zalo hoặc Teams (giao việc, nhắc việc). Google Calendar (họp). Google Sheets hoặc Excel. Notion (thử rồi bỏ dở) hoặc Google Keep, Samsung Notes. Giấy note dán màn hình. Một số người dùng TickTick hoặc Microsoft To Do [Assumption: không có khảo sát Việt Nam về tỉ lệ dùng app to-do, xem Khoảng trống] |
| **Câu nói đại diện** | *"I need a clear boundary between my job and personal life more than any amount of money."* (Trần Tùng, graphic designer, TP.HCM, VnExpress 09/08/2026). *"Overtime comes without extra pay and isn't part of my employment contract, and so I decided to protect my health."* (Thanh Hoa, nhân viên công ty du lịch, Hà Nội, cùng bài) |

**Bằng chứng nhu cầu "calm, không tội lỗi" ở Việt Nam:**
- 46% người trẻ ưu tiên cân bằng công việc và cuộc sống hơn thăng tiến (Anphabe, mẫu 60.000 người) [Data, T2].
- Gần 60% người lao động từ chối làm thêm giờ (Navigos, đầu 2026) [Data, T2].
- 77% sẵn sàng đổi thu nhập lấy môi trường lành mạnh và cân bằng (Cốc Cốc Research và Việc làm 24h) [Data, T2].
- Cứ 10 người thường xuyên căng thẳng thì 4 người chuyển sang kiệt sức (Anphabe) [Data, T2].
- Giờ làm: 29% lao động làm hơn 48 giờ/tuần, khu vực FDI trên 50 giờ/tuần (TCTK 2024) [Data, T1].
- Trong một khảo sát hơn 10.000 độc giả VnExpress: chỉ 30% ngắt hẳn khỏi công việc sau giờ làm, 39% không ngắt được do tính chất công việc [Data, T2, 08/2026].

---

## Hành vi mua

**Khám phá công cụ:**
- Mạng xã hội chi phối hành trình mua: Facebook, Zalo, TikTok, YouTube và Messenger chiếm gần 80% thời gian dùng app (dữ liệu Screen Time iPhone ở HN và HCM, 2025). 39% người dùng thường xuyên xem video review và hướng dẫn. Nội dung hiệu quả là review sản phẩm (36,8%) và how-to (30,1%) (Digital Vietnam 2025) [Data, T2].
- Với người dưới 26 tuổi, TikTok là app dùng nhiều nhất. Hơn 70% Gen Z học kỹ năng mới trên TikTok (We Are Social 2025) [Data, T2].
- Với app năng suất, kênh khám phá có lẽ là YouTube, TikTok (dạng "setup bàn làm việc", "cách mình lên kế hoạch tuần"), group Facebook (Notion Việt Nam), diễn đàn công nghệ (Tinhte, Voz) và đồng nghiệp giới thiệu [Assumption: chưa có khảo sát riêng cho app năng suất].

**Ai quyết định:** chính người dùng (mua cho bản thân, B2C). Không có người duyệt ngân sách. Công ty hiếm khi trả tiền cho app kế hoạch cá nhân [Assumption].

**5 tiêu chí, xếp hạng [Assumption/Opinion, chưa có khảo sát Việt Nam. Cần kiểm bằng phỏng vấn]:**
1. **Miễn phí đủ dùng hoặc giá thấp.** Thu nhập bình quân 8,4 triệu, nhóm chuyên môn bậc cao 12,1 triệu đồng/tháng. Thói quen dùng phần mềm lậu đang giảm nhưng chưa hết (xem bên dưới).
2. **Dùng được ở nơi mình cần**, gồm cả việc xem nhanh trên điện thoại (xem phần Rủi ro "chỉ có desktop").
3. **Dễ, ít phải dựng hệ thống.** Đây là phản ứng với độ phức tạp của Notion.
4. **Gắn với công cụ sẵn có**: Google Calendar, và lý tưởng là nhắc việc qua nơi mình hay nhìn.
5. **Tiếng Việt và cảm giác "hiểu người Việt"** (ngày làm 7 ngày, lịch âm, cách gọi). Quyền riêng tư và local-first quan trọng với một nhóm nhỏ, ít khi là lý do mua chính [Opinion].

**Ngân sách:**
- Tín hiệu sẵn lòng trả tiền đang tăng. Theo VnExpress (22/05/2026), ở chuỗi sửa laptop, tỉ lệ khách dùng phần mềm crack giảm từ 80% (5 năm trước) xuống 30–40%, và người dùng ngày càng trả tiền cho gói thuê bao (Netflix, Spotify, YouTube Premium, Office) [Data, T2, dữ liệu kiểu giai thoại]. Người Việt cũng đã chi 1,71 triệu USD cho Claude trên mobile trong H1/2026 (Sensor Tower) [Data, T2].
- Ở mức tham chiếu khoảng 1% thu nhập nhóm chuyên môn, ngân sách cho một app cá nhân có lẽ dưới 100–150 nghìn đồng/tháng. Phần lớn người dùng sẽ ở gói Miễn phí [Estimate/Assumption]. Mức giá cụ thể thuộc phần pricing.
- Chỉ có số đo cũ về phần mềm lậu: BSA ghi Việt Nam 74% năm 2017 ⚑ (T2).

**Thời gian quyết định:** tải về và thử trong vài phút. Quyết định bỏ hay ở lại trong khoảng 1–2 tuần đầu. Quyết định trả tiền thường sau khi chạm giới hạn của gói Miễn phí [Assumption: mô hình chung của app B2C freemium. Sensor Tower ghi nhận người dùng Claude ở Việt Nam trả tiền "sau khi chạm giới hạn sử dụng"].

**Phản đối thường gặp [Assumption, xếp theo mức nghiêm trọng dự đoán]:**
1. "Không có app điện thoại thì lúc ra ngoài xem bằng gì?"
2. "Mình đã quen Notion, Google Calendar hoặc giấy rồi."
3. "Sao phải trả tiền khi TickTick, Google Tasks hay Notion miễn phí?"
4. "Việc của mình nằm trong Zalo, app này không đọc được Zalo."
5. "App lạ của một người làm, liệu có bị bỏ giữa chừng?" Rủi ro này tăng sau vụ Microsoft khai tử To Do.
6. "Cần Claude Code mới có AI à?" (riêng tính năng agent).

---

## Persona phụ

### Persona phụ 1: nhóm E, "power user AI không lập trình"
| Mục | Nội dung |
|---|---|
| **Tên (hư cấu)** | Trần Quốc Huy, 34 tuổi |
| **Vai trò** | Product manager hoặc growth marketer ở công ty công nghệ tại Hà Nội, đồng thời có một dự án cá nhân (newsletter, khoá học) |
| **Đặc điểm** | Trả tiền Claude Pro hoặc Max, dùng Claude Code để viết tài liệu, phân tích dữ liệu, tự động hoá. Sensor Tower mô tả người dùng Claude ở Việt Nam "phần lớn là người dùng nâng cao và dân chuyên môn, chủ động đăng ký gói trả phí" [Data, T2]. Anthropic: ~30% session Claude Code đến từ nghề không phải phần mềm, phần "viết tài liệu và phân tích dữ liệu" tăng gần gấp đôi trong 10/2025–04/2026 [Data, T1] |
| **Mục tiêu** | Để agent đọc lịch và việc, rồi đề xuất kế hoạch tuần, sắp lại ngày khi bị vỡ lịch, tóm tắt cuối ngày. Muốn dữ liệu ở máy mình, không phải đưa lên thêm một SaaS |
| **Bực bội** | Phần lớn app kế hoạch có AI là AI đóng, thu thêm phí, không dùng được gói Claude đã trả. Claude Code mạnh nhưng không có "nơi ở" cho kế hoạch hằng ngày |
| **Vì sao là phụ** | Ở Việt Nam chỉ khoảng 3–15 nghìn người [Estimate], quá nhỏ để làm nhóm chính. Nhưng đây là nhóm **người dùng sớm và người lan truyền** tốt nhất (chịu thử cái mới, viết bài, quay video), và với tới được cả quốc tế qua r/ClaudeAI và cộng đồng Claude Code |

### Persona phụ 2: nhóm D, "người tị nạn Microsoft To Do" (quốc tế, theo cơ hội)
| Mục | Nội dung |
|---|---|
| **Tên (hư cấu)** | Sarah K., 41 tuổi, kế toán ở Manchester (Anh) |
| **Đặc điểm** | Dùng Microsoft To Do bằng tài khoản Microsoft cá nhân từ thời Wunderlist, chủ yếu trên PC Windows. Microsoft bảo cô "hãy chọn một app quản lý công việc khác". Planner không có cho tài khoản cá nhân. Công cụ export chưa rõ [Data, T2] |
| **Mục tiêu** | Một app thay thế đơn giản, chạy native trên Windows, nhập được dữ liệu To Do, không bắt học hệ thống mới |
| **Vì sao là phụ và chỉ "theo cơ hội"** | Có hạn chót rõ ràng (30/06/2027) và nhu cầu đã nằm sẵn ở các trang tìm kiếm có ý định cao ("Microsoft To Do alternatives"). Nhưng Snow Rise ưu tiên tiếng Việt, nên nhóm này chỉ với tới được nếu có bản tiếng Anh và trình nhập dữ liệu To Do trước khoảng Q2/2027. Người dùng To Do quen đồng bộ miễn phí giữa iOS, Android và Windows, nên cũng chịu rủi ro "chỉ có desktop" [Opinion] |

---

## Anti-persona

| Ai | Vì sao KHÔNG nhắm |
|---|---|
| **Quản lý nhóm hoặc founder SME cần giao việc cho nhân viên** (phần lớn nhóm C) | Cần giao việc, theo dõi tiến độ và cộng tác. Snow Rise là app cá nhân, local-first. Ở SME Việt Nam, Zalo đã là "không gian làm việc chính", còn nhu cầu nhóm thì Lark, Base.vn, ClickUp phục vụ. Nhắm nhóm này sẽ kéo sản phẩm sang quản lý dự án |
| **Người chỉ dùng điện thoại hoặc không làm việc trên máy tính** | Khoảng 63% việc làm thuộc khu vực phi chính thức. Nhóm "lao động giản đơn" và "dịch vụ, bán hàng" chiếm ~46% lao động. 63,5% lưu lượng web ở Việt Nam đến từ mobile. Nhóm này không ngồi trước PC Windows |
| **Sinh viên** | Nhạy giá nhất, mobile-first, ít "channel" (chủ yếu là học). Có thể dùng gói Miễn phí nhưng hiếm khi trả tiền [Assumption] |
| **Người mê Notion hoặc Obsidian, muốn "second brain" làm tất cả** | Muốn tự dựng hệ thống, cơ sở dữ liệu, ghi chú dài. Snow Rise cố tình gọn. Nhóm này sẽ chê "thiếu tính năng" |
| **Người theo văn hoá hustle, thích streak và gamification** | Ngược với định vị calm, không gây tội lỗi |
| **Designer hoặc dev dùng Mac** | Bản 1.0 chỉ có Windows. Nhiều designer freelance dùng Mac [Assumption] |
| **Doanh nghiệp cần tuân thủ hoặc triển khai tập trung** | Không có quản trị, SSO hay MDM. Không phải trọng tâm của side project một người |

---

## Tiếp cận họ ở đâu

Lưu ý: số thành viên của group Facebook và kênh YouTube Việt Nam **chưa xác minh được qua tìm kiếm**, trừ chỗ có ghi nguồn. Cần kiểm tay trước khi lập kế hoạch kênh.

| Kênh cụ thể có tên | Mật độ đối tượng | Chi phí | Ghi chú |
|---|---|---|---|
| Group Facebook **"Notion Việt Nam"** | Cao (A, B: người quan tâm hệ thống năng suất) | 0 đồng (đăng bài giá trị, tuân luật group) | Hơn 84 nghìn thành viên năm 2021 ⚑ (Vietcetera). Có lẽ đã lớn hơn. Tránh quảng cáo lộ liễu |
| **TikTok** Việt Nam (nội dung "lên kế hoạch tuần", "desk setup", "work-life balance") | Trung bình-cao với người 22–30 tuổi | 0 đồng nếu tự quay. Hợp tác KOC nhỏ tốn thêm | TikTok là app dùng nhiều nhất với người dưới 26 tuổi. Nội dung how-to hiệu quả. Tốn thời gian sản xuất |
| **YouTube** Việt Nam (review app, "một ngày của dân văn phòng", "freelance designer") | Trung bình | 0 đồng (tự làm) hoặc vài triệu đồng/video nếu hợp tác creator [Assumption] | **KHOẢNG TRỐNG:** chưa xác định được YouTuber năng suất Việt Nam cụ thể qua tìm kiếm |
| Diễn đàn **Tinhte.vn**, **Voz.vn** | Trung bình (dân công nghệ, dùng Windows) | 0 đồng | Hợp cho bài "mình tự làm app" kiểu indie. Người đọc khó tính, giỏi bắt lỗi |
| **Spiderum**, **Viblo** (bài viết dài) | Trung bình | 0 đồng | [Assumption] Hợp cho bài về calm productivity, local-first, làm việc 7 ngày |
| Group Facebook về freelance và các nghề (designer, marketing) | Trung bình (B) | 0 đồng | **KHOẢNG TRỐNG:** chưa xác định được tên và quy mô group lớn nhất |
| **Microsoft Store** (Việt Nam và quốc tế) | Thấp-trung bình, nhưng đúng nền tảng | 0 đồng (phí developer một lần) | Khám phá tự nhiên kém. Có ích để tạo lòng tin và cập nhật dễ |
| **AlternativeTo** (trang "Microsoft To Do alternatives"), **Product Hunt** | Cao với D (ý định cao) | 0 đồng | Đưa Snow Rise vào danh sách thay thế To Do **trước 30/06/2027**. Cần bản tiếng Anh |
| **r/ClaudeAI**, **r/ClaudeCode**, Discord của Anthropic, marketplace plugin hoặc skill Claude Code | Cao với E | 0 đồng | Kênh quốc tế cho tính năng agent. Hợp với kiểu ra mắt "show-and-tell" |
| **r/microsoftsoftware**, **r/productivity**, **r/windows** | Trung bình với D | 0 đồng | Luật chống tự quảng bá nghiêm |
| Group Facebook và cộng đồng AI Việt Nam (người dùng ChatGPT, Claude) | Trung bình với E ở Việt Nam | 0 đồng | **KHOẢNG TRỐNG:** chưa tìm thấy group Claude hoặc Claude Code Việt Nam có quy mô xác minh được |
| Bạn bè và đồng nghiệp giới thiệu (người dùng sớm) | Cao | 0 đồng | [Opinion] Kênh thực tế nhất khi ngân sách marketing gần 0 |

---

## Rủi ro "chỉ có desktop"

**Bằng chứng nghiêng về "cần mobile":**
- Lưu lượng web ở Việt Nam: mobile 63,53%, desktop 35,59% (StatCounter, 06/2026) [Data, T1 cho số đo của chính nó].
- Người Việt dùng app trên điện thoại 7,3 giờ/ngày, gần 29 app/tuần (Q&Me, 03/2025 ⚑ sát ngưỡng) [Data, T2]. 87,3% dân số dùng điện thoại di động (Khảo sát mức sống 2025) [Data, T1 qua báo chí].
- Việc giao và nhắc qua Zalo, mà Zalo chủ yếu dùng trên điện thoại. Một ngày làm việc của dân văn phòng thường "bắt đầu bằng Zalo hoặc Teams trước cả email" [T3, bài blog của Lark, không phải khảo sát].
- Ở thị trường app to-do nói chung, đồng bộ giữa desktop và mobile là tiêu chí đánh giá hàng đầu (Zapier, MakeUseOf, review trên Capterra) [T2/T3]. Microsoft To Do, thứ nhóm D đang mất, vốn đồng bộ miễn phí trên mọi nền tảng.
- 39% không ngắt được khỏi công việc sau giờ làm, nghĩa là việc theo họ ra khỏi bàn làm việc [Data, T2].

**Bằng chứng nghiêng về "desktop vẫn đủ cho nhóm chính":**
- Nhóm A và B làm việc trên máy tính 8–10 giờ/ngày. 29% làm hơn 48 giờ/tuần [Data, T1]. Lập kế hoạch ngày và time-blocking diễn ra lúc ngồi vào bàn [Assumption].
- 87,3% desktop ở Việt Nam chạy Windows, nên Windows native khớp nơi họ làm việc.
- **Lối thoát có sẵn:** khi việc được xếp lịch vào Google Calendar, người dùng **xem được trên điện thoại qua app Google Calendar** mà Snow Rise không cần app mobile [Opinion: đây là biện pháp giảm nhẹ quan trọng nhất].

**Đánh giá [Opinion]:** Không có khảo sát nào đo trực tiếp "thiếu app mobile có làm người Việt loại bỏ app kế hoạch không". Đây là **KHOẢNG TRỐNG DỮ LIỆU lớn nhất**. Mức rủi ro được đánh giá là **cao với việc giữ chân người dùng** (ghi nhanh việc lúc ra ngoài, xem việc buổi sáng trên điện thoại), và **trung bình với việc thu hút người dùng ban đầu** (người dùng desktop vẫn thử). Đề xuất kiểm sớm: (1) hỏi 10–15 người thuộc nhóm A và B "lần cuối bạn thêm việc là lúc nào, ở đâu, trên thiết bị gì". (2) Đo tỉ lệ bỏ app ở tuần 2 của nhóm dùng thử. (3) Cân nhắc một đường ghi nhanh từ điện thoại tối thiểu (vd gửi việc vào Google Tasks hoặc Calendar rồi đồng bộ về), thay cho một app mobile đầy đủ.

---

## Khoảng trống dữ liệu

1. **Tỉ lệ người Việt dùng app to-do hoặc planner** (TickTick, Notion, Google Tasks, Microsoft To Do) và mức chi cho phần mềm năng suất cá nhân: không tìm thấy khảo sát công khai (Q&Me có báo cáo về app nhưng không tách mục này).
2. **Mức độ thiếu app mobile làm người dùng loại bỏ app** ở Việt Nam: không có dữ liệu.
3. **Số freelancer trong các nghề số** ở Việt Nam: ILO xác nhận không có thống kê chính thức. Con số 33 triệu là lao động phi chính thức nói chung.
4. **Số người dùng Microsoft To Do** (MAU, lượt tải): Microsoft không công bố. Trang Google Play không đọc được trong phiên này.
5. **Số người dùng Claude Code**: các nguồn T3 mâu thuẫn (2 triệu so với 6,8 triệu WAU). Không có số theo quốc gia. Báo cáo Economic Index của Anthropic không công bố chỉ số cho Việt Nam.
6. **Cơ cấu nghề theo tỉnh** (HN và HCM): bảng trong báo cáo LĐVL 2024 bị vỡ định dạng khi trích, nên tỉ lệ 35% là giả định.
7. **Tên và quy mô** group Facebook freelancer, group Claude Việt Nam và YouTuber năng suất Việt Nam: chưa xác minh.
8. **Tỉ lệ knowledge worker Việt Nam dùng laptop Windows ở công ty, so với Mac**: chỉ có thị phần hệ điều hành trên desktop nói chung.

---

## Cờ cảnh báo (Flags)

### Cờ đỏ
- 🔴 **Mobile-first và Zalo-first** ở Việt Nam mâu thuẫn trực tiếp với "chỉ có desktop": 63,5% lưu lượng web từ mobile, giao việc qua Zalo trên điện thoại. Nếu không có đường ghi việc từ điện thoại (hoặc tối thiểu là Google Calendar làm "cửa sổ mobile"), tỉ lệ giữ chân sẽ bị đe doạ.
- 🔴 **Nhóm D xung đột với chiến lược tiếng Việt trước**: cơ hội To Do có hạn chót 30/06/2027. Nếu bản tiếng Anh và trình nhập dữ liệu To Do không kịp trước khoảng Q2/2027 thì cơ hội này coi như mất.
- 🔴 **Không có dữ liệu Việt Nam về hành vi chọn và trả tiền cho app năng suất**: 5 tiêu chí mua đều là giả định. Phải phỏng vấn trước khi chốt định vị và giá.

### Cờ vàng
- 🟡 **Nhóm E ở Việt Nam rất nhỏ** (~3–15 nghìn [Estimate]). Tính năng agent là điểm khác biệt, nhưng không thể là động cơ tăng trưởng ở Việt Nam.
- 🟡 **Số người dùng Claude Code mâu thuẫn** giữa các nguồn T3 (2 triệu và 6,8 triệu). Chỉ dùng như khoảng.
- 🟡 **Dữ liệu Anphabe về kinh tế tự do** (53%) có từ 2022 ⚑, mẫu là người dùng nền tảng của Anphabe, nên không đại diện cho cả nước.
- 🟡 **"33 triệu freelancer"** (VietnamNet) là lao động phi chính thức, dễ bị dùng sai để thổi phồng thị trường.
- 🟡 **StatCounter về chatbot AI trên desktop ở Việt Nam** (Gemini 85,5%, ChatGPT 1,7%, 11/2026) trông bất thường, có lẽ do cách đo. Không dùng.
- 🟡 **Nhóm C dễ kéo sản phẩm sang tính năng nhóm.** Nên loại khỏi nhóm mục tiêu của bản 1.0.
- 🟡 **Rủi ro niềm tin vào side project một người**, nhất là sau vụ Microsoft khai tử To Do. Local-first và có export là câu trả lời, cần nói rõ khi truyền thông.

---

## Nguồn

| # | Nguồn | URL | Tier | Ngày nguồn | Ngày truy cập |
|---|---|---|---|---|---|
| 1 | TCTK: Báo cáo Điều tra Lao động Việc làm 2024 (cơ cấu nghề, trình độ, thu nhập) | https://www.nso.gov.vn/wp-content/uploads/2026/05/02-Sach-Bao-cao-lao-dong-viec-lam-tieng-Viet.pdf | T1 | dữ liệu 2024, phát hành 05/2026 | 06/12/2026 |
| 2 | TCTK: Thông cáo báo chí dân số, lao động, việc làm quý IV và năm 2025 | https://www.nso.gov.vn/du-lieu-va-so-lieu-thong-ke/2026/01/thong-cao-bao-chi-ve-tinh-hinh-dan-so-lao-dong-viec-lam-quy-iv-va-nam-2025/ | T1 | 01/2026 | 06/12/2026 |
| 3 | TCTK: Bức tranh phát triển doanh nghiệp Việt Nam năm 2025 | https://www.nso.gov.vn/du-lieu-va-so-lieu-thong-ke/2026/01/buc-tranh-phat-trien-doanh-nghiep-viet-nam-nam-2025/ | T1 | 01/2026 | 06/12/2026 |
| 4 | VCCI: DNNVV chiếm gần 98% tổng số doanh nghiệp | https://www.vcci.com.vn/tin-tuc/chiem-gan-98-tong-so-doanh-nghiep-doanh-nghiep-nho-va-vua-dang-o-dau-trong-nen-kinh-te | T2 | 2025 | 06/12/2026 |
| 5 | ILO: Pilot survey in Viet Nam: defining digital platform employment | https://www.ilo.org/resource/article/pilot-survey-viet-nam-promising-start-defining-digital-platform-employment | T1 | 20/09/2024 ⚑ | 06/12/2026 |
| 6 | VietnamNet: Vietnam's freelance workforce needs legal protections | https://vietnamnet.vn/en/vietnam-s-freelance-workforce-needs-legal-protections-and-insurance-2415157.html | T2 | 2025 | 06/12/2026 |
| 7 | VnExpress International: Freelancing becomes increasingly popular among professionals (Anphabe) | https://e.vnexpress.net/news/trend/freelancing-becomes-increasingly-popular-among-professionals-4544186.html | T2 | 11/2022 ⚑ | 06/12/2026 |
| 8 | Lao Động: 55,1% người có từ 2 nguồn thu nhập tham gia kinh tế tự do (Anphabe 2024) | https://news.laodong.vn/cong-doan/trong-lao-dong-co-tu-2-nguon-thu-nhap-tro-len-551-tham-gia-nen-kinh-te-lam-viec-tu-do-1582560.ldo | T2 | 2025 | 06/12/2026 |
| 9 | VnExpress International: Young Vietnamese workers embrace "right to disconnect" (Anphabe, Navigos, khảo sát độc giả, trích dẫn) | https://e.vnexpress.net/news/life/trend/young-vietnamese-workers-embrace-right-to-disconnect-after-office-hours-5105765.html | T2 | 09/08/2026 | 06/12/2026 |
| 10 | VnExpress: Không dám tan làm đúng giờ | https://vnexpress.net/khong-dam-tan-lam-dung-gio-5107733.html | T2 | 28/08/2026 | 06/12/2026 |
| 11 | VnExpress International: Employees trade higher pay for weekends with families (TCTK 2024 về giờ làm) | https://e.vnexpress.net/news/life/trend/employees-trade-higher-pay-for-weekends-with-families-5084628.html | T2 | 14/06/2026 | 06/12/2026 |
| 12 | Vietcetera: Vietnam was once among the world's top 20 for working hours (ILO, khảo sát làm cuối tuần) | https://vietcetera.com/en/vietnam-was-once-among-the-worlds-top-20-for-working-hours-could-that-change | T2 | 12/06/2026 | 06/12/2026 |
| 13 | VnExpress: Vì sao nhiều người trẻ từ chối "cống hiến" sau tan ca (Anphabe, Cốc Cốc Research) | https://vnexpress.net/mat-tich-sau-gio-lam-5101820.html | T2 | 2026 | 06/12/2026 |
| 14 | Vietcetera: Notion có gì mà xôm thế? (Notion Việt Nam hơn 84 nghìn thành viên) | https://vietcetera.com/onboardy/notion-co-gi-ma-xom-the | T2 | 18/10/2021 ⚑ | 06/12/2026 |
| 15 | VnExpress International: Vietnamese turning away from pirated software, shared accounts | https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-turning-away-from-pirated-software-shared-accounts-5076552.html | T2 | 22/05/2026 | 06/12/2026 |
| 16 | VCCI News: Use of Unlicensed Software at 78% in Vietnam (BSA) | https://vccinews.com/news/33486/.html | T2 | ~2016–2018 ⚑ | 06/12/2026 |
| 17 | VnExpress International: Vietnamese spend $1.7M on Claude, $7.1M on ChatGPT (Sensor Tower) | https://e.vnexpress.net/news/tech/vietnam-innovation/vietnamese-spend-1-7m-on-claude-7-1m-on-chatgpt-5115931.html | T2 | 03/09/2026 | 06/12/2026 |
| 18 | Bizhub/VNS: 78% người Việt đã dùng công cụ AI | https://bizhub.vietnamnews.vn/vietnamese-embrace-ai-78-have-used-ai-tools-local-platforms-gain-ground-post383046.html | T2 | 2026 | 06/12/2026 |
| 19 | Anthropic Research: Claude Code expertise (30% session từ nghề không phải phần mềm) | https://www.anthropic.com/research/claude-code-expertise | T1 | 16/06/2026 | 06/12/2026 |
| 20 | Anthropic Economic Index, 09/2025 (địa lý; không có AUI cho Việt Nam) | https://www.anthropic.com/research/anthropic-economic-index-september-2025-report | T1 | 09/2025 | 06/12/2026 |
| 21 | Anthropic Economic Index, 01/2026 | https://www.anthropic.com/research/anthropic-economic-index-january-2026-report | T1 | 15/01/2026 | 06/12/2026 |
| 22 | Cryptobriefing: Codex surges to 6M users, overtakes Claude Code's 2M | https://cryptobriefing.com/codex-surges-6m-users-overtakes-claude-code/ | T3 | 13/07/2026 | 06/12/2026 |
| 23 | Second Talent: Claude AI statistics (6,8 triệu WAU Claude Code, 08/2026) | https://www.secondtalent.com/resources/claude-ai-statistics/ | T3 | 09/2026 | 06/12/2026 |
| 24 | Thurrott: Microsoft will retire its To Do app in June 2027 | https://thurrott.com/cloud/344071/microsoft-will-retire-its-to-do-app-on-in-june-2027 | T2 | 11/2026 | 06/12/2026 |
| 25 | Windows Latest: Microsoft is shutting down To Do, tells personal users to "choose another" app | https://windowslatest.com/2026/11/19/microsoft-is-killing-to-do-and-telling-you-to-choose-another-app-after-it-reportedly-paid-up-to-200-million-for-wunderlist-and-killed-it-for-to-do | T2 | 19/11/2026 | 06/12/2026 |
| 26 | Neowin: Microsoft is killing off To Do in 2027, leaving personal users without a replacement | https://neowin.net/news/microsoft-is-killing-off-to-do-in-2027-leaving-personal-users-without-a-replacement | T2 | 11/2026 | 06/12/2026 |
| 27 | The Next Web: Microsoft is retiring To Do, and personal users get no replacement (TickTick, Todoist phản ứng) | https://thenextweb.com/news/microsoft-to-do-retiring-planner-personal-accounts-wunderlist | T2 | 11/2026 | 06/12/2026 |
| 28 | TechCrunch: Microsoft to finally shut down Wunderlist | https://techcrunch.com/2019/12/09/microsoft-to-finally-shut-down-to-do-list-app-wunderlist-on-may-6-2020 | T2 | 12/2019 ⚑ | 06/12/2026 |
| 29 | AlternativeTo: Microsoft To Do alternatives | https://alternativeto.net/software/microsoft-to-do/ | T3 | 2026 | 06/12/2026 |
| 30 | PCWorld: Microsoft is killing To Do, here's where to move your data | https://www.pcworld.com/article/3294529/microsoft-is-killing-to-do-heres-where-to-move-your-data.html | T2 | 11/2026 | 06/12/2026 |
| 31 | StatCounter: Platform market share (website traffic), Viet Nam | https://gs.statcounter.com/platform-market-share/website-traffic/viet-nam | T1 (số đo của chính nó) | 06/2026 | 06/12/2026 |
| 32 | StatCounter: AI chatbot market share, desktop, Viet Nam (dữ liệu bất thường, không dùng) | https://gs.statcounter.com/ai-chatbot-market-share/desktop/viet-nam | T1 (cờ vàng) | 11/2026 | 06/12/2026 |
| 33 | DataReportal: Digital 2025 Vietnam | https://datareportal.com/reports/digital-2025-vietnam | T2 | 02/2025 ⚑ | 06/12/2026 |
| 34 | DataReportal: Digital 2026 Vietnam (85,6 triệu người dùng internet) | https://datareportal.com/reports/digital-2026-vietnam | T2 | 2026 | 06/12/2026 |
| 35 | Lao Động: Người Việt ngày càng phụ thuộc mạng xã hội khi mua sắm, khám phá (Screen Time, Digital Vietnam 2025) | https://news.laodong.vn/cong-nghe/nguoi-viet-ngay-cang-phu-thuoc-mang-xa-hoi-khi-mua-sam-kham-pha-1627471.ldo | T2 | 2025 | 06/12/2026 |
| 36 | Q&Me: Vietnam mobile app popularity 2025 (7,3 giờ/ngày) | https://qandme.net/en/report/viet-nam-mobile-app-popularity-2025.html | T2 | 03/2025 ⚑ (sát ngưỡng) | 06/12/2026 |
| 37 | VietnamNet: More than 80% of Vietnam's population uses smartphones | https://vietnamnet.vn/en/more-than-80-of-vietnam-s-population-uses-smartphones-2537308.html | T2 | 2026 | 06/12/2026 |
| 38 | Lark blog: phần mềm quản lý công việc cho doanh nghiệp Việt (Zalo là không gian làm việc của SME) | https://www.larksuite.com/vi_vn/blog/best-task-management-software-for-retail | T3 (bên có lợi ích) | 2025 | 06/12/2026 |
| 39 | Zapier: The best to do list apps (tiêu chí đồng bộ đa nền tảng) | https://zapier.com/blog/best-to-do-list-apps/ | T2 | 2026 | 06/12/2026 |
