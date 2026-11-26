# Tổng hợp công việc ngày 26/11/2026

## Các tệp cần nộp (theo thứ tự **du_lieu → file_nop**)

| Thư mục | Tên tệp | Mô tả | Đường dẫn |
|---|---|---|---|
| **du_lieu** | `20261126_WP4_CODEBOOK_REVIEW_v1.0.csv` | Bảng review mã ICD‑10 (15 mã, reviewer, ngày ký) | `BaoCao/VanHoang/du_lieu/20261126_WP4_CODEBOOK_REVIEW_v1.0.csv` |
| **du_lieu** | `20261126_WP5_DISAGREEMENT_REGISTER_v1.0.csv` | Register các bất đồng WP5 (ví dụ BD001, BD002) | `BaoCao/VanHoang/du_lieu/20261126_WP5_DISAGREEMENT_REGISTER_v1.0.csv` |
| **file_nop** | `20261126_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.0.md` | Báo cáo WP5: review codebook, register bất đồng, protocol v1.8, kế hoạch thử 10‑20 ca mới | `BaoCao/VanHoang/file_nop/20261126_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.0.md` |
| **file_nop** | `20261126_WP6_ETHICS_AND_CASE_PROVENANCE_v1.0.md` | Báo cáo WP6: hồ sơ đạo đức, nguồn ca, trạng thái cổng WP6 (đóng) | `BaoCao/VanHoang/file_nop/20261126_WP6_ETHICS_AND_CASE_PROVENANCE_v1.0.md` |

## Ghi chú
- Các tệp **du_lieu** là dữ liệu chỉ đọc; không được sửa trực tiếp. Nếu cần sửa, tạo phiên bản mới với dòng `DEV‑XXX …` và cập nhật `governance/DEVIATION_LOG.csv`.
- Các tệp **file_nop** là bản xuất (output) để nộp. Các nội dung "Ngày ký" phải là ngày thực (ví dụ `2026‑11‑25`) hoặc ghi rõ `Không ký – lý do …`.
- Đảm bảo mọi tên tệp tuân thủ quy tắc `YYYYMMDD_WP<_Tên>_vX.Y.<ext>` và phiên bản trong nội dung trùng với tên.
- Khi tất cả các tệp trên đã có, thực hiện `git add`, `git commit -m "Final D07 & D08 – ngày 26/11/2026"` và `git push`.
- Sau khi push, thông báo cho **Bá Thành** (qua Zalo) rằng **D07 & D08 đã sẵn sàng để kiểm duyệt**.

---
*File này được tạo để tổng hợp mọi tài liệu cần thiết cho công việc ngày 26/11/2026, dễ dàng chia sẻ và kiểm tra.*
