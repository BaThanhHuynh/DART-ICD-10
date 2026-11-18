# Nhận xét và việc tiếp theo — Văn Hoàng · v1.1

- **Ngày:** 2026-11-18 · **Người nhận xét:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ12, QĐ14, QĐ16.
- **Thay v1.0 (16/11, chưa gửi).** Khác v1.0: thêm nhận xét dữ liệu gán lại D01 (lượt 2, nhận 16/11) và việc 6–8;
  việc 1 có bằng chứng cụ thể; việc 2 đổi điều kiện cổng theo QĐ16.

## 1. Nhận xét

- **Số DEV đã cấp đúng số nháp của em:** **DEV-050** (workbook_check v1.4 tách hai bộ đếm ở `kiem_primary_code`) và
  **DEV-051** (protocol v1.8 ghi `out_of_codebook_flag` bật từ 16/10 theo DEV-042). Không cần làm gì thêm cho hai dòng này.
- **`CODEBOOK_REVIEW` v1.0 ghi nguồn quá tay.** Cả 15 dòng đều có `reviewer`, `review_date` 2026-10-16 và `verdict`
  (12 `DONG_Y`, 3 `CAN_SUA`). Nhưng chính cột `review_status` của tệp ghi «chưa bác sĩ nào duyệt từng chữ (DEV-033)».
  Chỉ N70, N83, K35 có ý kiến bác sĩ thật (câu 5a–5c). 12 dòng `DONG_Y` còn lại không có nguồn.
- **Hồ sơ WP6 v1.0 có chữ «ĐÃ XÁC NHẬN» / «đã gửi» khi chưa có bằng chứng.** Từ 18/11 hướng đã đổi (QĐ16, DEV-057):
  không gửi thư Hội đồng Đạo đức (HĐĐĐ) nữa; Phòng khám Đa khoa Saigon Healthcare đồng ý **miệng** cho bác sĩ gán nhãn,
  làm đơn vị phối hợp, thay cho thẩm định HĐĐĐ. Cổng WP6 vẫn **đóng** tới khi có văn bản phòng khám có số, ngày, chữ ký.
  Phần căn cứ pháp lý về dữ liệu cá nhân cần kiểm lại văn bản nào đang có hiệu lực.
- **Sổ bất đồng:** BD017 (TR11) vẫn `unresolved`, «chua phan xu», ngày 2026-11-12; chưa có dòng nào loại `technical_error`.
- **Dữ liệu gán lại D01 lượt 2** (`BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0/`): đủ 17 ca đúng danh sách
  thư gán lại, một bác sĩ D01, `round=2`. Ba chỗ chưa đạt:
  1. `annotations.csv` thiếu hai cột `out_of_codebook_flag`, `out_of_codebook` mà protocol v1.8 bắt buộc (DEV-042,
     DEV-051). Vì vậy `KIEM_TRA_workbook_check.txt` ghi **«KHONG DAT - 1 vi pham»**.
  2. Lượt kiểm đó chạy trên thư mục tạm `C:\Users\dell\AppData\Local\Temp\gop_vong1_v2lan2` → không ai chạy lại được
     từ repo. Nó cũng báo 3 phiếu không có mã chính mà không phải `insufficient` trong bản gộp vòng 1 + lượt 2 (hợp lệ
     theo VH-6, nhưng nằm ngoài kappa M02 nên phải báo cáo); tệp chưa ghi đó là ca nào.
  3. `debrief.csv` và `adjudication.csv` chỉ có dòng tiêu đề, không ghi vì sao trống.
- **Gói trắng đã gửi bị ghi đè.** `file_nop/20261016_WP5_GOI_GAN_LAI_D01_v1.1/20261016_WP5_PHIEU_GAN_LAI_D01_v1.1.xlsx`
  nay trùng từng byte với bản D01 đã điền (`phieu_goc/`). Bản đã điền vẫn an toàn trong `phieu_goc/`; Bá Thành sẽ khôi
  phục gói trắng từ git. Lần sau: phiếu bác sĩ trả về chỉ lưu vào `du_lieu/…/phieu_goc/`, không chép đè lên gói đã gửi.

## 2. Việc làm tiếp

| # | Việc | Xong khi | Hạn |
|---|---|---|---|
| 1 | **`CODEBOOK_REVIEW` v1.1** (tệp mới, giữ v1.0): N70, N83, K35 dẫn câu 5a–5c (`20261112_WP5_Y_KIEN_5A_5C_THO_v1.1.md`); 12 mã còn lại để `verdict=PENDING`, xoá `doctor_comment` không có nguồn, cho tới khi có ý kiến bác sĩ bằng văn bản. | Không dòng nào `DONG_Y`/`CAN_SUA` mà thiếu nguồn | 20/11 |
| 2 | **Hồ sơ WP6 v1.1:** bỏ «ĐÃ XÁC NHẬN» / «đã gửi» ở mọi chỗ chưa có bằng chứng (ngày, người nhận, thư trả lời); kiểm căn cứ pháp lý về bảo vệ dữ liệu cá nhân theo văn bản đang có hiệu lực, dẫn số hiệu và nguồn chính thức; đổi điều kiện cổng (mục 4, 9) từ quyết định HĐĐĐ sang văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare (QĐ16, DEV-057). Mẫu giấy xác nhận để đối chiếu: `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` mục B. | Mỗi câu «đã …» có bằng chứng kèm theo; không câu nào nói HĐĐĐ đã thẩm định, chấp thuận hay miễn | 20/11 |
| 3 | **Sổ bất đồng v1.1:** cập nhật BD017 (giải hay còn mở, vì sao); nếu có lỗi kỹ thuật phiếu thì thêm dòng `technical_error`. | BD017 có trạng thái và ngày | 20/11 |
| 4 | **Ký WP8 v1.1** (`20261116_WP8_GO_NOGO_RULES_v1.1.md` §5): đọc thuật toán §2 và Q-A..Q-D; đồng ý thì ký, không thì ghi lý do. | Hàng «Văn Hoàng» có ngày | 23/11 |
| 5 | **D07** `WP5_CLINICAL_REVIEW_AND_NEW_TRIAL.md` và **D08** `WP6_ETHICS_AND_CASE_PROVENANCE.md` (cùng Bá Thành). Thử 10–20 ca mới chỉ sau khi bác sĩ duyệt hướng dẫn. | Có tệp, dẫn phiên bản và ngày | 26/11 |
| 6 | **Xuất lại dữ liệu gán lại lượt 2** thành thư mục mới `…_WP5_VONG2_LAN2_v1.1/` (giữ v1.0): xuất từ `phieu_goc/` theo schema protocol v1.8, có đủ `out_of_codebook_flag` và `out_of_codebook`. | Có thư mục v1.1; cột khớp protocol v1.8 | 20/11 |
| 7 | **Chạy lại `workbook_check` v1.4 trên đường dẫn trong repo** (bản gộp vòng 1 + lượt 2 v1.1), lưu kết quả vào thư mục v1.1, ghi lệnh chạy ở đầu tệp kết quả. Liệt kê 3 phiếu không có mã chính (case_id, bác sĩ, vòng). | Kết quả «DAT»; có lệnh; có danh sách 3 phiếu | 20/11 |
| 8 | Ghi một dòng trong `GHI_NHAN` (hoặc README thư mục v1.1) vì sao `debrief.csv` và `adjudication.csv` trống: lượt gán lại không cần debrief/phân xử, hay còn chờ. | Có câu giải thích | 20/11 |

## 3. Cách kiểm

```bash
head -1 BaoCao/VanHoang/du_lieu/<thư mục v1.1>/annotations.csv
```

Dòng tiêu đề phải có `out_of_codebook_flag` và `out_of_codebook`. Tệp kết quả kiểm phải ghi đường dẫn bắt đầu
`BaoCao/VanHoang/du_lieu/`, không phải `AppData\Local\Temp`.

## 4. Lưu ý

- Không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động»; không tuyên bố gì về lâm sàng.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup` khi chưa có biên bản sửa protocol.
- Mọi thay đổi sổ mã, hướng dẫn, phiếu: phiên bản mới + ngày khoá + dòng DEV. Raw annotation và gói đã gửi **bất biến**.
- Không ghi pilot «đã được HĐĐĐ thẩm định / chấp thuận / miễn» ở bất kỳ tệp nào (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12). Giấy của phòng khám là văn bản đồng ý phối hợp, không phải quyết định HĐĐĐ.
- Xin văn bản phòng khám là việc của Bá Thành; em chỉ ghi «đã có văn bản» khi tệp đã ký nằm trong repo.
