"""Check one paired binary metric offline. Never executes commands in a manifest."""
import datetime
import hashlib
import json
import pathlib
import re
import sys

SIDES = ('base', 'candidate')


def require(valid, why):
    if not valid:
        raise ValueError(why)


def strings(obj, *keys):
    for key in keys:
        require(isinstance(obj[key], str) and obj[key].strip(), 'missing '+key)


def check(path):
    root = path.resolve().parent
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    plan = data['plan']
    strings(plan, 'tier', 'metric', 'environment', 'date', 'fixture')
    strings(plan, 'threshold')
    require(datetime.date.fromisoformat(plan['date']).isoformat() == plan['date'], 'expected UTC YYYY-MM-DD')
    require(plan['tier'] in ('portable', 'browser', 'simulator', 'device'), 'invalid tier')
    require(re.fullmatch('[a-f0-9]{64}', plan['fixture']), 'fixture hash')
    cases = plan['cases']
    require(isinstance(cases, list) and cases and all(isinstance(x, str) and x.strip()
            for x in cases) and len(set(cases)) == len(cases), 'invalid case set')
    require(plan['base']['sha'] != plan['candidate']['sha'], 'identical revisions')
    issues = []
    seen = {side: {} for side in SIDES}
    for side in SIDES:
        target = plan[side]
        strings(target, 'sha', 'build')
        require(re.fullmatch('[0-9a-f]{40}', target['sha']), 'full SHA required')
    require(data['claim'] in ('counts', 'speed'), 'unsupported claim')
    if data['claim'] == 'speed':
        issues.append('speed requires separate paired timing analysis')
    require(isinstance(data['runs'], list), 'runs must be a list')
    for i, run in enumerate(data['runs']):
        side = run['side']
        require(side in SIDES, 'unknown side')
        case = run['case']
        require(case in cases, 'unplanned case')
        tag = f'{side}/{case} row {i+1}'
        strings(run, 'command', 'observed', 'expected', 'attempt')
        for field in ('sha', 'build', 'tier', 'fixture', 'environment'):
            expected = plan[side][field] if field in ('sha','build') else plan[field]
            if run[field] != expected:
                issues.append(f'{tag} wrong {field}')
        if type(run['exit']) is not int or run['exit'] != 0:
            issues.append(tag+' measurement command failed')
        if run['known_good'] is not True or run['known_bad'] is not False:
            issues.append(tag+' invalid detector')
        require(type(run['pass']) is bool, 'pass must be boolean')
        files = run['files']
        require(isinstance(files, dict) and files, 'missing files')
        for name, digest in files.items():
            item = pathlib.Path(name)
            require(not item.is_absolute() and '..' not in item.parts, 'unsafe path')
            resolved = (root/item).resolve()
            require(resolved.is_relative_to(root), 'path outside run')
            if not resolved.is_file() or not resolved.stat().st_size:
                issues.append(tag+' missing or empty '+name)
            else:
                with resolved.open('rb') as stream:
                    sha = hashlib.sha256()
                    for chunk in iter(lambda: stream.read(65536), b''):
                        sha.update(chunk)
                if sha.hexdigest() != digest:
                    issues.append(tag+' file changed '+name)
        prior = seen[side].setdefault(case, [])
        if prior:
            issues.append(tag+' duplicate or retry, reconcile separately')
        prior.append(run)
    pairs = []
    for case in cases:
        rows = [seen[s].get(case, []) for s in SIDES]
        for side, group in zip(SIDES, rows):
            if not group:
                issues.append(f'{side}/{case} missing')
        if not all(rows):
            continue
        if len({r['expected'] for group in rows for r in group}) != 1:
            issues.append(case+' changed expectation')
            continue
        if any(len({x['pass'] for x in group}) > 1 for group in rows):
            issues.append(case+' conflicting outcomes')
            continue
        pairs.append([g[0]['pass'] for g in rows])
    return dict(structure='hold' if issues else 'consistent', planned=len(cases),
                raw_pairs=len(pairs), raw_pass={s:sum(p[i] for p in pairs)
                for i,s in enumerate(SIDES)}, issues=issues)


def unique(items):
    obj = dict(items)
    require(len(obj) == len(items), 'duplicate JSON key')
    return obj


if __name__ == '__main__':
    try:
        require(len(sys.argv) == 2, 'usage: python3 check.py manifest.json')
        result = check(pathlib.Path(sys.argv[1]))
    except (ValueError, TypeError, KeyError, OSError, RuntimeError, AttributeError) as exc:
        result = dict(structure='hold', issues=[str(exc)])
    print(json.dumps(result, indent=2))
    sys.exit(1 if result['issues'] else 0)
