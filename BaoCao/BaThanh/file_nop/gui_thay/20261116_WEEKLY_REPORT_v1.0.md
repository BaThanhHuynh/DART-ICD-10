# Báo cáo tuần DART-ICD-10 · 05/11–16/11/2026 · v1.0 (D10)

- **Người lập:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI; Bá Thành đọc và ký trước khi gửi.
- **Kỳ báo cáo:** Đợt A (05/11–12/11) và đầu Đợt B (13/11–16/11), theo lịch ở D01 v1.0 mục 6.
- **Quyết định và điểm lệch:** `20261116_DECISION_AND_DEVIATION_v1.1.md` (D01 v1.1). Báo cáo này không chép lại số
  liệu; mọi con số dẫn về tệp nguồn.
- 🔴 Mọi nhãn và mọi cây là **tổng hợp**. Không có dữ liệu bệnh nhân, không có tuyên bố lâm sàng.

## 1. Tóm tắt

1. **WP3:** kết luận giữ nguyên (HNCS là biến thể có điều kiện). Câu «Pareto-dominates CRSVP-3» đã hiệu đính có dòng
   DEV-052. Tag `v1.0-wp3-confirmatory` đã đẩy lên remote. Baseline v1.6 chưa đạt, trả lại.
2. **WP2:** registry v2.2 khoá (DEV-053); guideline v2.2 chốt ba quy tắc và một bảng mã (DEV-054). B1 mở khi Minh Hiền
   rà xong hình thức.
3. **WP8:** go/no-go v1.1 (DEV-055) — không đổi ngưỡng; G1b đọc trên bootstrap theo ca; thuật toán đọc viết đầy đủ.
   Phần kiểm validate còn lại giao Minh Hiền (DEV-056).
4. **WP5–WP6:** cấp DEV-050, DEV-051 cho Văn Hoàng. Chưa có hội đồng đạo đức tiếp nhận; thư hỏi chưa có bằng chứng gửi.
5. **WP7 vẫn NO-GO / pending.**

## 2. Đã làm, theo người

| Người | Việc | Tệp / commit | Trạng thái |
|---|---|---|---|
| Minh Hiền | A1 sửa dòng «chờ sổ mã» trong `analyze_pilot.py` | `9af7220` | Xong |
| Minh Hiền | A2 phiếu đọc mù hai người đọc + script kiểm | `293708c`, `20261108_WP2_READER_FORM_v1.0` | Xong |
| Minh Hiền | A3 thuật toán go/no-go + test logic | `a45b1ec`, `20261112_WP8_LOGIC_TEST_REPORT_v1.0.md` | Xong; 8 test còn FAIL → DEV-056 |
| Minh Hiền | A4 rà kappa 19/10, script kappa mới | `548361c`, `20261108_WP2_KAPPA_RA_SOAT_v1.0.md` | Xong |
| Trí Tâm | Registry v2 → v2.1 → v2.2, đối soát số, dedup | `20261113_WP2_MASTER_REGISTRY_v2.2.csv`, `…DEDUP_LOG_v1.2.csv` | Khoá 16/11 |
| Trí Tâm | Guideline v2.0 → v2.1 | `20261113_WP2_SCREENING_GUIDELINE_v2.1.md` | Thay bằng v2.2 |
| Trí Tâm | `DECISION_WP3` v2.1 + D06 v1.1 (bảng bảy chỉ số) | `20261113_DECISION_WP3_v2.1.md`, `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` | Duyệt 16/11 |
| Trí Tâm | Baseline v1.6 | `20261109_WP3B_BASELINE_REPORT_v1.6.md` | Trả sửa |
| Trí Tâm | Truy vấn IEEE, ghi hạn chế ACM | `3577b05`, `20261109_WP2_SEARCH_LOG_v1.0.csv` | Xong IEEE; ACM chờ thư viện |
| Văn Hoàng | `CODEBOOK_REVIEW`, sổ bất đồng, protocol v1.8, workbook_check v1.4 | `BaoCao/VanHoang/…/20261112_*` | Có tệp; cần sửa (D01 v1.1 QĐ14) |
| Văn Hoàng | Hồ sơ dữ liệu – đạo đức WP6 | `20261112_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.0.md` | Cần sửa |
| Bá Thành | QĐ10–QĐ15, DEV-050..DEV-056, WP8 v1.1, hiệu đính WP3, đẩy tag | D01 v1.1, `governance/DEVIATION_LOG.csv` | Xong phần mình |
| Bá Thành | Gửi thư HĐĐĐ, thư viện UTH, gói gán lại | — | PENDING (chưa có bằng chứng gửi) |

## 3. Trễ và rủi ro

| Rủi ro | Ảnh hưởng | Xử lý |
|---|---|---|
| Chưa có hội đồng đạo đức tiếp nhận | WP6 đóng → WP7 không mở | Gửi thư, lưu bằng chứng; không tự đặt ngày mở pilot |
| γ phụ thuộc hash seed (D01 v1.0 mục 3.1) | Thủ tục chọn γ không tái lập từ mã | Chờ GVHD chọn (a) hay (b) |
| ACM chưa có quyền truy cập | Thiếu một nguồn ở PRISMA | Hạn 23/11; quá hạn khai là hạn chế |
| Baseline v1.6 chạy trên cây git bẩn | Chưa chứng minh «cùng input» | v1.7 trên cây sạch, có fingerprint |
| Việc hẹn đến 12/11 xong muộn hoặc phải sửa | Đợt B bắt đầu chậm | Hạn mới ở mục 4 |

## 4. Kế hoạch tới 26/11 (hết Đợt B)

| Người | Việc | Hạn |
|---|---|---|
| Bá Thành | Gửi hai thư + gói gán lại, lưu bằng chứng · phân xử WP2 khi GVHD chốt · nhận ký WP8 v1.1 | 18/11 |
| Minh Hiền | Rà hình thức guideline v2.2 · DEV-056 cho 8 test FAIL · ký WP8 v1.1 · D09 | 18/11 · 23/11 · 26/11 |
| Trí Tâm | Tệp bổ sung abstract 9 `legacy_seed` · baseline v1.7 · B1 đọc kép · PRISMA mới | 20/11 · 20/11 · 26/11 |
| Văn Hoàng | Sửa `CODEBOOK_REVIEW`, hồ sơ WP6, register · ký WP8 v1.1 · D07, D08 | 20/11 · 23/11 · 26/11 |

Hướng dẫn chi tiết cho từng người: `20261116_NHAN_XET_<TÊN>_v1.0.md` cùng thư mục.

## 5. Cần GVHD quyết

Bốn câu ở D01 v1.1 mục 5 (người phân xử WP2 · 30 bài tập huấn · nguồn thay Scopus/WoS · γ phụ thuộc hash seed).
