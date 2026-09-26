# Báo cáo Minh Hiền — 2026-09-26

- **Kỳ:** 20/09 → 26/09
- **Đầu vào của kỳ:** nhận xét 19/09 của Bá Thành · commit của Văn Hoàng `d78f33b` (workbook
  v1.2, protocol v1.2, sổ mã ứng viên v0.3, trả lời VH-5/VH-6) · commit của Trí Tâm
  `2b14e23`/`df3adaa` · phiếu góp ý tuần 03 gửi Tâm (25/09, vai đầu mối DEV-020)
- **Cách rà:** chia cho hai agent chỉ đọc — một agent quét mọi thay đổi `28a583a..HEAD` tìm chỗ
  trả lời hoặc đụng phần WP8, một agent chạy lại test và tái lập mọi output đã nộp. Tôi kiểm
  lại tận tay từng phát hiện trước khi sửa.

## 1. Đã làm

| # | Việc | Nguồn | Sản phẩm |
|---|---|---|---|
| 1 | 🔴 **Sửa lỗi M09 = 0 lặng lẽ.** Workbook v1.2 ghi nhãn debrief `substantive_clinical_disagreement`; `analyze_pilot.py` đếm `genuine_clinical` (nhãn tôi đặt trong schema v0.1) và **không kiểm cột `cause`**. Trên dữ liệu thật, M09 — đầu vào của **G1a** — sẽ ra 0 mà không báo gì. Nay mã đọc nhãn của workbook, và `validate` **dừng** khi `cause` lạ, khi một ca có hai dòng debrief, hoặc khi `cause_secondary` lạ | agent rà `d78f33b`, tôi kiểm lại `gia_tri_hop_le.json` | `experiments/analyze_pilot.py` (`DEBRIEF_CAUSES`, `SUBSTANTIVE_CAUSE`, `validate`) |
| 2 | **Cài phép kiểm `primary_code` theo VH-6 phương án (a):** mã chính phải nằm trong tập supported **của chính phiếu đó**, hoặc để rỗng. Phiếu để rỗng mà không `INSUFFICIENT` là hợp lệ, được đếm và in ra | Văn Hoàng giao (`history/2026-09-21.md` mục 4 · 21.5). Dòng sai lệch cho VH-6 còn chờ Bá Thành quyết; phép kiểm không đổi con số đã khoá nào | `analyze_pilot.py::validate` |
| 3 | **Sửa bộ sinh dữ liệu giả** theo 21.5 và theo từ vựng workbook: mã chính luôn nằm trong phiếu của bác sĩ đó. Sinh **`pilot_gia_v0.3`**: 0 vi phạm. Bản v0.2 giữ nguyên làm bằng chứng — nay bị `validate` chặn đúng **98** vi phạm (74 mã chính, khớp số Hoàng đếm, + 24 nhãn cũ) | Hoàng giao (21.5) | `experiments/make_fake_pilot.py` · `du_lieu/pilot_gia_v0.3/` |
| 4 | **Bốn chỉ số mô tả SAP §7 còn thiếu:** raw agreement mã chính ở ba mức (đúng bằng `P_o` bên trong κ) · test–retest mã chính ở ba mức · Jaccard tập supported giữa hai lượt (cặp rỗng cả hai lượt đếm riêng, không chấm 0 hay 1). Dòng «⏳ Chưa cài» trong khung báo cáo đã bỏ | nợ từ 11/09 (SAP §7) | `raw_agreement`, `retest_primary_code`, `retest_jaccard` |
| 5 | **Bước đóng của M13 — đối chiếu vòng 2 với danh sách test–retest.** Cờ mới `--retest-list`: vòng 2 phải đúng các ca trong danh sách, đúng bác sĩ chính, và danh sách không bị sửa sau khi sinh (kiểm `cases_sha256`). Lệch là **dừng**. Không có danh sách thì báo cáo in cảnh báo «chưa đối chiếu» | nợ M13 trong sổ, làm được từ khi Hoàng điền `D01` (21/09). `D01` còn chờ Bá Thành đồng ký; phép đối chiếu đọc giá trị từ cấu hình, không tự chọn bác sĩ nào, và hiện là tuỳ chọn | `check_retest_list` · `du_lieu/20260926_WP8_DOI_CHIEU_DANH_SACH_RETEST_v0.1.txt` |
| 6 | **Power v1.1** — chỉ đổi dữ liệu giả sang v0.3, vì v1.0 đọc v0.2 nay bị chặn. Khối [1]–[5] **trùng khít** v1.0 (182 dòng); khối [6] cho SE gần như cũ → KQ-11, KQ-12 đứng vững trên bộ dữ liệu giả thứ hai | hệ quả của #1–#3 | `du_lieu/20260926_WP8_power_v1.1.py` · `..._POWER_OUTPUT_v1.1.txt` |
| 7 | Chạy lại demo trên v0.3 | — | `du_lieu/20260926_WP8_KET_QUA_PILOT_GIA_v0.4.txt` · `..._KHUNG_BAO_CAO_PILOT_DEMO_v0.3.md` |
| 8 | Làm mới chú thích đầu `configs/pilot_analysis.json` (còn ghi `retest_primary_annotator` «chưa chốt»). **Không đổi giá trị nào** | agent rà | `configs/pilot_analysis.json` |

## 2. Cách kiểm chứng

```bash
.venv/Scripts/python.exe -m unittest discover -s tests
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.3
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.2
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260926_WP8_power_v1.1.py
```

Kết quả thật, dán từ output:

- **Suite:** `Ran 239 tests` · `FAILED (failures=9)`. **Cả 9 đều nằm ở `tests/test_randomized_u.py`**
  của Tâm (bài 1: 4 subtest, bài 2: 2, bài 3: 2, bài 5: 1) — đúng con số phiếu tuần 03 nêu, có
  từ trước tuần này. Tệp của tôi: `Ran 145 tests` · `OK` (118 → 145, thêm 27).
- **Mutation check 9/9 bị bắt:** bỏ kiểm `primary_code` · kiểm tập supported của **ca** thay
  vì của **phiếu** · bỏ kiểm `cause` · M09 đếm nhãn cũ · raw agreement tính cả phiếu đơn ·
  `INSUFFICIENT` không coi là nhãn ở test–retest · Jaccard hai lượt rỗng chấm 1 · bỏ kiểm hash
  danh sách · bỏ kiểm ca thiếu.
- **Dữ liệu giả v0.2 ở mã mới:** `DUNG PHAN TICH` · `98 vi pham schema`, dòng đầu
  `primary_code = 'YY3.2' khong nam trong tap supported cua chinh phieu ('C001', 'D03', 1)`.
- **Đối chiếu danh sách M13 trên v0.3:** `cases_sha256 = 42c7e863…` — **trùng** với danh sách sinh
  trên v0.2 ngày 11/09, dù dữ liệu đã sinh lại: quy tắc chọn chỉ phụ thuộc vòng 1 hợp lệ. Chạy
  kèm `--retest-list` thì dừng với 18 ca ngoài danh sách và 18 ca chưa gán lại — xem mục 5.
- **Cận trên 7,4 % ở phiếu tuần 03** (0/48 lỗi ở mẫu ngẫu nhiên): tính lại Clopper–Pearson hai
  phía 95 % = `1 − 0,025^(1/48)` = **0,0740** — khớp.
- **Power v1.1 so v1.0:** khối [1]–[5] giống từng dòng; khối [6]: SE của κ 0,0403 → **0,0448**,
  của Spearman 0,1701 → **0,1722**.

## 3. Chưa làm được

| Việc | Vì sao | Ai |
|---|---|---|
| **Đọc mù 30 abstract** — tôi là người đọc thứ hai (phiếu tuần 03, việc 3.5) | **Chưa đến lượt.** Theo 3.5, Tâm gửi phiếu cho tôi ngoài repo, có biên nhận, hạn T3 29/09; nhận rồi tôi tự đọc và trả về. Kappa trên phản hồi thô của hai người **do Tâm tính**, bất đồng giải quyết giữa Tâm và tôi, không qua AI | Tâm gửi → tôi tự đọc |
| Entropy `q_vote` (SAP §7) | SAP v1.0 nêu tên nhưng chưa viết công thức. Tôi đề xuất định nghĩa ở mục 6, chưa cài khi chưa có người duyệt | tôi đề xuất · Bá Thành duyệt |
| `governance/MANIFEST.csv` lệch **10** tệp của tôi (3 tệp đổi hash, 7 tệp chưa có dòng) — cộng các tệp mới tuần này | `governance/` không thuộc quyền ghi của tôi. Hoàng cũng cố ý không sinh lại (`history/2026-09-21.md`) | Bá Thành |
| Câu «🔴 Chưa xong … việc sửa mã thuộc Minh Hiền» ở go/no-go §1.1 (dòng 69–71) và dòng «CHUA XONG» trong `_comment` của `WP8_THRESHOLDS.json` | Mã đã xong từ 20/09; hai tệp thuộc trưởng nhóm | Bá Thành |
| KQ-11 (nâng test–retest lên ≈ 50 ca, hay giữ 20 và chấp nhận G5b xám) | Chưa có quyết định trong repo | Bá Thành |
| Đồng ký `retest_primary_annotator = D01` · có cần dòng sai lệch cho VH-6 không | Hoàng đã đề xuất, chờ | Bá Thành |
| **Mâu thuẫn panel mở rộng:** workbook v1.2 giữ chỗ D04–D07 «panel mở rộng … có thuộc M02 hay không: chưa chốt (Q1)», trong khi cấu hình ghi Q1 **đã chốt** «panel 3 bác sĩ cố định → Fleiss κ» | Hai văn bản nói khác nhau về cùng một câu hỏi | Bá Thành |
| `codebook_size`, `out_of_codebook_flag` | `committee_decision` của sổ mã v0.3 trống cả 23 dòng; Hoàng đề xuất giữ cờ `false` | Hoàng · hội đồng |
| Duyệt PR phần WP2 của Tâm (phiếu tuần 03, 3.8) | **Chưa đến hạn** (T5 01/10); chưa có PR nào trong repo | chờ Tâm mở PR |

## 4. Giả định đã dùng

- **Workbook thắng khi khác schema** (SAP v1.0 §8 dòng 4, khoá từ 10/09). Vì vậy đổi nhãn
  `genuine_clinical` → `substantive_clinical_disagreement` là **căn chỉnh từ vựng dữ liệu**,
  không đổi định nghĩa M09. Tôi nêu để Bá Thành xác nhận có cần dòng sai lệch hay không.
- **Raw agreement = `P_o` của κ trên đúng đơn vị của M02.** Không phải một lựa chọn mới: nó là
  số hạng đã có bên trong κ, nên hai con số đọc cạnh nhau được, và κ kiểm tay được.
- **Test–retest mã chính coi cờ là một nhãn** (`INSUFFICIENT` cả hai lượt là đồng ý), nhất quán
  với Q3 cho κ.
- **Đối chiếu danh sách M13 hiện là tuỳ chọn** (không có thì cảnh báo, không dừng) để demo
  trên dữ liệu giả vẫn chạy. Với dữ liệu thật nên bắt buộc — câu hỏi ở mục 6.

## 5. Kết quả âm / điều không như mong đợi

- **Lỗi M09 = 0 là lỗi của tôi, có từ 09/09.** Tôi tự đặt nhãn `genuine_clinical` trong schema
  v0.1, rồi không kiểm cột đó ở `validate` — trong khi chính tôi viết «không có đường bỏ qua
  lặng lẽ». Nó chỉ lộ ra khi workbook thật được dựng và một agent đặt hai bảng từ vựng cạnh
  nhau. Bài học: mỗi cột mà một đại lượng dẫn tới quyết định **đọc giá trị** thì phải có phép
  kiểm từ vựng, không chỉ kiểm có cột.
- **74/316 phiếu giả vi phạm hướng dẫn 9.3 suốt từ 09/09.** Lần thứ hai bộ sinh do tôi viết
  sai schema (lần đầu là mã trùng, 11/09). Hoàng bắt được, không phải tôi.
- **Bộ sinh dữ liệu giả cố ý không theo M13:** nó gán lại 20 ca đầu để ca biên (`INSUFFICIENT`,
  không có mã supported) rơi vào vòng 2 và thử KQ-8 — quy tắc M13 không bao giờ chọn các ca
  đó. Vì thế phép đối chiếu mới **dừng** trên dữ liệu giả (18 ngoài danh sách / 18 chưa gán
  lại). Đó là phép kiểm làm đúng việc, nhưng nghĩa là demo chưa chạy được nhánh «khớp» từ đầu
  tới cuối trên tệp; nhánh đó chỉ được thử trong test.
- **Làm trước hạn và làm vào phần của Tâm — đã rút lại trong ngày.** Tôi dựng script kappa và một phiếu Excel cho lượt đọc mù. Đối chiếu lại phiếu tuần 03 thì cả hai thuộc việc 3.5 **của Tâm** (Tâm gửi phiếu, hạn 29/09; Tâm tính kappa khi tôi trả về), và đều chưa tới lượt. Hai tệp đã chuyển ra ngoài repo, không commit, không gửi ai; để tôi quyết bỏ đi hay chuyển cho Tâm nếu Tâm muốn dùng.
- **Power v1.0 không còn tái lập ở HEAD** (v0.2 bị chặn). Nó vẫn tái lập ở commit `28a583a`.
  Đã làm v1.1 thay vì sửa tại chỗ.
- **Một ví dụ thật cho DEV-014:** trên v0.3, Spearman = 0,3958 < 0,50 — luật cũ đọc theo điểm
  sẽ **kích hoạt G5 («HẠ `q_sup`»)** trên một khoảng tin cậy [0,052 ; 0,727]. Luật CI đọc là
  vùng xám. Trên v0.2 thì ngược lại (0,6232, luật cũ «không khớp»). Hai bộ dữ liệu cùng quy
  trình cho hai kết luận cứng trái ngược nhau theo luật cũ — đúng loại nhiễu DEV-014 chặn.

## 6. Đề xuất việc tiếp theo

1. **Bá Thành:** sinh lại `MANIFEST.csv` · cập nhật câu chữ go/no-go §1.1 và `_comment` của
   `WP8_THRESHOLDS.json` · quyết KQ-11 · đồng ký D01 · quyết dòng sai lệch cho VH-6 và cho việc
   đổi nhãn debrief · gỡ mâu thuẫn panel mở rộng với Q1.
2. **Bắt buộc `--retest-list` khi chạy trên dữ liệu thật?** Tôi đề xuất **có**: danh sách M13
   chỉ chống được việc chọn tay nếu phép đối chiếu không thể bị bỏ qua. Cần Bá Thành chốt,
   vì đó là đổi cách chạy đã khoá.
3. **Định nghĩa `q_vote` đề xuất** (chỉ số mô tả, không vào quyết định nào):
   `q_vote(i)(c) = |{r : y(i,r) = c}| / R_i` trên phiếu vòng 1, cờ `INSUFFICIENT` là một nhãn
   (như Q3), phiếu không có mã chính (VH-6) không tính; entropy log₂. Duyệt thì tôi cài, kèm
   test, trong một commit riêng.
4. **Tôi, theo đúng mốc phiếu tuần 03:** T2 28/09 nhận kế hoạch tuần và xác nhận DEV-017…020 từ Tâm (3.2), xác nhận đã nhận · T3 29/09 nhận phiếu đọc mù (3.5), xác nhận đã nhận, rồi tự đọc — không mở phản hồi của Tâm trước — và trả về · T5 01/10 duyệt PR phần WP2 nếu Tâm mở (3.8). Việc nào Tâm chưa gửi thì chưa làm, chỉ ghi lại là chưa nhận.

---

**Dữ liệu nộp kèm** (§4.1): SAP `20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` ·
`experiments/analyze_pilot.py` · kết quả chạy trên dữ liệu giả
`du_lieu/20260926_WP8_KET_QUA_PILOT_GIA_v0.4.txt` và khung
`du_lieu/20260926_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.3.md` · power
`du_lieu/20260926_WP8_POWER_OUTPUT_v1.1.txt` · đối chiếu M13
`du_lieu/20260926_WP8_DOI_CHIEU_DANH_SACH_RETEST_v0.1.txt`.
