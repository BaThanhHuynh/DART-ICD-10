# WP8 — Biên bản quyết định của trưởng nhóm (v1.0)

- **Ngày:** 2026-09-11
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Trạng thái dữ liệu:** chưa có bất kỳ ca pilot nào. Mọi quyết định dưới đây được đưa ra
  **trước** khi nhìn thấy dữ liệu.
- **Người soạn:** trợ lý AI, theo xác nhận trực tiếp của Bá Thành ngày 2026-09-11.

Tài liệu này ghi lại bằng tên người quyết những điều trước đây chỉ được thuật lại trong tệp
của Minh Hiền.

---

## 1. Xác nhận quyết định ngày 2026-09-10 (gỡ chặn SAP v1.0)

Xác nhận đúng như ghi trong
`BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` và
`configs/pilot_analysis.json`:

| Mục | Quyết định |
|---|---|
| `M11` | **Phương án A.** Giữ `N_tr` = 20; phân vị 90 của JSD chỉ là chỉ số mô tả phụ, không là điều kiện GO |
| Q1 | Panel 3 bác sĩ cố định → Fleiss κ |
| Q2 | 20 ca test–retest lấy **trong** 100 ca pilot, chọn theo quy tắc khoá trước (seed 20260909), danh sách sinh ra sau vòng 1 |
| Q3 | Bản chính tính `INSUFFICIENT_INFORMATION` như một hạng mục riêng; bản loại trừ chỉ là phân tích độ nhạy |
| Q4 | Một bác sĩ chính gán lại 20 ca; đơn vị là ca |
| Q5 | Báo cáo thêm JSD trung bình; Spearman giữ hệ số gộp |

## 2. Quyết định mới ngày 2026-09-11

| # | Quyết định | Ghi nhận |
|---|---|---|
| 1 | Sửa dòng G1 của go/no-go: bỏ vế «phân vị 90 ≤ 0,25» cho khớp SAP v1.0 | DEV-010 |
| 2 | Khoảng cách test–retest **≥ 14 ngày**, theo hướng dẫn 31/07 dòng 345 (bản khoá cũ ghi 7 ngày) | DEV-011 · SAP `M13` bước 4 |
| 3 | **Duyệt DEV-008** có điều kiện: các comparator CP được đọc theo quy tắc §4.3 của `20260911_WP8_H4_WP3B_REVIEW_v0.1.md` và không bao giờ vào G2. Trí Tâm được chạy lưới 200 seed | DEV-008 |
| 4 | **Duyệt DEV-009** (chặn đầu vào sai của `decision_report.py`) | DEV-009 |
| 5 | Bổ sung DEV-007 vào nhật ký (đã mô tả ở CHANGELOG v2.1.1 nhưng chưa từng ghi) | DEV-007 |
| 6 | **Duyệt DEV-001 đến DEV-007** | `DEVIATION_LOG.csv` |
| 7 | **Chốt 3 bài sàng lọc lệch theo quyết định của Bá Thành:** WP2-015 giữ để đọc toàn văn; WP2-018 và WP2-019 loại khỏi ma trận chính, có thể trích làm tài liệu nền. Kết quả sàng lọc: 18 giữ, 2 loại | `BaoCao/TriTam/du_lieu/20260911_WP2_SCREENING_CONSENSUS_v1.0.csv` · ma trận `20260911_WP2_NOVELTY_MATRIX_v0.2.csv` |

**Về mục 7.** Phiếu của Bá Thành ở WP2-015 và WP2-017 từng còn chuỗi `[cite: 1, 2]` — dấu vết
văn bản do công cụ AI sinh ra. Hướng dẫn sàng lọc cấm coi việc hai người cùng đồng ý với nhận xét
của trợ lý là hai lượt đọc độc lập. Ngày 11/09/2026, Bá Thành đã tự xoá chuỗi này ở cả hai dòng
và xác nhận phiếu là của mình. Điều kiện trên đã thoả: tỷ lệ khớp 17/20 được báo cáo như độ đồng
thuận giữa hai người đọc độc lập.

## 3. Còn mở — chưa quyết trong biên bản này

| Việc | Chờ ai |
|---|---|
| Trí Tâm xác nhận bảng chốt sàng lọc | Trí Tâm |
| Đọc toàn văn 18 bài giữ lại; sau đó mới nâng gap statement lên v1.0 | Trí Tâm · Bá Thành |
| Export trực tiếp từ 7 cơ sở dữ liệu (log vẫn ghi `not_run_directly`) | Trí Tâm |
| Workbook v1.1 và annotation protocol v1.1: `ARTIFACT_STATUS.csv` ghi `complete` nhưng không có tệp trong repo | Bá Thành · Văn Hoàng |
| VH-1, VH-3, VH-5 và cỡ sổ mã | Văn Hoàng |
