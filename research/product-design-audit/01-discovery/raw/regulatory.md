# Bức tranh pháp lý & rủi ro nền tảng: Snow Rise

> **Phase:** 01-discovery (phát hiện thô) · **Agent:** A3 Pháp lý, tuân thủ & rủi ro nền tảng · **Ngày:** 06/12/2026 · **Độ tin cậy:** Trung bình (cao với văn bản Anthropic/Google chính chủ; thấp với số quota và chi phí) · 21 lượt tìm kiếm/đọc web chia 4 vòng.
> **Đây không phải tư vấn pháp lý.** Tài liệu tổng hợp nguồn công khai để định hướng sản phẩm; các điểm có hệ quả tiền bạc hoặc trách nhiệm pháp lý cần luật sư (Việt Nam và nơi bán hàng) xác nhận.
> Nhãn: [Data] số liệu/văn bản có nguồn · [Estimate] ước tính có giả định ghi rõ · [Assumption] giả định chưa kiểm · [Opinion] nhận định của agent.

---

## Rủi ro nền tảng Anthropic

### Dòng thời gian thay đổi chính sách (2024 – 12/2026)

| Ngày | Sự kiện | Nguồn |
|---|---|---|
| ~02/2024 | Anthropic về sau nói rằng lệnh cấm dùng OAuth của gói thuê bao ngoài sản phẩm chính chủ "đã có ít nhất từ 02/2024" | [Data] The Register 20/02/2026 |
| 28/07/2025 → 28/08/2025 | Thêm giới hạn tuần (7 ngày) chồng lên khung 5 giờ; Pro được công bố 40–80 giờ Sonnet/tuần | [Data] PeakClaude timeline (T3) |
| 28/08/2025 | Consumer Terms mới: dữ liệu Free/Pro/Max (kể cả Claude Code) được dùng huấn luyện nếu người dùng bật "Help improve Claude" (mặc định bật); lưu 5 năm nếu bật, 30 ngày nếu tắt | [Data] anthropic.com/news/updates-to-our-consumer-terms |
| 09/01/2026 | Anthropic triển khai kiểm tra phía server, chặn các "harness" bên thứ ba giả danh client Claude Code để dùng OAuth thuê bao (OpenCode, OpenClaw…). OpenCode gỡ hỗ trợ Claude vì "yêu cầu pháp lý của Anthropic" | [Data] VentureBeat, piunikaweb 09/01/2026, The Register |
| 19–20/02/2026 | Trang Legal & Compliance được sửa: "Using OAuth tokens obtained through Claude Free, Pro, or Max accounts in any other product, tool, or service — including the Agent SDK — is not permitted." | [Data] The Register 20/02/2026, alternativeto 02/2026 |
| 23–26/03/2026 | Áp dụng "giờ cao điểm" (5–11h sáng PT ngày thường) làm khung 5 giờ cạn nhanh hơn; ~7% người dùng bị ảnh hưởng, nhiều nhất là Pro | [Data] PeakClaude timeline (T3) |
| 04/04/2026 12:00 PT | Bắt đầu cưỡng chế: thuê bao không còn cover OpenClaw và harness bên thứ ba; muốn dùng thì mua "extra usage" hoặc API key | [Data] TechCrunch, VentureBeat, cybersecuritynews (bài đề ngày 04/04/2026) |
| 05/2026 | Anthropic nhân đôi giới hạn thuê bao cho Claude Code, bỏ giảm giờ cao điểm | [Data] tổng hợp nhiều trang (T3), chưa thấy nguồn chính chủ trong phiên |
| 13–14/05/2026 | Công bố: từ 15/06/2026, dùng "lập trình" (Agent SDK, **`claude -p`**, GitHub Actions, app bên thứ ba dựng trên Agent SDK) sẽ trừ vào **quỹ credit tháng riêng, không cộng dồn**: Pro $20, Max 5x $100, Max 20x $200, Team Premium $100/ghế, Enterprise Premium $200/ghế. Đồng thời "mở lại" OpenClaw nhưng chỉ trong quỹ này | [Data] VentureBeat 13/05/2026, The Register 14/05/2026, SiliconANGLE 14/05/2026 |
| 15/06/2026 | **Tạm dừng** đúng ngày dự kiến áp dụng: "We've paused the previously-announced changes… For now, nothing has changed: Claude Agent SDK, `claude -p`, and third-party app usage still draw from your subscription limits." | [Data] support.claude.com/en/articles/15036540; The New Stack, the-decoder |
| 13/09/2026 → 14/09/2026 | Hết đợt tăng tạm 50% giới hạn tuần; từ 14/09 giới hạn tuần Claude Code cố định cao hơn mức trước tháng 5 khoảng 25% (Pro, Max, Team) | [Data] tổng hợp (T3), chưa thấy nguồn chính chủ trong phiên |
| 07/10/2026 | "Monthly API credits" cho Max, Ultra, Team (không có Pro), dùng khi đăng nhập Agent SDK bằng API key của Console org liên kết | [Data] support.claude.com/en/articles/15036540 (cập nhật 30/10/2026) |
| Hiện tại (06/12/2026) | Trang Legal & Compliance nói rõ người dùng cuối **được** đăng nhập bản Claude Code gốc, không sửa đổi, bằng thuê bao của chính họ (xem trích dẫn bên dưới) | [Data] code.claude.com/docs/en/legal-and-compliance |

Ghi chú mâu thuẫn: brief giao việc ghi bài cybersecuritynews "Claude ends OpenClaw subscriptions" là 09/2026, nhưng nội dung bài đề ngày **04/04/2026**; "Saturday, September 5, 2026" chỉ là tiêu đề trang lúc crawl. [Data]

### Tình trạng hiện tại (06/12/2026)

**1. Một app desktop gọi `claude -p` của người dùng thì lượt chạy trừ vào đâu?**
[Data] Trừ vào **giới hạn thuê bao thường** (khung 5 giờ + giới hạn tuần), dùng chung với claude.ai, Claude Desktop và Claude Code mà người dùng tự dùng. Quỹ credit riêng chỉ đang "tạm dừng", chưa bị huỷ. Nếu người dùng đăng nhập bằng API key thì tính theo API (hoặc credit API tháng, chỉ cho Max/Ultra/Team).

**2. Trích văn bản quyết định (Legal & Compliance, đọc 06/12/2026, trang không ghi ngày cập nhật):**
- "Anthropic does not permit third-party developers to offer Claude.ai login into their own applications, or to route requests through Free, Pro, Max, or Ultra plan credentials on behalf of their users. Moreover, developers may not collect, store, or intermediate Claude.ai credentials or session tokens."
- "Nor does it prevent an end user from signing in to the unmodified Claude Code binary with their own Claude subscription, including where a platform hosts Claude Code…"
- "Unless we've mutually agreed otherwise, preinstalling or running Claude Code in your products or services… requires agreeing to our Commercial Terms of Service" và: binary không được sửa, không được tắt phương thức đăng nhập; không được trả tiền hộ, bán lại, trung gian lượt dùng.
- Tên: được nói bằng chữ thường rằng sản phẩm "runs Claude Code", nhưng không dùng tên/logo Claude Code, Anthropic trong tên sản phẩm, tên tính năng, logo.
- "Advertised usage limits for Pro, Max, and Ultra plans assume ordinary, individual usage of Claude Code and the Agent SDK."
- "Anthropic reserves the right to take measures to enforce these restrictions and may do so without prior notice."

[Opinion] Mô hình của Snow Rise (người dùng tự cài, tự đăng nhập qua luồng của Anthropic, app chỉ spawn binary gốc, không chạm token, không dùng tên Claude Code) khớp với ngoại lệ "end user signing in to the unmodified Claude Code binary". Văn bản 02/2026 từng ghi "including the Agent SDK — is not permitted"; văn bản hiện tại đã nới, tách rõ "Agent SDK → dùng API key" khỏi "binary Claude Code gốc → được". Snow Rise nên tiếp tục dùng binary chứ không chuyển sang Agent SDK với OAuth.

[Opinion] Hai điểm còn xám cần làm rõ: (a) câu "preinstalling or running Claude Code in your products" có thể bị hiểu là áp cho Snow Rise → nên chấp nhận Commercial Terms (tạo Console org, không tốn phí) và lưu email trả lời ngày 04/12/2026 của Anthropic làm bằng chứng, xin họ ghi rõ "desktop app spawn `claude -p` của người dùng"; (b) "ordinary, individual usage": nên để agent chạy khi người dùng bấm, tránh lịch chạy nền tự động dày đặc.

**3. Giới hạn bao nhiêu? Người dùng Pro ($20) chạy được bao nhiêu lượt lập kế hoạch/ngày?**
- [Data] Anthropic **không công bố** số token hay số tin nhắn cho Pro; chỉ có khung 5 giờ cuộn + giới hạn tuần, dùng chung mọi bề mặt Claude.
- [Data] Ước tính cộng đồng (T3, mâu thuẫn nhau): 10–40 prompt Claude Code/5 giờ trước 05/2026; ~45 hoặc ~90 tin chat/5 giờ sau khi nhân đôi; có nguồn nói ~450 tin. Độ tin cậy thấp.
- [Estimate] Giả định một lượt lập kế hoạch = một lời gọi `claude -p` với 6–12 vòng tool (đọc lịch qua MCP, đọc việc, ghi timebox), tương đương 1–3 "prompt Claude Code" của các ước tính cộng đồng. Khi đó Pro có thể chạy khoảng **5–30 lượt mỗi khung 5 giờ** nếu người dùng không dùng Claude vào việc khác. Nhu cầu thực tế của Snow Rise khoảng 3–6 lượt/ngày (lập buổi sáng + vài lần xếp lại) → **vừa trong Pro với người dùng nhẹ**; với người dùng vốn đã code bằng Claude Code nhiều thì agent Snow Rise sẽ hết lượt đúng lúc cần, nhất là giờ cao điểm Mỹ (tối ở Việt Nam ≈ 19h–01h ICT ngày thường, nếu cơ chế giờ cao điểm còn áp dụng).
- [Estimate] Kịch bản quỹ credit $20 được bật lại: giả định giá kiểu Sonnet $3/$15 mỗi triệu token vào/ra, cache read $0,30; một lượt ~300k token cache-read + 30k token vào mới + 5k token ra ≈ $0,25 (Opus ≈ $0,45). $20/tháng → **khoảng 40–80 lượt/tháng ≈ 1,5–3 lượt/ngày**. Không đủ cho thói quen xếp lại lịch nhiều lần trong ngày. (Giá model cuối 2026 là KHOẢNG TRỐNG DỮ LIỆU; con số chỉ để định cỡ.)
- [Data] Các trường quota (khung 5 giờ, 7 ngày) và context window mà app đọc từ stream-json **không có trong tài liệu chính thức** → có thể đổi tên/biến mất ở bất kỳ bản Claude Code nào.

**4. Lịch sử cho thấy rủi ro đổi tiếp cao cỡ nào?**
[Opinion] **Cao.** Trong 11 tháng của 2026 có ít nhất 6 lần thay đổi đáng kể về cách tính hoặc quyền dùng thuê bao (09/01, 20/02, 23/03, 04/04, 13/05, 15/06 tạm dừng, 07/10), phần lớn có hiệu lực ngay hoặc báo trước dưới 5 tuần. Lần 13/05 nhắm đích danh `claude -p` và "third-party apps" — đúng đường Snow Rise đang đi; chỉ được cứu vì Anthropic tạm dừng, với chữ "For now". Xu hướng: Anthropic muốn tách dùng "lập trình/agent" khỏi quỹ thuê bao chat.

**5. Tiền lệ app bên thứ ba bị chặn?**
[Data] Có: OpenCode (01/2026, gỡ hỗ trợ sau yêu cầu pháp lý), OpenClaw, NanoClaw và các harness khác bị cắt khỏi quỹ thuê bao từ 04/04/2026. Điểm khác: các tool đó **giả danh client** hoặc tự cầm OAuth token; Snow Rise gọi binary gốc. Chưa thấy tiền lệ app gọi binary gốc bị chặn. [Opinion] Nhưng Conductor (dựng trên Agent SDK, chạy binary) bị liệt kê trong nhóm phải trừ vào quỹ credit ở kế hoạch 13/05 → nếu kế hoạch đó quay lại, Snow Rise sẽ cùng số phận.

### Hệ quả cho khác biệt "agent trên Claude Code của người dùng"

- [Opinion] Về **pháp lý**: hiện được phép rõ ràng hơn so với 02/2026. Rủi ro bị cấm hẳn: Trung bình–thấp.
- [Opinion] Về **kinh tế**: rủi ro chính không phải bị cấm mà là bị **chuyển sang quỹ credit nhỏ** → giá trị cảm nhận của "dùng gói bạn đã có, không tốn thêm" có thể mất trong một thông báo.
- [Opinion] Về **kỹ thuật**: phụ thuộc trường stream-json không tài liệu + binary cập nhật tự động → hỏng tính năng hiển thị quota mà không báo trước.
- [Opinion] Khuyến nghị kiến trúc: (1) Lớp "nguồn AI" trừu tượng để cắm được API key của người dùng (BYOK) như đường lui; (2) thiết kế lượt agent tiết kiệm token (prompt ngắn, ít vòng tool, `--max-turns`); (3) hiển thị quota phải chịu được thiếu trường (ẩn đi thay vì lỗi); (4) app vẫn dùng được trọn vẹn khi không có agent; (5) theo dõi support.claude.com/en/articles/15036540 và trang Legal & Compliance (có thể dùng monitor tự động).

**Mức rủi ro tổng: CAO** (về kinh tế và tính liên tục), **Trung bình** (về pháp lý).

---

## Google Calendar OAuth

### Yêu cầu

| Hạng mục | Nội dung | Nhãn |
|---|---|---|
| Scope ghi lịch riêng "Snow Rise" | `calendar.app.created`: tạo lịch phụ và xem/sửa/xoá sự kiện trên lịch app tạo. Hạng **sensitive** | [Data] developers.google.com Calendar auth |
| Scope đọc lịch người dùng | `calendar.readonly` / `calendar.events.readonly`. Trang sensitive-scope-verification của Google lấy đúng "reading events stored in Google Calendar" làm ví dụ scope sensitive → coi là **sensitive** | [Data]; mâu thuẫn: một lần đọc trang Calendar auth bằng mô hình tóm tắt trả về "non-sensitive", lần đọc lại thì trang không có cột độ nhạy → bỏ kết quả đó |
| Scope restricted duy nhất của Calendar | `calendar.acls` (đổi quyền chia sẻ). Snow Rise không cần | [Data] |
| Chưa xác minh | Màn cảnh báo "unverified app" + **trần 100 người dùng mới, tính trọn đời project, không reset** | [Data] support.google.com/cloud/answer/7454865, /13463817 |
| CASA (đánh giá bảo mật bên thứ ba) | **Chỉ bắt buộc cho restricted scope**; sensitive không cần | [Data] support.google.com/cloud/answer/13463817 |
| Hồ sơ xác minh | Domain xác minh qua Search Console; homepage công khai mô tả app; privacy policy cùng domain, có cam kết tuân thủ Google API Services User Data Policy kèm Limited Use; video demo luồng OAuth và tính năng; giải trình từng scope và vì sao scope hẹp hơn không đủ | [Data] |
| Ngoại lệ | App cá nhân, project ở trạng thái "Testing", app nội bộ Workspace | [Data] |

### Limited Use và AI — điểm cần chú ý riêng

- [Data] Dữ liệu từ Google API chỉ dùng để cung cấp/cải thiện tính năng hướng người dùng nổi bật trong UI; cấm bán, cấm quảng cáo; với Workspace API, nhà phát triển phải cam kết không giữ dữ liệu để phát triển, cải thiện, huấn luyện model AI/ML không cá nhân hoá.
- [Data] Gói Free/Pro/Max của Anthropic: nếu người dùng bật "Help improve Claude", dữ liệu (kể cả qua Claude Code) được dùng huấn luyện và lưu 5 năm.
- [Opinion] Snow Rise chuyển dữ liệu lịch Google cho Claude qua tài khoản của chính người dùng → có thể rơi vào vùng xám của Limited Use (dữ liệu Google đi tới bên thứ ba có thể huấn luyện). Cần: (1) nêu rõ trong privacy policy và hồ sơ xác minh rằng dữ liệu lịch được gửi tới nhà cung cấp AI do người dùng chọn, chỉ khi người dùng gọi agent; (2) gửi tối thiểu trường cần thiết; (3) nhắc người dùng về cài đặt huấn luyện của Anthropic. Đây là điểm reviewer của Google có thể hỏi.

### Chi phí và thời gian

- [Data] Phí Google: $0. Brand verification 2–3 ngày làm việc (trang khác nói "vài phút"); sensitive scope: "up to 10 business days" (trang khác nói 3–5 ngày; trang unverified apps nói "có thể vài tháng"). Restricted (không áp dụng) 6 tuần + CASA hằng năm.
- [Estimate] Thực tế tính 2–6 tuần gồm chuẩn bị domain, homepage, privacy policy, quay video, và 1–2 vòng hỏi lại.
- [Estimate] Chi phí trực tiếp: domain ~$10–20/năm; homepage tĩnh $0; privacy policy tự viết hoặc dịch vụ mẫu $0–$300.

### Mốc phải làm

1. Ngay từ beta: tạo project OAuth riêng cho bản phát hành (đừng đốt trần 100 user bằng project dev). [Opinion]
2. Trước khi mở cho >100 người: xong brand + sensitive scope verification. Đặt mốc nộp hồ sơ **≥ 6 tuần trước ngày ra mắt công khai**. [Opinion]
3. Giữ scope ở mức `calendar.app.created` + một scope đọc; không xin `calendar` toàn quyền. [Opinion]
4. Khi thêm cloud sync (token hoặc dữ liệu lịch rời máy người dùng): cập nhật privacy policy, có thể phải xác minh lại; nếu sau này xin restricted scope (Gmail, Drive…) thì mới cần CASA. [Opinion]

KHOẢNG TRỐNG: thời hạn refresh token cho app ở trạng thái "Testing" (thường được nói là 7 ngày) chưa được đối chiếu nguồn chính chủ trong phiên này.

---

## Dữ liệu & quyền riêng tư

### Lúc ra mắt (local-only, không tài khoản, không server, không telemetry)

| Khung | Áp dụng? | Ghi chú |
|---|---|---|
| GDPR (EU) | [Opinion] Gần như ngoài phạm vi với **dữ liệu kế hoạch** vì nhà phát triển không thu, không lưu, không truy cập. Nhưng vẫn trong phạm vi với mọi thứ chạm tới nhà phát triển: website, kiểm tra cập nhật (IP), báo lỗi, email hỗ trợ, license key, thanh toán | Học giả và CNIL lưu ý nhà phát triển vẫn có thể là controller nếu kiểm soát logic app và kết nối mạng; household exemption chỉ áp cho cá nhân người dùng, không cho nhà phát triển thương mại [Data] chino.io, CNIL |
| CCPA/CPRA (California) | [Opinion] Không áp dụng: ngưỡng doanh thu (~$26,6 triệu/năm theo mức điều chỉnh 2025), hoặc ≥100.000 người tiêu dùng, hoặc ≥50% doanh thu từ bán dữ liệu | Ngưỡng là [Data] nhớ từ CPPA, **chưa đối chiếu trong phiên** |
| Luật BVDLCN Việt Nam 91/2025/QH15 (hiệu lực 01/01/2026) + Nghị định 356/2025/NĐ-CP (thay Nghị định 13/2023) | [Opinion] Áp dụng rất hẹp lúc ra mắt (giống GDPR: chỉ phần dữ liệu tới tay nhà phát triển) | Phạm vi ngoài lãnh thổ có: tổ chức nước ngoài xử lý dữ liệu công dân VN cũng chịu [Data] DFDL 08/04/2026 |
| EU AI Act | [Opinion] Không phải hệ thống rủi ro cao (lập kế hoạch cá nhân không nằm trong Phụ lục III). Có thể chịu nghĩa vụ minh bạch Điều 50 (cho biết người dùng đang tương tác với AI; nội dung do AI tạo) — áp dụng từ 02/08/2026, hệ thống đã có trên thị trường trước đó có hạn tới 02/12/2026 | [Data] Morgan Lewis, Goodwin 08/2026. Snow Rise không phải nhà cung cấp GPAI model; UI đã ghi rõ "agent" thì gần như đạt |

**Việc tối thiểu lúc ra mắt** [Opinion]: privacy policy công khai (Google và Microsoft Store đều bắt buộc), nêu rõ: dữ liệu nằm trong file SQLite trên máy; lịch Google đi thẳng Google ↔ máy; nội dung gửi cho Claude đi qua tài khoản Anthropic của người dùng và chịu điều khoản của Anthropic; không telemetry. Kiểm tra cập nhật/báo lỗi nếu có thì phải nêu và cho tắt.

### Khi có tài khoản, đồng bộ cloud, thanh toán (sau 1.0)

- **GDPR**: Snow Rise thành controller. Cần cơ sở pháp lý (hợp đồng), DPA với nhà cung cấp hạ tầng, cơ chế chuyển dữ liệu ra khỏi EU (SCC/DPF), quyền truy cập/xoá/xuất, báo vi phạm 72 giờ, có thể cần đại diện EU theo Điều 27 nếu không có cơ sở ở EU và phục vụ người EU thường xuyên. [Opinion]
- **Luật BVDLCN Việt Nam** [Data] DFDL: DPIA nộp trong 60 ngày từ khi bắt đầu xử lý, cập nhật 6 tháng/lần khi có thay đổi; **đánh giá tác động chuyển dữ liệu ra nước ngoài (TIA)** nộp trong 60 ngày nếu server ngoài VN; phải có DPO/bộ phận BVDLCN (hoặc thuê ngoài); đồng ý phải theo từng mục đích, im lặng không phải đồng ý; trả lời yêu cầu chủ thể trong 2 ngày làm việc, xoá trong 20 ngày. Phạt tới 3 tỷ đồng; vi phạm chuyển dữ liệu xuyên biên giới tới **5% doanh thu năm trước**. Miễn DPIA/TIA cho hộ kinh doanh, doanh nghiệp siêu nhỏ, **trừ khi** xử lý dữ liệu nhạy cảm hoặc "số lượng lớn chủ thể dữ liệu".
- **CCPA**: vẫn khó chạm ngưỡng. [Opinion]

### Tác động kiến trúc [Opinion]

1. Giữ local-first là "lá chắn tuân thủ" rẻ nhất: chừng nào nội dung kế hoạch không rời máy về server Snow Rise, gần như mọi khung trên đều nhẹ.
2. Cloud sync nên thiết kế **mã hoá đầu cuối** (server chỉ giữ blob mã hoá) → giảm mạnh nghĩa vụ và rủi ro rò rỉ; lưu ý dữ liệu tài khoản/thanh toán vẫn là dữ liệu cá nhân.
3. Chọn vùng lưu trữ và ghi sẵn luồng dữ liệu (data map) ngay khi thiết kế sync, vì hồ sơ TIA Việt Nam và GDPR cần đúng các thông tin đó.
4. Đưa thanh toán qua Merchant of Record để đẩy phần lớn dữ liệu thẻ/thuế sang bên khác.
5. Không thêm telemetry "tạm" trong 1.0: nó phá vỡ lời hứa và kéo theo nghĩa vụ.

---

## Phân phối, ký mã, thuế, nhãn hiệu

### Microsoft Store
- [Data] Từ 06/2025 cá nhân đăng ký tài khoản nhà phát triển **miễn phí** (trước $19). Phí cho công ty: KHOẢNG TRỐNG (trước đây ~$99 một lần, chưa đối chiếu).
- [Data] App không phải game: dùng hệ thống thanh toán riêng thì **giữ 100%**; dùng commerce của Microsoft thì Microsoft lấy **15%** (game 12%).
- [Data, chưa đối chiếu trong phiên] Gói MSIX nộp lên Store được Microsoft ký lại → không cần tự mua chứng chỉ cho kênh Store; gói MSI/EXE nộp Store vẫn phải tự ký bằng chứng chỉ CA tin cậy.
- [Assumption] Chính sách Store về app phụ thuộc phần mềm bên ngoài (người dùng phải tự cài Claude Code và có gói trả phí) cần đọc kỹ điều khoản 10.x; có thể phải ghi rõ trong mô tả. KHOẢNG TRỐNG.

### Ký mã cho bản tải trực tiếp
- [Data] Từ 01/03/2026 chứng chỉ ký mã tối đa **460 ngày** (CA/B Forum) → gia hạn hằng năm; DigiCert ngừng nhận >459 ngày từ 03/02/2026.
- [Data] Chứng chỉ **EV không còn được SmartScreen tin ngay**; OV hay EV đều phải tích luỹ danh tiếng → giai đoạn đầu người dùng vẫn có thể thấy cảnh báo "Windows protected your PC".
- [Data] Azure Artifact Signing (tên mới của Trusted Signing): Basic $9,99/tháng cho 5.000 chữ ký. **Chỉ cho tổ chức ở Mỹ, Canada, EU, Anh (có lịch sử ≥3 năm) và cá nhân ở Mỹ, Canada** → người sáng lập/doanh nghiệp ở Việt Nam hiện **không đủ điều kiện**.
- [Estimate] Chứng chỉ OV từ CA thương mại ~$200–500/năm, EV ~$300–700/năm (giá thay đổi theo đại lý; chưa đối chiếu trong phiên). Từ 2023 khoá phải nằm trên token phần cứng/HSM đám mây.
- [Opinion] Lộ trình rẻ nhất: ra mắt qua **Microsoft Store** (miễn phí, không cảnh báo SmartScreen), bản tải trực tiếp ký OV sau.

### Thuế bán phần mềm số xuyên biên giới
- [Data] Paddle và Lemon Squeezy đều thu **5% + $0,50/giao dịch** làm Merchant of Record (lo VAT/GST/sales tax toàn cầu); Lemon Squeezy cộng thêm 1,5% cho giao dịch quốc tế.
- [Data] Việt Nam: Nghị định 252/2026/NĐ-CP (hiệu lực 01/07/2026) siết quản lý thuế nhà cung cấp số nước ngoài; VAT dịch vụ số do nhà cung cấp nước ngoài bán vào VN tăng 5% → 10%. Liên quan khi Snow Rise bán qua MoR nước ngoài cho người dùng VN (MoR phải thu VAT VN).
- [Opinion] Người sáng lập ở VN bán ra quốc tế: MoR giải bài toán thuế phía người mua; phía người bán vẫn phải kê khai thu nhập tại VN (hộ kinh doanh hoặc doanh nghiệp). Điều kiện MoR chấp nhận người bán ở VN và kênh nhận tiền về VN: KHOẢNG TRỐNG — cần kiểm trực tiếp với Paddle/Lemon Squeezy (Lemon Squeezy đã thuộc Stripe; Stripe có sản phẩm MoR riêng).

### Nhãn hiệu "Snow Rise"
- [Data] Tìm web nhanh không thấy nhãn hiệu, app hay phần mềm nào tên "Snow Rise"; các nhãn gần: SNOW (Snow Software), SNOWFALL, SNOWLOGIC, SNOW COMMERCE — đều là phần mềm, chữ "SNOW" khá đông.
- KHOẢNG TRỐNG: **chưa tra được trực tiếp** USPTO, EUIPO TMview, WIPO Global Brand Database, Cục SHTT Việt Nam (các CSDL này không đọc được qua công cụ của phiên). Cần tra nhóm 9 (phần mềm tải về) và 42 (SaaS).
- [Data, nhớ, chưa đối chiếu trong phiên] USPTO: phí nộp cơ bản $350/nhóm từ 18/01/2025. [Estimate] Cục SHTT VN: khoảng 1–3 triệu đồng/nhóm nếu tự nộp; Madrid (WIPO) chỉ định nhiều nước ~$1.000–3.000.
- [Opinion] Nên nộp nhãn ở VN trước (nơi bắt đầu), rồi mở rộng qua Madrid trong 6 tháng hưởng quyền ưu tiên.

---

## Ước tính chi phí tuân thủ

Tất cả là [Estimate] trừ khi ghi khác; chưa gồm thời gian của team.

| Hạng mục | Tối thiểu lúc ra mắt (1.0, local-only) | Khi mở rộng (tài khoản, cloud, thanh toán, đa quốc gia) |
|---|---|---|
| Anthropic | $0 (chấp nhận Commercial Terms qua Console: $0) | $0 trực tiếp; chi phí ẩn nếu phải hỗ trợ BYOK/API |
| Google OAuth verification | $0 phí [Data] + domain ~$15/năm | $0 nếu chỉ sensitive; CASA chỉ khi xin restricted scope (KHOẢNG TRỐNG giá, thường được nói vài nghìn USD/năm) |
| Privacy policy, điều khoản | $0–300 (tự viết từ mẫu) | $1.000–3.000 cho luật sư rà một lần + cập nhật |
| Microsoft Store | $0 (cá nhân) [Data] | 0% nếu thanh toán riêng, 15% nếu dùng commerce Microsoft [Data] |
| Ký mã bản tải trực tiếp | $0 nếu chỉ Store; $200–500/năm nếu OV | $300–700/năm nếu EV; Artifact Signing $9,99/tháng chỉ khi có pháp nhân đủ điều kiện ở Mỹ/Canada/EU/Anh |
| Merchant of Record | — | 5% + $0,50 mỗi giao dịch [Data] (≈ 7,5% trên gói $20) |
| Bảo vệ dữ liệu VN | ~$0 | DPIA + TIA + DPO thuê ngoài: $1.000–5.000 lần đầu, rồi duy trì |
| GDPR | ~$0 | Đại diện EU (Điều 27) ~€1.000–3.000/năm nếu cần; DPA với nhà cung cấp hạ tầng: $0 |
| Nhãn hiệu | VN: 1–3 triệu đồng/nhóm; Mỹ $350/nhóm | Madrid nhiều nước ~$1.000–3.000 + phí theo nước |
| **Tổng** | **≈ $50–1.500 năm đầu** | **≈ $5.000–15.000 năm đầu mở rộng + 5–8% doanh thu cho MoR** |

---

## Đánh giá rủi ro

| Rủi ro | Mức | Lý do ngắn | Giảm thiểu [Opinion] |
|---|---|---|---|
| Anthropic chuyển `claude -p`/app bên thứ ba sang quỹ credit nhỏ | **Cao** | Đã công bố 13/05/2026, chỉ "tạm dừng" 15/06 với chữ "For now" | Lớp nguồn AI trừu tượng, BYOK, tối ưu token, app vẫn có giá trị khi không có agent |
| Giới hạn dùng chung làm agent hết lượt lúc cần | **Cao** (với người dùng Claude Code nặng) | Quota không công bố, dùng chung mọi bề mặt, từng có giờ cao điểm | Hiển thị quota, báo trước khi gần hết, lượt agent gọn |
| Anthropic cấm hẳn mô hình gọi binary gốc | **Trung bình–thấp** | Văn bản hiện tại cho phép rõ; có email xác nhận 04/12/2026; nhưng "có thể cưỡng chế không báo trước" | Chấp nhận Commercial Terms, lưu bằng chứng, không dùng tên Claude Code, chạy theo thao tác người dùng |
| Trường stream-json không tài liệu thay đổi | **Trung bình–cao** (kỹ thuật) | Không có cam kết ổn định | Parse phòng thủ, ẩn UI quota khi thiếu trường, test với mỗi bản Claude Code mới |
| Google verification chậm/bị từ chối | **Thấp–trung bình** | Chỉ sensitive, không CASA; nhưng trần 100 user trọn đời | Nộp sớm ≥6 tuần, scope hẹp, video rõ |
| Limited Use khi gửi lịch Google cho AI | **Trung bình** | Vùng xám: dữ liệu tới Anthropic, người dùng có thể đã bật huấn luyện | Công khai trong privacy policy và hồ sơ, gửi tối thiểu, chỉ khi người dùng gọi |
| GDPR/CCPA lúc ra mắt | **Thấp** | Không thu dữ liệu | Privacy policy rõ, không telemetry |
| GDPR + Luật BVDLCN VN khi có cloud | **Trung bình** | Thành controller; TIA nếu server ngoài VN; phạt tới 5% doanh thu | E2EE, data map, luật sư rà trước khi mở sync |
| EU AI Act | **Thấp** | Không rủi ro cao; chỉ minh bạch Điều 50 | Ghi rõ nội dung do agent đề xuất |
| SmartScreen/ký mã bản tải trực tiếp | **Trung bình** | Không đủ điều kiện Artifact Signing từ VN; EV không còn bỏ qua SmartScreen | Ưu tiên Microsoft Store; OV cho bản trực tiếp |
| Thuế xuyên biên giới | **Thấp** nếu dùng MoR; **Trung bình** nếu tự bán | VAT nhiều nước, VN 10% từ 07/2026 | MoR; kiểm tra MoR nhận người bán VN |
| Xung đột nhãn hiệu "Snow Rise" | **Trung bình** (chưa tra CSDL chính thức) | Chữ "SNOW" đông trong nhóm phần mềm | Tra USPTO/EUIPO/WIPO/Cục SHTT trước khi in thương hiệu; nộp VN sớm |

---

## Khoảng trống dữ liệu

1. Số token/số lượt cụ thể của Pro cho khung 5 giờ và tuần: Anthropic không công bố; mọi con số cộng đồng mâu thuẫn.
2. Giá model Claude cuối 2026 (để tính chính xác kịch bản quỹ credit).
3. Anthropic có lộ trình bật lại quỹ credit Agent SDK hay không, khi nào: chưa có thông báo sau 15/06/2026 ngoài "for now".
4. Trang Legal & Compliance không ghi ngày cập nhật; không biết chính xác thời điểm văn bản được nới so với 02/2026.
5. Nguồn chính chủ cho việc "nhân đôi giới hạn 05/2026" và "+25% giới hạn tuần từ 14/09/2026" (chỉ thấy ở trang tổng hợp).
6. Phân loại độ nhạy chính thức từng scope Calendar trong bảng của Google (một lần đọc trả về kết quả không đáng tin); thời hạn refresh token ở chế độ Testing.
7. Chính sách Microsoft Store về app yêu cầu phần mềm/thuê bao bên thứ ba; phí đăng ký cho công ty.
8. Giá chứng chỉ OV/EV hiện tại; giá CASA.
9. Điều kiện Paddle/Lemon Squeezy/Stripe MoR nhận người bán ở Việt Nam và kênh rút tiền.
10. Tra cứu nhãn hiệu "Snow Rise" trực tiếp trên USPTO, EUIPO, WIPO, Cục SHTT VN.
11. Nghĩa vụ thuế của người sáng lập tại VN khi bán phần mềm ra nước ngoài (hộ kinh doanh hay doanh nghiệp) và quy định lưu trữ dữ liệu trong nước (Nghị định 53/2022) nếu sau này có server.
12. Ngưỡng CCPA mới nhất (chưa đối chiếu trong phiên).

---

## Cờ cảnh báo

- Đề xuất giá trị "agent chạy trên gói Claude bạn đã có" có thể mất giá trị sau một thông báo của Anthropic (tiền lệ 13/05/2026). Không nên để mô hình Pro phụ thuộc hoàn toàn vào nó.
- Trần 100 người dùng trọn đời của Google OAuth chưa xác minh: phải nộp xác minh trước khi mở beta rộng.
- Gửi dữ liệu lịch Google sang Claude (người dùng có thể đã bật huấn luyện) là vùng xám Limited Use; reviewer Google có thể hỏi.
- Từ Việt Nam không dùng được Azure Artifact Signing; bản tải trực tiếp sẽ gặp SmartScreen giai đoạn đầu.
- Chưa tra CSDL nhãn hiệu chính thức cho "Snow Rise".

---

## Nguồn

Tier: T1 = chính chủ (Anthropic, Google, Microsoft, văn bản luật) · T2 = báo chí công nghệ uy tín, hãng luật/kiểm toán · T3 = blog, tổng hợp cộng đồng. Ngày = ngày bài/trang cập nhật (nếu có) · ngày truy cập 06/12/2026.

**Anthropic**
- https://code.claude.com/docs/en/legal-and-compliance — T1, không ghi ngày, đọc 06/12/2026
- https://support.claude.com/en/articles/15036540 — T1, cập nhật 30/10/2026
- https://www.anthropic.com/news/updates-to-our-consumer-terms — T1, 28/08/2025
- https://www.anthropic.com/legal/consumer-terms — T1 (được trang Legal dẫn; không đọc riêng trong phiên)
- https://www.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access — T2, 20/02/2026
- https://venturebeat.com/technology/anthropic-cracks-down-on-unauthorized-claude-usage-by-third-party-harnesses — T2, 01/2026
- https://piunikaweb.com/2026/01/09/anthropic-reportedly-blocking-non-official-claude-api-connections — T3, 09/01/2026
- https://alternativeto.net/news/2026/2/anthropic-officially-bans-using-subscription-authentication-for-third-party-claude-use — T3, 02/2026
- https://techcrunch.com/2026/04/04/anthropic-says-claude-code-subscribers-will-need-to-pay-extra-for-openclaw-support/ — T2, 04/04/2026
- https://cybersecuritynews.com/claude-ends-openclaw-subscriptions/ — T3, bài 04/04/2026 (tiêu đề trang 05/09/2026)
- https://venturebeat.com/ai/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch/ — T2, 13/05/2026
- https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748 — T2, 14/05/2026
- https://siliconangle.com/2026/05/14/anthropic-announces-programmatic-credit-pool-agentic-tool-use-rises/ — T2, 14/05/2026
- https://thenewstack.io/anthropic-pauses-claude-agent-sdk-subscription-change/ — T2, 06/2026 (403 khi đọc; dùng đoạn trích tìm kiếm)
- https://devops.com/anthropic-hits-pause-on-claude-agent-sdk-billing-change-for-now/ — T2, 06/2026 (403 khi đọc)
- https://the-decoder.com/anthropic-backs-off-unpopular-billing-overhaul-as-price-war-with-openai-looms/ — T2, 06/2026
- https://pforret.github.io/PeakClaude/timeline — T3, không rõ ngày
- https://dupple.com/learn/claude-usage-limits — T3, 2026
- https://www.ssdnodes.com/learn/how-many-tokens-does-claude-pro-include — T3, 2026

**Google**
- https://developers.google.com/workspace/calendar/api/auth — T1
- https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification — T1
- https://support.google.com/cloud/answer/13463817 — T1 (FAQ xác minh)
- https://support.google.com/cloud/answer/7454865 — T1 (Unverified apps)
- https://developers.google.com/terms/api-services-user-data-policy — T1
- https://developers.google.com/workspace/workspace-api-user-data-developer-policy — T1

**Quyền riêng tư & AI**
- https://english.luatvietnam.vn/dan-su/law-on-personal-data-protection-law-no-91-2025-qh15-405135-d1.html — T1 (bản dịch văn bản luật)
- https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html — T1 (bản dịch), 31/12/2025
- https://www.dfdl.com/insights/legal-and-tax-updates/vietnam-personal-data-protection-2026-what-foreign-organizations-need-to-know/ — T2, 08/04/2026
- https://www.ey.com/en_vn/technical/tax/tax-and-law-updates/legal-alert-march-2026-decree-no-356-2025-nd-cp-providing-detailed-guidance-for-implementation-of-personal-data-protection-law — T2, 03/2026
- https://fpf.org/wp-content/uploads/2026/01/January-2026-FPF-Issue-Brief-Making-Sense-of-Vietnams-Latest-Data-Protection-and-Governance-Regime-1.pdf — T2, 01/2026
- https://www.chino.io/post/do-we-avoid-gdpr — T3
- https://cnil.fr/sites/cnil/files/2025-05/recommendation-mobiles-app.pdf — T1 (cơ quan quản lý Pháp), 05/2025
- https://www.morganlewis.com/ja/blogs/sourcingatmorganlewis/2026/08/eu-ai-acts-transparency-rules-what-went-into-effect-on-2-august — T2, 08/2026
- https://goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force — T2, 08/2026

**Phân phối, ký mã, thuế, nhãn hiệu**
- https://windowsreport.com/you-wont-have-to-pay-a-fee-to-publish-apps-to-microsoft-store/ — T3, 2025
- https://www.tweaktown.com/news/80216/windows-11s-new-100-dev-revenue-share-is-for-apps-only-not-pc-games/index.html — T3, 2021
- https://www.windowscentral.com/game-developers-wont-get-keep-100-revenue-some-app-makers — T2
- https://azure.microsoft.com/en-us/pricing/details/trusted-signing/ — T1
- https://learn.microsoft.com/en-us/azure/artifact-signing/faq — T1
- https://learn.microsoft.com/en-us/answers/questions/5915697/can-an-irish-sole-trader-(non-incorporated)-qualif — T1 (Q&A Microsoft)
- https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options — T1
- https://knowledge.digicert.com/alerts/code-signing-certificates-459-day-validity — T1 (CA), 2026
- https://knowledge.digicert.com/alerts/ev-signed-application-showing-microsoft-defender-smartscreen-warnings — T1 (CA)
- https://cabforum.org/working-groups/code-signing/requirements/ — T1
- https://dodopayments.com/blogs/paddle-vs-lemon-squeezy/ — T3, 2026
- https://resources.rework.com/tools/billing-revenue/paddle-vs-lemon-squeezy — T3, 2026
- https://www.ey.com/en_vn/technical/tax/tax-and-law-updates/digital-tax-regulatory-update-in-vietnam — T2, 07/2026
- https://globaltaxnews.ey.com/news/2026-1464 — T2, 10/07/2026
- https://trademarks.justia.com/792/04/snow-79204469.html — T3 (tra nhãn gần)
