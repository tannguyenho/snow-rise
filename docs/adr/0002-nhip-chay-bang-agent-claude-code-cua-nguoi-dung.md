# Ba nhịp chạy bằng agent trên Claude Code của người dùng, app vẫn dùng được khi không có agent

Morning Rise, Snow Path và Weekly Settle không có màn riêng trong app 1.0. App cung cấp cho agent một harness: hướng dẫn từng nhịp và tool qua MCP local. Agent là Claude Code mà người dùng tự cài và tự đăng nhập bằng gói thuê bao của chính họ, rồi dẫn người dùng qua nhịp trong tab Agent. Chọn hướng này vì agent giúp lập kế hoạch nhanh hơn và hợp với từng người hơn, trong khi app không phải trả chi phí mô hình hay dựng server. Nhịp là phần tăng tốc: không có agent thì người dùng vẫn tự xếp việc ở Hôm nay, Bảng, Lịch và Drift, không có nút "khép ngày" làm tay.

## Các phương án đã cân nhắc

- **Mỗi nhịp là một luồng màn hình trong app, agent chỉ hỗ trợ** (cách Sunsama làm): bị loại vì phải làm hai lần cùng một nhịp, và phần cá nhân hoá nằm ở agent.
- **App gọi API Anthropic bằng API key của nhà phát triển**: bị loại vì phải dựng server và trả chi phí mô hình, trái ADR-0001.
- **Người dùng nhập API key của họ**: từng giữ làm phương án dự phòng nếu Anthropic không cho dùng gói thuê bao. Không cần nữa vì Anthropic đã đồng ý (xem Điều khoản).

## Hệ quả

- **Điều khoản:** trang legal của Claude Code cấm bên thứ ba "route requests through Free, Pro, Max, or Ultra plan credentials on behalf of their users", nhưng cho phép người dùng tự đăng nhập bản Claude Code gốc. App chỉ gọi bản gốc mà người dùng đã đăng nhập, không giữ hay chuyển token, không dùng chữ "Claude Code" trong tên sản phẩm. Đã hỏi Anthropic và được trả lời là app dùng cách này thoải mái (04/12/2026, nguồn: issue #26).
- **Cách gọi:** app chạy `claude -p` với `--output-format stream-json` và truyền MCP qua `--mcp-config` cho từng lần chạy, không ghi vào cấu hình Claude Code của người dùng. Quota (khung 5 giờ, 7 ngày), context window, skills và plugin đọc từ luồng stream-json. Các trường này có thật trên bản 2.1.325 nhưng chưa có trong tài liệu chính thức, nên có thể đổi mà không báo trước.
- **Test** chỉ kiểm tra phần của app (tool được gọi đúng, chưa duyệt thì không đổi dữ liệu, thẻ hiện đúng, Hoàn tác chạy), không kiểm tra câu chữ của mô hình.

Chốt 02/12/2026 (nguồn: issue #6).

Ghi chú 05/12/2026: bỏ ba nhịp ở bản 1.0, tab Agent là khung trò chuyện tự do ([ADR-0023](0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)); agent ghi thẳng không cần duyệt ([ADR-0025](0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)); agent tự chạy theo lịch chạy ([ADR-0026](0026-lich-chay-va-ghi-nho-cua-agent.md)). Phần còn đúng: Claude Code của người dùng, cách gọi `claude -p`, điều khoản, không có agent app vẫn dùng đủ.

Ghi chú 08/12/2026: tab Agent luôn hiện, kể cả khi lần dò Claude Code chưa đạt. Khi đó tab hiện khối hướng dẫn kết nối kèm "Kiểm tra lại" thay cho khung trò chuyện, và mở tab thì app dò lại; thay luật ẩn tab của FR-AG-02 (#74). Phần còn đúng: không có agent thì mọi màn khác vẫn dùng đủ.
