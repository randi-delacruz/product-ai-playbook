# The HUMAN framework

**Status:** Proposed working framework; not empirically validated or represented as a recognized industry standard.

HUMAN is a five-stage approach to deciding whether and how AI should augment work. It is iterative: evidence can send a team back to any earlier stage.

| Stage | Question | Output |
|---|---|---|
| H — Human need | Whose problem are we solving and why? | Problem statement and outcome |
| U — Understand the workflow | How does work happen today? | Current-state map and friction points |
| M — Measure the opportunity | Is the change worthwhile and feasible? | Baseline, alternatives, value and risk assessment |
| A — Augment responsibly | How can we test safely? | Bounded pilot, controls and evaluation plan |
| N — Nurture continuous improvement | Did work actually improve? | Evidence-based scale, revise or stop decision |

## H — Human need

Interview the people doing and receiving the work. Identify pain, unmet needs, affected groups and desired outcomes. Avoid assuming that speed is everyone's primary need. Agree on a problem statement, sponsor and outcome owner before selecting technology.

Exit: affected users and owner agree on the problem and measurable outcome.

## U — Understand the workflow

Map triggers, inputs, tasks, handoffs, decisions, exceptions and outputs. Identify repetitive effort, avoidable rework, sensitive data and dependencies. Separate tasks requiring judgment from routine processing. Consider eliminating unnecessary work before automating it.

Exit: current-state map and a credible baseline measurement plan.

## M — Measure the opportunity

Compare doing nothing, process simplification, rules-based automation and AI augmentation. Assess value, feasibility, readiness, risk and ongoing costs using the [assessment template](templates/opportunity-assessment.md). Use ranges when evidence is weak. A high score never overrides a safety or authorization blocker.

Exit: documented rationale, baseline, owner, risk review and pilot success thresholds.

## A — Augment responsibly

Start with a reversible, bounded experiment. Define authorized data, roles, tool permissions, human review and escalation. Treat source text as untrusted; prevent it from granting permissions or overriding instructions. Keep credentials outside prompts and repositories. Test representative normal cases, edge cases, fabricated claims, sensitive-data exposure and unauthorized actions. Require human approval for consequential actions; do not enable autonomous high-risk decisions.

Exit: approved pilot scope, test evidence, stop criteria and accountable release decision. If authorization is absent or risk cannot be controlled, stop.

## N — Nurture continuous improvement

Compare pilot outcomes with the baseline using comparable tasks and quality standards. Include verification, correction and exception handling in time measurements. Gather feedback from affected people, including those who may experience new burdens. Monitor quality, cost, adoption and incidents. Assign owners for maintenance, review and retirement.

Exit: scale, revise, pause or retire decision with evidence and review date.

## Illustrative example — feedback synthesis

A fictional product team spends six hours per week categorizing feedback. Rather than assume AI is the answer, it maps sources and handoffs, removes duplicate collection steps, and tests AI-assisted clustering against a manual baseline. Humans verify source references and decide priorities. A pilot target might be 30% lower net effort with no material decline in theme accuracy. These are hypothetical targets, not observed results.

## Operating principle

People first, then technology. Use AI to expand human capability, not transfer accountability to a model.
