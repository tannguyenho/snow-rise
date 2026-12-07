# Value Proposition

**Phase:** 4 · Strategy
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình cho nỗi đau (có nguồn); Thấp cho mức độ khớp (chưa kiểm với người dùng)

---

## Hồ sơ khách hàng (persona chính, `01-discovery/target-audience.md`)

**Jobs**
| Loại | Job | Căn cứ |
|---|---|---|
| Chức năng | Sáng ra chọn vài việc quan trọng từ lịch, tin nhắn, trong đầu | Sunsama Trustpilot "pulls it ALL into one place" [Data, T3] |
| Chức năng | Việc chưa xong tự sang hôm khác, không mất dấu | P2 [Data] |
| Chức năng | Ghi nhanh hoặc nhận nhắc ngay trên desktop, không rời chương trình | Voz 2021 ⚠ [Data, T1] |
| Chức năng | Xem và thêm việc khi mất mạng | Sunsama offline 231 vote [Data] |
| Cảm xúc | Mở app thấy nhẹ, không bị trách | P1 [Data] |
| Cảm xúc | Tối được dừng nghĩ về việc | 51,2% khó ngừng nghĩ về việc (ICC 2026, mẫu 211) [Data, T2] |
| Cảm xúc | Yên tâm dữ liệu là của mình, app không biến mất | P6; vụ To Do [Data] |
| Xã hội | Có cảm giác kiểm soát trước sếp và gia đình | [Assumption] |

**Nỗi đau** (xếp theo khả năng dẫn tới trả tiền, `target-audience.md`)
1. App quá rối, quản lý thành một việc nữa (P3).
2. Mất Microsoft To Do, mệt vì phải chuyển app (P4).
3. Giá thuê bao kiểu Mỹ quá cao (P5).
4. Phụ thuộc cloud: chậm, không offline, dữ liệu không thuộc về mình (P6).
5. Việc dở dồn thành đống đỏ hoặc biến mất (P2).
6. Thấy tội lỗi khi mở app (P1): có thật, yếu về hành vi mua.
7. Nhiều vai, kiệt sức (P8): có thật, ít gắn trực tiếp với app.

**Lợi ích mong muốn**
- Bắt buộc: thêm việc nhanh, thấy việc hôm nay, không mất dữ liệu.
- Kỳ vọng: gắn với Google Calendar, chạy nhanh, tiếng Việt tự nhiên.
- Mong muốn: thấy việc nào phục vụ mục tiêu nào; tuần cân đối giữa các mảng.
- Bất ngờ: một buổi tối "khép ngày" thấy nhẹ; agent nhớ thói quen và đề xuất kế hoạch đúng ý.

## Bản đồ giá trị

| Nỗi đau | Thuốc giảm đau | Tính năng trong PRD |
|---|---|---|
| P3 quá rối | Một màn Hôm nay, một câu dẫn mỗi màn, ít lựa chọn | Nguyên tắc thiết kế "Ít chữ", "Chậm có chủ đích" (`context/CONTEXT.md` mục 5) |
| P4 mất To Do | App Windows native, gọn kiểu To Do, có trình nhập | Trình nhập **chưa có trong PRD** |
| P5 giá cao | Miễn phí đủ dùng; Pro 399.000đ/năm, trọn đời | — |
| P6 phụ thuộc cloud | Dữ liệu SQLite trên máy, chạy offline, xuất/nhập, sao lưu | ADR-0001, ADR-0009, nhóm Dữ liệu |
| P2 việc dở | Việc dở hiện ké ở đầu danh sách hôm nay; sau 4 ngày vào Drift | ADR-0007, ADR-0015 |
| P1 tội lỗi | Không gạch đỏ, không streak, không số đếm ở header | ADR-0015; PRD mục 1 |
| P8 nhiều vai | Channel = mảng đời, mục tiêu theo tuần | ADR-0016, ADR-0004 |

| Lợi ích | Thứ tạo lợi ích |
|---|---|
| Thêm việc nhanh | Cửa sổ Thêm việc nhanh bằng phím toàn cục, mặc định vào Drift |
| Nhìn thấy trên điện thoại | Timebox đồng bộ sang lịch "Snow Rise" trên Google Calendar ([ADR-0027](../../../docs/adr/0027-vong-doi-lich-snow-rise.md)) |
| Thấy việc phục vụ mục tiêu | Mục tiêu đứng đầu ngày, card mục tiêu có việc, kế hoạch và thực tế |
| Không rời chương trình | Widget nổi trên desktop |
| Agent hiểu mình | Agent ghi nhớ thói quen, chạy theo lịch, trên Claude Code của người dùng (Pro, tuỳ chọn) |

## Mức độ khớp

- **Khớp tốt:** P3, P6, P2 có tính năng giải trực tiếp, đã có FR.
- **Khớp một nửa:** P4 thiếu trình nhập To Do; nhóm rời To Do còn cần đa thiết bị, list chung gia đình, Outlook.
- **Khớp nhưng yếu về giá trị bán:** P1, P8. Đây là linh hồn sản phẩm nhưng không phải lý do mua (`target-audience.md`).
- **Chỗ hở lớn nhất:** "dùng được ở nơi mình cần" (tiêu chí mua thứ 2): chỉ có desktop, dựa vào Google Calendar để xem trên điện thoại.

## Tuyên bố giá trị một câu

**Tiếng Việt:** "Snow Rise giúp người làm nhiều việc mỗi sáng biết hôm nay làm gì và tối được nghỉ, bằng một app lập kế hoạch Windows gọn, tiếng Việt, dữ liệu nằm trên máy."

**Tiếng Anh (cho giai đoạn sau):** "A calm daily planner for Windows: goals first, unfinished work rolls forward quietly, and your data stays on your PC."

## Bằng chứng và tín hiệu uy tín

Hiện có:
- Kiến trúc local-first, không tài khoản: dễ chứng minh bằng cách xuất file, chạy offline.
- Tài liệu sản phẩm công khai được (ADR, PRD) làm nội dung build-in-public.

Cần tạo trước khi ra mắt:
- 10–15 câu nói thật của người dùng beta (thay cho trích dẫn nghiên cứu).
- Số đo: app mở trong bao lâu, dùng bao nhiêu RAM so với TickTick, Notion (đáp đúng lời chê "ngốn RAM").
- Cam kết dữ liệu và "app sẽ không biến mất": xuất được mọi lúc, định dạng mở, chính sách giá kiểu manifesto (như Sunsama, `raw/competitor-gtm.md`).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Nỗi đau mà tuyên bố giá trị dựa vào nhiều nhất về cảm xúc (P1, P8) là nỗi đau yếu nhất về hành vi mua.

**Cờ vàng (Yellow Flags):**
- Trình nhập To Do chưa có trong PRD.
- Chưa có câu nói nào của người dùng thật về Snow Rise.

## Nguồn
- `01-discovery/target-audience.md`, `raw/customer-voice.md`, `raw/competitor-gtm.md`; `context/CONTEXT.md`; `docs/product/PRD.md`; ADR-0001, 0004, 0007, 0009, 0015, 0016, 0027.
