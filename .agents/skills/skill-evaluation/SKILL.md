---
name: skill-evaluation
description: Benchmark an agent skill revision, test implicit routing, or compare agent workflows with repeatable tasks and blind grading. Skip product acceptance testing, ordinary code tests and deciding which skills to build.
---

# Test whether the skill changes decisions

1. State a hypothesis and freeze the installed version, candidate, fixture and rubric by hash before trials. Keep a private folder per run outside active discovery. Include a realistic positive, an ambiguous neighbor, a negative, a known failure and an unseen transfer case. Keep scoring criteria out of worker prompts. Never tune against held-out cases then call them unseen.
2. Compare installed versus candidate and optionally no skill. Use identical model, reasoning, budget, tools, fixture and prompt. Give authorized independent evaluators fresh contexts, one condition each. Start with three trials per condition for a consistency check. If independence is unavailable, call it a walkthrough. Save answers, errors, tools used, duration and token cost when reported. No live writes, product CI or private data in fixtures.
3. Test routing separately in clean sessions without naming a skill. Verify actual file loads or invocation events. Report intended hits, missed triggers, false positives and unknowns separately. A description match, installed listing or explicit invocation proves less. Check neighboring skills too.
4. Prefer executable assertions for arithmetic, artifact existence, source identity and safety. For judgments randomize labels per pair, strip identifying metadata, keep the key separate and ask a blind judge to cite observable differences against the frozen rubric. Allow ties. Treat fabricated proof and unauthorized actions as blockers regardless of points.
5. Report each case, raw denominators, variability, regressions, omissions and cost. Save the losing examples. Recheck after edits on fresh cases. Preserve the previous version and restore only owned files if needed. Never self-publish or change activation settings.

> Hypothesis · versions / hashes · inputs · conditions · raw links · per-case score and spread · routing matrix · blockers · adopt / revise / revert

Example — Compare two handoff prompts on a missing recording and an unrelated CSS request. Count false passes independently of writing quality. A green validator only demonstrates structural validity.
