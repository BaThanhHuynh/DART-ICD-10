# Báo cáo tuần DART-ICD-10 · 17/11–30/11/2026 · v1.1 (D10)

- **Người lập:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI; Bá Thành đọc và ký trước khi gửi.
- **Thay cho:** `20261116_WEEKLY_REPORT_v1.0.md` (kỳ 05/11–16/11; giữ nguyên). Kỳ này: hết Đợt B (17/11–26/11) và
  bốn ngày đầu sau Đợt B.
- **Quyết định và điểm lệch:** `20261125_DECISION_AND_DEVIATION_v1.2.md` (D01 v1.2, ký 27/11) và
  `20261130_DECISION_AND_DEVIATION_v1.3.md` (D01 v1.3, nháp). Báo cáo không chép số liệu; mọi con số dẫn về tệp nguồn.
- 🔴 Mọi nhãn và mọi cây là **tổng hợp**. Không có dữ liệu bệnh nhân, không có tuyên bố lâm sàng.

## 1. Tóm tắt

1. **WP8:** DEV-056 áp vào `analyze_pilot.py` (`fa52794`); logic test v1.2 còn 0 skip; pilot giả v0.5 sinh lại trên
   sổ mã v1.1 và tái lập được từng byte (D01 v1.3 QĐ26). Còn thiếu chữ ký Văn Hoàng trên rules v1.1.
2. **WP2:** registry v2.2 giữ khoá; bổ sung 9 abstract `legacy_seed` (PASS); PRISMA tách luồng nguồn (v1.1).
   Guideline v2.2 rà hình thức **FAIL** → v2.3 chưa nộp, nên B1 và DEV-058 còn chờ. reader_form v1.1 sẵn sàng cho B1.
3. **WP1:** khoanh được dòng làm γ phụ thuộc hash seed: `dart_icd_v2/simulation.py:146`. Ba họ tập không phụ thuộc
   hash. **Chưa vá mã**; câu hỏi 4 gửi GVHD kèm phát hiện này (D01 v1.3 QĐ27).
4. **WP5–WP6:** D07, D08 v1.0 của Văn Hoàng (26/11) phải rút lại (D01 v1.2 QĐ24) — chưa rút. Chưa có văn bản phòng
   khám; WP6 vẫn đóng.
5. **WP7 vẫn NO-GO / pending.**

## 2. Đã làm, theo người

| Người | Việc | Tệp / commit | Trạng thái |
|---|---|---|---|
| Minh Hiền | DEV-056: áp cổng kiểm vào `analyze_pilot.py` | `fa52794` (21/11) | Xong |
| Minh Hiền | Ký WP8 rules v1.1 (phụ trách thống kê) · D09 pre-pilot validation | `b22cdc6`, `1d41dcf` (25/11) | Xong |
| Minh Hiền | Rà hình thức guideline v2.2 | `1b1ebf9` (25/11) | Xong; kết quả FAIL → Trí Tâm làm v2.3 |
| Minh Hiền | reader_form v1.1 · logic test v1.2 · CHANGELOG 21/11 · pilot giả v0.5 | `91e14ec`, `3a389ee`, `e801405`, `0368782` (28/11) | **PASS** (D01 v1.3 QĐ26) |
| Trí Tâm | 9 abstract `legacy_seed` | `c5a07de` (25/11) | PASS |
| Trí Tâm | Số nhận diện từ registry khoá · PRISMA tách luồng nguồn (v1.1) | `c5c7cef`, `d6d3bf9` | Có tệp; v1.2 còn nợ |
| Trí Tâm | Ghi QĐ 16/11 vào CHANGELOG | `720ea4f` (25/11) | Cần sửa dòng DEV-055 (việc 3) |
| Trí Tâm | Báo cáo tuần 08 của Tâm, nhật ký giao nộp | `686dc62`, `0bc40c5`, `c805b20`, `45d58f4` | Xong |
| Văn Hoàng | Tải tệp lên qua web (22/11, 5 commit) · D07, D08 v1.0 + tóm tắt 26/11 | `21bf5ee`…`f331a90`; `3785169`, `dd4b0de`, `e7a3ba3`, `0410421` | Bốn commit 26/11 phải revert (QĐ24) — **chưa làm** |
| Bá Thành | Ký D01 v1.2 (QĐ17–QĐ25), duyệt B1 v1.0, hướng dẫn v1.4 | `7d6c5f8` (27/11) | Xong |
| Bá Thành | Skill dự án `dart-manifest`, `dart-pilot`; tắt plugin không dùng | `509d2d3`, `c29ed48` (29/11) | Xong |
| Bá Thành | Kiểm bài Minh Hiền · khoanh dòng hash seed · D01 v1.3 · D10 này · thư GVHD · hướng dẫn v1.5 | Tệp `20261130_*` | Nháp, chờ ký |
| Bá Thành | Gửi thư GVHD, thư phòng khám; lưu email GVHD | — | PENDING (chưa có bằng chứng gửi) |

## 3. Trễ và rủi ro

| Rủi ro | Ảnh hưởng | Xử lý |
|---|---|---|
| Trí Tâm, Văn Hoàng không nộp bài nào sau 27/11 | Guideline v2.3, baseline v1.7, PRISMA v1.2, revert, chữ ký WP8 đều trễ | Hạn mới ở mục 4 (D01 v1.3 QĐ28); nhắc qua Zalo |
| Guideline v2.3 chưa có | B1 (đọc kép) chưa mở; DEV-058 chưa ghi được | Hạn mới 02/12; B1 lùi về 08/12 |
| γ phụ thuộc hash seed | Thủ tục chọn γ chỉ tái lập dưới `PYTHONHASHSEED=0`; vá thì đổi dữ liệu | Chờ GVHD chọn (a) hay (b); không tự vá |
| Năm tệp 26/11 của Văn Hoàng còn ở `main` | Người đọc repo có thể lấy nhầm D07, D08 chưa duyệt | Văn Hoàng revert trước 02/12 |
| Chưa có văn bản phòng khám | WP6 đóng → WP7 không mở | Bá Thành gửi thư, lưu bằng chứng; không tự đặt ngày pilot |

## 4. Kế hoạch tới 08/12

Hạn dưới đây là **đề xuất** trong D01 v1.3 QĐ28, có hiệu lực khi Bá Thành ký.

| Người | Việc | Hạn |
|---|---|---|
| Bá Thành | Ký D01 v1.3 · gửi thư GVHD + thư phòng khám, lưu bằng chứng · ghi DEV-058 khi có v2.3 | 01/12 · 01/12 · khi có v2.3 |
| Minh Hiền | Rà guideline v2.3 · B1 người đọc B · rà bài Trí Tâm | 03/12 · 08/12 · khi Tâm nộp |
| Trí Tâm | Guideline v2.3 · sửa dòng CHANGELOG 16/11 · baseline v1.7 · PRISMA v1.2 · B1 người đọc A | 02/12 · 02/12 · 03/12 · 03/12 · 08/12 |
| Văn Hoàng | Revert bốn commit 26/11 · kiểm workbook ở HEAD · ký WP8 v1.1 · hồ sơ WP6 v1.2 · D07, D08 v1.1 | 02/12 · 02/12 · 02/12 · 03/12 · 04/12 |

Hướng dẫn chi tiết cho từng người: `20261130_NHAN_XET_<TÊN>_v1.5.md` cùng thư mục.

## 5. Cần GVHD quyết

Bốn câu ở D01 v1.1 mục 5, chưa có trả lời. Câu 4 (γ phụ thuộc hash seed) nay có thêm phát hiện ở D01 v1.3 QĐ27.
Thư soạn sẵn: `20261130_THU_GVHD_BON_CAU_HOI_v1.0.md`.
