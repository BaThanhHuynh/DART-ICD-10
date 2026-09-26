# Đối soát `governance/MANIFEST.csv` với cây làm việc — 26/09/2026

> Mục 6 của «việc còn treo» (`history/2026-09-26.md` §26.7): giải thích từng dòng lệch **trước
> khi** dựng lại manifest. Tệp này **không** dựng lại manifest; nó chỉ nói mỗi dòng lệch đến từ đâu.
> Người lập: Bá Thành (máy làm, 26/09). Nguồn: `generate_manifest.py --check` trên cây
> làm việc lúc HEAD = `df3adaa`, đối chiếu `git log -M --name-status ba952f9..HEAD` và mã băm
> từng bản của tệp trong lịch sử git.

## 1. Kết luận

**141 dòng lệch (110 thêm · 17 xoá · 14 đổi), dòng nào cũng truy được về
một commit hoặc một thay đổi chưa commit.** Không có dòng nào đổi byte mà không ai làm.

Nhận định «`experiments/analyze_pilot.py` đổi mà không ai giải thích» ở 23.6 và 26.7 là **sai**:
tệp này đổi ở `28a583a` của Minh Hiền (20/09, «đọc ngưỡng từ `WP8_THRESHOLDS.json` (DEV-015),
đọc 4 vế theo CI (DEV-014)»), vào `main` qua PR #7. Manifest vẫn ghi bản ở `ab0972e`.
`tests/test_analyze_pilot.py` đổi cùng commit đó, cộng một dòng Bá Thành sửa ở `d78f33b`
(21.7). `configs/pilot_analysis.json` đổi ở `d78f33b`: điền `retest_primary_annotator = "D01"` (21.4).

Chưa nên dựng lại ngay: còn năm việc phải xong trước, ở mục 3.

## 2. Tóm tắt theo nguồn gây lệch

Mỗi dòng tính cho nguồn gần nhất đã đụng vào tệp.

| Nguồn | Thêm | Xoá | Đổi |
|---|---:|---:|---:|
| `2b14e23` Trí Tâm, 24/09 (vào `main` qua merge `df3adaa`) | 79 | 17 | 4 |
| `d78f33b` Bá Thành, 23/09 | 17 | 0 | 2 |
| Chưa commit — việc phiên 23/09 và 26/09 | 6 | 0 | 6 |
| `28a583a` Minh Hiền, 20/09 (PR #7) | 7 | 0 | 1 |
| `3708990` tài khoản `hateyou2k7-cell`, 19/09 — tải lên qua web GitHub | 1 | 0 | 0 |
| Tệp bị `.gitignore` | 0 | 0 | 1 |
| **Tổng** | **110** | **17** | **14** |

## 3. Phải quyết trước khi dựng lại

**3.1 Commit phần đang dở trước.** 4 tệp mới và 8 tệp đang sửa chưa commit (các dòng «chưa
commit» ở bảng chi tiết). Dựng manifest lúc này là ghi mã băm của bản chưa commit.

**3.2 Chỉ dựng lại trên cây sạch.** `.gitignore`, ba tệp `docs/knowledge/` và `history/CHI_MUC.md`
có mã băm trong manifest **không khớp bất kỳ bản nào trong lịch sử git** (đã dò mọi commit trên
mọi nhánh). Giải thích hợp lý duy nhất: lượt dựng 19/09 (provenance ghi HEAD = `ba952f9`) chạy
khi các tệp này đang sửa dở, rồi chúng còn đổi tiếp trước khi vào `7c7c141`. Manifest như thế
không kiểm được từ git. Luật đề xuất: dựng lại **ngay sau commit, khi `git status` rỗng**, rồi
commit manifest + provenance trong commit kế tiếp.

**3.3 Tệp bị `.gitignore` nằm trong manifest.** `generate_manifest.py` băm mọi tệp trong cây,
kể cả `AGENTS.md` và `PHAN_CONG.md` (đều bị `.gitignore`). Hệ quả: (a) máy nào clone repo cũng
thấy hai dòng `removed`; (b) `AGENTS.md` đổi gần như mỗi phiên nên manifest không bao giờ khớp;
(c) manifest trên git lộ đường dẫn, kích thước và mã băm của hai tệp cố ý giữ ngoài git (không lộ
nội dung). `AGENTS.md` hiện toàn dòng CRLF (266/266) — ngoài git nên `.gitattributes` không
chuẩn hoá được. Đề xuất: sửa `generate_manifest.py` bỏ qua tệp git bỏ qua (`git check-ignore`).
Việc sửa mã này **chưa làm** — cần Bá Thành đồng ý, và nên ghi một dòng `DEVIATION_LOG`
nếu WP1 coi danh sách tệp của manifest là đã khoá.

**3.4 Một tệp bị xoá không có biên nhận.** `history/archive/20260918_SESSION_HISTORY_before_delegated_screening.md`
do Trí Tâm tạo ở `649b850` (18/09) và xoá ở `2b14e23` (24/09), không có trong hai tệp biên nhận
của Trí Tâm. Nội dung còn trong git (`git show 649b850:<đường dẫn>`). Hỏi Trí Tâm: xoá có chủ ý không.
16 tệp xoá/dời còn lại của `2b14e23` đều có trong biên nhận.

**3.5 Xác nhận người đứng sau `hateyou2k7-cell`.** Commit `3708990` («Add files via upload»,
19/09) thêm `BaoCao/VanHoang/file_nop/20260916_WP4_SO_MA_UNG_VIEN_v0.2.md`. Tài khoản này
có 8 commit trên các nhánh nhưng không mang tên thành viên nào. Văn Hoàng là người duy nhất
chưa có commit đứng tên, nên nhiều khả năng là Văn Hoàng — cần xác nhận, đừng tự điền.

**Không phải vấn đề, chỉ để khỏi hỏi lại:** 14 tệp `20260923_WP2_ACL_EXPORT_v0.4/Q*_records.json`
trùng byte với tệp v0.3 — phần lớn là `[]` (truy vấn không có kết quả, 3 byte), còn lại là cùng
kết quả giữa hai lần xuất. `experiments/decision_report.py` đổi ở `2b14e23` chỉ thêm một dòng in
phiên bản Python/NumPy (3 dòng thêm, không đổi phép tính).

## 4. Trình tự dựng lại đề xuất

1. Bá Thành commit phần 23–26/09 (3.1).
2. Quyết 3.3; nếu đồng ý thì sửa `generate_manifest.py` + test, commit riêng.
3. Trí Tâm trả lời 3.4; Bá Thành ghi 3.5.
4. `git status` rỗng → `python governance/generate_manifest.py` → `--check` phải báo khớp →
   commit `MANIFEST.csv` + `MANIFEST_PROVENANCE.json`, thông điệp dẫn tệp này.

## 5. Bảng chi tiết 141 dòng

| # | Loại | Đường dẫn | Giải thích |
|---:|---|---|---|
| 1 | added | `BaoCao/BaThanh/file_nop/20260923_BIEN_BAN_QUYET_DINH_v1.3.md` | Tệp mới của phiên 23–26/09, chưa commit |
| 2 | added | `BaoCao/BaThanh/file_nop/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` | Tệp mới của phiên 23–26/09, chưa commit |
| 3 | added | `BaoCao/MinhHien/du_lieu/20260920_WP8_KET_QUA_PILOT_GIA_v0.3.txt` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 4 | added | `BaoCao/MinhHien/du_lieu/20260920_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.2.md` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 5 | added | `BaoCao/MinhHien/du_lieu/20260920_WP8_POWER_OUTPUT_v1.0.txt` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 6 | added | `BaoCao/MinhHien/du_lieu/20260920_WP8_power_v1.0.py` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 7 | added | `BaoCao/MinhHien/file_nop/20260920_WP8_POWER_v1.0.md` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 8 | added | `BaoCao/MinhHien/file_nop/BAOCAO_MinhHien_2026-09-16.md` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 9 | added | `BaoCao/MinhHien/file_nop/BAOCAO_MinhHien_2026-09-19.md` | Thêm ở `28a583a` (Minh Hiền, 2026-09-20) |
| 10 | added | `BaoCao/TriTam/BAT_DAU.html` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 11 | added | `BaoCao/TriTam/README.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 12 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_BLIND_READING_30_v0.1.csv` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_BLIND_READING_30_v0.1.csv`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 13 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 14 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_PRISMA_PARTIAL_v0.4.json` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_PRISMA_PARTIAL_v0.4.json`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 15 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_RECORD_REGISTRY_v0.4.json` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_RECORD_REGISTRY_v0.4.json`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 16 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_REVIEW_INPUTS_v0.4.json` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_REVIEW_INPUTS_v0.4.json`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 17 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260919_WEEK01_VERIFICATION_v0.1.json` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260919_WEEK01_VERIFICATION_v0.1.json`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 18 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260919_WP2_SCREENING_BaThanh_v0.4.csv` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260919_WP2_SCREENING_BaThanh_v0.4.csv`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 19 | added | `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260919_WP2_SCREENING_TriTam_v0.4.csv` | Dời từ `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260919_WP2_SCREENING_TriTam_v0.4.csv`, byte giữ nguyên; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 20 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_CANDIDATE_v0.1.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 21 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_CANDIDATE_v0.1.patch` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 22 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_FULL_SUITE_CANDIDATE_v0.1.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 23 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_FULL_SUITE_CANDIDATE_v0.2.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 24 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_TESTS_BEFORE_v0.1.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 25 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_TESTS_CANDIDATE_v0.1.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 26 | added | `BaoCao/TriTam/du_lieu/20260922_DEV018_prepare_candidate_v0.1.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 27 | added | `BaoCao/TriTam/du_lieu/20260922_WP2_NHAN_XET_TriTam_001_006_v0.1.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 28 | added | `BaoCao/TriTam/du_lieu/20260922_WP2_NHAN_XET_TriTam_DINH_CHINH_v0.2.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 29 | added | `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 30 | added | `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 31 | added | `BaoCao/TriTam/du_lieu/20260923_GOVERNANCE_HISTORY_AUDIT_v0.1.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 32 | added | `BaoCao/TriTam/du_lieu/20260923_MinhHien_22_MA_REPLY.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 33 | added | `BaoCao/TriTam/du_lieu/20260923_RUNTIME_REPLAY_after.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 34 | added | `BaoCao/TriTam/du_lieu/20260923_RUNTIME_REPLAY_before.txt` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 35 | added | `BaoCao/TriTam/du_lieu/20260923_WEEK02_VERIFICATION_v0.1.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 36 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q01_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 37 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q02_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 38 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q03_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 39 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q04_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 40 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q05_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q05_records.json` |
| 41 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q06_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 42 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q07_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q07_records.json` |
| 43 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q08_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 44 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q09_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 45 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q10_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 46 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q11_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 47 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q12_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 48 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q13_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q05_records.json` |
| 49 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q14_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 50 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/Q15_records.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24); trùng byte với `BaoCao/TriTam/du_lieu/20260911_WP2_ACL_EXPORT_v0.3/Q12_records.json` |
| 51 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4/search_log.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 52 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_ACL_RECONCILIATION_v0.2.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 53 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_AUDIT_COMPLETION_RECEIPT_v0.1.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 54 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_AUDIT_HUMAN_CONFIRMATION_v0.1.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 55 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_BLIND_RESOLUTION_TriTam_v0.1.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 56 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_BLIND_RESPONSE_TriTam_v0.1.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 57 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_BLIND_SYNC_RECEIPT.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 58 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_EXCLUSION_AUDIT_v0.4.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 59 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_EXCLUSION_AUDIT_v0.5.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 60 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_INCLUDE_TIERS_v0.1.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 61 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_NOVELTY_MATRIX_DRAFT_v0.4.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 62 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_PREPARATION_RECEIPT_v0.1.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 63 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_PRISMA_PARTIAL_v0.6.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 64 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_PRISMA_PARTIAL_v0.7.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 65 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_PRISMA_PARTIAL_v0.8.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 66 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_PRISMA_PARTIAL_v0.9.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 67 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_RECORD_REGISTRY_v0.6.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 68 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_SCREENING_BaThanh_v0.6.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 69 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_SCREENING_TriTam_v0.10.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 70 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_SCREENING_TriTam_v0.11.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 71 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_SCREENING_TriTam_v0.8.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 72 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_SCREENING_TriTam_v0.9.csv` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 73 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_export_acl_v0.4.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 74 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_prepare_v0.8.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 75 | added | `BaoCao/TriTam/du_lieu/20260923_WP2_reconcile_acl_v0.6.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 76 | added | `BaoCao/TriTam/du_lieu/20260923_WP3B_REPORT_EVIDENCE_v1.2.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 77 | added | `BaoCao/TriTam/du_lieu/20260923_WP3B_report_v1.2.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 78 | added | `BaoCao/TriTam/du_lieu/20260923_week02_verify.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 79 | added | `BaoCao/TriTam/file_nop/20260922_DEV018_GOI_RA_SOAT_v0.1.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 80 | added | `BaoCao/TriTam/file_nop/20260923_WP2_HOI_HIEN_DOC_MU_DRAFT.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 81 | added | `BaoCao/TriTam/file_nop/20260923_WP2_RA_SOAT_30_DE_XUAT_v0.1.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 82 | added | `BaoCao/TriTam/file_nop/20260923_WP2_SEARCH_PROTOCOL_v1.2.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 83 | added | `BaoCao/TriTam/file_nop/20260923_WP3B_BASELINE_REPORT_v1.2.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 84 | added | `BaoCao/TriTam/file_nop/20260923_WP3B_DEV012_QUYET_DINH_v0.2.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 85 | added | `BaoCao/TriTam/file_nop/20260923_XAC_NHAN_BIEN_BAN_v1.1_TriTam.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 86 | added | `BaoCao/TriTam/file_nop/20260926_BAOCAO_TUAN02_TriTam_v1.0.md` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 87 | added | `BaoCao/VanHoang/du_lieu/20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv` | Dời từ `BaoCao/VanHoang/file_nop/WP4_CODEBOOK_v1.0.csv`, byte giữ nguyên |
| 88 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/README_TU_DIEN_DU_LIEU.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 89 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/adjudication.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 90 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/annotations.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 91 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/debrief.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 92 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/gia_tri_hop_le.json` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 93 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 94 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/plausibility.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 95 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/wp5_ngoai_so_ma.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 96 | added | `BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 97 | added | `BaoCao/VanHoang/du_lieu/20260923_WP4_SO_MA_UNG_VIEN_v0.3.csv` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 98 | added | `BaoCao/VanHoang/du_lieu/20260923_WP4_hop_nhat_so_ma_v0.3.py` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 99 | added | `BaoCao/VanHoang/du_lieu/20260926_WP4_SO_MA_UNG_VIEN_v0.4.csv` | Tệp mới của phiên 23–26/09, chưa commit |
| 100 | added | `BaoCao/VanHoang/file_nop/20260916_WP4_SO_MA_UNG_VIEN_v0.2.md` | Thêm ở `3708990` (tài khoản `hateyou2k7-cell`, 2026-09-19) |
| 101 | added | `BaoCao/VanHoang/file_nop/20260921_WP5_ANNOTATION_PROTOCOL_v1.2.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 102 | added | `BaoCao/VanHoang/file_nop/20260921_WP5_TRA_LOI_VH5_VH6_v1.0.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 103 | added | `BaoCao/VanHoang/file_nop/20260923_WP4_SO_MA_UNG_VIEN_v0.3.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 104 | added | `BaoCao/VanHoang/file_nop/20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23); đang sửa, chưa commit |
| 105 | added | `BaoCao/VanHoang/file_nop/BAOCAO_VanHoang_2026-09-21.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 106 | added | `history/2026-09-21.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23) |
| 107 | added | `history/2026-09-23.md` | Thêm ở `d78f33b` (Bá Thành, 2026-09-23); đang sửa, chưa commit |
| 108 | added | `history/2026-09-26.md` | Tệp mới của phiên 23–26/09, chưa commit |
| 109 | added | `tests/fixtures/dev018_deterministic_baseline.json` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 110 | added | `tests/test_randomized_u.py` | Thêm ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 111 | removed | `BaoCao/TriTam/du_lieu/.gitkeep` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 112 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_BLIND_READING_30_v0.1.csv` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_BLIND_READING_30_v0.1.csv` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 113 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 114 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_PRISMA_PARTIAL_v0.4.json` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_PRISMA_PARTIAL_v0.4.json` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 115 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_RECORD_REGISTRY_v0.4.json` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_RECORD_REGISTRY_v0.4.json` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 116 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_REVIEW_INPUTS_v0.4.json` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260917_WP2_REVIEW_INPUTS_v0.4.json` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 117 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260919_WEEK01_VERIFICATION_v0.1.json` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260919_WEEK01_VERIFICATION_v0.1.json` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 118 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260919_WP2_SCREENING_BaThanh_v0.4.csv` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260919_WP2_SCREENING_BaThanh_v0.4.csv` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 119 | removed | `BaoCao/TriTam/du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/20260919_WP2_SCREENING_TriTam_v0.4.csv` | Dời sang `BaoCao/TriTam/du_lieu/20260916_WP2_EXPORT_SNAPSHOT/20260919_WP2_SCREENING_TriTam_v0.4.csv` ở `2b14e23`; biên nhận `BaoCao/TriTam/du_lieu/20260923_EXPORT_SNAPSHOT_MOVE_RECEIPT.json` |
| 120 | removed | `BaoCao/TriTam/du_lieu/20260918_WP2_DELEGATED_AUTHOR_INPUT_v0.1.json` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 121 | removed | `BaoCao/TriTam/file_nop/.gitkeep` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 122 | removed | `BaoCao/TriTam/file_nop/20260909_WP2_BAOCAO_TriTam_v0.1.md` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 123 | removed | `BaoCao/TriTam/file_nop/20260910_WP2_SCREENING_REPORT_TriTam_v0.2.md` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 124 | removed | `BaoCao/TriTam/file_nop/20260912_WP2_BAOCAO_TriTam_v0.3.md` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 125 | removed | `BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.0.md` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 126 | removed | `BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.1.md` | Xoá ở `2b14e23` (Trí Tâm, 2026-09-24); có trong biên nhận `BaoCao/TriTam/du_lieu/20260923_CLEANUP_REMOVED_FILES.json` |
| 127 | removed | `history/archive/20260918_SESSION_HISTORY_before_delegated_screening.md` | ⚠ Xoá ở `2b14e23` (Trí Tâm, 2026-09-24), **không có biên nhận** — xem mục 3.4 |
| 128 | changed | `.gitignore` | ⚠ Manifest ghi **một bản trung gian chưa từng commit** — xem mục 3.2; sau đó sửa ở `7c7c141` (Bá Thành, 2026-09-19), `2b14e23` (Trí Tâm, 2026-09-24) |
| 129 | changed | `AGENTS.md` | ⚠ Tệp bị `.gitignore`, git không giữ lịch sử; các phiên 19–26/09 sửa — xem mục 3.3 |
| 130 | changed | `BaoCao/TriTam/du_lieu/20260917_WP2_reconcile_v0.4.py` | Manifest ghi bản ở `649b850`; sau đó sửa ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 131 | changed | `BaoCao/TriTam/du_lieu/20260919_WEEK01_verify_v0.1.py` | Manifest ghi bản ở `649b850`; sau đó sửa ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 132 | changed | `CHANGELOG.md` | Manifest ghi bản ở `ba952f9`; đang sửa, chưa commit |
| 133 | changed | `configs/pilot_analysis.json` | Manifest ghi bản ở `e30a231`; sau đó sửa ở `d78f33b` (Bá Thành, 2026-09-23) |
| 134 | changed | `docs/knowledge/chi_muc.md` | ⚠ Manifest ghi **một bản trung gian chưa từng commit** — xem mục 3.2; sau đó sửa ở `7c7c141` (Bá Thành, 2026-09-19), `d78f33b` (Bá Thành, 2026-09-23); đang sửa, chưa commit |
| 135 | changed | `docs/knowledge/trang_thai_wp.md` | ⚠ Manifest ghi **một bản trung gian chưa từng commit** — xem mục 3.2; sau đó sửa ở `7c7c141` (Bá Thành, 2026-09-19), `d78f33b` (Bá Thành, 2026-09-23); đang sửa, chưa commit |
| 136 | changed | `docs/knowledge/tri_thuc_bay.md` | ⚠ Manifest ghi **một bản trung gian chưa từng commit** — xem mục 3.2; sau đó sửa ở `7c7c141` (Bá Thành, 2026-09-19), `d78f33b` (Bá Thành, 2026-09-23); đang sửa, chưa commit |
| 137 | changed | `experiments/analyze_pilot.py` | Manifest ghi bản ở `ab0972e`; sau đó sửa ở `28a583a` (Minh Hiền, 2026-09-20) |
| 138 | changed | `experiments/decision_report.py` | Manifest ghi bản ở `6427a63`; sau đó sửa ở `2b14e23` (Trí Tâm, 2026-09-24) |
| 139 | changed | `governance/DEVIATION_LOG.csv` | Manifest ghi bản ở `ba952f9`; đang sửa, chưa commit |
| 140 | changed | `history/CHI_MUC.md` | ⚠ Manifest ghi **một bản trung gian chưa từng commit** — xem mục 3.2; sau đó sửa ở `7c7c141` (Bá Thành, 2026-09-19), `d78f33b` (Bá Thành, 2026-09-23); đang sửa, chưa commit |
| 141 | changed | `tests/test_analyze_pilot.py` | Manifest ghi bản ở `e30a231`; sau đó sửa ở `28a583a` (Minh Hiền, 2026-09-20), `d78f33b` (Bá Thành, 2026-09-23) |
