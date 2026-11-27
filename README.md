# SnowRise — ứng dụng lập kế hoạch ngày

Ứng dụng lập kế hoạch ngày có chủ đích. Ứng dụng tham chiếu [Sunsama](https://www.sunsama.com): gom task và lịch về một chỗ, dẫn người dùng qua các ritual mỗi ngày và mỗi tuần, timebox task lên lịch, theo dõi thời gian tập trung, và có AI hỗ trợ lập kế hoạch.

> **Trạng thái:** repo mới khởi tạo, chưa có code. Hiện có bảng thuật ngữ và tài liệu hướng dẫn cho agent. Hướng kỹ thuật cho bản 1.0: app Windows viết bằng Tauri + React + TypeScript, backend TypeScript chạy trên Linux.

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
├── README.md
├── CLAUDE.md          # chỉ dẫn cho agent
├── GLOSSARY.md        # bảng thuật ngữ chung (ngày làm việc, task, priority…)
├── .claude/
│   ├── settings.json
│   └── skills/        # skill cho agent: grill-with-docs, code-review, prototype…
└── docs/
    └── agents/        # cách agent dùng issue tracker, label triage và tài liệu domain
```

Quyết định khó đảo ngược sẽ ghi vào `docs/adr/` khi được chốt.

## Tài liệu

- [`GLOSSARY.md`](GLOSSARY.md): thuật ngữ chuẩn và những từ nên tránh. Khi viết tài liệu, issue hay code, dùng đúng thuật ngữ ở đây.
- [`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md): issue nằm trên GitHub Issues của repo này, thao tác qua `gh`.
- [`docs/agents/triage-labels.md`](docs/agents/triage-labels.md): năm label triage `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`.
- [`docs/agents/domain.md`](docs/agents/domain.md): agent đọc `GLOSSARY.md` và `docs/adr/` thế nào.
