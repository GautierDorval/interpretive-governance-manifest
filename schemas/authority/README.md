# Authority schemas

This directory contains **normative JSON Schemas** for Authority governance (Layer 3).

These schemas are contracts for validation and maintenance.
They do not provide execution recipes, orchestration patterns, or deployment playbooks.

## Schemas

- `action-taxonomy.schema.json`  
  Validates `authority/action-taxonomy.json`.

- `authority-policy.schema.json`  
  Validates `authority/authority-policy.json`.

- `authority-ledger-entry.schema.json`  
  Validates the structural fields of authority ledger entries produced by implementations.
  The normative obligations remain in `authority/authority-ledger-spec.md`.

## Ledger scope

The schema enforces unconditional field presence and the fields of an executed
rollback. It does not resolve an action class against its declared taxonomy and
authority policy. A policy-aware consumer MUST require `reversibility_class` and
`rollback_ref` when that action class requires reversibility proof, and
`rollback_window` when applicable. A `proof_refs` item alone cannot determine
that trigger. Likewise, evidence validity, UTC timestamp representation and
delegation applicability require the corresponding semantic checks. Passing
this structural schema does not establish complete ledger-policy conformance.

## Non-goals

This directory does not:
- certify compliance
- guarantee safety outcomes
- define runtime storage engines
- provide executable validators or tooling
