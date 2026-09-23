# Workbook gán nhãn v1.2 — từ điển dữ liệu

- **Ngày:** 2026-09-21 · **Phụ trách:** Văn Hoàng (Data + Annotation QC)
- **Vì sao là v1.2 chứ không phải v1.1:** `DART_ICD_Pilot_Workbook_v1.1.xlsx` **không tồn tại**
  ở bất cứ đâu — trong repo, trong gói bàn giao, trên ổ đĩa (DEV-016). Đánh số v1.1 cho tệp
  này là viết lại lịch sử. v1.2 là bản mới, dựng từ schema 4 bảng của Minh Hiền, đúng như
  đề xuất VH-1 ngày 10/09.
- **Dùng để làm gì:** chạy buổi thử guideline WP5 trên 20 ca đào tạo (bản mù).
- **Không được dùng để làm gì:** nhập ca thật. Cổng chặn WP6 vẫn đóng — chưa có xác nhận
  bằng văn bản về đạo đức, khử định danh và quyền truy cập.

## 1. Tại sao là CSV, không phải Excel

Phần phân tích đọc CSV: `experiments/analyze_pilot.py` và `experiments/select_retest.py`
nhận đúng bốn tệp dưới đây. Dựng workbook bằng Excel rồi xuất CSV thì thêm một bước dịch
và một lớp lỗi (định dạng ngày, số thành chữ, CRLF). Bốn tệp này **là** workbook; ai muốn
nhập liệu trên Excel thì mở chính chúng và lưu lại dạng CSV UTF-8, rồi chuẩn hoá LF.

Phần thay cho dropdown của Excel: `gia_tri_hop_le.json` liệt kê mọi giá trị hợp lệ, và
`20260921_WP5_workbook_check_v1.2.py` **từ chối** dữ liệu sai — mạnh hơn dropdown, vì
dropdown chỉ gợi ý còn script thì chặn.

## 2. Bốn tệp và bảng mã ẩn danh

| Tệp | Nội dung | Ai điền |
|---|---|---|
| `annotations.csv` | Một dòng cho mỗi (ca × bác sĩ × vòng) | Bác sĩ, qua người nhập liệu |
| `plausibility.csv` | Một dòng cho mỗi mã được gán trong một phiếu | Bác sĩ |
| `adjudication.csv` | Kết luận phân xử, một dòng mỗi ca | Người phân xử `ADJ01` |
| `debrief.csv` | Nguyên nhân bất đồng, một dòng mỗi ca | Văn Hoàng, sau buổi debrief |
| `ma_an_danh.csv` | Mã ẩn danh ↔ vai, **không có tên thật** | Văn Hoàng (hướng dẫn 9.2) |
| `wp5_ngoai_so_ma.csv` | **Chỉ buổi thử WP5.** Ca có chẩn đoán khả dĩ ngoài sổ mã | Bác sĩ |

Định nghĩa từng cột, khoá duy nhất, tập giá trị: `gia_tri_hop_le.json`. Bốn tệp đang là
**mẫu rỗng** — chỉ có dòng tiêu đề.

🔴 **Tên thật của bác sĩ không bao giờ vào repo.** Bảng ghép mã ẩn danh ↔ tên người giữ ngoài
repo, theo mục 3 và 4 của hồ sơ WP6. `ma_an_danh.csv` cố ý chỉ có vai và trạng thái.

## 3. Ba quy tắc dễ làm sai nhất

1. **100 điểm chỉ chia giữa các mã `supported`.** Mã `conditional` và `contradicted` ăn 0
   điểm (VH-2, hướng dẫn 7.3). Không phải «chia 100 cho mọi mã đã ghi».
2. **Phiếu `insufficient` không có mã `supported` nào.** Ngược lại thì **không** đúng: một ca
   chỉ có mã `conditional` có `primary_code` rỗng mà vẫn không phải `insufficient` (VH-6).
3. **Vòng 2 cách vòng 1 ít nhất 14 ngày**, cùng bác sĩ, thứ tự ca ngẫu nhiên (DEV-011).
   Danh sách ca gán lại do `experiments/select_retest.py` sinh, **không ai chọn tay**.

## 4. Hai cột tuỳ chọn của VH-5

`annotations.out_of_codebook` và `adjudication.out_of_codebook_final` chỉ có mặt **đúng khi**
`out_of_codebook_flag = true` trong `configs/pilot_analysis.json`. Cờ đang **tắt**, nên bốn
mẫu ở đây **không có** hai cột đó. Bật cờ là bước 2 của DEV-013 và thuộc Bá Thành; lúc bật
thì thêm hai cột vào đúng hai tệp trên, không thêm vào đâu khác.

Buổi thử WP5 vẫn cần chỗ ghi loại ca này — TR17 là một ca như vậy. Chỗ đó là
`wp5_ngoai_so_ma.csv`, **một tệp riêng, SAP không đọc**. Nhờ vậy buổi thử đo được **tần số
thật** của ca ngoài sổ mã, và Bá Thành quyết định bật cờ hay không bằng số liệu chứ không
bằng phỏng đoán. Bốn bảng chính giữ đúng hình dạng schema v0.3, nên `analyze_pilot.py`
không bao giờ vấp vì workbook.

## 5. Kiểm tra trước khi giao và sau khi nhận

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --mau BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2
```

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --du-lieu <thư mục đã nhập liệu>
```

Lệnh thứ hai gọi lại đúng bộ kiểm của `experiments/analyze_pilot.py::validate`, nên workbook
và phần phân tích không thể lệch nhau: cùng một bộ luật, một chỗ định nghĩa.
