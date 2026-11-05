# WP11 — Khung manuscript và bảng truy vết (v0.2)

- **Ngày:** 2026-09-05 (v0.1) · 2026-11-05 (v0.2: Hình 1 bỏ chữ «Pareto» theo GVHD mục 5.3; còn lại giữ nguyên v0.1)
- **Người viết:** Bá Thành (trưởng nhóm)
- **Nhiệm vụ:** T3 trong `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.3
- **Nguồn cấu trúc:** mục 13.1 (8 phần) và 13.2 (gói supplementary) của
  `docs/document/DART_ICD_HuongDan_ChiTiet_CacViec_TiepTheo_31-07-2026.docx`
- **Trạng thái:** v0.1 — khung và nguồn số liệu. Chưa viết nội dung. Định vị bài còn để
  ngỏ, xem `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md`.

---

## 1. Tám phần, kèm nguồn số liệu sẽ dùng

Cột «Nguồn số liệu» là phần bắt buộc của T3: mỗi phần phải chỉ ra số liệu lấy từ đâu, và
nói rõ nguồn đó **đã có** hay **chưa có**.

| # | Phần | Nội dung bắt buộc (13.1) | Nguồn số liệu | Trạng thái nguồn |
|---|---|---|---|---|
| 1 | Introduction | Giới hạn của single-gold; nhiệm vụ differential diagnosis; contribution statement thận trọng | κ hai bác sĩ và khoảng cách ID/độc lập của MedicalGraph: `so_lieu_chot.json` (κ = 0,4706 mức 3 ký tự, n = 189; Hit@1 = 3,31% trên tập độc lập so với 87,67% cùng phân phối) | **Đã có** (repo MedicalGraph, có bám SHA-256) |
| 2 | Related Work | Expert disagreement; partial/ambiguous labels; CRC; hierarchical CP; NLP lâm sàng tiếng Việt | `BaoCao/TriTam/du_lieu/WP2_NOVELTY_MATRIX_v1.0.csv` + `.md` | 🔴 **Chưa có** — WP2, Trí Tâm |
| 3 | Benchmark | Nguồn ca; taxonomy; annotation; `A_sup`/`A_cond`/`q_vote`/`q_sup`; agreement; ethics | `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv`; 20 ca WP5; pilot 100 ca; hồ sơ WP6 | 🔴 **Chưa có** — WP4/5/6, Văn Hoàng |
| 4 | Method | Base model; họ HNCS/Flat; hai loss; hiệu chỉnh nhiều rủi ro | `dart_icd_v2/families.py`, `dart_icd_v2/crsvp.py`, `docs/SIMULATION_PROTOCOL_V2.md` | **Đã có** |
| 5 | Theory | Tối ưu DP; tính lồng nhau; áp dụng split CP/CRC và giới hạn | `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md`; DEV-001 trong `governance/DEVIATION_LOG.csv` (knapsack trên cây thay cho liệt kê tổ hợp) | **Đã có** — phần chứng minh formal còn phải viết |
| 6 | Experiments | Simulation; ID/OOD; baseline; ablation; kiểm định thống kê | `results/confirmatory/` (12 ô × 200 dataset ghép cặp), `results/validation_gamma/`, `docs/DECISION_WP3.md` | **Đã có** cho họ tập hiện tại; 🔴 **thiếu** 3 nhóm baseline WP3-bổ sung |
| 7 | Discussion | Ý nghĩa của bất đồng; limitation; **không** phải clinical coding hay chẩn đoán | `docs/KNOWN_LIMITATIONS.md`, `governance/ARTIFACT_STATUS.csv` | **Đã có** |
| 8 | Conclusion | Kết luận trong phạm vi bằng chứng | Bảng claim trong `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md` §3 | **Đã có** phần claim; định vị chờ WP2 |

**Hệ quả đọc được ngay:** hai phần **Related Work** và **Benchmark** hiện không có một
dòng số liệu nào. Bài không nộp được trước khi WP2 và WP4–WP6 xong — đây là ràng buộc lịch,
không phải ràng buộc viết lách.

---

## 2. Bảng truy vết — hình/bảng → script → raw data → commit

Quy tắc 14.3 của tài liệu hướng dẫn: mỗi hình và bảng trong manuscript phải truy ngược
được về script và raw data. Bảng dưới là bản khoá đầu tiên của ràng buộc đó.

| Ký hiệu dự kiến | Nội dung | Script sinh ra | Tệp raw data | Commit |
|---|---|---|---|---|
| **Bảng 1** | Bảng quyết định 12 ô (HNCS vs flat, HNCS vs CRSVP-3) | `experiments/decision_report.py` | `results/confirmatory/decision_table.csv` (12 dòng) | `8473730` |
| **Bảng 2** | So sánh ghép cặp đầy đủ kèm MCSE | `experiments/decision_report.py` | `results/confirmatory/paired_comparisons.csv` (336 dòng) | `8473730` |
| **Bảng 3** | γ đã khoá cho 12 ô và utility validation | `experiments/select_gamma.py` | `governance/LOCKED_PARAMETERS.json` + `results/validation_gamma/simulation_v2_summary.csv` (SHA-256 ghi trong tệp khoá) | `8c26976` |
| **Hình 1** | Đánh đổi set size × missed expert mass (kèm tree complexity), ô `q_mismatch`, đủ flat · HNCS · CRSVP-3 — **không** gọi là trội Pareto; vẽ lại từ `paired_comparisons.csv` (kiểm toán `20261105_WP3_KIEM_TOAN_KET_LUAN_HNCS_v1.0.md`) | `experiments/run_v2.py` | `results/confirmatory/unbalanced_30__q_mismatch/pareto_q_mismatch_unbalanced_30.png` + `pareto_frontier.csv` | `8473730` |
| **Hình 2** | Rủi ro theo phương pháp (intersection coverage, missed expert mass) | `experiments/run_v2.py` | `results/confirmatory/<ô>/risk_overview.png` | `8473730` |
| **Hình 3** | Sụp đổ của họ dựa điểm số dưới `overconfident_shift` (cov 0,254 so với 0,959) | `experiments/decision_report.py` | `results/confirmatory/unbalanced_30__overconfident_shift/simulation_v2_summary.csv` | `8473730` |
| **Bảng 4** | Ma trận tính mới | *(chưa có)* | `BaoCao/TriTam/du_lieu/WP2_NOVELTY_MATRIX_v1.0.csv` | — |
| **Bảng 5** | Agreement ba mức (chương · 3 ký tự · mã đầy đủ) | *(chưa có)* `experiments/analyze_pilot.py` | dữ liệu pilot | — |
| **Bảng 6** | Ba nhóm baseline WP3-bổ sung | *(có số, chưa dựng bảng)* | `results/wp3b_confirmatory_20260911/`, `results/wp3b_dev018_supplementary_20260929/`; báo cáo `BaoCao/TriTam/file_nop/20261014_WP3B_BASELINE_REPORT_v1.4.md` | — |
| **Hình 4** | PRISMA flowchart của rà soát WP2 | *(chưa có)* | log sàng lọc WP2 | — |

🔴 **Một lỗ hổng truy vết đã phát hiện.** `results/confirmatory/<ô>/run_metadata.json`
hiện ghi config, seed, số lần lặp và số worker, nhưng **không** ghi commit hash lẫn thời
gian chạy. Quy tắc 14.3 đòi cả bốn. Bảng trên vá tạm bằng cách tra commit qua
`git log -- results/confirmatory`, nhưng cách đó chỉ đúng khi kết quả được commit đúng một
lần. Ghi thành DEV-006 và giao WP3-bổ sung (Trí Tâm) sửa `experiments/run_v2.py`.

---

## 3. Gói supplementary (13.2) — trạng thái

| Mục | Trạng thái |
|---|---|
| Annotation guideline và phiếu gán nhãn | Cho buổi thử: hướng dẫn v1.5, phiếu v1.3, sổ mã bác sĩ v1.3, khoá 16/10 (DEV-031). Protocol v1.1 không có trên đĩa (DEV-016). Bản cho pilot chờ sổ mã WP4 |
| Sổ mã và taxonomy tree | Sổ mã pilot `WP4_CODEBOOK_v1.1` (15 mã, khoá 16/10, DEV-033; N70, N83 sửa theo D02, D03, hội đồng duyệt chữ mới, DEV-045); chữ lâm sàng các ô khác chưa bác sĩ duyệt từng chữ |
| Novelty matrix | 🔴 Chưa có — WP2 |
| Simulation configuration và raw results | **Đã có** — `configs/`, `results/`, `MANIFEST_SHA256.txt` |
| Full baseline details và hyperparameters | CRSVP + flat + HNCS; ba nhóm WP3-bổ sung set-min CP, partial-max CP, Monte Carlo CP (DEV-008) và risk ablation đã có. Chưa có credal-region (hướng dẫn ghi «nếu khả thi») |
| Data card, model card, ethics statement | 🔴 Chưa có — WP6 |
| Code tạo prediction set và calibration | **Đã có** — `dart_icd_v2/` |

---

## 4. Điều kiện mở phần viết

Không mở phần viết nội dung (v0.2 trở đi) trước khi cả ba điều kiện dưới đây đạt:

1. WP2 nộp ma trận tính mới → chốt định vị bài (T1) → Introduction và Related Work có chỗ dựa.
2. Pilot chạy xong và quy tắc go/no-go `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md` cho ra một quyết định → Benchmark có số.
3. WP3-bổ sung xong 3 nhóm baseline → Experiments không bị phản biện «thiếu baseline». *Đạt (16/10): đã có số; báo
   cáo WP3B v1.4 chờ Bá Thành ký; credal-region chưa có.*
