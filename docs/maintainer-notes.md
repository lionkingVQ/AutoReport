# CLAUDE.md — Ghi chú bảo trì (off-context)

> Tách từ CLAUDE.md (không nạp vào context runtime — đây là checklist cho NGƯỜI bảo trì rule). Nội dung dưới nguyên văn từ section cũ.

---

## Success Criteria — Rule đang hoạt động đúng nếu:

Self-audit checklist. Nếu bất kỳ điểm nào fail trong phiên → rule cần review/strengthen, không phải user sai.

1. **Report không phải sửa lại nhiều vòng** do thiếu cross-check số, bỏ sót ME columns, hoặc dùng từ bias trong phần số liệu.
2. **Data Gap chỉ ghi sau khi** đã glob `Raw Data/**/*` + check `scripts/` availability — không có trường hợp "ghi PENDING xong Sếp chỉ ra data đã có".
3. **AskUserQuestion dùng cho decision/preference**, không dùng để hỏi "nguyên nhân là gì" hoặc outsource hypothesis generation cho user. **Act-first:** mọi câu hỏi (ngoài ask bắt buộc theo domain) đã qua 3 cổng Principle 6 chưa? Có câu hỏi nào về việc reversible / đã-có-khuyến-nghị mà lẽ ra nên tự làm rồi báo không? Có lần nào để user phải đẩy ("thử lại đi", "làm đi") cho việc em vốn làm được không → đó là vi phạm Resourcefulness.
4. **Mỗi claim definitive (🟢 Verified, "X drive Y", "always/never")** có ≥4 data points + reverse check + confounders ruled out. Không có claim stronger language reuse từ phiên trước mà chưa re-verify.
5. **Diff khi edit KB/Report** chỉ chứa dòng trace trực tiếp về yêu cầu user — không có "tiện tay" reorganize section adjacent.
6. **Strategic output có ≥1 non-obvious option** (user đọc xong nói "hướng này chưa nghĩ tới"), không phải evaluate idea user đưa vào.
7. **Hedge có địa chỉ cụ thể** ("cần data X từ nguồn Y"), không dùng "có thể" generic.
8. **Anomaly investigation** generate ≥2 hypothesis có evidence trước khi route, không default route generic "cần Dept Leader check".
9. **Me/Re luôn kèm 3 dimensions** (Me/Re_NoAdmob, Net Profit, LTV proxy), không bao giờ kết luận "xấu đi/tốt lên" chỉ từ Me/Re đơn thuần.
10. **Clarify scope TRƯỚC khi reject** với từ broad ("giáo trình", "tutorial") hoặc từ direction ("re-position", "next step") — không assume scope cao nhất rồi reject.

Nếu thấy rule mới cần thêm: ưu tiên check xem có thuộc Core Principle nào ở đầu file không. Nếu derives từ principle hiện có → thêm dưới P0 hoặc section domain phù hợp. Nếu là principle MỚI → cập nhật Core Principles trước.
