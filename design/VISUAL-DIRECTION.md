# Visual direction

Định hướng hình ảnh của Snow Rise, bản mới nhất đã chốt với user. Điều kiện ghi vào file này: `CLAUDE.md` cùng folder.

Trạng thái: chốt hướng **Snow Luxe tiết chế** (15/12/2026, #107).

## Lý do

Snow Rise trông hiện đại và sang một chút, vì đó là tính cách của người làm. Vẻ sang đến từ chữ và khoảng trống, không từ hình khối: app làm việc hằng ngày cần gọn và đọc nhanh, nên giữ thang bo góc 4/8/12/16 và không phải dựng lại thư viện component.

Đã so hai bản dựng thử màn Hôm nay. Bản Snow Luxe đầy đủ (khối nổi bo 28, nút viên thuốc, serif ở mọi tiêu đề) sang hơn nhưng lệch khỏi thang bo góc và phải sửa gần hết component; user chọn bản tiết chế.

## Tone & voice

Điềm tĩnh, ít lời, chắc chắn. Câu chữ theo mục Giọng văn của `.rules/DESIGN-GUIDELINE.md`.

## Inspiration

Hướng F · Snow Luxe trên canvas Snow Rise Concepts: tuyết, nghĩa là trắng, yên, nhiều chỗ thở. Báo cáo nguồn các hướng A–E: `soucre/pinterest-concept-research.md`.

## Reference

Canvas **Định hướng hình ảnh** trên Subframe:

- **Hôm nay · Snow Luxe tiết chế**: bản đã chốt.
- **Hôm nay · Snow Luxe**: bản đầy đủ không chọn, giữ để đối chiếu.

Hai page là bản dựng thử, không theo `.rules/TEMPLATE-RULE.md`; không dùng làm page chính thức.

## Shape

- Giữ thang bo góc 4/8/12/16 (mục Bo góc, bóng, viền của `.rules/DESIGN-GUIDELINE.md`).
- Không nút viên thuốc, không khối nổi bo lớn.
- Bố cục phẳng: các cột chia nhau bằng kẻ 1 px border-default, không đặt panel nổi trên nền.
- Hình tròn chỉ cho avatar, chấm màu, ô xong.

## Pattern

- **Chữ:** serif bo tròn Fraunces Soft (token Display) cho một tiêu đề lớn mỗi màn, ví dụ thứ của ngày ở Hôm nay. Mọi chữ khác là Inter.
- **Kẻ thay nền:** dòng việc ngăn nhau bằng kẻ 1 px border-default, không card, không nền.
- **Khoảng trống rộng:** dòng việc cao 56 px; lề trái phải của phần nội dung 32–40 px.
- **Việc đang bấm giờ:** chip nền bg-inverse ở chỗ ▶ trên dòng việc, trung tính, không cam. Thêm một chip lớn cạnh tiêu đề ngày (tên việc + thời gian) [cần chốt ở `docs/product/features/hom-nay.md`: spec hiện chưa có chip này và ghi ô thời gian đổ nền xanh lá (#17)].
- **Một điểm cam mỗi màn:** vạch giờ hiện tại trên lịch hoặc nút brand.
- **Thanh tiến độ ngày:** mảnh, cao 2 px.
