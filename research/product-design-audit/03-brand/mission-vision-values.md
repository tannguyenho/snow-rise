# Sứ mệnh, tầm nhìn, giá trị

**Phase:** 5 · Brand
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (dựa trên định vị Phase 4 và nguyên tắc sẵn có trong `context/CONTEXT.md`; chưa kiểm với người dùng)

---

Đầu vào: định vị "App lập kế hoạch ngày cho Windows", bằng tiếng Việt, câu chào hàng "Mỗi sáng biết hôm nay làm gì, tối được nghỉ" (`02-strategy/positioning.md`, founder xác nhận 06/12/2026); tagline có sẵn "Every morning, a fresh start."; năm nguyên tắc thiết kế ở `context/CONTEXT.md` mục 5.

## Sứ mệnh: 3 phương án

| # | Sứ mệnh | Nhấn vào | Hợp khi |
|---|---|---|---|
| M1 | **Giúp người làm nhiều việc mỗi sáng biết hôm nay làm gì, và mỗi tối được nghỉ.** | Kết quả hằng ngày, đúng câu chào hàng | Muốn sứ mệnh dùng thẳng trong marketing (khuyến nghị) |
| M2 | Giúp người bận rộn lập kế hoạch vừa sức, để công việc không lấn hết đời sống. | Cân bằng, "đủ là đủ" | Muốn sứ mệnh dẫn tới tầm nhìn dài hạn (đo cân bằng, sức chứa) |
| M3 | Làm công cụ lập kế hoạch nhẹ, nhanh, thuộc về người dùng, trên chiếc máy họ làm việc mỗi ngày. | Sản phẩm: native, dữ liệu trên máy | Muốn sứ mệnh dẫn quyết định kỹ thuật |

## Tầm nhìn: 3 phương án

| # | Tầm nhìn | Ghi chú |
|---|---|---|
| V1 | **Một ngày làm việc kết thúc đúng lúc, và không ai mang việc dở theo vào giấc ngủ.** | Truyền cảm hứng, đáng tin, khớp dữ liệu 51,2% người Việt khó ngừng nghĩ về việc sau giờ làm (ICC 2026, mẫu 211) [Data, T2] (khuyến nghị) |
| V2 | Đời sống được lên kế hoạch ngang hàng công việc. | Khớp hướng dài hạn ở `CONTEXT.md` mục 2 (đo cân bằng); hơi trừu tượng |
| V3 | Mỗi buổi sáng là một khởi đầu sạch. | Gần tagline; dễ nhớ nhưng ít định hướng quyết định |

## Giá trị vận hành

Mỗi giá trị kèm một ví dụ nó giúp ra quyết định. Lấy từ nguyên tắc sẵn có và phát hiện Phase 3.

1. **Đủ là đủ.** Ít tính năng mỗi màn, một câu dẫn mỗi màn. *Quyết định:* tính năng mới phải thay thế một thứ cũ hoặc nằm sau một bước, không thêm vào màn chính. Căn cứ: người dùng chê TickTick, Notion vì rối (P3, `01-discovery/target-audience.md`).
2. **Không trách người dùng.** Việc chưa xong không đỏ, không streak, không số đếm. *Quyết định:* màu đỏ chỉ cho lỗi, quá tải, quá hạn của hạn chót và thao tác xoá (`design/.rules/DESIGN-GUIDELINE.md`). Mọi chữ trên giao diện nói việc gì đã xảy ra, không nói người dùng "trễ".
3. **Dữ liệu là của người dùng.** Chạy trên máy, xuất được mọi lúc, định dạng mở. *Quyết định:* không thêm tính năng bắt dữ liệu rời máy mà người dùng không bật; không khoá dữ liệu sau gói trả phí. Căn cứ: P6 và bài học To Do.
4. **Nhanh như một app của máy.** Mở là dùng. *Quyết định:* ưu tiên thời gian mở app và bộ nhớ hơn hiệu ứng; mọi thao tác chính có phím tắt. Căn cứ: người dùng To Do đòi "fast, smooth, and native" [Data, C1].
5. **AI giúp, người quyết.** Agent là tuỳ chọn; app dùng đủ không có nó; mọi thay đổi của agent xem lại và hoàn tác được. *Quyết định:* không đặt agent vào đường chính của người mới; không có tính năng nào chỉ chạy được qua agent. Căn cứ: phản ứng với việc bị ép dùng Copilot (P7); [ADR-0025](../../../docs/adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md).

**Khuyến nghị:** M1 + V1 + năm giá trị trên. Founder chọn hoặc phối lại.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện.

**Cờ vàng (Yellow Flags):**
- Giá trị 3 ("không khoá dữ liệu sau gói trả phí") ràng buộc ranh giới Miễn phí/Pro ở `02-strategy/business-model.md`: tự sao lưu ở Pro thì được, xuất dữ liệu phải luôn miễn phí.
- Sứ mệnh và tầm nhìn chưa được nói thử với người dùng.

## Nguồn
- `02-strategy/positioning.md`, `01-discovery/target-audience.md`, `raw/customer-voice.md`; `context/CONTEXT.md` mục 5; `design/.rules/DESIGN-GUIDELINE.md`; ADR-0025.
