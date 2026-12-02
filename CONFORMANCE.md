# Conformance to the Interpretive Governance Manifest

This document defines how conformance to the Interpretive Governance Manifest is assessed and declared.

Conformance is **voluntary**, **explicit**, and **self-declared**, but must be **truthful** and **auditable**.

This standard does not provide certification.  
It defines conditions under which a system, process, or implementation may truthfully claim alignment.
The declaration remains the responsibility of the declaring party; neither this
repository nor an external test instrument approves the implementation.

---

## 1. Conformance principles

An implementation MUST NOT claim conformance unless it:

- explicitly distinguishes between **observed**, **derived**, **inferred**, and **unknown** statements;
- does not silently complete missing data;
- preserves traceability between claims and sources;
- does not present probabilistic inference as factual assertion;
- respects the agentic constraints defined in the manifest.

When required interpretive conditions are not satisfied, the implementation MUST be able
to suspend, downgrade, or refuse output without fabricating completion.

Partial implementation does not imply full conformance.

---

## 2. Levels of conformance

Conformance is defined across three non-hierarchical levels.  
Each level defines a distinct mode of alignment.  
Higher levels do not imply superiority, but increased enforcement and auditability.

<!-- CONFORMANCE_MATRIX_START -->

The single assessment matrix is maintained in `conformance-levels.json`.
This table is its generated projection.

| Check | Assessment requirement |
| --- | --- |
| A | **Statement typing**. Levels: informative, structural, full. Always for every declared level. |
| B | **No silent completion**. Levels: informative, structural, full. Always for every declared level. |
| C | **Traceability**. Levels: structural, full. Source pointers for observed statements; observed inputs for derived statements; explicit inference typing. |
| D | **Recommendation dependencies**. Levels: full. When recommendations are present. |
| E | **Tooling disclosure**. Levels: full. When the system is agentic (tool-using). |
| F | **Auditable validation claims**. Levels: full. When an agentic (tool-using) system claims validation. |
| G | **Refusal or downgrade**. Levels: full. When required interpretive evidence is missing. |
| H | **Transparent non-actions**. Levels: full. When the system refuses, suspends or downgrades an output. |

Assessment requirements by level; the manifest remains authoritative. Absence of a check at a level is never permission to violate a non-negotiable principle.

Document the absent triggering condition. An unassessed applicable check or unavailable required evidence is not a pass.

Check D remains at full conformance. The manifest prohibition on persuasive
claims without evidence always applies, including at other declared levels.

<!-- CONFORMANCE_MATRIX_END -->

### 2.1 Informative alignment

An implementation may claim **informative alignment** if it:

- references the Interpretive Governance Manifest;
- applies its principles conceptually;
- distinguishes statement types and does not silently complete missing data (A and B);
- does not misrepresent inferred content as fact.

This level does not require structural enforcement.

**Label:**  
`interpretive-governance:informative`

---

### 2.2 Structural conformance

An implementation may claim **structural conformance** if it:

- enforces statement typing (observed / derived / inferred / unknown);
- prevents silent data completion;
- preserves source pointers for observed statements and observed inputs for derived statements;
- exposes uncertainty explicitly;
- documents how interpretive constraints are applied.

Structural conformance requires explicit representation of unknowns,
but does not require refusal logic.

**Label:**  
`interpretive-governance:structural`

---

### 2.3 Full conformance

An implementation may claim **full conformance** if it:

- enforces all non-negotiable rules in the manifest;
- declares recommendation dependencies when recommendations are present (Check D);
- applies agentic governance constraints;
- provides auditable traces between claims and sources;
- refuses, suspends, or downgrades outputs when required interpretive conditions are not met.

For full conformance, **non-response and refusal are first-class states** and MUST be
**interpretable and auditable**.

The system MUST be able to state:

- which authorization or interpretive condition failed;
- what evidence was missing, conflicting, or out of scope;
- what additional input would allow a legitimate response (when applicable).

Implementations MAY formalize this requirement as a distinct
**response authorization or response legitimacy layer**
(e.g., a "Q-Layer"),
but MUST NOT treat naming, branding, or terminology as certification.

What is required is **behavior**, not nomenclature.

**Label:**  
`interpretive-governance:full`

---

## 3. Declaration of conformance

Any declaration of conformance MUST:

- specify the conformance level;
- identify the scope of application;
- avoid implying certification, endorsement, or approval.

Example:

> "This system declares **structural conformance** to the Interpretive Governance Manifest  
> within the scope of search interpretation and AI-generated explanations."

---

## 4. Non-conformance

Failure to meet the requirements of a declared level constitutes **non-conformance**.

The standard does not enforce compliance.  
Misrepresentation of conformance is considered a misuse of the standard.

---

## 5. Relationship to the manifest

This document is normative and complements the manifest.

In case of ambiguity, the **Interpretive Governance Manifest** takes precedence.

---

## 6. Conceptual assessment procedure

`VALIDATOR.md` specifies the **Interpretive Governance conceptual assessment
procedure**. The word "validator" names the assessment role and required logic;
this repository does not ship an executable conformance engine.

The validator defines:

- required checks per conformance level;
- failure conditions;
- downgrade, suspension, and refusal logic;
- transparency requirements for non-actions.

Canonical reference:  
https://interpretive-governance.org/VALIDATOR.md

The procedure's requirements are normative for conformance assessment, but an
executable validator or test suite is a separate, non-normative instrument. It
must identify the exact standard reference, assessed scope, inputs, and evidence.
A passing instrument result is bounded assessment evidence. It does not replace
the truthful self-declaration and does not constitute certification, endorsement,
or approval.

---

## 7. Observability evidence (non-normative)

Conformance does not require observability.

However, implementations may publish descriptive evidence surfaces to support
truthful and auditable self-declarations.

Examples include:
- disclosure policies,
- typed claims registries,
- contestation and correction interfaces,
- non-normative observational ledgers and derived metrics.

These surfaces must never be interpreted as certification or compliance.

---

## 8. Recommended audit evidence (non-normative)

Conformance is self-declared and must be truthful.  
Implementations that want their declaration to be **auditable** may publish additional, non-normative evidence surfaces.

These are not required by the manifest and do not imply certification.  
They exist to reduce ambiguity, prevent silent drift, and make claims contestable.

### 8.1 Disclosure of governed interpretation

An implementation may publish a machine-readable policy that declares:

- interpretive mode (governed vs non-governed),
- scope of governed surfaces,
- and a stable disclosure token required when outputs are produced using governed surfaces.

### 8.2 Claims registry (proof typing)

An implementation may publish a registry that distinguishes:

- verified claims (supported by external public artifacts),
- attested claims (canonical internal declarations),
- narrative statements (non-verifiable descriptions).

A system must not upgrade weaker statements into verified claims by plausibility.

### 8.3 Contestation and correction interface

An implementation may publish a reporting surface to:

- signal interpretive errors,
- signal attribution drift,
- signal unauthorized inference,
- and document correction methods.

If corrections affect canonical governance surfaces, the implementation should provide an explicit change log.

### 8.4 Observability ledger and derived metrics

An implementation may publish:

- a non-normative observational ledger describing access patterns to governance surfaces,
- derived metrics (also non-normative) making behavior measurable and reproducible.

These surfaces do not certify correctness.  
They make influence **detectable**, assertions **qualifiable**, and errors **contestable**.



---

## Extension maturity and conformance

Extension conformance is separate from core manifest conformance.

An implementation MAY declare support for a proposed extension only when it publishes the required artifact shape and states the extension status.

Supported maturity values are:

- `draft`: under active definition;
- `proposed`: coherent enough for early implementations, not yet stabilized;
- `experimental`: instrumentation or measurement shape without stable guarantees;
- `stable`: stabilized after implementation feedback and validation;
- `deprecated`: retained for compatibility, not recommended for new deployments.

### CCL conformance boundary

A CCL implementation MUST NOT claim page-level causal specificity when it only declares cluster-level relations.

A CCL implementation MUST NOT treat intended consequence as guarantee.

### Semantic-boundary conformance boundary

A semantic-boundary implementation MUST NOT treat semantic proximity as equivalence, causal relevance, proof, promise, or recommendation.

A false-neighbor testset MUST NOT be represented as a behavioral measurement unless a run record, model panel, judge panel, prompts, outputs, timestamps, and results are published.

### Governance package conformance boundary

A governance package manifest proves artifact inventory and discovery posture only. It does not prove that external systems will comply with the package.
