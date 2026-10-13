# Bản đồ repo DART-ICD-10

> Tách từ `AGENTS.md` §4 ngày 11/10/2026 để giữ `AGENTS.md` dưới trần 12 KB (`CLAUDE.md` §12) — tệp đó nạp lại ở
> mọi lượt, tệp này chỉ mở khi cần tìm mã. **Luật cứng của governance vẫn nằm ở `AGENTS.md` §4.**

## BD.1 Mã nguồn và thư mục

| Đường dẫn | Nội dung |
|---|---|
| `dart_icd_v2/core.py` | `ICDHierarchy` · `hierarchy_nested_closure_sequence` · `calibrate_dual_risk` · `evaluate_predictions` |
| `dart_icd_v2/families.py` | 🔴 `build_family_sequence` — **cổng vào duy nhất** cho mọi họ tập |
| `dart_icd_v2/crsvp.py` | Baseline CRSVP / CRSVP-r (Mortier et al., AISTATS 2026, arXiv:2501.19038v3) |
| `dart_icd_v2/baselines.py` | `flat_nested_sequence` |
| `dart_icd_v2/hierarchy.py` | Sinh cây tổng hợp: `build_synthetic_hierarchy(n_labels, shape)` |
| `dart_icd_v2/simulation.py` | `Scenario` · `MethodSpec` · `generate_cases` · `run_method_on_cases` |
| `dart_icd_v2/analysis.py` | `summarize` · `pareto_frontier` |
| `experiments/` | `run_v2.py` · `select_gamma.py` · `decision_report.py` · `merge_shards.py` |
| `configs/` | Cấu hình JSON cho từng khối chạy |
| `results/` | Kết quả thô + summary. `results/confirmatory/` là bộ of-record |
| `governance/` | Khoá phiên bản WP1 (xem BD.2) |
| `tests/` | 11 tệp, **181 test** |
| `docs/document/` | Hai `.docx` hướng dẫn gốc 31/07 — nguồn chân lý cho WP1–WP11 |

## BD.2 Tệp governance

| Tệp | Vai trò |
|---|---|
| `WP8_THRESHOLDS.json` | 🔴 Nguồn **duy nhất** của mọi ngưỡng go/no-go + quy tắc đọc CI (DEV-015). Sửa một ngưỡng = sửa cả tệp này, cả `WP8_GO_NOGO_RULES_v1.0.md`, cả `DEVIATION_LOG.csv`, trong **cùng một commit** |
| `MANIFEST.csv` | Mọi tệp bàn giao + SHA-256 + người phụ trách. Sinh lại: `python governance/generate_manifest.py`; kiểm không ghi đè: `--check` |
| `ARTIFACT_STATUS.csv` | Mỗi artifact **được dùng vào việc gì** và **cấm dùng vào việc gì** |
| `DEVIATION_LOG.csv` | Mọi sai lệch protocol. Hiện có DEV-001…DEV-020. 🔴 `impact` **đóng băng tại lúc duyệt** — tiến độ về sau ghi ở `applied_on`, quyết định đổi thì thêm dòng mới, không sửa dòng cũ (DEV-019) |
| `LOCKED_PARAMETERS.json` | γ đã chọn theo (cây, kịch bản) + luật chọn + hash của summary validation |

## BD.3 Ánh xạ sang sơ đồ thư mục đánh số của tài liệu hướng dẫn (mục 14.2)

Repo giữ bố cục gói Python thông thường: `00_governance/` → `governance/` · `06_simulation/` → `dart_icd_v2/`,
`configs/`, `experiments/`, `tests/` · `08_analysis/` → `results/`, `experiments/decision_report.py` ·
`10_releases/` → git tag + `MANIFEST.csv`.
