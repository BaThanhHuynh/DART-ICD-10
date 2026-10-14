# Báo cáo vòng 2 buổi thử hướng dẫn gán nhãn — D01 gán lại 17 ca

- **Ngày:** 2026-10-14 · **Người làm:** Bá Thành, làm luôn phần của Văn Hoàng (DEV-027)
- **Dữ liệu:** `BaoCao/VanHoang/du_lieu/20261014_WP5_VONG2_v1.0/`: phiếu gốc ở `phieu_goc/` (bất
  biến), CSV đọc bằng `doc` của `20261014_WP5_phieu_bac_si_v1.5.py`, kết quả kiểm ở
  `KIEM_TRA_workbook_check.txt`, số đo ở `ON_DINH_mo_ta.txt`. Vòng 1 ở `20261014_WP5_VONG1_v1.0/`,
  giữ nguyên.
- 🔴 **Gán lại cùng ngày với vòng 1, nên vi phạm luật cách ≥ 14 ngày (DEV-011).** Bá Thành chấp nhận
  dùng dữ liệu này vì không còn thời gian (DEV-029). Mọi số ổn định dưới đây **chỉ để mô tả**: chúng
  đo trí nhớ về vòng 1, không đo độ ổn định. Không đọc theo ngưỡng nào, không dùng để tuyên bố
  hướng dẫn ổn định.
- Mọi ca là **tổng hợp**. Đây là buổi thử hướng dẫn, không phải đánh giá bác sĩ.

## 1. Kết quả

| Kiểm | Kết quả |
|---|---|
| `doc` v1.5 | 17 phiếu, 53 dòng điểm, đều vòng 2; không trang nào thiếu ô KIỂM TRA |
| Danh sách gán lại (M13) | Khớp: đúng D01, đúng 17 ca của `danh_sach_gan_lai.json` |
| `workbook_check` v1.2, gộp vòng 1 + vòng 2 | **KHÔNG ĐẠT, 17 vi phạm**, cả 17 là «gán lại sau 0 ngày < 14» (DEV-011) |
| Mã chính trùng vòng 1 | 17/17 |
| Nhận định trùng vòng 1 (M10, tính trên các mã một trong hai vòng có ghi) | 52/53. Chỉ khác TR08 N94: vòng 1 trống, vòng 2 «Loại trừ» |
| Tập «Ủng hộ» (Jaccard trung bình) | 1,0 trên 17 ca |
| Chia điểm (JS, M06) | 0 ở cả 17 ca, tức điểm giống hệt vòng 1 |
| Spearman gộp (M07) | 1,0 |
| Thời gian tự ghi | 108 phút (vòng 1, cùng 17 ca: 123 phút) |

Kết quả kiểm không được sửa cho đạt: dữ liệu giữ nguyên, công cụ kiểm giữ nguyên.

## 2. Điều cần biết khi đọc các số trên

- **Gán lại sau 0 ngày.** Luật 14 ngày có để bác sĩ không nhớ câu trả lời lần trước. Cùng ngày thì
  trùng gần 100 % là điều đã đoán trước. Con số này không cho biết hướng dẫn có ổn định hay không.
- **Thời gian tự ghi không khớp thời gian của tệp.** Tệp trả về có ngày tạo 11:59 và lần lưu cuối
  12:06 ngày 14/10, tức khoảng 7 phút. Phiếu ghi 108 phút. Ở 15/17 ca, thời gian ghi ít hơn vòng 1
  đúng 60 giây; 2 ca bằng vòng 1.
- **Ghi chú viết lại.** Cả 17 ca có ghi chú khác chữ vòng 1 nhưng cùng ý.
- **Thay đổi duy nhất: TR08 N94 «Loại trừ».** Đây là mã D03 đã ghi ở vòng 1 (báo cáo vòng 1 mục 2.1:
  luật mã gộp chưa rõ). Đưa vào buổi trao đổi cùng TR08.

## 3. Dùng được gì, không dùng được gì

- **Dùng được:** quy trình vòng 2 chạy thông, từ dựng phiếu, gửi, đọc, đến kiểm danh sách M13. Công
  cụ `tao --gan-lai` và `doc` v1.5 chạy đúng trên phiếu thật.
- **Không dùng được:** bất kỳ kết luận nào về độ ổn định của hướng dẫn hay của bác sĩ. Báo cáo nào
  nhắc tới vòng 2 phải kèm DEV-029 và câu «gán lại cùng ngày, số chỉ để mô tả».
- **Pilot 100 ca:** luật 14 ngày (DEV-011) vẫn giữ nguyên. DEV-029 chỉ áp cho buổi thử này.

## 4. Còn treo

- Buổi trao đổi (báo cáo vòng 1 mục 3), thêm TR08 N94 của vòng 2. Ghi `debrief.csv` vào thư mục mới.
- Đề xuất sửa ở báo cáo vòng 1 mục 4: nay làm được, vì vòng 2 đã xong.
- Nếu sau này có thời gian: một lần gán lại đúng luật (≥ 14 ngày sau 14/10, tức từ 28/10) sẽ cho số
  ổn định thật. Lần đó cần dòng sai lệch riêng, vì bác sĩ đã thấy các ca này hai lần.
