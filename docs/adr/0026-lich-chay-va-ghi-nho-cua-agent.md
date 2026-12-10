# Agent tự chạy theo lịch chạy và học thói quen bằng ghi nhớ

Agent không chỉ chạy khi người dùng bấm. Agent tự đặt **lịch chạy** (lịch lặp theo giờ trong ngày và các thứ trong tuần, kèm lời nhắn gửi agent, model và effort riêng) khi người dùng đồng ý trong chat, và viết **ghi nhớ** (ghi chú ngắn về thói quen) rút từ dữ liệu app đã có: bản ghi thời gian, nhật ký hoạt động, timebox, việc bị dời. Agent đọc ghi nhớ ở mỗi lượt để tư vấn theo thói quen. Người dùng muốn agent tự học thói quen và tự đặt lịch hợp với hành vi của mình, thay cho ba nhịp giờ cố định ([ADR-0023](0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)).

**Lượt theo lịch:** chỉ chạy khi app đang chạy, kể cả ở khay. Lỡ giờ (máy tắt, app tắt) thì bỏ qua, không chạy bù. Mỗi lượt tạo một cuộc trò chuyện mới, ghi thẳng dữ liệu kèm khối Đã thay đổi, rồi báo bằng thông báo Windows khi cửa sổ app không có focus. Cả app mỗi lúc chỉ chạy một lượt; lượt theo lịch xếp hàng như một tin nhắn chờ. Hết quota thì lượt thất bại và báo lỗi trong cuộc của nó.

## Các phương án đã cân nhắc

- **Agent chỉ chạy khi người dùng bấm, nhắc nhịp bằng toast** (PRD trước #18): bị loại; người dùng muốn agent tự làm theo lịch hợp với mình.
- **Chạy bù lượt lỡ khi mở app lại:** bị loại. Kế hoạch sáng chạy lúc chiều thường sai ngữ cảnh, và dễ dồn nhiều lượt tốn quota.
- **Dùng memory của Claude Code:** bị loại. Ghi nhớ phải xem, sửa, xoá được trong app và đi theo dữ liệu của app (sao lưu, sau này đồng bộ).
- **Theo dõi thêm hành vi để học thói quen:** bị loại; chỉ dùng dữ liệu app vốn có, không thêm theo dõi mới.

## Hệ quả

- Dữ liệu rời máy cả khi người dùng không bấm: PRIV-02 sửa thành "khi người dùng chat với agent, hoặc khi một lịch chạy đang bật tới giờ". Danh sách lịch chạy có công tắc tắt tất cả.
- Thêm thực thể Lịch chạy (tối đa 10) và Ghi nhớ (tối đa 100, mỗi cái tối đa 500 ký tự; người dùng cũng tự thêm được). "Học từ thói quen" chuyển từ mục Sau 1.0 vào bản 1.0.
- Bỏ toast nhắc nhịp; #21 chỉ còn thông báo kết quả của lượt.

Chốt 05/12/2026 (nguồn: issue #18, Q15–Q18, Q28, Q29, Q35, Q40, Q41).

Ghi chú 05/12/2026: #21 không chỉ có thông báo kết quả của lượt. Nhóm Thông báo có sáu loại: Nhắc đầu ngày, Nhắc cuối ngày, Nhắc cuối tuần, Việc tới giờ, Sự kiện Google, Agent ([ADR-0028](0028-nhac-dau-ngay-cuoi-ngay-cuoi-tuan-tong-ket-bang-agent.md)). Lịch chạy vẫn đúng như trên; bật cùng giờ với một lời nhắc thì có hai thông báo.

Ghi chú 10/12/2026: agent không tự tạo hay sửa lịch chạy khi người dùng "đồng ý trong chat". Tool chỉ hiện khối đề xuất kèm nút [Tạo lịch]; người dùng bấm thì app mới ghi. Tắt, bật, xoá vẫn do agent làm thẳng ([ADR-0035](0035-lich-chay-chi-tao-khi-nguoi-dung-bam.md), #24).
