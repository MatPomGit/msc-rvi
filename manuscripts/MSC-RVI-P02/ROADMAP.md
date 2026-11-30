# MSC-RVI-P02: Execution index

This index does not replace the issue queue or protocol. Sources: [README](README.md), [protocol](../../experiments/exp02_localization/protocol.md), [AUTOPILOT_PLAN](../../AUTOPILOT_PLAN.md), [PROJECT_STATE](../../PROJECT_STATE.yaml). Existing master issue #6 and common #16–20, #38–40, #70–74 remain authoritative; paper-specific issues 23,24,92. Preserve existing evidence and current scientific status.

| ID | Task | Acceptance | Dependency | Evidence/status |
| --- | --- | --- | --- | --- |
| T01 | Reconcile current Issues, novelty and protocol; Freeze wrong-instance rate across all requests, minimum correct-selection requirement, abstention and absent targets. | Approved estimand, comparator, unit and split | Existing common gates | NOT_VERIFIED |
| T02 | Generate distractor/occlusion/separation scenarios with independent identity truth and held-out objects/sessions. | Versioned fixture/manifest, independent oracle and tests | T01 and relevant gates | NOT_VERIFIED |
| T03 | Compare visual, spatial, fused models with matched observations; report correct selection and abstention. | Immutable outputs, uncertainty and failure ledger | T02, frozen protocol and applicable approvals | NOT_VERIFIED |
| T04 | Reconcile evidence package and manuscript with #39/#40 | Reproducible PDF and owner decision | T03 | NOT_VERIFIED |

Next: select first eligible unfinished Issue after checking current evidence; no parallel queue. No physical robot movement, human recruitment, submission or spending without separate authorization.
