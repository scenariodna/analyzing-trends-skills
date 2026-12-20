#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

ALLOWED_KEYS = {'student_name', 'date', 'footer'}
SPARSE_BOX = (36, 390, 375, 525)
JOHARI_BOX = (20, 300, 380, 425)
UNION_BOX = (20, 300, 380, 525)


def verify_json(old_path, new_path):
    old = json.loads(Path(old_path).read_text())
    new = json.loads(Path(new_path).read_text())
    keys = set(old) | set(new)
    illegal = [k for k in sorted(keys) if k not in ALLOWED_KEYS and old.get(k) != new.get(k)]
    if illegal:
        raise ValueError('non-metadata JSON fields changed: ' + ', '.join(illegal))
    if old.get('mode') != new.get('mode'):
        raise ValueError('mode changed during metadata-only edit')
    return old.get('mode')


def verify_image(old_path, new_path, mode=None):
    old = Image.open(old_path).convert('RGB')
    new = Image.open(new_path).convert('RGB')
    if old.size != new.size:
        raise ValueError(f'image dimensions changed: {old.size} -> {new.size}')
    if old.size != (1024, 1536):
        raise ValueError('metadata-only verification expects locked 1024x1536 output')
    box = JOHARI_BOX if mode == 'johari_contrarian' else (SPARSE_BOX if mode else UNION_BOX)
    diff = ImageChops.difference(old, new)
    mask = Image.new('L', old.size, 255)
    md = ImageDraw.Draw(mask)
    md.rectangle(box, fill=0)
    outside = ImageChops.multiply(diff.convert('L'), mask)
    bbox = outside.getbbox()
    if bbox is not None:
        raise ValueError('pixels changed outside the approved metadata region: ' + str(bbox))


def main():
    ap = argparse.ArgumentParser(description='Verify that a Student One-Sheet metadata edit did not drift.')
    ap.add_argument('--old-json')
    ap.add_argument('--new-json')
    ap.add_argument('--old-image')
    ap.add_argument('--new-image')
    args = ap.parse_args()
    if not ((args.old_json and args.new_json) or (args.old_image and args.new_image)):
        raise SystemExit('provide an old/new JSON pair and/or an old/new image pair')
    try:
        mode = None
        if args.old_json or args.new_json:
            if not (args.old_json and args.new_json):
                raise ValueError('both --old-json and --new-json are required together')
            mode = verify_json(args.old_json, args.new_json)
        if args.old_image or args.new_image:
            if not (args.old_image and args.new_image):
                raise ValueError('both --old-image and --new-image are required together')
            verify_image(args.old_image, args.new_image, mode=mode)
    except ValueError as e:
        print('METADATA-ONLY EDIT: FAIL')
        print('- ' + str(e))
        raise SystemExit(1)
    print('METADATA-ONLY EDIT: PASS')


if __name__ == '__main__':
    main()
