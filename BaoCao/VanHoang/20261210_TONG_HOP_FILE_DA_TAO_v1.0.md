# Tổng hợp các tệp đã tạo và sửa — Văn Hoàng (2026-12-10)

> **Lưu ý quan trọng (cục bộ, KHÔNG commit lên Git):**
> - Tệp này chỉ dùng để tổng hợp toàn bộ nội dung đã tạo/sửa vào **1 tệp duy nhất** tại `BaoCao/VanHoang/` cho tiện đối chiếu.
> - Theo nhận xét `v1.8` và Prompt A/Bàn giao, **không đưa tệp tổng hợp cục bộ này vào commit** và **giữ nguyên các tệp thật ở đúng đường dẫn nộp** (`BaoCao/BaThanh/file_nop/wp_ky_thuat/` và `BaoCao/VanHoang/file_nop/`), nộp bằng Git trên máy (không tải lên qua trang GitHub).

---

## 1. Danh mục các tệp thật đang có thay đổi / mới tạo

| Nhiệm vụ v1.8 | Trạng thái | Đường dẫn tệp thật trong repo | Ghi chú |
|---|---|---|---|
| **1 — Ký WP8 v1.1** | Đã sửa cục bộ (chờ duyệt commit) | `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` | Chỉ đổi dòng 192: `*(chờ)*` → `2026-12-10` |
| **2 — Hồ sơ WP6 v1.4** | Đã tạo mới (chờ duyệt commit) | `BaoCao/VanHoang/file_nop/20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md` | Cập nhật dòng 1, 3, 36–38, ô 5 dòng 176 (`truy cập 10/12/2026`) |
| **2 — D08 v1.3** | Đã tạo mới (chờ duyệt commit) | `BaoCao/VanHoang/file_nop/20261210_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md` | Dẫn WP6 `v1.4`, viết lại dòng 17 theo kết quả tự kiểm |
| **3 — D07 v1.3** | Chờ commit Nhiệm vụ 1 | `BaoCao/VanHoang/file_nop/20261210_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md` *(sẽ tạo sau khi commit WP8 v1.1)* | Cần mã commit thật của Nhiệm vụ 1 để ghi vào dòng 57 |

---

## 2. Nhiệm vụ 1 — Diff của `20261116_WP8_GO_NOGO_RULES_v1.1.md`

````diff
diff --git a/BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md b/BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md
index 5b7c5f2..733a306 100644
--- a/BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md
+++ b/BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md
@@ -189,7 +189,7 @@ Khi một dòng rơi vào vùng xám theo quy tắc CI ở §1:
 | Statistics | Minh Hiền | **2026-09-10** | Ký sau khi `M11` được chốt theo **Phương án A** (hạ phân vị 90 của JSD xuống chỉ số mô tả) và Q1–Q5 có trả lời. Căn cứ: `BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` · `20260909_WP8_POWER_v0.1.md`. 🔴 **Còn một việc chưa xong, không thuộc phần tôi:** dòng **G1** ở §2 vẫn còn câu «phân vị 90 ≤ 0,25» như một vế của điều kiện GO. Cần cập nhật câu chữ **và** ghi `governance/DEVIATION_LOG.csv` theo luật sửa đổi ở đầu tài liệu. Tới lúc đó, SAP v1.0 và tài liệu này **lệch nhau ở đúng vế đó**. **2026-09-11 — xác nhận lại:** DEV-010 và DEV-011 đã xử lý việc trên. Tôi đã đọc lại dòng G1 và định nghĩa test–retest: SAP v1.0 và tài liệu này **đã khớp** ở cả hai chỗ. |
 | Trưởng nhóm | Bá Thành | 2026-11-16 | Ra v1.1 qua DEV-055: G1b bootstrap theo ca, thuật toán §2, Q-A..Q-D. Không đổi ngưỡng. |
 | Statistics | Minh Hiền | 2026-11-25 | Đồng ý v1.1. DEV-056 xong ở `fa52794`; logic test v1.1: 29 test, 0 FAIL, 2 skip. Lời văn §2 bước 2 và 6 (G1 chưa xác định → dừng ở G2) lệch mã sau DEV-056 (d) (dừng ở G1); quyết định không đổi. |
-| Data + Annotation QC | Văn Hoàng | *(chờ)* | Xác nhận mọi chỉ số đều đo được từ workbook |
+| Data + Annotation QC | Văn Hoàng | 2026-12-10 | Xác nhận mọi chỉ số đều đo được từ workbook |
 
 Hai chữ ký chờ **không** chặn hiệu lực của bản khoá. Nếu Minh Hiền hoặc Văn Hoàng cần sửa
 ngưỡng, đường duy nhất là ghi deviation theo luật ở đầu tài liệu.
````

---

## 3. Nhiệm vụ 2 (1/2) — Toàn văn `20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md`

````markdown
# WP6 — Hồ sơ dữ liệu, đạo đức và quản trị thông tin · Bản sửa v1.4

- **Ngày lập:** 2026-12-10 · **Phiên bản:** v1.4 (sửa từ v1.3 theo nhận xét v1.8; giữ nguyên [v1.3](20261207_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.3.md) ngày 2026-12-07, [v1.2](20261202_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.2.md) ngày 2026-12-02 và [v1.1](20261122_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.1.md) ngày 2026-11-22).
- **Người chịu trách nhiệm:** Văn Hoàng (Data + Annotation QC) rà soát, đối chiếu nguồn thật tại HEAD và cập nhật theo nhận xét v1.6 (`BaoCao/BaThanh/file_nop/20261205_NHAN_XET_VAN_HOANG_v1.6.md`); phối hợp cùng Bá Thành (Trưởng nhóm).
- **Thực tế tiếp cận đơn vị phối hợp (QĐ16 / DEV-057):** Căn cứ `BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md` (dòng 30) và `governance/DEVIATION_LOG.csv` (dòng 58), nhóm không gửi thư Hội đồng Đạo đức trong nghiên cứu y sinh học (`20261116_WP6_THU_HOI_HDDD_v1.2.md` dòng 3–4); Phòng khám Đa khoa Saigon Healthcare đồng ý miệng ba điểm làm đơn vị phối hợp; **Cổng WP6 duy trì trạng thái ĐÓNG** cho tới khi văn bản đồng ý chính thức của phòng khám (có số, ngày, chữ ký) và email hướng dẫn của GVHD được lưu vào `BaoCao/BaThanh/du_lieu/`.
- **Nguồn ràng buộc & quy chuẩn hiện hành:**
  - `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` (05/09/2026, dòng 9–11, 19–24, 54–57, 368–380).
  - `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` (29/09/2026, QĐ7 dòng 143–146, QĐ12 dòng 205–210, QĐ13 dòng 214–223, QĐ14 dòng 227–244).
  - `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (12/11/2026, dòng 5, 10, 19–27, 29–88, 102–116).
  - `BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md` (QĐ16 dòng 30) và `BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md` (QĐ20 dòng 16, mục 3 dòng 62, mục 5 dòng 85–91).
  - `docs/KNOWN_LIMITATIONS.md` (mục 12, dòng 46–55) và `governance/DEVIATION_LOG.csv` (DEV-057 dòng 58).

🔴 **CỔNG CHẶN WP6 (`docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` dòng 378–380; QĐ16):** **TRẠNG THÁI HIỆN TẠI: ĐÓNG**.
Tuyệt đối **KHÔNG** nhập ca bệnh nhân thật vào workbook nghiên cứu và **KHÔNG** gửi ca thật cho bác sĩ trước khi văn bản đồng ý có số, ngày, chữ ký của Phòng khám Đa khoa Saigon Healthcare và email của GVHD nằm trong repo. 20 ca đào tạo WP5 là ca tổng hợp (`is_synthetic = true`), nằm ngoài phạm vi người thật (`BaoCao/BaThanh/file_nop/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ2 dòng 64–78; `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` dòng 10).

---

## 1. Đề cương nghiên cứu và mục tiêu sử dụng dữ liệu

| Mục | Nội dung | Trạng thái xác thực (nguồn thật & số dòng tại HEAD) |
|---|---|---|
| **Tên đề tài** | DART-ICD-10 — Dự đoán tập có kiểm soát rủi ro, nhận biết bất đồng chuyên gia, trên cây phân loại kiểu ICD-10, cho chẩn đoán phân biệt từ mô tả triệu chứng tiếng Việt | **CHƯA CÓ NGUỒN** — Cụm mô tả dự án chỉ xuất hiện trong `AGENTS_example.md` dòng 30–31 (tài liệu hướng dẫn chung cho công cụ, không phải văn bản đăng ký đề tài); trong `docs/` và các thư mục `BaoCao/BaThanh/`, `BaoCao/MinhHien/`, `BaoCao/TriTam/` không có tệp nào xác nhận tên đề tài đã duyệt. *(Lưu ý: tệp «Đề cương nghiên cứu v1.0, Bá Thành 05/09/2026» **CHƯA CÓ TỆP** riêng trong repo; `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` dòng 1, 3, 19–22 mô tả định hướng bài toán của nhóm ngày 05/09/2026; còn `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` dòng 1–8 là protocol khoá ngày 01/09/2026 riêng cho WP1 và WP3, loại trừ WP2 và WP4–WP11.)* |
| **Bản chất nghiên cứu** | Nghiên cứu phương pháp và xây benchmark. Không chẩn đoán, không thay bác sĩ, không mã hoá hồ sơ bệnh án; mọi kết quả hiện có trong repo là mô phỏng trên dữ liệu tổng hợp | **ĐÃ XÁC NHẬN** — `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` phần mở đầu dòng 9–11 và mục 2.2 dòng 130 (05/09/2026). |
| **Dữ liệu cần thu thập** | Mô tả triệu chứng dạng văn bản (không chứa định danh cá nhân) + Nhãn độc lập của bác sĩ: `A_sup`, `A_cond`, `q_vote`, `q_sup`, mã chính, điểm plausibility, cờ `insufficient`, cờ `out_of_codebook`, thời gian gán (`time_spent_sec`), ghi chú (`notes`) | **ĐÃ XÁC NHẬN (protocol gán nhãn & SAP)** — `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 2–6 (dòng 29–88, 12/11/2026); bốn đối tượng nhãn định nghĩa tại `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` dòng 54 và `BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` dòng 113–115. |
| **Dữ liệu TUYỆT ĐỐI KHÔNG thu thập** | Hồ sơ bệnh án thật, tên thật bác sĩ vào repo, thông tin định danh người bệnh; không hiển thị nhãn cũ hoặc gợi ý từ MedicalGraph khi bác sĩ gán mù | **ĐÃ XÁC NHẬN (quy ước nội bộ)** — `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` dòng 9–11 (không mã hoá hồ sơ bệnh án) và dòng 57 (H4: gán mù, không hiển thị nhãn cũ/MedicalGraph); `BaoCao/BaThanh/file_nop/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ2 dòng 68–71, 78 (không chứa dữ liệu bệnh nhân thật, không ghi tên thật bác sĩ vào repo); `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` dòng 10. |
| **Quy mô mẫu** | Đào tạo 20 ca tổng hợp (WP5) · Pilot 100 ca × 3 bác sĩ cố định + test–retest 20 ca sau ≥ 14 ngày (WP7/WP8) · Panel mở rộng ngoài `M02` cho ca khó (nếu triển khai) | **ĐÃ XÁC NHẬN (thiết kế thống kê & protocol)** — `BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` dòng 77 (`N_ca = 100`), dòng 79 (`N_tr = 20`), dòng 151 (3 bác sĩ cố định), dòng 361–367 (`M13`, 20 ca test–retest sau ≥ 14 ngày); `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` dòng 5 (20 ca đào tạo); `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ7 dòng 143–146 (panel mở rộng không vào `M02`). |
| **Đơn vị phối hợp** | Phòng khám Đa khoa Saigon Healthcare (đã đồng ý miệng 3 điểm) | **CHỜ VĂN BẢN** — Chờ văn bản chính thức có số, ngày, chữ ký theo dự thảo `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` (dòng 5–6, 39–78) và QĐ16 (`20261116_DECISION_AND_DEVIATION_v1.1.md` dòng 30). |
| **Thẩm định đạo đức / HĐĐĐ** | Không gửi thư hỏi HĐĐĐ; đổi sang căn cứ văn bản phối hợp của Phòng khám Đa khoa Saigon Healthcare theo định hướng email GVHD | **ĐỔI HƯỚNG ĐÃ GHI NHẬN (QĐ16 / DEV-057); CHỜ BẰNG CHỨNG VĂN BẢN** — `BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md` dòng 30; `governance/DEVIATION_LOG.csv` dòng 58 (DEV-057, ghi rõ *written evidence pending*); `BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md` dòng 51, 85–86. Không có quyết định thẩm định, chấp thuận hay miễn trừ từ HĐĐĐ (`docs/KNOWN_LIMITATIONS.md` dòng 46–55). |

---

## 2. Căn cứ pháp lý và Quy định bảo vệ dữ liệu cá nhân

### 2.1. Khung pháp lý liên quan

> **Trạng thái kiểm tra URL trực tiếp:** **ĐÃ ĐỐI CHIẾU** — tôi đã tự mở trực tiếp hai URL dưới đây trên trình duyệt và xác nhận hiển thị đúng số hiệu, tên văn bản:
> - **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15:** https://vbpl.moj.gov.vn/bocongan/Pages/vbpq-thuoctinh.aspx?ItemID=179252 *(truy cập 10/12/2026)*
> - **Nghị định số 356/2025/NĐ-CP:** https://vbpl.moj.gov.vn/bocongan/Pages/vbpq-thuoctinh.aspx?ItemID=187276 *(truy cập 10/12/2026)*

Các văn bản ngành y tế tham chiếu từ các bản hồ sơ trước (`20261021_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.6.md` dòng 38; giữ trạng thái chờ xác nhận URL chính thức và phạm vi áp dụng bởi đơn vị phối hợp):

1. **Thông tư số 43/2024/TT-BYT của Bộ Y tế** (quy định về HĐĐĐ trong nghiên cứu y sinh học; theo v0.6 dòng 38 ban hành 12/12/2024, hiệu lực 01/02/2025, thay thế Thông tư 4/2020/TT-BYT) — **PENDING** URL & kiểm tra trực tiếp.
2. **Thông tư số 4/2020/TT-BYT của Bộ Y tế** (hết hiệu lực từ 01/02/2025 theo v0.6/v1.1) — tham chiếu lịch sử.
3. **Thông tư số 33/2025/TT-BYT của Bộ Y tế** (quy định thời hạn lưu trữ hồ sơ, tài liệu ngành y tế, hiệu lực 01/07/2025 theo v0.6 dòng 38 — **PENDING** phụ lục thời hạn lưu trữ & URL kiểm tra trực tiếp).

### 2.2. Năm (05) điểm trọng yếu về Dữ liệu cá nhân đối với người tham gia gán nhãn (bác sĩ D01–D03, ADJ01)

| # | Điểm pháp lý trọng yếu | Cơ chế quản trị của DART-ICD | Trạng thái pháp lý |
|---|---|---|---|
| **1** | **Dữ liệu liên hệ và định danh bác sĩ** | Tách rời họ tên, liên hệ khỏi dữ liệu nghiên cứu; dùng mã ẩn danh `D01`–`D07`, `ADJ01` trong repo; bảng ghép mã do Bá Thành giữ (R/W) ngoại tuyến ngoài repo, Văn Hoàng chỉ đọc (`20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ12 dòng 205–210; `20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` dòng 114–115) | **CHỜ XÁC NHẬN** *(Chờ văn bản đồng ý của phòng khám & hoàn tất kiểm tra Luật 91/2025/QH15, NĐ 356/2025/NĐ-CP)* |
| **2** | **Quyền sử dụng văn bản ca bệnh (Vignette)** | Ca do bác sĩ biên soạn phải có thoả thuận đồng ý sử dụng cho mục đích nghiên cứu/công bố và cam kết không chép từ hồ sơ bệnh án thật (`20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` dòng 53–55) | **CHỜ XÁC NHẬN** *(Chưa có văn bản đồng ý ký đóng dấu)* |
| **3** | **Quyền rút lại sự đồng ý của người tham gia** | Bác sĩ tham gia tự nguyện và được rút bất kỳ lúc nào (`20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` dòng 60–61) | **CHỜ XÁC NHẬN** *(Chưa có văn bản ký chính thức và phiếu cam kết đã ký của D01–D03)* |
| **4** | **Kho lưu trữ dữ liệu có kiểm soát truy cập** | Không đưa dữ liệu thật hay dữ liệu pilot chưa khoá/bảng ánh xạ tên bác sĩ lên kho mã nguồn công khai (`20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.2.md` dòng 125–126; `20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ14 dòng 241–242) | **CHỜ ĐƠN VỊ** *(QĐ14 dòng 241–242: nơi lưu trữ có kiểm soát truy cập vẫn chưa được điền từ đơn vị)* |
| **5** | **Thời hạn lưu trữ dữ liệu** | Xác định số năm lưu trữ sau khi công bố | **CHỜ ĐƠN VỊ** *(QĐ14 dòng 242: số năm lưu trữ sau công bố vẫn còn trống; phụ lục Thông tư 33/2025/TT-BYT chưa kiểm)* |

### 2.3. Ba (03) nguyên tắc hiểu đúng về cơ chế đạo đức hiện hành (QĐ16 / DEV-057)

Căn cứ `docs/KNOWN_LIMITATIONS.md` mục 12 (dòng 46–55) và `governance/DEVIATION_LOG.csv` DEV-057 (dòng 58):
1. **Không nộp thư HĐĐĐ (QĐ16):** Thư hỏi ba HĐĐĐ (`20261116_WP6_THU_HOI_HDDD_v1.2.md`) đã huỷ ngày 18/11/2026 theo định hướng email GVHD.
2. **Không tuyên bố đã được HĐĐĐ thẩm định, chấp thuận hay miễn trừ:** Không có HĐĐĐ nào xem xét, chấp thuận hay miễn trừ đề tài này; văn bản của Phòng khám (khi có) cũng **không** phải quyết định của HĐĐĐ (`20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` dòng 73–74).
3. **Điều kiện mở cổng WP6:** Phải có đầy đủ trong `BaoCao/BaThanh/du_lieu/` cả (a) văn bản đồng ý có số, ngày, chữ ký, đóng dấu của Phòng khám Đa khoa Saigon Healthcare nêu đủ 3 điểm tại QĐ16, và (b) email hướng dẫn của GVHD.

---

## 3. Danh mục chín (09) hạng mục hồ sơ WP6 và nguồn thật hiện có

| STT | Tên tài liệu hồ sơ | Mô tả nội dung | Trạng thái & tệp thật ở HEAD |
|:---:|---|---|---|
| **1** | **Đề cương nghiên cứu (Research Protocol)** | Đề cương khoa học tổng thể cho toàn bộ WP1–WP11 | **CHƯA CÓ TỆP** *(Tệp «Đề cương v1.0, Bá Thành 05/09/2026» không có trong repo. Nhóm hiện có: `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` ngày 05/09/2026 về phân công/định hướng nhóm, và `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` ngày 01/09/2026 là protocol khoá riêng cho WP1–WP3.)* |
| **2** | **Thư mời và Phiếu đồng ý tham gia** | Mẫu thư mời, cam kết bảo mật và giấy xác nhận phối hợp | **ĐANG SOẠN / CHỜ KÝ** *(Mẫu thư mời bác sĩ tại `BaoCao/VanHoang/file_nop/20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md`; mẫu cam kết tại mục 6 hồ sơ này; dự thảo thư & giấy xác nhận phòng khám tại `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` — chưa có bản ký lưu trong repo.)* |
| **3** | **Tiêu chí chọn ca bệnh** | Phân bổ ca đào tạo và khung pilot 100 ca | **CÓ TÀI LIỆU NỘI BỘ** *(20 ca đào tạo tại `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` mục 3.6 V4 dòng 349–358 và `20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv`; thiết kế 100 ca pilot chưa có bộ ca thật và bị cổng WP6 chặn.)* |
| **4** | **Mẫu phiếu gán nhãn và kiểm tra** | Workbook CSV 4 bảng, từ điển giá trị và script kiểm tra | **CÓ** *(`BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/`, `20261112_WP5_workbook_check_v1.4.py`, phiếu bác sĩ v1.5 / script v1.9 theo DEV-047.)* |
| **5** | **Biện pháp ngăn bệnh án thật, khử định danh & xử lý sự cố** | Quy tắc không thu hồ sơ bệnh án thật, làm mù, quét PII | **QUY ƯỚC NỘI BỘ; CHƯA CÓ QUY TRÌNH VẬN HÀNH ĐƯỢC PHÊ DUYỆT** *(Mục 1, 2, 4, 6 hồ sơ này; chưa có quy trình chuẩn hoá được phòng khám/trưởng nhóm ký.)* |
| **6** | **Quy chế phân quyền truy cập dữ liệu** | Bảng ma trận phân quyền và thời điểm cấp/thu hồi | **QUY ƯỚC NỘI BỘ (Mục 5); CHỜ MỞ CỔNG** *(Theo `20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ12–QĐ14 dòng 205–244 và `20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 1, 7, 9.)* |
| **7** | **Quyền sử dụng ca do bác sĩ biên soạn** | Thoả thuận sử dụng các vignette cho nghiên cứu | **CHƯA CÓ VĂN BẢN KÝ** *(Mới nêu ở dự thảo `20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` dòng 53–54.)* |
| **8** | **Kế hoạch công bố và chia sẻ dữ liệu** | Danh mục trường chia sẻ công khai và trường giữ kín | **QUY ƯỚC NỘI BỘ (Mục 8)** |
| **9** | **Quy trình sửa đổi đề cương (Deviation Log)** | Nhật ký sai lệch có ngày và người duyệt | **CÓ** *(`governance/DEVIATION_LOG.csv`, hiện ghi đến `DEV-057`.)* |

---

## 4. Quy trình luân chuyển dữ liệu (Data Flow)

```mermaid
flowchart LR
    S["Nguồn ca tổng hợp / Vignette<br/>(Chưa thu ca thật cho pilot)"] --> D["Khử định danh 100%<br/>+ Quét lọc PII"]
    D --> Q["Kiểm tra QC tiêu chí nhận"]
    Q --> G{"CỔNG WP6<br/>Văn bản Phòng khám Saigon Healthcare (số, ngày, chữ ký)<br/>+ Email GVHD trong repo<br/>(Hiện tại: ĐÓNG)"}
    G -- "Chưa đủ bằng chứng" --> X["DỪNG / KHÔNG THU CA THẬT"]
    G -- "Đã mở cổng" --> W["Workbook nghiên cứu Pilot<br/>(Chỉ ca hợp lệ)"]
    W --> A["Gán nhãn mù độc lập<br/>(D01 · D02 · D03)"]
    A --> V["Kiểm tra toàn vẹn<br/>(workbook_check_v1.4)"]
    V --> J["Phân xử độc lập ADJ01<br/>(Giữ nguyên nhãn gốc)"]
    J --> L["Khoá Pilot Dataset v1.0<br/>+ SHA-256 MANIFEST"]
    L --> P["Phân tích thống kê WP8<br/>(Minh Hiền)"]
```

*Trạng thái các bước trên luồng dữ liệu:*
- **Khử định danh & QC ca:** **CHƯA XÁC NHẬN** (chưa có văn bản quy trình chuẩn và chưa có nguồn ca pilot thật).
- **Cổng WP6:** **ĐÓNG / CHỜ VĂN BẢN** (chưa có văn bản đồng ý có số, ngày, chữ ký của Phòng khám Đa khoa Saigon Healthcare và chưa có email GVHD trong `BaoCao/BaThanh/du_lieu/`).
- **Phân xử độc lập:** **CHỜ KÝ CAM KẾT** (`ADJ01` đã được cấp mã và nhận lời về nguyên tắc theo `governance/DEVIATION_LOG.csv` DEV-041 dòng 42; gói mời nằm tại `BaoCao/BaThanh/file_nop/20261016_WP7_GOI_MOI_ADJ01_v1.0/`; chưa có bản cam kết ký lưu trong repo).

---

## 5. Quy chế phân quyền truy cập và bảo mật danh tính

| Lớp dữ liệu | Trưởng nhóm (Bá Thành) | Data + QC (Văn Hoàng) | Statistics (Minh Hiền) | Algorithm (Trí Tâm) | Bác sĩ D01–D03 | Bác sĩ ADJ01 | Trạng thái xác thực (nguồn thật & số dòng tại HEAD) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **Dữ liệu bệnh án thật** | — | — | — | — | — | — | **ĐÃ XÁC NHẬN (không thu thập / không đưa vào repo)** — `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` dòng 9–11; `BaoCao/BaThanh/file_nop/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ2 dòng 68–71; `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` dòng 10. |
| **Ca vignette đã khử định danh (bản mù)** | R | R/W | R | — *(chỉ nhận `pilot_v1.0` sau khi khoá)* | R | R | **QUY ƯỚC NỘI BỘ ĐÃ GHI NHẬN; PILOT CHỜ MỞ CỔNG WP6** — Thời điểm cấp/thu hồi quyền & hạn chế Trí Tâm theo `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ14 (ngày 29/09/2026, dòng 227–238); quyền đọc bản mù cho D01–D03 theo `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 1 (dòng 19–27); bảng phân quyền `R`/`R/W` lấy từ đề xuất WP6 (`20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.2.md` dòng 86). |
| **Tài liệu Researcher Only / Đáp án** | R | R/W | — | — | — | — | **ĐÃ XÁC NHẬN (bác sĩ không nhận đáp án); QUY ƯỚC NỘI BỘ (R/W)** — Bác sĩ không nhận nhãn thiết kế của từng ca theo `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 1 (dòng 21–24); phân quyền nội bộ `R`/`R/W` theo bảng WP6 (`20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.2.md` dòng 87). |
| **Nhãn gán cá nhân thô (Bất biến)** | R | R | R *(sau khoá)* | — *(chỉ nhận sau khoá)* | W *(chỉ của mình)* | R | **ĐÃ XÁC NHẬN (tính bất biến & độc lập)** — Bác sĩ gán độc lập, không xem nhãn bác sĩ khác hay lượt trước của mình theo `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 1 (dòng 21–27); nhãn gốc bất biến, không sửa đè theo **mục 7** (dòng 102); Trí Tâm chỉ nhận sau khi khoá theo `20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ14 (dòng 236). |
| **Bảng phân xử cuối cùng (`adjudication.csv`)** | R | R | R *(sau khoá)* | — *(chỉ nhận sau khoá)* | — | W | **ĐÃ XÁC NHẬN (`ADJ01` ghi riêng bảng phân xử)** — `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ13 (dòng 216–223: `ADJ01` là bác sĩ độc lập thứ tư, được quyền ghi riêng bảng phân xử) & QĐ14 (dòng 236–237); `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 7 (dòng 102) & mục 9 (dòng 114); `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/README_TU_DIEN_DU_LIEU.md` dòng 29. |
| **Bảng ánh xạ ID ↔ Danh tính thật** | R/W *(ngoài repo)* | R | — | — | — | — | **ĐÃ XÁC NHẬN** — `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ12 (ngày 29/09/2026, dòng 205–210: Bá Thành giữ đọc và ghi, Văn Hoàng chỉ đọc, nằm ngoài repo) và `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` mục 9 (dòng 114–115). |

---

## 6. Cam kết bảo mật của người gán nhãn (Mẫu chuẩn)

> **CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAM**  
> **Độc lập – Tự do – Hạnh phúc**  
>  
> **BẢN CAM KẾT BẢO MẬT VÀ TUÂN THỦ ĐẠO ĐỨC NGHIÊN CỨU**  
>  
> Tôi là: `[Họ và tên bác sĩ]`, Chuyên khoa: `[Chuyên khoa]`, Đơn vị công tác: `[Tên cơ sở y tế]`.  
> Tham gia nghiên cứu đề tài DART-ICD với mã định danh chuyên gia: `[D0x / ADJ01]`.  
>  
> Tôi cam kết tuân thủ nghiêm ngặt các điều khoản sau:  
> 1. Chỉ sử dụng dữ liệu và tài liệu được cung cấp cho mục đích gán nhãn nghiên cứu khoa học của đề tài.  
> 2. Tuyệt đối không sao chép, ghi hình, lưu trữ trái phép hoặc phát tán các ca bệnh ra ngoài phạm vi nhóm nghiên cứu.  
> 3. Không tìm cách liên hệ hoặc xác định danh tính đối tượng được mô tả trong tình huống; nếu phát hiện thông tin nhạy cảm còn sót, dừng ngay việc gán nhãn và thông báo cho người phụ trách dữ liệu (Văn Hoàng).  
> 4. Thực hiện việc đánh giá và gán nhãn hoàn toàn **độc lập**, không trao đổi thông tin với các đồng nghiệp khác trước phiên họp thảo luận chung (debrief).  
> 5. Hiểu rõ nhiệm vụ gán nhãn nghiên cứu không phải là hành vi khám chữa bệnh, chẩn đoán xác định hay mã hoá hồ sơ bệnh án phục vụ thanh toán bảo hiểm y tế.  
> 6. Tự giác xoá bỏ toàn bộ các bản sao dữ liệu cục bộ trên máy tính cá nhân ngay sau khi hoàn thành đợt gán nhãn.  
>  
> *Ngày ...... tháng ...... năm 2026*  
> **Người cam kết** *(Ký và ghi rõ họ tên)*

*(Lưu ý: chưa có tệp bản cam kết đã ký của D01–D03 hoặc ADJ01 trong repo.)*

---

## 7. Kế hoạch lưu trữ và Tiêu huỷ dữ liệu (Data Retention)

| Loại dữ liệu | Thời hạn lưu trữ dự kiến | Phương thức tiêu huỷ an toàn | Trách nhiệm giám sát | Trạng thái xác thực |
|---|---|---|---|---|
| **Dữ liệu thô và nhãn gán cá nhân** | `[N]` năm sau khi công bố *(dự thảo ghi 05 năm, chưa chốt)* | Xoá khỏi các bản sao lưu trữ; giữ SHA-256 trên `governance/MANIFEST.csv` | Trưởng nhóm (Bá Thành) | **CHỜ XÁC NHẬN** *(QĐ14 dòng 242 trong `20260929_BIEN_BAN_QUYET_DINH_v1.5.md`: số năm lưu trữ sau công bố còn chờ đơn vị; phụ lục Thông tư 33/2025/TT-BYT chưa kiểm)* |
| **Bảng ánh xạ mã ẩn danh ↔ Tên thật** | Đến khi hoàn thành toàn bộ nghĩa vụ liên hệ và cảm ơn | Xoá tệp ngoại tuyến | Trưởng nhóm (Bá Thành) | **ĐÃ XÁC NHẬN** — `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ12 (ngày 29/09/2026, dòng 207–208: trưởng nhóm giữ ngoài repo và xoá khi hết nghĩa vụ liên hệ). |
| **Phiếu Excel trên máy tính bác sĩ** | Ngay khi nộp phiếu và xác nhận toàn vẹn dữ liệu | Bác sĩ tự xoá và xác nhận qua email | Data + QC (Văn Hoàng) | **CHƯA XÁC NHẬN** *(Chưa có bằng chứng email xác nhận xoá của bác sĩ)* |
| **Workbook trung gian và nhật ký QC** | Cùng thời hạn với dữ liệu nhãn nghiên cứu | Lưu trữ có kiểm soát truy cập cùng kho dữ liệu chính | Data + QC (Văn Hoàng) | **CHỜ ĐƠN VỊ** *(Vị trí nơi lưu trữ có kiểm soát truy cập còn chờ đơn vị theo QĐ14 dòng 242)* |

---

## 8. Kế hoạch công bố và Chia sẻ dữ liệu cộng đồng (Data Sharing)

| Trường dữ liệu | Chia sẻ công khai (Open Access) | Ghi chú & Điều kiện chia sẻ |
|---|:---:|---|
| `case_id` | **CÓ** | Mã định danh kỹ thuật trong nghiên cứu |
| `narrative` (Mô tả triệu chứng) | **CÓ (Có điều kiện)** | Chỉ công bố đối với ca tổng hợp (`is_synthetic = true`) hoặc ca vignette do bác sĩ biên soạn đã ký thoả thuận sử dụng; không công bố hồ sơ bệnh án thật |
| `source_type` (Loại nguồn ca) | **CÓ** | Phân loại nguồn phục vụ đánh giá tính hoán đổi |
| `A_sup`, `A_cond`, `q_vote`, `q_sup` | **CÓ** | Đầu ra nhãn nghiên cứu của DART-ICD |
| Nhãn gán của từng bác sĩ | **CÓ (Ẩn danh)** | Chỉ gắn mã ẩn danh `D01`, `D02`, `D03` |
| Danh tính thật của bác sĩ | **KHÔNG** | Tuyệt đối bảo mật; chỉ ghi lời cảm ơn nếu bác sĩ đồng ý |
| `time_spent_sec` (Thời gian gán) | **CÓ (Thống kê gộp)** | Báo cáo thống kê mô tả gộp |
| `notes` (Ghi chú tự do của bác sĩ) | **KHÔNG** | Giữ nội bộ để phân loại debrief, tránh nguy cơ lộ chi tiết ngoài ý muốn |

---

## 9. Tổng hợp trạng thái và Điều kiện mở Cổng WP6

| Điều kiện tiên quyết | Hiện trạng ngày 2026-12-07 | Cơ quan / Người phê duyệt | Hành động tiếp theo |
|---|---|---|---|
| **1. Đơn vị phối hợp** | Phòng khám Đa khoa Saigon Healthcare đồng ý miệng 3 điểm (QĐ16 / DEV-057) | Đại diện Phòng khám Đa khoa Saigon Healthcare | Chờ văn bản chính thức có số, ngày, chữ ký, đóng dấu theo `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md` |
| **2. Email hướng dẫn của GVHD (QĐ16)** | **CHƯA CÓ TRONG REPO** (`20261125_DECISION_AND_DEVIATION_v1.2.md` dòng 51, 85) | GVHD & Bá Thành | Lưu email GVHD vào `BaoCao/BaThanh/du_lieu/` |
| **3. Văn bản đồng ý của Phòng khám** | **CHƯA CÓ TRONG REPO** (không có văn bản chấp thuận của HĐĐĐ vì không nộp HĐĐĐ theo QĐ16) | Người có thẩm quyền của Phòng khám ký và đóng dấu | **CỔNG WP6 DUY TRÌ TRẠNG THÁI: ĐÓNG** |
| **4. Ký cam kết bảo mật chuyên gia** | Mẫu mời ADJ01 tại `BaoCao/BaThanh/file_nop/20261016_WP7_GOI_MOI_ADJ01_v1.0/`; **CHƯA CÓ** bản cam kết đã ký của D01–D03 hay ADJ01 trong repo | Các bác sĩ D01–D03, ADJ01 | Thu bản ký chính thức trước khi giao ca pilot |
| **5. Kiểm tra hai URL VBPL & hai thông tin lưu trữ đơn vị** | **ĐÃ ĐỐI CHIẾU HAI URL / CHỜ ĐƠN VỊ HAI THÔNG TIN LƯU TRỮ** — đã mở trực tiếp hai URL ở §2.1 trên trình duyệt (truy cập 10/12/2026, đúng số hiệu và tên văn bản); sau đối chiếu QĐ14 (dòng 241–243) với QĐ16, hai mục còn cần từ đơn vị là **số năm lưu trữ sau công bố** và **nơi lưu trữ có kiểm soát truy cập** | Văn Hoàng (đã đối chiếu URL); Bá Thành & Phòng khám (hai thông tin lưu trữ) | Cập nhật số năm lưu trữ sau công bố và nơi lưu trữ có kiểm soát truy cập khi đơn vị xác nhận |
````

---

## 4. Nhiệm vụ 2 (2/2) — Toàn văn `20261210_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md`

````markdown
# D08 — Đạo đức nghiên cứu và nguồn gốc ca WP6 · v1.3

- **Thay thế:** Thay v1.2 (07/12) theo nhận xét v1.8 (`20261207_WP6_ETHICS_AND_CASE_PROVENANCE_v1.2.md` và `20261202_WP6_ETHICS_AND_CASE_PROVENANCE_v1.1.md` giữ nguyên; bản v1.0 ngày 2026-11-26 đã rút theo QĐ24 tại commit `c0a9282`, lịch sử `dd4b0de`, không còn ở HEAD).
- **Ngày lập:** 2026-12-10 · **Phiên bản:** v1.3 · **Người lập:** Văn Hoàng (Data + Annotation QC).
- **Căn cứ quyết định:** D01 v1.1 (`BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md`, ngày 2026-11-16, cập nhật 2026-11-18) QĐ16 (dòng 30); D01 v1.2 (`BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md`, ngày 2026-11-25, Bá Thành ký 2026-11-27) QĐ20 (dòng 16), QĐ24 (dòng 38), QĐ25 (dòng 39), mục 3–5 (dòng 62, 78, 85–86, 91); `governance/DEVIATION_LOG.csv` DEV-057 (dòng 58).

---

## 1. Hồ sơ dữ liệu và đạo đức WP6 hiện hành (v1.4)

- **Tài liệu hiện hành:** `BaoCao/VanHoang/file_nop/20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md` (phiên bản v1.4, ngày 2026-12-10; sửa từ bản `v1.3` ngày 2026-12-07 theo nhận xét v1.8, các bản `v1.3`, `v1.2` và `v1.1` giữ nguyên).
- **Nội dung đã rà soát trong bản v1.4:**
  - Tiếp tục sử dụng hệ thống dẫn chiếu có thật tại HEAD từ `v1.2`–`v1.3` (`20260929_BIEN_BAN_QUYET_DINH_v1.5.md`, `20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md`, `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md`, `20260926_BIEN_BAN_QUYET_DINH_v1.4.md`).
  - Giữ nguyên kết quả đã rà ở `v1.3` về loại bỏ câu tường thuật thao tác công cụ và thay `$\ge 14$` thành `≥ 14`.
  - Giữ nguyên ô tên đề tài ở trạng thái **CHƯA CÓ NGUỒN** (chỉ có mô tả dự án ở `AGENTS_example.md` dòng 30–31; không có tệp đề cương nghiên cứu v1.0 ngày 05/09/2026 hay văn bản chính thức xác nhận tên đề tài trong `docs/`, `BaoCao/BaThanh/`, `BaoCao/MinhHien/`, `BaoCao/TriTam/`).
  - Giữ nguyên phần thông tin đơn vị sau khi đối chiếu QĐ14 (dòng 241–243) với QĐ16: chỉ còn **hai thông tin lưu trữ đơn vị** cần xác nhận là **số năm lưu trữ sau công bố** và **nơi lưu trữ có kiểm soát truy cập**.
  - **Kết quả kiểm URL pháp lý & các điểm còn chờ trong v1.4:** **ĐÃ ĐỐI CHIẾU HAI URL** — tôi đã tự mở trực tiếp hai URL của Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP ở §2.1 trên trình duyệt ngày 10/12/2026 và xác nhận hiển thị đúng số hiệu, tên văn bản; vẫn **còn chờ** phụ lục Thông tư 33/2025/TT-BYT, số năm lưu trữ sau công bố, nơi lưu trữ có kiểm soát truy cập và bản cam kết bảo mật đã ký của `D01`–`D03` và `ADJ01`.

---

## 2. Nguồn gốc ca vignette tổng hợp / khử định danh

- **Phân quyền và truy cập nguồn ca theo QĐ14:** `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ14 (ngày 2026-09-29, dòng 227–244) quy định thời điểm cấp/thu hồi quyền theo các vai trong hồ sơ WP6 mục 3 (Trưởng nhóm, Data + QC, Statistics cấp quyền ngày cổng WP6 mở; Algorithm chỉ nhận `pilot_v1.0` sau khi khoá; `D01`–`D03`, `ADJ01` cấp quyền ngày ký cam kết mục 4). Sau đối chiếu với QĐ16, còn hai thông tin lưu trữ đơn vị cần lấy từ đơn vị phối hợp (số năm lưu trữ sau công bố, nơi lưu trữ có kiểm soát truy cập).
- **20 ca đào tạo WP5 hiện có trong repo:** `BaoCao/VanHoang/du_lieu/20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv` là 20 ca tổng hợp tự dựng, không chứa dữ liệu bệnh nhân thật và nằm ngoài phạm vi chặn của cổng WP6 theo `BaoCao/BaThanh/file_nop/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ2 (ngày 2026-09-26, dòng 64–78) và `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (ngày 2026-11-12, dòng 10).
- **Nguyên tắc đối với pilot 100 ca (WP7):** Theo `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` (ngày 2026-09-05, dòng 9–11 và mục 3.6 V6 dòng 368–380), đề tài không mã hoá hồ sơ bệnh án; mọi ca bệnh nhân thật hoặc ca pilot ngoài 20 ca tổng hợp bị chặn bởi cổng WP6 và hiện **chưa thu thập ca thật nào**.

---

## 3. Trạng thái cổng WP6 và bằng chứng ngoài repo (QĐ16 / DEV-057)

- **Trạng thái cổng WP6:** **ĐÓNG**.
- **Căn cứ đối chiếu mới nhất trong repo:**
  - Theo QĐ16 (`BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md`, dòng 30) và `governance/DEVIATION_LOG.csv` DEV-057 (ngày 2026-11-18, dòng 58), nhóm đã huỷ gửi thư hỏi Hội đồng Đạo đức (`BaoCao/BaThanh/file_nop/20261116_WP6_THU_HOI_HDDD_v1.2.md` dòng 3–4) theo định hướng GVHD và chuyển sang cơ chế văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare.
  - Theo D01 v1.2 (`BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md`, dòng 51, 62, 85–86) và `docs/KNOWN_LIMITATIONS.md` mục 12 (dòng 46–55): đến ngày 2026-12-10, **văn bản đồng ý có số, ngày, chữ ký, đóng dấu của Phòng khám Đa khoa Saigon Healthcare** (dự thảo tại `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`) và **email hướng dẫn của GVHD** vẫn chưa có trong `BaoCao/BaThanh/du_lieu/`.
  - **Không tuyên bố thẩm định HĐĐĐ và không ghi chữ ký chưa có:** Nghiên cứu chưa được Hội đồng Đạo đức nào thẩm định, chấp thuận hay miễn trừ; trong repo hiện cũng chưa có phiếu trả về hay bản cam kết có chữ ký của bác sĩ hay đơn vị phối hợp.
````
