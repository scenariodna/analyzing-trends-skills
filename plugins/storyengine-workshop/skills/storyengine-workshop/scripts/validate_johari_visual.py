#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path
from PIL import Image, ImageStat

W,H = 1024,1536
REGIONS = {
    'top_left': (18,18,390,535),
    'hero': (405,18,1007,485),
    'johari': (18,548,445,1068),
    'contrarian': (445,548,1007,1068),
    'evidence': (18,1072,430,1434),
    'tension_moves': (430,1072,1007,1434),
    'takeaway': (18,1437,1007,1505),
}


def stats(im, box):
    crop = im.crop(box).convert('RGB')
    gray = crop.convert('L')
    st = ImageStat.Stat(gray)
    pix = gray.load(); w,h = gray.size
    dark=0; mid=0; total=0
    for y in range(0,h,3):
        for x in range(0,w,3):
            v=pix[x,y]; total += 1
            if v < 165: dark += 1
            if 165 <= v < 235: mid += 1
    return {
        'mean': st.mean[0],
        'std': st.stddev[0],
        'dark': dark/max(1,total),
        'mid': mid/max(1,total),
    }


def accent_fraction(im, box, target, tol=42):
    crop=im.crop(box).convert('RGB'); pix=crop.load(); w,h=crop.size
    count=0; total=0
    tr,tg,tb=target
    for y in range(0,h,3):
        for x in range(0,w,3):
            r,g,b=pix[x,y]; total += 1
            if abs(r-tr)<=tol and abs(g-tg)<=tol and abs(b-tb)<=tol:
                count += 1
    return count/max(1,total)


def validate_image(image_path, reference_path=None):
    image_path=Path(image_path)
    if reference_path is None:
        reference_path=Path(__file__).resolve().parent.parent/'assets'/'one-sheet'/'johari-contrarian-gold-standard.png'
    ref=Image.open(reference_path).convert('RGB')
    im=Image.open(image_path).convert('RGB')
    errors=[]
    if im.size != (W,H):
        errors.append(f'canvas must be {W}x{H}; got {im.size[0]}x{im.size[1]}')
        return errors
    if ref.size != (W,H):
        errors.append('canonical Johari reference is not 1024x1536')
        return errors

    rs={k:stats(ref,b) for k,b in REGIONS.items()}
    os={k:stats(im,b) for k,b in REGIONS.items()}

    # Hero must remain authored and visually substantial.
    if os['hero']['std'] < 30 or os['hero']['dark'] < 0.08:
        errors.append('hero is too blank or visually weak for dense Johari template')

    # Dense analytical regions must retain comparable ink density to the approved reference.
    for key in ('top_left','johari','contrarian','evidence','tension_moves','takeaway'):
        r=rs[key]['dark']; o=os[key]['dark']
        low=max(0.018, r*0.42); high=min(0.62, r*2.35 + 0.02)
        if not (low <= o <= high):
            errors.append(f'{key} ink density drift: {o:.3f} outside {low:.3f}-{high:.3f}')
        if key in ('johari','contrarian','evidence','tension_moves') and os[key]['std'] < 18:
            errors.append(f'{key} is too visually sparse or structurally empty')

    # Orange and olive hierarchy must remain present in the analytical body.
    body=(18,548,1007,1505)
    orange=accent_fraction(im,body,(200,90,50))
    olive=accent_fraction(im,body,(116,120,77))
    if orange < 0.0025:
        errors.append('burnt-orange analytical accent is missing or too weak')
    if olive < 0.0025:
        errors.append('olive analytical accent is missing or too weak')

    # Split bands should remain dense enough to be recognizably the canonical architecture.
    if os['contrarian']['dark'] < 0.055:
        errors.append('five-row contrarian table is not visually present at required density')
    if os['johari']['dark'] < 0.045:
        errors.append('full Johari window is not visually present at required density')
    if os['evidence']['dark'] < 0.04:
        errors.append('evidence/signals summary is missing or too sparse')
    if os['tension_moves']['dark'] < 0.04:
        errors.append('key tension / next moves area is missing or too sparse')
    return errors


def main():
    ap=argparse.ArgumentParser(description='Validate dense Johari/Contrarian visual regression against canonical reference.')
    ap.add_argument('image')
    ap.add_argument('--reference')
    args=ap.parse_args()
    errors=validate_image(args.image,args.reference)
    if errors:
        print('JOHARI VISUAL REGRESSION: FAIL')
        for e in errors: print('- '+e)
        raise SystemExit(1)
    print('JOHARI VISUAL REGRESSION: PASS')


if __name__=='__main__':
    main()
