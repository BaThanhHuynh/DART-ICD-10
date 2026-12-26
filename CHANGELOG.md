# Changelog

Versions from v1.0 onward, per WP1. Changes to code, data, protocol and results
are listed separately so a result change is never mistaken for a code change.

## Unreleased — 2026-12-26

### Governance

- New rules/ folder: shared team rules in small files (common, AI use, one per work package), following the supervisor guidance of
  2026-07-31 and 2026-11-05 (D01 v1.6 QD46). AGENTS.md stays a personal, git-ignored file.
- DEV-060 replaces the stricter no-AI rule of DEV-059.
- docs/KNOWN_LIMITATIONS.md item 13: the confirmatory run covers one narrow block of the planned grid.

## Unreleased — 2026-12-09

### Data

- BaoCao/BaThanh/file_nop/ sorted into five subfolders (gui_thay, quyet_dinh, huong_dan_thanh_vien, thu_ben_ngoai, wp_ky_thuat); file contents unchanged (no relative links needed fixing). Old-to-new path table in BaoCao/BaThanh/file_nop/README.md.
  Paths updated in live files only (docs, configs, experiments/analyze_pilot.py, tests/test_analyze_pilot.py, governance/WP8_THRESHOLDS.json source fields); history, older changelog entries, DEVIATION_LOG and members' versioned handoffs keep the old paths. No threshold changed.
  governance/MANIFEST.csv regenerated.

## Unreleased — 2026-11-21

### Code and tests

- analyze_pilot validation applies the DEV-056 gates: plausibility and primary codes outside WP4 codebook v1.1 stop it (fa52794).
  A missing debrief row or a missing adjudication row stops it, so the denominator no longer shrinks (DEV-056, fa52794).
  G2 left undetermined only because G1 is undetermined stops the decision path at G1 (DEV-056, fa52794).
  Both reports print M09 on the DEV-013 denominator and on the whole case count, Q-D (DEV-056, fa52794).
- make_fake_pilot.py draws only WP4 codebook v1.1 codes, no YY*/ZZ* (DEV-056, fa52794).
- WP8 logic test v1.1 injects its out-of-codebook code instead of taking it from the fake data (DEV-056, fa52794).

### Governance

- DEV-056 applied_on 2026-11-21; no threshold changed (fa52794).

## Unreleased — 2026-11-16

### Code and tests

- analyze_pilot reads G1b on the 95% case-bootstrap interval and prints Wilson for comparison (DEV-055; c1cc327, 2026-11-18).

### Governance

- WP8_THRESHOLDS.json reading rule for G1b changed to bootstrap_theo_ca_95; no threshold value changed (DEV-055).

### Data

- WP2 master registry v2.2 locked at 726 records, 719 eligible; SHA-256 recorded in DEV-053.
  The 9 legacy_seed records remain under other sources, with abstracts to be supplied separately (DEV-053).

### Protocol

- WP2 screening guideline v2.2 establishes three scope rules and MA_LOAI_E v1.0 as the code table (DEV-054).
  MA_LY_DO v0.1 is retired and retained as history; v2.2 is the B1 training version pending form review (DEV-054).

### Results

- DECISION_WP3 v2.1 wording correction accepted; a dated erratum accompanies the original CRSVP-3 table (DEV-052).
  HNCS has greater missed expert mass in q_mismatch (+97.24% / +92.71% on trees 30 / 40); the conditional
  decision against flat remains 2/12 beneficial and 0/12 harmful (DEV-052).

## Unreleased — 2026-10-21

### Code and tests

- `configs/pilot_analysis.json`: the `_codebook_size` comment no longer says «CHUA CHOT»; it cites
  `WP4_CODEBOOK_v1.0` locked 2026-10-16 (DEV-033) and the current v1.1 (DEV-045), both 15 codes. Comment only:
  `codebook_size` stays 15. Reported by Minh Hien (report 17/10, section 2).

### Protocol

- WP6: dossier v0.6 `BaoCao/VanHoang/file_nop/20261021_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.6.md` (v0.5 unchanged).
  Correction: no ethics committee has accepted the dossier yet and there is no approval certificate; the
  «committee confirmed» line of v0.4 and v0.5 was wrong (corrected by Ba Thanh 21/10). The team's institution has
  no committee in the field, so review goes to an institution-level committee of another organisation (Circular
  43/2024/TT-BYT art. 4(4)). Section 1 cites Circulars 43/2024 and 33/2025; the gate row, the section-7 approval
  row, the summary table and the steps to open the gate are updated. WP6 gate stays closed.

### Governance

- Minutes v1.9 `BaoCao/BaThanh/file_nop/20261021_BIEN_BAN_QUYET_DINH_v1.9.md`: corrects the ethics-committee note
  of v1.8 (v1.8 unchanged); decision to ask the supervisor to contact a committee. Draft letter to the supervisor
  `BaoCao/BaThanh/file_nop/20261021_WP6_THU_GUI_THAY_HDDD_v1.0.md` (Ba Thanh sends it). No DEV row: the deviation
  log has no ethics-committee entry.
- `governance/DEVIATION_LOG.csv`: DEV-015 `applied_on` records the code switch-over and the document-versus-JSON
  test, landed 2026-09-20 in `28a583a` (Minh Hien); only that column changes. Reported by Minh Hien (17/10).

## Unreleased — 2026-10-16

### Code and tests

- WP5 (DEV-048, decision 5a): check script `BaoCao/VanHoang/du_lieu/20261016_WP4_WP5_verify_v0.5.py` reads key
  v0.5; two_supported quota 3-5 instead of 4-5; other checks as v0.4 (16 PASS). v0.4 unchanged.
- WP4/WP5 (DEV-045 to DEV-047, decision 5b): check script `BaoCao/VanHoang/du_lieu/20261016_WP4_WP5_verify_v0.4.py`
  reads codebook v1.1, physician codebook v1.5 and key v0.4 (checks as v0.3; 16 PASS). Form script
  `BaoCao/VanHoang/du_lieu/20261016_WP5_phieu_bac_si_v1.9.py` reads physician codebook v1.5; only the CODEBOOK
  constant and the form numbers change (v1.5, retest v1.3, post-debrief v1.2). Word script
  `BaoCao/VanHoang/du_lieu/20261016_WP5_huong_dan_word_v1.2.py` builds the v1.7 Word copy. v0.3, v1.8, v1.1 unchanged.
- WP8: `experiments/make_fake_pilot.py` (DEV-042) writes `out_of_codebook` and `out_of_codebook_final` when
  the config's `out_of_codebook_flag` is on (new `--config`, default `configs/pilot_analysis.json`). The last two
  cases are out of the codebook (C099 flagged by all three annotators, C100 by two of three), both adjudicated
  out; their ballots are blanked after the random draws, so every other case and every debrief cause is
  unchanged. Flag off: the four CSVs are byte-identical to `pilot_gia_v0.3`.
- WP8: `tests/test_analyze_pilot.py` (DEV-042): hand-built rows and `_fake_tables` carry the column when the
  shipped flag is on; the three flag-off tests set the flag off explicitly instead of relying on the shipped
  config; one new test (two out-of-codebook fake cases; no column with the flag off). 264 tests OK, 1 skipped.
- WP5: `BaoCao/VanHoang/du_lieu/20261016_WP5_phieu_bac_si_v1.8.py` (DEV-042): `doc` reads `out_of_codebook_flag`;
  when it is on, `annotations.csv` gains `out_of_codebook` (from question 2, same source as `wp5_ngoai_so_ma.csv`)
  and the `adjudication.csv` template gains `out_of_codebook_final`. `tao` unchanged (form v1.4).
- WP5: `BaoCao/VanHoang/du_lieu/20261016_WP5_workbook_check_v1.3.py` (DEV-042): with the flag on it accepts the
  dictionary's optional columns (true/false only); self-test 9 checks. The flag itself is turned on by the WP8
  entries above.
- WP5: `BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.6.py` locked on 2026-10-16 (DEV-031); only
  the two draft lines of its header change. Its 2026-10-15 addition `tao --kiem-sau-trao-doi <list.json>`
  builds the post-debrief re-annotation ballots for all three physicians, only the list's cases, in its
  order, after checking `cases_sha256`; `doc` writes round 1 (not an M13 retest).
- WP5: `BaoCao/VanHoang/du_lieu/20261015_WP5_chon_ca_kiem_sau_trao_doi_v1.0.py` picks the re-annotation
  cases from `debrief.csv` (cause guideline_error or taxonomy_error, seeded order) and refuses to
  overwrite its output.
- WP4: `BaoCao/VanHoang/du_lieu/20261016_WP4_phieu_hoi_dong_v1.0.py`: `tao` builds the committee Excel (23
  codes of candidate codebook v0.4, Keep/Drop/Merge list, kept-count cell red above 15, AI-draft review
  columns labelled as such); `doc` reads it back to CSV and refuses a missing decision, a merge without
  a kept target, or more than 15 kept codes.
- WP7: `BaoCao/BaThanh/du_lieu/20261016_WP7_cam_ket_adj01_word_v1.0.py` builds the ADJ01 confidentiality
  commitment (Word) from WP6 dossier v0.3 section 4.
- WP5: `BaoCao/VanHoang/du_lieu/20261016_WP5_phieu_bac_si_v1.7.py` (DEV-036) builds form v1.4: 15-code table from physician
  codebook v1.4; start page step 3 «ghi mã nào» rewritten (B1), examples in X/Y/Z form, rules 6-8
  (ectopic-pregnancy note, K21 and symptom R codes, N70/N73).
- WP5: `BaoCao/VanHoang/du_lieu/20261016_WP5_huong_dan_word_v1.1.py` (DEV-037) builds the Word copy of guideline v1.6 into the v1.4
  package; conversion unchanged from v1.0.
- WP4/WP5: `BaoCao/VanHoang/du_lieu/20261016_WP4_WP5_verify_v0.3.py` (DEV-038) checks the locked codebook, key v0.3 and physician
  codebook v1.4 cell by cell: 16 PASS, 0 FAIL.

### Data

- WP5: training-case key v0.5 `BaoCao/VanHoang/du_lieu/20261016_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.5.csv`
  (DEV-048, option A of 5a): TR11 K35 becomes conditional and the case has_conditional, as D02 and D03 said;
  two_supported 3. v0.4 unchanged.
- WP4: pilot codebook `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv` (DEV-045, decision 5b): only the N70 and
  N83 contradiction_notes cells change, adding the removal of both ovaries in the words proposed by D02 and D03;
  companion `BaoCao/VanHoang/file_nop/WP4_CODEBOOK_v1.1.md`. The WP4 committee approved the new wording the same day.
  v1.0 unchanged.
- WP5: physician codebook `BaoCao/VanHoang/du_lieu/20261016_WP5_SO_MA_CHO_BAC_SI_v1.5.csv` (DEV-045): the same two
  cells. v1.4 unchanged.
- WP5: training-case key v0.4 `BaoCao/VanHoang/du_lieu/20261016_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.4.csv`
  (DEV-046): TR08 adds N83 to design_contradicted, still has_contradicted. v0.3 unchanged.
- WP5: D02 and D03 answered the 5a-5c questions on 2026-10-16, raw text `BaoCao/VanHoang/du_lieu/20261016_WP5_Y_KIEN_5A_5C_THO_v1.0.md`
  (immutable), summary `BaoCao/VanHoang/file_nop/20261016_WP5_Y_KIEN_5A_5C_TONG_HOP_v1.0.md`. Key and codebook unchanged.
- WP7: `ma_an_danh.csv` assigns `ADJ01` on 2026-10-16; the adjudicator accepted (DEV-041).
- WP5: codebook `BaoCao/VanHoang/du_lieu/20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv` locked on 2026-10-16,
  unchanged (DEV-031).
- WP4: pilot codebook `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.0.csv` locked on 2026-10-16 (DEV-033): 15 codes, the ten section-3.6 fields from
  physician codebook v1.3 plus the committee's sentences ([Hội đồng 16/10]), committee_notes, and a
  review_status stating that no physician has reviewed the text word by word.
- WP5: training-case key v0.3 `BaoCao/VanHoang/du_lieu/20261016_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.3.csv`: TR14 and
  TR19 become one_supported after the K81 merge; one_supported 7 is above the DEV-024 cap (DEV-034).
- WP5: debrief of 2026-10-15 in `BaoCao/VanHoang/du_lieu/20261015_WP5_DEBRIEF_v1.0/`: round-1 CSVs copied
  as they were, `debrief.csv` with 10 rows (7 guideline_error, 3 substantive_clinical_disagreement),
  `workbook_check` PASS, case list of 7 in `danh_sach_kiem_sau_trao_doi.json`.
- WP5: re-annotation of the 7 cases by D01-D03 on 2026-10-15 in
  `BaoCao/VanHoang/du_lieu/20261015_WP5_GAN_LAI_SAU_TRAO_DOI_v1.0/`: raw ballots in `phieu_goc/`
  (immutable), 21 ballots and 51 rating rows read by `doc` v1.6, `workbook_check` v1.2 PASS with 0
  violations (DEV-030). D03 was saved outside Excel: 7 KIEM TRA cells empty, as in DEV-028.
- WP5: physician codebook `BaoCao/VanHoang/du_lieu/20261016_WP5_SO_MA_CHO_BAC_SI_v1.4.csv` (DEV-035): the 15 codes and nine
  columns of `WP4_CODEBOOK_v1.0`; only «hướng dẫn v1.3» becomes «hướng dẫn v1.6» (17 cells).

### Protocol

- WP6: dossier v0.5 `BaoCao/VanHoang/file_nop/20261016_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.5.md`: section 7, the
  codebook row (v0.4 still said the codebook was not locked) and the protocol row (pilot set of DEV-047, 5a-5c
  outcome). v0.4 unchanged.
- WP5: pilot set moved to physician codebook v1.5 and locked (DEV-047): guideline v1.7
  `BaoCao/VanHoang/file_nop/20261016_WP5_ANNOTATION_PROTOCOL_v1.7.md` (header, section 1, section 7) with Word copy and
  letter v1.6 in `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.5/` (script v1.9, form v1.5, Word v1.7;
  email body unchanged). Guideline v1.6, letter v1.5 and the v1.4 package folder unchanged.
- WP5: letter v1.5 `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.4/20261016_WP5_THU_GUI_BAC_SI_v1.5.md`
  (DEV-044): Word guideline attached; sending steps use form script v1.8 and checker v1.3. Letter v1.4 unchanged.
- WP8: `configs/pilot_analysis.json` `out_of_codebook_flag` = true (DEV-042, step 2 of DEV-013); its note points
  to DEV-042 instead of «VH-5 CHUA CHOT». Out-of-codebook cases now leave the `in_codebook` denominator of
  M03/G6, M05/G4 and M09/G1 by their adjudicated status. No pilot data exists yet.
- WP5: guideline v1.6 (and Word copy), form v1.4 and letter v1.4 locked on 2026-10-16 (DEV-040), approved by
  Ba Thanh without Van Hoang's review of the wording.
- WP6: dossier v0.4 `BaoCao/VanHoang/file_nop/20261016_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.4.md`: ADJ01 accepted,
  channel chosen; ethics confirmation reported by Ba Thanh, written document not in the repository.
- WP7: reply to the adjudicator `BaoCao/BaThanh/file_nop/20261016_WP7_TRA_LOI_ADJ01_v1.0.md` sent (DEV-041).
- WP5: guideline `BaoCao/VanHoang/file_nop/20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md` locked on
  2026-10-16; only its draft block changes (DEV-031). Letter v1.3 stays draft.
- WP6 (DRAFT): `BaoCao/VanHoang/file_nop/20261016_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.3.md` fills the adjudicator
  row and the access list from decision record v1.5 QD12-14 and updates the pre-pilot checklist to
  2026-10-16; v0.2 is kept. The four unit details stay blank; awaiting Van Hoang's review.
- WP4: committee package `BaoCao/VanHoang/file_nop/20261016_WP4_GOI_HOI_DONG_v1.0/` (letter and Excel),
  deadline 1 day after sending (decision record v1.7 QD3); replaces the unsent letter of 2026-09-23
  section 3.
- WP7: ADJ01 invitation `BaoCao/BaThanh/file_nop/20261016_WP7_GOI_MOI_ADJ01_v1.0/`: agreement in
  principle now, commitment signed when the pilot is scheduled (QD4).
- WP5: D01 retest package `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GAN_LAI_D01_v1.1/`, to send on or
  after 2026-10-28 (QD6): ballot v1.2 by script v1.5, equal part by part to the 2026-10-14 retest ballot
  except `docProps/core.xml`, renamed so it does not share that ballot's name. Its deviation row is
  drafted in the letter, not logged.
- WP5: plan to rebuild the physician codebook, ballots, guideline, verify script and letter on the
  15-code codebook: `BaoCao/VanHoang/file_nop/20261016_WP5_KE_HOACH_DUNG_LAI_15_MA_v1.0.md` (not done yet).
- WP5 (not locked): guideline `BaoCao/VanHoang/file_nop/20261016_WP5_ANNOTATION_PROTOCOL_v1.6.md` and Word copy (DEV-037): 15-code
  codebook, «ghi mã nào» rewritten (B1), four committee rules of 2026-10-16, out-of-codebook example no longer a
  training case. Training key v0.3 unchanged (B2: 5a-5c recorded as findings).
- WP5 (draft): letter `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.4/20261016_WP5_THU_GUI_BAC_SI_v1.4.md` (DEV-039): form v1.4, guideline v1.6.

### Results

- WP8 (synthetic data, no evidential value): fake run with the flag on,
  `BaoCao/MinhHien/du_lieu/20261016_WP8_KET_QUA_PILOT_GIA_v0.6.txt` and skeleton
  `20261016_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.5.md` on new fake data `pilot_gia_v0.4`: the N_ca denominators drop by
  the two out-of-codebook cases and the kappa values move slightly; no go/no-go reading changes from v0.5.
- WP4: committee decision on the 23 candidate codes, entered by Ba Thanh from the committee's reply
  (DEV-032): keep 15, drop 7, merge K81 into K80, in `BaoCao/VanHoang/du_lieu/20261016_WP4_QUYET_DINH_HOI_DONG_v1.0/`
  and `BaoCao/VanHoang/du_lieu/20261016_WP4_SO_MA_UNG_VIEN_v0.5.csv` (only `committee_decision` and
  `committee_notes` change from v0.4). `WP4_CODEBOOK_v1.0` is not locked yet.
- WP5 (descriptive, 7 synthetic cases): disagreement between the three physicians did not fall after
  the debrief; all 7 guideline_error disagreements recurred unchanged, and 5 of 6 sex-only N41
  exclusions were dropped (`BaoCao/VanHoang/file_nop/20261016_WP5_BAO_CAO_GAN_LAI_SAU_TRAO_DOI_v1.0.md`).
- WP3B (wording only, no number of record changed): the DEV-018 supplementary paragraph in
  `docs/DECISION_WP3.md`, `docs/knowledge/tri_thuc_bay.md` §7.5 and
  `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md` now states that missed expert mass rises by +0.043
  to +0.070 in all eight easy family x cell pairs while intersection coverage rises by only +0.006 to
  +0.011, and adds the `high_ambiguity`/`q_mismatch` ranges and the RAPS ranges under OOD and
  overconfident shift (decision record v1.7 QD1; review
  `BaoCao/BaThanh/file_nop/20261015_WP3B_RA_SOAT_BAO_CAO_V1.4_v1.0.md`).

### Governance

- `governance/DEVIATION_LOG.csv`: DEV-048 (key v0.5, decision 5a). `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md`:
  the two codebook lines point to `WP4_CODEBOOK_v1.1`.
- Approvals of 2026-10-16 reported by Ba Thanh in session, recorded in applied_on: WP4 committee on the N70/N83
  wording (DEV-045); Van Hoang on the wording of guideline v1.7 and letter v1.6 (DEV-047). Status lines of
  `WP4_CODEBOOK_v1.1.md`, guideline v1.7 and letter v1.6 updated. Form v1.5 check cells computed in Excel: as designed.
- `governance/DEVIATION_LOG.csv`: DEV-045 (codebook v1.1 and physician codebook v1.5), DEV-046 (key v0.4,
  verify v0.4) and DEV-047 (pilot set on codebook v1.5), from Ba Thanh's decision 5b of 2026-10-16.
  `AGENTS.md` section 5 points to `WP4_CODEBOOK_v1.1`.
- Minutes v1.8 `BaoCao/BaThanh/file_nop/20261016_BIEN_BAN_QUYET_DINH_v1.8.md`. DEV-043: in the WP5 rehearsal the
  11 'leave blank or conditional' clauses accept both answers when labels are compared with the key.
- DEV-042: DEV-013 step 2 decided (out_of_codebook_flag on); ballot reader v1.8 and checker v1.3 done on
  2026-10-16; the WP8 fake-pilot generator, the test fixtures and the flag itself followed the same day.
- `governance/DEVIATION_LOG.csv`: DEV-030 (re-annotation 1 day after round 1, labels seen in the
  debrief) and DEV-031 (lock of form v1.3, codebook v1.3, guideline v1.5).
- `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md`: four outdated status lines (Table 6,
  guideline, baseline details, condition 3) now match the repo.
- `BaoCao/BaThanh/file_nop/20261016_BIEN_BAN_QUYET_DINH_v1.7.md`: A1(a) wording, receipt of Tri Tam's
  packages, committee deadline of 1 day, ADJ01 invitation, Van Hoang's deadline, D01 retest from
  2026-10-28. The four unit details and the group decisions B1-B3 stay open.
- `governance/DEVIATION_LOG.csv`: DEV-032 (committee decisions entered by the team lead from the
  committee's reply; original kept outside the repo), DEV-033 (lock of WP4_CODEBOOK_v1.0) and DEV-034
  (training key v0.3, quota relaxed).
- `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md`: the codebook line points to the locked
  `WP4_CODEBOOK_v1.0`.
- `governance/MANIFEST.csv` regenerated with `governance/generate_manifest.py` after all edits of the day
  (before: 108 files added and 11 changed since the previous manifest).
- `governance/DEVIATION_LOG.csv`: DEV-035 to DEV-039 (WP5 rebuilt on the 15-code pilot codebook; group
  decisions B1, B2 and N73 of 2026-10-16).

## Unreleased — 2026-10-14

### Code and tests

- WP5: `BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.4.py`: `doc` reports how many case sheets
  have an empty KIEM TRA cell (ballot saved outside Excel, so formulas carry no computed value) and
  names the files; v1.3 skipped its 'Xong' check on those sheets silently (DEV-028). On the three
  round-1 ballots it flags 40 sheets (D02, D03) and writes CSVs byte-identical to v1.3. `tao` is
  unchanged; v1.3 is kept.
- WP5: `BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.5.py`: `tao --gan-lai <list.json>` builds
  the round-2 ballot (M13): only the list's primary annotator, only its cases, in its seeded order,
  after checking `cases_sha256`; hidden cell F3 = 2 and `doc` writes that round. Round-1 ballots built
  by v1.5 equal v1.4 part by part (except `core.xml`); `doc` v1.5 on the round-1 ballots gives the same
  CSVs. Tested on a copy filled with D01's round-1 answers: 17 ballots, round 2, merged with round 1
  `workbook_check` PASS; with round-2 dates 6 days after round 1, 17 violations (DEV-011). Ballot:
  `BaoCao/VanHoang/file_nop/20261014_WP5_GOI_GAN_LAI_D01_v1.0/`.
- WP5 (DRAFT, not locked): `BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.6.py` reads codebook
  v1.3; the 'Bat dau' sheet adds the 'which codes to rate' sentence, the contradicted rule and the
  sex/age rule (QD-C), and the no-fixed-ratio sentence. Ballots v1.3 differ from v1.2 only in the
  'Bat dau' and 'So ma' sheets; the 20 case sheets are identical; `doc` gives the same round-1 CSVs.

### Data

- WP5: round 1 of the physician rehearsal in `BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0/`:
  raw ballots D01-D03 v1.2 in `phieu_goc/` (immutable), 60 ballots and 176 rating rows read by
  `doc` v1.4, `workbook_check` v1.2 PASS with 0 violations (`KIEM_TRA_workbook_check.txt`).
- WP5: `ma_an_danh.csv`: D01-D03 `da_cap`, `ngay_cap` 2026-10-14 (DEV-027).
- WP5: round 2 (D01 retest, 17 cases) in `BaoCao/VanHoang/du_lieu/20261014_WP5_VONG2_v1.0/`: raw
  ballot in `phieu_goc/`, 17 ballots and 53 rating rows read by `doc` v1.5. Run the same day as round
  1: `workbook_check` v1.2 on rounds 1 and 2 FAIL with 17 violations, all DEV-011, kept as they are
  (DEV-029).

- WP5 (DRAFT, not locked): `BaoCao/VanHoang/du_lieu/20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv`: the
  exclusion column of N41, N70, N83, N94, O00 adds '(only when the narrative points to this code)';
  the other 202 cells equal v1.2.

### Protocol

- WP5 (DRAFT, not locked, for the debrief): guideline v1.5 (`20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md`,
  section 3 adds the no-fixed-ratio sentence), letter v1.3 (`20261014_WP5_GOI_GUI_BAC_SI_v1.3/`), and
  the cover note `20261014_WP5_DE_XUAT_SUA_SAU_VONG2_v1.0.md` with options for the design key (TR11,
  TR08, design_A_cond) and their measured effect on the case-type quota. The key is not changed.

### Results

- WP5: retest list by `experiments/select_retest.py`: 17/20 cases of D01 (TR04, TR12, TR17 have no
  primary code), a finding to report under SAP M13 condition 2. Report and debrief list:
  `BaoCao/VanHoang/file_nop/20261014_WP5_BAO_CAO_VONG1_v1.0.md`.
- WP5: round-2 retest numbers, descriptive only because the retest came 0 days after round 1
  (DEV-029): primary code 17/17, class labels 52/53, JS 0 on 17/17, Spearman 1.0
  (`ON_DINH_mo_ta.txt`). They measure recall, not stability. Report:
  `BaoCao/VanHoang/file_nop/20261014_WP5_BAO_CAO_VONG2_v1.0.md`.

### Governance

- DEV-027 (package v1.2 sent and round 1 run before Van Hoang's review; Ba Thanh approves the O00 and
  N94 clauses as sent) and DEV-028 (ballots filled with openpyxl; `doc` v1.4).
- DEV-029: round 2 run the same day as round 1, against DEV-011; Ba Thanh accepts it for lack of time,
  numbers descriptive only, DEV-011 unchanged for the pilot.

## Unreleased — 2026-10-13

### Code and tests

- WP4/WP5: `BaoCao/VanHoang/du_lieu/20261013_WP4_WP5_verify_v0.2.py` reads key v0.2 and allows the
  allocation of DEV-024 (two_supported 4-5, has_conditional 3-5, new case type out_of_codebook 0-1
  with its own rule). 15 PASS, 0 FAIL on key v0.2; the v0.1 script is untouched and still gives
  15 PASS on key v0.1.
- WP5: `BaoCao/VanHoang/du_lieu/20261013_WP5_phieu_bac_si_v1.1.py` reads codebook v1.1 and names the
  ballots `..._v1.1.xlsx`. Layout, formulas, drop-downs, protection and the `doc` reader are
  unchanged: formulas, data validations, sheet protection and conditional formatting of ballot D01
  v1.1 equal v1.0 by XML comparison; only seven text cells of the codebook sheet differ.
- WP5: `BaoCao/VanHoang/du_lieu/20261013_WP5_phieu_bac_si_v1.2.py`: `doc` now refuses a case sheet
  whose hidden case id (F1) or annotator id (F2) is empty, instead of writing empty ids. A ballot
  re-saved without hidden column F was read by v1.1 with 20 empty ids and is now refused on all 20
  sheets; the AI01 ballot with ids still gives byte-identical CSVs. `tao` is unchanged, so ballots
  stay v1.1. The v1.1 email now points to `doc` of v1.2.
- WP5: `BaoCao/VanHoang/du_lieu/20261013_WP5_phieu_bac_si_v1.3.py` differs from v1.2 only in the
  codebook path (v1.2) and the ballot file names (`..._v1.2.xlsx`); `doc` is unchanged.

### Data

- `BaoCao/VanHoang/du_lieu/20261013_WP5_SO_MA_CHO_BAC_SI_v1.1.csv`: codebook for physicians. Seven
  cells differ from v1.0 (conditional_notes of K30, K35, K80, K85, N83; contradiction_notes of K80,
  N83). Wording from section 6.2 of the AI01 report; not yet reviewed by Van Hoang.
- `BaoCao/VanHoang/du_lieu/20261013_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.2.csv`: only TR17
  (insufficient to out_of_codebook) and TR20 (two_supported to has_conditional, K58 supported, K59
  conditional) differ from v0.1. The case narratives are unchanged.
- `BaoCao/VanHoang/du_lieu/20261013_WP5_SO_MA_CHO_BAC_SI_v1.2.csv`: contradiction_notes of all 23
  codes reclassified under QD-E (DEV-025); 35 cells differ from v1.1 (19 contradiction_notes, 16
  conditional_notes). Reasons per clause in
  `BaoCao/VanHoang/file_nop/20261013_WP5_DE_XUAT_SO_MA_v1.2.md`; not yet reviewed by Van Hoang.

### Protocol

- `BaoCao/VanHoang/file_nop/20261013_WP5_ANNOTATION_PROTOCOL_v1.3.md` replaces v1.2: section 2 now
  defines supported, conditional and contradicted as decided in QD-C to QD-F of the AI01 rehearsal
  report; v1.2 stays as it was. Training-set allocation now deviates from table 7.1 of the 31/07
  guidance (DEV-024).
- `BaoCao/VanHoang/file_nop/20261013_WP5_GOI_GUI_BAC_SI_v1.1/`: ballots D01-D03 and the email,
  rebuilt for guideline v1.3 and codebook v1.1; the v1.0 package stays as it was. Not sent: it waits
  for Van Hoang's review of the codebook wording.
- `BaoCao/VanHoang/file_nop/20261013_WP5_GOI_GUI_BAC_SI_v1.2/`: ballots D01-D03 rebuilt for
  codebook v1.2, equal to v1.1 except the 35 codebook cells, and letter v1.2 (guideline v1.4,
  codebook v1.2, K35 example). Not sent.
- `BaoCao/VanHoang/file_nop/20261013_WP5_ANNOTATION_PROTOCOL_v1.4.md` replaces v1.3: the example in
  section 2 changes from N83 (ovary removed) to K35 (appendix removed), because the old one broke the
  merged-site rule; section 1 points to codebook v1.2 and section 7 names the post-debrief release
  v1.5 (DEV-026). No rule changes; v1.3 stays as it was.

### Results

- QD4 of minutes v1.6 applied: the randomized-versus-non-randomized APS figures in
  `docs/DECISION_WP3.md`, `docs/knowledge/tri_thuc_bay.md` 7.5 and
  `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md` now quote the DEV-018 supplementary
  comparison of Tri Tam's WP3B report v1.3, with the two corrections of QD4: the negative
  `ood_cross_chapter` precision result is kept, and each text says the old figures came from
  one shared draw of U. No raw result, of-record table or WP3 conclusion changes.

### Governance

- DEV-024 added to `DEVIATION_LOG.csv`. `ARTIFACT_STATUS.csv` is unchanged: it does not track the
  WP5 files that the new ones replace.
- DEV-025 and DEV-026 added to `DEVIATION_LOG.csv`.

## Unreleased — 2026-10-12

### Code and tests

- WP5: `BaoCao/VanHoang/du_lieu/20261012_WP5_phieu_bac_si_v1.0.py` builds one Excel
  ballot per physician (one sheet per case, drop-down lists, a check cell enforcing the
  rules of annotation protocol v1.2 sections 3-5) and reads filled ballots back into the
  workbook v1.2 CSV tables with the standard library only. Checked in Excel 16: ten
  scenarios give the expected messages; a filled ballot read back passes
  `workbook_check --du-lieu` with 0 violations.

### Protocol

- WP5 physician package `BaoCao/VanHoang/file_nop/20261012_WP5_GOI_GUI_BAC_SI_v1.0/`:
  ballots D01-D03 and a paste-ready email replacing the 23/09 invitation, whose dates
  have passed. No rule of protocol v1.2 changes.

### Results

- `results/wp3b_dev018_supplementary_20260929/` scientifically accepted (minutes v1.6
  QD3): LF hash receipt passes, one cell re-run from scratch matches all 400 rows, the
  impact figures of Trí Tâm's WP3B report v1.3 reproduce with independent code. Against
  the old U the randomized APS/RAPS means move beyond 3 paired MCSE in 89 of 96 pairs;
  the decision table is unchanged (APS/RAPS outside G2).

### Governance

- Minutes v1.6 (`BaoCao/BaThanh/file_nop/20261012_BIEN_BAN_QUYET_DINH_v1.6.md`): DEV-023
  signed (QD1); DEV-018 application accepted, including the keyword-only `dataset_seed`
  and the `u_scheme` label (QD2). `DEVIATION_LOG.csv` `applied_on` of DEV-018 and DEV-023
  extended; `ARTIFACT_STATUS.csv` row of the supplementary run set to
  `complete_scientifically_accepted`. The three wording changes of QD4 are not applied yet.

## Unreleased — 2026-10-04

### Code and tests

- WP3B (Trí Tâm, PR #11, merged 2026-10-04): DEV-018 applied. U is drawn from
  `default_rng([method.seed, dataset_seed, stream])`; `dataset_seed` has no default in
  `build_case_sequences`, `run_method_on_cases` or `calibrate_case_sequences` (minutes v1.5
  QD1); `run_metadata.json` records `PYTHONHASHSEED` and `u_scheme`. The frozen-snapshot
  test now skips on any runtime other than the one that froze it; an in-process check
  covers the deterministic families everywhere.
- WP8 (Minh Hiền, PR #12, merged 2026-10-02): `q_vote` entropy (QD8); `--retest-list`
  mandatory on real data with a round 2 (QD4, DEV-023), synthetic folders carry
  `DU_LIEU_GIA.txt`; the G5b handling of QD5 printed in both reports.

### Results

- `results/wp3b_dev018_supplementary_20260929/`: APS/RAPS, 12 unbalanced cells × 200
  seeds, supplementary, not of-record. Pending the independent review (DEV-020).

### Governance

- `DEVIATION_LOG.csv`: `applied_on` of DEV-018 and DEV-023 brought up to date;
  `ARTIFACT_STATUS.csv` row for the supplementary results. `MANIFEST.csv` rebuilt in a
  commit of its own.
- Restored by Trí Tâm (QD10): five reports and the delegated author input of 18/09,
  byte-identical to `649b850`; the 31/07 report docx back to the 05/09 version
  (`894ab6c`, which is a commit, not a blob as minutes v1.5 says).

## Unreleased — 2026-09-29

### Protocol and docs

- WP5 (Văn Hoàng, 2026-09-21): annotation workbook **v1.2**
  (`BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/`) and annotation protocol
  **v1.2**, rebuilt because v1.1 never existed (DEV-016). VH-5 step 2 answered in a
  file of the guideline trial without turning on the pilot flag; VH-6 answered with
  option (a); `retest_primary_annotator = "D01"` filled in `configs/pilot_analysis.json`.
- WP4 (Văn Hoàng, 2026-09-23): the 15-code shortlist files renamed to
  `20260916_WP4_SO_MA_UNG_VIEN_v0.1/v0.2`; the name `WP4_CODEBOOK_v1.0.*` is reserved
  for the locked codebook, which does not exist yet. Merged candidate table
  `20260923_WP4_SO_MA_UNG_VIEN_v0.3.csv` carries all ten required fields for 23 codes.
  **Still not locked:** `committee_decision` is empty on all 23 rows and no clinician
  has reviewed the clinical content.
- Governance (Bá Thành, 2026-09-23, minutes v1.3): `D01` co-signed; VH-6 recorded as
  **DEV-021**; the byte-identical duplicate `20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0_1.md`
  removed.
- WP2 and WP3-supplement (Trí Tâm, commit `2b14e23`, merged 2026-09-24): search
  protocol **v1.2**; the 69-record exclusion audit confirmed by the human reader with no
  reinstatement; blind 30-record reading resolved as 17 include / 10 exclude / 3
  pre-viewed, the last three pending Minh Hiền. Still **3 of 7** databases and the
  novelty matrix of-record stays **v0.3**. WP3B baseline report **v1.2** and the
  DEV-018 review package with a candidate patch.
- Governance (Bá Thành, 2026-09-26, minutes v1.4): DEV-018 candidate signed off, **not
  yet applied to production**; the 20 synthetic WP5 training cases confirmed outside the
  WP6 ethics gate, for the guideline trial only; `history/` stays tracked.
- WP4 (2026-09-26): `20260926_WP4_SO_MA_UNG_VIEN_v0.4.csv` adds seven clinical-review
  columns drafted by an **AI assistant acting as a clinician — not a clinician review**. The
  22 columns of v0.3 are unchanged except `review_status`. It proposes 17 codes (the 15 of
  v0.3 plus N83 and O00), above the 15-code ceiling, so the committee has to cut.
  `committee_decision` is still empty on all 23 rows.
- Governance (Bá Thành, 2026-09-29, minutes v1.5): the DEV-018 patch must drop the
  `dataset_seed = 0` default; bit-identical checks run on Python 3.13 + numpy 2.5.3
  (`uv.lock`); `--retest-list` becomes mandatory on real data; KQ-11 keeps 20 test–retest
  cases (option b); the debrief label change recorded as **DEV-022**; Q1 stands, the
  extended panel is not part of M02; `q_vote` approved. Two stale «not done» notes in
  `governance/WP8_THRESHOLDS.json` and go/no-go §1.1 corrected, no threshold changed. The
  physician invitation and committee letter filled in, not yet sent. Decisions 11–14: the
  physicians get `20260929_WP5_SO_MA_CHO_BAC_SI_v1.0.csv` (23 codes, the nine definition columns
  of v0.3), protocol v1.2 section 1 points to it; the ID-to-name table is held by the team lead
  (protocol section 9 and the letter corrected); `ADJ01` is an independent fourth clinician;
  WP6 access list set. `.gitignore` now ignores every `.venv*/`.

### Code and tests

- `tests/test_randomized_u.py` and `tests/fixtures/dev018_deterministic_baseline.json`
  (commit `2b14e23`): the five DEV-018 acceptance tests. Until the patch lands, tests
  1–3 fail by design; test 5 needs `PYTHONHASHSEED=0`.
- `experiments/decision_report.py` (commit `2b14e23`): records runtime only; the
  replayed decision tables are byte-identical.
- `governance/generate_manifest.py` (Bá Thành, 2026-09-26): files git ignores are no
  longer hashed (`git check-ignore`). They exist on one machine only, so every other
  clone reported them as removed. The next rebuild drops `AGENTS.md`, `PHAN_CONG.md`
  and five `*.egg-info` files. New `tests/test_generate_manifest.py` (2 tests).
  `MANIFEST.csv` itself is **not** rebuilt yet — see
  `BaoCao/BaThanh/du_lieu/20260926_TONGHOP_DOI_SOAT_MANIFEST_v0.1.md` §4.

## Unreleased — 2026-09-19

Locked or approved items are marked as such; everything else is still a draft.

### Protocol and docs

- WP2 (Trí Tâm, commit `649b850`): search protocol **v1.1**, 30/30 PubMed and arXiv
  queries exported, record registry v0.5 with 668 stable IDs, screening sheets
  Trí Tâm v0.7 and Bá Thành v0.5, partial PRISMA v0.5, a blind 30-record
  reading sheet v0.2 and a 48-record exclusion audit v0.3. No decision is blank
  any more: **191 include / 477 exclude**.
  **640 of those decisions were made by an AI assistant under delegation, not by a
  human reader (DEV-017).** Still **3 of 7** databases; Scopus, Web of Science,
  IEEE and ACM remain null, not zero. No full text of a new record has been read,
  so the novelty matrix stays at **v0.3** and no novelty claim is permitted.
- WP3-supplement: baseline report **v1.1**, risk ablation split into an of-record
  and a supplementary table, and a one-cell randomized-U A/B on 200 paired
  datasets. Computed from the stored raw grids; nothing was re-run, and neither
  the of-record results nor the generator changed (DEV-012 stands).
- WP4 (Văn Hoàng, commit `9fa5089`, uploaded 2026-09-16 22:55):
  `WP4_CODEBOOK_v1.0.csv` and `.md`, 23 candidate codes with a 15-code shortlist
  proposal across chapters A, K and N. **The name overstates the state:**
  `committee_decision` is empty on all 23 rows, the document itself records that
  an AI assistant drafted it and Văn Hoàng has not reviewed the clinical content,
  and the filename carries no date prefix as §10 of `AGENTS.md` requires. The
  codebook is **not** locked.

### Governance

- DEV-017 added and approved: WP2 screening was delegated to an AI assistant on
  2026-09-18 instead of two independent human readers. Recorded rather than
  reversed, because Trí Tâm disclosed it in full and the blind reading sheet and
  the exclusion audit that restore compliance are already prepared.
- `ARTIFACT_STATUS.csv`: new row for the delegated screening sheet v0.7, whose
  `must_not_be_used_for` names the independent-reader gap directly.
- DEV-018 added and approved conditionally: the randomized score families (APS,
  RAPS) resample U per `dataset_seed` instead of reusing one draw across every
  repetition. Bounded by option A of DEV-012 — of-record raw is never replaced,
  re-runs go to a new directory and are labelled supplementary — and no decision
  cell can flip, because APS and RAPS are already excluded from G2 under DEV-008.
  Five listed tests must pass before the production patch lands; not applied yet.
- DEV-019 added and approved: the `impact` field of a deviation row is frozen at
  approval, later progress belongs in `applied_on`, and a changed decision gets a
  new row. Applied retroactively to DEV-006 and DEV-008, whose approved `impact`
  text was overwritten in commit `e16ecaa` by a 2026-09-12 progress update: the
  approved wording is restored and the newer wording moved to `applied_on`. No
  column and no second governance file were added.
- `ARTIFACT_STATUS.csv`: `results/wp3b_confirmatory_20260911` moved from
  `complete_pending_scientific_review` to `complete_scientifically_accepted`,
  three days behind the DEV-008 acceptance it should have tracked; new row for the
  F-01 comparison protocol v1.1, signed 2026-09-19 after Minh Hiền agreed the
  three-tier rule on 2026-09-15.
- DEV-020 added and approved: coordination of Trí Tâm's work (WP2, WP3
  supplement) passes to Minh Hiền from 2026-09-19, with Trí Tâm still doing
  the work. The independent-review role for WP3B deliberately does not move:
  Bá Thành keeps it, so DEV-008 is not weakened after the fact and the five
  tests required by DEV-018 still have an independent verifier. Assignment
  tables updated in `AGENTS.md` §9.1/§9.3 and
  `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.1.
- Decision record: `BaoCao/BaThanh/file_nop/20260919_BIEN_BAN_QUYET_DINH_v1.2.md`.
- `MANIFEST.csv` regenerated after drifting to 147 added and 1 changed.

### Tests

- Unchanged at 181 passing. No production code changed in this period.

## Unreleased — 2026-09-16

Locked or approved items are marked as such; everything else is still a draft.

### Code

- WP3-supplement baselines through `build_family_sequence`: LAC grid family,
  opt-in minimum-score set-target CP, partial-max CP, Monte Carlo CP
  (`dart_icd_v2/target_baselines.py`, DEV-008).
- `experiments/run_v2.py` records commit, dirty state, UTC timing, elapsed time
  and source/config hashes in `run_metadata.json` for new runs (DEV-006).
- `experiments/decision_report.py` rejects `all_runs.csv`, partial checkpoints,
  duplicate rows, mixed settings and incomplete seed streams (DEV-009).
- `experiments/analyze_pilot.py` and `experiments/make_fake_pilot.py` (WP8 H3).
- `experiments/analyze_pilot.py` validates the pilot schema before computing any
  statistic and stops on a violation; both VH-5 branches are installed behind
  `out_of_codebook_flag`; a float-summation-over-a-set defect of the same class as
  DEV-012 was found and fixed in `js_divergence`.
- `experiments/select_retest.py`: M13 retest selection. Refuses to run while
  `retest_primary_annotator` is unset, so the 20-case list cannot be hand-picked.
- `tests/test_analyze_pilot.py`: the out-of-codebook guard test now sets the
  denominator itself instead of borrowing the value shipped in
  `configs/pilot_analysis.json`, which holds a decided value from DEV-013 onward.

### Tests

- 59 to 181 passing.

### Results

- `results/wp3b_smoke_20260910/`: 12 cells × 2 seeds, `smoke_test` only.
- `results/wp3b_confirmatory_20260911/`: the supplementary grid, 12 cells × seeds
  0..199, calibration 150, test 300, locked gamma, `PYTHONHASHSEED=0`.
  Scientifically accepted 2026-09-16 (DEV-008) after an independent re-check by
  Minh Hiền: checklist F4 10/10, paired MCSE 0.016× the unpaired SE, 12/12 blocks
  byte-identical source, 0 of 7200 `hncs` rows off the locked gamma. CP
  comparators stay out of G2. G2 reads **2/12** on this grid and on the of-record
  pass, on the same two `q_mismatch` cells.

### Protocol and docs

- WP2: search protocol v1.0, 20-candidate novelty matrix v0.1, one completed
  AI-assisted screening sheet (v0.2) and the second reader's sheet (Bá Thành).
  The two agree on 17/20 records. The three disagreements were resolved by the
  team lead on 2026-09-11 (WP2-015 kept for full text; WP2-018 and WP2-019
  excluded): 18 kept, 2 excluded. Consensus table
  `20260911_WP2_SCREENING_CONSENSUS_v1.0.csv`, matrix v0.2 without the two
  excluded records. Trí Tâm has not yet confirmed.
  The second sheet was re-saved as UTF-8 with LF; one byte (the "è" in
  "Candès") was in a Windows code page.
- WP8: statistical analysis plan **locked at v1.0** (2026-09-10), power
  analysis v0.1, WP3B statistical review, pilot schema v0.2.
- WP8 go/no-go v1.0 amended before any pilot data: G1 no longer uses the JSD
  90th percentile (DEV-010); test–retest interval is 14 days and the retest list
  is generated after round 1 by a pre-locked rule (DEV-011). Decision record:
  `BaoCao/BaThanh/file_nop/20260911_WP8_BIEN_BAN_QUYET_DINH_v1.0.md`.
- WP4/WP5/WP6: AI-prepared drafts for Văn Hoàng in `BaoCao/VanHoang/`: 23
  candidate codes, MedicalGraph coverage audit, codebook draft, 20 synthetic
  training cases, data/ethics dossier. Not reviewed by Văn Hoàng or clinicians.
  **Unchanged since 2026-09-11.** No codebook v1.0, no clinician has annotated a
  case, and the ethics dossier has not been submitted.
- WP2 continued: direct exports from **3 of 7** databases (arXiv, PubMed, ACL
  Anthology), 18 full texts compared, novelty matrix v0.3, partial PRISMA. Scopus,
  Web of Science, IEEE and ACM are null, and 586 new records are not yet screened,
  so no novelty claim is permitted and the matrix is not at v1.0.
- WP3-supplement: baseline report **v1.0** and a side-by-side table printing both
  `intersection_coverage` and `missed_expert_mass` for all 12 cells.
- WP8 go/no-go v1.0 amended a second time on 2026-09-16, still before any pilot
  data: new §1.1 reads G3b, G5a, G5b and G1c by confidence interval only, without
  the 8-point margin of §1 (DEV-014); every threshold moved to
  `governance/WP8_THRESHOLDS.json` as the single machine-readable source
  (DEV-015). Decision record:
  `BaoCao/BaThanh/file_nop/20260916_WP8_BIEN_BAN_QUYET_DINH_v1.1.md`.
- `configs/pilot_analysis.json`: `out_of_codebook_denominator` locked to
  `in_codebook` (DEV-013). The flag itself stays `false` pending Văn Hoàng, so no
  current behaviour changes.
- `docs/KNOWN_LIMITATIONS.md`: open limitation 11 added for DEV-012.

### Governance

- DEV-007 backfilled: it was described in v2.1.1 but never logged.
- DEV-008 approved with a reading-rule condition, DEV-009 approved; `configs/wp3b`
  and the WP3B CP implementations moved from `review_pending` to `complete`.
- DEV-010 and DEV-011 added and approved. DEV-001 to DEV-007 approved; no
  deviation is pending.
- `ARTIFACT_STATUS.csv`: novelty matrix moved from `not_started` to `draft`.
- DEV-012 recorded by Trí Tâm: synthetic case generation consumes RNG draws in
  unsorted `frozenset` order, so one NumPy seed can yield different cases across
  Python hash seeds. Decided 2026-09-16: keep the of-record results, leave the
  generator alone, and carry it as a permanent limitation, because the two passes
  flip no decision.
- DEV-013 to DEV-016 added and approved on 2026-09-16, all before any pilot data.
- DEV-008 moved from conditional approval to scientific acceptance.
- `ARTIFACT_STATUS.csv`: `Annotation protocol v1.1` and `Pilot workbook v1.1`
  corrected from `complete` to `not_found` — neither file exists in the repository
  or in the handover zip (DEV-016). New row for `governance/WP8_THRESHOLDS.json`.
- `MANIFEST.csv` regenerated after drifting to 186 added and 8 changed: **650
  files**, `--check` clean.
- `governance/MANIFEST.csv` regenerated; `--check` passes.

## v2.1.1 — 2026-09-05

### Protocol

- Locked `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md`: table 10.2 of the 31/07 guidance as
  numeric thresholds for a 100-case, 3-clinician pilot, signed and dated while
  no pilot case exists.
- Added `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md`. The allowed/not-allowed claim table is
  binding from today; paper positioning stays open until WP2 delivers the
  novelty matrix.
- Added `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md` with the figure-to-script-to-raw-
  data-to-commit traceability table required by guidance 14.3.

### Governance

- `.gitattributes` pins the working tree to LF. Without it, a Windows checkout
  with `core.autocrlf=true` made `generate_manifest.py --check` fail on an
  untouched clone (DEV-007).
- Regenerated `governance/MANIFEST.csv` (280 files) on that single line-ending
  policy. The previous manifest hashed `configs/` as LF and `results/*.csv` as
  CRLF, so it could not verify on any checkout. No file content changed.
- DEV-006 records that `run_metadata.json` omits the commit hash and run time.
- `ARTIFACT_STATUS.csv` gained rows for the go/no-go rules and the draft gap
  statement.

### Docs

- Added `BaoCao/`, one folder per member with `file_nop/` for the report and
  `du_lieu/` for the data behind it, and moved the leader deliverables into
  `BaoCao/BaThanh/file_nop/`. Section 4.1 of the assignment document and every
  path reference now point there; of-record protocol and results stay in
  `docs/`, `governance/` and `results/`.
- `BaoCao/BaThanh/file_nop/BAOCAO_TONGHOP_2026-09-05.md`: first leader synthesis
  report.
- Corrected the stale test counts: `README.md` said 30 passing and the v2.1.0
  entry below said 7 to 45. The tree runs 59.

## v2.1.0 — 2026-09-01

### Protocol

- Locked the WP1/WP3 design and analysis plan in
  `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` **before** running the
  confirmatory grid.
- Gamma selection is now leak-free: it runs on a seed stream disjoint from the
  confirmatory one (`seed_offset`), uses the pre-registered utility
  `U(C) = E|C| + lambda_T E[R_T(C)] + lambda_E E|C \ A_sup|`, and is written to
  `governance/LOCKED_PARAMETERS.json` before any confirmatory config exists.
  `select_gamma.py` refuses to lock when the validation offset overlaps the
  confirmatory stream.

### Code

- Added `dart_icd_v2/crsvp.py`: CRSVP and CRSVP-r from Mortier et al., AISTATS
  2026 (arXiv:2501.19038v3), exposed as nested families so DART's dual-risk CRC
  calibrates them on identical datasets and seeds.
- Eq. 8 is solved by an additive-cost tree knapsack instead of the paper's
  composition enumeration (see DEV-001). Roughly 20x faster than a naive port
  and verified equal to exhaustive enumeration.
- Added randomized APS/RAPS variants (`randomize`, `seed` on `MethodSpec`).
- Added `seed_offset` to the runner and recorded it in `run_metadata.json`.
- Result rows now carry `max_complexity` and `randomize`, so every row is
  traceable to the method that produced it.
- Added `experiments/select_gamma.py`, `experiments/make_confirmatory_configs.py`
  and `experiments/decision_report.py`.

### Governance

- Added `governance/`: manifest generator with `--check`, `ARTIFACT_STATUS.csv`
  marking Simulation v1 as `smoke_test` and the delivered Simulation v2 as
  `preliminary_simulation`, and `DEVIATION_LOG.csv`.

### Results

- Existing result directories are untouched. New runs write to
  `results/validation_gamma/` and `results/confirmatory/`.
- 30- and 40-label blocks raised from 50 and 10 repetitions to 200.

### Tests

- 7 to 59 passing.

## v2.0.0

- Replaced the v1 easy synthetic generator.
- Added 12/30/40-label balanced and unbalanced trees.
- Added 1–3 label expert sets and noisy multi-annotator aggregation.
- Added long-tail, q mismatch, OOD, temperature shift, and annotation-noise scenarios.
- Added APS/RAPS-like score families.
- Added risk ablations and subgroup coverage metrics.
- Added paired Monte Carlo summaries, MCSE, Pareto analysis, sharding, checkpoints, and merge tooling.
- Executed 200-repetition 12-label confirmation blocks and 30/40-label scale checks.

## v1.0.0

- Prototype core: hierarchy, HNCS closure, dual-risk calibration, annotation
  validation, Simulation v1. Simulation v1 is a smoke test and is not
  experimental evidence.
