# Khoá phiếu v1.3, sổ mã v1.3, hướng dẫn v1.5 — nháp chờ duyệt

- **Ngày:** 2026-10-16 · **Người soạn:** trợ lý (Claude) theo lệnh Bá Thành
- ✅ **Bá Thành duyệt nguyên văn 16/10. Đã áp dụng 16/10** (mục 5 bước 1–4). Chưa commit.
- **Theo:** tệp bìa `20261014_WP5_DE_XUAT_SUA_SAU_VONG2_v1.0.md` mục 3; phiếu chủ trì mục 6 bước 6.
- **Ngày khoá:** 2026-10-16. Đây là ngày đã ghi vào DEV-030 («as locked on 2026-10-16»). Đổi ngày này thì
  phải sửa cả DEV-030 trước khi commit.

## 1. Phạm vi

| # | Khoá | Tệp | Thay cho | Nội dung có đổi khi khoá không |
|---|---|---|---|---|
| 1 | Phiếu v1.3 | `du_lieu/20261014_WP5_phieu_bac_si_v1.6.py` | phiếu v1.2 (`…_v1.5.py`) | Không. Chỉ đổi hai dòng «NHAP» trong chú thích đầu tệp |
| 2 | Sổ mã v1.3 | `du_lieu/20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv` | sổ mã v1.2 | Không. Tệp CSV không có dòng nháp; ngày khoá ghi ở dòng sai lệch và CHANGELOG |
| 3 | Hướng dẫn v1.5 | `file_nop/20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md` | hướng dẫn v1.4 | Không. Chỉ đổi khối 🟡 NHÁP ở đầu tệp. Bản Word đã gửi không có chữ «NHÁP», giữ nguyên |

**Cố ý ngoài phạm vi:**
- Thư v1.3 (`file_nop/20261014_WP5_GOI_GUI_BAC_SI_v1.3/`): chưa gửi. Lần gán lại dùng thư ở phiếu chủ trì
  mục 6 bước 4. Thư v1.3 vẫn là nháp, tới khi gửi gói đầy đủ.
- Đáp án 5a–5c: nhóm quyết sau. Mỗi phương án được chọn cần một dòng sai lệch riêng (tệp bìa mục 3).
- 17 chỗ «hướng dẫn v1.3» trong sổ mã: vẫn chờ Văn Hoàng (tệp bìa mục 1).
- Ví dụ TR17 ở hướng dẫn mục 5: giữ nguyên trong v1.5 đã dùng. Đổi ở bản sau (nhật ký 15.9).

Script v1.6, kể cả chế độ `--kiem-sau-trao-doi` thêm ngày 15/10, đã vào commit `5f64553` (15/10 18:16).
Ba phiếu gán lại được dựng từ bản này. Khoá nghĩa là khoá đúng bản đó.

## 2. Sửa trong tệp khi khoá

**2.1. `du_lieu/20261014_WP5_phieu_bac_si_v1.6.py`, dòng 27 và 31** (chú thích không dấu, giữ đúng kiểu
cũ):

- `v1.6 (14/10/2026, NHAP - chua khoa, cho buoi trao doi): sua sau vong 1` →
  `v1.6 (14/10/2026, KHOA 16/10/2026 sau buoi trao doi 15/10, DEV-031): sua sau vong 1`
- `15/10/2026 (van NHAP): them` → `15/10/2026: them`

**2.2. `file_nop/20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md`, dòng 3–5:** thay ba dòng 🟡 NHÁP bằng:

```
- **Khoá:** 2026-10-16, sau buổi trao đổi 15/10 (DEV-031). Soạn 14/10 theo báo cáo vòng 1 mục 4
  (`20261014_WP5_BAO_CAO_VONG1_v1.0.md`). Bác sĩ đã dùng bản này (Word) ở lần gán lại 15/10 (DEV-030).
```

**2.3. Sổ mã v1.3:** không sửa.

## 3. Dòng sai lệch DEV-031 (nháp, tiếng Anh như các dòng trước)

- **id:** DEV-031 · **date:** 2026-10-16 · **work_package:** WP5 · **category:** protocol
- **description:** Physician form v1.3 (ballot script BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.6.py),
  codebook BaoCao/VanHoang/du_lieu/20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv and guideline
  BaoCao/VanHoang/file_nop/20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md are locked on 2026-10-16 and replace
  form v1.2, codebook v1.2 and guideline v1.4. Changes as drafted on 2026-10-14
  (BaoCao/VanHoang/file_nop/20261014_WP5_DE_XUAT_SUA_SAU_VONG2_v1.0.md section 1, items 1-3): the 'Bat dau'
  sheet adds which codes to rate, the contradicted rule, the sex/age rule and the no-fixed-ratio sentence;
  the exclusion column of N41, N70, N83, N94 and O00 adds '(only when the narrative points to this code)';
  guideline section 3 rule 1 adds the no-fixed-ratio sentence. At locking only the draft lines of the
  script and the guideline change. Letter v1.3 and the key (items 5a-5c) stay draft.
- **reason:** The debrief of 2026-10-15 (BaoCao/VanHoang/du_lieu/20261015_WP5_DEBRIEF_v1.0/debrief.csv)
  classified 7 of the 10 discussed disagreements as guideline_error, and the physicians chose 'leave blank'
  for the sex/age question and 'no fixed ratio' for the split question, as drafted. The re-annotation of
  2026-10-15 (DEV-030) already used these drafts.
- **impact:** Form, codebook and guideline for the next physician round. The re-annotation did not reduce
  disagreement on the 7 cases: all 7 debrief disagreements recurred unchanged
  (BaoCao/VanHoang/file_nop/20261016_WP5_BAO_CAO_GAN_LAI_SAU_TRAO_DOI_v1.0.md). Locking records what was
  used and makes no claim that the changes work. No change to A_sup, A_cond, q_vote, q_sup, the key or any
  threshold.
- **approved_by:** [Ba Thanh, ngày duyệt] · **applied_on:** 2026-10-16 (draft lines of the v1.6 script and
  guideline v1.5 replaced)

`impact` đóng băng lúc duyệt (DEV-019), nên xin đọc kỹ câu thứ hai trước khi duyệt.

## 4. CHANGELOG.md — mục mới trên cùng

`CHANGELOG.md` chưa có mục cho việc 15/10. Nháp dưới đây gồm cả việc 15/10 mà lần khoá dựa vào:

```
## Unreleased — 2026-10-16

### Code and tests

- WP5: `BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.6.py` locked on 2026-10-16 (DEV-031); only
  the two draft lines of its header change. Its 2026-10-15 addition `tao --kiem-sau-trao-doi <list.json>`
  builds the post-debrief re-annotation ballots for all three physicians, only the list's cases, in its
  order, after checking `cases_sha256`; `doc` writes round 1 (not an M13 retest).
- WP5: `BaoCao/VanHoang/du_lieu/20261015_WP5_chon_ca_kiem_sau_trao_doi_v1.0.py` picks the re-annotation
  cases from `debrief.csv` (cause guideline_error or taxonomy_error, seeded order) and refuses to
  overwrite its output.

### Data

- WP5: codebook `BaoCao/VanHoang/du_lieu/20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv` locked on 2026-10-16,
  unchanged (DEV-031).
- WP5: debrief of 2026-10-15 in `BaoCao/VanHoang/du_lieu/20261015_WP5_DEBRIEF_v1.0/`: round-1 CSVs copied
  as they were, `debrief.csv` with 10 rows (7 guideline_error, 3 substantive_clinical_disagreement),
  `workbook_check` PASS, case list of 7 in `danh_sach_kiem_sau_trao_doi.json`.
- WP5: re-annotation of the 7 cases by D01-D03 on 2026-10-15 in
  `BaoCao/VanHoang/du_lieu/20261015_WP5_GAN_LAI_SAU_TRAO_DOI_v1.0/`: raw ballots in `phieu_goc/`
  (immutable), 21 ballots and 51 rating rows read by `doc` v1.6, `workbook_check` v1.2 PASS with 0
  violations (DEV-030). D03 was saved outside Excel: 7 KIEM TRA cells empty, as in DEV-028.

### Protocol

- WP5: guideline `BaoCao/VanHoang/file_nop/20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md` locked on
  2026-10-16; only its draft block changes (DEV-031). Letter v1.3 stays draft.

### Results

- WP5 (descriptive, 7 synthetic cases): disagreement between the three physicians did not fall after
  the debrief; all 7 guideline_error disagreements recurred unchanged, and 5 of 6 sex-only N41
  exclusions were dropped (`BaoCao/VanHoang/file_nop/20261016_WP5_BAO_CAO_GAN_LAI_SAU_TRAO_DOI_v1.0.md`).

### Governance

- `governance/DEVIATION_LOG.csv`: DEV-030 (re-annotation 1 day after round 1, labels seen in the
  debrief) and DEV-031 (lock of form v1.3, codebook v1.3, guideline v1.5).
```

## 5. Thứ tự áp dụng sau khi duyệt

1. Sửa mục 2.1 và 2.2. Kiểm: `git diff` trên hai tệp chỉ có đúng các dòng đó.
2. Kiểm script v1.6 vẫn chạy sau khi sửa chú thích: dựng lại ba phiếu gán lại vào scratchpad, so từng
   phần với ba phiếu đã gửi (trừ `core.xml`).
3. Thêm DEV-031 vào `governance/DEVIATION_LOG.csv`. Kiểm: đọc lại bằng `csv`, 9 cột.
4. Thêm mục 4 vào `CHANGELOG.md`.
5. Commit cùng DEV-030, `phieu_goc/` và `KIEM_TRA_workbook_check.txt` của thư mục gán lại, và báo cáo so
   sánh. 5 CSV gán lại đã vào commit `5f64553`. `MANIFEST.csv`: Bá Thành tự làm.
