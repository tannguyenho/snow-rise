# Tài liệu domain

Cách các skill engineering đọc và dùng tài liệu domain của repo này khi khảo sát codebase.

## Trước khi khảo sát, hãy đọc

- **`context/GLOSSARY.md`**: thuật ngữ. Mục **Đã bỏ** ở cuối liệt kê những gì không còn dùng.
- **`docs/adr/`**: các ADR đụng tới khu vực bạn sắp làm, đọc tới hết file. Các dòng `Ghi chú dd/mm/yyyy` ở cuối một ADR cũ thay một phần thân của nó. Quyết định kiến trúc riêng của code app nằm ở `apps/docs/adr/`.

## Dùng đúng từ vựng của glossary

Khi output của bạn gọi tên một khái niệm domain (trong tiêu đề issue, đề xuất refactor, giả thuyết, tên test), dùng đúng thuật ngữ in đậm trong `context/GLOSSARY.md`. Từ ở dòng `_Avoid_` dưới một thuật ngữ thì thay bằng chính thuật ngữ đó.

Nếu khái niệm bạn cần chưa có trong glossary, đó là một tín hiệu: hoặc bạn đang tự chế ra ngôn ngữ mà dự án không dùng (cân nhắc lại), hoặc đó là một lỗ hổng thật (ghi lại để xử lý bằng `/grill-with-docs`).

## Nêu rõ khi mâu thuẫn với ADR

Nếu output của bạn đi ngược một ADR đang có, nêu ra rõ ràng:

> _Mâu thuẫn với [ADR-0018](../adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md) (timebox tạm không lưu), nhưng đáng mở lại vì…_
