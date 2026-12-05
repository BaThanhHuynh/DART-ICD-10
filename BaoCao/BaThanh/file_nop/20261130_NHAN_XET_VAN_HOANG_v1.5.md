# Hướng dẫn việc tiếp theo — Văn Hoàng · v1.5

- **Ngày:** 2026-11-30 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.3
  (`BaoCao/BaThanh/file_nop/20261130_DECISION_AND_DEVIATION_v1.3.md`) QĐ28; D01 v1.2 QĐ17, QĐ18, QĐ20, QĐ24, QĐ25.
- **Thay v1.4 (27/11).** Tới 30/11 anh chưa thấy commit nào của em sau 26/11: **năm tệp 26/11 vẫn ở `main`**, chưa
  có tệp kiểm workbook v1.1, WP8 v1.1 vẫn thiếu chữ ký em. **Việc 0, 1, 2 đã trễ hai ngày; việc 3 trễ một ngày.**
  Anh ghi trễ vào báo cáo tuần. Hạn mới (chờ anh ký D01 v1.3): việc 0, 1, 2 → **02/12**; việc 3 → **03/12**;
  việc 4 → **04/12**. Nội dung việc **không đổi**. Anh đã chạy lại phạm vi lệnh revert ở việc 0 trên HEAD `60a9952`:
  vẫn đúng 5 tệp, 72 dòng, chưa ai sửa năm tệp đó sau 26/11, nên em chạy y nguyên lệnh. Vướng ở bước nào thì nhắn
  anh **ngay trong ngày**, kèm đầu ra lệnh.
- **Thay v1.3 (26/11, anh chưa đẩy lên git nên em chưa có) và v1.2.** Ngày 26/11 em nộp D07, D08 theo việc 8 của
  v1.2. Anh **không nhận** năm tệp nộp 26/11 (QĐ24); lý do ở mục «Nhận xét bài nộp 26/11». Việc 1–4 giữ như v1.3,
  dời hạn hai việc gấp từ 27/11 sang **28/11** (QĐ25). Thêm việc 0: rút năm tệp 26/11.

## Tóm tắt 30 giây

- **Gấp nhất (02/12, đã trễ):** rút năm tệp nộp 26/11 (việc 0); chạy lại kiểm workbook ở bản mới nhất (việc 1);
  ký WP8 (việc 2). Ba việc này cộng lại khoảng 30 phút.
- **Việc chính (03/12):** hồ sơ WP6 v1.2: mỗi chữ «ĐÃ XÁC NHẬN» phải dẫn tệp có thật và số dòng nói đúng điều đó.
- **Sau đó (04/12):** D07 và D08 bản v1.1, chỉ ghi điều có tệp chứng minh.
- **Không ghi «bác sĩ đã duyệt / đã ký» khi repo không có phiếu hay thư bác sĩ trả về. Không đổi `A_sup`,
  `A_cond`, `q_vote`, `q_sup`. Không sửa dữ liệu thô.**

| # | Việc | Trạng thái 30/11 | Hạn mới | Đạt khi |
|---|---|---|---|---|
| 0 | Rút năm tệp nộp 26/11 | **trễ** (hạn cũ 28/11) | **02/12** | Một commit revert; năm tệp không còn ở HEAD |
| 1 | Kiểm workbook ở HEAD, tệp kết quả v1.1 | **trễ** (hạn cũ 28/11) | **02/12** | Tệp mới có lệnh, ngày, commit, giải thích QĐ17 |
| 2 | Ký WP8 v1.1 | **trễ** (hạn cũ 28/11) | **02/12** | Hàng «Văn Hoàng» có ngày |
| 3 | Hồ sơ WP6 v1.2 | **trễ** (hạn cũ 29/11) | **03/12** | Mọi «ĐÃ XÁC NHẬN» có tệp thật + số dòng |
| 4 | D07 và D08 v1.1 | chưa nộp | **04/12** | Hai tệp; mọi trạng thái khớp tệp nguồn |

## Nhận xét bài nộp 26/11

Anh đã mở từng tệp và đối chiếu với dữ liệu em nộp trước đó. Năm tệp đều **không nhận**:

| Tệp (commit) | Kết quả | Lý do |
|---|---|---|
| `BaoCao/VanHoang/du_lieu/20261126_WP4_CODEBOOK_REVIEW_v1.0.csv` (`0410421`) | **Không nhận** | 15 dòng nhưng chỉ 8 mã; 7 dòng ghi «duplicate entry for illustration». Thiếu 7 mã của sổ WP4 v1.1 (K30, K58, K59, K64, K85, N10, N20). Ghi cả 15 dòng `DONG_Y`, ngày 25/11, trong khi bản thật `20261122_WP4_CODEBOOK_REVIEW_v1.1.csv` là 3 `CAN_SUA` (K35, N70, N83), 12 `PENDING`. Repo không có phiếu hay thư bác sĩ nào ngày 25/11. |
| `BaoCao/VanHoang/du_lieu/20261126_WP5_DISAGREEMENT_REGISTER_v1.0.csv` (`0410421`) | **Không nhận** | Hai dòng, ba bác sĩ cùng nhãn với đáp án, nên không phải bất đồng. BD001, BD002 trùng số với hai dòng thật nhưng nội dung khác hẳn. Sổ thật `20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv` có 17 dòng. |
| `BaoCao/VanHoang/file_nop/20261126_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.0.md` (`3785169`) | **Không nhận** | Ghi «bác sĩ chuyên khoa xác nhận toàn bộ 15 mã» và «tổng số bất đồng: 0»: trái hai tệp thật ở trên. Mục «Protocol v1.8» lại dẫn tệp v1.6. Không dẫn kết quả kiểm workbook. |
| `BaoCao/VanHoang/file_nop/20261126_WP6_ETHICS_AND_CASE_PROVENANCE_v1.0.md` (`dd4b0de`) | **Không nhận** | Ghi «bác sĩ ký ngày 2026-11-25» hai lần, không có tệp chứng minh. Dẫn hồ sơ WP6 v0.1 (10/09) thay vì v1.1. Dẫn `BaoCao/VanHoang/file_nop/20261014_WP5_GOI_GAN_LAI_D01_v1.0.md`: tệp .md này **không có**; repo chỉ có thư mục cùng tên (gói gửi bác sĩ), và gói đó không phải chữ ký. Câu «cổng WP6 đóng» thì đúng. |
| `BaoCao/VanHoang/file_nop/20261126_SUMMARY_VANHOANG_v1.0.md` (`e7a3ba3`) | **Không nhận** | Tệp ghi chú nội bộ, không phải bài nộp; gắn với bốn tệp trên. |

**Vì sao nặng.** Ghi «bác sĩ đã duyệt» khi không có bằng chứng là ghi một dữ kiện không có thật vào hồ sơ nghiên
cứu. Hội đồng mở một tệp thấy sai thì không tin cả bộ D01–D10. Nếu bác sĩ **thật sự** đã duyệt ngày 25/11, em
nộp bằng chứng (thư hoặc phiếu trả về, che tên, để ở `BaoCao/VanHoang/du_lieu/`) rồi nhắn anh; anh sẽ xem lại.
Nếu em dùng công cụ AI để soạn, em vẫn phải tự mở tệp nguồn và kiểm từng câu trước khi nộp.

## Trước khi bắt đầu (5 phút)

1. Kéo bản mới nhất về: `git pull`. Từ nay em làm bằng Git Bash trên máy, không tải tệp lên qua trang GitHub:
   việc 1 cần chạy lệnh trong repo.
2. Kiểm ba thứ:

```bash
git log --oneline -1
```

```bash
ls BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md
```

```bash
grep -c "Hiệu đính 2026-11-25" BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

3. Lệnh 1 phải ra commit **khác** `0410421`. Lệnh 2 phải liệt kê đủ hai tệp. Lệnh 3 phải ra `1`. Sai thì **dừng,
   nhắn anh**: nghĩa là anh chưa đẩy bản mới.

## Việc 0 — Rút năm tệp nộp 26/11 · hạn 02/12 (đã trễ)

**Để làm gì:** năm tệp đang nằm trên nhánh chính; ai đọc repo cũng tưởng sổ mã đã được bác sĩ duyệt. Revert gỡ
chúng khỏi bản mới nhất nhưng git vẫn giữ lịch sử, nên không mất gì.

**Làm thế nào:**

1. Ở gốc repo, chạy (anh đã thử trên bản sao ngày 27/11: một commit, 5 tệp, 72 dòng xoá):

```bash
git revert --no-commit 0410421 e7a3ba3 dd4b0de 3785169
```

```bash
git commit -m "revert(wp5,wp6): withdraw 26/11 D07, D08 and two CSV (QD24)"
```

2. Kiểm:

```bash
git show --stat HEAD
```

   Phải ra 5 tệp, toàn dòng xoá, `5 files changed, 72 deletions(-)`.

**Nghiệm thu — đạt khi:**

- ☐ `ls BaoCao/VanHoang/*/20261126_*` báo không có tệp nào.
- ☐ Không tệp nào khác đổi (`git show --stat HEAD` đúng 5 tệp).

**Nộp:** `git push`, nhắn anh «đã revert, commit <mã>».

## Việc 1 — Kiểm workbook ở HEAD, tệp kết quả v1.1 · hạn 02/12 (đã trễ)

**Để làm gì:** em chạy kiểm ngày 22/11 ở commit `722936a`, ra «DAT». Commit đó cũ hơn `fa52794` (21/11, DEV-056):
từ `fa52794`, bước kiểm chặn mọi mã ngoài sổ WP4 v1.1 (15 mã). Ở bản mới nhất, cùng lệnh ra **«KHONG DAT - 78 vi
pham»**. Theo QĐ17, đây là **đúng thiết kế**: cả 78 là mã plausibility ngoài sổ (N41, O00, K81, K27, N94, K52), vì
dữ liệu vòng 1 được gán theo danh sách 23 mã trước khi danh sách bị cắt còn 15 mã ngày 16/10. Không có mã chính nào
vi phạm. **Không sửa dữ liệu thô.**

**Làm thế nào:**

1. Chạy (anh đã chạy lại ngày 27/11 trên bản sao: thoát 1, 81 dòng, dòng cuối «KHONG DAT - 78 vi pham»):

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py --du-lieu BaoCao/VanHoang/du_lieu/20261122_WP5_GOP_VONG1_LAN2_v1.0 > BaoCao/VanHoang/du_lieu/20261122_WP5_GOP_VONG1_LAN2_v1.0/KIEM_TRA_workbook_check_v1.1.txt
```

2. Mở tệp vừa tạo, thêm ở **đầu** tệp bốn dòng, cùng khuôn tệp cũ:

```text
Lenh: <chép nguyên lệnh ở bước 1>
Ngay: <YYYY-MM-DD> - Commit: <kết quả git rev-parse --short HEAD>
Thay KIEM_TRA_workbook_check.txt (chay o 722936a, truoc DEV-056). Ket qua KHONG DAT la dung thiet ke theo QD17
(D01 v1.2): 78 vi pham deu la ma plausibility ngoai so WP4 v1.1; khong co ma chinh nao vi pham; khong sua du lieu tho.
```

3. **Không sửa, không xoá** `KIEM_TRA_workbook_check.txt` cũ.

**Nghiệm thu — đạt khi:**

- ☐ Tệp mới có bốn dòng đầu như trên, dòng cuối «KHONG DAT - 78 vi pham».
- ☐ `git status` chỉ thấy **một tệp mới** trong thư mục đó; không tệp cũ nào đổi.

**Nộp:** commit `data(wp5): rerun workbook check at HEAD (QD17)`.

## Việc 2 — Ký WP8 v1.1 · hạn 02/12 (đã trễ)

**Để làm gì:** rules v1.1 còn thiếu chữ ký của em (người phụ trách Data + Annotation QC). Minh Hiền đã ký 25/11.

**Làm thế nào:**

1. Đọc ghi chú hiệu đính ở `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 120. Ghi chú chỉ sửa
   lời văn bước 2 và 6, không đổi quyết định, không đổi ngưỡng.
2. Kiểm điều em ký: mọi chỉ số đều đo được từ workbook (cột trong `annotations.csv`, `plausibility.csv`,
   `adjudication.csv`, `debrief.csv`).
3. Dòng 192: thay `*(chờ)*` bằng ngày em ký thật. Có điều không đồng ý thì không ký; nhắn anh, ghi lý do.

**Nghiệm thu — đạt khi:**

- ☐ Dòng 192 có ngày; ngoài ô đó không dòng nào đổi (`git diff` chỉ một dòng).

**Nộp:** commit `docs(wp8): sign go/no-go rules v1.1 as data QC lead`.

## Việc 3 — Hồ sơ WP6 v1.2 · hạn 03/12 (đã trễ)

**Để làm gì:** hồ sơ v1.1 ghi «ĐÃ XÁC NHẬN» nhưng dẫn hai tệp **không có** trong repo, và dẫn các mục protocol nói
chuyện khác. Hội đồng đọc mà mở tệp không thấy thì cả hồ sơ mất tin cậy.

**Làm thế nào:**

1. Chép `BaoCao/VanHoang/file_nop/20261122_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.1.md` thành
   `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.2.md`. Không sửa v1.1.
2. Đổi hai đường dẫn không có thật:
   - `governance/DECISION_MINUTES_v1.5.md` → `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md`.
   - `docs/ANNOTATION_PROTOCOL_v1.8.md` → `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md`.
3. Đổi đường dẫn **chưa đủ**: phải kiểm lại từng câu. Anh đã đối chiếu:
   - Biên bản v1.5: Quyết định 12 (dòng 205) là **người giữ bảng ghép mã ẩn danh với tên thật**. Hợp cho dòng 126
     và 160 của v1.1. **Không** nói «không thu thập bệnh án thật» ở dòng 121: tìm nguồn khác.
   - Biên bản v1.5: Quyết định 14 (dòng 227) là **thông tin hồ sơ WP6 và tài khoản**. Đọc lại xem có nói quyền đọc
     ca vignette như dòng 122 không.
   - Protocol v1.8: mục 3 là **ba quy tắc chấm điểm**, mục 4 là **mã chính**, mục 5 là **ca ngoài sổ mã**. Không mục
     nào nói quyền đọc/ghi như dòng 123–125 của v1.1. Tìm mục đúng (ví dụ mục 7 debrief, mục 9 mã ẩn danh).
4. Mỗi chữ «ĐÃ XÁC NHẬN» (dòng 17–23, 121–126, 160 của v1.1) phải có **đường dẫn + số dòng**, và mở ra đọc đúng điều
   đó. Tìm số dòng bằng:

```bash
grep -n "Quyết định 1[24]" BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md
```

   Lệnh phải ra hai dòng: 205 và 227. Không tìm được nguồn thì đổi thành **«CHƯA CÓ NGUỒN»**. Đừng giữ «ĐÃ XÁC
   NHẬN» khi không có tệp.
5. Dòng 82 (đề cương «v1.0, Bá Thành 05/09/2026»): ghi đường dẫn tệp. Không có tệp đó thì ghi «CHƯA CÓ TỆP» và nhắn
   anh. Protocol đã khoá của dự án là `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` (ngày 01/09).
6. Dòng 31 và 35 (Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP): mỗi văn bản thêm URL nguồn chính thức và ngày em
   truy cập. Anh tra ngày 27/11: hai văn bản có thật, cùng hiệu lực 01/01/2026. Nghị định 356 có bản gốc trên Cơ sở
   dữ liệu quốc gia về văn bản pháp luật (`vbpl.moj.gov.vn`). Em ưu tiên URL ở `vbpl.moj.gov.vn` hoặc Công báo;
   trang thư viện luật tư nhân chỉ dùng khi không tìm được bản gốc, và ghi rõ là nguồn phụ. Em phải tự mở được URL
   thì mới ghi.

**Nghiệm thu — đạt khi:**

- ☐ `grep -c "governance/DECISION_MINUTES\|docs/ANNOTATION_PROTOCOL" <tệp v1.2>` ra `0`.
- ☐ Mỗi «ĐÃ XÁC NHẬN» có đường dẫn có thật và số dòng; anh mở ngẫu nhiên ba chỗ, cả ba đúng.
- ☐ Dòng 82 có đường dẫn hoặc «CHƯA CÓ TỆP»; dòng 31, 35 có URL và ngày truy cập.
- ☐ Không có câu «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn».

**Nộp:** đẩy tệp v1.2, nhắn anh.

## Việc 4 — D07 và D08 v1.1 · hạn 04/12

**Để làm gì:** gom bằng chứng duyệt lâm sàng (D07) và nguồn gốc ca, đạo đức (D08) vào hai tệp để hội đồng đọc một
chỗ. Hai tệp này **chỉ chép trạng thái** từ tệp nguồn, không tự thêm trạng thái nào.

**Làm thế nào:**

1. Lấy số cho D07 bằng lệnh này, chép nguyên đầu ra vào D07:

```bash
.venv/Scripts/python.exe -c "import csv,collections as c; r=list(csv.DictReader(open('BaoCao/VanHoang/du_lieu/20261122_WP4_CODEBOOK_REVIEW_v1.1.csv',encoding='utf-8-sig'))); print(len(r), dict(c.Counter(x['verdict'] for x in r))); d=list(csv.DictReader(open('BaoCao/VanHoang/du_lieu/20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv',encoding='utf-8-sig'))); print(len(d), dict(c.Counter(x['cause'] for x in d)))"
```

   Anh chạy ngày 27/11 ra đúng hai dòng:

```text
15 {'PENDING': 12, 'CAN_SUA': 3}
17 {'guideline_error': 10, 'substantive_clinical_disagreement': 3, 'taxonomy_error': 3, 'unresolved': 1}
```

   Bác sĩ duyệt thêm mã nào thì em làm `CODEBOOK_REVIEW` bản v1.2 có cột ngày và người duyệt, kèm thư hoặc phiếu
   bác sĩ trả về; D07 dẫn bản đó. Không có thì D07 ghi đúng số trên.
2. **D07** `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.1.md`. Dòng 3 ghi «Thay
   20261126_…_v1.0.md (đã rút theo QĐ24)». Bốn mục ngắn:
   - Sổ mã review: `BaoCao/VanHoang/du_lieu/20261122_WP4_CODEBOOK_REVIEW_v1.1.csv` · 3 CAN_SUA (K35, N70, N83), 12
     PENDING.
   - Sổ bất đồng: `BaoCao/VanHoang/du_lieu/20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv` · 17 dòng, đếm theo nguyên
     nhân như đầu ra lệnh trên.
   - Protocol: `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (không phải v1.6) · kiểm workbook:
     `KIEM_TRA_workbook_check_v1.1.txt` của việc 1 và QĐ17. Không dẫn kết quả «DAT» cũ.
   - Thử 10–20 ca mới: «chưa bắt đầu».
3. **D08** `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_ETHICS_AND_CASE_PROVENANCE_v1.1.md`. Dòng 3 ghi «Thay
   20261126_…_v1.0.md (đã rút theo QĐ24)». Ba mục ngắn:
   - Hồ sơ WP6: dẫn **v1.2** của việc 3 (không dẫn v0.1, v1.1).
   - Nguồn ca: vignette tổng hợp, khử định danh theo Quyết định 14 biên bản v1.5 (dòng 227). Chỉ dẫn tệp có thật.
   - Cổng WP6: **đóng**, chờ văn bản phòng khám (QĐ16).
4. Dẫn tên tệp, phiên bản, ngày; không chép lại nội dung. Không viết «ngày ký» cho ai nếu không có chữ ký trong tệp.

**Nghiệm thu — đạt khi:**

- ☐ Có hai tệp v1.1 đúng tên; mỗi tệp dẫn tên tệp, phiên bản, ngày.
- ☐ `grep -c "ĐÃ DUYỆT\|bác sĩ ký" <tệp D07> <tệp D08>` ra `0` cho cả hai (trừ khi em đã nộp bằng chứng ở bước 1).
- ☐ Mọi đường dẫn trong hai tệp mở được: anh `ls` từng đường dẫn, không dòng nào «No such file».
- ☐ Không có câu cấm (xem mục «Không được làm»).

**Nộp:** đẩy hai tệp, nhắn anh để cùng rà.

## Không được làm

- **Không ghi ai đã duyệt, đã ký, đã xác nhận** khi repo không có tệp chứng minh (thư, phiếu, chữ ký).
- **Không tạo dòng mẫu, dòng «minh hoạ», dòng trùng** trong tệp dữ liệu nộp. Chưa có dữ liệu thì để trống và ghi
  «chưa có».
- **Không sửa, không chép đè** tệp đã nộp, raw annotation, gói đã gửi bác sĩ, tệp `KIEM_TRA` cũ. Sửa thì tệp mới,
  phiên bản mới. (Việc 0 là revert theo QĐ24, không phải sửa đè.)
- Không thêm mã vào sổ WP4 v1.1, không xoá mã ngoài sổ khỏi dữ liệu để kiểm ra «DAT».
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup` khi chưa có biên bản sửa protocol.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact`. Gửi dòng nháp cho anh.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» ở bất kỳ tệp nào (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng chữ «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút
ở một bước thì nhắn ngay, đừng đoán. Không có dữ liệu để điền thì nhắn anh, đừng điền cho đủ.

## Từ khó

| Từ | Nghĩa |
|---|---|
| HEAD | Commit mới nhất của nhánh em đang đứng, sau `git pull`. |
| Revert | Lệnh git tạo commit mới gỡ thay đổi của commit cũ; lịch sử cũ vẫn còn. |
| Sổ mã WP4 v1.1 | 15 mã được phép dùng trong pilot (`BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv`). |
| Danh sách 23 mã | Bản cho bác sĩ trước 16/10 (`…SO_MA_CHO_BAC_SI_v1.0` tới `v1.3`); sau đó cắt còn 15. |
| Plausibility | Bảng bác sĩ chấm từng mã khả dĩ cho mỗi ca; khác mã chính. |
| CAN_SUA / PENDING | Bác sĩ đề nghị sửa mô tả mã / chưa có ý kiến bác sĩ. |
| QĐ17 | Quyết định 25/11: giữ sổ 15 mã; «KHONG DAT» ở HEAD là đúng thiết kế. |
| QĐ24 | Quyết định 27/11: không nhận năm tệp nộp 26/11, rút bằng revert, làm lại D07, D08 bản v1.1. |
| «ĐÃ XÁC NHẬN» | Chỉ được ghi khi có tệp thật, số dòng, và dòng đó nói đúng điều em ghi. |
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| Dữ liệu thô | Phiếu bác sĩ trả về. Bất biến: không ai được sửa. |
