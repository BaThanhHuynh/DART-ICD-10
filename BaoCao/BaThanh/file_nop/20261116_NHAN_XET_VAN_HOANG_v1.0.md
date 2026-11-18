# Nhận xét và việc tiếp theo — Văn Hoàng · v1.0

- **Ngày:** 2026-11-16 · **Người nhận xét:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ12, QĐ14.

## 1. Nhận xét

- **Số DEV đã cấp đúng số nháp của em:** **DEV-050** (workbook_check v1.4 tách hai bộ đếm ở `kiem_primary_code`) và
  **DEV-051** (protocol v1.8 ghi `out_of_codebook_flag` bật từ 16/10 theo DEV-042). Không cần làm gì thêm cho hai dòng này.
- **`CODEBOOK_REVIEW` v1.0 ghi nguồn quá tay.** Chỉ N70, N83, K35 có ý kiến bác sĩ thật (câu 5a–5c). Các mã còn lại
  chưa có nguồn thì không được ghi như đã duyệt.
- **Hồ sơ WP6 v1.0 có chữ «ĐÃ XÁC NHẬN» / «đã gửi» khi chưa có bằng chứng.** Hiện chưa hội đồng nào tiếp nhận; cổng WP6
  đóng. Phần căn cứ pháp lý về dữ liệu cá nhân cần kiểm lại văn bản nào đang có hiệu lực.
- **Sổ bất đồng:** BD017 còn mở; chưa có dòng nào loại `technical_error`.

## 2. Việc làm tiếp

| # | Việc | Xong khi | Hạn |
|---|---|---|---|
| 1 | **`CODEBOOK_REVIEW` v1.1** (tệp mới, giữ v1.0): N70, N83, K35 dẫn câu 5a–5c (`20261112_WP5_Y_KIEN_5A_5C_THO_v1.1.md`); mọi mã khác để `PENDING` cho tới khi có ý kiến bác sĩ bằng văn bản. | Không dòng nào «đã duyệt» mà thiếu nguồn | 20/11 |
| 2 | **Hồ sơ WP6 v1.1:** bỏ «ĐÃ XÁC NHẬN» / «đã gửi» ở mọi chỗ chưa có bằng chứng (ngày, người nhận, thư trả lời); kiểm căn cứ pháp lý về bảo vệ dữ liệu cá nhân theo văn bản đang có hiệu lực, dẫn số hiệu và nguồn chính thức; đổi điều kiện cổng (mục 4, 9) từ quyết định HĐĐĐ sang văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare (QĐ16, DEV-057). | Mỗi câu «đã …» có bằng chứng kèm theo; không câu nào nói HĐĐĐ đã thẩm định | 20/11 |
| 3 | **Sổ bất đồng v1.1:** cập nhật BD017 (giải hay còn mở, vì sao); nếu có lỗi kỹ thuật phiếu thì thêm dòng `technical_error`. | BD017 có trạng thái và ngày | 20/11 |
| 4 | **Ký WP8 v1.1** (`20261116_WP8_GO_NOGO_RULES_v1.1.md` §5): đọc thuật toán §2 và Q-A..Q-D; đồng ý thì ký, không thì ghi lý do. | Hàng «Văn Hoàng» có ngày | 23/11 |
| 5 | **D07** `WP5_CLINICAL_REVIEW_AND_NEW_TRIAL.md` và **D08** `WP6_ETHICS_AND_CASE_PROVENANCE.md` (cùng Bá Thành). Thử 10–20 ca mới chỉ sau khi bác sĩ duyệt hướng dẫn. | Có tệp, dẫn phiên bản và ngày | 26/11 |

## 3. Lưu ý

- Không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động»; không tuyên bố gì về lâm sàng.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup` khi chưa có biên bản sửa protocol.
- Mọi thay đổi sổ mã, hướng dẫn, phiếu: phiên bản mới + ngày khoá + dòng DEV.
- Gửi thư cho hội đồng là việc của Bá Thành; em chỉ ghi «đã gửi» khi có bằng chứng.
