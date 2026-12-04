# Timebox tạm là hàng suy ra từ danh sách của ngày, không lưu

Timebox có hai trạng thái. **Timebox đã đặt** là giờ người dùng chọn: nó được lưu, ghi lên Google (GC-11) và tính là giờ bận. **Timebox tạm** là giờ app gợi ý cho việc chưa có giờ. Nó **không phải dữ liệu**: mỗi lần cần vẽ, app tính lại như sau.

**Cách xếp hàng:**
- Lấy các việc chưa xong có ngày dự định là ngày đó mà chưa có timebox đã đặt, theo thứ tự trong danh sách của ngày.
- Xếp nối đuôi nhau, mỗi khối dài bằng Kế hoạch, né timebox đã đặt và giờ bận Google.
- Hôm nay xếp từ bây giờ, làm tròn lên bậc 5 phút; nếu chưa tới giờ làm thì từ đầu giờ làm. Ngày tương lai xếp từ đầu giờ làm. Ngày đã qua không có hàng tạm.
- Việc không còn chỗ trước hết giờ làm thì không có timebox tạm.
- Việc dở và việc hiện ké không có timebox tạm, vì timebox chưa diễn ra luôn nằm trong ngày dự định của việc.

**Thao tác lên hàng tạm:**
- Kéo đổi chỗ trong danh sách thì hàng đổi theo.
- **Co mép dưới** một timebox tạm là đổi Kế hoạch: khối vẫn là tạm, các khối sau bị đẩy xuống.
- **Kéo thân** một timebox tạm thì nó thành đã đặt ở chỗ thả.
- **▶** dời nó về bây giờ rồi đặt.
- Một khối bị gỡ hay việc xong thì các khối sau dồn lên. Thời gian trôi thì cả hàng trôi theo.

**Hiển thị:** giờ tạm chỉ hiện trên lịch. Block tạm có nền mờ dạng chấm chấm, chữ tương phản. Dòng việc và chip Ngày chỉ hiện giờ của timebox đã đặt.

Chọn vậy vì người dùng muốn thấy ngay một ngày được xếp ra sao mà không phải kéo từng việc vào lịch. Đồng thời giờ app đoán không được lẫn vào dữ liệu thật, lịch Google hay giờ bận của agent. Khi hàng tạm là kết quả suy ra, nó luôn khớp với thứ tự danh sách và với bây giờ, không cần dọn timebox tạm cũ, không cần đồng bộ, và không có trong file xuất (CLD-11).

## Các phương án đã cân nhắc

- **Lưu timebox tạm như timebox thường, đánh dấu cờ "tạm":** bị loại. App sẽ phải tự dời hay xoá những bản ghi này khi thời gian trôi, khi đổi thứ tự hay khi việc xong. Mỗi lần như vậy là một thay đổi dữ liệu không do người dùng làm, kèm nhật ký và Hoàn tác.
- **Tự xếp một lần lúc tạo việc rồi để yên, hết giờ mà chưa đặt thì gỡ:** bị loại. Các khối không dồn lại khi một khối bị gỡ hay dài ra, và hàng không đi theo thứ tự danh sách.
- **Không có timebox tạm, việc chưa có giờ chỉ nằm trong danh sách:** bị loại. Người dùng muốn ước lượng được ngày của mình ngay trên lịch.

## Hệ quả

- Kéo, thả hay ▶ luôn tạo **timebox đã đặt**. Thả vào giờ đã qua thì nằm đúng chỗ thả.
- Xong việc, hoặc ▶ ở một việc khác, thì timebox đang diễn ra kết thúc đúng lúc đó, và timebox đã đặt chưa bắt đầu bị gỡ. ⏸ không cắt timebox. Timer chạy quá giờ thì timebox dài theo bây giờ. Các cắt, gỡ, kéo dài kiểu này không đổi Kế hoạch (ngoại lệ của FR-VIEC-71).
- GC-09, GC-11 và mô hình dữ liệu của SRS ghi rõ chỉ timebox đã đặt được lưu, ghi lên Google và tính là giờ bận.
- Bộ lọc channel chỉ ẩn block. Hàng tạm vẫn tính trên mọi việc của ngày.
- Đổi lại quyết định này thì phải thêm trạng thái vào bảng Timebox, và thêm quy tắc dọn, dời, đồng bộ cho timebox tạm.

Chốt 04/12/2026 (nguồn: issue #16, Q24, Q31–Q36, Q40–Q44, Q46–Q48, Q50, Q53).
