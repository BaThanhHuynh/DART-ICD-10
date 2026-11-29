---
name: dart-pilot
description: Dùng khi sửa experiments/analyze_pilot.py hoặc chạy test pilot của DART-ICD-10. Chạy `PYTHONHASHSEED=0 .venv/Scripts/python.exe -m unittest tests.test_analyze_pilot` và tra bản đồ hàm thay vì đọc trọn tệp ~2.000 dòng.
---

## Lệnh

Từ gốc repo:

- Test pilot: `PYTHONHASHSEED=0 .venv/Scripts/python.exe -m unittest tests.test_analyze_pilot 2>&1 | tail -4`
- Cả bộ test (AGENTS.md §3): `PYTHONHASHSEED=0 .venv/Scripts/python.exe -m unittest discover -s tests -v`
- Chạy phân tích: `.venv/Scripts/python.exe experiments/analyze_pilot.py --data <thư mục> [--config] [--decision-table]
  [--retest-list] [--thresholds] [--report-md] [--note]`

## Đầu ra mong đợi

`Ran 168 tests in …s` rồi `OK`, mã 0 (đo 29/11/2026).

## Bản đồ hàm `experiments/analyze_pilot.py` (dòng bắt đầu, đo 29/11/2026)

Làm mới khi lệch: `grep -n "^def " experiments/analyze_pilot.py`. Đọc bằng `Read` offset/limit.
```
91 _clause_node · 101 load_codebook · 107 load_thresholds
228 wilson · 239 verdict · 261 js_divergence · 294 _average_ranks · 309 spearman · 329 fleiss_kappa
358 krippendorff_alpha · 395 quantile · 410 bootstrap_ci
440 _read · 445 _as_bool · 449 _codes · 460 load_pilot · 477 check_retest_list · 509 _parse_date · 516 validate
662 _truncate · 675 disagreement_cases · 688 m01_guideline_taxonomy · 699 kappa_units · 720 _vote · 730 kappa_of
736 m02_kappa · 743 _majority · 747 _ooc_denominator · 765 case_status · 790 m03_insufficient · 810 _final_sets
830 m05_multi_support · 835 m09_substantive · 846 _q_sup · 861 m06_js_values · 879 m06_m11_tail
888 select_retest_cases · 933 spearman_units · 946 pooled_spearman · 951 m07_spearman · 960 m10_units
977 m10_class_label_retest · 993 raw_agreement · 1013 retest_primary_code · 1037 retest_jaccard
1066 q_vote_entropy · 1106 _pooled_rate · 1111 read_g2
1148 _fmt_rate · 1155 _num · 1159 _ci · 1163 _rate · 1169 _m12 · 1176 _holds · 1182 read_ci_only · 1209 _clause
1215 go_nogo · 1314 _row_status · 1325 decision_path · 1363 _role_text · 1377 _summary · 1388 _entropy2
1392 analyse · 1511 _count · 1518 report · 1673 _vi · 1680 _rel · 1687 _summary_md · 1698 _role_md · 1712 report_md
1948 sha256_file · 1953 main
```

## Bẫy đã gặp

- Thiếu `PYTHONHASHSEED=0` → `test_5` DEV-018 đỏ giả (`docs/knowledge/tri_thuc_bay.md` §7.12).
- Ngưỡng go/no-go chỉ lấy từ `governance/WP8_THRESHOLDS.json`; sửa ngưỡng = sửa cả `WP8_GO_NOGO_RULES_v1.0.md` và
  `DEVIATION_LOG.csv` trong cùng một commit (AGENTS.md §4).

## Không làm

- Không gõ cứng ngưỡng trong `analyze_pilot.py`; không `Read` trọn tệp.
