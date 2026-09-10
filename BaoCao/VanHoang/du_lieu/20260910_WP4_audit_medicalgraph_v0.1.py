"""WP4 V1 + V2 — mã ứng viên, audit độ phủ MedicalGraph, bản nháp sổ mã (v0.1).

Bản nháp do trợ lý AI soạn ngày 2026-09-10 để Văn Hoàng rà, sửa và nhận.

- Chỉ ĐỌC dữ liệu MedicalGraph và hai bộ nhãn bác sĩ; không sửa tệp nguồn nào.
- Không chép văn bản ca bệnh (`query_text`) vào repo — chỉ đếm mã.
- Ghi chú lâm sàng lấy từ `20260910_WP4_CODEBOOK_NOTES_v0.1.csv` (viết tay, chờ bác sĩ
  duyệt). Script chỉ ghép thêm các trường tính được: tên 4469, chương/khối, độ phủ
  MedicalGraph, trạng thái ánh xạ taxonomy.

Chạy từ gốc repo:

    .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260910_WP4_audit_medicalgraph_v0.1.py
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREFIX = "20260910_WP4"
VER = "v0.1"

DEFAULT_MEDICALGRAPH = Path(r"D:\codevstdio\repo\MedicalGraph")
DEFAULT_THAM_DINH = Path(r"D:\codevstdio\du_lieu\solieu_yte_new\tham_dinh_chuyen_gia")

CHAPTERS = {
    "A": "Chương I — Bệnh nhiễm trùng và ký sinh trùng (A00–B99)",
    "K": "Chương XI — Bệnh hệ tiêu hóa (K00–K93)",
    "N": "Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99)",
    "O": "Chương XV — Chửa, đẻ và sau đẻ (O00–O99)",
}

# Tên khối dịch từ ICD-10 WHO; phải đối chiếu văn bản 4469/QĐ-BYT trước khi khoá sổ.
BLOCKS = {
    "K21": "K20–K31 Bệnh thực quản, dạ dày và tá tràng",
    "K27": "K20–K31 Bệnh thực quản, dạ dày và tá tràng",
    "K29": "K20–K31 Bệnh thực quản, dạ dày và tá tràng",
    "K30": "K20–K31 Bệnh thực quản, dạ dày và tá tràng",
    "K35": "K35–K38 Bệnh ruột thừa",
    "K52": "K50–K52 Viêm ruột và viêm đại tràng không nhiễm trùng",
    "K58": "K55–K64 Bệnh khác của ruột",
    "K59": "K55–K64 Bệnh khác của ruột",
    "K60": "K55–K64 Bệnh khác của ruột",
    "K64": "K55–K64 Bệnh khác của ruột",
    "K80": "K80–K87 Bệnh túi mật, đường mật và tụy",
    "K81": "K80–K87 Bệnh túi mật, đường mật và tụy",
    "K85": "K80–K87 Bệnh túi mật, đường mật và tụy",
    "N10": "N10–N16 Bệnh ống thận – mô kẽ",
    "N20": "N20–N23 Sỏi tiết niệu",
    "N30": "N30–N39 Bệnh khác của hệ tiết niệu",
    "N39": "N30–N39 Bệnh khác của hệ tiết niệu",
    "N41": "N40–N51 Bệnh cơ quan sinh dục nam",
    "N70": "N70–N77 Bệnh viêm cơ quan vùng chậu nữ",
    "N83": "N80–N98 Bệnh không viêm của đường sinh dục nữ",
    "N94": "N80–N98 Bệnh không viêm của đường sinh dục nữ",
    "A09": "A00–A09 Bệnh nhiễm trùng đường ruột",
    "O00": "O00–O08 Chửa kết thúc bằng sẩy thai",
}

NAME_FLAGS = {
    "K60": "tên trong ICD10_Reference.csv của MedicalGraph là 'rò vùng hậu môn và trực tràng' "
    "(chữ thường, thiếu 'Nứt và') — đối chiếu văn bản 4469 gốc",
    "K64": "tệp tham chiếu ghi 'qua hậu môn'; ICD-10 WHO là 'quanh hậu môn' (perianal) — đối chiếu 4469",
    "N10": "tên 4469 'Viêm mô kẽ ống thận cấp' ứng với viêm thận–bể thận cấp — ghi rõ phạm vi cho bác sĩ",
}

# Đề xuất sửa ánh xạ của MedicalGraph (thực thể -> mã 3 ký tự đề xuất).
#   move  : chuyển về mã ứng viên đề xuất
#   out   : đang neo vào mã ứng viên nhưng sai; mã đúng nằm ngoài sổ
#   check : giữ nguyên nhưng cần người kiểm bản ghi
# 🔴 Đây là đánh giá mã hoá của trợ lý AI, CHƯA được người mã hoá hoặc bác sĩ duyệt.
REMAP = {
    "D_0805": ("move", "K27", "loét dạ dày tá tràng: có loét → K27, không phải viêm K29"),
    "D_0506": ("move", "K27", "viêm loét dạ dày tá tràng: có loét → K27; nếu hội đồng coi là viêm thì giữ K29"),
    "D_0505": ("move", "K27", "viêm loét dạ dày: mã hiện K28 (loét dạ dày–hỗng tràng) sai; đúng là K25, gộp K27 nếu sổ chỉ giữ K27"),
    "D_0807": ("move", "K27", "loét hành tá tràng: mã hiện K22.1 (loét thực quản) sai; đúng là K26, gộp K27 nếu sổ chỉ giữ K27"),
    "D_0481": ("move", "K52", "viêm đại tràng: K29.8 (viêm tá tràng) sai; K52 nếu không nhiễm trùng, A09 nếu nhiễm trùng"),
    "D_0543": ("out", "", "viêm trực tràng: K29.8 sai; đúng hơn là K62.8/K51.2 — ngoài sổ"),
    "D_0476": ("move", "A09", "viêm dạ dày ruột: A02.0 (nhiễm Salmonella) quá hẹp; không rõ tác nhân → A09"),
    "D_0955": ("move", "A09", "tiêu chảy nhiễm trùng: A08.5 hợp lệ, nhưng sổ pilot gộp nhiễm trùng ruột không rõ tác nhân vào A09"),
    "D_0954": ("move", "A09", "tiêu chảy cấp: K90.1 (sprue nhiệt đới) sai"),
    "D_0369": ("move", "A09", "tiêu chảy: Y53.6 (tác dụng phụ thuốc chống tiêu chảy) sai; A09 nếu cấp/nhiễm trùng"),
    "D_0956": ("out", "", "tiêu chảy rota: K99.8 không tồn tại; đúng là A08.0 — ngoài sổ, hoặc gộp A09 nếu hội đồng quyết"),
    "D_0184": ("move", "N39", "nhiễm khuẩn đường tiết niệu: N19.1 không tồn tại; đúng là N39.0"),
    "D_0485": ("move", "N39", "viêm đường tiết niệu: N34.2 (viêm niệu đạo khác) chỉ đúng nếu ở niệu đạo; không rõ vị trí → N39.0"),
    "D_0468": ("move", "N10", "viêm bể thận: N11.1 (mạn tính) — thể cấp → N10"),
    "D_1068": ("move", "N10", "viêm đài bể thận: N11.1 — thể cấp → N10"),
    "D_0531": ("move", "K35", "viêm ruột thừa: K36 (viêm ruột thừa khác) — thể cấp → K35"),
    "D_0094": ("move", "K35", "đau ruột thừa: K57 (bệnh túi thừa) sai"),
    "D_0409": ("move", "N83", "u nang buồng trứng: Q50.1 (nang bẩm sinh) sai với nang mắc phải → N83.2"),
    "D_0949": ("move", "N94", "thống kinh: G40 (động kinh) sai → N94.4–N94.6"),
    "D_0063": ("out", "", "co thắt tâm vị: N94.2 (co thắt âm đạo) sai → K22.0, ngoài sổ"),
    "D_0297": ("out", "", "sỏi tụy: N20.0 (sỏi thận) sai → K86.8, ngoài sổ"),
    "D_0105": ("out", "", "giãn dây chằng (cơ xương khớp): N83.7 (dây chằng rộng) sai → chương S/T, ngoài sổ"),
    "D_0686": ("out", "", "hẹp hậu môn ở trẻ em: K59.4 (co thắt hậu môn) sai → K62.4, ngoài sổ"),
    "D_0089": ("move", "K58", "đau đại tràng: K50.1 (Crohn đại tràng) sai; triệu chứng chức năng → K58"),
    "D_0061": ("move", "K58", "co thắt đại tràng: J38.5 (co thắt thanh quản) sai → K58"),
    "D_0482": ("move", "K58", "viêm đại tràng co thắt: J38.5 sai → K58"),
    "D_0287": ("check", "", "sạn túi mật: chuyên khoa gốc 'ký sinh trùng', 0 triệu chứng — kiểm bản ghi"),
    "D_0579": ("check", "", "xuất huyết dạ dày → K29.0: chấp nhận được, nhưng K92.2 (xuất huyết tiêu hoá) có thể đúng hơn"),
    "D_1062": ("check", "", "viêm tụy cấp ở trẻ em: 0 triệu chứng dương tính — bản ghi rỗng"),
}


def sha16(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def read_csv(path: Path, delimiter: str = ",") -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def load_icd_reference(path: Path) -> dict[str, str]:
    """ICD10_Reference.csv phân cách ';' nhưng tên có thể chứa dấu phẩy — tách ở ';' đầu."""
    names = {}
    with path.open(encoding="utf-8-sig") as f:
        next(f)
        for line in f:
            code, _, name = line.rstrip("\r\n").partition(";")
            code, name = code.strip().strip('"'), name.strip().strip('"')
            if code:
                names[code] = name
    return names


def split_items(text: str) -> list[str]:
    return [s.strip() for s in (text or "").split("|") if s.strip()]


def doctor_evidence(ind_rows: list[dict], sl_rows: list[dict]) -> tuple[dict, dict]:
    per = collections.defaultdict(
        lambda: {"IND": 0, "SL": 0, "adj": 0, "agree": 0, "disagree": 0, "partners": collections.Counter()}
    )
    summary = {"both_labeled": 0, "agree_3char": 0, "disagree_3char": 0, "disagree_involving_R_or_Z": 0}

    def visit(src: str, a: str, b: str) -> None:
        a3, b3 = a.strip()[:3].upper(), b.strip()[:3].upper()
        for c in {x for x in (a3, b3) if x}:
            per[c][src] += 1
        if not (a3 and b3):
            return
        summary["both_labeled"] += 1
        if a3 == b3:
            summary["agree_3char"] += 1
            per[a3]["agree"] += 1
            return
        summary["disagree_3char"] += 1
        if a3[0] in "RZ" or b3[0] in "RZ":
            summary["disagree_involving_R_or_Z"] += 1
        for x, y in ((a3, b3), (b3, a3)):
            per[x]["disagree"] += 1
            per[x]["partners"][y] += 1

    for r in ind_rows:
        visit("IND", r["gold_icd10_BS1"], r["gold_icd10_BS2"])
        adj = r["adjudicated_icd10"].strip()[:3].upper()
        if adj:
            per[adj]["adj"] += 1
    for r in sl_rows:
        visit("SL", r["BS1_ma_ICD10"], r["BS2_ma_ICD10"])
    return per, summary


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--medicalgraph", type=Path, default=DEFAULT_MEDICALGRAPH)
    ap.add_argument("--tham-dinh", type=Path, default=DEFAULT_THAM_DINH)
    ap.add_argument("--out", type=Path, default=HERE)
    args = ap.parse_args()
    csv.field_size_limit(10**8)

    mg = args.medicalgraph / "data"
    inputs = {
        "codebook_notes": HERE / f"{PREFIX}_CODEBOOK_NOTES_{VER}.csv",
        "icd_reference_4469": mg / "raw" / "ICD10_Reference.csv",
        "kg_base": mg / "medical_data_cleaned.csv",
        "kg_mapping_json": mg / "json" / "ICD10_Medical_Mapping.json",
        "kg_chunks": mg / "medical_chunks_hierarchical.csv",
        "doctor_independent_n200": args.tham_dinh / "tap_doc_lap" / "v3" / "independent_testset_v3_BLIND.csv",
        "doctor_slice_n80": args.tham_dinh / "lat_cat_80_ca" / "validated_slice_BLIND.csv",
    }
    missing = [k for k, p in inputs.items() if not p.exists()]
    if missing:
        print("THIẾU tệp đầu vào:", ", ".join(f"{k}={inputs[k]}" for k in missing), file=sys.stderr)
        return 2

    notes = read_csv(inputs["codebook_notes"])
    cands = [n["current_code"] for n in notes]
    names = load_icd_reference(inputs["icd_reference_4469"])
    kg = read_csv(inputs["kg_base"], delimiter=";")
    conf_json = {
        m["ten_benh"].strip().lower(): float(m["confidence"])
        for m in json.loads(inputs["kg_mapping_json"].read_text(encoding="utf-8"))
    }
    chunks = collections.defaultdict(collections.Counter)
    for c in read_csv(inputs["kg_chunks"]):
        chunks[c["entity_id"]][c["chunk_type"]] += 1
    doc, doc_summary = doctor_evidence(
        read_csv(inputs["doctor_independent_n200"]), read_csv(inputs["doctor_slice_n80"])
    )

    unknown = [c for c in cands if c not in names]
    if unknown:
        print("Mã không có trong tệp tham chiếu 4469:", unknown, file=sys.stderr)
        return 2

    # --- thực thể KG: mã như đang neo, và mã sau khi áp đề xuất sửa ánh xạ
    detail, after = [], collections.defaultdict(list)
    as_mapped = collections.defaultdict(list)
    leaving, joining = collections.defaultdict(list), collections.defaultdict(list)
    for r in kg:
        eid, code = r["entity_id"], r["icd10_code"].strip()
        c3 = code[:3]
        action, proposed, note = REMAP.get(eid, ("keep", "", ""))
        if c3 in cands:
            as_mapped[c3].append(r)
        if action == "move":
            target = proposed
        elif action == "out":
            target = ""
        else:
            target = c3
        if c3 in cands and target != c3:
            leaving[c3].append(r)
        if target in cands:
            after[target].append(r)
            if target != c3:
                joining[target].append(r)
        if c3 in cands or eid in REMAP:
            n_chunks = sum(chunks[eid].values())
            detail.append({
                "entity_id": eid,
                "disease_name": r["disease_name"],
                "mapped_code": code,
                "mapped_code3": c3,
                "action": action,
                "proposed_code3": target if action == "move" else ("" if action == "out" else c3),
                "affects_candidate": "yes" if (c3 in cands or target in cands) else "no",
                "flag_neo4j": r["flag_neo4j"],
                "conf_json": conf_json.get(r["disease_name"].strip().lower(), ""),
                "icd10_confidence_raw": r["icd10_confidence"],
                "n_positive_symptoms": len(split_items(r["positive_symptoms_norm"])),
                "n_negative_symptoms": len(split_items(r["negative_symptoms"])),
                "n_chunks": n_chunks,
                "note": note,
            })

    # --- audit theo mã
    audit, cand_rows, codebook = [], [], []
    for n in notes:
        c = n["current_code"]
        ents = after[c]
        pos = {s for r in ents for s in split_items(r["positive_symptoms_norm"])}
        neg = {s for r in ents for s in split_items(r["negative_symptoms"])}
        ck = collections.Counter()
        for r in ents:
            ck.update(chunks[r["entity_id"]])
        confs = [conf_json[r["disease_name"].strip().lower()] for r in ents if r["disease_name"].strip().lower() in conf_json]
        d = doc.get(c, {"IND": 0, "SL": 0, "adj": 0, "agree": 0, "disagree": 0, "partners": collections.Counter()})
        n_chunks = sum(ck.values())
        if len(ents) >= 2 and len(pos) >= 10 and n_chunks >= 6:
            level = "tốt"
        elif len(ents) >= 1 and len(pos) >= 5:
            level = "chấp nhận được"
        else:
            level = "thiếu"
        gaps = []
        if not as_mapped[c] or len(as_mapped[c]) == len(leaving[c]):
            gaps.append("0 bệnh neo đúng mã trong KG hiện tại")
        if joining[c]:
            gaps.append(f"{len(joining[c])} bệnh đang neo SAI sang mã khác, cần sửa ánh xạ")
        if leaving[c]:
            gaps.append(f"{len(leaving[c])} bệnh neo nhầm VÀO mã này")
        if ents and not neg:
            gaps.append("không có triệu chứng âm tính")
        not_neo = sum(1 for r in ents if r["flag_neo4j"].upper() != "TRUE")
        if not_neo:
            gaps.append(f"{not_neo}/{len(ents)} bệnh chưa nạp vào Neo4j")
        if confs and min(confs) < 0.6:
            gaps.append("có ánh xạ confidence < 0,6")
        if c in NAME_FLAGS:
            gaps.append("tên cần đối chiếu 4469")
        subs = sorted(k for k in names if k.startswith(c) and k != c)
        partners = "; ".join(f"{k}×{v}" for k, v in d["partners"].most_common())
        row = {
            "current_code": c,
            "name_vi_4469": names[c],
            "n_subcodes_4469": len(subs),
            "kg_entities_as_mapped": len(as_mapped[c]),
            "kg_entities_leaving": len(leaving[c]),
            "kg_entities_joining": len(joining[c]),
            "kg_entities_after_remap": len(ents),
            "kg_entities_after_remap_in_neo4j": len(ents) - not_neo,
            "entity_names_after_remap": " | ".join(r["disease_name"] for r in ents),
            "unique_positive_symptoms": len(pos),
            "unique_negative_symptoms": len(neg),
            "chunks_overview_symptoms": ck["overview_symptoms"],
            "chunks_diagnosis_testing": ck["diagnosis_testing"],
            "chunks_prevention": ck["prevention"],
            "conf_json_min": f"{min(confs):.4f}" if confs else "",
            "conf_json_median": f"{statistics.median(confs):.4f}" if confs else "",
            "doctor_cases_IND_n200": d["IND"],
            "doctor_cases_SL_n80": d["SL"],
            "doctor_adjudicated_IND": d["adj"],
            "doctor_agree_cases": d["agree"],
            "doctor_disagree_cases": d["disagree"],
            "doctor_disagreement_partners": partners,
            "coverage_level": level,
            "gaps": "; ".join(gaps),
        }
        audit.append(row)
        cand_rows.append({
            "current_code": c,
            "name_vi_4469": names[c],
            "chapter": CHAPTERS[c[0]],
            "block": BLOCKS[c],
            "cluster": n["cluster"],
            "selection_rationale": n["selection_rationale"],
            "shortlist_suggestion": n["shortlist_suggestion"],
            "coverage_level": level,
            "doctor_cases_total": d["IND"] + d["SL"],
            "doctor_disagree_cases": d["disagree"],
        })
        if joining[c] and leaving[c]:
            status = "split+merge"
        elif joining[c]:
            status = "merge (gom về)"
        elif leaving[c]:
            status = "split (tách ra)"
        else:
            status = "same"
        mapping = (
            f"4469/QĐ-BYT 2020: dùng nguyên mã {c} ({len(subs)} mã con). "
            f"MedicalGraph: {status}"
            + (f" — gom về: {', '.join(f'{r['disease_name']} ({r['icd10_code']})' for r in joining[c])}" if joining[c] else "")
            + (f" — tách ra: {', '.join(f'{r['disease_name']} ({r['icd10_code']})' for r in leaving[c])}" if leaving[c] else "")
            + (f". Lưu ý tên: {NAME_FLAGS[c]}" if c in NAME_FLAGS else "")
        )
        coverage = (
            f"{len(ents)} bệnh sau sửa ánh xạ ({len(as_mapped[c])} như đang neo); "
            f"{len(pos)} triệu chứng dương, {len(neg)} triệu chứng âm; "
            f"{n_chunks} đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); "
            f"mức: {level}"
            + (f"; khoảng trống: {'; '.join(gaps)}" if gaps else "")
        )
        codebook.append({
            "current_code": c,
            "current_name_vi": names[c],
            "chapter_block": f"{CHAPTERS[c[0]]} / {BLOCKS[c]}",
            "clinical_scope": n["clinical_scope"],
            "inclusion_notes": n["inclusion_notes"],
            "conditional_notes": n["conditional_notes"],
            "contradiction_notes": n["contradiction_notes"],
            "confusable_codes": n["confusable_codes"],
            "medicalgraph_coverage": coverage,
            "taxonomy_mapping": mapping,
            "shortlist_suggestion": n["shortlist_suggestion"],
            "review_status": "DRAFT v0.1 — trợ lý AI soạn; chờ Văn Hoàng rà, bác sĩ duyệt nội dung lâm sàng, hội đồng chọn mã",
        })

    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "candidates": out / f"{PREFIX}_CANDIDATE_CODES_{VER}.csv",
        "audit": out / f"{PREFIX}_MEDICALGRAPH_AUDIT_{VER}.csv",
        "detail": out / f"{PREFIX}_MEDICALGRAPH_AUDIT_DETAIL_{VER}.csv",
        "codebook": out / f"{PREFIX}_CODEBOOK_DRAFT_{VER}.csv",
    }
    write_csv(files["candidates"], cand_rows, list(cand_rows[0]))
    write_csv(files["audit"], audit, list(audit[0]))
    detail.sort(key=lambda r: (r["affects_candidate"] != "yes", r["mapped_code3"], r["entity_id"]))
    write_csv(files["detail"], detail, list(detail[0]))
    write_csv(files["codebook"], codebook, list(codebook[0]))

    provenance = {
        "script": Path(__file__).name,
        "script_sha256_16": sha16(Path(__file__)),
        "inputs_sha256_16": {k: sha16(p) for k, p in inputs.items()},
        "outputs_sha256_16": {k: sha16(p) for k, p in files.items()},
        "doctor_summary": doc_summary,
        "n_candidates": len(cands),
        "n_shortlist_suggested": sum(1 for n in notes if n["shortlist_suggestion"] == "có"),
        "remap_counts": dict(collections.Counter(a for a, _, _ in REMAP.values())),
    }
    (out / f"{PREFIX}_AUDIT_PROVENANCE_{VER}.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Ứng viên: {len(cands)} mã · gợi ý shortlist: {provenance['n_shortlist_suggested']} mã")
    s = doc_summary
    print(
        f"Nhãn bác sĩ (n200 + n80): {s['both_labeled']} ca có đủ 2 nhãn · đồng thuận 3 ký tự {s['agree_3char']} · "
        f"bất đồng {s['disagree_3char']}, trong đó {s['disagree_involving_R_or_Z']} ca có mã chương R/Z"
    )
    print(f"{'mã':4} {'neo':>4} {'ra':>3} {'vào':>4} {'sau':>4} {'tc+':>4} {'đoạn':>5} {'BS':>3} {'lệch':>4}  mức")
    for a in audit:
        tot = a["chunks_overview_symptoms"] + a["chunks_diagnosis_testing"] + a["chunks_prevention"]
        print(
            f"{a['current_code']:4} {a['kg_entities_as_mapped']:>4} {a['kg_entities_leaving']:>3} "
            f"{a['kg_entities_joining']:>4} {a['kg_entities_after_remap']:>4} {a['unique_positive_symptoms']:>4} "
            f"{tot:>5} {a['doctor_cases_IND_n200'] + a['doctor_cases_SL_n80']:>3} {a['doctor_disagree_cases']:>4}  "
            f"{a['coverage_level']}"
        )
    print("Đã ghi:", ", ".join(p.name for p in files.values()), f"+ {PREFIX}_AUDIT_PROVENANCE_{VER}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
