# Research Gate: đi tiếp hay không

**Phase:** 3.5 · Research Gate
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (sự kiện về thị trường chắc; bằng chứng khách hàng mỏng)

---

## Nghiên cứu tìm được gì

| Mảng | Phát hiện | Độ tin cậy |
|---|---|---|
| Quy mô | Mảng to-do và planner ~1,38 tỷ USD (2026). Calm planner prosumer chỉ 1–3 triệu USD ARR sau 6–12 năm. Năm 1 của Snow Rise thực tế **~3–4 nghìn USD ARR**; Việt Nam kịch bản giữa ~90 triệu đồng/năm | TAM Trung bình; còn lại Thấp |
| Cạnh tranh | Đông, phân mảnh. **Gần như mọi tính năng của Snow Rise đã có người làm**: MCP (Sunsama, Morgen, Todoist), MCP local + hoàn tác trên Windows (dayGLANCE), desktop offline mua một lần (Musli), goals-first local-first (Hyperfocus, Mac), "chạy với mọi agent" (Open Sunsama). Ở VN, TickTick có tiếng Việt, Windows, giá theo vùng | Cao |
| Khách hàng | Nỗi đau "tội lỗi" có thật nhưng **yếu về hành vi mua**; người Việt nói "quá tải, kiệt sức", không nói "tội lỗi". Lý do mua mạnh hơn: gọn, native Windows, giá hợp lý, dữ liệu trên máy. Mobile-first ở VN là rủi ro giữ chân. **Chưa có phỏng vấn nào được ghi lại** | Trung bình–Thấp |
| Thời điểm | **Microsoft To Do khai tử 30/06/2027**, tài khoản cá nhân không có thay thế. Cửa sổ có hạn, cần bản tiếng Anh, trình nhập, Store, thu tiền quốc tế trước ~04/2027. Big tech làm miễn phí "AI xếp ngày". Chính sách Anthropic biến động | Cao (sự kiện); Thấp (Snow Rise có kịp không) |

## Cân tín hiệu

**Tín hiệu mạnh nhất**
1. **Một sự kiện ép người dùng phải chuyển app, đã kiểm chắc:** Microsoft bỏ người dùng To Do cá nhân, đúng nền tảng Snow Rise chọn. Theo B2, thời điểm người ta chịu đổi app nhất là khi app cũ bị khai tử.
2. **Ô "trên máy + Windows + tiếng Việt" còn trống**, ở thị trường mà 87,3% desktop là Windows.
3. **Hình dạng kinh doanh khớp mục tiêu:** mảng này giết app gọi vốn mạo hiểm nhưng nuôi được app nhỏ tự thân. Founder muốn side project dùng cho mình, bán nếu tín hiệu tốt: trần thấp không phải vấn đề.

**Cờ đỏ nặng nhất**
1. **Không còn khác biệt về công nghệ.** Bốn khác biệt trong `context/CONTEXT.md` mục 2 đều đã có đối thủ làm ít nhất một phần. Thứ còn lại là định vị (calm, tiếng Việt) và chất lượng thực thi (thiết kế, Tauri nhẹ), không phải tính năng.
2. **Nỗi đau trung tâm chưa chứng minh được là lý do trả tiền**, và **chưa có bằng chứng người Việt trả tiền** cho app lập kế hoạch.
3. **Tốc độ.** Snow Rise chưa có code, phạm vi bản 1.0 là 12 nhóm Bắt buộc. Cả hai cửa sổ thời gian (To Do đến ~04/2027; MCP local trên Windows khoảng 12–24 tháng) đều đòi ra sớm hơn kế hoạch hiện tại.

Không cờ nào là **chí mạng** với mục tiêu "dùng cho mình trước, bán nếu tín hiệu tốt": founder vẫn có app mình cần. Nhưng với câu hỏi "có đáng bán không", điểm yếu nhất là chưa có bằng chứng khách hàng, và đó là thứ rẻ nhất để kiểm.

## Khuyến nghị: 🟡 Đèn vàng

Đi tiếp, với năm điều kiện. Thiếu điều kiện 1 và 2 thì Snow Rise vẫn đáng làm như công cụ cá nhân, nhưng chưa đáng đầu tư để bán.

1. **Có bằng chứng khách hàng trước khi build thêm.** Ghi lại 5+ cuộc trò chuyện đã có; phỏng vấn thêm để đủ 10–15 người thuộc persona chính. Cần thấy: nỗi đau được nêu không cần gợi ý, ít nhất vài người đang trả tiền hoặc tự chế cách xoay xở, và thiếu app mobile không phải lý do loại bỏ.
2. **Cắt bản 1.0 thành một vòng lõi** ra được trong vài tháng (Hôm nay, mục tiêu, Drift, Thêm việc nhanh, Google Calendar), thay vì 12 nhóm. Phần còn lại là bản sau.
3. **Định vị bằng Windows native + tiếng Việt + mục tiêu đầu ngày**, nói bằng kết quả ("nhẹ đầu", "tối được nghỉ"). Agent là phần cộng thêm cho người dùng sớm, không phải lời chào hàng.
4. **Thu tiền bằng gói năm và trọn đời**; gói tháng chỉ qua Microsoft Store hoặc bỏ.
5. **Quyết định rõ về cửa sổ To Do**: hoặc nhắm nó (bản tiếng Anh + trình nhập trước ~04/2027), hoặc bỏ hẳn. Nửa vời là mất cả hai.

**Điều cần đúng thì mới thành công:** người Việt làm nhiều mảng chịu trả ~400.000đ/năm cho một planner Windows gọn bằng tiếng Việt; và họ chấp nhận xem kế hoạch trên điện thoại qua Google Calendar thay vì app riêng.

## Hai hướng đang kéo ngược nhau

| | Việt Nam trước (đã chọn V1) | Người rời To Do |
|---|---|---|
| Cần gì | Tiếng Việt, giá VN, kênh cộng đồng Việt | Tiếng Anh, trình nhập To Do, Store, thu tiền quốc tế |
| Hạn | Không có | ~04/2027 |
| Doanh thu | Thấp (~90 triệu đồng/năm kịch bản giữa) | Cao hơn (giá USD), nhưng quen miễn phí và đã có Todoist nhập sẵn |
| Chứng minh được | Sản phẩm | Mô hình doanh thu |
| Rủi ro | Mobile-first; sức chi | Cần đa thiết bị, list chung gia đình, Outlook |

Mình nghiêng về **giữ Việt Nam trước để kiểm sản phẩm**, làm sẵn khung đa ngôn ngữ, và chỉ nhắm cửa sổ To Do nếu vòng lõi xong trước khoảng 02/2027 [Opinion].

## Quyết định của founder

**06/12/2026: Đi tiếp** với hướng V0 + V1 + V7 và 5 điều kiện trên. Founder **hoãn phỏng vấn khách hàng** (Phase 3.7): tài chính giữ ở Stage A, phỏng vấn thành thí nghiệm #1 ở Phase 8.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không còn khác biệt công nghệ; khác biệt nằm ở định vị và thực thi.
- Chưa có bằng chứng người Việt trả tiền cho app lập kế hoạch; chưa có phỏng vấn nào được ghi lại.
- Phạm vi 12 nhóm Bắt buộc chưa có code, không khớp với các cửa sổ thời gian.

**Cờ vàng (Yellow Flags):**
- Mobile-first ở Việt Nam.
- Rủi ro chính sách Anthropic với tính năng agent.
- Hai hướng thị trường kéo ngược nhau.

## Nguồn
- `01-discovery/market-analysis.md`, `competitor-landscape.md`, `target-audience.md`, `industry-trends.md`, `confidence-dashboard.md`, `verification-report.md`.
