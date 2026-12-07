# Kế hoạch nháp thử 10–20 ca mới WP5 · v0.1

- **Trạng thái:** NHÁP — chưa có quyết định mở vòng thử; chưa sinh ca; chưa gửi bác sĩ.
- **Ngày lập:** 2026-12-07 · **Người lập:** Văn Hoàng (Data + Annotation QC) · **Theo:** nhận xét v1.6 (`BaoCao/BaThanh/file_nop/20261205_NHAN_XET_VAN_HOANG_v1.6.md`), D01 v1.3 nháp (`BaoCao/BaThanh/file_nop/20261130_DECISION_AND_DEVIATION_v1.3.md`), protocol v1.8 (`BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md`), mẫu `BaoCao/VanHoang/file_nop/20261016_WP5_KE_HOACH_DUNG_LAI_15_MA_v1.0.md`.
- **Phạm vi:** Tài liệu này chỉ là **kế hoạch đề xuất chờ quyết định**; chưa sinh nội dung ca, chưa dựng phiếu Excel, chưa liên hệ bác sĩ hay phòng khám. 12 mã còn `PENDING` trong `20261122_WP4_CODEBOOK_REVIEW_v1.1.csv` không thuộc phạm vi bản nháp này, chờ Bá Thành giao việc sau.

## 1. Mục đích

Vòng thử 10–20 ca mới nhằm kiểm chứng bộ công cụ sau khi đã khoá sổ 15 mã (`WP4_CODEBOOK_v1.1.csv`) trên những tình huống hoàn toàn mới mà bác sĩ chưa từng đọc qua, bổ sung ba điểm mà đợt 20 ca đào tạo trước đây chưa kiểm được trọn vẹn:
- Kiểm tra phiếu bác sĩ v1.5 (trong gói `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.5/`) cùng sổ mã bác sĩ v1.5 (15 mã) trên ca chưa từng thấy, tránh ảnh hưởng ghi nhớ từ đợt thử 23 mã cũ.
- Kiểm tra cách áp dụng thực tế của protocol v1.8 trên bốn luật hội đồng 16/10 (quy tắc ghi cờ cảnh báo thai ngoài tử cung và cờ tim mạch, quy ước viêm phần phụ/viêm vùng chậu dồn về `N70`, quy ước nhiễm khuẩn tiết niệu không rõ vị trí chọn `N10` hoặc `N30` theo sốt/đau hông, và quy tắc không thay `K21` bằng mã triệu chứng) và xử lý cờ ca ngoài sổ mã (`out_of_codebook = true`, `DEV-042`).
- Thu thập dữ liệu sạch ngay từ đầu theo đúng schema 15 mã (không còn mã ngoài sổ từ bộ 23 mã cũ như giai đoạn trước 16/10) để rà tỷ lệ hoàn thành, thời gian gán và độ rõ của hướng dẫn trước khi mở pilot 100 ca.

## 2. Số ca và mã

- **Tổng số ca đề xuất:** **15 ca** (nằm trong khoảng 10–20 ca; **đề xuất chờ duyệt**, có thể điều chỉnh trong khoảng 10–20 theo quyết định của Bá Thành và GVHD).
- **Nguyên tắc chọn mã:** Chỉ sử dụng **15 mã** trong sổ khoá `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv` (`A09`, `K21`, `K29`, `K30`, `K35`, `K58`, `K59`, `K64`, `K80`, `K85`, `N10`, `N20`, `N30`, `N70`, `N83`). Tuyệt đối không đưa thêm mã ngoài sổ vào kế hoạch hay đáp án thiết kế.
- **Bảng phân bổ đề xuất (chờ duyệt — tổng = 15 ca):**

| Nhóm tình huống đề xuất | Mã chính / nhóm mã trọng tâm từ `WP4_CODEBOOK_v1.1.csv` | Số ca đề xuất | Ghi chú kiểm tra |
|---|---|---:|---|
| Tiêu hoá trên & trào ngược | `K21`, `K29`, `K30` | 3 | Phân biệt triệu chứng điển hình và ngưỡng `conditional`; kiểm tra cờ an toàn tim mạch khi mô tả đau ngực gắng sức |
| Tiêu hoá dưới & đại trực tràng | `A09`, `K58`, `K59`, `K64` | 3 | Phân biệt tiêu chảy nhiễm trùng với hội chứng ruột kích thích, táo bón chức năng và xuất huyết tiêu hoá dưới |
| Mật – tuỵ cấp | `K80`, `K85` | 2 | Kiểm tra kịch bản hai mã cùng bệnh cảnh (nguyên nhân sỏi mật và biến chứng viêm tuỵ cấp) và chia 100 điểm `supported` |
| Tiết niệu | `N10`, `N20`, `N30` | 3 | Kiểm tra quy tắc hai tầng nhiễm khuẩn tiết niệu và quy ước xử lý nhiễm khuẩn tiết niệu không rõ vị trí khi có hoặc không có sốt/đau hông |
| Bụng cấp & sản phụ khoa phân biệt | `K35`, `N70`, `N83` | 3 | Kiểm tra phân biệt đau hố chậu phải ở nữ tuổi sinh đẻ, luật dồn viêm phần phụ về `N70`, điều kiện loại trừ sau phẫu thuật và cờ bắt buộc thai ngoài tử cung |
| Ca thiếu thông tin hoặc ngoài sổ mã | Không gán mã chính (`insufficient` / `out_of_codebook`) | 1 | Đề xuất 1 ca kiểm tra cờ ngoài sổ mã hoặc thiếu thông tin (tuỳ chọn phương án khi duyệt; nếu lấy ca đủ thông tin ngoài 15 mã thì đánh dấu `out_of_codebook`, để mã chính rỗng và không gán mã bệnh ngoài sổ) |
| **Tổng cộng (đề xuất chờ duyệt)** | **Đủ 15 mã thuộc `WP4_CODEBOOK_v1.1.csv`** | **15** | **Tổng theo bảng = 15 ca (bằng tổng số ca đề xuất)** |

## 3. Cách tạo ca

- **Nguồn ca tổng hợp:** Toàn bộ 10–20 ca đều là **ca tổng hợp** (`is_synthetic = true`) do nhóm nghiên cứu tự biên soạn hoàn toàn mới; **không lấy từ hồ sơ bệnh án thật**, không chứa thông tin định danh người bệnh.
- **Phân công dự kiến (chờ duyệt):**
  - **Người viết ca:** Văn Hoàng soạn bản nháp lời kể triệu chứng theo cấu trúc ngắn gọn tương tự bộ 20 ca đào tạo, rà soát không lặp lại tình huống cũ; Bá Thành rà duyệt nội dung ca và tính phù hợp mục tiêu thử.
  - **Người giữ đáp án thiết kế:** Đáp án thiết kế dự kiến tách riêng hoàn toàn khỏi bản mù gửi bác sĩ, lưu dưới dạng tệp `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_TRIAL_CASES_KEY_RESEARCHER_ONLY_v0.1.csv` theo đúng phân quyền mục 5 của hồ sơ WP6 (`R` với Trưởng nhóm Bá Thành, `R/W` với Data + QC Văn Hoàng; **bác sĩ không nhận đáp án**).
  - **Bản mù gửi bác sĩ:** Lưu riêng tại `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_TRIAL_CASES_BLIND_v0.1.csv` (chỉ gồm mã ca, lời kể triệu chứng và cờ `is_synthetic = true`).

## 4. Phiếu và hướng dẫn dùng

- **Thành phần dự kiến dùng lại từ gói `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.5/`:**
  - Bộ quy tắc gán nhãn tại `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (giữ nguyên luật gán nhãn, cập nhật cờ `out_of_codebook = true` theo `DEV-042` / `DEV-051`) và bản Word tham chiếu `20261016_WP5_HUONG_DAN_GAN_NHAN_v1.7.docx`.
  - Mẫu thư hướng dẫn bác sĩ `20261016_WP5_THU_GUI_BAC_SI_v1.6.md` (cấu trúc mẫu A/B, nhắc làm độc lập, định mức thời gian, quy tắc ẩn danh).
  - Sổ mã bác sĩ 15 mã `BaoCao/VanHoang/du_lieu/20261016_WP5_SO_MA_CHO_BAC_SI_v1.5.csv` và cấu trúc phiếu Excel v1.5 dựng từ `BaoCao/VanHoang/du_lieu/20261016_WP5_phieu_bac_si_v1.9.py`.
- **Các thay đổi đề xuất khi triển khai (chưa sửa trong lượt này, chờ quyết định):**
  - Cập nhật mã ca mới cho bộ thử (ví dụ tách mã ca rõ khỏi chuỗi 20 ca đào tạo cũ) và điều chỉnh số lượng trang ca từ 20 xuống đúng số ca được duyệt (đề xuất 15 ca) trong bản sao script dựng phiếu mới.
  - Cập nhật con số số ca và thời gian tối đa dự kiến trong mẫu thư gửi bác sĩ (bản mới) tương ứng số ca mới; đồng thời đồng bộ bản Word hướng dẫn kèm gói nếu chuyển sang bản v1.8 có ghi rõ `out_of_codebook_flag = true`.
  - Cập nhật lệnh kiểm tra đầu ra trong phần hướng dẫn người gửi từ `workbook_check_v1.3.py` lên `BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py` (`DEV-050`).

## 5. Lịch

Lịch tính theo tuần kể từ mốc **T0** (ngày Bá Thành / GVHD ra quyết định duyệt mở vòng thử — **chưa bắt đầu**):

| Mốc thời gian dự kiến | Hoạt động chính (đề xuất chờ duyệt) | Đầu ra dự kiến |
|---|---|---|
| **Tuần 1 (`T0` → `T0 + 7 ngày`)** | Chốt số ca, danh sách bác sĩ và điều kiện văn bản phòng khám; soạn ca tổng hợp, tách tệp `KEY_RESEARCHER_ONLY` và bản mù; dựng phiếu Excel thử và chạy kiểm mẫu rỗng (`--mau`) | Bộ ca tổng hợp mới + phiếu Excel kiểm rỗng đạt `DAT` |
| **Tuần 2 (`T0 + 7` → `T0 + 14 ngày`)** | Gửi riêng từng email cho bác sĩ được chọn (**hiện chưa liên hệ bác sĩ nào**); thu phiếu trả về trong vòng 7 ngày kể từ ngày gửi | Phiếu Excel trả về từ các bác sĩ tham gia |
| **Tuần 3 (`T0 + 14` → `T0 + 21 ngày`)** | Đọc phiếu ra CSV (`doc`), chạy `workbook_check_v1.4.py --du-lieu`, rà lỗi định dạng/ghi chú, tổ chức trao đổi debrief nếu phát sinh bất đồng hoặc vướng mắc câu chữ | Thư mục CSV đã kiểm + ghi nhận debrief (nếu có) |
| **Vòng gán lại (nếu được duyệt chạy thêm)** | Chỉ thực hiện sau khi vòng 1 hoàn tất; **nếu gán lại cùng ca bởi cùng bác sĩ thì bắt buộc cách lần đầu ít nhất 14 ngày** (`≥ 14 ngày`, theo `20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` dòng 108 và `DEV-011`) | Dữ liệu vòng 2 phục vụ kiểm tra độ ổn định (nếu triển khai) |

## 6. Cách kiểm

- **Lệnh kiểm dự kiến khi dữ liệu vòng thử tồn tại (tiêu chí tương lai, chưa có dữ liệu để chạy):**

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py --du-lieu <thư mục dữ liệu vòng thử>
```

- **Tiêu chí đạt mục tiêu trong tương lai:** Kết quả mong đợi là **`DAT`** với **`0` vi phạm** (mọi mã được gán đều thuộc sổ 15 mã `WP4_CODEBOOK_v1.1.csv`, đủ cột `out_of_codebook` / `out_of_codebook_final`, tổng điểm `supported` bằng 100, không có mã `conditional` hoặc `contradicted` mang điểm khác 0 hay làm mã chính). Không xoá dữ liệu và không chỉnh sửa nhãn gốc nếu phát hiện sai sót; mọi phát hiện sẽ ghi thành log và báo cáo riêng.

## 7. Cần Bá Thành và GVHD quyết trước khi làm

Trước khi sinh ca, dựng phiếu hay liên hệ bất kỳ bác sĩ nào, cần Bá Thành và GVHD quyết định các điểm sau:
1. **Chốt số lượng và cơ cấu ca:** Chốt số ca cụ thể trong khung 10–20 ca (kế hoạch đề xuất 15 ca) và tỷ lệ ca đơn mã, đa mã, `conditional`, `contradicted`, `insufficient`, ca ngoài sổ mã.
2. **Chốt bác sĩ gán nhãn:** Quyết định dùng lại nhóm `D01`–`D03` đã biết hay mời bác sĩ khác (hiện tại nhóm **chưa liên hệ** bác sĩ nào cho vòng thử mới này).
3. **Điều kiện văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare:** Cổng WP6 hiện đang **ĐÓNG** theo QĐ16 / `DEV-057` (chưa có văn bản đồng ý có số, ngày, chữ ký của phòng khám và email GVHD trong repo). Cần làm rõ việc mời bác sĩ gán 10–20 ca tổng hợp mới có bắt buộc chờ văn bản phòng khám hay được chạy độc lập như 20 ca đào tạo tổng hợp trước đây.
4. **Người duyệt mở vòng thử và phạm vi gán lại:** Xác nhận người ký quyết định mở vòng thử (Bá Thành / GVHD) và có tổ chức lượt gán lại sau `≥ 14 ngày` cho vòng thử này hay chỉ gán một lượt.
