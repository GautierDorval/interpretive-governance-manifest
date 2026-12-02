# Changelog

## 1.5.1 — Multisite boundary clarification

- Clarified that this repository is the normative source for the Interpretive Governance standard, not a portfolio hub, product catalog, or commercial routing surface.
- Added explicit references to the distributed authority map for cross-site role arbitration outside the standard itself.
- Added `ECOSYSTEM.md` and updated onboarding and governance docs to preserve the standard/repository boundary.
- Updated `.well-known/interpretive-governance.json` with ecosystem-boundary metadata.
- Recomputed `integrity/hashes.json`.

## Unreleased

- Discovery repair (2026-12-02): a fresh authorized HTTP check found 33 parent
  resource URLs returning 404, with a positive site control returning 200.
  The discovery pointer now resolves those same-role resources to immutable
  source snapshot `9c7ae9a9687dd7be0519aa9b14792a73228b5a3d`. Existing tagged extensions,
  website identity, normative resource identifiers and historical snapshots are
  preserved. The measurement directory points to its actual README object.
  This is a repository-reference repair, not a site deployment or a new SSA-E pin.

- Audit correction (2026-12-02): aligned unconditional ledger-field presence and
  executed-rollback fields with the written specification. Action-class reversibility
  requirements and other semantic obligations remain explicit policy-aware checks,
  not guarantees of structural schema acceptance. Added a
  complete synthetic example and 14 positive/negative structural cases to the
  permanent schema check; these are not runtime authorization tests.
- Added one A-H assessment matrix and generated its CONFORMANCE/VALIDATOR
  projections. Structural traceability and the omitted H pseudologic check are
  explicit. By author decision, D remains at full conformance; the manifest's
  prohibition on persuasive claims without evidence still applies at every level.
  Applicability and unassessed checks remain distinct from successful checks.
  The two-column documentary projection keeps conditions readable on narrow screens.
- Preserved the pre-audit pseudologic requirements A and B for informative
  alignment, including the rejection of missing statement typing. The matrix and
  level description distinguish inference from fact without claiming to decide
  factual truth. Six drift counterexamples guard the matrix. No executable
  conformity assessment or certification is introduced.
- Bounded discovery repair to the entrypoint: remaining active-document navigation
  links to former site paths are not claimed repaired.
- Repaired the historical graph's H-Layer reference using the byte-identical
  artifact at v1.4.1, regenerated both projections, and corrected the duplicate
  section 7 numbering in CONFORMANCE. Existing tags and version snapshots are
  unchanged. Extended the integrity inventory to the corrected normative surfaces.

- Requalified `registries/entity-graph/` and the root `entity-graph.jsonld` and
  `entity-graph.yaml` as a historical snapshot: the graph served on
  gautierdorval.com is maintained with its governance overlay. Snapshot content
  unchanged.
- Declared `https://gautierdorval.com/en/entity/#person` as `sameAs` of the
  person node in `authority-graph.jsonld`, and used it in the Schema-layer
  profile and templates (legacy alias kept). Recomputed `integrity/hashes.json`.
- Clarified the boundary between the normative standard, its conceptual
  conformance-assessment procedure, repository artifact checks, and external
  executable test instruments. No conformance criterion or manifest semantic
  changed, and no certification authority was introduced.
- Added proposed CCL (Causal Context Layer) extension with schemas and neutral examples.
- Added proposed semantic-boundary extension, false-neighbor profile, and proximity-causality protocol schema.
- Added proposed maximalist governance package manifest schema and example.
- Added experimental measurement report shapes for future false-neighbor and proximity-causality evaluation runs.
- Added maturity statuses for draft/proposed/experimental/stable/deprecated extension lifecycle.
- Added ZIP-safe fallback to JSON syntax validation when `.git` is not available.
- Regenerated entity graph source artifacts for proposed CCL, semantic-boundary, and false-neighbor terms, with updated integrity hashes.

- Security and integrity audit: aligned all pinned artifact URLs with declared `pinned_version` (v1.2.0 → v1.4.1 for authority/ops-pack).
- Aligned `.well-known/interpretive-governance.json` with manifest versions (v1.1.0 → v1.4.1) and added CTIC extension entry.
- Updated `index.html` extension links to v1.4.1 and fixed broken link (`.m` → `.md`).
- Added `push: branches: [main]` trigger to 5 CI workflows to prevent bypass on direct push.
- Extended `verify_pinned_raw_parity.py` to verify individual artifact URLs match their block's `pinned_version`.
- Replaced inline CI Python in `ci-validate.yml` with call to `scripts/validate_json_syntax.py`.
- Fixed `validate_json_syntax.py` to filter JSON-only files from critical list.
- Pinned `requirements.txt` versions (`pyyaml==6.0.2`, `jsonschema==4.23.0`).
- Added Content-Security-Policy meta tags to `index.html` and `context.html`.
- Added `.gitignore` and removed `.patch` development artifact from tracking.
- Recomputed `integrity/hashes.json`.
- Added canonical registry cross-links (definitions, lexicon, public specification, ontological architecture).
- Documentation and consistency improvements under discussion.
- Added LLM-first publishing Schema-layer module (guidance + templates).
- Added Git source-of-truth entity graph registry + generator (YAML source → JSON-LD + YAML fallback).
- Added CI check to prevent entity graph artifacts from drifting out of sync (generator diff).

> Note: the `/versions/0.x/` directory tracks historical snapshots of the
> Interpretive Governance manifest (core standard).
> `1.x` releases track the stabilization and extension of the layered governance
> architecture beyond the core manifest.

---

## 1.5.0 — CTIC extension (cross-layer transactional integrity)

- Added **CTIC** extension: cross-layer transactional integrity for dynamic market-state variables (price, stock, delivery, promotions).
  - Added normative rules CTIC-1 through CTIC-6: `extensions/ctic/ctic.md`
  - Added CTIC compliance report schema + minimal example:
    - `schemas/ctic-compliance-report.schema.json`
    - `examples/ctic-compliance-report.example.json`
- Registered CTIC as a pinned extension in:
  - `interpretive-governance.manifest.json`
  - `/.well-known/interpretive-governance.json`
- Updated JSON Schema validation mapping to include the CTIC example report.
- Updated integrity hashes for modified critical artifacts.

No changes to interpretive core semantics, Q-Layer semantics, or executable authority boundaries.

---

## 1.4.1 — Adoption hardening (licensing + governance) + manifest/schema consistency

- Added explicit licensing:
  - Documentation licensed under **CC BY 4.0**
  - Schemas and scripts licensed under **Apache-2.0**
  See: `LICENSE`, `LICENSES/`, `NOTICE`.
- Added governance and onboarding documents:
  - `GOVERNANCE.md`
  - `CONTRIBUTING.md`
  - `GETTING-STARTED.md`
- Fixed canonical manifest / schema consistency:
  - Added `non_negotiables.statement_types_required`
  - Added `non_negotiables.facts_vs_inference_separation` (compatibility alias)
  - Added `canonical.schema`
- Fixed pinned raw URL parity (`pinned_version` ↔ `raw_base`) for repository extensions.
- Fixed legacy JSON redirect stubs under `extensions/ops-pack/M-layer/` to remain link-preserving
  while keeping JSON validation green.
- Updated integrity hashes for critical artifacts.

No changes to the memory governance primitives or MEM-layer semantics introduced in `1.4.0`.

---
## 1.4.0 — Memory governance (MEM-layer) + core memory-aware primitives (v0.2.0)

- Introduced **memory-aware core primitives** for stateful systems (RAG with persistence, agent memory, consolidation, controlled forgetting).
- Added core snapshot `versions/0.2.0/`:
  - `versions/0.2.0/interpretive-governance.manifest.json` (adds `memory_governance` scope and memory-aware conformance triggers)
  - `versions/0.2.0/memory-governance-primitives.md` (normative primitives: MemoryObject, MemoryLog, consolidation, controlled forgetting, temporal integrity)
- Added **MEM-layer** to the ops-pack extensions:
  - `extensions/ops-pack/MEM-layer/memory-governance.md`
  - `extensions/ops-pack/MEM-layer/memory-consolidation-policy.md`
  - `extensions/ops-pack/MEM-layer/temporal-integrity.md`
  - `extensions/ops-pack/MEM-layer/controlled-forgetting.md`
  - `extensions/ops-pack/MEM-layer/memory-logging-minimum.md`
  - `extensions/ops-pack/MEM-layer/examples/` (MemoryObject, MemoryLog, conformance break scenario)
- Renamed the memory governance layer from `extensions/ops-pack/M-layer/` to `extensions/ops-pack/MEM-layer/`
  to avoid collision with the existing `ops-pack/M-layer/` designation (multi-agent coordination).
  The legacy path is retained as a redirect stub.
- Added schemas:
  - `schemas/memory-object.schema.json`
  - `schemas/memory-log.schema.json`
- Reserved a **non-normative** evaluation protocol scaffold for stateful drift analysis:
  - `protocols/memory-drift-audit/` (draft; applies existing primitives, does not introduce new core primitives or scoring)
- No changes to the interpretive core semantics, Q-Layer semantics, or executable authority boundaries.
  This release adds a memory-aware profile and operational invariants for systems that persist state over time.

---

## 1.3.0 — Interpretation integrity audit protocol (IIA)

- Added Interpretation integrity audit protocol (canonical protocol + public projection).
- Added audit report schema and minimal example for interpretation integrity audits.
- Updated `interpretive-index.json` and `authority-graph.jsonld` to reference the new protocol and schema.
- Updated integrity checklist coverage for the new protocol and schema.
- Updated integrity hashes for critical artifacts.
- No changes to the interpretive core, Q-Layer semantics, or executable authority boundaries.

---

## 1.2.0 — Integrity locking (V-Layer extension)

- Introduced **Integrity locking (artifact hashing)** as an optional V-Layer mechanism.
- Added `ops-pack/V-layer/integrity-locks.md`.
- Clarified SHA-256 fingerprinting discipline for critical machine-first artifacts.
- Defined scope boundaries: integrity hashes are drift-control signals, not authority proofs.
- No changes to interpretive core, Q-Layer semantics, or executable authority boundaries.

This release strengthens drift detection and artifact traceability
without redefining the layered governance model.

---

## 1.1.0 — Authority governance (Layer 3) + ops pack (minimal)

- Introduced **Authority governance (Layer 3)**:
  - `authority/inference-vs-authority.md`
  - `authority/action-taxonomy.json`
  - `authority/proof-model.md`
  - `authority/authority-policy.json`
  - `authority/authority-ledger-spec.md`
  - `authority/role-topology.md`
  - `authority/incentive-integrity.md`
  - `authority/non-objectives.md`

- Introduced **Agentic operations pack (minimal)**:
  - `ops-pack/H-layer/human-oversight-protocol.md`
  - `ops-pack/P-layer/privacy-data-lineage.md`
  - `ops-pack/V-layer/versioning-drift-change-control.md`
  - `ops-pack/S-layer/security-abuse-resistance.md`
  - `ops-pack/IR-layer/incident-response.md`

This release formally separates **interpretation** from **executable authority**
and introduces the minimal operational primitives required for real-world
agentic systems, without redefining the interpretive core.

---

## 1.0.0 — Ontology locked — layered governance baseline

- Formalized and locked the layered governance baseline:
  - Layer 0 — Ontology
  - Layer 1 — Interpretive Governance
  - Layer 2 — Constraintive Governance

- No new functional modules introduced.
- This release exists to mark a **semantic and architectural stabilization point**
prior to the introduction of executable authority governance.

---

## 0.1.2 — Response legitimacy compatibility (Q-Layer)

- Introduced explicit response legitimacy concepts in the manifest.
- Clarified compatibility with the SSA-E + A2 **Q-Layer** (response authorization).
- Published immutable snapshot under `/versions/0.1.2/`.

---

## 0.1.1

- Added explicit non-equivalence with the academic field of interpretive governance.
- Introduced formal scope boundaries for machine-first usage.
- Clarified provenance and non-normative context separation.
- Published immutable snapshot under `/versions/0.1.1/`.

---

## 0.1.0

- Initial publication of the Interpretive Governance manifest.
