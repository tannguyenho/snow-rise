# Go-to-Market

**Phase:** 4 · Strategy
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–Thấp (kênh có nguồn; hiệu quả kênh và mốc thời gian là giả định)

---

## Chiến lược ra mắt

**Ở đâu:** Việt Nam trước, TP.HCM và Hà Nội; phát hành qua **Microsoft Store + winget** và landing page tiếng Việt.

**Tới ai trước:** 30 người dùng beta từ group năng suất, Notion Việt Nam và người quen của founder thuộc persona chính; trong đó có vài người dùng Claude để thử agent.

**Thế nào:**
1. **Kiểm nhu cầu trước khi build hết** (điều kiện 1 của `01-discovery/research-gate.md`): phỏng vấn, landing page, đặt trước gói trọn đời 799.000đ.
2. **Build-in-public:** founder chia sẻ quá trình làm (thiết kế, quyết định trong ADR) trên group và video ngắn. Creator năng suất VN rất mỏng (không ai trên 100k follower), nên founder phải tự làm nội dung [Data, `raw/channels.md`].
3. **Ra mắt một vòng lõi** (điều kiện 2): Hôm nay, mục tiêu, Drift, Thêm việc nhanh, Google Calendar. Phần còn lại ra theo đợt, mỗi đợt là một lý do để đăng bài lại.
4. **Không quảng cáo trả phí**: CAC 130–210 USD > LTV 60–100 USD [Estimate, `market-analysis.md`].

**Quyết định về cửa sổ To Do (điều kiện 5)** — hai nhánh, chọn **trước 02/2027**:
- **Nhánh A (khuyến nghị):** bỏ cửa sổ quốc tế; chỉ viết bài tiếng Việt "Thay thế Microsoft To Do" (chưa có bài tiếng Việt nào, autocomplete có "microsoft to do tiếng việt") và làm trình nhập To Do khi Microsoft công bố định dạng xuất.
- **Nhánh B:** nhắm người dùng nói tiếng Anh: cần bản tiếng Anh, trình nhập, Store và thu tiền quốc tế (Polar hoặc Microsoft Store) xong trước ~04/2027 [Data, `raw/geographic.md`]. Chỉ chọn nếu vòng lõi tiếng Việt đã chạy ổn trước 02/2027.

## Kế hoạch 100 khách hàng đầu tiên

"Khách hàng" ở đây là **người trả tiền** (gói năm hoặc trọn đời). Với chuyển đổi 3%, 100 người trả tiền cần khoảng 3.000 người dùng thử [Estimate]; con số này nhiều khả năng mất **6–12 tháng** sau ra mắt [Opinion].

| Bước | Nguồn | Mục tiêu | Cách làm |
|---|---|---|---|
| 1 | Người quen, mạng lưới founder | 10–15 người phỏng vấn, 5–10 người đặt trước | Phỏng vấn theo `references/customer-interview.md`; cuối buổi mời đặt trước 799.000đ |
| 2 | Group Facebook năng suất, Notion VN | 30 beta, 20–40 đặt trước | Xin phép admin; bài build-in-public có ảnh màn hình thật; không spam (Tinhte cấm quảng bá) |
| 3 | SEO tiếng Việt | 300–1.000 lượt đọc/tháng sau 3–6 tháng | 2 bài trụ cột: "Thay thế Microsoft To Do trên Windows", "Phần mềm nhắc việc trên máy tính"; 1 bài "Time blocking là gì" |
| 4 | Microsoft Store + winget | Nguồn cài đặt nền | Tên, mô tả, ảnh bằng tiếng Việt; từ khoá "lập kế hoạch", "nhắc việc", "to do" |
| 5 | Người bán template Notion VN (Annie Hoang, Notionking, Một đám mây, QuocHuyCreator, notion.hung) | 3–5 đối tác affiliate | Hoa hồng 30–40% doanh thu năm đầu + tặng gói trọn đời [Estimate, D1] |
| 6 | Video ngắn của founder (TikTok, YouTube Shorts, Reels) | 3 video/tuần | "Cách mình lên kế hoạch tuần khi làm 2 công ty", "Khép ngày lúc 7 giờ tối" |
| 7 | Thư mục plugin Claude, r/ClaudeAI | 20–50 người dùng sớm quốc tế | Plugin Claude Code của Snow Rise; thư mục chính thức nhận MCP local [Data, T1] |

## Kênh tăng trưởng, xếp theo tác động và chi phí

| Hạng | Kênh | Tác động | Chi phí | Thời gian tới kết quả | Căn cứ |
|---|---|---|---|---|---|
| 1 | SEO tiếng Việt (nhắc việc trên máy tính, thay thế To Do) | Cao | Thời gian | 2–6 tháng | Autocomplete có gợi ý; kết quả hiện bị Lark, ClickUp, MISA chiếm nhưng thiên về nhóm [Data, D1] |
| 1 | Microsoft Store + winget | Trung bình–Cao | Miễn phí | Ngay khi phát hành | ~250 triệu người dùng/tháng; đối thủ lớn không đầu tư [Data, D1] |
| 1 | Group năng suất, Notion VN | Cao lúc đầu | Miễn phí | Vài tuần | 84k+ thành viên (số 2021 ⚠) |
| 1 | Video ngắn founder tự quay | Trung bình | Thời gian | 1–3 tháng | 39% người Việt thường xem video review [Data, T2] |
| 2 | Affiliate với người bán template Notion | Trung bình | 30–40% doanh thu | 1–2 tháng | Sunsama mạnh nhờ creator [Data, T3] |
| 2 | Plugin Claude, r/ClaudeAI | Thấp với persona chính; cao với người dùng sớm | Miễn phí | Vài tuần | Lệch persona chính (dev nói tiếng Anh) |
| 2 | AlternativeTo | Thấp–Trung bình | Miễn phí | Vài tuần | Trang To Do có 410 app thay thế |
| 3 | SEO tiếng Anh ngách ("Microsoft To Do alternative for Windows", "planner for Windows") | Trung bình nếu có tiếng Anh | Thời gian | 6–12 tháng | Có thể tới sau mốc To Do tắt |
| 3 | Product Hunt | Thấp cho app trả tiền | Miễn phí | Một ngày | App trả tiền với thông điệp calm gần như vô hình [Data, C2]; góc "Windows-native, thay To Do" có sức kéo hơn |
| — | **Tránh:** quảng cáo trả phí, Tinhte quảng bá, "Sunsama alternative", Google Workspace Marketplace, thư mục connector Claude (cần MCP remote) | | | | [Data, D1] |

## Đối tác và hệ sinh thái

- **Microsoft Store:** kênh phân phối và cổng thu tiền gói tháng. Cần kiểm tài khoản cá nhân có bán được không.
- **Google:** xác minh OAuth Calendar ≥6 tuần trước ra mắt công khai (trần 100 người dùng trọn đời project khi chưa xác minh).
- **Anthropic:** thư mục plugin Claude cho người dùng sớm; giữ email xác nhận ngày 04/12/2026.
- **Cộng đồng Tauri:** đăng lên awesome-tauri, showcase: kênh uy tín kỹ thuật, ít người dùng.

## Dòng thời gian và cột mốc

Mốc là đề xuất [Opinion]; điều chỉnh theo thời gian founder có (chưa biết, `00-intake/brief.md`).

| Mốc | Thời gian | Nội dung | Cột mốc đo được |
|---|---|---|---|
| M0 | 12/2026 – 01/2027 | Phỏng vấn 10–15 người; landing page; đặt trước gói trọn đời; chốt vòng lõi | ≥10 cuộc phỏng vấn; ≥4/5 xác nhận vấn đề; ≥20 email; ≥5 đơn đặt trước có trả tiền |
| M1 | 01 – 02/2027 | Quyết định nhánh A/B cho cửa sổ To Do; nộp xác minh Google OAuth | Quyết định ghi thành ADR |
| M2 | ~Q1–Q2/2027 | Beta vòng lõi cho 30 người | ≥60% beta dùng ≥3 ngày tuần đầu |
| M3 | ~Q2/2027 | Ra mắt tiếng Việt trên Microsoft Store | 500 người dùng sau 3 tháng; giữ chân tuần 4 ≥25% [`raw/geographic.md`] |
| M4 | ~Q4/2027 | Đánh giá go/no-go cho việc bán | ~~100~~ **30 người trả tiền** (sửa ở Phase 8: kịch bản cơ sở chỉ ~25–30 người sau 6 tháng bán, `05-financial/revenue-model.md`); chuyển đổi ≥3% |

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Kế hoạch phụ thuộc vào việc cắt phạm vi bản 1.0; với 12 nhóm Bắt buộc, M2–M3 không khả thi trong 2027 [Opinion].

**Cờ vàng (Yellow Flags):**
- Founder phải tự làm creator; tốn thời gian cạnh tranh với thời gian build.
- SEO chậm 2–6 tháng, có thể tới sau mốc To Do tắt.
- Kênh cộng đồng có thể chặn bài quảng bá; nội quy group chưa đọc được.
- Plugin Claude và Reddit lệch persona chính.

## Nguồn
- `01-discovery/raw/channels.md` (D1), `raw/geographic.md` (D2), `raw/competitor-gtm.md` (B3); `01-discovery/market-analysis.md`, `target-audience.md`, `research-gate.md`.
