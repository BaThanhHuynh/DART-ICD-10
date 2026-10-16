"""Generate synthetic pilot data in the WP8 schema, so analyze_pilot.py can be
exercised end to end before any doctor annotates a real case.

The data is meaningless as evidence and is meant to be. Its only job is to make
every branch of the analysis run, including the branches that break: a zero
denominator, two identical rounds, a one-code vector, a case with no supported
codes at all. Those are the cases that silently return NaN or crash, and the
project has already paid once for a classification function that mishandled an
exact zero (DEV-005).

Schema: BaoCao/MinhHien/du_lieu/20260909_WP8_PILOT_SCHEMA_v0.1.md, with the
changes of v0.2 and v0.3 (same folder). The output passes analyze_pilot.validate;
a test holds it to that.

Every output folder also gets DU_LIEU_GIA.txt, the marker analyze_pilot.py reads
to treat the folder as synthetic (QD4, DEV-023). Without it the folder counts as
real, and its round 2 without an M13 test-retest list stops the analysis.

DEV-042: when the config's out_of_codebook_flag is on, annotations gain an
out_of_codebook column and adjudication an out_of_codebook_final column (the two
optional columns of the workbook v1.2 dictionary), and the last two cases are out
of the codebook. Off, the output is byte for byte what it was before.

Usage:
    python experiments/make_fake_pilot.py --output <dir> [--seed 20260909] [--config <json>]
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parents[1]

# Placeholder labels. They mirror the ICD *shape* -- one chapter character, a
# three-character group, then a fuller code -- because the analysis truncates to
# all three levels and flat labels would make those levels indistinguishable.
# They are deliberately NOT valid ICD-10 (real codes are one letter plus digits,
# never two letters): the pilot codebook is WP4, it belongs to the data and
# annotation owner, and it has not been written. Nothing here proposes one.
FAKE_CODES = [
    f"{chapter}{chapter}{group}.{leaf}"
    for chapter in ("Y", "Z")
    for group in (1, 2, 3, 4)
    for leaf in (1, 2)
]
# Workbook v1.2 vocabulary (gia_tri_hop_le.json), not the "genuine_clinical" of
# schema v0.1 -- the old label is what hid the M09 mismatch until 2026-09-26.
CAUSES = ("guideline_error", "taxonomy_error", "substantive_clinical_disagreement")
START = date(2026, 10, 1)
# DEV-011: the retest comes at least 14 days after round 1. Exactly 14 here, so
# the fake data sits on the boundary and exercises the inclusive side of the check.
RETEST_GAP_DAYS = 14
# QD4 (decision minutes v1.5), DEV-023: analyze_pilot.py treats a folder as
# synthetic only when it holds this file, and only then lets a round 2 run without
# the M13 list. The text is the disclaimer printed at the end, so the file says
# what it is to anyone who opens the folder.
MARKER = "DU_LIEU_GIA.txt"
DISCLAIMER = (
    "DU LIEU GIA - khong mang bat ky y nghia thuc nghiem nao.\n"
    "Muc dich duy nhat: cho analyze_pilot.py chay het moi nhanh truoc khi\n"
    "co du lieu that.\n"
)
MARKER_TEXT = DISCLAIMER + (
    "Tep nay la dau hieu analyze_pilot.py doc de coi thu muc la du lieu gia (QD4, DEV-023);"
    " KHONG BAO GIO chep tep nay vao thu muc du lieu that.\n"
)


def _write(path: Path, rows: Sequence[dict[str, Any]], columns: Sequence[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        # LF, as .gitattributes pins the repo to. csv writes CRLF by default, and
        # then any SHA-256 taken before commit no longer matches the checkout.
        writer = csv.DictWriter(handle, fieldnames=list(columns), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {path} ({len(rows)} rows)")


def write_marker(folder: Path) -> Path:
    """The synthetic-data marker (QD4), UTF-8 with LF like every other output."""
    path = folder / MARKER
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(MARKER_TEXT)
    print(f"Wrote {path}")
    return path


def build(
    n_cases: int, n_annotators: int, n_retest: int, seed: int, out_of_codebook: bool = False
) -> dict[str, list[dict[str, Any]]]:
    rng = random.Random(seed)
    annotators = [f"D{i+1:02d}" for i in range(n_annotators)]
    cases = [f"C{i+1:03d}" for i in range(n_cases)]
    retest_cases = cases[:n_retest]

    annotations: list[dict[str, Any]] = []
    plausibility: list[dict[str, Any]] = []
    adjudication: list[dict[str, Any]] = []
    debrief: list[dict[str, Any]] = []

    for index, case in enumerate(cases):
        # Edge-case cases are placed deterministically at the front so the test
        # suite can address them by name rather than hoping the seed produced one.
        edge = ""
        if index == 0:
            edge = "identical_rounds"     # JSD must be exactly 0.0, never NaN
        elif index == 1:
            edge = "disjoint_rounds"      # the M10 unit trap: must score 0, not 0.867
        elif index == 2:
            edge = "single_code"          # Spearman on a length-1 vector
        elif index == 3:
            edge = "insufficient"         # no distribution at all
        elif index == 4:
            edge = "no_supported"         # conditional only, A_sup empty
        # DEV-042: the out-of-codebook cases go at the back, outside the retested cases.
        elif out_of_codebook and index == n_cases - 2:
            edge = "out_of_codebook"      # every annotator flags it
        elif out_of_codebook and index == n_cases - 1:
            edge = "out_of_codebook_split"  # the last annotator rates it inside the codebook

        insufficient = edge == "insufficient"
        n_sup = 1 if edge in ("single_code", "identical_rounds") else rng.choice([1, 1, 2, 2, 3])
        if edge == "no_supported":
            n_sup = 0

        supported = rng.sample(FAKE_CODES, n_sup) if n_sup else []
        conditional = rng.sample([c for c in FAKE_CODES if c not in supported], 1)

        for annotator in annotators:
            # Annotators mostly agree with the case's supported set, sometimes not.
            # VH-6 (a), history 21.5: the primary code sits inside the supported set
            # of the annotator's OWN ballot. An annotator who reaches for another
            # code therefore also supports it; an empty supported set leaves the
            # primary code empty. Until 2026-09-26 the primary was drawn from the
            # whole list, and 74/316 fake ballots broke the rule (Van Hoang).
            if insufficient or not supported:
                primary = ""
            elif edge in ("identical_rounds", "single_code") or rng.random() < 0.75:
                # the two edge cases need a one-code ballot to stay what they test
                primary = rng.choice(supported)
            else:
                primary = rng.choice([c for c in FAKE_CODES if c not in conditional])
            ballot = list(supported) + ([primary] if primary and primary not in supported else [])
            # DEV-042, guideline v1.6 section 5: out of the codebook is not INSUFFICIENT.
            # The ballot supports nothing and leaves the primary empty. It is blanked
            # after the draws, so the random stream -- every other case, every debrief
            # cause -- is the one the flag-off data was drawn from.
            flags_ooc = edge == "out_of_codebook" or (
                edge == "out_of_codebook_split" and annotator != annotators[-1])
            if flags_ooc:
                primary = ""

            rounds = [1] + ([2] if case in retest_cases and annotator == annotators[0] else [])
            for rnd in rounds:
                annotations.append({
                    "case_id": case,
                    "annotator_id": annotator,
                    "round": rnd,
                    "annotated_at": (START + timedelta(days=index % 20 + (RETEST_GAP_DAYS if rnd == 2 else 0))).isoformat(),
                    "primary_code": primary,
                    "insufficient": str(insufficient).lower(),
                    "time_spent_sec": rng.randint(120, 900),
                    "notes": "",
                    **({"out_of_codebook": str(flags_ooc).lower()} if out_of_codebook else {}),
                })

                if insufficient:
                    continue

                if rnd == 2 and edge == "disjoint_rounds":
                    # Exclude the conditional code too: drawing it here once made one
                    # code both supported and conditional in the same annotation -- a
                    # duplicate key that validate() caught on its first run.
                    taken = set(ballot) | set(conditional)
                    codes = rng.sample([c for c in FAKE_CODES if c not in taken], max(1, len(ballot)))
                    # The round-2 primary must sit in the round-2 ballot (VH-6 a).
                    annotations[-1]["primary_code"] = codes[0]
                else:
                    codes = list(ballot)

                if codes:
                    # A crude 100-point split, integer, summing to exactly 100.
                    weights = [rng.randint(1, 10) for _ in codes]
                    total = sum(weights)
                    points = [max(1, round(100 * w / total)) for w in weights]
                    points[0] += 100 - sum(points)
                    if flags_ooc:  # drawn, not written: see the primary code above
                        codes = []
                    for code, pts in zip(codes, points):
                        plausibility.append({
                            "case_id": case, "annotator_id": annotator, "round": rnd,
                            "code": code, "class": "supported", "points": pts,
                        })
                for code in conditional:
                    plausibility.append({
                        "case_id": case, "annotator_id": annotator, "round": rnd,
                        "code": code, "class": "conditional", "points": 0,
                    })

        adjudicated_out = edge in ("out_of_codebook", "out_of_codebook_split")
        adjudication.append({
            "case_id": case,
            "A_sup_final": "" if adjudicated_out else ";".join(supported),
            "A_cond_final": ";".join(conditional),
            "contradicted_final": "",
            "insufficient_final": str(insufficient).lower(),
            "adjudicated_at": (START + timedelta(days=25)).isoformat(),
            "adjudicator_id": "ADJ01",
            **({"out_of_codebook_final": str(adjudicated_out).lower()} if out_of_codebook else {}),
        })

    # Debrief covers exactly the cases where round-1 primary codes disagree.
    by_case: dict[str, set[str]] = {}
    for row in annotations:
        if row["round"] == 1:
            by_case.setdefault(row["case_id"], set()).add(str(row["primary_code"])[:3])
    for case, codes in by_case.items():
        if len(codes) > 1:
            debrief.append({
                "case_id": case,
                "cause": rng.choice(CAUSES),
                "cause_secondary": "",
                "debriefed_at": (START + timedelta(days=30)).isoformat(),
            })

    return {
        "annotations": annotations,
        "plausibility": plausibility,
        "adjudication": adjudication,
        "debrief": debrief,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cases", type=int, default=100)
    parser.add_argument("--annotators", type=int, default=3)
    parser.add_argument("--retest", type=int, default=20)
    parser.add_argument("--seed", type=int, default=20260909)
    # The config analyze_pilot.py reads by default: data generated under one flag
    # and analysed under the other is refused by validate (DEV-042).
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "pilot_analysis.json")
    args = parser.parse_args()

    ooc = bool(json.loads(args.config.read_text(encoding="utf-8")).get("out_of_codebook_flag"))
    args.output.mkdir(parents=True, exist_ok=True)
    tables = build(args.cases, args.annotators, args.retest, args.seed, ooc)

    _write(args.output / "annotations.csv", tables["annotations"],
           ["case_id", "annotator_id", "round", "annotated_at", "primary_code",
            "insufficient", "time_spent_sec", "notes"] + (["out_of_codebook"] if ooc else []))
    _write(args.output / "plausibility.csv", tables["plausibility"],
           ["case_id", "annotator_id", "round", "code", "class", "points"])
    _write(args.output / "adjudication.csv", tables["adjudication"],
           ["case_id", "A_sup_final", "A_cond_final", "contradicted_final",
            "insufficient_final", "adjudicated_at", "adjudicator_id"]
           + (["out_of_codebook_final"] if ooc else []))
    _write(args.output / "debrief.csv", tables["debrief"],
           ["case_id", "cause", "cause_secondary", "debriefed_at"])
    write_marker(args.output)

    print("\n" + DISCLAIMER, end="")


if __name__ == "__main__":
    main()
