# Customer Intelligence MVP
Status: foundation approved 2026-12-14; implementation and evaluation pending.
Independent portfolio project; synthetic data only. Existing v1 documentation remains unchanged.
## Product requirements
User: product manager synthesizing fragmented feedback. Objective: reduce total handling time without degrading evidence quality.
Import CSV with feedback_id, source, text. Reject missing fields and blank IDs/text; trim whitespace; preserve source text. Identical repeated IDs count once and are reported; conflicting records with same ID block processing. Empty valid input returns zero records without model calls. Initial limit 50 records, 2000 characters per text.
Classify each unique ID into exactly one stable category: status clarity, link discoverability, positive tracking experience, other, ambiguous. Allow proposed emerging themes separately, with supporting IDs; never silently alter taxonomy. Show original feedback and classification for every record; require explicit accept or correction before synthesis. Aggregate approved labels in code. Generate opportunity hypotheses grounded in approved records, not roadmap decisions. Export reviewed classifications, counts, hypotheses and evidence IDs.
No external write actions, connectors, real customer data, autonomous planning, vector database or production authentication. Local first; public demo requires separate privacy, abuse, cost and security review.
## Decisions
User approved balanced efficiency/quality, hybrid taxonomy, full human review, multi-stage validation/synthesis, local-first deployment, collaborative implementation and $10 API testing budget on 2026-12-14.
Design refinements: stable taxonomy; emerging themes are proposals; quality gates precede speed; compare simpler alternatives; mock by default. Budget is a ceiling, not a purchase or guarantee of provider-side enforcement.
## Release criteria
See evaluation-plan.md. No results claimed. See architecture.md and exercise-01.md.
