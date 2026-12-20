#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from one_sheet_validation import validate_data


def main():
    ap = argparse.ArgumentParser(description='Validate Student One-Sheet content completeness and copy limits.')
    ap.add_argument('content_json')
    args = ap.parse_args()
    data = json.loads(Path(args.content_json).read_text())
    errors = validate_data(data)
    if errors:
        print('CONTENT LOCK: FAIL')
        for error in errors:
            print('- ' + error)
        raise SystemExit(1)
    print('CONTENT LOCK: PASS')


if __name__ == '__main__':
    main()
