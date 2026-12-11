# Kiến trúc app

App Windows viết bằng Tauri 2: frontend React + TypeScript chạy trong webview, phần Rust là một Cargo workspace. macOS là đích sau 1.0 (chưa viết, chưa test gì cho macOS); iOS và mobile không đi qua app này.

Trạng thái: chưa có code. Cây dưới đây là cây đích, chốt ở #84. Thư mục và file cấu hình (`package.json`, `Cargo.toml`, `tauri.conf.json`…) được tạo khi bắt đầu implement.

## Nguyên tắc

Thứ tự ưu tiên khi các tiêu chí kéo nhau:
1. không mất, không hỏng dữ liệu (SAFE);
2. đơn giản, kiểm chứng được: ít phụ thuộc, ít tầng trừu tượng;
3. đạt đúng ngưỡng PERF, không tối ưu vượt ngưỡng;
4. sẵn sàng cloud đúng mức CLD-01 đến CLD-13, không làm thêm.

Code do agent viết. Người dùng duyệt cấu trúc qua graphify và chỉ đọc code ở một số chỗ, nên:
- code ngắn, không dài dòng; abstraction chỉ khi đã có hai chỗ dùng;
- thư mục và module chia theo nhóm tính năng, cùng một cách chia ở frontend, Rust và `docs/product/features/`, để đồ thị gom cụm đúng;
- trình biên dịch và test giữ ranh giới thay cho người review: crate `core` tách khỏi Tauri, type TS sinh từ Rust, bảng SQL `STRICT` có `CHECK`.

Thư viện ngoài: chỉ plugin chính thức của Tauri và crate, gói npm phổ biến, còn được bảo trì; ghim phiên bản. Phần khó và dễ sai (SQLite, OAuth, render markdown) luôn dùng thư viện. Phần ngắn (ngăn xếp Hoàn tác, event "đã đổi", vòng nhịp job, khoá phân số, hàm `t()`) thì tự viết. Code riêng Windows gom vào `platform/`; khi giá ngang nhau thì chọn crate chạy được cả macOS (vd. `keyring`).

## Cây thư mục

```
apps/
├── Cargo.toml                  # Workspace: crates/core, src-tauri (ADR app 0001)
├── package.json
├── vite.config.ts              # Ba trang: main.html, widget.html, quick-add.html
├── main.html  widget.html  quick-add.html
├── locales/                    # vi/, en/: YAML theo màn, build ra JSON dùng chung cho frontend và Rust (ADR app 0013)
│
├── crates/core/                # LÕI: logic nghiệp vụ Rust thuần, không phụ thuộc Tauri
│   ├── src/
│   │   ├── lib.rs
│   │   ├── clock.rs            # Đồng hồ truyền vào (TEST-01)
│   │   ├── db/                 # Mở DB, PRAGMA, kiểm DB, migrate, repository chung, fold(), khoá phân số
│   │   ├── undo.rs             # Ngăn xếp Hoàn tác 20 thao tác (ADR app 0009)
│   │   ├── jobs/               # Job nền: mỗi job tự hỏi "đến hạn chưa", idempotent
│   │   └── <nhóm>/             # Một module mỗi nhóm tính năng (bảng dưới)
│   ├── migrations/             # 0001_init.sql, … nhúng vào binary (ADR app 0005)
│   └── tests/                  # Test Tích hợp với SQLite thật
│
├── src-tauri/                  # VỎ: Tauri
│   ├── src/
│   │   ├── main.rs             # Kiểm --mcp TRƯỚC Tauri và single-instance (ADR app 0002)
│   │   ├── lib.rs              # tauri::Builder: plugin, command, state, event
│   │   ├── commands/           # #[tauri::command] async, mỏng: gọi core, trả kết quả
│   │   ├── mcp.rs              # Chế độ --mcp: chuyển lời gọi tool sang tiến trình chính qua named pipe (ADR app 0012)
│   │   ├── heartbeat.rs        # Vòng nhịp 60 giây gọi các job của core
│   │   ├── agent.rs            # Chạy `claude -p`
│   │   ├── windows.rs  tray.rs  shortcuts.rs  notifications.rs
│   │   ├── platform/           # Code riêng Windows (Credential Manager, khoá màn hình…)
│   │   ├── test_hooks.rs       # Chỉ có khi bật feature test-hooks
│   │   └── error.rs            # Kiểu lỗi chung, serialize sang frontend
│   ├── capabilities/           # main.json, widget.json, quick-add.json
│   ├── build.rs                # Khai quyền cho từng command của app
│   └── tauri.conf.json         # identifier, cửa sổ, CSP, bundle, updater
│
├── src/                        # FRONTEND: React, chạy trong webview
│   ├── entries/                # main.tsx, widget.tsx, quick-add.tsx
│   ├── features/<nhóm>/        # Một thư mục mỗi nhóm tính năng
│   ├── components/             # UI dùng chung
│   ├── ipc/                    # Nơi DUY NHẤT gọi sang Rust: bindings sinh bởi tauri-specta, query key, nghe data-changed
│   ├── hooks/
│   └── lib/                    # t(), markdown
│
├── public/
└── docs/
    ├── adr/                    # ADR của app
    ├── database.md             # Schema: bảng, quan hệ, quy ước
    └── ARCHITECH-COMPONENT.md  # Bản đồ component theo bốn tầng
```

Workflow build (thường dùng `tauri-action`) đặt ở `.github/workflows/` tại gốc repo, vì GitHub chỉ đọc workflow ở đó.

### Nhóm tính năng

Theo PRD mục 4. Nhóm 11 tách làm hai như file features.

| # | Nhóm | `src/features/` | `crates/core/src/` | Features |
|---|---|---|---|---|
| 1 | Việc | `tasks/` | `tasks/` | `viec.md` |
| 2 | Drift | `drift/` | `drift/` | `drift.md` |
| 3 | Mục tiêu | `goals/` | `goals/` | `muc-tieu.md` |
| 4 | Hôm nay | `today/` | `today/` | `hom-nay.md` |
| 5 | Bảng và Lịch | `board-calendar/` | `board_calendar/` | `bang-va-lich.md` |
| 6 | Chế độ tập trung | `focus/` | `focus/` | `tap-trung.md` |
| 7 | Agent | `agent/` | `agent/` | `agent.md` |
| 8 | Google Calendar | `google-calendar/` | `google_calendar/` | `lich-google.md` |
| 9 | Windows | `windows/` | (vỏ: `src-tauri`) | `windows.md` |
| 10 | Thông báo | `notifications/` | `notifications/` | `thong-bao.md` |
| 11 | Onboarding | `onboarding/` | `onboarding/` | `onboarding.md` |
| 11 | Cài đặt | `settings/` | `settings/` | `cai-dat.md` |
| 12 | Dữ liệu | `data/` | `data/` | `du-lieu.md` |

## Ranh giới

- **Dữ liệu.** Chỉ `crates/core` đụng tới SQLite (CLD-06), qua một kết nối duy nhất của tiến trình chính (CLD-07, [ADR app 0003](docs/adr/0003-rusqlite-mot-ket-noi-ghi-ben-full.md)). Frontend chỉ gọi command. Schema ở [`docs/database.md`](docs/database.md).
- **Nguồn đúng.** Rust là nguồn đúng duy nhất. Mỗi lần ghi phát `data-changed` mang loại thực thể; cửa sổ làm mới truy vấn TanStack Query của loại đó; không có optimistic update ([ADR app 0008](docs/adr/0008-rust-la-nguon-dung-duy-nhat-event-data-changed.md)). State chỉ của giao diện dùng state cục bộ của React.
- **IPC.** Frontend gọi Rust chỉ qua `src/ipc/`. Type và hàm gọi sinh bởi `tauri-specta`, ghim phiên bản.
- **Command.** Mọi command chạm DB khai `async`, phần DB chạy trong `spawn_blocking`. Command chỉ nhận tham số, gọi `core`, trả kết quả hay lỗi của `error.rs`.
- **Đồng hồ.** Logic nghiệp vụ lấy thời điểm và timezone từ đồng hồ truyền vào, không gọi thẳng đồng hồ hệ thống (TEST-01).
- **Job nền.** Một vòng nhịp: chạy mỗi 60 giây, và chạy thêm ngay khi mở app, khi máy thức dậy, khi đổi timezone. Mỗi lần, từng job hỏi "đến hạn chưa" theo thời điểm chạy trước đã lưu, nên app tắt nhiều ngày rồi mở lại vẫn bù đúng (CLD-09). Không dùng thư viện cron. Các job: trôi vào Drift, sinh instance, dọn thùng rác, nhắc, lịch chạy agent, kéo Google mỗi 5 phút, kiểm cập nhật, sao lưu hằng ngày.
- **Cửa sổ.** Ba trang Vite riêng: chính, widget, Thêm việc nhanh. Bundle của từng cửa sổ nhỏ, giúp đạt PERF-04 và PERF-05.

## Bảo mật

- **CSP:** `default-src 'self'`, không nguồn mạng nào, không `unsafe-eval`; ảnh chỉ `'self'` và `data:`. Webview chỉ nạp tài nguyên đóng gói trong app (SAFE-06).
- **Capability:** mỗi cửa sổ một file, chỉ khai command nó dùng. Cửa sổ chính gần như tất cả; widget chỉ timer và Tập trung; Thêm việc nhanh chỉ tạo việc và đọc channel, mục tiêu. Thêm command mới thì khai quyền trong `build.rs` và cấp cho đúng cửa sổ.
- **Tiến trình:** frontend không có quyền shell hay process. Chỉ Rust chạy `claude -p`: tham số truyền dạng mảng, không qua shell; tin nhắn gửi agent đi qua stdin, không nằm trong tham số dòng lệnh.
- **OAuth Google:** PKCE, kiểm `state`, server loopback nghe ở `127.0.0.1` trên cổng ngẫu nhiên, đóng sau một lần nhận. Token chỉ nằm trong Credential Manager (WIN-10).
- **Markdown (SAFE-06):** `react-markdown` + `remark-gfm`, không bật `rehype-raw`, nên HTML thô hiện thành chữ. Link mở qua một command Rust, chỉ nhận `http`, `https`, `mailto`, bằng trình duyệt mặc định. Ảnh hiện thành chữ thay thế kèm link, không tải.
- **Bản build test:** cargo feature `test-hooks` bật mọi cửa test (đồng hồ và timezone giả, dữ liệu mẫu, đường dẫn `claude`, địa chỉ Google, địa chỉ GitHub: TEST-02, 03, 05, 06). Code của các cửa này nằm sau `#[cfg(feature = "test-hooks")]`. CI kiểm binary phát hành không có command test (TC-SRS-24).

## Chọn khi lập milestone

Đổi được trong một PR, không chạm dữ liệu hay cấu trúc, nên chưa chốt:

- trình quản lý gói npm;
- lint và format (Biome hay ESLint + Prettier); Rust dùng `clippy` và `rustfmt`;
- test frontend (Vitest);
- driver test Giao diện (`docs/product/tests/khuon.md` mục 5);
- thư viện log xoay vòng cho SAFE-04 và TEST-04.
