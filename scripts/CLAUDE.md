# scripts/

Script và tool chạy chung cho cả dự án.

| File | Làm gì | Chạy khi |
|---|---|---|
| `check-docs.py` | Kiểm tài liệu sản phẩm: truy vết FR/NT/TC, từ ở mục "Đã bỏ" của glossary, link và mã ADR; `--gh` kiểm thêm "chờ #N" | Sau khi sửa `docs/` hay `context/`, trước khi commit. CI chạy trên mọi PR |
| `hooks/pre-commit` | Gọi `check-docs.py` khi commit đụng `docs/`, `context/` | Tự chạy; bật một lần mỗi bản clone: `git config core.hooksPath scripts/hooks` |

- Lỗi của `check-docs.py` là lỗi tài liệu: sửa tài liệu. Chỉ sửa script khi nó hiểu sai một quy ước đã ghi ở SRS mục 1.2 hay `tests/khuon.md`.
- Script chỉ phục vụ code của app (build, test, đồng bộ component) thì khai trong `apps/`, không đặt ở đây.
- Mỗi script mở đầu bằng một comment ghi: script làm gì, cách chạy, tham số.
