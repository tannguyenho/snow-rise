# File ngôn ngữ

Mọi chữ hiện trên giao diện nằm trong file ngôn ngữ. Code chỉ gọi khoá (FR-OB-28 đến 30). Lý do chọn cách tổ chức dưới đây: ADR app 0013. Câu chữ viết thế nào (tên hiển thị, giọng văn): `design/.rules/UX-WRITING.md`.

## Cây thư mục

```
apps/locales/
├── vi/
│   ├── chung.yaml        # Tên khái niệm (nhóm `ten`), nút và chữ dùng chung
│   ├── hom-nay.yaml      # Mỗi màn, tab, popup hay cửa sổ một file
│   ├── luu-tru.yaml
│   └── …
├── en/                   # Đúng các file và khoá như vi/
└── build/                # vi.json, en.json do script sinh ra; không sửa tay
```

Tên file theo tên màn trong PRD mục 6, viết thường, không dấu, nối bằng gạch ngang. Thông báo Windows và toast của một nhóm tính năng nằm trong file của màn chính của nhóm đó (vd. Nhắc đầu ngày trong `thong-bao.yaml`).

## Viết một chuỗi

```yaml
# Toast sau khi kéo việc vào Lưu trữ. Một dòng, tối đa 40 ký tự.
da_chuyen_vao_luu_tru: "Đã chuyển {{so}} việc vào $t(ten.drift)"
```

- **Khoá** tiếng Việt không dấu, `snake_case`, nói chuỗi dùng để làm gì, không chép nội dung chuỗi. Khoá đầy đủ là `<tên file>.<khoá>`, vd. `luu_tru.da_chuyen_vao_luu_tru`.
- **Tên khái niệm** luôn gọi qua `$t(ten.<khái niệm>)`, không gõ thẳng "Lưu trữ", "khung giờ" vào chuỗi. Tên khái niệm là thuật ngữ chuẩn của glossary: `ten.drift`, `ten.timebox`, `ten.keep`, `ten.let_go`…
- **Biến** viết `{{tên}}`, tên biến tiếng Việt không dấu.
- **Comment** đặt ngay trên chuỗi, chỉ ở file `vi`: chuỗi hiện ở đâu, dài tối đa bao nhiêu, biến là gì. Chuỗi mà tên khoá đã đủ rõ thì không cần comment.
- Đổi câu chữ chỉ đổi giá trị, không đổi khoá.

## Script

- **Build:** đọc YAML, thay mọi `$t(…)`, ghi `build/vi.json` và `build/en.json` phẳng. Frontend nhập JSON này. Rust nhúng nó bằng `include_str!`. Harness của agent đọc nhóm `ten` của ngôn ngữ đang dùng.
- **Kiểm:** báo lỗi và liệt kê từng chỗ khi:
  - một khoá có ở `vi` mà không có ở `en`, hay ngược lại;
  - một `$t(…)` trỏ tới khoá không có;
  - các `$t(…)` tham chiếu vòng lẫn nhau.

Bản 1.0 chỉ hiện `vi`. File `en` có đủ khoá, giá trị chưa cần dịch chuẩn (FR-OB-29, 30).
