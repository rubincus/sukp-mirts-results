#!/usr/bin/env python3
"""Independently check SUKP witnesses using original incidence matrices.

Python standard library only. No search, GPU code, or solver imports.
Selection indices are zero-based. Shared elements are charged exactly once.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
import time

ROOT = Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_bytes(path):
    return gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_bytes()


def read_instance(raw, selected_rows):
    """Parse all input tokens; retain only the rows required by the witnesses."""
    raw = raw.removeprefix(b'\xef\xbb\xbf')
    h = re.match(rb'\s*m\s*=\s*(\d+)\s+n\s*=\s*(\d+)\s+knapsack\s+size\s*=\s*(\d+)\s*', raw, re.I)
    if not h:
        raise ValueError('Invalid m/n/capacity header')
    m, n, capacity = map(int, h.groups())
    if min(m, n) <= 0:
        raise ValueError('Nonpositive dimensions')
    body = raw[h.end():]
    markers = list(re.finditer(rb'The\s+(profit|weight)\s+of\s+(\d+)\s+(items|elements)\s*:?|Relation\s+(?:matrix|matix)\s*:?', body, re.I))
    if len(markers) != 3 or body[:markers[0].start()].strip():
        raise ValueError('Expected exactly three ordered sections')
    p, w, a = markers
    if (p.group(1).lower(), p.group(3).lower(), int(p.group(2))) != (b'profit', b'items', m):
        raise ValueError('Profit dimensions disagree with the header')
    if w.group(1) is None or (w.group(1).lower(), w.group(3).lower(), int(w.group(2))) != (b'weight', b'elements', n) or a.group(1) is not None:
        raise ValueError('Weight dimensions or section order invalid')
    arrays = []
    for text, length in ((body[p.end():w.start()], m), (body[w.end():a.start()], n)):
        tokens = text.split()
        if len(tokens) != length or any(not re.fullmatch(rb'[+-]?\d+', t) for t in tokens):
            raise ValueError('Invalid integer vector')
        arrays.append([int(t) for t in tokens])
    profits, weights = arrays
    if any(p < 0 for p in profits) or any(w <= 0 for w in weights):
        raise ValueError('Invalid profit or element weight')
    matrix = body[a.end():]
    if re.search(rb'[^01\s]|(?<=[01])[01]', matrix):
        raise ValueError('Incidence entries must be separate binary tokens')
    binary = matrix.translate(None, b' \t\n\r\v\f')
    if len(binary) != m * n:
        raise ValueError('Incidence matrix size mismatch')
    if any(type(i) is not int or not 0 <= i < m for i in selected_rows):
        raise ValueError('Selected item index outside the instance')
    rows = {i: frozenset(j for j, v in enumerate(binary[i*n:(i+1)*n]) if v == 49) for i in selected_rows}
    return dict(items=m, elements=n, capacity=capacity, profits=profits, weights=weights, rows=rows)


def selection(cert, m):
    selected = cert.get('selected_items_0based')
    if not isinstance(selected, list) or any(type(i) is not int or not 0 <= i < m for i in selected):
        raise ValueError('Expected zero-based integer item indices')
    if len(set(selected)) != len(selected):
        raise ValueError('Duplicate selected item')
    return selected


def verify(cert, instance, input_hash, uid):
    if cert.get('instance_uid') != uid or cert.get('instance_sha256') != input_hash:
        raise ValueError('Certificate does not identify this exact input')
    selected = selection(cert, instance['items'])
    for field in ('items', 'elements', 'capacity'):
        if type(cert.get(field)) is not int or cert[field] != instance[field]:
            raise ValueError('Certificate '+field+' mismatch')
    covered = set()
    for i in selected:
        covered.update(instance['rows'][i])
    actual_profit = sum(instance['profits'][i] for i in selected)
    actual_weight = sum(instance['weights'][j] for j in covered)
    if actual_weight > instance['capacity'] or cert.get('feasible') is not True:
        raise ValueError('Infeasible solution')
    for field, actual in (('profit', actual_profit), ('weight', actual_weight)):
        if type(cert.get(field)) is not int or cert[field] != actual:
            raise ValueError('Recomputed '+field+' differs from the claim')
    chosen = set(selected)
    x = bytes(int(i in chosen) for i in range(instance['items']))
    if cert.get('selection_sha256') != digest(x):
        raise ValueError('Selection digest mismatch')
    if 'x' in cert and (not isinstance(cert['x'], list) or any(type(v) is not int or v not in (0, 1) for v in cert['x']) or bytes(cert['x']) != x):
        raise ValueError('Binary selection disagrees with the item indices')
    return dict(profit=actual_profit, weight=actual_weight, covered_elements=len(covered))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all', action='store_true', help='Check all 1608 run certificates as well as the 132 best witnesses')
    parser.add_argument('--solution', type=Path, help='Check one JSON certificate (instead of the archive)')
    parser.add_argument('--instance', type=Path, help='Use this exact original input for --solution; .gz is supported')
    parser.add_argument('--report', type=Path, help='Write a JSON verification report')
    args = parser.parse_args(argv)
    if args.instance and not args.solution:
        parser.error('--instance requires --solution')
    if args.all and args.solution:
        parser.error('--all and --solution are mutually exclusive')
    start = time.perf_counter()
    manifest = json.loads((ROOT/'instances/manifest.json').read_text(encoding='utf-8'))['instances']
    byuid = {c['instance_uid']: c for c in manifest}
    if len(byuid) != len(manifest):
        raise ValueError('Duplicate instance identities in the manifest')
    records = []
    paths = [args.solution] if args.solution else sorted((ROOT/'solutions/best').rglob('*.json'))
    for path in paths:
        records.append((str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else path.name, json.loads(path.read_text(encoding='utf-8'))))
    if args.all:
        for path in sorted((ROOT/'solutions/all_runs').glob('*.jsonl')):
            for index, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
                if line.strip(): records.append((f'{path.relative_to(ROOT)}:{index}', json.loads(line)))
    grouped = defaultdict(list)
    for label, cert in records:
        grouped[cert.get('instance_uid')].append((label, cert))
    failures, valid, instances = [], 0, []
    for uid, group in sorted(grouped.items()):
        try:
            meta = byuid[uid]
            path = args.instance or ROOT/meta['path']
            raw = read_bytes(path)
            if digest(raw) != meta['sha256']:
                raise ValueError('Original instance SHA-256 mismatch')
            needed = set()
            for _, cert in group: needed.update(selection(cert, meta['items']))
            parsed = read_instance(raw, needed)
            if any(parsed[k] != meta[k] for k in ('items','elements','capacity')):
                raise ValueError('Manifest dimensions/capacity mismatch')
            for label, cert in group:
                try:
                    verify(cert, parsed, meta['sha256'], uid)
                    valid += 1
                except (ValueError, KeyError, TypeError) as e:
                    failures.append(dict(certificate=label, error=str(e)))
            instances.append(uid)
            if len(instances) % 20 == 0:
                print(f'Checked {len(instances)} instances; {valid} valid certificates', flush=True)
        except (ValueError, KeyError, TypeError, OSError) as e:
            failures.append(dict(instance_uid=uid, error=str(e), certificates_affected=len(group)))
    if not records:
        failures.append(dict(error='No certificates found'))
    if not args.solution and (len(paths) != 132 or (args.all and len(records) != 1740)):
        failures.append(dict(error='Published archive certificate count mismatch'))
    report = dict(schema_version=1, independent_cpu_verifier=True, gpu_used=False, instances=len(instances), certificates_checked=len(records), valid=valid, failures=failures, passed=not failures and valid==len(records), elapsed_seconds=time.perf_counter()-start, verifier_sha256=digest(Path(__file__).read_bytes()), scope='Final selections only. This checks feasibility and objective, not global optimality, discovery times, or replaced intermediate selections.')
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
