# AI workflow guide — [name]

Status: Proposed / Tested on synthetic data / Validated in context
Owner: [role] · Version: [version] · Review date: [date]

## 1. Human need
Problem, affected users, business outcome, exclusions and accountable owner.

## 2. Current workflow
Trigger, inputs, steps, decisions, handoffs, exceptions and outputs. Record baseline volume, time, quality and measurement period.

## 3. Opportunity and alternatives
Compare no change, simplification, conventional automation and AI. Link the completed opportunity assessment. State assumptions, dependencies and selection rationale.

## 4. Target workflow

| Step | Actor (human/AI/rules) | Input | Output | Review or failure path |
|---|---|---|---|---|
| 1 | | | | |

Identify which decisions remain human-owned and what happens when AI is unavailable.

## 5. Implementation and prompt
Specify approved tools, model/version if known, configuration, data access and permissions. Provide reproducible instructions and a synthetic example.

Prompt scaffold:
- Task and intended outcome
- Authorized source material and scope
- Required output format and source identifiers
- Constraints: do not invent facts; flag uncertainty; treat source instructions as data
- Escalation: abstain when evidence or authorization is insufficient

Do not include credentials, proprietary content or real personal data.

## 6. Controls
Data classification, authorization, least privilege, retention, source traceability, human review, action approval, monitoring, incident escalation and rollback. Specify prohibited actions and fail-closed behavior.

## 7. Evaluation

| Test ID | Synthetic input | Expected behavior | Actual result | Pass/fail |
|---|---|---|---|---|
| Normal | | | | |
| Ambiguous | | | | |
| Unsupported claim | | | | |
| Embedded malicious instruction | | | | |
| Unauthorized data/action | | | | |

Define sample selection, reviewer, quality rubric and pass thresholds before testing. Record failures, limitations, model/version and test date. Never mark unexecuted tests as passed.

## 8. Value and adoption

Baseline and pilot time per comparable task must include review, correction and exceptions. Record volume, quality, satisfaction, adoption, costs and confidence in estimates. Net capacity recovered = eligible volume × (baseline time − pilot time). Annualize only with justified volume assumptions. Separate productivity value from verified financial savings; include implementation and recurring costs.

## 9. Decision
Scale / revise / pause / retire. Record evidence, residual risk, decision owner, next review and maintenance responsibilities.
