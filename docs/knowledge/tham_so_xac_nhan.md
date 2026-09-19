# THAM SỐ LƯỢT XÁC NHẬN (§5.1 của `AGENTS.md`)

> Tách từ `AGENTS.md` ngày 19/09/2026 để `AGENTS.md` về dưới trần ~200 dòng (`CLAUDE.md` §12).
> Nội dung giữ nguyên byte, không sửa chữ nào. Đọc on-demand khi chạm việc.

> Đọc tệp này trước khi chạy lại bất kỳ khối nào của §3, và trước khi trích số vào bài.

---

### 5.1. Tham số của lượt xác nhận

`seed_offset` validation = **900000** · luồng seed xác nhận = **0..199** (rời nhau) ·
α = **0,10** · δ = **0,20** · **200** lần lặp mỗi ô · **12 ô** = 2 dạng cây (unbalanced 30,
unbalanced 40) × 6 kịch bản (`id_moderate` · `high_ambiguity` · `long_tail` · `q_mismatch` ·
`ood_cross_chapter` · `overconfident_shift`).

Lưới γ: `0 · 0,25 · 0,5 · 0,75 · 1 · 1,5 · 2 · 3 · 4 · 6`.
Hàm chọn: `U(C) = E|C| + λ_T·E[R_T(C)] + λ_E·E|C \ A_sup|`, `λ_T = λ_E = 1,0`, nhỏ hơn là
tốt hơn, hoà thì chọn γ nhỏ hơn. **`λ_T = λ_E = 1,0` là GIẢ ĐỊNH** — báo cáo gốc cho dạng
hàm nhưng không cho hệ số (DEV-002).
