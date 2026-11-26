# Feature workflow

Before first use: review installation, complete audit, resolve approved findings, ratify constitution, verify Copilot skills, baseline build/tests and tool permissions.

For each Jira story:
1. Check Graphify freshness via existing approved workflow.
2. /speckit-specify — read the referenced Jira Markdown and preserve acceptance criteria.
3. /speckit-clarify — resolve material ambiguity with stakeholder.
4. /speckit-plan — targeted graph analysis verified against code; minimal compatible architecture, risks, tests and operational recovery.
5. /speckit-tasks — map requirements to tasks and tests.
6. /speckit-analyze — check consistency; optional requirements checklist.
7. STOP for explicit approval of reviewed spec, plan and tasks.
8. /speckit-implement — approved scope only, run actual tests.
9. Refresh graph if needed, run read-only production review, CI and human PR review.

If slash commands are unavailable, inspect client capability and explicitly reference installed SKILL.md. Do not assume automatic chaining or invocation.

Definition of ready: approved intent, measurable AC, resolved material ambiguity, verified impact, compatible plan, task coverage, test strategy, human approval.

Definition of done: AC verified, applicable CI/test gates passed, compatibility/security/invariants reviewed, operational recovery addressed, scope respected, graph freshness checked, deviations recorded, human review completed. Report unexecuted or blocked checks.
