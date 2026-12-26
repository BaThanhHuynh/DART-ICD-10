# LUẬT WP3: MÔ PHỎNG VÀ BASELINE

> Cập nhật: 26/12/2026. HD05 = hướng dẫn của thầy 05/11/2026; HD31 = 31/07/2026. Số trong ngoặc là mục của HD05 (mục 5), HD31 (mục 5).
> Đọc cùng `rules/LUAT_CHUNG.md` và `rules/DUNG_AI.md`.

- HNCS là **biến thể có điều kiện**, chưa phải phương pháp chính. Không viết «HNCS Pareto-dominates CRSVP-3».
- So sánh phải đủ bảy chỉ số, hai đối chứng (flat, CRSVP-3), có MCSE và mọi kết quả âm.
- γ chọn trên validation riêng, khoá trước khi chạy xác nhận. Không ghi đè kết quả cũ; lưu kết quả từng lượt chạy.
- Không mở thêm lượt chạy rồi gọi là tiền đăng ký. Ghi rõ phần lưới chưa chạy (`docs/KNOWN_LIMITATIONS.md`).
- Mọi họ tập đi qua `build_family_sequence` trong `dart_icd_v2/families.py`; đi đường khác là mất tính ghép cặp.
