#!/usr/bin/env python3
"""Counterexamples for the written ledger contract, not runtime authorization tests."""
import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def validate_ledger_contract():
    schema = json.loads((ROOT / "schemas/authority/authority-ledger-entry.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    ordinary = json.loads((ROOT / "examples/authority-ledger-entry.example.json").read_text(encoding="utf-8"))
    validator.validate(ordinary)
    rollback = {**ordinary, "decision": "rollback", "rollback_of": "EXAMPLE-0000",
                "rollback_outcome": "success", "rollback_notes": "Synthetic rollback example; no action occurred."}
    validator.validate(rollback)
    checked = 2
    # These obligations come from authority-ledger-spec.md, independently of schema.required.
    for case, fields in [(ordinary, ["proof_model_version", "constraints", "notes"]),
                         (rollback, ["rollback_of", "rollback_outcome", "rollback_notes"])]:
        for field in fields:
            missing = copy.deepcopy(case)
            del missing[field]
            errors = list(validator.iter_errors(missing))
            if not any(e.validator == "required" and field in e.message for e in errors):
                raise AssertionError(f"Ledger entry without {field} was not rejected for its missing obligation")
            checked += 1
    # Reproduce both audit counterexamples: the combined omissions must remain invalid.
    for case in [ordinary, rollback]:
        missing = {k: v for k, v in case.items() if k not in {"proof_model_version", "constraints", "notes", "rollback_notes"}}
        if validator.is_valid(missing):
            raise AssertionError("Audit counterexample was accepted")
        checked += 1
    # Do not make delegated or rollback-only fields unconditional.
    for decision in ["allow", "deny", "escalate", "simulate"]:
        validator.validate({**ordinary, "decision": decision})
        checked += 1
    print(f"Authority ledger contract: {checked} structural cases passed; no runtime action tested.")


if __name__ == "__main__":
    validate_ledger_contract()
