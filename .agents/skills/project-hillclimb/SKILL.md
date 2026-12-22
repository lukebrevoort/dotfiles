---
name: project-hillclimb
description: Iteratively optimize a measured project workload under a budget. Use for hill climbing, repeated performance experiments or reducing expensive work while preserving correctness. Skip one-off fixes, baseline-only measurements, design exploration and skill grading.
---

# Luke’s project hillclimb

Start with the sentence Luke could act on. Name the user action, what must finish, the expensive operation and what would make a faster result wrong. Optimize one quantity. A valid outcome can be no winner.

## Make a project card

Copy this into the existing private verification brief. Use the closest project’s own harness and replace stale references. Keep a single owner for the measurement.

> Job and evidence tier · original SHA and local patch digest · host, build, toolchain and flags · fixture IDs and hashes · primary metric per unit of correct work · target and smallest useful change · correctness, accessibility and resource limits · noise controls and pair count · held-out case · exact commands · time and attempt budget · allowed paths and rollback.

- **Folio.** For canvas readiness, page prefetch or memory experiments use the [page rendering protocol](references/folio-pages.md). Separate instrument overhead from app latency. For reopen, require the right saved revision visibly drawn on the input-ready canvas, correct ink, unchanged neighbor and erase/undo recovery. A blank crop or moved writing line can pass a state assertion. Check pixels and anchors when relevant. Missing native producer means timing blocked. For reporter work preserve every row, missing status, unit, percentile and raw event.
- **Reading dashboard.** Count page queries per matched response. Require identical ordering, cursor bytes, account boundaries, rows and errors under tied timestamps and empty filters. Preserve legitimate work in a nonempty control.
- **Portfolio.** Measure the correct decoded project image visible after a selection, including rapid switches. Hold viewport, cache and assets fixed. Reject placeholders, stale captions and changed crops.
- **Agent workflow.** Pair jobs by input and run ID through verified completion. Count retries, failures and resources. A queued acknowledgement cannot stand in for a completed job.

## Challenge the measurement first

Use a small contrast, unchanged A/A repeats, a known improvement and a fast wrong candidate. A blank page, missing case, stale reply or weaker detector must never win. Include one untouched input distribution. Freeze the evaluator and comparison population before editing. If the starting suite fails, controls misclassify or the complaint cannot be reproduced, stop and name the repair. Do not tune synthetic timestamps.

## Run the experiment

Default ceiling is three mechanisms or 30 minutes. Test the cheapest plausible bottleneck first. Change one mechanism per isolated candidate. Evaluate against the incumbent and log losses. Pivot after a miss. Stop on target, exhausted ideas, budget or missing evidence. Keep time for a final original-versus-best replay.

1. Compare exact results and count attempted, matched, missing, retried and failed units by ID. Run the relevant tests and check memory or other declared limits. Any changed contract, lost data, skipped work or critical regression disqualifies the candidate regardless of speed. Never pool across hosts, builds or evidence tiers.
2. For deterministic work repeat and require the same count with the same output. For timing warm equally, interleave balanced AB/BA pairs, measure without profiler overhead and report paired median delta, range and exceptions. Choose the meaningful margin before runs. Require a gain beyond both that margin and unchanged-build jitter. Noisy, incomplete or unpaired results are inconclusive. Never convert work saved into time saved.
3. Compare the survivor to the original on fresh reserved inputs. Report any failure and withhold the affected claim. Retire exposed cases. Recheck drift on the actual integrated SHA separately.

## Leave a decision Luke can inspect

Per candidate — hypothesis and mechanism | SHA or digest | before → after n/N and units | matched IDs and limits | retain / reject / inconclusive | raw logs or clip | next action and owner.

Example — fewer mailbox queries with a changed cursor is a rejection. Equal outputs and fewer queries over all matched cases can support a query-count claim. A single lower elapsed time remains inconclusive. For a visual path attach uninterrupted synthetic replay plus matched stills and inspect the first incorrect frame.

## Scope

Use the original thread and authorized private workspace. Prefer the designated development host when practical. Check the actual checkout and Linear scope, GitHub revision and existing runs where applicable. This skill grants no access. Respect owner gates and narrower limits. Never install dependencies, use real customer data, change permissions, open live accounts, publish, merge or change approval state for an experiment. Do not launch other agents without authorization. Require independent review for risky changes or flag it blocked. Keep all attempts isolated. Abandon only your own scratch candidate. No hard resets, automatic commits or overwriting other work.

Use verify-evidence for the final receipt when available. Link the private decision log, raw results and reproduction steps back to the same deliverable. Distinguish portable, browser, Simulator and device claims. Synthetic timestamps cannot establish user latency.
