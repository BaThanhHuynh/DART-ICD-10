"""Week 06 / 6.3: original-response kappa; read-only inputs, new JSON/MD outputs.

Requires numpy and openpyxl. Run from any directory with --output-dir pointing
to a NEW directory. --check compares calculations against the submitted JSONs.
Does not edit screening, PRISMA, responses, or decisions.
"""
import argparse
import csv
import hashlib
import json
import math
import platform
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "BaoCao/TriTam/du_lieu"
DATE = "2026-10-19"
STEM = "20261019_WP2_"
LABELS = ["giữ", "loại", "chưa chắc"]
B = 100_000
SEED = 20261019
HIEN = ROOT / "BaoCao/MinhHien/du_lieu/20261013_WP2_DOC_MU_30_MinhHien.xlsx"
LIMIT = (
    "Trước khi đọc (13/10), Hiền đã biết tổng số câu trả lời của Trí Tâm "
    "(giữ / loại / để trống) qua phiếu góp ý 02/10 và 04/10, và đã đọc nhận xét "
    "của Trí Tâm về 7 bài được các phiếu trước nêu tên (đã loại khỏi kappa). "
    "Hiền không mở tệp sàng lọc v0.13/v0.14 trước khi đọc. AI chỉ dịch và tóm tắt, "
    "không gợi ý giữ/loại."
)


def read_json(name):
    return json.loads((DATA / name).read_text(encoding="utf-8-sig"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def workbook_rows(path):
    w = load_workbook(path, read_only=True, data_only=False)
    try:
        assert w.sheetnames == ["Phieu"]
        rows = list(w["Phieu"].values)
        assert len(rows) == 31
        assert rows[0] == ("stt", "title", "abstract", "decision", "ly_do",
                           "ngay_doc", "ai_assist", "da_tiep_xuc")
        return rows
    finally:
        w.close()


def summarize(pairs):
    matrix = np.zeros((3, 3), dtype=int)
    for a, b in pairs:
        matrix[a, b] += 1
    n = len(pairs)
    margins_a, margins_b = matrix.sum(axis=1), matrix.sum(axis=0)
    po = Fraction(int(np.trace(matrix)), n)
    pe = sum(Fraction(int(a * b), n * n) for a, b in zip(margins_a, margins_b))
    kappa = None if pe == 1 else float((po - pe) / (1 - pe))
    return matrix, float(po), float(pe), kappa


def paired_bootstrap(pairs):
    # Resample articles, retaining the two ratings together, not readers separately.
    rng = np.random.Generator(np.random.PCG64(SEED))
    sample = pairs[rng.integers(0, len(pairs), size=(B, len(pairs)))]
    po = (sample[:, :, 0] == sample[:, :, 1]).mean(axis=1)
    left = np.stack([(sample[:, :, 0] == j).mean(axis=1) for j in range(3)], axis=1)
    right = np.stack([(sample[:, :, 1] == j).mean(axis=1) for j in range(3)], axis=1)
    pe = (left * right).sum(axis=1)
    valid = pe < 1
    k = (po[valid] - pe[valid]) / (1 - pe[valid])
    # Cross-check the first 100 replicates by an independent rational-count route.
    for i in range(100):
        _, a, _, value = summarize(sample[i])
        assert abs(a - po[i]) < 1e-14
        if valid[i]:
            assert abs(value - (po[i] - pe[i]) / (1 - pe[i])) < 1e-14
    return {
        "method": "paired article bootstrap; percentile 2.5% and 97.5%; numpy quantile linear",
        "resamples": B, "seed": SEED, "generator": "numpy.random.PCG64",
        "sample_size_each": len(pairs), "confidence_level": 0.95,
        "undefined_kappa_replicates": int((~valid).sum()),
        "undefined_rule": "Exclude pe=1 replicates only from kappa quantiles; report their number. Never impute zero.",
        "observed_agreement_ci95": np.quantile(po, [.025, .975], method="linear").tolist(),
        "kappa_ci95": np.quantile(k, [.025, .975], method="linear").tolist(),
        "valid_kappa_replicates": int(valid.sum()),
    }


def calculate():
    eligibility_path = "20261005_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.0.json"
    eligibility = read_json(eligibility_path)
    mapping_path = "20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.2.json"
    ids = read_json(mapping_path)["sample_order_ids"]
    raw_path = DATA / "20260923_WP2_BLIND_RESPONSE_TriTam_v0.1.md"
    raw = {}
    for line in raw_path.read_text(encoding="utf-8-sig").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) == 6 and cells[1].isdigit():
            raw[int(cells[1])] = {"decision": cells[3], "reason": cells[4]}
    assert sorted(raw) == list(range(1, 31))
    with (DATA / "20260917_WP2_BLIND_READING_30_v0.2.csv").open(encoding="utf-8-sig", newline="") as f:
        blind = list(csv.DictReader(f))
    hien = workbook_rows(HIEN)
    assert len(blind) == len(ids) == 30 and len(set(ids)) == 30
    sources = [HIEN, raw_path, DATA / eligibility_path, DATA / mapping_path,
               DATA / "20260917_WP2_BLIND_READING_30_v0.2.csv",
               DATA / "20261016_WP2_BLIND_FOLLOWUP_v1.0.json"]
    source_hashes = {p.relative_to(ROOT).as_posix(): sha(p) for p in sources}
    eligible = eligibility["eligible_ids"]
    excluded = eligibility["excluded_before_second_response"]
    assert len(eligible) == 20 and len(excluded) == 10
    assert set(eligible).isdisjoint(excluded) and set(eligible + excluded) == set(ids)
    rows, exposed = [], []
    for stt, (rid, h, b) in enumerate(zip(ids, hien[1:], blind), 1):
        assert h[0] == stt
        assert h[1] == b["title"] and h[2] == b["abstract"]
        assert h[6] == "extraction" and h[5] == "2026-10-13"
        assert h[7] in ("có", "không")
        if h[7] == "có":
            exposed.append(rid)
        if rid in eligible:
            assert raw[stt]["decision"] in LABELS and h[3] in LABELS
            rows.append({"stt": stt, "record_id": rid,
                         "TriTam_original": raw[stt]["decision"],
                         "MinhHien_original": h[3]})
    assert [x["record_id"] for x in rows] == eligible
    assert set(exposed) <= set(excluded)
    pairs = np.array([[LABELS.index(x["TriTam_original"]), LABELS.index(x["MinhHien_original"])] for x in rows])
    matrix, po, pe, kappa = summarize(pairs)
    original = read_json("20261016_WP2_BLIND_FOLLOWUP_v1.0.json")
    assert abs(kappa - original["pre_adjudication"]["unweighted_three_category_kappa"]) < 1e-14
    assert po == original["pre_adjudication"]["observed_agreement"]
    assert pe == original["pre_adjudication"]["chance_agreement"]
    assert kappa == float(Fraction(33, 173))
    assert matrix.tolist() == [[0, 0, 0], [3, 6, 0], [11, 0, 0]]
    decided = [x for x in rows if "chưa chắc" not in (x["TriTam_original"], x["MinhHien_original"])]
    agreements = [x["record_id"] for x in decided if x["TriTam_original"] == x["MinhHien_original"]]
    disagreements = [x["record_id"] for x in decided if x["TriTam_original"] != x["MinhHien_original"]]
    assert disagreements == original["remaining_disagreements"]
    reasons = []
    for rid in excluded:
        recognized = rid in {"WP2-002", "WP2-010", "WP2-020"}
        reasons.append({
            "record_id": rid,
            "reason": ("Trí Tâm đã xem trước và nhận ra bài trong phản hồi gốc 23/09."
                       if recognized else
                       "Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3."),
            "authority": "PhieuGopY_20261004_TriTam_Tuan04, việc 4.3; xác nhận lại ở PhieuGopY_20261017_TriTam_Tuan06, việc 6.3",
            "local_trace": eligibility_path,
            "evidence_scope": ("Phản hồi gốc nhận diện bài đã xem." if recognized else
                               "Dẫn quyết định loại trước của phiếu 04/10 qua eligibility v1.0; không khẳng định phiếu 02/10 hay 04/10 là nơi đầu tiên nêu tên bài. Bản DOCX cũ không còn tại đường dẫn đã cung cấp.")
        })
    ci = paired_bootstrap(pairs)
    # Independent enumeration of the empirical bootstrap law (three nonzero cells).
    # This is a check of bootstrap computation, not an exact population CI.
    law = defaultdict(float)
    for c in range(21):
        for b in range(21 - c):
            u = 20 - c - b
            weight = math.factorial(20) / math.factorial(c) / math.factorial(b) / math.factorial(u)
            weight *= .3 ** c * .15 ** b * .55 ** u
            e = Fraction(c * (b + c), 400)
            if e != 1:
                law[float((Fraction(c, 20) - e) / (1 - e))] += weight
    exact_percentiles = []
    for target in [.025, .975]:
        cumulative = 0.
        for value, mass in sorted(law.items()):
            cumulative += mass / sum(law.values())
            if cumulative >= target:
                exact_percentiles.append(value)
                break
    assert np.allclose(ci['kappa_ci95'], exact_percentiles, rtol=0, atol=1e-14)
    result = {
        "created_on": DATE, "task": "6.3", "stage": "original_responses_before_adjudication",
        "source_sha256_raw_bytes": source_hashes,
        "source_hash_discrepancy": {
            "assignment_expected_download_sha256": "c7c7b82af3e286ff4e20660988f0674a2ffaa353e040eb9aa7f2b4409d65737e",
            "repo_xlsx_sha256": sha(HIEN),
            "resolution": "Read repo source as requested. On 19/10 compared original Downloads copy (expected hash) with repo: all 31 x 8 cell values/formulas identical. Byte identity is NOT claimed.",
            "differing_zip_parts": ["docProps/core.xml", "xl/workbook.xml", "xl/worksheets/sheet1.xml"],
            "comparison_is_session_evidence": True,
        },
        "mapping_check": "30/30 title and abstract exact; stt 1..30 in original mapping order",
        "n": 20, "labels": LABELS, "row_reader": "TriTam", "column_reader": "MinhHien",
        "confusion_matrix": matrix.tolist(),
        "row_totals": matrix.sum(axis=1).tolist(), "column_totals": matrix.sum(axis=0).tolist(),
        "observed_agreement": po, "chance_agreement": pe,
        "unweighted_three_category_kappa": kappa, "kappa_exact_fraction": "33/173",
        "ci95": ci,
        "uncertain_counts": {"TriTam": 11, "MinhHien": 0},
        "uncertain_rule": "Uncertain is a third nominal category, not missing and not recoded to include/exclude. Counts also reported separately.",
        "jointly_decided_subset": {"n": len(decided), "agreement_count": len(agreements),
                                   "agreement_fraction": len(agreements) / len(decided),
                                   "agreement_ids": agreements, "disagreement_ids": disagreements,
                                   "interpretation": "Descriptive selected subset only; not a replacement for the 20-article kappa."},
        "ai_assist": {"TriTam": "extraction", "MinhHien": "extraction"},
        "ai_assist_scope": "Readers declare translation/summarization only, no keep/exclude suggestions. TriTam declaration received 14/10 in BLIND_FOLLOWUP; MinhHien in original XLSX.",
        "analysis_assistance": "AI extraction, calculation and report drafting; no new screening decisions or adjudication.",
        "MinhHien_pre_exposure_limitation_verbatim": LIMIT,
        "exposed_by_MinhHien": exposed, "exposed_outside_exclusion": [],
        "exclusions": reasons, "original_pairs": rows,
        "post_disclosure_11_used": False, "consensus_complete": False,
        "limitations": [
            "Only 20 prespecified eligible articles; large sampling uncertainty and asymmetric category use (11 vs 0 uncertain).",
            "Percentile interval is approximate and conditional on the empirical paired sample; it does not repair prior exposure, AI assistance, or selection of 20 from 30.",
            "Not evidence of two fully independent blind readings; not a screening-accuracy or error-rate estimate.",
            "Three jointly decided disagreements await direct human discussion; no adjudication enters this report.",
        ],
        "runtime": {"python": platform.python_version(), "numpy": np.__version__},
        "references": ["https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html",
                       "https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html"],
        "checks": {"point_matches_original": True, "rational_count_crosscheck": True,
                   "bootstrap_first_100_rational_crosscheck": True, "input_hashes_unchanged": True,
                   "enumerated_empirical_bootstrap_percentiles": exact_percentiles,
                   "enumerated_check_note": "Matches simulation endpoints within 1e-14; enumeration checks the empirical bootstrap law, not population coverage."},
        "prisma_update": "Deferred to task 6.6, a single v0.14 release per assignment.",
    }
    assert all(sha(ROOT / name) == digest for name, digest in source_hashes.items())
    updated = dict(eligibility)
    updated.update({"created_on": DATE, "supersedes": eligibility_path,
                    "authority": eligibility["authority"] + "; PhieuGopY_20261017_TriTam_Tuan06, viec 6.3",
                    "second_reader_response_received": True, "second_reader_received_on": "2026-10-13",
                    "second_reader_received_channel": "Zalo; TriTam declaration 2026-10-14",
                    "second_reader_source": HIEN.relative_to(ROOT).as_posix(),
                    "second_reader_source_sha256": sha(HIEN),
                    "kappa": kappa, "kappa_kind": "unweighted_three_category_original_responses",
                    "kappa_ci95": result["ci95"]["kappa_ci95"],
                    "observed_agreement": po, "observed_agreement_ci95": result["ci95"]["observed_agreement_ci95"],
                    "exclusion_reasons": reasons, "ai_assist": result["ai_assist"],
                    "uncertain_rule": result["uncertain_rule"],
                    "consensus_complete": False, "post_disclosure_11_used": False,
                    "report": STEM + "KAPPA_REPORT_v1.0.json"})
    return result, updated


def markdown(r):
    ci = r["ci95"]
    text = f"""# WP2 — Báo cáo kappa gốc, việc 6.3

Ngày 19/10/2026. Trí Tâm; AI hỗ trợ đọc nguồn, tính toán và soạn báo cáo. Giữ nguyên kết quả gốc đã công bố ngày 16/10. Đây là phân tích trước hòa giải trên 20 bài đã khóa, không phải xác nhận hoàn tất consensus.

## 1. Kết quả và bảng đối chiếu

**κ ba nhãn không trọng số = {r['unweighted_three_category_kappa']:.9f}; khoảng tin cậy 95% bootstrap [{ci['kappa_ci95'][0]:.6f}; {ci['kappa_ci95'][1]:.6f}].** Đồng thuận quan sát = 6/20 = 30,0%, khoảng tin cậy 95% bootstrap [{ci['observed_agreement_ci95'][0]:.1%}; {ci['observed_agreement_ci95'][1]:.1%}]. Cả hai lượt đọc khai `ai_assist = extraction`: AI dịch/tóm tắt, không gợi ý giữ/loại.

Hàng là **Trí Tâm**, cột là **Minh Hiền**. Cùng thứ tự nhãn giữ / loại / chưa chắc ở cả hai trục.

| Trí Tâm \\ Minh Hiền | Giữ | Loại | Chưa chắc | Tổng hàng |
|---|---:|---:|---:|---:|
"""
    for label, counts, total in zip(LABELS, r['confusion_matrix'], r['row_totals']):
        text += f"| {label} | {counts[0]} | {counts[1]} | {counts[2]} | {total} |\n"
    text += "| **Tổng cột** | **14** | **6** | **0** | **20** |\n"
    text += f"""
“Chưa chắc” được tính là **nhãn thứ ba**, không ép thành giữ/loại, không coi là dữ liệu thiếu. Trí Tâm có 11/20, Hiền có 0/20 câu chưa chắc. Vì vậy κ phản ánh cả khác biệt về mức sẵn sàng quyết định, không chỉ khác biệt giữ/loại. Trong chín bài cả hai cùng quyết giữ/loại, sáu khớp và ba lệch: **WP2-610, WP2-141, WP2-589** (6/9 = 66,7%). Đây là tập con được chọn theo câu trả lời, không thay chỉ số trên 20 bài.

## 2. Cách tính và kiểm chứng

p_o = tổng đường chéo / 20 = 0,30. p_e = (0×14 + 9×6 + 11×0) / 20² = 0,135. κ = (p_o − p_e)/(1 − p_e) = 33/173. Đối chiếu số học phân số và kết quả trong BLIND_FOLLOWUP v1.0: khớp. Không đưa 11 quyết định giữ bổ sung sau công bố vào phép tính.

Khoảng tin cậy: bootstrap theo **bài**, lấy lại 20 bài có hoàn lại mỗi lần, giữ cặp câu trả lời của hai người cùng nhau; {B:,} lần, seed {SEED}, NumPy PCG64. Dùng percentile 2,5% và 97,5%, nội suy `linear`. Có {ci['undefined_kappa_replicates']} lần κ không xác định (p_e = 1); quy tắc là báo số lần đó và chỉ loại khỏi phân vị κ, không gán bằng 0. Khoảng là xấp xỉ, có điều kiện trên mẫu này, không phải bảo đảm hữu hạn mẫu. Đối chiếu 100 lần lặp đầu bằng bảng đếm và phân số độc lập: đạt.

Đã kiểm 30/30 tiêu đề và abstract của phiếu Hiền khớp chính xác phiếu title/abstract gốc trước khi nối mã theo STT. Hai tập 20 đủ điều kiện và 10 loại trước không đổi. Bốn bài Hiền khai đã tiếp xúc là 261, 572, 166, 394; tất cả nằm trong 10 bài loại, không có ngoại lệ. Hash nguồn trước/sau tính không đổi.

Kiểm thử repo ngày 19/10 bằng `.venv/Scripts/python.exe -m unittest discover -s tests`: lần đầu trong sandbox gặp PermissionError ở TEMP; chạy lại ngoài sandbox đạt **264 tests, 19.572s, OK (skipped=1)**. Không sửa mã/test trong việc 6.3. Kiểm riêng `--check` của báo cáo đạt; đây là kiểm tính toán và dữ liệu, không thay lượt rà khoa học của Hiền/Thành.

Nguồn phương pháp: [định nghĩa Cohen κ](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html), [bootstrap ghép cặp và percentile](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html). Mã trong gói tự thực hiện công thức và lấy mẫu NumPy; không khai đã dùng thư viện sklearn/SciPy để chạy kiểm.

## 3. Nguồn và chênh lệch mã băm

- Hiền: [phiếu gốc trong repo](../../MinhHien/du_lieu/20261013_WP2_DOC_MU_30_MinhHien.xlsx), sheet Phieu, dòng 2–31, STT 1–30. SHA-256 byte hiện có: `{r['source_hash_discrepancy']['repo_xlsx_sha256']}`.
- Tâm: [phản hồi gốc 23/09](../du_lieu/20260923_WP2_BLIND_RESPONSE_TriTam_v0.1.md); khai báo AI extraction bổ sung ngày 14/10 được giữ trong [BLIND_FOLLOWUP](../du_lieu/20261016_WP2_BLIND_FOLLOWUP_v1.0.json).
- Mapping: [mẫu nội bộ v0.2](../du_lieu/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.2.json); điều kiện loại đã chốt trong [eligibility v1.0](../du_lieu/20261005_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.0.json), trước khi nhận câu trả lời Hiền.

Phiếu tuần 06 ghi hash `c7c7b82af3e286ff4e20660988f0674a2ffaa353e040eb9aa7f2b4409d65737e`. Hash này khớp bản Downloads do Tâm gửi trước đây, không khớp byte XLSX trong repo. Kiểm ngày 19/10: cả 31×8 giá trị ô/công thức của hai bản giống nhau; ZIP khác ở docProps/core.xml, xl/workbook.xml và xl/worksheets/sheet1.xml. Vì vậy dùng bản repo cho kết quả có thể tái lập, ghi cả hai hash, không tuyên bố hai tệp đồng nhất byte và không sửa tệp của Hiền. So sánh bản Downloads là bằng chứng của phiên này; người rà có thể kiểm lại nếu còn bản gốc, còn phép tính chỉ cần các nguồn đã có trong repo.

## 4. Mười bài loại trước khỏi kappa

Các lý do dưới đây là lý do **loại khỏi phép đo đồng thuận**, không phải loại khỏi tổng quan tài liệu.

| Mã | Lý do và nguồn quyết định loại trước |
|---|---|
"""
    for x in r['exclusions']:
        text += f"| {x['record_id']} | {x['reason']} |\n"
    text += f"""
Nguồn chung: phiếu góp ý tuần 04 ngày 04/10, việc 4.3, được lưu dấu trong eligibility v1.0 ngày 05/10 và protocol v1.4 §4; phiếu tuần 06 ngày 17/10, việc 6.3 xác nhận lại hai nhóm lý do. Bản DOCX 02/10 và 04/10 không còn tại đường dẫn cũ trong phiên này: bảng dẫn **quyết định loại của phiếu 04/10**, không tự gán phiếu nào là lần đầu nêu tên từng bài trong bảy bài. Có thể bổ sung trang/mục của phiếu cũ khi nhóm cung cấp lại; danh sách loại và kết quả không thay đổi.

## 5. Giới hạn và việc chưa hoàn tất

> {LIMIT}

Mẫu nhỏ (20 bài), được chọn sau khi loại 10 bài có tiếp xúc trước. Bootstrap không khắc phục lịch sử tiếp xúc, hỗ trợ AI hay cách chọn mẫu. Không diễn giải đây là hai lượt đọc hoàn toàn độc lập hoặc dùng κ làm tỷ lệ sàng lọc đúng. Chênh lệch sử dụng “chưa chắc” và khoảng tin cậy phải đi cùng con số 0,19. Việc 6.2 còn ba bất đồng cần trao đổi trực tiếp giữa Tâm và Hiền; báo cáo này không hòa giải thay người đọc.

## 6. Sản phẩm và cách tái kiểm

- [KAPPA_REPORT v1.0 JSON](../du_lieu/{STEM}KAPPA_REPORT_v1.0.json): bảng có trục, cặp gốc, khoảng tin cậy, hash và giới hạn.
- [KAPPA_ELIGIBILITY_INTERNAL v1.1](../du_lieu/{STEM}KAPPA_ELIGIBILITY_INTERNAL_v1.1.json): đã nhận phiếu Hiền, κ và lý do loại; giữ nguyên 20/10 mã. Commit cùng báo cáo.
- [Mã tái lập](../du_lieu/{STEM}kappa_report_v1.0.py): cần NumPy và openpyxl, đọc nguồn rồi kiểm bằng `python BaoCao/TriTam/du_lieu/{STEM}kappa_report_v1.0.py --check`. `--output-dir <thư mục mới>` xuất bản tính để đối chiếu, không ghi đè sản phẩm.

Giữ nguyên BLIND_FOLLOWUP v1.0, eligibility v1.0, các phiếu nguồn và PRISMA v0.13. PRISMA sẽ cập nhật một lần ở việc 6.6 theo phiếu tuần 06. AI chỉ soạn/tính/kiểm trong gói này; chưa gửi hoặc được Hiền/Thành nghiệm thu.
"""
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir", type=Path)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    assert bool(args.output_dir) != args.check, "Use exactly one of --output-dir or --check"
    report, eligibility = calculate()
    if args.check:
        saved = read_json(STEM + "KAPPA_REPORT_v1.0.json")
        # Runtime provenance may differ; all data and calculated results must agree.
        saved.pop("runtime"); actual = dict(report); actual.pop("runtime")
        assert saved == actual, "Report differs from recalculation"
        assert read_json(STEM + "KAPPA_ELIGIBILITY_INTERNAL_v1.1.json") == eligibility
        expected_md = ROOT / "BaoCao/TriTam/file_nop" / (STEM + "KAPPA_REPORT_v1.0.md")
        assert expected_md.read_text(encoding="utf-8") == markdown(report)
    else:
        args.output_dir.mkdir(parents=True, exist_ok=False)
        for name, value in [(STEM + "KAPPA_REPORT_v1.0.json", report),
                            (STEM + "KAPPA_ELIGIBILITY_INTERNAL_v1.1.json", eligibility)]:
            (args.output_dir / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (args.output_dir / (STEM + "KAPPA_REPORT_v1.0.md")).write_text(markdown(report), encoding="utf-8")
    print(json.dumps({"checks": "PASS", "n": report['n'], "kappa": report['unweighted_three_category_kappa'],
                      "ci95": report['ci95'], "source_unchanged": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
