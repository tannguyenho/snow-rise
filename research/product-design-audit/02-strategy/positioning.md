# Định vị (April Dunford)

**Phase:** 4 · Strategy
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–Thấp (các lựa chọn thay thế và thuộc tính có nguồn; giá trị và khách hàng mục tiêu chưa kiểm với người dùng)

---

## 1. Lựa chọn thay thế cạnh tranh

Nếu Snow Rise không tồn tại, persona chính sẽ làm gì (`01-discovery/target-audience.md`, `competitor-landscape.md`):

| Lựa chọn | Phổ biến | Vì sao họ giữ | Gãy ở đâu |
|---|---|---|---|
| **TickTick bản miễn phí** | Cao ở VN (được Tinhte, Voz đề xuất nhiều nhất) | Có tiếng Việt, Windows, widget, miễn phí | Rối; free khoá Calendar view, tối đa 9 list |
| **Google Calendar + Keep hoặc "Cloud của tôi" trên Zalo** | Rất cao | Miễn phí, đã có sẵn trên điện thoại | Không có danh sách việc thật, không thấy tổng thể ngày |
| **Notion** | Trung bình (thử rồi bỏ) | Mạnh, linh hoạt | Nặng, chậm ("chờ trang tải hết 30 giây"), phải tự dựng hệ thống |
| **Microsoft To Do** | Trung bình | Đơn giản, miễn phí, đa thiết bị | **Khai tử 30/06/2027** |
| **Giấy, Excel, không làm gì** | Cao | Không tốn gì | Không nhắc, không trôi, không thấy tuần |
| Sunsama | Rất thấp ở VN | Nghi thức calm | 17–22 USD/tháng, không free |

**Đối thủ thật là TickTick free và "Google Calendar + Zalo"**, không phải Sunsama [Opinion].

## 2. Thuộc tính độc nhất

Chỉ giữ những gì **có thật và lựa chọn thay thế không có**. Đã loại MCP, local-first, hoàn tác vì đối thủ đã có (`competitor-landscape.md`).

| Thuộc tính | So với lựa chọn thay thế | Độc nhất tới mức nào |
|---|---|---|
| **App Windows native (Tauri), nhẹ** | TickTick, Todoist, Sunsama là app web đóng gói hoặc chưa rõ; Super Productivity, dayGLANCE là Electron | Trung bình: Musli cũng có desktop Windows |
| **Giao diện và cách nói bằng tiếng Việt, hiểu người Việt** (làm 7 ngày, channel cho nhiều công ty) | Chỉ TickTick có tiếng Việt | Cao trong nhóm calm planner |
| **Mục tiêu đứng đầu ngày**, card mục tiêu có việc, kế hoạch và thực tế | TickTick, To Do, Calendar không có; Hyperfocus có nhưng chỉ Mac | Trung bình |
| **Việc dở trôi có chủ đích**, không gạch đỏ, không streak | TickTick, Todoist dồn đỏ; To Do xoá My Day lúc nửa đêm | Trung bình (nhiều indie app nhỏ cũng làm) |
| **Channel = mảng đời** | Không ai đặt khái niệm này ở trung tâm | Trung bình; chưa thấy người dùng tự đòi |
| **Dữ liệu trên máy, chạy offline** | Lợi thế so với TickTick, Notion, Sunsama; không so với Super Productivity, Musli | Thấp–Trung bình |
| **Agent chủ động trên Claude Code của người dùng**, ghi nhớ thói quen, chạy theo lịch | Chưa thấy ai có agent chủ động; MCP bị gọi thì nhiều người có | Cao về tính năng, nhưng nhóm dùng được rất nhỏ |

## 3. Giá trị

| Thuộc tính | → Giá trị cho khách hàng |
|---|---|
| Native, nhẹ | Mở ra là dùng, không chờ tải, không ngốn RAM khi đang làm việc khác |
| Tiếng Việt | Không phải "dịch" app trong đầu; cách gọi đúng với đời mình |
| Mục tiêu đầu ngày | Mỗi sáng biết việc nào thật sự quan trọng, không chỉ việc nào gấp |
| Việc dở trôi có chủ đích | **Tối được nghỉ**: việc chưa xong đã có chỗ đi, không phải nghĩ tiếp |
| Channel | Thấy ngay mảng nào đang bị bỏ quên (gia đình, sức khoẻ, việc phụ) |
| Dữ liệu trên máy | Yên tâm dữ liệu là của mình; app không biến mất cùng dữ liệu như To Do |
| Agent chủ động | Kế hoạch tuần có sẵn mỗi sáng thứ Hai, đúng thói quen của mình |

## 4. Khách hàng mục tiêu

Người quan tâm nhất tới những giá trị này, theo thứ tự:

1. **Người Việt làm nhiều mảng, ngồi laptop Windows cả ngày**, đã bỏ dở Notion hoặc thấy TickTick rối, muốn có buổi tối cho mình. Đặc điểm khiến họ quan tâm hơn người khác: **có ít nhất hai mảng việc** (nên channel có nghĩa) và **làm việc chính trên PC** (nên native Windows có nghĩa).
2. **Người dùng sớm:** người làm thiết kế, sản phẩm, công nghệ đã trả tiền cho Claude; quan tâm agent và dữ liệu cục bộ.
3. **Theo cơ hội:** người dùng Windows nói tiếng Anh rời To Do (chỉ khi có bản tiếng Anh và trình nhập).

## 5. Hạng mục thị trường

**Chọn hạng mục có sẵn kèm định ngữ:** **"App lập kế hoạch ngày cho Windows"** (tiếng Anh: "daily planner for Windows").

Lý do:
- "App lập kế hoạch", "to-do list" là thứ người ta đã đang tìm; autocomplete có "app to do list trên máy tính / windows", "phần mềm nhắc việc trên màn hình desktop" [Data, `raw/channels.md`].
- Định ngữ "cho Windows" đặt giá trị native lên trước và loại sẵn người dùng Mac (anti-persona).
- **Không** chọn "calm productivity" làm hạng mục: Product Hunt cho thấy app trả tiền với thông điệp calm gần như vô hình; người Việt không tìm bằng chữ "calm" hay "tội lỗi". Calm là **giọng điệu**, không phải hạng mục.
- **Không** chọn "AI planner": đông, và Gemini làm miễn phí.

## Câu định vị

**Cho** người Việt làm nhiều mảng việc trên laptop Windows,
**những người** thấy TickTick rối, Notion nặng, còn Google Calendar và Zalo không cho thấy tổng thể ngày,
**Snow Rise là** app lập kế hoạch ngày cho Windows
**giúp** mỗi sáng biết hôm nay làm gì và tối được nghỉ.
**Khác với** TickTick, Snow Rise đặt mục tiêu lên đầu ngày, để việc dở tự trôi sang hôm khác mà không bị trách, và chạy nhẹ ngay trên máy bạn.

## Ghi chú về các khác biệt cũ

`context/CONTEXT.md` mục 2 đặt bốn khác biệt theo thứ tự: (1) agent, (2) Windows native + local-first, (3) mục tiêu đứng đầu ngày, (4) không tội lỗi. Dựa trên Phase 3, thứ tự nên đổi thành: **Windows native + tiếng Việt → mục tiêu đứng đầu ngày → việc dở trôi có chủ đích (tối được nghỉ) → agent (cho người dùng sớm)** [Opinion]. Nếu founder đồng ý, sửa `CONTEXT.md` theo quy trình của `context/CLAUDE.md`; file này không tự thay đổi CONTEXT.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không thuộc tính nào độc nhất ở mức Cao mà cũng có nhóm khách hàng lớn: tiếng Việt là mạnh nhất, agent thì nhóm quá nhỏ.

**Cờ vàng (Yellow Flags):**
- Musli (desktop Windows) và Hyperfocus (goals-first) có thể lấp dần khoảng trống nếu ra bản Windows hoặc tiếng Việt.
- Câu định vị chưa được kiểm bằng lời của người dùng thật.

## Nguồn
- `01-discovery/competitor-landscape.md`, `target-audience.md`, `industry-trends.md`; `raw/channels.md`, `raw/customer-voice.md`; `context/CONTEXT.md`.
