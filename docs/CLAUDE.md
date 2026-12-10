# docs/

Tài liệu và quyết định của cả dự án.

| Đường dẫn | Chứa gì | Đọc khi |
|---|---|---|
| `adr/` | ADR: quyết định khó đảo ngược của cả dự án (sản phẩm, phạm vi, hướng kỹ thuật chung) | Trước khi làm việc đụng tới một quyết định đã ghi; ghi một quyết định mới |
| `product/PRD.md` | PRD bản 1.0: vấn đề, người dùng, mục tiêu, tính năng theo nhóm kèm mức ưu tiên, kiến trúc thông tin, danh mục màn hình, sau 1.0 | Cần biết bản 1.0 gồm gì, màn nào, ưu tiên ra sao |
| `product/SRS.md` | SRS bản 1.0: quy ước mã FR/NT/TC, mô hình dữ liệu khái niệm, ràng buộc sẵn sàng cloud, yêu cầu Windows, yêu cầu phi chức năng, tích hợp Google Calendar | Viết FR hay test case; thiết kế dữ liệu; cần chỉ tiêu hiệu năng, tiếp cận, an toàn dữ liệu; đụng tới Google Calendar |
| `product/features/<nhóm>.md` | Flow, checklist nghiệm thu `NT-<NHÓM>-xx` và FR `FR-<NHÓM>-xx` của một nhóm tính năng. Hiện có: `viec.md`, `drift.md`, `muc-tieu.md`, `hom-nay.md`, `bang-va-lich.md`, `tap-trung.md`, `agent.md`, `lich-google.md`, `windows.md`, `thong-bao.md`, `onboarding.md`, `cai-dat.md`, `du-lieu.md` | Viết code hay test case cho một nhóm; cần biết một tính năng chạy thế nào |
| `product/tests/<nhóm>.md` | Test case `TC-<NHÓM>-xx` của một nhóm, kèm bảng truy vết FR → test case. Hiện có: `viec.md`, `drift.md`, `muc-tieu.md`, `hom-nay.md`, `bang-va-lich.md`, `tap-trung.md`, `agent.md`, `lich-google.md`, `windows.md`, `thong-bao.md`, `onboarding.md`, `cai-dat.md`, `du-lieu.md` | Viết hoặc chạy test cho một nhóm |
| `product/mcp-local.md` | Hợp đồng tool của MCP local: 21 tool (mô tả gửi mô hình, tham số, kết quả, mã lỗi, nhãn dòng đang chạy), kênh named pipe và token theo lượt, giới hạn cứng | Viết tiến trình MCP hay phần nhận lệnh của tiến trình chính; viết kịch bản agent giả; đổi việc agent làm được |
| `product/features/khuon.md` | Khuôn file features: đầu file, bảy mục, dạng NT/FR | Trước khi tạo hay sắp lại `features/<nhóm>.md` |
| `product/tests/khuon.md` | Khuôn test case: mã TC, các trường, ưu tiên P1/P2, cách chạy, mặc định môi trường, bộ dữ liệu mẫu, agent giả | Viết hoặc review test case; trước khi tạo `tests/<nhóm>.md` |
| `product/tests/chung.md` | Test case `TC-SRS-xx` cho yêu cầu chung của SRS (PERF, A11Y, WIN, CLD, SAFE, PRIV, TEST), cách đo hiệu năng, bảng truy vết mọi yêu cầu chung | Đo hiệu năng; kiểm một yêu cầu chung của SRS đã có test case chưa |
| `product/tests/xuyen-nhom.md` | Test case xuyên nhóm `TC-XN-xx`: mở lần đầu, trọn ngày, trọn tuần, mở lại sau nhiều ngày, qua nửa đêm, đổi timezone, an toàn dữ liệu | Viết FR của một nhóm (cập nhật "chờ #xx" ở đây); kiểm chỗ các nhóm nối nhau |
| `agents/issue-tracker.md` | Cách thao tác GitHub Issues qua `gh` | Tạo, đọc, gắn label, đóng issue |
| `agents/quy-trinh-nhom.md` | Các bước của một nhóm tính năng: issue grilling (ghi gì, ticket nào, comment Kết quả), rồi issue viết features/tests (phiên mới, quét, kiểm, review, người dùng duyệt) | Nhận một issue `wayfinder:grilling` hay `wayfinder:task` của một nhóm |
| `agents/triage-labels.md` | Năm vai trò triage và label tương ứng; label `subframe` cho task design | Gắn label triage; tạo task design |
| `agents/domain.md` | Cách agent đọc glossary và ADR | Trước khi khảo sát codebase hoặc viết về domain |
| `agents/cum-da-bo.md` | Cách viết cũ của hành vi đã đổi hay bỏ, dạng regex; `check-docs.py` báo chỗ còn sót | Grilling chốt đổi hay bỏ một hành vi đã viết; sửa lỗi `cum-da-bo` của check-docs |
| `agents/review-tai-lieu.md` | Chỗ cần phán đoán khi review tài liệu sản phẩm: đối chiếu nguồn, một hành vi một kết quả, tính lại số; cách nhận phát hiện review | Review hay tự soát thay đổi trong `product/`; nhận phát hiện của reviewer |

Sửa xong tài liệu trong `product/` thì chạy `python scripts/check-docs.py`; hook pre-commit và CI cũng chạy nó.

Quyết định kiến trúc chỉ thuộc code của app thì ghi ở `apps/docs/adr/`. Mô tả sản phẩm và thuật ngữ nằm ở `context/`.

## Ghi ADR

Một quyết định một file, đặt tên `NNNN-ten-ngan.md` với số thứ tự tăng dần. Output đi ngược một ADR đang có thì nêu rõ mâu thuẫn, theo `agents/domain.md`.

Nhắc một ADR trong `docs/` hay `context/`: lần nhắc đầu tiên trong mỗi file viết thành link tới file ADR, đường dẫn tương đối từ file đang viết, vd. từ file này: `[ADR-0017](adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)`; các lần sau ghi mã trơn. `check-docs.py` bắt lỗi này (luật `adr-link`), và đồ thị graphify dựa vào link để nối cạnh.
