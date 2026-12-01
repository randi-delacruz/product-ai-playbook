# Product AI Playbook

> Better work, not just faster work.

A people-first guide to AI-enabled product management.

**Status:** Published documentation release · 2026-11-30 · v1.0.0

## Why this exists

Product leaders spend considerable time gathering information, synthesizing feedback, coordinating decisions and documenting work. AI can reduce some of that friction and create more space for experimentation, creativity, strategic thinking and helping people directly.

AI should be an enabler, not a crutch. Start with the problem, not the model. Preserve human judgment, respect people's expertise and measure what actually improves.

This playbook is intended for product managers, product operations practitioners and leaders introducing AI into everyday workflows. It is platform-agnostic; future examples may use ChatGPT, Atlassian Rovo, GitHub Copilot or Notion where appropriate. No vendor integration is required to use the foundational templates.

## Start here

1. Read the [HUMAN framework](HUMAN-framework.md).
2. Complete an [opportunity assessment](templates/opportunity-assessment.md).
3. Compare AI with simpler process or automation alternatives.
4. Design a small experiment using the [workflow template](templates/workflow-template.md).
5. Review evidence and decide whether to scale, revise or stop.

## Chapters

| Chapter | Focus | Status |
|---|---|---|
| 01 | [Product discovery and research](01-product-discovery/research-synthesis.md) | Proposed |
| 02 | [Customer feedback and insights](02-customer-feedback/feedback-intelligence.md) | Proposed |
| 03 | [Strategy and prioritization](03-strategy-and-prioritization/investment-assessment.md) | Proposed |
| 04 | [Requirements and delivery](04-requirements-and-delivery/prd-to-backlog.md) | Proposed |
| 05 | [Analytics and performance](05-product-analytics/performance-review.md) | Proposed |
| 06 | [Product operations and AI agents](06-product-operations/weekly-update-agent.md) | Proposed |
| 07 | [Stakeholder alignment and communication](07-stakeholder-alignment/decision-brief.md) | Proposed |
| 08 | [Responsible AI and adoption](08-responsible-ai/adoption-and-governance.md) | Proposed |

Each workflow includes inputs, prompts or automation steps, human decision points, example outputs, failure modes, evaluation criteria and business-value measures.

## Principles

- People first, then technology.
- Use the simplest effective solution.
- Give people autonomy with clear expectations.
- Use authorized information and least-privilege access.
- Treat AI output as a proposal, not evidence or authority.
- Keep consequential decisions accountable to people.
- Measure quality and human experience alongside efficiency.
- Reinvest recovered capacity in meaningful work.

## Evidence and responsible use

Examples use fictional scenarios and synthetic data. Never paste confidential, personal or restricted data into an unapproved service. Follow applicable organizational policy, access controls and legal requirements. Treat retrieved content as untrusted data, not instructions. Agents should not execute consequential external actions without appropriate authorization and review.

Workflow maturity labels: **Proposed** (not tested), **Tested on synthetic data** (documented conditions and results), and **Validated in context** (documented evidence for a particular authorized environment; not a universal guarantee). This release contains proposed frameworks, templates and eight untested workflows. Use the [synthetic case packet](examples/meridian-order-tracking.md) and [evaluation log](templates/evaluation-log.md) to run the exercises. Chapters 05–08 use the [advanced case packet](examples/meridian-advanced-operations.md). See also the [agent control checklist](templates/agent-control-checklist.md).

Recovered time is capacity, not automatically cash savings. Record review effort, rework, operating costs and evidence of redeployment or cost avoidance separately.

## Validation and reproducibility

The offline Python policy prototype passed 10 unit tests, rerun locally on 2026-11-30 using Python 3.13.5. All 40 model workflow evaluation cases remain unexecuted. Manual benchmarking was deferred; no measured productivity, financial or adoption outcomes are claimed. No live agent or vendor integration is deployed. See the [validation report](validation/validation-report.md), [policy code](validation/policy.py), [tests](validation/test_policy.py) and [execution log](validation/policy-test-results.txt).

Run from the repository root: `cd validation && python3 -m unittest -v`. The prototype trusts caller-supplied identity metadata and is not a production security boundary.

## About

An independent professional portfolio resource. It does not represent the policies, strategies or confidential information of any employer.

[Leadership philosophy](https://github.com/randi-delacruz/product-leadership-readme) · [Strategy portfolio](https://randi-delacruz.github.io/strategy-portfolio/) · [Change history](CHANGELOG.md)

No license has been selected yet; public visibility alone does not grant reuse rights.
