# Cụm đã bỏ

Cách viết cũ của một hành vi đã đổi hay đã bỏ. `scripts/check-docs.py` (luật `cum-da-bo`) báo mọi chỗ còn khớp trong `docs/product/` và `context/`, nên phần quét các file đã viết sau một grilling do script làm, không theo danh sách viết tay.

- Thêm dòng khi grilling chốt đổi hay bỏ một hành vi mà tài liệu đã viết đang mô tả (`quy-trinh-nhom.md`, Issue grilling). Thuật ngữ bỏ hẳn thì ghi ở mục "Đã bỏ" của `context/GLOSSARY.md`, không ghi ở đây.
- Mỗi dòng: `` - `<regex Python>` → <cách viết mới> (#<issue>) ``. Regex không phân biệt hoa thường. Viết mẫu đủ hẹp để chỉ khớp cách viết cũ.
- Một chỗ khớp vẫn hợp lệ khi trong 40 ký tự trước hay sau nó có "thay", "bỏ", "không còn", "không có", "trước", "ban đầu" hay "sau 1.0", tức câu đang nói về cách cũ.

## Cụm

- `tab agent (đang )?(ẩn|không hiện)` → lần dò gần nhất chưa đạt; tab Agent luôn hiện, khi đó là khối hướng dẫn kết nối (#74)
- `tab agent (đang )?hiện(?! khối| khung)` → lần dò gần nhất đạt; tab Agent là khung trò chuyện (#74)
- `đổi lịch làm việc` → bản 1.0 không đổi được: ngày làm việc cố định Thứ Hai–Thứ Sáu (#74)
- `giờ làm (riêng )?(từng|mỗi|của từng) thứ` → một giờ làm cho mọi ngày (#74)
- `mở thùng rác` → mở Cài đặt › Thùng rác (#74)
- `cài đặt › widget|mục widget` → Cài đặt › Tập trung (#74)
- `vào thẳng hôm nay` → vào màn mở app, mặc định Hôm nay (#74)
- `giữ vài bản` → giữ 7 bản sao lưu mới nhất, không tính theo ngày lịch (#23)
- `khôi phục chỉ dùng cho thùng rác` → khôi phục là lấy lại cái đã mất: việc từ thùng rác, dữ liệu từ bản sao lưu (#23)
- `websearch,? (và )?webfetch|webfetch,? (và )?websearch` → agent chỉ giữ WebSearch, WebFetch bị tắt (#24, [ADR-0036](../adr/0036-agent-khong-co-webfetch.md))
- `tool (từ chối|trả lỗi)[^.]{0,80}(xoá vĩnh viễn|xoá channel)` → MCP local không có tool xoá vĩnh viễn, xoá channel, đổi Cài đặt hay kết nối Google; client giả gửi lệnh ngoài hợp đồng thì tiến trình chính từ chối (#24, [ADR-0034](../adr/0034-gioi-han-cung-cua-agent-la-khong-co-tool.md))
- `(chỉ )?tạo( lịch chạy)? khi người dùng đồng ý|tự đặt lịch chạy` → agent đề xuất lịch chạy; lịch chỉ được tạo hay sửa khi người dùng bấm [Tạo lịch] (#24, [ADR-0035](../adr/0035-lich-chay-chi-tao-khi-nguoi-dung-bam.md))
- `\+ thêm subtask|\+ subtask` → "+ Thêm bước", nút "+ Bước" (#100)
- `bật/dừng timer` → "Phím bấm giờ", "Đang dùng cho bấm giờ" (#100)
- `tự hiện widget` → "Hiện việc đang bấm giờ khi rời Snow Rise" (#100)
- `hết quota` → "Hết giới hạn dùng tới 14:30" (#100)
- `context (\d+k|--|<)` → "Cuộc này đầy 42%", không hiện số token (#100)
- `· reset` → "· làm mới 14:30" (#100)
- `"màn mở app"|màn mở app\s+\[` → nhãn "Mở vào màn" [Hôm nay ▾] (#100)
- `app khác dùng` → "đang được phần mềm khác dùng" (#100)
- `vì app đã thoát` → "Lượt bị ngắt vì Snow Rise đã thoát" (#100)
- `chọn file…|mở được file này|để mở file này` → "Chọn bản sao lưu…", "Không mở được bản sao lưu này", "Cần bản Snow Rise mới hơn để mở bản sao lưu này" (#100)
- `#personal` → channel mẫu "#Cá nhân" (#100)
- `cửa sổ hẹp do design chốt` → ngưỡng tự thu thanh 1304 / 1168, phần ngày Hôm nay tối thiểu 600 ([`windows.md`](../product/features/windows.md) FR-WIN-42, #110)
- `bề rộng cửa sổ \(design chốt\)` → cột Bảng tối thiểu 280, số cột vừa vùng chính (FR-BL-03, #110)
- `nền xanh lá` → việc đang chạy timer: ⏸ và thời gian chữ trung tính, không đổ nền màu (#123)
- `không có hạn chót đã qua` → không trôi khi hạn chót là hôm nay hoặc đã qua (FR-DRIFT-26, #115)
- `thả lên tiêu đề (ngăn )?(đang )?thu gọn` → thả lên tiêu đề một ngăn, đang mở hay thu gọn, thì vào cuối ngăn (FR-DRIFT-14, #116)
