"""M13: write the test-retest list after round 1, by the rule locked before it.

Run ONCE, when round 1 has closed and before round 2 starts:

    python experiments/select_retest.py --data <round-1 folder> --output <list.json>

Nothing on the command line changes which cases come out. Seed, list length and
the primary annotator are read from configs/pilot_analysis.json (SAP v1.0 M13,
DEV-011). A primary annotator taken from the command line would let someone try
D01, D02 and D03 and keep the list they liked; for the same reason the script
refuses to overwrite a list that already exists.

The output carries SHA-256 of both input files and of the list itself, so anyone
can re-run the command on the same round-1 files and confirm the list is the one
the rule produces. Round-2 rows, if the folder already has them, change nothing:
the rule reads round 1 only, so a later re-run yields the same list.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.analyze_pilot import (  # noqa: E402
    SchemaError,
    _read,
    select_retest_cases,
    sha256_file,
    validate,
)

INPUTS = ("annotations.csv", "plausibility.csv")


def list_digest(cases: list[str]) -> str:
    """SHA-256 of the case ids joined by newlines, in selection order."""
    return hashlib.sha256("\n".join(cases).encode("utf-8")).hexdigest()


def build_record(data_dir: Path, config: dict[str, Any]) -> dict[str, Any]:
    primary = config.get("retest_primary_annotator")
    if not primary:
        raise ValueError("retest_primary_annotator chua chot trong cau hinh - phai dien "
                         "truoc khi vong 1 ket thuc, khong nhan tu dong lenh")
    annotations = _read(data_dir / INPUTS[0])
    plausibility = _read(data_dir / INPUTS[1])
    problems = validate({"annotations": annotations, "plausibility": plausibility}, config)
    if problems:
        raise SchemaError(problems)
    if primary not in {row["annotator_id"] for row in annotations}:
        raise ValueError(f"bac si chinh {primary!r} khong co trong {INPUTS[0]}")

    n = int(config["retest_n"])
    seed = int(config["retest_selection_seed"])
    cases = select_retest_cases(annotations, plausibility, primary, n, seed)
    eligible = select_retest_cases(annotations, plausibility, primary, len(annotations), seed)
    return {
        "artifact": "WP8 test-retest list - SAP v1.0 M13, DEV-011",
        "rule": config.get("retest_selection_rule"),
        "seed": seed,
        "n_requested": n,
        "n_selected": len(cases),
        "n_eligible": len(eligible),
        "primary_annotator": primary,
        "min_interval_days": config.get("retest_min_days"),
        "inputs_sha256": {name: sha256_file(data_dir / name) for name in INPUTS},
        "cases": cases,
        "cases_sha256": list_digest(cases),
        "cases_sha256_of": "UTF-8 cua cac case_id noi bang xuong dong, dung thu tu chon",
        "finding": None if len(cases) == n else (
            f"CHI {len(cases)} CA HOP LE < {n}: phat hien phai bao cao (SAP M13 dieu kien 2), "
            "khong phai loi ky thuat"),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", type=Path, required=True,
                        help="Thu muc chua annotations.csv va plausibility.csv cua vong 1")
    parser.add_argument("--output", type=Path, required=True, help="Tep JSON ghi danh sach")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "pilot_analysis.json")
    args = parser.parse_args()

    if args.output.exists():
        sys.exit(f"DUNG: {args.output} da ton tai. Danh sach chi sinh MOT lan - "
                 "sinh lai la mo duong cho viec chon.")
    config = json.loads(args.config.read_text(encoding="utf-8"))
    try:
        record = build_record(args.data, config)
    except ValueError as exc:  # SchemaError included
        sys.exit(f"DUNG: {exc}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8", newline="\n")
    print(f"Da ghi {args.output}")
    print(f"  {record['n_selected']}/{record['n_requested']} ca, bac si chinh {record['primary_annotator']},"
          f" {record['n_eligible']} ca hop le")
    print(f"  cases_sha256 = {record['cases_sha256']}")
    for name, digest in record["inputs_sha256"].items():
        print(f"  {name:<18} sha256 = {digest}")
    if record["finding"]:
        print(f"  !! {record['finding']}")


if __name__ == "__main__":
    main()
