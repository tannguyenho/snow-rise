# Cargo workspace: logic nghiệp vụ nằm trong crate `core`, không phụ thuộc Tauri

Phần Rust của app là một Cargo workspace có hai crate:

- `crates/core` chứa logic nghiệp vụ, repository, migration, job nền và ngăn xếp Hoàn tác. Crate này không phụ thuộc Tauri. Thời điểm hiện tại và timezone đi vào qua một đồng hồ truyền vào (TEST-01).
- `src-tauri` là vỏ: command, cửa sổ, khay, phím tắt toàn cục, toast, và vòng nhịp gọi các job của `core`.

CLD-06 đòi logic nghiệp vụ viết bằng Rust thuần, không phụ thuộc chuyện dữ liệu nằm ở local hay trên cloud. Tách crate thì trình biên dịch giữ ranh giới này: `core` không import được Tauri. Code do agent viết và người dùng chỉ duyệt cấu trúc, nên một ranh giới do trình biên dịch giữ chắc hơn một quy ước ghi trong tài liệu. Lõi này còn có thể dùng lại sau 1.0, cho một server đồng bộ hay một client khác.

## Các phương án đã cân nhắc

- **Một crate, logic nằm trong `src-tauri/src/services/`** (khuôn cũ của `ARCHITECTURE.md`): bị loại. Đơn giản hơn một chút, nhưng chỉ cần một dòng `use tauri::…` trong `services/` là phá CLD-06 mà không ai báo.

## Hệ quả

- Test Unit và Tích hợp của logic nghiệp vụ chạy bằng `cargo test -p core`, không cần dựng app Tauri.
- Command trong `src-tauri` chỉ nhận tham số, gọi `core` và trả kết quả.

Chốt 08/12/2026 (nguồn: issue #84, vòng 1 Q5, vòng 2 Q18).
