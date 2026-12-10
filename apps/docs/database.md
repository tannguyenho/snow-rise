# Database

Schema SQLite của Snow Rise: bảng, quan hệ và quy ước. Nguồn khái niệm là SRS mục 2 (`docs/product/SRS.md`). Danh sách cột đầy đủ chỉ nằm trong file migration (`crates/core/migrations/`), không chép vào đây: sửa schema là viết migration mới, rồi cập nhật sơ đồ và bảng dưới nếu bảng hay quan hệ đổi.

Quyết định nền: [ADR app 0003](adr/0003-rusqlite-mot-ket-noi-ghi-ben-full.md) (rusqlite, PRAGMA, `STRICT`), [0004](adr/0004-kieu-luu-uuid-text-thoi-diem-mili-giay.md) (kiểu lưu), [0005](adr/0005-migration-tu-viet-nang-file-xuat-qua-migration.md) (migration, nhập file cũ), [0010](adr/0010-thu-tu-bang-khoa-phan-so.md) (khoá phân số), [0011](adr/0011-da-xoa-khong-phai-trang-thai.md) (xoá không phải trạng thái).

## Sơ đồ

Mỗi đường là một khoá ngoại thật. Nhãn ghi tên cột FK.

```mermaid
erDiagram
    channel ||--o{ task : "channel_id"
    channel ||--o{ goal : "channel_id"
    channel ||--o{ series : "channel_id"
    goal |o--o{ task : "goal_id"
    goal |o--o{ series : "goal_id"
    series |o--o{ task : "series_id"
    series ||--o{ series_skip_date : "series_id"
    task ||--o{ subtask : "task_id"
    task ||--o{ timebox : "task_id"
    task ||--o{ time_entry : "task_id"
    subtask |o--o{ time_entry : "subtask_id"
    task ||--o{ task_activity : "task_id"
    task |o--o| active_timer : "task_id, last_task_id"
    subtask |o--o| active_timer : "subtask_id, last_subtask_id"
    agent_schedule |o--o{ conversation : "schedule_id"
    conversation ||--o{ message : "conversation_id"
    conversation ||--o{ agent_change : "conversation_id"
    task |o--o{ agent_change : "task_id"
    goal |o--o{ agent_change : "goal_id"
    channel |o--o{ agent_change : "channel_id"
    agent_schedule |o--o{ agent_change : "schedule_id"
    agent_memory |o--o{ agent_change : "memory_id"
```

`profile`, `external_event` và `tip` không có khoá ngoại: cả file dữ liệu thuộc về một hồ sơ (CLD-05), sự kiện ngoài trỏ tới lịch Google bằng ID ngoài, tip là dữ liệu của app.

## Bảng

| Bảng | Thực thể (SRS 2.2) | Nội dung chính | Xuất |
|---|---|---|---|
| `profile` | Hồ sơ, phần của hồ sơ trong Kết nối lịch ngoài | Đúng một dòng. Cài đặt của hồ sơ là cột có kiểu (SRS 2.4); lịch Snow Rise trên Google; lịch Google được chọn (JSON); lần chạy gần nhất của bước trôi vào Drift | ✓ |
| `channel` | Channel | tên, màu, `sort_key` | ✓ |
| `goal` | Mục tiêu | channel, tiêu đề, ghi chú, tuần bắt đầu, trạng thái, đã từng có việc, thời điểm hoàn thành, `sort_key` | ✓ |
| `task` | Việc | channel, mục tiêu?, series? + ngày gốc?, tiêu đề, ghi chú, thời lượng, priority, `due_at` / `due_date`, `status`, ngày dự định, ngăn, thời điểm vào ngăn, lần Keep gần nhất, `sort_key`, `goal_sort_key`, thời điểm hoàn thành | ✓ |
| `subtask` | Subtask | việc, tiêu đề, đã xong, `sort_key`, Kế hoạch? | ✓ |
| `series` | Series | channel, mục tiêu?, mẫu (tiêu đề, ghi chú, thời lượng, priority, subtask dạng JSON), quy tắc lặp (cột `rule_*`), giờ cố định?, đã dừng | ✓ |
| `series_skip_date` | Ngày ngoại lệ | series, ngày gốc; `UNIQUE (series_id, date)` | ✓ |
| `timebox` | Timebox | việc, bắt đầu, kết thúc, ID sự kiện trên lịch Snow Rise?, cần đẩy lên Google | ✓ |
| `time_entry` | Bản ghi thời gian | việc, subtask?, bắt đầu, kết thúc, nguồn, ngày làm việc | ✓ |
| `active_timer` | Timer đang chạy | Tối đa một dòng: việc, subtask?, bắt đầu, mốc "còn chạy"; dòng chạy gần nhất (việc, subtask) cho phím bật/dừng timer | ✓ |
| `task_activity` | Nhật ký hoạt động | việc, thời điểm, loại, trước và sau (JSON), tác nhân. Chỉ thêm | ✓ |
| `conversation` | Cuộc trò chuyện | tiêu đề, ID phiên Claude Code, model, effort, lịch chạy?, hàng chờ (JSON), tạm ngưng, context window (JSON) | ✓ |
| `message` | Tin nhắn | cuộc, vai, nội dung, tool đã gọi, câu hỏi kèm lựa chọn, khối đề xuất lịch chạy, lỗi (JSON). Chỉ thêm: bấm [Tạo lịch] hay [Không] trên khối đề xuất lưu thành một tin vai hệ thống trỏ tới tin của khối (#95) | ✓ |
| `agent_change` | Thay đổi của agent | cuộc, số thứ tự lượt, thứ tự trong lượt, `target_kind` + một trong năm FK, trước và sau (JSON), thời điểm hoàn tác | ✓ |
| `agent_schedule` | Lịch chạy | tên, giờ, các thứ (bitmask), lời nhắn, model, effort, bật, lần chạy gần nhất (thời điểm, kết quả) | ✓ |
| `agent_memory` | Ghi nhớ | nội dung, tác giả | ✓ |
| `external_event` | Sự kiện ngoài | lịch, tiêu đề, bắt đầu, kết thúc hoặc ngày, màu, rảnh/bận, phản hồi, loại, ID ngoài. Bản sao dẫn xuất (CLD-11) | ✗ |
| `tip` | Tip | chữ `vi`, `en`. Migration nạp sẵn 6 tip (FR-OB-06) | ✗ |

Phần của Kết nối lịch ngoài thuộc về máy (tài khoản, trạng thái) nằm ở `machine-settings.json` ([ADR app 0007](adr/0007-identifier-va-vi-tri-file-du-lieu.md)), token nằm trong Credential Manager (CLD-11).

## Quy ước

**Tên.** Bảng và cột tiếng Anh, `snake_case`, tên bảng số ít. Cột FK đặt `<bảng>_id`.

**Cột chung.** Mọi bảng có `id TEXT PRIMARY KEY` (UUIDv7, CLD-01), `created_at`, `updated_at`, `deleted_at`. Ngoại lệ:
- `task_activity`, `message`: chỉ thêm, nên không có `updated_at`, `deleted_at`;
- `external_event`, `tip`: không có `deleted_at`.

Bảng nối như `series_skip_date` cũng có `id` riêng; ràng buộc duy nhất là một `UNIQUE` riêng. Repository tự đặt `created_at`, `updated_at`, `deleted_at` (CLD-07).

**Khoá ngoại đầy đủ.** Mọi tham chiếu giữa hai bảng là một `FOREIGN KEY` thật, không có cột ID "mềm". Đối tượng của `agent_change` có thể là việc, mục tiêu, channel, lịch chạy hay ghi nhớ, nên bảng có năm cột FK có thể trống, một `CHECK` bắt tối đa một cột có giá trị, và `target_kind` giữ loại đối tượng sau khi FK bị đặt về trống.

**Quan hệ nhiều-nhiều.** Hạn chế tối đa. Chỉ thêm khi có nhu cầu truy vấn thật, và khi thêm thì luôn là một bảng trung gian, biến quan hệ M:N thành hai quan hệ 1-N. Schema hiện tại không có quan hệ M:N nào.

**Không có FK vòng.** Hai bảng không trỏ vào nhau. "Cuộc của lần chạy gần nhất" của một lịch chạy là `conversation` mới nhất có `schedule_id` đó, suy ra lúc đọc (CLD-10).

**Hành vi khi dòng cha bị xoá hẳn.** Chỉ bước purge 30 ngày (CLD-04) mới `DELETE` dòng cha.

| FK | `ON DELETE` | Lý do |
|---|---|---|
| `subtask`, `timebox`, `time_entry`, `task_activity` → `task` | `CASCADE` | Purge việc kéo theo dữ liệu con |
| `series_skip_date` → `series` | `CASCADE` | |
| `message`, `agent_change` → `conversation` | `CASCADE` | |
| `task.goal_id`, `series.goal_id` | `SET NULL` | Việc chỉ bỏ liên kết (#14) |
| `task.series_id` | `SET NULL` | |
| `time_entry.subtask_id` | `SET NULL` | Bản ghi thành bản ghi ở mức việc (ADR-0021) |
| Các FK của `active_timer` | `SET NULL` | |
| Năm FK đối tượng của `agent_change` | `SET NULL` | Dòng vẫn hiện trong khối Đã thay đổi, chỉ không hoàn tác được nữa (ADR-0025) |
| `conversation.schedule_id` | `SET NULL` | |
| `task`, `goal`, `series` → `channel` | `RESTRICT` | Xoá channel phải chuyển hết sang channel nhận trước (FR-VIEC-63) |

**Xoá.** Xoá là gắn `deleted_at`, không đổi trạng thái; khôi phục là xoá `deleted_at` ([ADR app 0011](adr/0011-da-xoa-khong-phai-trang-thai.md)). Repository lọc `deleted_at IS NULL` ở một chỗ.

**Bất biến bằng `CHECK`.** Ràng buộc giữa các cột của cùng một dòng viết thành `CHECK` trong SQL, không chỉ kiểm trong Rust. Ví dụ: việc ở `drift` không có ngày; instance không ở `drift`; chỉ một trong `due_at`, `due_date`; mỗi `rule_kind` có đủ cột nó cần; giờ Nhắc đầu ngày là giờ chẵn.

**Bảng một dòng.** `profile` và `active_timer` có cột `singleton INTEGER NOT NULL DEFAULT 1 UNIQUE CHECK (singleton = 1)`.

**Cột JSON.** Chỉ dùng cho giá trị được chụp lại hay danh sách đi kèm, luôn đọc và ghi cả khối, không truy vấn từng phần tử: subtask của mẫu series, trước/sau của `task_activity` và `agent_change`, các phần phụ của `message`, hàng chờ và context window của `conversation`, lịch Google được chọn trong `profile`. Thứ gì có vòng đời riêng thì thành bảng. Rust kiểm dạng JSON bằng `serde` khi đọc và ghi.

**Quy tắc lặp.** Cột tường minh, không dùng RRULE:

| Cột | Giá trị |
|---|---|
| `rule_kind` | `daily`, `workdays`, `weekly`, `monthly_day`, `monthly_nth`, `yearly` |
| `rule_every` | 1–12 |
| `rule_weekdays` | Bitmask, Thứ Hai = 1 … Chủ Nhật = 64 |
| `rule_month_day` | 1–31 |
| `rule_nth` | 1–4, −1 là cuối cùng |
| `rule_nth_weekday` | Thứ dùng với `rule_nth` |
| `rule_year_date` | `MM-DD` |
| `fixed_time` | `HH:mm` hoặc trống |

**Thứ tự.** Cột `sort_key` là khoá phân số dạng chuỗi ([ADR app 0010](adr/0010-thu-tu-bang-khoa-phan-so.md)).

**Dữ liệu tự sinh idempotent (CLD-09).** Instance có chỉ mục duy nhất `(series_id, origin_date) WHERE series_id IS NOT NULL`. Instance đã xoá vẫn giữ chỗ, nên bước sinh không tạo lại.

**Tìm kiếm (FR-VIEC-64).** Rust đăng ký một hàm SQLite `fold()`: chữ thường, bỏ dấu, `đ` thành `d`. Truy vấn tìm theo tiêu đề là `WHERE fold(title) LIKE '%' || fold(?) || '%'`. Không dùng FTS5 (không khớp giữa chừng một từ), không lưu cột đã bỏ dấu. Chỉ thêm cột phụ nếu đo với MAU-5NAM thấy chậm.

**Chỉ mục.** Chọn khi viết truy vấn, theo đo đạc với MAU-5NAM. Ngoài `UNIQUE` của quy ước, không có chỉ mục nào bắt buộc từ trước.

## Xuất và nhập

File xuất (CLD-13) là JSON có số schema và một danh sách dòng cho mỗi bảng có dấu ✓ ở bảng trên, tên cột giữ nguyên. Nhập đi qua DB tạm, chạy migration để nâng file cũ, rồi thay dữ liệu thật trong một transaction có `defer_foreign_keys` ([ADR app 0005](adr/0005-migration-tu-viet-nang-file-xuat-qua-migration.md)).
