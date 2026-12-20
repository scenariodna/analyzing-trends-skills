#!/usr/bin/env python3
import argparse
from PIL import Image, ImageStat

W, H = 1024, 1536
REGIONS = {
    'title': (40, 105, 365, 425),
    'hero': (402, 48, 1024, 540),
    'analysis': (382, 632, 978, 950),
    'lower': (40, 990, 980, 1325),
    'closing': (40, 1345, 980, 1475),
}


def luminance_stats(im, box):
    crop = im.crop(box).convert('L')
    stat = ImageStat.Stat(crop)
    mean = stat.mean[0]
    std = stat.stddev[0]
    pix = crop.load(); w,h=crop.size
    dark=0; light=0
    for y in range(0,h,4):
        for x in range(0,w,4):
            v=pix[x,y]
            dark += v < 100
            light += v > 235
    n=max(1, ((w+3)//4)*((h+3)//4))
    return mean,std,dark/n,light/n


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('image')
    args=ap.parse_args()
    im=Image.open(args.image).convert('RGB')
    errors=[]
    if im.size != (W,H):
        errors.append(f'canvas must be {W}x{H}; got {im.size[0]}x{im.size[1]}')
    if im.size == (W,H):
        stats={k:luminance_stats(im,b) for k,b in REGIONS.items()}
        # Hero must have photographic/illustrative variation and not be a mostly blank panel.
        if stats['hero'][1] < 28 or stats['hero'][3] > 0.78:
            errors.append('hero region is not visually substantial')
        # Title region needs enough dark ink to remain dominant.
        if stats['title'][2] < 0.025:
            errors.append('title region lacks required headline prominence')
        # Analytical and lower bands must both contain visible structured content.
        if stats['analysis'][1] < 12:
            errors.append('central analytical visual is too weak or absent')
        if stats['lower'][1] < 12:
            errors.append('lower evidence/uncertainty band is too weak or absent')
        if stats['closing'][1] < 7:
            errors.append('closing signal band is too weak or absent')
    if errors:
        print('VISUAL LOCK: FAIL')
        for e in errors:
            print('- '+e)
        raise SystemExit(1)
    print('VISUAL LOCK: PASS')

if __name__=='__main__':
    main()
