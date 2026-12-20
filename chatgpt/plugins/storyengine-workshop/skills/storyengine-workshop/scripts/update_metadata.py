#!/usr/bin/env python3
import argparse
import copy
import json
from pathlib import Path

ALLOWED = {'student_name', 'date', 'footer'}
PLACEHOLDERS = {'STUDENT NAME', 'YOUR NAME', 'NAME HERE', 'TBD', 'PLACEHOLDER'}


def main():
    ap = argparse.ArgumentParser(description='Patch only Student One-Sheet metadata fields.')
    ap.add_argument('source_json')
    ap.add_argument('--student-name')
    ap.add_argument('--date')
    ap.add_argument('--footer')
    ap.add_argument('--out', required=True)
    args = ap.parse_args()

    updates = {}
    if args.student_name is not None:
        name = args.student_name.strip()
        if not name:
            raise SystemExit('student name cannot be empty; use an em dash only when the user explicitly requests a blank name')
        if name.upper() in PLACEHOLDERS:
            raise SystemExit('student name cannot be a placeholder in a finished render')
        updates['student_name'] = name
    if args.date is not None:
        updates['date'] = args.date.strip()
    if args.footer is not None:
        updates['footer'] = args.footer.strip()
    if not updates:
        raise SystemExit('no metadata update requested')

    source = Path(args.source_json)
    data = json.loads(source.read_text())
    before = copy.deepcopy(data)
    data.update(updates)

    changed = {k for k in set(before) | set(data) if before.get(k) != data.get(k)}
    illegal = changed - ALLOWED
    if illegal:
        raise SystemExit('refusing non-metadata changes: ' + ', '.join(sorted(illegal)))

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print('METADATA PATCH: PASS')
    print('changed: ' + ', '.join(sorted(changed)))


if __name__ == '__main__':
    main()
