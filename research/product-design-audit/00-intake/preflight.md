# Kiểm tra sơ bộ (Pre-Flight Check)

**Phase:** 0.5 · Kiểm tra sơ bộ
**Dự án:** snow-rise (audit)
**Ngày:** 06/12/2026
**Độ tin cậy:** Trung bình (3 lượt tìm nhanh, chưa đối chiếu chéo)

---

## Kết quả

⚠️ **Thị trường đã có nhiều người chơi.** Sunsama ($17/tháng trả theo năm, $22 trả theo tháng), Akiflow, Morgen, Motion, Amie, TickTick đều có app Windows. Super Productivity là app local-first, mã nguồn mở, miễn phí, chạy trên Windows [Data, super-productivity.com, morgen.so, 2026]. Câu "chưa app calm nào vừa native Windows vừa local-first" (`context/CONTEXT.md` mục 2) có thể vẫn đúng theo nghĩa hẹp, nhưng Snow Rise không đứng một mình trong ô local-first.

⚠️ **Có tiền lệ đóng cửa.** Rise Calendar dừng sau hơn 4 năm (01/2025). Rewind AI dừng năm 2025 sau 5 năm và hơn $30M vốn [Data, alternativeto.net, ideaproof.io]. Failory tổng hợp 17 startup năng suất thất bại; lý do lặp lại là không có chiến lược kiếm tiền, thiếu nhu cầu và thiếu tập trung [Data, failory.com].

🚩 **Rủi ro nền tảng ở khác biệt #1 (agent trên Claude Code của người dùng).** Tháng 02/2026, Anthropic nói rõ điều khoản cấm bên thứ ba dùng gói Free/Pro/Max thay người dùng [Data, theregister.com, 20/02/2026]. Tháng 05/2026, `claude -p`, Agent SDK và tool bên thứ ba được dùng lại nhưng trừ vào một quỹ credit riêng, không cộng dồn [Data, theregister.com, 14/05/2026; venturebeat.com]. [ADR-0002](../../../docs/adr/0002-nhip-chay-bang-agent-claude-code-cua-nguoi-dung.md) ghi Anthropic đã xác nhận cách gọi của app là được phép (04/12/2026, issue #26). Vấn đề còn lại không phải chuyện được phép hay không, mà là quota và chi phí agent của người dùng do Anthropic quyết, có thể đổi bất cứ lúc nào. Đào sâu ở Wave 1, agent A3.

✅ Chưa thấy rào cản pháp lý chặn đứng nào cho app lập kế hoạch lưu dữ liệu trên máy.

→ Đây là bối cảnh, chưa phải phán quyết.

---

## Cờ cảnh báo (Flags)

**Cờ đỏ (Red Flags):**
- Khác biệt quan trọng nhất phụ thuộc vào chính sách của một nền tảng bên ngoài (Anthropic).

**Cờ vàng (Yellow Flags):**
- Thị trường đông, có lựa chọn miễn phí local-first (Super Productivity).
- Tiền lệ đóng cửa trong cùng nhóm sản phẩm vì không kiếm được tiền.

## Nguồn
- [super-productivity.com: best Sunsama alternatives 2026](https://super-productivity.com/blog/best-sunsama-alternatives-2026/) (Tier 3, bên liên quan)
- [morgen.so: 10 Sunsama alternatives](https://www.morgen.so/blog-posts/10-sunsama-alternatives-in-2025) (Tier 3, bên liên quan)
- [alternativeto.net: Rise Calendar is shutting down](https://alternativeto.net/news/2025/1/rise-calendar-is-shutting-down-users-are-urged-to-export-their-data-by-march-31-2025) (Tier 2)
- [failory.com: 17 failed productivity startups](https://www.failory.com/startups/productivity-failures) (Tier 3)
- [ideaproof.io: Rewind AI](https://ideaproof.io/failure/rewind-ai) (Tier 3)
- [The Register: Anthropic clarifies ban on third-party Claude access](https://www.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access) (Tier 2)
- [The Register: Anthropic tosses agents into the API billing pool](https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748) (Tier 2)
- [VentureBeat: Anthropic reinstates third-party agent usage with a catch](https://venturebeat.com/ai/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch/) (Tier 2)
- [Claude Code docs: legal and compliance](https://code.claude.com/docs/en/legal-and-compliance) (Tier 1, chính chủ)
