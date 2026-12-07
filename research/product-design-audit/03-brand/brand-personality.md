# Tính cách thương hiệu

**Phase:** 5 · Brand
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình–Thấp (dựa trên định vị và concept có sẵn; định hướng hình ảnh chưa được chốt trong repo)

---

Hiện trạng: `design/VISUAL-DIRECTION.md` ghi "chưa có mục nào được chốt". Đã có: brand màu cam, biểu tượng sáu mũi tên ghép thành bông tuyết, concept "Fresh snow, fresh start" (`context/CONTEXT.md` mục 1, 4); canvas "Snow Rise Concepts" với 6 hướng A–F, trong đó founder nghiêng về **F · Snow Luxe** (hiện đại, sang một chút, bo tròn) nhưng chưa chốt; nghiên cứu Pinterest ở `soucre/pinterest-concept-research.md`.

## Nguyên mẫu thương hiệu

**Chính: Người chăm sóc (Caregiver).** Snow Rise bảo vệ buổi tối và đời sống của người dùng khỏi công việc; không trách khi việc chưa xong. Khớp giá trị "Không trách người dùng" và tầm nhìn V1 (`mission-vision-values.md`).

**Phụ: Người hiền triết (Sage), ở mức nhẹ.** Mục tiêu đứng đầu ngày, nhìn lại tuần: giúp người dùng hiểu ngày của mình, không ra lệnh.

**Vì sao không chọn:**
- *Anh hùng (Hero)*: giọng "chinh phục ngày", năng suất tối đa (Motion, Akiflow). Ngược định vị.
- *Người thường (Everyman)*: hợp TickTick, To Do (đại chúng, miễn phí), nhưng mâu thuẫn với tính cách "sang một chút" founder muốn.
- *Người sáng tạo (Creator)*: hợp Notion (tự dựng hệ thống); Snow Rise cố tình gọn.

## Thuộc tính cảm xúc

Người dùng nên cảm thấy, theo thứ tự trong ngày:
1. **Sáng: rõ ràng.** Mở app là thấy mục tiêu và vài việc của hôm nay.
2. **Trong ngày: nhẹ.** Không bị dí; ghi nhanh rồi quay lại việc đang làm.
3. **Tối: được thả.** Việc dở đã có chỗ đi; khép ngày.
4. **Luôn: an toàn.** Dữ liệu ở trên máy mình; app không biến mất cùng dữ liệu.

## Gợi ý định hướng hình ảnh

Không phải thiết kế, chỉ là tính từ và tham khảo; quyết định cuối nằm ở `design/VISUAL-DIRECTION.md` sau khi founder chốt.

- **Tính từ:** yên, sáng, ấm, tinh tế, bo tròn, thoáng.
- **Ẩn dụ:** buổi sáng tuyết mới; mặt trời mọc (cam) trên nền trắng tuyết. Ẩn dụ này chưa app nào dùng (`CONTEXT.md` mục 2).
- **Khớp với F · Snow Luxe:** nhiều khoảng trống, kẻ 1 px, một điểm cam mỗi màn, bo lớn tạo cảm giác an toàn. Hướng này đáp đúng "tinh tế" và "an toàn" ở trên [Opinion].
- **Lưu ý thực tế:** thiết kế phải **nhẹ khi chạy**. Lợi thế "nhanh, không ngốn RAM" (giá trị 4) dễ mất nếu dùng nhiều hiệu ứng mờ, ảnh nền lớn. Mica đã chuyển sang Sau 1.0 là hợp lý.
- **Mâu thuẫn đã biết:** thang bo góc 4/8/12/16 trong `design/.rules/DESIGN-GUIDELINE.md` không khớp với bo 16–28 của hướng F. Cần chốt khi ghi `VISUAL-DIRECTION.md`.

## So với đối thủ

| Đối thủ | Họ tạo cảm giác | Snow Rise nên tạo cảm giác |
|---|---|---|
| TickTick | Đủ thứ, bận, công cụ | Ít mà đủ, yên |
| Todoist | Gọn nhưng đỏ khi quá hạn, hơi kỷ luật | Gọn và không trách |
| Sunsama | Calm, chuyên nghiệp, đắt, tiếng Anh | Calm, gần gũi, giá hợp lý, tiếng Việt |
| Notion | Linh hoạt, nặng, tự dựng | Có sẵn, nhẹ |
| Motion | Áp lực, AI làm thay | AI giúp, người quyết |
| Super Productivity, dayGLANCE | Kỹ thuật, dành cho dev | Thiết kế chăm chút, cho người không cần biết kỹ thuật |
| Microsoft To Do | Đơn giản, trung tính, không cá tính | Đơn giản, có cá tính (tuyết, mặt trời mọc) |

**Một câu:** Snow Rise giống một buổi sáng yên trong căn phòng gọn gàng, không giống một bảng điều khiển.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Không phát hiện.

**Cờ vàng (Yellow Flags):**
- Định hướng hình ảnh chưa chốt (`VISUAL-DIRECTION.md` trống) trong khi đã có rule token và component.
- Thang bo góc của guideline mâu thuẫn với hướng F.
- "Sang một chút" có thể làm người dùng Việt nghĩ app đắt; cần cân với giá 399.000đ/năm.

## Nguồn
- `context/CONTEXT.md`; `design/VISUAL-DIRECTION.md`, `design/.rules/DESIGN-GUIDELINE.md`; `soucre/pinterest-concept-research.md`; `02-strategy/positioning.md`; `01-discovery/competitor-landscape.md`.
