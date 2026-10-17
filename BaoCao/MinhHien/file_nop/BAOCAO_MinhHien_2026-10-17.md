# Báo cáo Minh Hiền — 2026-10-17

- **Kỳ:** 27/09 → 17/10. Gộp ba tuần: kỳ 03/10 và 10/10 tôi không nộp báo cáo (mục 3, mục 5).
- **Đầu vào của kỳ:** biên bản v1.5 và bản gửi Minh Hiền v1.0 của Bá Thành (29/09) · biên bản v1.6
  (12/10) · bản gửi v1.1 `BaoCao/BaThanh/file_nop/20261013_GUI_MINH_HIEN_v1.1.docx` (đề ngày 13/10,
  tôi nhận lúc 22h ngày 13/10, sau khi đã đọc mù xong) · biên bản v1.7, v1.8 (16/10) · commit của Trí Tâm: PR #11
  (`8df0e62`, 04/10), PR #13–#18 (06/10), 7 commit thẳng `main` 14–16/10 (`1efeada` … `490df59`) ·
  commit `4815ab0` của Bá Thành (16/10, DEV-042), có đổi mã WP8 của tôi
- **Cách rà:** một agent chỉ đọc đối chiếu `git log 9e4e160..4815ab0`, các tệp trong repo, bốn phiếu
  góp ý tôi gửi Tâm (tệp .docx ngoài repo) và bản gửi v1.1, rồi chạy lại test và các phép kiểm ở
  mục 2. Tôi tự chạy lại test WP8 (165 OK) và `git bundle verify` (okay).

## 1. Đã làm

| # | Việc | Nguồn | Sản phẩm |
|---|---|---|---|
| 1 | **Entropy `q_vote` (QĐ8)**, commit riêng `61ededd`, 9 test. Đúng định nghĩa đã duyệt: tỉ lệ phiếu vòng 1 cho từng nhãn, `INSUFFICIENT` là một nhãn, phiếu không có mã chính (VH-6) không tính, log₂. Ca không có phiếu vòng 1 nào có nhãn thì không có `q_vote`, đếm riêng, không tính là 0. Trên `pilot_gia_v0.3`: 99 ca, trung vị 0,918; ca C005 đếm riêng | biên bản v1.5 QĐ8 (đề xuất §6 mục 3 báo cáo 26/09) | `experiments/analyze_pilot.py::q_vote_entropy` |
| 2 | **`--retest-list` bắt buộc trên dữ liệu thật (QĐ4)**, commit `547810b`, 7 test, dòng **DEV-023** cùng commit. Thư mục chỉ được coi là dữ liệu giả khi có tệp đánh dấu `DU_LIEU_GIA.txt` (bộ sinh tự ghi); thiếu tệp là dữ liệu thật, và dữ liệu thật có vòng 2 mà thiếu danh sách M13 thì **dừng**. Thêm tệp đánh dấu vào `pilot_gia_v0.3`, các CSV không đổi | biên bản v1.5 QĐ4 (đề xuất §6 mục 2 báo cáo 26/09) | `analyze_pilot.py` · `experiments/make_fake_pilot.py` · `governance/DEVIATION_LOG.csv` · `du_lieu/pilot_gia_v0.3/DU_LIEU_GIA.txt` |
| 3 | **Cách xử G5b (QĐ5) vào khung báo cáo**, commit `b07be14`, 3 test: luôn in cách xử đã khoá trước (giữ 20 ca; G5b xám thì giữ `q_sup` làm phân tích phụ); lượt nào G5b xám thì in thêm «áp đúng cách xử». Chạy lại demo | biên bản v1.5 QĐ5 | `du_lieu/20261002_WP8_KET_QUA_PILOT_GIA_v0.5.txt` · `du_lieu/20261002_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.4.md` |
| 4 | Tôi gộp ba commit qua **PR #12** (`331b3bb`, 02/10), trước lượt rà. Lượt rà kỹ thuật 04/10 (phiên của Bá Thành) không thấy lỗi; **DEV-023 ký 12/10**. Bản gửi v1.1: ba việc mã «đúng hạn, sạch, không phải sửa» | `history/2026-10-04.md` mục 4.3 · biên bản v1.6 QĐ1 | — |
| 5 | **Phiếu bổ sung tuần 03** (`PhieuGopY_20261002_TriTam_Tuan03_BoSung.docx`, 02/10): cập nhật phiếu 25/09 theo biên bản v1.4, v1.5 (QĐ1, QĐ2, QĐ10), Tâm đọc kèm biên bản v1.5; yêu cầu tách PR phần WP2 khỏi chuỗi mã DEV-018 (tôi duyệt WP2, Bá Thành duyệt DEV-018); thêm luật: bài nào phiếu đã nêu tên kèm nhận xét của Tâm thì báo riêng, không vào kappa | bản gửi v1.0 mục 3 (hạn 30/09) | phiếu ngoài repo |
| 6 | **Phiếu tuần 04** (`PhieuGopY_20261004_TriTam_Tuan04.docx`, 04/10, hạn 10/10): rà PR #11 và nhánh `tritam/week03-report` chưa gộp; chốt bộ kappa **20 bài** — 10 bài báo riêng (3 bài Tâm đã xem trước, 7 bài các phiếu đã nêu tên), Tâm ghi danh sách trước khi nhận phản hồi của tôi | phiếu tuần 03 việc 3.8 (duyệt PR WP2) | phiếu ngoài repo · `BaoCao/TriTam/du_lieu/20261005_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.0.json` |
| 7 | **Phiếu tuần 05** (`PhieuGopY_20261013_TriTam_Tuan05.docx`, 13/10, hạn 17/10): rà 6 PR #13–#18; **rút quy tắc «mỗi chủ đề một nhánh, một PR»** — Tâm commit thẳng `main`, mỗi commit một chủ đề, test xanh trước khi push, đổi mã hay `results/` phải có Bá Thành đồng ý trước; giao 5.1–5.6, trong đó 5.2 Tâm tự đọc lại 48 bài mẫu audit, 5.5 sao lưu 9 nhánh `week03-*` | PR #13–#18 vào `main` 06/10 · DEV-020 | phiếu ngoài repo |
| 8 | **Đọc mù 30 bài** (người đọc thứ hai, §3.4 A2), 13/10, trên `BaoCao/TriTam/du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv` (chỉ tiêu đề và tóm tắt). `ai_assist = extraction`: AI dịch và tóm tắt, không gợi ý giữ/loại. 4/30 bài tôi ghi `da_tiep_xuc = có`. Gửi Tâm qua Zalo tối 13/10; Tâm xác nhận nhận 14/10. Tâm tính kappa 16/10: n = 20, κ ba nhãn không trọng số = **0,19**, còn **3 bất đồng**. Tôi đọc mù mà không mở tệp sàng lọc v0.13/v0.14 của Tâm. Bản v1.1 dặn đọc mù trước khi mở dữ liệu PR #16; tôi nhận bản v1.1 lúc 22h 13/10, khi đã đọc xong | phiếu tuần 03 việc 3.5 · phiếu tuần 04 việc 4.3 | `du_lieu/20261013_WP2_DOC_MU_30_MinhHien.xlsx` (đưa vào repo cùng báo cáo này, theo `history/2026-10-15.md:34`) · biên nhận `BaoCao/TriTam/file_nop/20261014_NHAT_KY_GUI_TUAN05_v1.0.md:14` · kappa `BaoCao/TriTam/du_lieu/20261016_WP2_BLIND_FOLLOWUP_v1.0.json` |
| 9 | **Kiểm gói sao lưu 5.5** của Tâm (17/10, commit `94bd332`): **đạt**, chi tiết ở mục 2. Đồng ý xoá 9 nhánh `origin/tritam/week03-*` và 6 nhánh `week04-*` (đã nằm trọn trong `main`). Lỗi nhỏ: README dòng 5 còn ghi «Chưa commit/push bản sao lưu» | phiếu tuần 05 việc 5.5 · biên bản v1.7 QĐ2 | `BaoCao/TriTam/du_lieu/20261014_LUU_TRU_NHANH_WEEK03/` |
| 10 | **Phiếu tuần 06** (`PhieuGopY_20261017_TriTam_Tuan06.docx`, 17/10, hạn 24/10): ghi thành quyết định cách xử 66 dòng audit — **hướng (a)** của bản v1.1, kèm giới hạn ở mục 4; chuyển cho Tâm: `test_6` chỉ so `3.13` (biên bản v1.6 QĐ2, ghi chú) · R4, R5 cho báo cáo WP3B v1.5 (biên bản v1.7 QĐ1, `BaoCao/BaThanh/file_nop/20261015_WP3B_RA_SOAT_BAO_CAO_V1.4_v1.0.md`) · báo cáo kappa kèm khoảng tin cậy và bảng đếm ghi nhãn trục; Tâm tự kiểm trang và tự gõ `verified_by` ở 6 dòng ma trận v0.8 (AI đã điền hộ theo uỷ quyền) | bản gửi v1.1 mục 2–3 | phiếu ngoài repo |

## 2. Cách kiểm chứng

```bash
.venv/Scripts/python.exe -B -m unittest discover -s tests
.venv/Scripts/python.exe -B -m unittest discover -s tests -p test_analyze_pilot.py
git diff --stat b07be14 4815ab0 -- experiments/analyze_pilot.py
git bundle verify BaoCao/TriTam/du_lieu/20261014_LUU_TRU_NHANH_WEEK03/WEEK03_HISTORY_v1.0.bundle
git ls-remote origin 'refs/heads/tritam/*'
sha256sum BaoCao/TriTam/du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv
```

Kết quả thật, dán từ output (17/10, `main` = `4815ab0`, `.venv` Python 3.10.6, numpy 2.2.6):

- **Suite:** `Ran 264 tests` · `OK (skipped=1)`. Bài bỏ qua là `test_6_frozen_snapshot_on_matching_runtime`
  (`tests/test_randomized_u.py`): `Frozen snapshot requires Python/NumPy/hashseed ('3.13.0', '2.5.3',
  '0'); got ('3.10.6', '2.2.6', None)`. Tệp của tôi: `Ran 165 tests` · `OK` (164 → 165, một test Bá
  Thành thêm 16/10). Tại `b07be14` (bản `git archive`): `Ran 164 tests` · `OK` (145 → 164, tức thêm
  9, 7 và 3). Môi trường chuẩn QĐ2 (Python 3.13 + numpy 2.5.3, `PYTHONHASHSEED=0`) **không có trên
  máy này**.
- **`q_vote` trên dữ liệu giả** (`20261002_..._v0.5.txt` dòng 27–28): `entropy q_vote, vong 1, full
  99 ca: min 0.000  trung vi 0.918  TB 0.735  max 1.585` · `1 ca khong co phieu vong 1 nao co nhan
  (VH-6): khong co q_vote, dem rieng, khong tinh 0`. Ca đó là C005: cả ba phiếu vòng 1 để trống mã
  chính và không `INSUFFICIENT` (`pilot_gia_v0.3/annotations.csv`).
- **`analyze_pilot.py` không đổi từ `b07be14`:** `git diff --stat` rỗng. `4815ab0` đổi
  `make_fake_pilot.py`, `tests/test_analyze_pilot.py`, `configs/pilot_analysis.json`, thêm
  `du_lieu/pilot_gia_v0.4/` và demo `20261016_*` v0.6/v0.5.
- **Gói 5.5:** 12/12 tệp: `git hash-object --no-filters` của bản sao bằng blob gốc ở
  `965596d`/`738f675`. `git bundle verify`: `is okay`, cần commit nền `1993230` — đã là tổ tiên của
  `main`. `git ls-remote`: 9 tip `week03-*` trùng bảng README (8 tip là tổ tiên `main`,
  `week03-report` nằm trong bundle); 6 tip `week04-*` đều là tổ tiên `main`.
- **Đọc mù:** SHA-256 tệp nguồn `d9666ee6…` bằng hash Tâm đã ghi
  (`20260917_WEEK01_VERIFICATION_v0.2.json:70`, `20261005_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.0.json:44`).
  xlsx `c7c7b82a…`: 30/30 dòng có quyết định và lý do, `ngay_doc` = 2026-10-13 và `ai_assist =
  extraction` ở cả 30 dòng. Bốn bài `da_tiep_xuc = có` đều nằm trong 10 bài đã loại khỏi kappa.
- **Kappa của Tâm, tính lại từ bảng đếm trong JSON:** `P_o` = 6/20 = 0,30, `P_e` = 0,135,
  κ = (0,30 − 0,135)/(1 − 0,135) = **0,1908** — khớp `0.1907514…`.
- **Cận trên audit 0/48 của Tâm** (PRISMA v0.13): `1 − 0,025^(1/48)` = **0,0740** — khớp.
- **Hai chỗ sót:** `configs/pilot_analysis.json:66–67` có `codebook_size: 15` nhưng chú thích còn
  `"A7. Tu WP4, CHUA CHOT - cho Van Hoang"`, trong khi `WP4_CODEBOOK_v1.0` khoá 15 mã ngày 16/10
  (DEV-033; v1.1 thay thế, vẫn 15 mã). DEV-015 `applied_on` còn `code change pending Minh Hien`, trong
  khi mã đọc `WP8_THRESHOLDS.json` và test đối chiếu tài liệu đã có từ `28a583a` (20/09).

## 3. Chưa làm được

| Việc | Vì sao | Ai |
|---|---|---|
| **Báo cáo kỳ 03/10 và 10/10** | Không viết. Từ 02/10 tới 13/10 `BaoCao/MinhHien/` không có tệp mới (bản gửi v1.1 mục 1). Báo cáo này phủ khoảng đó | tôi |
| **Quyền truy cập Scopus, WoS, IEEE, ACM qua UTH** — WP2 vẫn 3/7 nguồn; kèm toàn văn WP2-334 (trang ACS trả 403 ngày 05/10) | **Vướng** ở khâu xin quyền qua UTH; tôi chưa tự giải quyết được. Protocol WP2 v1.4 dòng 40: bốn nguồn để `null`, quyền qua UTH chưa được xác nhận. Nhờ Bá Thành xem xét (gửi cùng các phiếu ngày 17/10) | tôi → nhờ Bá Thành |
| **Biên nhận duyệt PR #11 trên GitHub** | Không có. Phần rà PR #11 nằm trong phiếu tuần 04, phần rà PR #13–#18 trong phiếu tuần 05 — đều ngoài repo, Bá Thành chưa có bản | tôi |
| **Gửi Bá Thành phiếu tuần 04** để đối chiếu (bản gửi v1.1 mục 2), cả phiếu tuần 05 | Chưa gửi | tôi |
| **Giải 3 bất đồng đọc mù** | Chưa. Giải trực tiếp giữa Tâm và tôi, không qua AI; phiếu tuần 06 việc 6.2 (19–20/10). Nhật ký gửi tuần 05 dòng 15: Tâm chưa gửi | tôi · Tâm |
| **Hướng (b) cho audit** (mẫu mới cho người chưa thấy lý do AI đọc) | Tuần 06 chỉ làm (a); 18 bài có chủ đích giao Tâm (việc 6.6) | tôi · Bá Thành |
| **Rà diff DEV-042** — Bá Thành sửa bộ sinh, test và cấu hình của tôi trong `4815ab0` | Chờ anh ấy gửi diff (biên bản v1.8 dòng 65–68). Test xanh, nhưng người viết mã chưa xem | Bá Thành gửi → tôi rà |
| **Hai chỗ sót** ở mục 2 (`_codebook_size`, DEV-015 `applied_on`) | `governance/` không thuộc quyền ghi của tôi; cấu hình đang trong lượt đổi DEV-042 — báo khi rà diff | Bá Thành |
| Chạy test trên môi trường chuẩn QĐ2 | Máy này không có Python 3.13 / `.venv313` | tôi |
| `test_6`, R4/R5, báo cáo kappa kèm khoảng tin cậy | Việc của Tâm, giao ở phiếu tuần 06 (6.3, 6.4, 6.4b) | Tâm |

## 4. Giả định đã dùng

- **Dữ liệu giả nhận bằng tệp đánh dấu, không bằng tên thư mục.** Thiếu `DU_LIEU_GIA.txt` là dữ liệu
  thật, tức hướng an toàn. Lỗ hổng duy nhất (chép tệp đánh dấu vào thư mục thật) đã ghi trong
  `impact` của DEV-023; báo cáo in loại dữ liệu ở đầu để nó lộ ra.
- **`ai_assist = extraction` vẫn là lượt đọc độc lập** theo §3.4 A2: AI chỉ dịch và tóm tắt, không
  gợi ý giữ/loại. Tâm khai cùng mức hỗ trợ (`TriTam_assistance_declaration` trong JSON). Kappa vì vậy
  đo hai người đọc có cùng mức hỗ trợ AI, không phải hai người đọc không dùng AI.
- **Hướng (a) cho 66 dòng audit, kèm giới hạn:** Tâm đã thấy lý do Claude cũ trước khi đọc lại, nên
  lượt này không độc lập; cận trên 7,4 % chỉ mô tả lượt đọc lại của Tâm. Phiếu tuần 06 yêu cầu ghi
  giới hạn này trong PRISMA.
- **Tâm làm thẳng trên `main` từ 13/10;** tôi rà phần WP2 trên lịch sử `main` sau khi Tâm push, Bá
  Thành rà WP3B. Bù lại: Tâm chỉ sửa trong `BaoCao/TriTam/`, mã và `results/` chỉ đổi khi Bá Thành
  đồng ý trước bằng văn bản.
- **Python 3.10.6 đủ cho phần WP8 kiểm ở đây:** không bài nào trong 165 bài của
  `test_analyze_pilot.py` bị bỏ qua theo runtime. Kiểm trùng từng bit (`test_6`) thì chỉ có nghĩa
  trên môi trường QĐ2.

## 5. Kết quả âm / điều không như mong đợi

- **Ba tuần không có báo cáo, và phiếu không tới tay trưởng nhóm.** Kỳ 03/10 và 10/10 tôi không nộp.
  Bá Thành không có bản phiếu tuần 04 nên phải dựng lại việc tuần 04 của Tâm từ tệp của Tâm
  (`history/2026-10-13_phan2.md` mục 13.14).
- **Phiếu điều phối ra muộn hai lần.** Phiếu bổ sung tuần 03 hạn 30/09 (Bá Thành đặt hạn vì Tâm làm PR
  vá DEV-018 dựa vào phiếu), ra 02/10. Phiếu tuần 05 ra 13/10, sau hạn tuần 04 (10/10) ba ngày; tuần
  05 của Tâm chỉ còn năm ngày. Cả hai phiếu tự ghi lỗi thuộc người soạn.
- **Quy tắc nhánh/PR do phiếu của tôi đặt, rồi tôi rút.** Ba phiếu 25/09, 02/10, 04/10 đòi «mỗi chủ
  đề một nhánh, một PR»; kế hoạch nhóm không có. Rút ngày 13/10. Bá Thành chưa biết: bản gửi v1.1 còn
  đề nghị «PR phần WP2 chỉ gộp sau khi Minh Hiền duyệt», ngược với quyết định đó.
- **Phiếu tuần 05 ghi sai DEV-018 «còn chờ nghiệm thu»**, trong khi biên bản v1.6 QĐ2 đã nghiệm thu
  ngày 12/10. Tâm tự chỉ ra (nhật ký gửi tuần 05 dòng 33); phiếu tuần 06 nhận lỗi.
- **`test_6` qua tay tôi chậm.** Nhật ký 04/10 (mục 4.2 ý 1) và biên bản v1.6 (12/10) đều ghi việc
  này đi «qua Minh Hiền»; phiếu tuần 05 còn gọi lượt bỏ qua là «đúng thiết kế». Tôi chuyển cho Tâm ở
  phiếu tuần 06 (17/10).
- **Lượt đọc mù của tôi không mù hoàn toàn.** Phiếu tuần 03 (25/09) của tôi trích nhận xét của Tâm về
  một số bài trong bộ 30, nên 7 bài phải báo riêng ngoài kappa (cùng 3 bài Tâm xem trước). Phiếu
  02/10 và 04/10, soạn với trợ lý AI từ tệp sàng lọc của Tâm, còn ghi số đếm tổng câu trả lời đọc mù
  của Tâm, trước khi tôi đọc. Đối chiếu mã bài trong bốn phiếu với danh sách 20 bài: không phiếu nào
  nêu câu trả lời của Tâm cho từng bài trong 20 bài tính kappa, nhưng tôi đã biết trước Tâm để trống
  nhiều bài. Tôi không mở tệp sàng lọc v0.13/v0.14 trước khi đọc. Báo cáo kappa của Tâm (việc 6.3) cần
  nêu điểm này.
- **κ = 0,19 thấp, chủ yếu do cách dùng nhãn «chưa chắc».** Tâm dùng nó ở 11/20 bài, tôi ở 0/20.
  Trên 9 bài cả hai cùng quyết giữ hay loại: khớp 6, lệch 3. Sau khi thấy phiếu của tôi, Tâm chốt 11
  bài «chưa chắc» thành giữ; phần này đã tách riêng, không vào kappa gốc.

## 6. Đề xuất việc tiếp theo

1. **Giải 3 bất đồng với Tâm, trực tiếp, không qua AI** (phiếu tuần 06 việc 6.2, 19–20/10): mỗi bài
   ghi hai câu trả lời gốc, điều đã trao đổi, quyết định cuối, ai quyết, ngày. Kappa gốc giữ nguyên.
2. **Báo Tâm và Bá Thành giới hạn lượt đọc của tôi** (mục 5), như bản gửi v1.1 mục 2 yêu cầu. Đoạn
   giới hạn đã ghi nguyên văn trong phiếu tuần 06 (việc 6.3) để Tâm đưa vào báo cáo kappa; gửi Bá Thành
   cùng các phiếu.
3. **Quyền truy cập 4 nguồn WP2 qua UTH: đang vướng, nhờ Bá Thành xem xét.** Khi có quyền thì lấy
   luôn toàn văn WP2-334 và báo Tâm chạy truy vấn ở bốn nguồn còn thiếu. Chưa có quyền thì WP2 chưa
   đóng được.
4. **Gửi Bá Thành phiếu tuần 04, 05, 06**, kèm một dòng: từ 13/10 Tâm làm thẳng trên `main`, tôi rà
   WP2 trên lịch sử `main`, nên đề nghị «PR WP2 chỉ gộp sau khi Minh Hiền duyệt» cần anh ấy quyết lại.
   Hỏi anh ấy về hướng (b) cho audit.
5. **Rà diff DEV-042 khi Bá Thành gửi**, báo luôn hai chỗ sót ở mục 2.
6. **WP8: không còn việc tới khi có dữ liệu pilot thật** (`history/2026-10-14.md:58`: quy tắc
   go/no-go đã khoá v1.0). Khi có dữ liệu thì chạy `analyze_pilot.py` kèm `--retest-list` (DEV-023).

---

**Dữ liệu nộp kèm** (§4.1): SAP `20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` ·
`experiments/analyze_pilot.py` · kết quả chạy trên dữ liệu giả
`du_lieu/20261002_WP8_KET_QUA_PILOT_GIA_v0.5.txt` và khung
`du_lieu/20261002_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.4.md` (bản `20261016_*` v0.6/v0.5 do Bá Thành chạy
theo DEV-042, tôi chưa rà) · phiếu đọc mù `du_lieu/20261013_WP2_DOC_MU_30_MinhHien.xlsx`.
