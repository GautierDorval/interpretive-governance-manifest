#!/usr/bin/env python3
"""Generate/check documentary projections; never assess an implementation."""
import argparse
import copy
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- CONFORMANCE_MATRIX_START -->"
END = "<!-- CONFORMANCE_MATRIX_END -->"


def validate_source(document):
    checks = document["assessment_matrix"]["checks"]
    if [row["id"] for row in checks] != list("ABCDEFGH"):
        raise ValueError("Expected exactly checks A-H in order")
    # Independent expectations from VALIDATOR requirements and the author's
    # 2026-12-02 decision; do not derive these expectations from the projection.
    expected_levels = {key: ["informative", "structural", "full"] for key in "AB"}
    expected_levels["C"] = ["structural", "full"]
    expected_levels.update({key: ["full"] for key in "DEFGH"})
    expected_conditions = {
        "A": "Always for every declared level.",
        "B": "Always for every declared level.",
        "C": "Source pointers for observed statements; observed inputs for derived statements; explicit inference typing.",
        "D": "When recommendations are present.",
        "E": "When the system is agentic (tool-using).",
        "F": "When an agentic (tool-using) system claims validation.",
        "G": "When required interpretive evidence is missing.",
        "H": "When the system refuses, suspends or downgrades an output.",
    }
    for row in checks:
        if row["required_at"] != expected_levels[row["id"]]:
            raise ValueError("Assessment level drift: " + row["id"])
        if row["applies_when"] != expected_conditions[row["id"]]:
            raise ValueError("Applicability drift: " + row["id"])
    informative = next(x for x in document["conformance_levels"] if x["id"] == "informative")
    expected_informative = {"reference_manifest", "statement_types_distinguished",
                            "no_silent_completion", "inferred_content_not_presented_as_fact"}
    if set(informative["requirements"]) != expected_informative:
        raise ValueError("Informative requirements drift from the existing principles")
    structural = next(x for x in document["conformance_levels"] if x["id"] == "structural")
    if "traceability_to_sources" not in structural["requirements"]:
        raise ValueError("Structural requirements omit traceability")


def render(document):
    rows = [START, "", "The single assessment matrix is maintained in `conformance-levels.json`.",
            "This table is its generated projection.", "",
            "| Check | Assessment requirement |",
            "| --- | --- |"]
    for item in document["assessment_matrix"]["checks"]:
        rows.append(f"| {item['id']} | **{item['name']}**. Levels: {', '.join(item['required_at'])}. {item['applies_when']} |")
    rows += ["", document["assessment_matrix"]["scope"], "",
             document["assessment_matrix"]["not_applicable"], "",
             "Check D remains at full conformance. The manifest prohibition on persuasive",
             "claims without evidence always applies, including at other declared levels.", "", END]
    return "\n".join(rows)


def check(write=False):
    document = json.loads((ROOT / "conformance-levels.json").read_text(encoding="utf-8"))
    validate_source(document)
    projection = render(document)
    for name in ("CONFORMANCE.md", "VALIDATOR.md"):
        path = ROOT / name
        current = path.read_text(encoding="utf-8")
        if current.count(START) != 1 or current.count(END) != 1:
            raise ValueError("Missing or duplicate projection markers: " + name)
        updated = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: projection, current, flags=re.S)
        if write:
            path.write_text(updated, encoding="utf-8", newline="\n")
        elif updated != current:
            raise ValueError("Stale conformance matrix projection: " + name)
    pseudo = (ROOT / "validator.pseudologic.txt").read_text(encoding="utf-8")
    for marker in ('conformance-levels.json.assessment_matrix', 'results["H"]',
                   'required_for("informative")', 'if not results["A"]:',
                   'required_for("structural")', 'required_for("full")',
                   'trace_bundle_is_auditable(trace_bundle)', 'known_manifest_violation'):
        if marker not in pseudo:
            raise ValueError("Missing conceptual consumer obligation: " + marker)
    # Counterexamples: the previously missing checks and a conditional check
    # becoming unconditional must be rejected by this documentary guard.
    for key, field, value in [("A", "required_at", ["structural", "full"]),
                              ("B", "required_at", ["structural", "full"]),
                              ("C", "required_at", ["full"]),
                              ("D", "required_at", []),
                              ("H", "required_at", []),
                              ("E", "applies_when", "Always.")]:
        changed = copy.deepcopy(document)
        next(row for row in changed["assessment_matrix"]["checks"] if row["id"] == key)[field] = value
        try:
            validate_source(changed)
        except ValueError:
            continue
        raise AssertionError("Accepted documentary drift: " + key)
    print("Conformance matrix: A-H, two projections and six drift counterexamples passed; no implementation assessed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    check(parser.parse_args().write)
