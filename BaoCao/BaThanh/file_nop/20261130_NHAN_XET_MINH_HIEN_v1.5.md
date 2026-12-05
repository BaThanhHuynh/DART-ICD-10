# Hướng dẫn việc tiếp theo — Minh Hiền · v1.5

- **Ngày:** 2026-11-30 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.3
  (`BaoCao/BaThanh/file_nop/20261130_DECISION_AND_DEVIATION_v1.3.md`) QĐ26, QĐ28; D01 v1.2 QĐ18, QĐ19, QĐ21.
- **Thay v1.4 (27/11).** Anh đã kiểm lại bốn bài em nộp 28/11 (PR #22), chạy lại từng lệnh trên máy anh:
  **việc 2, 3, 4, 5 đều PASS** (D01 v1.3 QĐ26). Cụ thể: reader_form test v1.1 ra 17 test OK và v1.0 không đổi;
  logic test v1.2 ra 29 test OK, 0 skip; mục CHANGELOG 21/11 nằm trên mục 16/11, mọi ý có `fa52794`; sinh lại
  `pilot_gia_v0.5` ra bốn CSV giống từng byte với bản em đẩy, `analyze_pilot.py` thoát 0 và đầu ra khớp tệp kết quả
  v0.7 của em từng dòng. Em làm tốt — đúng phạm vi, có commit hash và giờ chạy trong tệp kết quả.
  Còn **việc 1, 6, 7**, cả ba chờ Trí Tâm (guideline v2.3 chưa nộp). Hạn mới (chờ anh ký D01 v1.3): việc 1
  **03/12**, việc 6 **08/12**. Nội dung việc không đổi; phần việc 2–5 bên dưới giữ để tra lại.
- **Thay v1.3 (26/11).** Bản v1.3 anh chưa đẩy lên git nên em chưa có. v1.4 giữ việc 1–6 như v1.3, dời hạn việc 1
  sang **29/11** (vì hạn guideline v2.3 của Tâm dời sang 28/11), và viết đầy đủ việc 7: em rà bài Tâm thế nào, rà
  cái gì, ghi nhận xét ra sao.
- **Thay v1.2.** Việc 2, 3, 4, 5 của v1.2 em đã xong (`fa52794` ngày 21/11; ký WP8, D09, rà v2.2 ngày 25/11). Bản
  này giao việc mới. Có hai chỗ v1.2 anh viết sai, em không có lỗi:
  (a) tiêu chí «grep `MA_LY_DO` ra 0 dòng» sai, phải là ra **đúng một dòng**, là câu ngừng dùng;
  (b) việc 6 v1.2 thiếu lệnh `tao`, `kiem`, `khoa` và chỉ nói hai quyết định. Đúng là **ba**: include, exclude,
  uncertain. Việc 6 dưới đây đã sửa.
- **Điều phối Trí Tâm (DEV-020).** Từ 19/09 em điều phối phần của Trí Tâm; ngày 26/11 Tâm đã chuyển sang gửi bài,
  hỏi việc với em. Hướng dẫn mới của Tâm: `BaoCao/BaThanh/file_nop/20261127_NHAN_XET_TRI_TAM_v1.4.md`. Việc 7
  dưới đây. Bốn thứ vẫn chuyển anh quyết: sửa registry, ghi dòng DEV, đổi hạn, đổi phạm vi việc.

## Tóm tắt 30 giây

- **Xong (28/11, PASS):** việc 2, 3, 4, 5. Em không phải làm lại gì.
- **Gấp nhất (03/12):** rà lại guideline v2.3 khi Trí Tâm nộp (hạn mới của Trí Tâm là 02/12). Có PASS của em thì B1
  mới bắt đầu.
- **Sau đó:** đọc B1 là người đọc B (xong trước 08/12); rà từng bài Tâm nộp (việc 7).
- **Không đổi ngưỡng nào, không đổi nội dung quy tắc nào trong guideline.**

| # | Việc | v1.4 | Hạn | Đạt khi |
|---|---|---|---|---|
| 1 | Rà hình thức guideline v2.3 | 1 | **03/12** | Dòng nộp v2.3 có tên em, ngày, PASS/FAIL |
| 2 | reader_form v1.1: chặn U02 thiếu `fulltext_needed` | 2 | — | **PASS 28/11** (`91e14ec`) |
| 3 | logic test v1.2: T2, T6 thành assert | 3 | — | **PASS 28/11** (`3a389ee`) |
| 4 | Mục CHANGELOG 2026-11-21 | 4 | — | **PASS 28/11** (`e801405`) |
| 5 | Sinh lại dữ liệu giả `pilot_gia_v0.5` | 5 | — | **PASS 28/11** (`0368782`) |
| 6 | Đọc B1, người đọc B | 6 | **08/12** | `khoa` in «DA KHOA» trước buổi so |
| 7 | Nhận và rà bài Trí Tâm | 7 | khi Tâm nộp | Mỗi bài có một dòng PASS/FAIL của em |

## Trước khi bắt đầu (5 phút)

1. Kéo bản mới nhất về: `git pull`.
2. Kiểm hai thứ anh đã đẩy:

```bash
ls BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv BaoCao/BaThanh/file_nop/20261130_DECISION_AND_DEVIATION_v1.3.md BaoCao/BaThanh/file_nop/20261130_NHAN_XET_TRI_TAM_v1.5.md
```

```bash
grep -c "Hiệu đính 2026-11-25" BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

3. Lệnh 1 phải liệt kê đủ ba tệp. Lệnh 2 phải ra `1`. Thiếu thì **dừng, nhắn anh**.

## Việc 1 — Rà hình thức guideline v2.3 · hạn 03/12

**Để làm gì:** v2.2 FAIL ở năm điểm em ghi ngày 25/11. Trí Tâm sửa trong v2.3. Em kiểm năm điểm đã đóng chưa.

**Làm thế nào:**

1. Chờ tệp `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_SCREENING_GUIDELINE_v2.3.md`.
2. Kiểm đúng năm điểm (QĐ19). Mỗi điểm một dòng PASS/FAIL:
   - (1) Phần uncertain nói **đúng một** mã U (như exclude nói đúng một mã E).
   - (2) Lệnh dưới đây ra **đúng một dòng**, và dòng đó là câu ngừng dùng `MA_LY_DO v0.1`:

```bash
grep -n "MA_LY_DO" BaoCao/TriTam/file_nop/*_WP2_SCREENING_GUIDELINE_v2.3.md
```

   - (3) Survey liên quan mà chưa truy được bài gốc B: ghi uncertain + U02, `unresolved_question` «chưa truy được
     bài gốc B».
   - (4) Có câu «U02 thì `fulltext_needed = true`».
   - (5) Lệnh `kiem`, `khoa` ghi đủ đường dẫn tệp script, `--registry`, `--ma`.
3. Ghi kết quả vào **dòng nộp** của v2.3 (dòng cuối), cùng khuôn em đã ghi ở v2.2 dòng 51.

**Nghiệm thu — đạt khi:**

- ☐ Năm điểm, mỗi điểm PASS hoặc FAIL kèm số dòng.
- ☐ Dòng nộp v2.3 có tên em, ngày, kết luận chung.
- ☐ Em không sửa câu quy tắc nào; chỉ thêm vào dòng nộp.

**Nộp:** commit riêng, nhắn anh và Trí Tâm. PASS thì B1 bắt đầu; FAIL thì ghi rõ dòng nào.

## Việc 2 — reader_form v1.1: chặn U02 thiếu `fulltext_needed` · ĐÃ XONG, PASS 28/11 (giữ để tra)

**Để làm gì:** U02 nghĩa là «cần toàn văn». Hiện `kiem` để lọt phiếu ghi U02 mà `fulltext_needed = false`. Đây là
điểm (4) của DEV-058. Anh đã thử trên bản sao: thêm hai dòng là đủ.

**Làm thế nào:**

1. Chép hai tệp v1.0 sang tên mới (không sửa v1.0):

```bash
cp BaoCao/MinhHien/du_lieu/20261108_WP2_reader_form_v1.0.py BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py
```

```bash
cp BaoCao/MinhHien/du_lieu/20261108_WP2_reader_form_test_v1.0.py BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_test_v1.1.py
```

2. Trong `20261127_WP2_reader_form_v1.1.py`, ngay **sau** hai dòng kiểm «uncertain thieu cau hoi con treo», thêm:

```python
        if u == "U02" and v["fulltext_needed"].lower() != "true":
            errors.append(f"{where}: U02 (can toan van) phai co fulltext_needed = true (DEV-058)")
```

3. Trong tệp test v1.1: đổi tên tệp được nạp từ `20261108_WP2_reader_form_v1.0.py` thành
   `20261127_WP2_reader_form_v1.1.py`. Thêm test này ngay **trước** `test_record_not_in_registry_blocked`:

```python
    def test_u02_without_fulltext_needed_blocked(self):
        self.fill({"WP2-T02": {"decision": "uncertain", "uncertainty_reason": "U02",
                               "unresolved_question": "chua truy duoc bai goc B", "fulltext_needed": "false"}})
        self.assertTrue(any("U02" in e and "fulltext_needed" in e for e in self.errors()))
```

4. Chạy:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_test_v1.1.py
```

**Nghiệm thu — đạt khi:**

- ☐ Dòng cuối in `OK`, «Ran 17 tests» (v1.0 là 16).
- ☐ `git diff BaoCao/MinhHien/du_lieu/20261108_WP2_reader_form_v1.0.py` không ra gì.

**Nộp:** commit `feat(wp2): reader_form v1.1 blocks U02 without fulltext_needed`. Không tự ghi dòng DEV: việc này
nằm trong DEV-058, anh ghi khi guideline v2.3 vào.

## Việc 3 — logic test v1.2: T2, T6 thành assert · ĐÃ XONG, PASS 28/11 (giữ để tra)

**Để làm gì:** T2 và T6 đang `skip` vì hồi đó chưa có luật. Luật đã chốt ngày 16/11 ở
`BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 128–132: Q-A chỉ SỬA PROTOCOL; Q-B THU HẸP là
quyết định chính. Mã đã ra đúng như vậy; test phải khoá lại.

**Làm thế nào:**

1. Chép `BaoCao/MinhHien/du_lieu/20261121_WP8_logic_test_v1.1.py` thành
   `BaoCao/MinhHien/du_lieu/20261127_WP8_logic_test_v1.2.py` (cùng thư mục: tệp tìm gốc repo bằng `parents[3]`).
2. T2 (dòng 187–190 của v1.1): thay hai dòng `got = …` và `self.skipTest(…)` bằng:

```python
        self.assertEqual(ma(_s(G3=K, G6=K, G1=K)), (SUA, frozenset()))
```

3. T6 (dòng 204–207 của v1.1): thay tương tự bằng:

```python
        self.assertEqual(ma(_s(G4=K, G5=K)), (HEP, frozenset()))
```

4. Sửa docstring hai test: «mong đợi: CHƯA CÓ LUẬT» thành «mong đợi: chỉ SỬA PROTOCOL (Q-A, rules v1.1 dòng 128)»
   và «mong đợi: THU HẸP (Q-B, rules v1.1 dòng 131)». Chạy:

```bash
PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20261127_WP8_logic_test_v1.2.py
```

**Nghiệm thu — đạt khi:**

- ☐ «Ran 29 tests», `OK`, không có chữ `skipped`.
- ☐ Tệp v1.1 không đổi.

**Nộp:** commit `test(wp8): assert Q-A and Q-B outcomes in logic test v1.2`.

## Việc 4 — Mục CHANGELOG 2026-11-21 · ĐÃ XONG, PASS 28/11 (giữ để tra)

**Để làm gì:** `fa52794` của em (DEV-056) chưa có dòng trong `CHANGELOG.md`. Mục mới nhất ở đó là 2026-11-16 của
Trí Tâm.

**Làm thế nào:**

1. Mở `CHANGELOG.md`, thêm mục **ngay trên** `## Unreleased — 2026-11-16` (dòng 6). Tiếng Anh, như các mục cũ.
2. Viết theo khung, sửa lời cho đúng việc em đã làm:

```text
## Unreleased — 2026-11-21

### Code and tests

- analyze_pilot validation applies the DEV-056 gates: WP4 codebook v1.1, missing debrief, denominator that
  shrinks without notice; G2 left undetermined only because G1 is undetermined stops at G1 (fa52794).

### Governance

- DEV-056 applied_on 2026-11-21.
```

3. Đối chiếu từng ý với dòng DEV-056 trong `governance/DEVIATION_LOG.csv` (dòng 57) trước khi lưu.

**Nghiệm thu — đạt khi:**

- ☐ Mục mới nằm trên mục 2026-10-21; mọi dòng có số DEV hoặc hash commit.
- ☐ Không sửa mục cũ nào.

**Nộp:** commit `docs: changelog entry for DEV-056`. Trí Tâm viết mục 2026-11-16 riêng; hai mục không đụng nhau.

## Việc 5 — Sinh lại dữ liệu giả `pilot_gia_v0.5` · ĐÃ XONG, PASS 28/11 (giữ để tra)

**Để làm gì:** từ DEV-056, `analyze_pilot.py` chặn mã ngoài sổ WP4 v1.1. Bộ `pilot_gia_v0.4` cũ dùng mã YY/ZZ nên
giờ bị chặn («DUNG PHAN TICH… 1191 vi pham»). Demo phải chạy được trên mã hiện tại. Anh đã thử trên bản sao.

**Làm thế nào:**

```bash
PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe experiments/make_fake_pilot.py --output BaoCao/MinhHien/du_lieu/pilot_gia_v0.5 --config configs/pilot_analysis.json
```

```bash
PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.5 | tee BaoCao/MinhHien/du_lieu/20261130_WP8_KET_QUA_PILOT_GIA_v0.7.txt
```

Đổi `20261130` thành ngày em chạy. Thêm vào đầu tệp kết quả ba dòng: lệnh, hash commit (`git rev-parse --short
HEAD`), ngày giờ chạy.

**Nghiệm thu — đạt khi:**

- ☐ Thư mục có năm tệp: `annotations.csv`, `plausibility.csv`, `adjudication.csv`, `debrief.csv`, `DU_LIEU_GIA.txt`.
- ☐ Lệnh 2 thoát 0, dòng kết quả có «KET QUA DOC TU DONG». Lúc anh thử: «SUA PROTOCOL (dong G3)».
- ☐ Không xoá, không sửa `pilot_gia_v0.4` và `…_v0.6.txt`.

**Nộp:** commit `data(wp8): regenerate fake pilot v0.5 on codebook v1.1`.

## Việc 6 — Đọc B1, người đọc B · hạn 08/12

**Để làm gì:** tập huấn hai người đọc trên guideline v2.3 (DEV-049: B1 là tập huấn, **không** vào kappa chính).

**Làm thế nào:**

1. Chỉ bắt đầu khi **cả hai** xong: em ghi PASS cho v2.3 (việc 1) và reader_form v1.1 đã đẩy (việc 2).
2. Tạo phiếu (50 bài: 30 bài 13/10 + 20 bài mới):

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py tao --output BaoCao/MinhHien/du_lieu/20261201_WP2_B1_PHIEU_DOC_B_v1.0.xlsx --reader R_B --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

   Phải in «50 ban ghi, 2 ma E, 4 ma U». Đổi `20261201` thành ngày em tạo phiếu.
3. Đọc **một mình**. Không xem phiếu Trí Tâm, không bàn bài nào tới khi cả hai đã khoá. Mỗi bài một trong ba:
   - **include**: ghi `supporting_text`.
   - **exclude**: đúng một mã E (E01 hoặc E02).
   - **uncertain**: đúng một mã U (U01–U04) và `unresolved_question`. Ghi **U02 thì `fulltext_needed = true`**.
4. `prior_exposure = true` cho cả 30 bài cũ (em đã đọc ngày 13/10). Bài mới ghi theo thực tế.
5. Kiểm giữa chừng bao nhiêu lần cũng được:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py kiem BaoCao/MinhHien/du_lieu/20261201_WP2_B1_PHIEU_DOC_B_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

6. Đọc đủ 50 bài và `kiem` PASS thì khoá:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py khoa BaoCao/MinhHien/du_lieu/20261201_WP2_B1_PHIEU_DOC_B_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv --log BaoCao/MinhHien/du_lieu/20261201_WP2_B1_KHOA_LOG_v1.0.csv
```

   `khoa` từ chối nếu còn bài chưa đọc, và từ chối khoá lần hai. Nó in «DA KHOA <tệp> sha256 <mã>».

**Nghiệm thu — đạt khi:**

- ☐ `kiem` in «KIEM: PASS», «chua doc: 0».
- ☐ `khoa` in «DA KHOA»; em gửi mã sha256 cho anh **trước** buổi so.
- ☐ Sau khi khoá không sửa phiếu. Cần sửa thì tệp mới, phiên bản mới.

**Nộp:** phiếu và tệp log trong `BaoCao/MinhHien/du_lieu/`; mã sha256 qua Zalo.

## Việc 7 — Nhận và rà bài Trí Tâm · khi Tâm nộp

**Để làm gì:** Tâm gửi bài cho em thay vì anh. Em thấy bài trước anh, nên lỗi bắt ở em thì sửa nhanh hơn.

**Làm thế nào:**

1. Khi Tâm nhắn, trả lời «đã nhận» trong ngày. Tâm cần câu này để ghi biên nhận vào nhật ký gửi.
2. Mỗi bài, kiểm đúng các ô «Nghiệm thu» của việc đó trong hướng dẫn Tâm
   (`BaoCao/BaThanh/file_nop/20261130_NHAN_XET_TRI_TAM_v1.5.md`). Lệnh nào có trong đó thì **chạy lại**, đừng tin
   dòng «đã xong» trong bài. Bảng dưới là chỗ dễ sót nhất của từng bài:

| Bài của Tâm | Hạn | Em kiểm gì | Ra gì thì PASS |
|---|---|---|---|
| Việc 1 — guideline v2.3 | 02/12 | Lệnh `git diff --no-index --stat` trong ô nghiệm thu việc 1; `grep -n "MA_LY_DO"` trên v2.3; đọc năm điểm QĐ19 | Chỉ năm điểm và dòng 1, 3, dòng nộp đổi; `MA_LY_DO` đúng một dòng. Đây cũng là việc 1 của em |
| Việc 3 — CHANGELOG 16/11 | 02/12 | Ba lệnh trong ô nghiệm thu việc 3 | Hai dòng mới (mã DEV-055, Governance); `No change (DEV-052` ra `0`; diff ≤ 5 dòng thêm, 1 dòng xoá |
| Việc 4 — baseline v1.7 | 03/12 | Chạy lại lệnh kiểm nguồn gốc ở bước 1 việc 4; đếm dòng đầu ra trong báo cáo | 37 dòng, khớp từng chữ với đầu ra em vừa chạy; có dòng hạn chế `PYTHONHASHSEED`; tệp v1.6 không đổi |
| Việc 5 — PRISMA v1.2 | 03/12 | Chạy lại lệnh bước 2 và bước 5 việc 5; so sáu số registry với v1.1 | Số thô khớp lệnh; 730, 717, 705, 698, 9, 707 không đổi; 12 nhóm có câu kết luận theo QĐ22 |
| Việc 6 — phiếu B1 người đọc A | 08/12 | Chỉ kiểm `kiem` ra «KIEM: PASS», «chua doc: 0» và có mã sha256 | Có sha256 **trước** buổi so. Không mở nội dung phiếu |

3. Ghi kết quả vào tệp `BaoCao/MinhHien/file_nop/<YYYYMMDD>_RA_BAI_TRI_TAM_v1.0.md`. Khuôn:

```markdown
# Rà bài Trí Tâm — v1.0
- Người rà: Minh Hiền · Căn cứ: 20261130_NHAN_XET_TRI_TAM_v1.5.md

| Ngày rà | Tệp / commit của Tâm | Việc | Kết quả | Lý do (một câu) / dòng lỗi |
|---|---|---|---|---|
| 2026-12-02 | `BaoCao/TriTam/file_nop/…_v2.3.md` (`abc1234`) | 1 | PASS | Năm điểm đóng, MA_LY_DO 1 dòng |
```

   Lần sau thêm dòng vào bản mới (v1.1, v1.2…); không sửa bản đã đẩy.
4. **Cách viết nhận xét cho Tâm.** FAIL thì ghi: dòng số mấy, đang ghi gì, phải ghi gì, và lệnh em đã chạy. Ví dụ:
   «Dòng 41: thiếu câu survey chưa truy được bài gốc B → uncertain + U02 (QĐ19). Lệnh: `grep -n "U02" <tệp>` ra 1
   dòng, phải ra 2.» Không viết «chưa ổn», «xem lại». Tâm làm tốt chỗ nào thì ghi một câu: PRISMA v1.1 của Tâm
   nhúng lệnh kèm số (23 số chạy lại đều khớp), giữ cách đó.
5. Việc 4 của Tâm (baseline v1.7) có kết luận (d): chuyển anh, không tự duyệt.
6. Việc nào trễ hạn quá một ngày mà Tâm chưa nhắn: em nhắn Tâm hỏi vướng gì, rồi báo anh trong ngày.
7. Với B1: điều phối lịch, không bàn nội dung bài nào với Tâm tới khi cả hai đã khoá phiếu.

**Nghiệm thu — đạt khi:**

- ☐ Mỗi bài Tâm nộp có một dòng trong tệp rà, trong vòng hai ngày.
- ☐ FAIL thì Tâm nhận được dòng lỗi cụ thể.

**Nộp:** đẩy tệp rà, nhắn anh khi có FAIL hoặc việc cần anh quyết.

## Không được làm

- Không đổi ngưỡng. Ngưỡng chỉ nằm ở `governance/WP8_THRESHOLDS.json`; muốn đổi phải có anh và dòng DEV mới.
- Không đổi nội dung quy tắc trong guideline (v2.2 hay v2.3). Em chỉ ghi vào dòng nộp.
- Không sửa tệp v1.0, v1.1 cũ; luôn chép ra tên mới.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact` của dòng nào.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng chữ «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút
ở một bước thì nhắn ngay, đừng đoán.

## Từ khó

| Từ | Nghĩa |
|---|---|
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| DEV-058 | Số anh giữ cho guideline v2.3 (năm điểm em rà FAIL). Anh ghi khi v2.3 nộp. |
| B1 | Vòng đọc kép tập huấn, 50 bài. Không tính vào kappa chính (DEV-049). |
| U02 | Mã uncertain «Cần toàn văn»: tóm tắt không đủ, phải đọc cả bài. |
| `fulltext_needed` | Cột true/false: bài này có cần lấy toàn văn không. |
| `prior_exposure` | Cột true/false: em đã từng thấy bài này trước vòng đọc chưa. |
| skip / assert | `skip`: test bỏ qua có chủ ý. `assert`: test kiểm thật, sai là đỏ. |
| Dữ liệu giả | Dữ liệu sinh bằng máy để thử script; không phải nhãn bác sĩ. |
| SHA-256 | Dấu vân tay của tệp. Đổi một ký tự là ra mã khác. |
