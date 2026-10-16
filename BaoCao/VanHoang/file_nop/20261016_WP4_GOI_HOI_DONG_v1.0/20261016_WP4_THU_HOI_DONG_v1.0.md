# Thư gửi hội đồng WP4 — xin chọn tối đa 15 trong 23 nhóm mã (gói v1.0)

- **Ngày soạn:** 2026-10-16 · **Duyệt gửi:** Bá Thành, 2026-10-16 (thay thư hội đồng cũ ở
  `20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md` mục 3, hạn 10/10 đã qua, chưa gửi).
- **Theo:** biên bản quyết định v1.5 QĐ9; sổ mã ứng viên v0.4 (26/09/2026).
- 🔴 Mọi ca trong dự án là **tổng hợp**. Thư này xin chọn nhóm mã cho một thiết kế nghiên cứu; không phải gán
  mã lâm sàng, không phải chẩn đoán tự động, không có bằng chứng lâm sàng.

## Cách gửi (cho người gửi, không dán vào email)

1. **Người gửi:** Bá Thành.
2. **Đính kèm đúng một tệp:** `20261016_WP4_PHIEU_HOI_DONG_v1.0.xlsx` (cùng thư mục với tệp này). Không đính kèm
   tệp nào khác.
3. **Điền lúc gửi:** `[tên]` và `[số điện thoại]` ở cuối thân thư. Điền trong email, **không lưu vào repo**.
4. **Hạn:** 1 ngày sau khi gửi. Thư ghi sẵn **17/10/2026**, giả định gửi ngày 16/10. Gửi muộn hơn thì đổi
   ngày này ở 3 chỗ: tiêu đề, đoạn «Xin hội đồng làm» và câu cuối. (17/10/2026 là thứ Bảy.)
5. **Khi hội đồng gửi tệp về**, chạy hai lệnh từ gốc repo (Git Bash). Đổi `20261017` thành ngày nhận.

   Lệnh 1 — giữ nguyên bản gốc của hội đồng, không sửa tay:

   ```bash
   cp "<đường dẫn tệp hội đồng gửi lại>" BaoCao/VanHoang/du_lieu/20261017_WP4_PHIEU_HOI_DONG_TRA_LOI_v1.0.xlsx
   ```

   Lệnh 2 — đọc ra CSV `quyet_dinh_hoi_dong.csv` (cột `code,decision,merge_into,note`; `decision` là
   `keep` / `drop` / `merge`) vào thư mục mới:

   ```bash
   PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261016_WP4_phieu_hoi_dong_v1.0.py doc --ra BaoCao/VanHoang/du_lieu/20261017_WP4_QUYET_DINH_HOI_DONG_v1.0 BaoCao/VanHoang/du_lieu/20261017_WP4_PHIEU_HOI_DONG_TRA_LOI_v1.0.xlsx
   ```

   Lệnh 2 từ chối, nói rõ mã nào sai, khi: còn mã chưa quyết định; chọn «Gộp» mà không ghi mã nhận (hoặc mã
   nhận không phải mã «Giữ»); giữ quá 15 mã; hội đồng chèn, xoá hay đổi mã trong bảng. Gặp vậy thì hỏi lại hội
   đồng, đừng sửa tệp gốc. Giữ dưới 12 mã chỉ cảnh báo. Lệnh không đụng tới sổ mã v0.4: ghi quyết định vào
   `committee_decision` là bước sau.

## Tiêu đề

```text
WP4 — xin hội đồng chọn tối đa 15 trong 23 nhóm mã, hạn 17/10/2026
```

## Thân thư

```text
Kính gửi hội đồng,

Nhóm DART-ICD-10 cần đúng một quyết định của hội đồng: chọn tối đa 15 nhóm mã ICD trong 23 mã ứng viên
(hướng dẫn xin 12–15 mã). Sổ mã chưa khoá được khi chưa có quyết định này.

Xin hội đồng làm
Mở tệp Excel đính kèm, trang «Sổ mã». Với mỗi mã trong 23 mã, chọn một trong ba:
- Giữ: mã là một nhãn riêng của sổ mã.
- Bỏ: mã không vào sổ mã.
- Gộp vào <mã khác>: mã không thành nhãn riêng, gộp vào một mã đang «Giữ». Ghi mã nhận ở cột «Gộp vào mã».
Ô «Số mã giữ» ở đầu trang chuyển đỏ nếu quá 15. Lý do (nhất là khi khác gợi ý) xin ghi ở cột «Ghi chú».
Xong xin lưu và gửi lại nguyên tệp Excel này trước 17/10/2026.

Vì sao tối đa 15
Thiết kế có trần 40 nhãn. Chọn quá 15 nhóm mã ở bước này sẽ đẩy tổng số nhãn lên 30–40 và làm mất phần dự phòng.

Gợi ý có sẵn (hội đồng không bắt buộc theo)
- Cột «Gợi ý ban đầu»: đánh dấu 15 mã «có», kèm lý do từng mã.
- Các cột «Nháp AI»: đề xuất 17 mã, thêm N83 (xoắn/vỡ nang buồng trứng) và O00 (chửa ngoài tử cung) vì là
  chẩn đoán phân biệt nguy hiểm của đau hố chậu ở nữ. 17 mã vượt trần 15. Với O00 còn một cách khác: không đưa
  vào sổ mã, thay bằng cờ bắt buộc «cần loại trừ chửa ngoài tử cung». Chọn cách này thì ghi «Bỏ» ở O00 và nêu rõ
  trong «Ghi chú». Kể cả vậy vẫn là 16 mã, nên hội đồng cần bỏ hoặc gộp thêm ít nhất một mã.

Bảy cột «Nháp AI» do trợ lý AI đóng vai bác sĩ soạn ngày 26/09/2026: đó là bản nháp, không phải ý kiến của bác
sĩ thật, và nội dung lâm sàng của 23 mã vẫn chờ một bác sĩ thật duyệt.

Buổi thử hướng dẫn gán nhãn (14–15/10/2026) cho thấy gì về sổ mã
Ba bác sĩ gán nhãn 20 ca tự dựng bằng chính sổ 23 mã này. Mọi ca là tổng hợp; số nhỏ, chỉ để mô tả, không
phải kết quả lâm sàng.
- Ngoài sổ: ở một ca, cả ba bác sĩ cùng ghi đau thắt lưng cơ học (M54.5), mã không nằm trong 23 mã. Nhóm chưa
  đề xuất thêm mã; hội đồng chỉ cần biết sổ này hẹp.
- Mã chỉ gặp ở một giới (N41; N70, N83, N94, O00): ở vòng 1, mỗi bác sĩ ghi «Loại trừ» 12 mục chỉ vì giới tính,
  dù hướng dẫn bảo để trống. Phiếu đã sửa. Giữ các mã này thì luật đó phải đi kèm.
- Mã gộp nhiều vị trí: ở một ca nữ đã cắt tử cung và hai buồng trứng, cả ba bác sĩ ghi N83 và O00 «Loại trừ».
  Nhưng N83 còn gồm vòi trứng và dây chằng rộng, nên chưa chắc loại được. Mã gộp nhiều vị trí khó «loại trừ
  chắc chắn».
- Mức đồng thuận: ba bác sĩ chọn cùng mã chính ở 20/20 ca, nhưng từng cặp chỉ trùng toàn bộ nhận định ở
  12–14/20 ca. Gán lại 7 ca khó sau buổi trao đổi, chỗ khác nhau không giảm.

Xin hội đồng trả lời trước 17/10/2026 để giai đoạn chính không phải lùi lịch. Cần hỏi thêm xin gọi số bên dưới.

Trân trọng,
[tên]
Trưởng nhóm nghiên cứu DART-ICD-10 · [số điện thoại]

Tệp đính kèm: 20261016_WP4_PHIEU_HOI_DONG_v1.0.xlsx
```
