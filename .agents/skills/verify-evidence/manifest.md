# Paired binary metric · offline contract

Run with Python 3.9+ from this skill directory using `python3 scripts/check.py path/to/private-run/run.json`. Only use private, reviewed local manifests with ordinary files. No network, uploads or command execution. Use one manifest per metric, environment and tier. The checker reads files relative to the manifest. Never include secrets in commands, paths or logs.

Freeze the plan in a separate dated record before running. The embedded plan must match that record. Put each distinct task/repeat in cases, e.g. tap-01 and tap-02. Keep unsuccessful attempts in the raw record. A repeated case triggers a hold even when identical. Report retries separately, preserve the original and document any reconciliation without cherry-picking.

Top-level JSON has three fields.

- `claim` is `counts`. A speed claim is flagged for separate analysis.
- `plan` contains date (UTC YYYY-MM-DD), tier (portable, browser, simulator or device), metric and threshold as separate text fields, environment identifier, fixture SHA-256, cases (unique strings), base and candidate (each with sha, the full lowercase 40-character commit, and build, a string).
- `runs` is an array. Each row includes side (base or candidate), case, attempt ID as text, sha, build, tier, environment, fixture, command, exit (integer measurement-process status), expected, observed, pass (boolean metric outcome), known_good and known_bad (actual boolean detector readings on known passing and failing inputs), files (map of relative path to lowercase SHA-256). Record controls from the same detector and settings. Never supply defaults when unknown. Exit zero means measurement completed, even when the tested behavior failed.

Example row shape, placeholders must be replaced with evidence before use.

```json
{"side":"candidate","case":"tap-01","attempt":"1","sha":"<commit>","build":"<build>","tier":"browser","environment":"<runtime>","fixture":"<hash>","command":"<measurement>","exit":0,"expected":"center visible","observed":"obscured","pass":false,"known_good":true,"known_bad":false,"files":{"tap.log":"<hash>"}}
```

Exit 1 means hold. Raw counts may include invalid measurements and never override issues. Equal duplicate outcomes count once in the diagnostic totals, conflicting pairs are excluded. Exit 0 means only structural consistency, even with a failed candidate. Independently check the plan, original control output, case labels, metric arithmetic, required artifact types, clip contents, recipient access and review freshness. The checker cannot authenticate inputs, infer missing controls, measure timing or establish device truth. For non-Git work use the manual index and identify immutable inputs.
