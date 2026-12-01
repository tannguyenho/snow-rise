# Snow Rise — ứng dụng lập kế hoạch ngày

Ứng dụng lập kế hoạch ngày có chủ đích. gom task và lịch về một chỗ, dẫn người dùng qua các ritual mỗi ngày và mỗi tuần, timebox task lên lịch, theo dõi thời gian tập trung, và có AI hỗ trợ lập kế hoạch và giao cho Agent

> **Trạng thái:** repo mới khởi tạo, chưa có code. Hiện có mô tả dự án, bảng thuật ngữ, rule design, khung thư mục của app và tài liệu hướng dẫn cho agent. Hướng kỹ thuật cho bản 1.0: app Windows viết bằng Tauri + React + TypeScript.

## Sản phẩm làm gì

Một ngày làm việc trong ứng dụng đi theo vòng lặp sau:

```
Daily planning → Việc hôm nay → Timebox lên lịch → Focus & timer → Hoàn thành → Daily shutdown
      ↑                                                                               │
      └──────────── sang ngày mới: việc chưa xong tự rollover, việc hoãn vào backlog ─┘
```

Bên ngoài vòng ngày là vòng tuần: Weekly planning (đặt objective vào sáng Thứ Hai) và Weekly review (tổng kết vào chiều Thứ Sáu).

## Cấu trúc thư mục

```
.
├── README.md          # giới thiệu dự án, viết cho người đọc
├── CLAUDE.md          # rule chung cho agent và bản đồ các folder
├── CHANGELOG.md       # milestone chính, ghi khi có commit lớn
├── context/           # mô tả dự án (CONTEXT.md) và bảng thuật ngữ (GLOSSARY.md)
├── design/            # định hướng hình ảnh, design token, rule dựng component (.rules/)
├── apps/              # source code của app: src/ (React), src-tauri/ (Rust), tài liệu kỹ thuật
├── docs/              # tài liệu và quyết định của cả dự án: adr/, agents/
├── planning/          # kế hoạch và milestone
├── scripts/           # script chạy chung cho cả dự án
└── soucre/            # tài liệu tham khảo sưu tầm từ bên ngoài
```

Mỗi folder có một `CLAUDE.md` riêng, giới thiệu folder đó và hướng dẫn agent đọc, sửa file bên trong. `CLAUDE.md` ở gốc giữ rule chung và trỏ tới từng folder.

## Cách làm việc

- Bàn về sản phẩm thì bắt đầu từ [`context/`](context/); thuật ngữ dùng đúng theo [`context/GLOSSARY.md`](context/GLOSSARY.md).
- Định hướng hình ảnh chỉ được ghi vào [`design/VISUAL-DIRECTION.md`](design/VISUAL-DIRECTION.md) sau khi đã chốt; token ghi vào [`design/DESIGN-TOKEN.md`](design/DESIGN-TOKEN.md).
- Component chia bốn tầng: `_EL_` Element → `_MC_` Main Component → `_SF_` Snowflake → `_TP_` Template. Rule ở [`design/.rules/`](design/.rules/).
- Quyết định khó đảo ngược ghi thành ADR: của cả dự án ở [`docs/adr/`](docs/adr/), của riêng code app ở [`apps/docs/adr/`](apps/docs/adr/).
- Việc cần làm là issue trên GitHub Issues của repo này, thao tác qua `gh`.

## Tài liệu

- [`context/CONTEXT.md`](context/CONTEXT.md): mô tả dự án, định vị, concept, nguyên tắc thiết kế.
- [`context/GLOSSARY.md`](context/GLOSSARY.md): thuật ngữ chuẩn và những từ nên tránh.
- [`apps/ARCHITECTURE.md`](apps/ARCHITECTURE.md): cây thư mục của app và ranh giới giữa frontend với Rust.
- [`apps/docs/ARCHITECH-COMPONENT.md`](apps/docs/ARCHITECH-COMPONENT.md): bản đồ component theo bốn tầng.
- [`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md): cách thao tác issue qua `gh`.
- [`docs/agents/triage-labels.md`](docs/agents/triage-labels.md): năm label triage `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`.
- [`docs/agents/domain.md`](docs/agents/domain.md): agent đọc glossary và ADR thế nào.
