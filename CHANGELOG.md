# Changelog

Milestone chính của dự án, mới nhất ở trên. Thêm một mục khi có commit lớn; thay đổi nhỏ xem `git log`.

## 2026-12-02 · Chốt danh sách tính năng bản 1.0 (#6)

- 12 nhóm tính năng cho `docs/product/features/`, kèm `docs/product/mcp-local.md` là hợp đồng tool cho agent.
- Ba nhịp Morning Rise, Snow Path, Weekly Settle chạy bằng agent trên Claude Code của người dùng (ADR-0002); app vẫn dùng đủ khi không có agent.
- Sun Arc, sức chứa, thanh cân bằng chuyển sang sau 1.0. Thêm mục tiêu, channel, chế độ tập trung, Google Calendar.
- Viết lại mục định vị và concept trong `context/CONTEXT.md`; "nghi thức" đổi thành "nhịp"; glossary thêm Drift, Channel, Mục tiêu và các thuật ngữ thời gian.

## 2026-12-01 · Cấu trúc lại repo

- Chia repo thành `context/`, `design/`, `apps/`, `docs/`, `planning/`, `scripts/`, `soucre/`. Mỗi folder có `CLAUDE.md` riêng; `CLAUDE.md` gốc giữ rule chung và bản đồ folder.
- Đổi tiền tố tầng component: `_EL_` Element, `_MC_` Main Component, `_SF_` Snowflake, `_TP_` Template.
- Tạo sẵn khung thư mục của app trong `apps/`.
