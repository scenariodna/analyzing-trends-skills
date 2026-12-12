#!/usr/bin/env python3
import argparse
import json
import math
import os
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from one_sheet_validation import assert_valid

W, H = 1024, 1536
M = 46
BG = '#FCFBF7'
INK = '#111111'
MUTED = '#66635F'
RULE = '#CFC8BD'
ORANGE = '#C85A32'
ORANGE_SOFT = '#F5E8E0'
OLIVE = '#74784D'
OLIVE_SOFT = '#EEEDE0'
TEAL = '#2E858B'
TEAL_SOFT = '#DFEEEE'
PANEL = '#FBF8F1'
FONT_REG = (
    'DejaVuSans.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    '/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf',
    '/System/Library/Fonts/Supplemental/Arial.ttf',
    'C:/Windows/Fonts/arial.ttf',
)
FONT_BOLD = (
    'DejaVuSans-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf',
    '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
    'C:/Windows/Fonts/arialbd.ttf',
)
FONT_COND = (
    'DejaVuSansCondensed-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',
    '/usr/share/fonts/truetype/liberation2/LiberationSansNarrow-Bold.ttf',
    'DejaVuSans-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
)

MODE_LABELS = {
    'trend_signal': 'TREND SIGNAL ANALYSIS',
    'language_regional': 'LANGUAGE + REGIONAL ANALYSIS',
    'johari_contrarian': 'JOHARI + CONTRARIAN ANALYSIS',
    'speculative_futures': 'SPECULATIVE FUTURES',
}


@lru_cache(maxsize=16)
def _resolve_font(candidates):
    # Optional local font directory; keep the same approved families and size rules.
    font_dir = os.environ.get("STORYENGINE_FONT_DIR")
    resolved = tuple(str(Path(font_dir) / Path(c).name) for c in candidates) if font_dir else ()
    for candidate in resolved + tuple(candidates):
        try:
            ImageFont.truetype(candidate, 12)
            return candidate
        except OSError:
            continue
    raise RuntimeError('No approved sans-serif font found. Install DejaVu Sans or Liberation Sans; refusing bitmap-font fallback because it causes layout drift.')


def F(candidates, size):
    return ImageFont.truetype(_resolve_font(tuple(candidates)), size)


def new_page():
    return Image.new('RGB', (W, H), BG)


def rebalance(draw, lines, font, width, min_words=2, min_ratio=0.25):
    if len(lines) < 2:
        return lines
    last = lines[-1]
    if len(last.split()) >= min_words and draw.textlength(last, font=font) >= width * min_ratio:
        return lines
    words = (lines[-2] + ' ' + lines[-1]).split()
    candidates = []
    for split in range(2, len(words)-1):
        a = ' '.join(words[:split]); b = ' '.join(words[split:])
        aw = draw.textlength(a, font=font); bw = draw.textlength(b, font=font)
        if aw <= width and bw <= width and len(b.split()) >= min_words:
            candidates.append((abs(aw-bw) + max(0, width*min_ratio-bw)*6, a, b))
    if not candidates:
        return lines
    _, a, b = min(candidates, key=lambda x: x[0])
    return lines[:-2] + [a, b]


def wrap(draw, text, font, width):
    words = str(text or '').split()
    lines, cur = [], ''
    for word in words:
        trial = word if not cur else cur + ' ' + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return rebalance(draw, lines, font, width)


def text_block(draw, x, y, text, font, width, fill=INK, spacing=5, max_lines=None, leading=None):
    lines = wrap(draw, text, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    bb = font.getbbox('Ag')
    lh = leading or (bb[3]-bb[1] + spacing)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


def fit_image(path, size):
    return ImageOps.fit(Image.open(path).convert('RGB'), size, method=Image.Resampling.LANCZOS)


def rounded_label(draw, text):
    font = F(FONT_BOLD, 13)
    x, y = M, 38
    tw = draw.textlength(text, font=font)
    w, h = int(tw + 42), 39
    draw.rounded_rectangle((x, y, x+w, y+h), radius=20, outline=INK, width=2, fill=BG)
    draw.text((x+21, y+10), text, font=font, fill=INK)


def title_font_for(draw, title, width, max_lines=4):
    for size in range(74, 45, -2):
        font = F(FONT_COND, size)
        lines = wrap(draw, title, font, width)
        if len(lines) <= max_lines and all(draw.textlength(line, font=font) <= width for line in lines):
            return font
    return F(FONT_COND, 46)


def draw_header(draw, data, hero, hero_box=(402, 48, 622, 492)):
    rounded_label(draw, MODE_LABELS[data['mode']])
    tx, ty, tw = M, 112, 320
    font = title_font_for(draw, data.get('title',''), tw)
    y = ty
    for line in wrap(draw, data.get('title',''), font, tw)[:4]:
        draw.text((tx, y), line, font=font, fill=INK)
        y += int(font.size * 0.97)
    meta_y = max(435, y + 18)
    draw.line((tx, meta_y, tx, meta_y+56), fill=ORANGE, width=2)
    draw.text((tx+18, meta_y+3), data.get('student_name','STUDENT NAME').upper(), font=F(FONT_BOLD, 14), fill=INK)
    draw.text((tx+18, meta_y+31), data.get('date',''), font=F(FONT_REG, 13), fill=MUTED)
    hx, hy, hw, hh = hero_box
    im = fit_image(hero, (hw, hh))
    return im, (hx, hy, hw, hh)


def draw_caption(draw, x, y, text, width):
    return text_block(draw, x, y, text, F(FONT_REG, 11), width, fill=MUTED, spacing=2, max_lines=2)


def footer(draw, data):
    draw.text((M, 1494), data.get('footer','ANALYZING TRENDS FALL 2026'), font=F(FONT_BOLD, 10), fill='#706D68')


def panel(draw, box, radius=16, fill=PANEL, outline=RULE):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=1)


def marker(draw, cx, cy, kind, accent, soft):
    draw.ellipse((cx-26, cy-26, cx+26, cy+26), fill=soft)
    if kind == 'check':
        draw.line((cx-11, cy, cx-3, cy+8), fill=accent, width=4)
        draw.line((cx-3, cy+8, cx+13, cy-10), fill=accent, width=4)
    elif kind == 'question':
        draw.text((cx-8, cy-18), '?', font=F(FONT_BOLD, 28), fill=accent)
    elif kind == 'arrow':
        draw.line((cx-13, cy, cx+13, cy), fill=accent, width=3)
        draw.polygon([(cx+13,cy),(cx+4,cy-7),(cx+4,cy+7)], fill=accent)
    else:
        draw.ellipse((cx-5,cy-5,cx+5,cy+5), fill=accent)


def draw_symbol(draw, cx, cy, idx, accent=OLIVE):
    if idx == 0:
        draw.ellipse((cx-14,cy-14,cx+14,cy+14), outline=accent, width=2)
        draw.line((cx+10,cy+10,cx+23,cy+23), fill=accent, width=2)
    elif idx == 1:
        draw.ellipse((cx-12,cy-15,cx+12,cy+8), outline=accent, width=2)
        draw.polygon([(cx,cy+21),(cx-7,cy+7),(cx+7,cy+7)], outline=accent)
    elif idx == 2:
        draw.ellipse((cx-7,cy-11,cx+7,cy+3), outline=accent, width=2)
        draw.arc((cx-20,cy-2,cx+20,cy+25), 180, 360, fill=accent, width=2)
    else:
        draw.ellipse((cx-20,cy-9,cx-3,cy+8), outline=accent, width=2)
        draw.ellipse((cx+3,cy-9,cx+20,cy+8), outline=accent, width=2)
        draw.line((cx-2,cy,cx+2,cy), fill=accent, width=2)


def draw_shift(draw, box, shift):
    x1,y1,x2,y2 = box
    panel(draw, box, radius=17, fill='#FBF9F4')
    title = (shift.get('title') or 'THE SHIFT').upper()
    tf = F(FONT_BOLD, 14)
    tw = draw.textlength(title, font=tf)
    draw.text(((x1+x2-tw)/2, y1+17), title, font=tf, fill=INK)

    left = shift.get('from') or 'Current condition'
    right = shift.get('to') or 'Emerging condition'
    left_note = shift.get('from_note') or ''
    right_note = shift.get('to_note') or ''
    lx, rx = x1+122, x2-122
    cy, r = y1+174, 78
    draw.text((lx-27, y1+55), 'THEN', font=F(FONT_BOLD, 12), fill=INK)
    draw.text((rx-22, y1+55), 'NOW', font=F(FONT_BOLD, 12), fill=INK)
    draw.ellipse((lx-r,cy-r,lx+r,cy+r), outline=OLIVE, width=1, fill='#FAFAF3')
    draw.ellipse((rx-r,cy-r,rx+r,cy+r), outline=ORANGE, width=1, fill='#FFF8F4')
    text_block(draw,lx-60,cy-32,left,F(FONT_BOLD,13),120,fill=OLIVE,spacing=3,max_lines=3)
    text_block(draw,rx-60,cy-32,right,F(FONT_BOLD,13),120,fill=ORANGE,spacing=3,max_lines=3)

    field_l, field_r = lx+r+22, rx-r-22
    for col in range(7):
        t=col/6
        cx=field_l+(field_r-field_l)*t
        for row in range(5):
            yy=cy+(row-2)*18+math.sin((col+2)*(row+1))*4
            rr=2 if (row+col)%2 else 3
            c=OLIVE if t<0.5 else ORANGE
            draw.ellipse((cx-rr,yy-rr,cx+rr,yy+rr),fill=c)
    mid=(field_l+field_r)/2
    draw.line((mid-20,cy,mid+20,cy), fill=INK, width=2)
    draw.polygon([(mid+20,cy),(mid+10,cy-6),(mid+10,cy+6)], fill=INK)
    if left_note:
        text_block(draw,lx-75,cy+91,left_note,F(FONT_REG,10),150,fill=MUTED,spacing=2,max_lines=2)
    if right_note:
        text_block(draw,rx-75,cy+91,right_note,F(FONT_REG,10),150,fill=MUTED,spacing=2,max_lines=2)


def finding_column(draw, x, y, width, items, known=True, labels=None):
    labels = labels or []
    defaults = ['ESTABLISHED','REPEATED SIGNAL','SYSTEM RESPONSE'] if known else ['OPEN QUESTION','UNRESOLVED','BOUNDARY CONDITION']
    accent, soft = (OLIVE, OLIVE_SOFT) if known else (ORANGE, ORANGE_SOFT)
    for i,item in enumerate(items[:3]):
        marker(draw, x+28, y+22, 'check' if known else 'question', accent, soft)
        tx=x+72
        label=(labels[i] if i < len(labels) and str(labels[i]).strip() else defaults[i]).upper()
        draw.text((tx,y),label,font=F(FONT_BOLD,12),fill=INK)
        text_block(draw,tx,y+27,item,F(FONT_REG,12),width-72,spacing=3,max_lines=3)
        y += 104
        if i<min(3,len(items))-1:
            draw.line((tx,y-10,x+width,y-10),fill=RULE,width=1)


def closing_strip(draw, y, title, text, labels=None, accent=OLIVE):
    panel(draw,(M,y,W-M,y+118),radius=16,fill='#F8F6F0')
    marker(draw,M+48,y+51,'arrow',accent,OLIVE_SOFT if accent==OLIVE else ORANGE_SOFT)
    draw.text((M+98,y+20),title.upper(),font=F(FONT_BOLD,14),fill=INK)
    text_block(draw,M+98,y+49,text,F(FONT_REG,12),360,spacing=3,max_lines=3)
    labels = [str(x).upper() for x in (labels or [])[:4]]
    if labels:
        start=520; step=110
        for i,lab in enumerate(labels):
            cx=start+i*step
            draw_symbol(draw,cx,y+46,i,accent)
            tw=draw.textlength(lab,font=F(FONT_REG,9))
            draw.text((cx-tw/2,y+84),lab,font=F(FONT_REG,9),fill=accent)
            if i < len(labels)-1:
                draw.line((cx+53,y+23,cx+53,y+93),fill=RULE,width=1)


def render_trend(data, hero):
    page=new_page(); d=ImageDraw.Draw(page)
    him,(hx,hy,hw,hh)=draw_header(d,data,hero)
    page.paste(him,(hx,hy))
    draw_caption(d,hx,hy+hh+8,data.get('image_caption',''),hw)
    d.line((M,607,W-M,607),fill=RULE,width=1)

    d.text((M,642),'SUMMARY',font=F(FONT_BOLD,20),fill=ORANGE)
    summary_end=text_block(d,M,684,data.get('summary',''),F(FONT_REG,14),320,spacing=5,max_lines=9)
    cq=str(data.get('cultural_question','') or '').strip()
    if cq:
        qy=min(875,summary_end+16)
        d.text((M,qy),'THE CULTURAL PROBLEM',font=F(FONT_BOLD,12),fill=INK)
        text_block(d,M,qy+25,cq,F(FONT_REG,12),320,spacing=4,max_lines=3)

    shift=data.get('shift') or {}
    if not shift:
        mk=data.get('more_known',['Current condition']); lk=data.get('less_known',['Emerging condition'])
        shift={'title':'THE CULTURAL TENSION','from':mk[0][:30],'to':lk[0][:30]}
    draw_shift(d,(382,632,W-M,946),shift)
    d.line((M,966,W-M,966),fill=RULE,width=1)

    y=1002
    marker(d,M+27,y+17,'check',OLIVE,OLIVE_SOFT)
    d.text((M+76,y),'MORE KNOWN',font=F(FONT_BOLD,20),fill=OLIVE)
    d.line((M+265,y+15,470,y+15),fill=OLIVE,width=1)
    rx=550
    marker(d,rx+27,y+17,'question',ORANGE,ORANGE_SOFT)
    d.text((rx+76,y),'LESS KNOWN',font=F(FONT_BOLD,20),fill=ORANGE)
    d.line((rx+268,y+15,W-M,y+15),fill=ORANGE,width=1)
    d.line((512,y+55,512,1328),fill=RULE,width=1)
    finding_column(d,M,y+70,420,data.get('more_known',[]),True,data.get('more_known_labels'))
    finding_column(d,rx,y+70,428,data.get('less_known',[]),False,data.get('less_known_labels'))

    watch=data.get('signal_to_watch') or ''
    if watch:
        closing_strip(d,1350,'SIGNAL TO WATCH',watch,data.get('watch_labels') or ['CURATION','CONTEXT','SOCIAL PROOF','ENCOUNTER'])
    footer(d,data)
    return page


def compact_inventory(draw,x,y,width,title,items,accent):
    draw.text((x,y),title.upper(),font=F(FONT_BOLD,15),fill=accent)
    vals=', '.join(str(v) for v in items)
    return text_block(draw,x,y+31,vals,F(FONT_REG,12),width,spacing=4,max_lines=5)


def render_language(data, hero):
    page=new_page(); d=ImageDraw.Draw(page)
    him,(hx,hy,hw,hh)=draw_header(d,data,hero)
    page.paste(him,(hx,hy)); draw_caption(d,hx,hy+hh+8,data.get('image_caption',''),hw)
    d.line((M,607,W-M,607),fill=RULE,width=1)

    x=M; y=642; left_w=320
    y=compact_inventory(d,x,y,left_w,'Explicit signifiers',data.get('explicit_signifiers',[]),ORANGE)+18
    y=compact_inventory(d,x,y,left_w,'Implicit signifiers',data.get('implicit_signifiers',[]),OLIVE)+18
    d.text((x,y),'CULTURAL STRENGTHS / CHALLENGES',font=F(FONT_BOLD,14),fill=INK)
    text_block(d,x,y+30,data.get('strengths_challenges',''),F(FONT_REG,12),left_w,spacing=4,max_lines=8)

    ra,rb=data.get('region_a',{}),data.get('region_b',{})
    cue=(data.get('comparison_cue') or 'SAME SIGNAL, DIFFERENT MEANING').upper()
    box=(382,632,W-M,946); panel(d,box,radius=17,fill='#FBF9F4')
    tf=F(FONT_BOLD,14); tw=d.textlength(cue,font=tf); d.text(((box[0]+box[2]-tw)/2,box[1]+17),cue,font=tf,fill=INK)
    cy=box[1]+176; lx=box[0]+125; rx=box[2]-125
    d.ellipse((lx-80,cy-80,lx+80,cy+80),outline=ORANGE,width=1,fill='#FFF8F4')
    d.ellipse((rx-80,cy-80,rx+80,cy+80),outline=TEAL,width=1,fill='#F4FAFA')
    d.text((lx-50,box[1]+62),ra.get('name','REGION A').upper(),font=F(FONT_BOLD,11),fill=ORANGE)
    d.text((rx-50,box[1]+62),rb.get('name','REGION B').upper(),font=F(FONT_BOLD,11),fill=TEAL)
    text_block(d,lx-62,cy-28,ra.get('code','CODE A'),F(FONT_BOLD,13),124,fill=ORANGE,spacing=3,max_lines=3)
    text_block(d,rx-62,cy-28,rb.get('code','CODE B'),F(FONT_BOLD,13),124,fill=TEAL,spacing=3,max_lines=3)
    mid=(lx+rx)/2; d.line((mid-20,cy,mid+20,cy),fill=INK,width=2); d.polygon([(mid+20,cy),(mid+10,cy-6),(mid+10,cy+6)],fill=INK)
    d.line((M,966,W-M,966),fill=RULE,width=1)

    y0=1005; col_gap=46; col_w=(W-2*M-col_gap)//2
    for i,reg in enumerate((ra,rb)):
        xx=M+i*(col_w+col_gap); accent=ORANGE if i==0 else TEAL
        d.text((xx,y0),reg.get('name','REGION').upper(),font=F(FONT_BOLD,18),fill=accent)
        d.text((xx,y0+34),reg.get('code','').upper(),font=F(FONT_BOLD,12),fill=INK)
        text_block(d,xx,y0+62,reg.get('analysis',''),F(FONT_REG,12),col_w,spacing=4,max_lines=10)
    d.line((512,y0+25,512,1316),fill=RULE,width=1)
    closing_strip(d,1350,'REGIONAL MEANING',data.get('regional_summary',''),[ra.get('name','A'),ra.get('code',''),rb.get('name','B'),rb.get('code','')])
    footer(d,data); return page


def strict_text_block(draw, x, y, text, font, width, fill=INK, spacing=4, max_lines=4, leading=None, label='text'):
    lines = wrap(draw, text, font, width)
    if len(lines) > max_lines:
        raise ValueError(f'{label} does not fit canonical Johari layout; edit copy rather than truncating ({len(lines)} lines > {max_lines})')
    bb = font.getbbox('Ag')
    lh = leading or (bb[3] - bb[1] + spacing)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


def fit_one_line(draw, text, candidates, max_size, min_size, width):
    for size in range(max_size, min_size - 1, -1):
        font = F(candidates, size)
        if draw.textlength(str(text), font=font) <= width:
            return font
    raise ValueError(f'one-line text does not fit canonical layout: {text}')


def fit_wrapped_font(draw, text, candidates, max_size, min_size, width, max_lines):
    for size in range(max_size, min_size - 1, -1):
        font = F(candidates, size)
        lines = wrap(draw, text, font, width)
        if len(lines) <= max_lines:
            return font, lines
    raise ValueError(f'text does not fit canonical layout: {text}')


def dense_round_label(draw, text, x=34, y=20):
    font = fit_one_line(draw, text, FONT_BOLD, 14, 11, 300)
    tw = draw.textlength(text, font=font)
    draw.rounded_rectangle((x, y, x + tw + 34, y + 34), radius=17, outline=INK, width=1, fill=BG)
    draw.text((x + 17, y + 8), text, font=font, fill=INK)


def dense_bullet_list(draw, x, y, width, items, font, max_y, fill=INK, bullet_fill=INK, label='bullets'):
    bb = font.getbbox('Ag')
    lh = max(10, bb[3] - bb[1] + 1)
    for idx, item in enumerate(items):
        lines = wrap(draw, item, font, width - 16)
        if len(lines) > 2:
            raise ValueError(f'{label}[{idx}] is too long for canonical quadrant')
        draw.ellipse((x, y + 4, x + 4, y + 8), fill=bullet_fill)
        for line in lines:
            draw.text((x + 10, y), line, font=font, fill=fill)
            y += lh
        y += 1
        if y > max_y:
            raise ValueError(f'{label} does not fit canonical quadrant; edit copy')
    return y


def dense_quadrant(draw, box, title, items, accent, icon_kind='dot'):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=7, outline=RULE, width=1, fill='#FFFDF8')
    cx, cy = x1 + 30, y1 + 31
    draw.ellipse((cx-17, cy-17, cx+17, cy+17), fill=accent)
    if icon_kind == 'question':
        draw.text((cx-6, cy-12), '?', font=F(FONT_BOLD, 20), fill='#FFFFFF')
    elif icon_kind == 'eye':
        draw.ellipse((cx-9,cy-5,cx+9,cy+5),outline='#FFFFFF',width=2)
        draw.ellipse((cx-2,cy-2,cx+2,cy+2),fill='#FFFFFF')
    elif icon_kind == 'mask':
        draw.arc((cx-10,cy-8,cx+10,cy+8),0,180,fill='#FFFFFF',width=2)
        draw.ellipse((cx-7,cy-2,cx-3,cy+2),fill='#FFFFFF')
        draw.ellipse((cx+3,cy-2,cx+7,cy+2),fill='#FFFFFF')
    else:
        draw.ellipse((cx-4,cy-4,cx+4,cy+4),fill='#FFFFFF')
    draw.text((x1+54,y1+18),title.upper(),font=F(FONT_BOLD,15),fill=accent)
    dense_bullet_list(draw,x1+14,y1+58,x2-x1-28,items,F(FONT_REG,9),y2-10,label='johari.'+title.lower())


def dense_status_arrow(draw, x, y, status):
    if status == 'support':
        accent = OLIVE; direction = -1
    elif status == 'falsifier':
        accent = '#D73824'; direction = 1
    else:
        accent = ORANGE; direction = 0
    if direction < 0:
        draw.line((x,y+10,x,y-8),fill=accent,width=3)
        draw.polygon([(x,y-11),(x-6,y-3),(x+6,y-3)],fill=accent)
    elif direction > 0:
        draw.line((x,y-9,x,y+9),fill=accent,width=3)
        draw.polygon([(x,y+12),(x-6,y+4),(x+6,y+4)],fill=accent)
    else:
        draw.line((x-10,y,x+10,y),fill=accent,width=3)
        draw.polygon([(x+12,y),(x+4,y-6),(x+4,y+6)],fill=accent)
    return accent


def dense_technique_icon(draw, cx, cy, idx):
    draw.ellipse((cx-18,cy-18,cx+18,cy+18),outline=INK,width=1)
    if idx == 0:
        for ox, oy in [(-8,-4),(8,-4),(0,8)]:
            draw.ellipse((cx+ox-3,cy+oy-3,cx+ox+3,cy+oy+3),outline=INK,width=1)
        draw.line((cx-5,cy,cx+5,cy),fill=INK,width=1)
    elif idx == 1:
        draw.arc((cx-10,cy-8,cx+10,cy+12),20,160,fill=INK,width=1)
        draw.line((cx-8,cy+6,cx+8,cy+6),fill=INK,width=1)
    elif idx == 2:
        draw.ellipse((cx-9,cy-9,cx+9,cy+9),outline=INK,width=1)
        draw.line((cx-9,cy,cx+9,cy),fill=INK,width=1); draw.line((cx,cy-9,cx,cy+9),fill=INK,width=1)
    elif idx == 3:
        draw.line((cx-10,cy+10,cx+10,cy-10),fill=INK,width=2)
        draw.ellipse((cx-13,cy+8,cx-6,cy+15),outline=INK,width=1)
        draw.ellipse((cx+6,cy-15,cx+13,cy-8),outline=INK,width=1)
    else:
        draw.line((cx-8,cy+10,cx-8,cy-2),fill=INK,width=2)
        draw.line((cx-2,cy+10,cx-2,cy-8),fill=INK,width=2)
        draw.line((cx+4,cy+10,cx+4,cy-5),fill=INK,width=2)
        draw.line((cx+10,cy+10,cx+10,cy),fill=INK,width=2)


def dense_move_icon(draw, cx, cy, idx):
    accent = OLIVE
    if idx == 0:  # flask
        draw.line((cx-6,cy-17,cx-6,cy-2),fill=accent,width=2); draw.line((cx+6,cy-17,cx+6,cy-2),fill=accent,width=2)
        draw.line((cx-6,cy-17,cx+6,cy-17),fill=accent,width=2)
        draw.polygon([(cx-6,cy-2),(cx-15,cy+16),(cx+15,cy+16),(cx+6,cy-2)],outline=accent)
    elif idx == 1:  # partnership
        draw.arc((cx-20,cy-4,cx,cy+14),180,360,fill=accent,width=2); draw.arc((cx,cy-4,cx+20,cy+14),180,360,fill=accent,width=2)
        draw.line((cx-8,cy+5,cx+8,cy+5),fill=accent,width=2)
    elif idx == 2:  # globe
        draw.ellipse((cx-17,cy-17,cx+17,cy+17),outline=accent,width=2); draw.line((cx-17,cy,cx+17,cy),fill=accent,width=1); draw.line((cx,cy-17,cx,cy+17),fill=accent,width=1)
    elif idx == 3:  # wrench
        draw.line((cx-13,cy+13,cx+10,cy-10),fill=accent,width=4); draw.arc((cx+3,cy-17,cx+18,cy-2),20,250,fill=accent,width=2)
    else:  # fist / ownership marker
        draw.rectangle((cx-10,cy-4,cx+10,cy+14),outline=accent,width=2)
        for ox in (-9,-3,3,9): draw.line((cx+ox,cy-14,cx+ox,cy-3),fill=accent,width=2)


def render_johari(data, hero):
    page = new_page(); d = ImageDraw.Draw(page)
    dm = 28

    # Top-left editorial framing.
    dense_round_label(d, 'JOHARI + CONTRARIAN ANALYSIS', 34, 20)
    title_text = data.get('title','')
    title_words = len(str(title_text).split())
    title_max = 82 if title_words <= 1 else (64 if title_words <= 3 else 54)
    title_font, title_lines = fit_wrapped_font(d, title_text, FONT_COND, title_max, 42, 340, 3)
    ty = 72
    for line in title_lines:
        d.text((34,ty),line,font=title_font,fill=INK)
        ty += int(title_font.size * 0.92)

    frame = data.get('frame') or {}
    headline = frame.get('headline','')
    q = frame.get('question','')
    title_line_count = len(title_lines)
    h_max = 26 if title_line_count >= 3 else 28
    h_lines_max = 1 if title_line_count >= 3 else 2
    hf, hlines = fit_wrapped_font(d, headline, FONT_COND, h_max, 18, 340, h_lines_max)
    fy = ty + 6
    for line in hlines:
        d.text((34,fy),line,font=hf,fill=ORANGE); fy += int(hf.size*1.02)
    if q:
        q_max = 14 if title_line_count >= 3 else 21
        q_lines_max = 1 if title_line_count >= 3 else 2
        qf, qlines = fit_wrapped_font(d, q, FONT_COND, q_max, 12, 340, q_lines_max)
        fy += 2
        for line in qlines:
            d.text((34,fy),line,font=qf,fill=INK); fy += int(qf.size*1.02)
    d.text((34,fy+8),'Johari Window × Contrarian Analysis',font=F(FONT_REG,15),fill=MUTED)
    frame_bottom = fy + 36
    if frame_bottom > 340:
        raise ValueError('title/frame block is too tall for canonical Johari layout; shorten title or framing question')

    # Metadata may move slightly to accommodate legitimate longer student topics, but remains inside the canonical left block.
    meta_y = max(315, frame_bottom + 2)
    d.line((24,meta_y,24,meta_y+66),fill=ORANGE,width=3)
    d.text((38,meta_y+2),'STUDENT NAME',font=F(FONT_BOLD,12),fill=ORANGE)
    name_font = fit_one_line(d, data.get('student_name',''), FONT_REG, 15, 11, 320)
    d.text((38,meta_y+27),data.get('student_name',''),font=name_font,fill=INK)
    d.text((38,meta_y+51),data.get('date',''),font=F(FONT_REG,13),fill=MUTED)
    rule_y = meta_y + 83
    d.line((24,rule_y,358,rule_y),fill=RULE,width=1)
    strict_text_block(d,38,rule_y+20,data.get('summary',''),F(FONT_REG,12),315,fill=INK,spacing=4,max_lines=7,label='summary')

    # Dominant hero.
    hx, hy, hw, hh = 407, 18, 599, 453
    page.paste(fit_image(hero,(hw,hh)),(hx,hy))
    banner = (data.get('hero_banner') or '').strip()
    if banner:
        by = hy + hh - 58
        d.rectangle((hx,by,hx+hw,hy+hh),fill='#181817')
        bf = fit_one_line(d,banner.upper(),FONT_COND,22,14,hw-36)
        tw = d.textlength(banner.upper(),font=bf)
        d.text((hx+(hw-tw)/2,by+16),banner.upper(),font=bf,fill='#E7E2D8')
    cap = (data.get('image_caption') or '').strip()
    if cap:
        strict_text_block(d,hx,480,cap,F(FONT_REG,8),hw,fill=MUTED,spacing=2,max_lines=2,label='image_caption')

    # Main dense analytical panel.
    main = (18,548,1006,1068)
    panel(d,main,radius=7,fill='#FFFEFB',outline=RULE)
    split = 445
    d.line((split,548,split,1068),fill=RULE,width=1)

    # Johari left.
    d.text((36,562),"JOHARI WINDOW: WHAT WE KNOW (AND DON'T)",font=F(FONT_BOLD,15),fill=ORANGE)
    ctx = data.get('johari_context') or {}
    ctx_text = f"Who knows what? {ctx.get('self','Self')} (self) vs. {ctx.get('others','others')} (others)"
    strict_text_block(d,36,588,ctx_text,F(FONT_REG,10),390,fill=INK,spacing=2,max_lines=2,label='johari_context')
    d.text((127,620),'KNOWN TO OTHERS',font=F(FONT_BOLD,10),fill=OLIVE)
    d.text((285,620),'UNKNOWN TO OTHERS',font=F(FONT_BOLD,10),fill=ORANGE)
    self_short = str(ctx.get('self','SELF')).upper()
    if len(self_short) > 8: self_short = 'SELF'
    d.text((31,679),'KNOWN TO',font=F(FONT_BOLD,9),fill=INK)
    d.text((31,692),self_short,font=F(FONT_BOLD,9),fill=INK)
    d.text((29,853),'UNKNOWN',font=F(FONT_BOLD,9),fill=INK)
    d.text((29,866),'TO '+self_short,font=F(FONT_BOLD,9),fill=INK)
    gx, gy, qw, qh = 91, 638, 171, 176
    j = data.get('johari') or {}
    dense_quadrant(d,(gx,gy,gx+qw,gy+qh),'Arena',j.get('arena',[]),OLIVE,'eye')
    dense_quadrant(d,(gx+qw,gy,gx+2*qw,gy+qh),'Blindspot',j.get('blindspot',[]),ORANGE,'mask')
    dense_quadrant(d,(gx,gy+qh,gx+qw,gy+2*qh),'Facade',j.get('facade',[]),'#3E6948','mask')
    dense_quadrant(d,(gx+qw,gy+qh,gx+2*qw,gy+2*qh),'Unknown',j.get('unknown',[]),ORANGE,'question')
    move = (data.get('movement_note') or '').strip()
    if move:
        d.text((35,1010),'→',font=F(FONT_BOLD,18),fill=ORANGE)
        strict_text_block(d,54,1010,move,F(FONT_REG,9),370,fill=INK,spacing=2,max_lines=3,label='movement_note')

    # Contrarian five-row table.
    tx = 460
    d.text((tx,562),'CONTRARIAN INSIGHTS: RED-TEAMING THE NARRATIVE',font=F(FONT_BOLD,15),fill=ORANGE)
    table=(460,590,994,1055)
    d.rectangle(table,outline=RULE,width=1)
    c1,c2 = 560,780
    d.line((c1,590,c1,1055),fill=RULE,width=1); d.line((c2,590,c2,1055),fill=RULE,width=1)
    d.text((476,605),'TECHNIQUE',font=F(FONT_BOLD,10),fill=INK)
    d.text((614,601),'BEST COUNTER-CASE',font=F(FONT_BOLD,10),fill=INK)
    d.text((606,617),'Reversal of dominant narrative',font=F(FONT_REG,8),fill=MUTED)
    d.text((816,601),'KEY SIGNALS TO WATCH',font=F(FONT_BOLD,10),fill=INK)
    d.text((811,617),'SUPPORT / FALSIFIER',font=F(FONT_BOLD,8),fill=OLIVE)
    d.text((875,617),'',font=F(FONT_REG,8),fill=INK)
    header_h=48; row_h=(1055-(590+header_h))//5
    d.line((460,590+header_h,994,590+header_h),fill=RULE,width=1)
    for i,row in enumerate(data.get('contrarian_techniques',[])[:5]):
        ry=590+header_h+i*row_h
        if i: d.line((460,ry,994,ry),fill=RULE,width=1)
        name=str(row.get('technique','')).upper()
        nf,nlines=fit_wrapped_font(d,name,FONT_BOLD,10,8,84,3)
        ny=ry+10
        for line in nlines:
            tw=d.textlength(line,font=nf); d.text((510-tw/2,ny),line,font=nf,fill=INK); ny+=12
        dense_technique_icon(d,510,ry+row_h-24,i)
        strict_text_block(d,574,ry+13,row.get('counter_case',''),F(FONT_REG,9),192,fill=INK,spacing=2,max_lines=5,label=f'contrarian[{i}].counter_case')
        supports='; '.join(row.get('support_indicators') or [])
        falsifiers='; '.join(row.get('falsifiers') or [])
        dense_status_arrow(d,796,ry+28,'support')
        strict_text_block(d,810,ry+12,supports,F(FONT_REG,8),170,fill=INK,spacing=1,max_lines=3,label=f'contrarian[{i}].support')
        dense_status_arrow(d,796,ry+62,'falsifier')
        strict_text_block(d,810,ry+48,falsifiers,F(FONT_REG,8),170,fill=INK,spacing=1,max_lines=3,label=f'contrarian[{i}].falsifier')

    # Lower dense panel.
    lower=(18,1072,1006,1433)
    d.rectangle(lower,outline=RULE,width=1,fill='#FFFEFB')
    lower_split=430
    d.line((lower_split,1072,lower_split,1433),fill=RULE,width=1)

    # Evidence summary.
    d.text((36,1086),'EVIDENCE & SIGNALS SUMMARY',font=F(FONT_BOLD,16),fill=ORANGE)
    signals=data.get('evidence_signals') or []
    row_top=1120; row_h_sig=(1419-row_top)//len(signals)
    for i,sig in enumerate(signals):
        sy=row_top+i*row_h_sig
        if i: d.line((78,sy-3,408,sy-3),fill='#E3DED5',width=1)
        status=sig.get('status','mixed')
        accent = OLIVE if status=='support' else ('#D73824' if status=='falsifier' else ORANGE)
        d.ellipse((38,sy+5,75,sy+42),fill=accent)
        draw_symbol(d,56,sy+23,i%4,accent='#FFFFFF')
        lab=str(sig.get('label','')).upper()
        lf=fit_one_line(d,lab,FONT_BOLD,11,9,245)
        d.text((92,sy+4),lab,font=lf,fill=accent)
        strict_text_block(d,92,sy+21,sig.get('detail',''),F(FONT_REG,9),270,fill=INK,spacing=1,max_lines=3,label=f'evidence_signals[{i}]')
        dense_status_arrow(d,390,sy+25,status)

    # Key tension.
    d.text((458,1086),'KEY TENSION',font=F(FONT_BOLD,16),fill=ORANGE)
    tension=data.get('key_tension') or {}
    ly=1120
    lf,llines=fit_wrapped_font(d,str(tension.get('left','')).upper(),FONT_BOLD,15,11,190,3)
    y=ly
    for line in llines:
        d.text((458,y),line,font=lf,fill=ORANGE); y+=17
    strict_text_block(d,458,y+7,tension.get('left_note',''),F(FONT_REG,10),190,fill=INK,spacing=2,max_lines=4,label='key_tension.left_note')
    rcx=858
    rf,rlines=fit_wrapped_font(d,str(tension.get('right','')).upper(),FONT_BOLD,15,11,205,3)
    y=ly
    for line in rlines:
        d.text((775,y),line,font=rf,fill=OLIVE); y+=17
    strict_text_block(d,775,y+7,tension.get('right_note',''),F(FONT_REG,10),205,fill=INK,spacing=2,max_lines=4,label='key_tension.right_note')
    vsx=706; vsy=1153
    d.ellipse((vsx-23,vsy-23,vsx+23,vsy+23),fill=INK)
    d.text((vsx-11,vsy-10),'VS.',font=F(FONT_BOLD,13),fill='#FFFFFF')
    d.line((650,vsy,682,vsy),fill=INK,width=1); d.line((730,vsy,762,vsy),fill=INK,width=1)
    d.line((450,1225,992,1225),fill=RULE,width=1)

    # Five next moves.
    d.text((458,1241),'NEXT MOVES TO WATCH',font=F(FONT_BOLD,15),fill=ORANGE)
    moves=data.get('next_moves') or []
    start_x=452; avail=542; colw=avail/5
    for i,move in enumerate(moves):
        x0=start_x+i*colw; cx=int(x0+colw/2)
        if i: d.line((int(x0),1272,int(x0),1419),fill='#E0DAD0',width=1)
        dense_move_icon(d,cx,1299,i)
        label=str(move.get('label','')).upper()
        lfont,ll=fit_wrapped_font(d,label,FONT_BOLD,10,8,colw-12,3)
        yy=1330
        for line in ll:
            tw=d.textlength(line,font=lfont); d.text((cx-tw/2,yy),line,font=lfont,fill=OLIVE); yy+=12
        note_lines=wrap(d,move.get('note',''),F(FONT_REG,8),colw-14)
        if len(note_lines)>5:
            raise ValueError(f'next_moves[{i}] note does not fit canonical layout')
        yy=max(1364,yy+4)
        for line in note_lines:
            tw=d.textlength(line,font=F(FONT_REG,8)); d.text((cx-tw/2,yy),line,font=F(FONT_REG,8),fill=INK); yy+=10

    # Takeaway and confidence.
    d.line((18,1437,1006,1437),fill=RULE,width=1)
    d.text((38,1454),'◎',font=F(FONT_BOLD,31),fill=ORANGE)
    d.text((92,1457),'TAKEAWAY',font=F(FONT_BOLD,14),fill=ORANGE)
    strict_text_block(d,202,1450,data.get('takeaway',''),F(FONT_REG,10),560,fill=INK,spacing=2,max_lines=4,label='takeaway')
    cbox=(790,1444,1005,1500)
    d.rounded_rectangle(cbox,radius=6,outline=RULE,width=1,fill='#FFFDF8')
    d.text((805,1453),'CONFIDENCE',font=F(FONT_BOLD,9),fill=INK)
    cf=fit_one_line(d,str(data.get('confidence','')),FONT_BOLD,13,10,92)
    d.text((805,1473),str(data.get('confidence','')),font=cf,fill=ORANGE)
    d.arc((930,1455,988,1510),190,345,fill=ORANGE,width=3)

    # Footer: course label + sources.
    d.line((18,1507,1006,1507),fill=RULE,width=1)
    d.text((24,1514),data.get('footer','ANALYZING TRENDS FALL 2026'),font=F(FONT_BOLD,7),fill=MUTED)
    sources='  •  '.join(data.get('sources') or [])
    strict_text_block(d,245,1511,sources,F(FONT_REG,7),750,fill=INK,spacing=1,max_lines=2,label='sources')
    return page


def render_futures(data, hero, hero2):
    page=new_page(); d=ImageDraw.Draw(page)
    him,(hx,hy,hw,hh)=draw_header(d,data,hero)
    page.paste(him,(hx,hy)); d.text((hx+14,hy+14),'NEAR TERM / ~5 YEARS',font=F(FONT_BOLD,11),fill='#FFFFFF')
    d.line((M,607,W-M,607),fill=RULE,width=1)

    d.text((M,642),'NEAR TERM',font=F(FONT_BOLD,20),fill=ORANGE)
    text_block(d,M,684,data.get('near_term',''),F(FONT_REG,13),320,spacing=5,max_lines=11)
    cue=data.get('transition_cue') or 'WHAT CHANGES BETWEEN HORIZONS?'
    box=(382,632,W-M,840); panel(d,box,radius=17,fill='#FBF9F4')
    marker(d,box[0]+55,box[1]+104,'arrow',OLIVE,OLIVE_SOFT)
    d.text((box[0]+100,box[1]+48),'TRANSITION',font=F(FONT_BOLD,13),fill=INK)
    text_block(d,box[0]+100,box[1]+79,cue,F(FONT_BOLD,15),box[2]-box[0]-130,fill=OLIVE,spacing=4,max_lines=4)

    long_y=888; long_w=585; long_h=360
    page.paste(fit_image(hero2,(long_w,long_h)),(M,long_y))
    d.text((M+14,long_y+14),'LONG TERM / 20+ YEARS',font=F(FONT_BOLD,11),fill='#FFFFFF')
    rx=660; d.text((rx,long_y),'LONG TERM',font=F(FONT_BOLD,20),fill=TEAL)
    text_block(d,rx,long_y+43,data.get('long_term',''),F(FONT_REG,12),W-M-rx,spacing=4,max_lines=14)
    closing_strip(d,1350,'HORIZON SHIFT',cue,['NEAR TERM','TRANSITION','LONG TERM'])
    footer(d,data); return page



def render(data, hero, hero2=None):
    assert_valid(data)
    if data['mode']=='trend_signal': return render_trend(data,hero)
    if data['mode']=='language_regional': return render_language(data,hero)
    if data['mode']=='johari_contrarian': return render_johari(data,hero)
    if data['mode']=='speculative_futures':
        if not hero2: raise ValueError('speculative_futures requires --hero2')
        return render_futures(data,hero,hero2)
    raise ValueError('unsupported mode')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('content_json')
    ap.add_argument('--hero',required=True)
    ap.add_argument('--hero2')
    ap.add_argument('--out',required=True)
    ap.add_argument('--pdf')
    args=ap.parse_args()
    source_path = Path(args.content_json)
    data=json.loads(source_path.read_text())
    im=render(data,args.hero,args.hero2)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True,exist_ok=True)
    im.save(out_path,quality=95)
    # Preserve the exact render payload and asset paths for safe, no-drift revisions.
    source_copy = out_path.with_suffix('.source.json')
    source_copy.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    manifest = {
        'source_json': str(source_copy),
        'hero': str(Path(args.hero).resolve()),
        'hero2': str(Path(args.hero2).resolve()) if args.hero2 else None,
        'output_png': str(out_path.resolve()),
        'mode': data.get('mode'),
    }
    out_path.with_suffix('.render.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    if args.pdf:
        Path(args.pdf).parent.mkdir(parents=True,exist_ok=True)
        im.save(args.pdf,'PDF',resolution=150.0)

if __name__=='__main__':
    main()
