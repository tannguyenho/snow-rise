# File ngôn ngữ là YAML chia theo màn, tên khái niệm nằm một chỗ, build ra JSON

Người sửa câu chữ sau 1.0 không đọc code: người dùng hoặc một UX writer. Họ phải mở file ngôn ngữ, tìm đúng câu đang thấy trên màn hình, sửa và không làm hỏng gì. Tên một khái niệm (vd. "Lưu trữ") cũng phải đổi được ở một chỗ, cho cả giao diện lẫn agent ([ADR-0037](../../../docs/adr/0037-giao-dien-thuan-viet-ten-hien-thi-tach-thuat-ngu.md)).

Vì vậy file nguồn được tổ chức như sau:

- **Định dạng YAML, mỗi màn một file:** `apps/locales/vi/hom-nay.yaml`, `apps/locales/vi/luu-tru.yaml`…, và `apps/locales/en/` có đúng các file và khoá đó.
- **Một file `chung.yaml`** giữ tên hiển thị của các khái niệm (nhóm khoá `ten`) và các nút dùng chung.
- **Chuỗi gọi tên khái niệm bằng tham chiếu,** vd. `"Đã chuyển 3 việc vào $t(ten.drift)"`, không chép chữ "Lưu trữ" vào từng chuỗi.
- **Comment YAML ngay trên chuỗi** trong file `vi` ghi ngữ cảnh: chuỗi hiện ở đâu, dài tối đa bao nhiêu.

Một script build đọc YAML, thay mọi tham chiếu, rồi ghi ra `vi.json`, `en.json` phẳng. Frontend nhập JSON này. Rust nhúng nó bằng `include_str!` cho thông báo Windows và menu khay. Harness của agent đọc nhóm `ten` từ cùng file. Script kiểm khoá (FR-OB-29) chạy trên YAML, và báo lỗi thêm khi tham chiếu trỏ tới khoá không có hoặc tham chiếu vòng.

## Các phương án đã cân nhắc

- **Một file JSON phẳng cho mỗi ngôn ngữ,** như cây thư mục cũ trong `apps/ARCHITECTURE.md`: bị loại. JSON không có comment, nên ngữ cảnh phải nằm ở file thứ hai. Dấu ngoặc và dấu nháy cũng dễ làm hỏng file với người không viết code.
- **Đọc YAML và thay tham chiếu lúc chạy,** ở cả frontend lẫn Rust: bị loại. Cách này cần hai trình đọc YAML và hai bộ thay tham chiếu. Build một lần ra JSON giữ hàm `t()` tự viết ở mức đơn giản, như `ARCHITECTURE.md` đã định.
- **Chia khoá theo khái niệm thay vì theo màn:** bị loại. Người sửa tìm câu theo màn họ đang nhìn, không theo khái niệm.

## Hệ quả

- `apps/ARCHITECTURE.md` sửa dòng `locales/`: nguồn là YAML, JSON là file sinh ra và không sửa tay.
- Quy ước chi tiết (đặt khoá, comment, chạy script) nằm ở `apps/docs/file-ngon-ngu.md`.
- Tip ở Splash vẫn nằm trong bảng tip ở DB (FR-OB-06), không thuộc file ngôn ngữ.

Chốt 11/12/2026 (nguồn: issue #25, vòng 1 Q6, vòng 2 Q16, vòng 3 Q22).
