# scripts/

Script và tool chạy chung cho cả dự án.

| File | Làm gì | Chạy khi |
|---|---|---|
| `check-docs.py` | Kiểm tài liệu sản phẩm: truy vết FR/NT/TC, từ ở mục "Đã bỏ" của glossary, cách viết cũ ở `docs/agents/cum-da-bo.md`, link và mã ADR (lần nhắc đầu tiên của mỗi ADR trong một file phải là link); `--gh` kiểm thêm "chờ #N" | Sau khi sửa `docs/` hay `context/`, trước khi commit. CI chạy trên mọi PR |
| `hooks/pre-commit` | Gọi `check-docs.py` khi commit đụng `docs/`, `context/` | Tự chạy; bật một lần mỗi bản clone: `git config core.hooksPath scripts/hooks` |
| `graphify-sync.py` | Cập nhật đồ thị `graphify-out/` khi pull `main` mang về ít nhất một PR đã merge (pull không có PR thì bỏ qua): tài liệu đổi thì chạy nền `claude -p "/graphify --update"` (trần mặc định $10, đổi bằng `GRAPHIFY_SYNC_BUDGET_USD`), chỉ code đổi thì `graphify update .`. Log ở `graphify-out/sync.log` | Hook `post-merge`, `post-rewrite` tự gọi. Tắt một lần: `GRAPHIFY_SKIP_HOOK=1`; không gọi claude: `GRAPHIFY_SYNC_NO_LLM=1` |
| `graphify-normalize.py` | Nối node bản sao của ADR và tài liệu về node gốc, sửa cạnh trỏ vào ID không tồn tại, biến mỗi link markdown giữa hai file thành cạnh `references` | `/graphify --update` gọi trước khi gộp chunk (`graphify-sync.py` dặn sẵn trong prompt). `--graph`: áp thẳng vào `graph.json` một lần, rồi `graphify export html` |
| `hooks/post-merge`, `hooks/post-rewrite` | Gọi `graphify-sync.py` khi pull vào `main` (fast-forward chạy `post-merge`, rebase có commit local chạy `post-rewrite`) | Tự chạy, cùng `core.hooksPath` với `pre-commit` |

- Lỗi của `check-docs.py` là lỗi tài liệu: sửa tài liệu. Chỉ sửa script khi nó hiểu sai một quy ước đã ghi ở SRS mục 1.2 hay `tests/khuon.md`.
- Script chỉ phục vụ code của app (build, test, đồng bộ component) thì khai trong `apps/`, không đặt ở đây.
- Mỗi script mở đầu bằng một comment ghi: script làm gì, cách chạy, tham số.
