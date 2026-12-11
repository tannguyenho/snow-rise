# Khuôn file features

Mọi `features/<nhóm>.md` theo khuôn này. Mã nhóm, quy ước mã NT/FR và quy tắc giữ mã theo [SRS mục 1.2](../SRS.md#12-quy-ước-mã). Ví dụ đầy đủ: [`hom-nay.md`](hom-nay.md), [`bang-va-lich.md`](bang-va-lich.md).

## Đầu file

```markdown
# Nhóm <Tên nhóm>

Cập nhật: dd/mm/yyyy · Trạng thái: bản nháp, chờ duyệt điểm suy ra (#<ticket>)

<Một câu: file gồm gì. Nguồn: comment kết quả #<grilling>, các ADR (link)>. Mâu thuẫn với SRS thì SRS thắng. Thuật ngữ theo context/GLOSSARY.md.

Cả nhóm là **Bắt buộc** | <phần nào Nên có>.

Câu chữ trên giao diện trong file này là nhãn làm việc, soát theo [`UX-WRITING.md`](../../../design/.rules/UX-WRITING.md); câu chữ cuối viết vào file ngôn ngữ lúc code.

---
```

## Các mục

| Mục | Ghi gì |
|---|---|
| `## 1. Phạm vi` | Bảng hai cột `Thuộc nhóm này` / `Thuộc nhóm khác`; cột sau trỏ tới file và mã FR của nhóm kia |
| `## 2. Bố cục` | Sơ đồ ASCII của màn và các vùng, kèm nhãn làm việc |
| `## 3. Flow` | Mỗi chủ đề một mục `### 3.n`: các bước đánh số, quy tắc, trường hợp biên. Ghi nguồn (#issue, ADR) cạnh quy tắc không hiển nhiên |
| `## 4. Checklist nghiệm thu` | `- [ ] **NT-<NHÓM>-xx** <điều người dùng làm được>`, viết theo góc người dùng, không nhắc chi tiết cài đặt |
| `## 5. Yêu cầu chức năng` | Ghi mức ưu tiên chung, rồi nhóm theo `###` chủ đề. Mỗi FR là `**FR-<NHÓM>-xx** <một hành vi kiểm được>` và ngay dòng dưới là `Truy về: NT-<NHÓM>-xx` |
| `## 6. Truy vết checklist → FR` | Bảng `NT` / `FR`; NT nào cũng có ít nhất một FR |
| `## 7. Điểm suy ra khi viết` | Danh sách đánh số những chỗ nguồn không nói tới: câu đề xuất in đậm, FR chứa nó. Ghi rõ chờ ai duyệt, ở issue nào |

`scripts/check-docs.py` kiểm phần mã và truy vết của khuôn này.
