# CLAUDE.md

Snow Rise: app lập kế hoạch ngày, bản 1.0 là app Windows viết bằng Tauri + React + TypeScript. Tài liệu và trao đổi bằng tiếng Việt.
File này giữ rule chung cho cả dự án. Mỗi folder có `CLAUDE.md` riêng, chỉ nói về folder đó: đọc nó trước khi đọc hoặc sửa file trong folder.

## Bản đồ folder

| Folder | Chứa gì | Đọc `CLAUDE.md` của folder khi |
|---|---|---|
| [`context/`](context/CLAUDE.md) | Mô tả dự án và bảng thuật ngữ | Cần hiểu sản phẩm, suy nghĩ, brainstorm hoặc trao đổi về dự án; gọi tên một khái niệm domain |
| [`design/`](design/CLAUDE.md) | Định hướng hình ảnh, design token, rule dựng component và page | Đề xuất màu hoặc token; tạo, sửa, review component hay page |
| [`apps/`](apps/CLAUDE.md) | Source code của app và tài liệu kỹ thuật | Viết, sửa, review code |
| [`docs/`](docs/CLAUDE.md) | Tài liệu và quyết định của cả dự án | Tra hoặc ghi một quyết định; dùng issue tracker, label triage |
| [`planning/`](planning/CLAUDE.md) | Kế hoạch và milestone của cả dự án | Lập hoặc cập nhật kế hoạch; cần biết đang ở milestone nào |
| [`scripts/`](scripts/CLAUDE.md) | Script chạy chung cho cả dự án | Thêm, sửa, chạy script |
| [`soucre/`](soucre/CLAUDE.md) | Tài liệu tham khảo sưu tầm từ bên ngoài | Tra tài liệu tham khảo; lưu tài liệu vừa tìm được |

File ở gốc repo:

- `CHANGELOG.md`: milestone chính của dự án. Thêm một mục khi có commit lớn.
- `README.md`: được viết chỉ cho người đọc, agent không đọc file này.

## Giữ cấu trúc

- Rule áp dụng cho cả dự án thì ghi vào file này. Rule chỉ thuộc một folder thì ghi vào `CLAUDE.md` của folder đó.
- Tạo folder mới ở gốc thì tạo `CLAUDE.md` cho nó và thêm một dòng vào Bản đồ folder.
- Thêm, đổi tên, xoá file tài liệu trong một folder thì sửa `CLAUDE.md` của folder đó trong cùng lượt.

## Đặt tên màn

Tên màn nói mục đích của màn, tức việc người dùng làm ở đó: "Chọn giờ làm việc", "Kết nối lịch", thay cho "Giờ làm", "Lịch". Áp cho màn, bước và dialog đi theo luồng (onboarding, kết nối, khôi phục), ở tài liệu, design và code. Gặp tên màn cũ chưa theo rule thì đề xuất tên mới để người dùng chốt (#76). Sáu màn chính (Hôm nay, Bảng, Lịch, Lưu trữ, Tập trung, Cài đặt) là nơi người dùng quay về nhiều lần mỗi ngày: giữ tên nơi, trùng nhãn ở thanh điều hướng (#25).

## Chữ trên giao diện

Mọi chữ người dùng thấy theo `design/.rules/UX-WRITING.md`: giao diện thuần Việt, tên hiển thị của khái niệm có thể khác thuật ngữ chuẩn (Drift hiện là "Lưu trữ", timebox là "khung giờ"). Tài liệu và code vẫn dùng thuật ngữ chuẩn của glossary.

## Agent skills

### Issue tracker

Issue nằm trên GitHub Issues của `tannguyenho/snow-rise`, thao tác qua `gh`. Xem `docs/agents/issue-tracker.md`.

### Triage labels

Dùng năm label chuẩn: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. Task chỉnh design trên Subframe gắn `subframe` thay cho `ready-for-human`. Xem `docs/agents/triage-labels.md`.

### Domain docs

Single-context: một `context/GLOSSARY.md` và `docs/adr/`. Xem `docs/agents/domain.md`.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
