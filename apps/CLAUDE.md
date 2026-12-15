# apps/

Source code của Snow Rise: frontend React chạy trong webview (`src/`), logic nghiệp vụ Rust (`crates/core/`), vỏ Tauri (`src-tauri/`). Nền kỹ thuật chốt ở #84; khung app (ba cửa sổ, capability, CSP, bản cài NSIS) dựng ở #87.

Chạy từ `apps/`: `pnpm install`, `pnpm tauri dev` (chạy thử), `cargo test --workspace`, `cargo clippy --workspace --all-targets -- -D warnings`, `pnpm tauri build` (bản cài ở `target/release/bundle/nsis/`).

| File | Chứa gì | Đọc khi |
|---|---|---|
| `ARCHITECTURE.md` | Nguyên tắc, cây thư mục, nhóm tính năng, ranh giới frontend và Rust, bảo mật, phần để lại cho milestone | Trước khi thêm file hoặc chọn chỗ đặt code |
| `docs/database.md` | Schema SQLite: sơ đồ bảng và khoá ngoại, quy ước (tên, cột chung, FK, `CHECK`, JSON, xoá), xuất và nhập | Viết migration, truy vấn hay repository |
| `docs/adr/` | ADR của app, gọi là "ADR app NNNN" để khỏi lẫn với ADR của dự án. 0001 workspace và crate `core`; 0002 MCP là binary của app với `--mcp`; 0003 rusqlite, PRAGMA; 0004 kiểu lưu; 0005 migration và nhập file cũ; 0006 kiểm DB; 0007 identifier và vị trí file; 0008 Rust là nguồn đúng, event `data-changed`; 0009 Hoàn tác ở Rust; 0010 khoá phân số; 0011 xoá không phải trạng thái; 0012 MCP nối tiến trình chính qua named pipe, token theo lượt; 0013 file ngôn ngữ YAML chia theo màn, build ra JSON | Trước khi sửa khu vực đã có ADR; ghi một quyết định kiến trúc mới |
| `docs/file-ngon-ngu.md` | Quy ước file ngôn ngữ: cây `locales/`, đặt khoá, tham chiếu tên khái niệm, comment ngữ cảnh, script build và kiểm | Thêm hay sửa một chuỗi giao diện; viết code gọi `t()` |
| `docs/ARCHITECH-COMPONENT.md` | Bản đồ component theo bốn tầng: nằm ở đâu, dựng từ gì, ai đang dùng | Sửa một component và cần biết ảnh hưởng tới đâu |

Rule dựng component và design token nằm ở `design/` (xem `design/CLAUDE.md`). Quyết định của cả dự án nằm ở `docs/adr/` gốc repo.

## Cách làm việc khi implement

Bốn nguyên tắc dưới đây nghiêng về cẩn trọng hơn tốc độ. Việc vặt (sửa typo, đổi một dòng) thì tự phán đoán.

### 1. Nghĩ trước khi code

- Nêu giả định thành lời trước khi làm.
- Yêu cầu có nhiều cách hiểu thì trình bày các cách hiểu để user chọn.
- Thấy cách đơn giản hơn thì nói ra; phản biện khi có lý do.
- Gặp chỗ mơ hồ thì dừng, gọi tên chỗ mơ hồ và hỏi.

### 2. Đơn giản trước

Viết lượng code tối thiểu giải quyết đúng yêu cầu: chỉ tính năng được yêu cầu, abstraction chỉ khi đã có hai chỗ dùng, cấu hình chỉ khi được yêu cầu, xử lý lỗi chỉ cho tình huống xảy ra được.

Phép thử: một senior engineer có bảo chỗ này rườm rà không? Có thì viết lại cho ngắn.

### 3. Sửa surgical

Mỗi dòng trong diff truy được về yêu cầu của user.

- Giữ nguyên code, comment và format lân cận; viết theo style sẵn có của file.
- Dọn import, biến, hàm mà chính thay đổi của mình làm thừa.
- Dead code có từ trước thì báo cho user và để nguyên.

### 4. Làm theo mục tiêu kiểm chứng được

Đổi việc thành mục tiêu kiểm chứng được, rồi lặp tới khi đạt:

- "Thêm validation" → viết test cho input sai, rồi làm test pass.
- "Sửa bug" → viết test tái hiện bug, rồi làm test pass.
- "Refactor X" → test pass cả trước lẫn sau.

Việc nhiều bước thì nêu kế hoạch ngắn trước khi làm, mỗi bước kèm cách kiểm: `1. [Bước] → kiểm: [cách kiểm]`.

Xong khi: mọi bước trong kế hoạch đã qua bước kiểm của nó, và kết quả kiểm được báo lại cho user.
