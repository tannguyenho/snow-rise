# Ưu tiên tính năng

**Phase:** 6 · Product
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp–Trung bình (ước lượng công sức là cỡ áo thô; chưa có code để hiệu chỉnh)

---

Dùng **MoSCoW** kèm **cỡ áo** (S: vài ngày, M: 1–2 tuần, L: 3–5 tuần, XL: hơn 5 tuần, cho một người làm bán thời gian [Assumption: chưa biết số giờ mỗi tuần của founder]). Không dùng RICE vì chưa có số Reach thật; mọi điểm RICE lúc này chỉ là đoán.

## Danh sách

| Tính năng | MoSCoW | Cỡ | FR hiện có | Nỗi đau / lý do | Ghi chú |
|---|---|---|---|---|---|
| Mô hình dữ liệu, SQLite, hoàn tác | **Must** | L | SRS | Nền cho mọi thứ | [ADR-0009](../../../docs/adr/0009-mot-file-sqlite-khong-chia-theo-thang.md) |
| Việc (lõi) | **Must** | L | 76 (dùng ~40%) | P3 | Bỏ lặp lại, subtask, hạn chót ở 1.0 |
| Hôm nay | **Must** | M | 25 | P2, P8 | Màn chính |
| Mục tiêu | **Must** | M | 38 (dùng ~60%) | P8; định vị | Khác biệt "mục tiêu đầu ngày" |
| Channel | **Must** | S | trong Việc, Cài đặt | P8 | |
| Drift rút gọn | **Must** | M | 33 (dùng ~50%) | P1, P2 | 2 ngăn thay 6 |
| Bảng tuần | **Must** | M | 38 (dùng ~40%) | Lập kế hoạch theo tuần | Không có timeline giờ |
| Khung Windows, khay, chạy nền, Thêm việc nhanh | **Must** | M | 41 (dùng ~50%) | P3; định vị native | |
| Dữ liệu: sao lưu, xuất, nhập, khôi phục | **Must** | M | Chưa viết (#23) | P6; tiêu chí xong PRD | Cần viết FR |
| Onboarding tối thiểu, Cài đặt | **Must** | S–M | Chưa viết (#22) | — | Cần viết FR |
| Google Calendar (xem sự kiện, đẩy timebox) | **Must** | L | 28 | Lối thoát mobile | Kéo theo xác minh OAuth |
| Ký mã, đóng gói MSIX, Microsoft Store | **Must** (để phát hành) | M | — | Kênh phân phối số 1 | Kiểm Tauri xuất MSIX được không (D1, khoảng trống) |
| Landing page + đặt trước | **Must** (trước code) | S | — | Điều kiện 1 của gate | Làm ở M0 |
| Thanh toán + gói Pro | **Should** | M | — | Bán | VietQR webhook + Microsoft Store |
| Agent trên Claude Code | **Should** (1.1) | XL | 54 | Người dùng sớm | Thêm lớp "nguồn AI" trước khi ra |
| Thông báo (đầu ngày, cuối ngày, tới giờ) | **Should** | M | 38 | P8 ("tối được nghỉ") | Nhắc cuối ngày hỗ trợ "khép ngày" |
| Chế độ tập trung, timer | **Should** | M | 33 | — | |
| Widget desktop | **Should** | M | trong Windows | Nhắc trên desktop (Voz) | Lý do Pro |
| Việc lặp lại, subtask, hạn chót | **Should** | L | trong Việc | — | Lặp lại 5/6 đối thủ có (nghiên cứu cũ) |
| Màn Lịch theo giờ | **Could** | L | trong Bảng và Lịch | — | |
| Trình nhập To Do, Todoist, Google Tasks | **Could** | M | — | P4 | Phụ thuộc định dạng xuất của Microsoft |
| Drift đủ 6 ngăn, Keep / Let go | **Could** | S–M | trong Drift | — | |
| Tiếng Anh | **Could** (Must nếu chọn nhánh B) | M | — | P4 quốc tế | Làm khung đa ngôn ngữ ngay từ đầu (S) |
| Nhập việc bằng giọng nói | **Won't** (1.0) | L | — | Chuyển đổi | |
| Mobile, cloud sync, tài khoản, list chung | **Won't** (1.0) | XL | — | — | PRD mục 7 |
| Sun Arc, sức chứa, thanh cân bằng | **Won't** (1.0) | L | — | Tầm nhìn dài hạn | PRD mục 7 |

## Phụ thuộc

```
Mô hình dữ liệu + hoàn tác
 ├─ Việc ─┬─ Hôm nay ─── Mục tiêu (cột đầu ngày)
 │        ├─ Drift (việc dở trôi sau 4 ngày)
 │        └─ Bảng tuần
 ├─ Channel (Việc cần channel)
 ├─ Dữ liệu (sao lưu, xuất, nhập)
 └─ Google Calendar (đẩy timebox cần Việc có giờ)
Khung Windows ─── Thêm việc nhanh (cần Việc)
Đóng gói, ký mã ─── Microsoft Store ─── Thanh toán Pro
Agent ─── cần toàn bộ lõi + MCP local + lớp "nguồn AI"
```

## Thứ tự xây đề xuất

| Đợt | Nội dung | Cỡ cộng dồn | Kết thúc bằng |
|---|---|---|---|
| 0 | Landing page, đặt trước, phỏng vấn (song song, không code) | S | Có hoặc không có tín hiệu trả tiền (M0) |
| 1 | Mô hình dữ liệu, hoàn tác, Việc lõi, Channel, Hôm nay | ~2 L + M | Founder tự lập kế hoạch được trong app |
| 2 | Mục tiêu, Drift rút gọn, Bảng tuần | +3 M | **Founder dùng làm app chính** (tiêu chí PRD) |
| 3 | Khung Windows, Thêm việc nhanh, Dữ liệu, onboarding tối thiểu | +3 M | Beta cho 30 người được |
| 4 | Google Calendar, đóng gói MSIX, ký mã, Microsoft Store | +L + M | Ra mắt tiếng Việt |
| 5 | Thanh toán, Thông báo, widget, timer | +4 M | Bản 1.1 bán được |
| 6 | Agent | +XL | Bản 1.2 cho người dùng sớm |

Ước lượng thô [Estimate, độ tin cậy Thấp]: đợt 1–4 khoảng **4–6 tháng** cho một người làm bán thời gian chăm chỉ. So với 12 nhóm đầy đủ (ước 10–15 tháng [Estimate]), vòng lõi kịp beta trong Q2/2027; **không kịp** cửa sổ To Do ở nhánh B (cần ~04/2027 và thêm tiếng Anh, trình nhập).

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Ngay cả vòng lõi cũng khó kịp cửa sổ To Do; nhánh B gần như không khả thi.

**Cờ vàng (Yellow Flags):**
- Ước lượng cỡ áo chưa hiệu chỉnh bằng số giờ thật của founder.
- Tauri xuất MSIX cho Microsoft Store chưa kiểm.
- Agent xuống bản 1.2: 54 FR đã viết sẽ chờ lâu.

## Nguồn
- `docs/product/PRD.md`, `docs/product/features/*.md`; `04-product/mvp-definition.md`; `01-discovery/research-gate.md`, `raw/channels.md`; `soucre/research-ma-tran-tinh-nang-doi-thu.md` (nhánh `research/ma-tran-tinh-nang-doi-thu`).
