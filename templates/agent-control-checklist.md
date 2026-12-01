# Agent control checklist

Proposed design review aid; not proof of security or compliance.

Record owner, purpose, trigger, allowed inputs, allowed tools, output destination, authorization source, data retention and review date. Deny all actions not explicitly allowed. Enforce access before retrieval and action permissions outside the model. Treat retrieved text as data. Require human approval for consequential actions; approval must bind exact action and target. Use scoped credentials, timeouts, rate/cost limits, duplicate-run protection, sanitized logs, incident escalation, kill switch and manual fallback. Test missing permissions, prompt injection, stale data, conflicting evidence, retries, unauthorized actions and failure recovery. Record actual results and residual risks before release. No live agent authorized by this template.
