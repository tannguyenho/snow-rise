# Changelog

Milestone chính của dự án, mới nhất ở trên. Thêm một mục khi có commit lớn; thay đổi nhỏ xem `git log`.

## 2026-12-01 · Cấu trúc lại repo

- Chia repo thành `context/`, `design/`, `apps/`, `docs/`, `planning/`, `scripts/`, `soucre/`. Mỗi folder có `CLAUDE.md` riêng; `CLAUDE.md` gốc giữ rule chung và bản đồ folder.
- Đổi tiền tố tầng component: `_EL_` Element, `_MC_` Main Component, `_SF_` Snowflake, `_TP_` Template.
- Tạo sẵn khung thư mục của app trong `apps/`.
