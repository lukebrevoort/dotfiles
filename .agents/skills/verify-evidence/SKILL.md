---
name: verify-evidence
description: Plan or run acceptance verification, paired regressions, performance comparisons and private evidence handoffs with counts, clips and limitations. Use for readiness claims and proof of product behavior. Skip pure design ideation, routine build-only requests, generic summaries and mathematical proof tasks.
---

# Make every claim traceable

Find the existing owner and thread in Responsibilities and Development Workbench. Keep one thread per deliverable. Linear owns scope, GitHub owns code and checks. Refresh current head, tasks, review and checks. Date historical records separately. Report missing access. Check the designated development host first, verify actual hostname, tools and target. Use saved cloud for portable work where available and authorized Apple hosts for native checks. Never assume cross-host paths work.

## Freeze the plan before running

- Turn each acceptance criterion into a row below. Rank by harm and likelihood. Treat data loss, cross-account access and irreversible actions as blockers. Prioritize those over polish. Define the smallest synthetic fixture, preconditions, expected invariant, negative control, stop condition and recovery. Never risk real notes or accounts.
- Pin full base and candidate SHAs, tree or patch hash for local edits, build ID, dependency versions, fixture hash/seed, commands, device/runtime, settings and UTC date. For supplied results label provenance and missing fields. Never backdate a plan.
- Define numerator, eligible denominator, units, threshold, repeats and exclusions up front. Give planned, executed, passed, failed, blocked and skipped separately. Keep failed retries and missing pairs visible. Zero executed means unknown. For timing, hold work and environment constant, alternate paired runs after equal warmup, report sample size, median paired delta, spread and noise. Counts alone or a lone timing cannot prove speed.

## Execute and challenge

1. Reproduce bugs on base first. Replay identical cases on candidate. Retain failing output and rerun on the final head after integration drift. If base is missing or did not fail, bound the claim. Check relevant lint, types, tests, builds and CI independently. Avoid duplicate runs.
2. Exercise refusal, interrupt/relaunch, repeat, stale reply, cancellation, rollback and account/page isolation as applicable. Check persisted state and untouched neighbors. For UI include keyboard focus/escape, screen reader, enlarged text, contrast, light/dark and compact/wide where relevant. Mark omissions.
3. Capture matched before/after screenshots and short uninterrupted clips for changed flows. Start before the action and end on the observable result or reopened state. Use an existing authorized recorder scoped to synthetic content, hide notifications and inspect the whole playback and stills. Keep sanitized raw logs, commands, timestamps and failures. If capture is blocked, describe the gap. Label reconstructions. Never substitute them for recordings.
4. Separate portable tests, responsive browser, native Simulator and physical device rows. A green build, idle thread, scripted bridge or Simulator cannot establish physical behavior. A finite test is empirical. Formal proof requires a stated proposition, assumptions, model and checkable derivation or proof artifact. Bound any exhaustive search to its model.
5. For risky work require fresh independent correctness and security review where possible. Give a separate reviewer the exact revision, acceptance criteria and isolated fixture to challenge independently. Link findings and reruns. Mark unavailable review blocked. Hold affected claims. Review, merge, upload, processing and tester availability are separate gates.

## Private index template

Keep one durable private index in the existing project evidence destination or a dated private folder. Link it from the original handoff. Prefer a short page/dashboard for Luke, with raw files behind it. Open each link from the intended context and flag host-only paths. Update shared surfaces only when authorized. Never move work to approval as part of capture.

> Verdict and scope · UTC date · issue / PR / checks · owner  
> Host / OS / tools / target / build · base → candidate · fixture / settings / steps  
> Criterion & risk | tier | expected / threshold | observed base → candidate (n/N) | status | clip + timestamp / still / log  
> Counts and exclusions · independent review · limitations · next owner and smallest action · rollback

## Apply the local conventions

- **Native apps** — distinguish portable fixtures, desktop previews and physical acceptance. Never relabel synthetic ink or input as a device run. Follow the repository’s verified merge policy and authorized test environment.
- **UI comparison** — numbered sample counts should describe only tested states. Keyboard focus, hit targets and timing are separate measurements.

## Check the measurement before trusting the totals

Use [the offline checker and schema](manifest.md) for paired runs with structured results. Start from the plan before execution. Keep retries as separate attempts. Save each case as it runs so an interruption cannot erase prior failures. Check one known-good and one intentionally wrong sentinel against the same detector on both revisions. A failed sentinel invalidates the metric. Always show the matched IDs and raw n/N for both sides even under a hold. For diagnostic arithmetic collapse repeated identical outcomes per ID once, flag duplicates and exclude missing or conflicting pairs. Keep the full planned denominator visible. Report raw paired observations separately, repair the instrument and rerun both sides. Missing cases, duplicate IDs, changed builds, stale reviews and unreadable evidence block the affected verdict. Match by identity, never row position.

Use an annotated still for a static defect and one uncut clip per interactive reproduction with timestamped steps. Keep clean originals and matched before/after views. Record the first divergence. Verify playback through the last required checkpoint, especially after relaunch. Preserve intermittent failures and report observed frequency. Distinguish a file present on one host from a link Luke can open. Flag stale evidence before handoff. A successful structural check cannot judge the contents of a clip or authorize approval.
