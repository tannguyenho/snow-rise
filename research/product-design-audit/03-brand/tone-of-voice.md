# Giọng điệu

**Phase:** 5 · Brand
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (dựa trên giọng văn sẵn có và bản đồ ngôn ngữ của nghiên cứu)

---

Giọng văn giao diện đã có rule ở `design/.rules/DESIGN-GUIDELINE.md` mục "Giọng văn": sentence case, xưng "bạn" khi cần, câu ngắn mở đầu bằng động từ, không chấm than, lỗi nói đủ hai ý. File này **mở rộng** sang marketing (trang chủ, mạng xã hội, email) và đối chiếu với ngôn ngữ người dùng ở `01-discovery/target-audience.md`.

## Tính cách

| Tính từ | Nghĩa trong thực tế |
|---|---|
| **Bình tĩnh** | Không gấp, không giục. Không dùng "ngay!", "đừng bỏ lỡ", đếm ngược |
| **Ấm** | Nói như một người đồng nghiệp tử tế, không như hệ thống. Ghi nhận việc đã xong, không nhắc việc chưa xong |
| **Gọn** | Một ý một câu. Một câu dẫn mỗi màn (`CONTEXT.md` mục 5) |
| **Tinh tế** | Hiện đại, sang một chút: chọn chữ kỹ, không lóng, không emoji trong giao diện. Khớp tính cách founder muốn cho thương hiệu |

## Nguyên tắc: là / không là

| Chúng tôi là | Chúng tôi không là |
|---|---|
| Nói về kết quả: "tối được nghỉ", "nhẹ đầu" | Nói về cảm giác tội lỗi hay thất bại của người dùng. Người Việt không diễn đạt nỗi đau bằng chữ "tội lỗi" (`target-audience.md`) |
| Ghi nhận: "Hôm nay bạn đã xong 4 việc" | Chấm điểm, xếp hạng, streak |
| Nói thẳng việc đã xảy ra: "Đã chuyển 3 việc sang ngày mai" | Nói giảm hoặc vòng vo |
| Khiêm tốn về AI: "Agent đề xuất, bạn chọn" | Hứa AI "làm hết thay bạn" (Motion, Gemini đã nói vậy) |
| Rõ về dữ liệu: "Dữ liệu nằm trên máy bạn" | Thuật ngữ kỹ thuật với người dùng phổ thông: "local-first", "CRDT", "MCP" |
| Tiếng Việt tự nhiên | Pha tiếng Anh ngoài thuật ngữ đã chốt |

## Mẫu văn bản

**Tiêu đề trang chủ**
- Chính: "Mỗi sáng biết hôm nay làm gì. Tối được nghỉ."
- Phụ: "App lập kế hoạch ngày cho Windows. Mục tiêu ở đầu ngày, việc dở tự sang hôm sau, dữ liệu nằm trên máy bạn."
- Nút: "Tải từ Microsoft Store"

**Thông báo lỗi** (theo rule: việc gì không làm được + làm gì tiếp)
- "Không kết nối được lịch Google. Kết nối lại trong Cài đặt › Lịch."
- "Không lưu được bản sao lưu vì ổ đĩa đầy. Chọn thư mục khác để lưu."

**Toast** — "Đã chuyển 2 việc dở sang ngày mai · Hoàn tác"

**Lời nhắc cuối ngày** — "Khép ngày nhé? Bạn đã xong 5 việc hôm nay."

**Bài mạng xã hội (build-in-public)**
> Mình làm 2 công ty và một dự án riêng. Danh sách việc lúc nào cũng dài hơn ngày. Nên mình đang làm một app lập kế hoạch cho Windows: sáng chọn vài việc theo mục tiêu, việc chưa xong tự sang hôm sau, không bị tô đỏ. Đây là màn Hôm nay bản đầu tiên. Bạn lập kế hoạch ngày bằng gì?

**Email cho khách hàng (sau khi đặt trước)**
> Cảm ơn bạn đã đặt trước Snow Rise.
> Bạn sẽ nhận bản beta trước ngày ra mắt. Gói trọn đời của bạn gồm mọi bản cập nhật [theo điều khoản cuối cùng].
> Nếu bạn đổi ý, trả lời email này để được hoàn tiền, không cần lý do.

## Từ vựng

| Nên dùng | Tránh | Lý do |
|---|---|---|
| việc, việc dở, chuyển sang hôm sau, còn dở từ hôm qua | task, việc trễ, việc quá hạn (khi không có hạn chót), overdue, rollover, carry-over | `context/GLOSSARY.md`; P1 |
| khép ngày, tối được nghỉ, nhẹ đầu | hoàn thành 100%, năng suất tối đa, đừng bỏ lỡ | Giọng bình tĩnh; bản đồ ngôn ngữ C1 |
| mục tiêu, mảng (khi giải thích channel cho người mới) | KPI, OKR | Persona không phải quản lý |
| dữ liệu nằm trên máy bạn, chạy cả khi mất mạng | local-first, offline-first | Người dùng phổ thông không tìm bằng chữ "local-first" (D1) |
| agent, trợ lý (khi nói chung) | tên chứa "Claude" | Rule giọng văn; [ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md) |

## Mâu thuẫn trong repo cần chốt

`design/.rules/DESIGN-GUIDELINE.md` mục "Giọng văn" dặn **giữ nguyên tiếng Anh** các thuật ngữ "task, backlog, channel, timebox, rollover, series" trên giao diện, và ví dụ toast "Đã chuyển 3 task vào Lưu trữ". Trong khi đó `context/GLOSSARY.md` lấy **"Việc"** làm thuật ngữ chuẩn, ghi `_Avoid_: task`, và tránh "Rollover, carry-over". PRD cũng dùng "việc". Với persona chính (không phải dân công nghệ) và định vị "bằng tiếng Việt", **khuyến nghị theo glossary**: "việc" trên giao diện; chỉ giữ "channel", "timebox" nếu không có từ Việt ổn [Opinion]. Sửa rule thuộc folder `design/` và cần founder chốt; file này không tự sửa.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện.

**Cờ vàng (Yellow Flags):**
- Mâu thuẫn "task" và "việc" giữa `DESIGN-GUIDELINE.md` và `GLOSSARY.md`.
- Mẫu email hứa hoàn tiền; cần kiểm cổng thanh toán (VietQR) có hoàn tiền được không.

## Nguồn
- `design/.rules/DESIGN-GUIDELINE.md`, `context/GLOSSARY.md`, `context/CONTEXT.md`; `01-discovery/target-audience.md`, `raw/customer-voice.md`, `raw/channels.md`; `02-strategy/positioning.md`.
