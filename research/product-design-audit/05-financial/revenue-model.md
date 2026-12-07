# Mô hình doanh thu

**Phase:** 7 · Financial
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Thấp

**Giai đoạn mô hình tài chính:** A — Dựa trên giả định | Mọi dự phóng là giả thuyết cần kiểm chứng, không phải dự báo.

---

Mọi con số trong file là **[Assumption — unvalidated]** trừ khi ghi khác. 0 cuộc phỏng vấn đã ghi nhận; phỏng vấn đã hoãn (`01-discovery/research-gate.md`).

## Chiến lược giá và lý do

| Gói | Việt Nam | Quốc tế (sau 06/2027) | Lý do |
|---|---|---|---|
| Miễn phí | Vòng lõi lập kế hoạch | Như VN | Phải đủ thay TickTick free (`02-strategy/business-model.md`) |
| Pro năm | 399.000đ | 39 USD | Rẻ hơn TickTick VN (639.000đ) ~38%; gần giá trung vị gói năm Productivity 34,80 USD [Data, T1] |
| Trọn đời | 999.000đ (đặt sớm 799.000đ) | 79 USD | ~2,5 lần giá năm; Musli 49 USD, Clearing 29,99 USD là trần cạnh tranh [Data] |
| Pro tháng | 49.000đ, chỉ qua Microsoft Store | 5 USD | Mỏ neo giá; VietQR không tự gia hạn |

**Hệ quả tỉ giá:** 399.000đ ≈ 15 USD/năm (tỉ giá giả định 26.000đ/USD). Mỗi người trả tiền ở VN mang lại khoảng **một phần năm** so với benchmark ARPU 6 USD/tháng mà A1 dùng để ra SOM "~3–4 nghìn USD ARR". **SOM đó là quá cao với giá VN**; mô hình dưới đây thay thế nó.

## Giả định đầu vào (kịch bản cơ sở)

| Biến | Giá trị | Căn cứ | Cần thí nghiệm trước khi tin |
|---|---|---|---|
| Ra mắt tiếng Việt | 06/2027 | Founder 10–20 giờ/tuần; vòng lõi 4–6 tháng (`04-product/feature-prioritization.md`) | — |
| Tiếng Anh, quốc tế | Từ năm 2 (sau 06/2027), không nhắm cửa sổ To Do | Founder chọn 06/2026 | — |
| Đặt trước gói trọn đời ở M0 | 10 đơn × 799.000đ | Chưa có dữ liệu | **Có** (thí nghiệm #2) |
| Người dùng hoạt động cuối năm 1, 2, 3 | 1.500 / 4.000 / 8.000 | A1 mức cơ sở; tăng nhờ SEO tích luỹ và tiếng Anh | **Có** |
| Chuyển đổi Miễn phí → trả tiền | 3% | Benchmark B2C 2–5% [Data, T1/T2]; freemium mobile chỉ 2,1% | **Có** |
| Cơ cấu người trả tiền VN | 60% năm, 30% trọn đời, 10% tháng | Kinopio ~10% chọn trọn đời [T3]; VN ngại thuê bao nên trọn đời cao hơn [Assumption] | **Có** |
| Tiền thu năm đầu mỗi người trả tiền VN | ~515.000đ (sau ~3% phí) | 0,6×399k + 0,3×899k (trung bình có đặt sớm) + 0,1×(49k × 5 tháng × 85%) | — |
| Tiền thu năm đầu mỗi người trả tiền quốc tế | ~1.300.000đ (~50 USD) | 0,6×39 + 0,4×79 USD, trừ phí Polar/Store | — |
| Tỉ trọng người trả tiền quốc tế | 0% / 30% / 50% | Có tiếng Anh từ năm 2 | **Có** |
| Gia hạn gói năm | 35% | Productivity mobile 23% [Data, T1]; desktop giả định tốt hơn | **Có** |

## Dự phóng năm 1 theo tháng (kịch bản cơ sở, 06/2027 – 05/2028)

| Tháng | Người dùng mới | Người dùng hoạt động (cộng dồn, ước) | Người trả tiền mới | Doanh thu (triệu đồng) |
|---|---|---|---|---|
| M0 (12/2026–01/2027, trước ra mắt) | — | — | 10 đặt trước | 8,0 |
| 1 | 60 | 60 | 2 | 0,9 |
| 2 | 80 | 130 | 2 | 1,2 |
| 3 | 100 | 210 | 3 | 1,5 |
| 4 | 110 | 300 | 3 | 1,7 |
| 5 | 120 | 390 | 4 | 1,9 |
| 6 | 130 | 480 | 4 | 2,0 |
| 7 | 140 | 580 | 4 | 2,2 |
| 8 | 150 | 680 | 5 | 2,3 |
| 9 | 160 | 790 | 5 | 2,5 |
| 10 | 170 | 900 | 5 | 2,6 |
| 11 | 180 | 1.020 | 5 | 2,8 |
| 12 | 200 | 1.150–1.500 | 6 | 3,1 |
| **Cộng năm 1** | **~1.600** | **~1.500** | **~45–48 + 10 đặt trước ≈ 55–58** | **~24 triệu bán + 8 triệu đặt trước ≈ 31–33 triệu đồng (~1.200 USD)** |

Doanh thu tháng = người dùng mới × 3% × 515.000đ [Estimate]. Người dùng hoạt động cộng dồn đã trừ người bỏ (giữ chân tuần 4 giả định 25%, sau đó ổn định).

## Năm 1–3 theo kịch bản

| Kịch bản | Năm 1 | Năm 2 | Năm 3 |
|---|---|---|---|
| Thận trọng (500 / 1.500 / 3.000 hoạt động; chuyển đổi 2%; gia hạn 25%) | **6,7 triệu** (~260 USD) | 17,4 triệu (~670 USD) | 35,5 triệu (~1.370 USD) |
| **Cơ sở** (1.500 / 4.000 / 8.000; 3%; 35%) | **31,2 triệu** (~1.200 USD) | **77,1 triệu** (~3.000 USD) | **173 triệu** (~6.700 USD) |
| Lạc quan (5.000 / 12.000 / 25.000; 5%; 45%; có tiếng Anh từ năm 1) | **212 triệu** (~8.100 USD) | 459 triệu (~17.700 USD) | 1,0 tỷ (~38.600 USD) |

[Estimate; cách tính: người dùng mới × chuyển đổi × tiền thu mỗi người trả tiền theo tỉ trọng VN/quốc tế + gia hạn gói năm + đặt trước ở năm 1.]

**So với benchmark (`references/industry-benchmarks.md`, SaaS B2C/Prosumer):**
- ARPU ~1,3–4 USD/tháng: **dưới ngưỡng cờ đỏ 5 USD** "mà không có tăng trưởng lan truyền". Giá VN đặt Snow Rise vào vùng này. **[Red Flag]**
- Chuyển đổi 3%: trong khoảng lành mạnh 2–5%.
- Churn tháng (ngầm định từ gia hạn năm 35%) ~8%: gần ngưỡng cờ đỏ 10%. **[Yellow Flag]**

## Phân tích độ nhạy (±30%, năm 1 và năm 3, kịch bản cơ sở)

| Giả định | −30% | Cơ sở | +30% |
|---|---|---|---|
| Người dùng hoạt động | Năm 1: 24 triệu · Năm 3: 121 triệu | 31 · 173 | 38 · 225 |
| Chuyển đổi (2,1% / 3% / 3,9%) | 24 · 121 | 31 · 173 | 38 · 225 |
| Giá (toàn bộ bảng giá) | 24 · 121 | 31 · 173 | 38 · 225 |
| Tỉ trọng quốc tế năm 3 (35% / 50% / 65%) | 31 · 148 | 31 · 173 | 31 · 198 |
| Đặt trước (7 / 10 / 13 đơn) | 29 · 173 | 31 · 173 | 34 · 173 |

[Estimate, triệu đồng.] Người dùng, chuyển đổi và giá tác động gần như tuyến tính và **nhân với nhau**: cả ba cùng thấp 30% thì năm 3 chỉ còn ~60 triệu đồng. Tỉ trọng quốc tế là đòn bẩy lớn nhất về lâu dài: một người trả tiền quốc tế mang lại ~2,5 lần người trả tiền VN.

## Giả định cần thí nghiệm trước khi mô hình đáng tin (Stage A)

1. **Người Việt có trả tiền không và ở mức giá nào** → đặt trước gói trọn đời ở M0.
2. **Chuyển đổi 3%** → đo ở beta; app desktop chưa có benchmark.
3. **Số người dùng hoạt động** → phụ thuộc kênh tự nhiên, chưa có CAC thật.
4. **Cơ cấu năm / trọn đời / tháng** → đo ở đặt trước và tháng đầu bán.
5. **Gia hạn gói năm** → chỉ biết sau 12 tháng.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- ARPU với giá VN dưới ngưỡng cờ đỏ 5 USD/tháng của benchmark B2C; doanh thu năm 1 kịch bản cơ sở chỉ ~31 triệu đồng (~1.200 USD).
- SOM "~3–4 nghìn USD ARR" ở `01-discovery/market-analysis.md` dùng ARPU quốc tế, quá cao cho mô hình VN trước.

**Cờ vàng (Yellow Flags):**
- Churn ngầm định ~8%/tháng, gần ngưỡng cờ đỏ.
- Mọi biến đầu vào chưa được kiểm; mô hình nhạy theo tích của ba biến.

## Nguồn
- `01-discovery/market-analysis.md` (benchmark), `target-audience.md` (giá VN), `raw/demand-signals.md`, `raw/geographic.md`; `02-strategy/business-model.md`; `04-product/feature-prioritization.md`; `references/industry-benchmarks.md` của skill.
