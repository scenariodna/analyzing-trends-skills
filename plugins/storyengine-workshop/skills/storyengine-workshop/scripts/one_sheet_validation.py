#!/usr/bin/env python3
from __future__ import annotations

PLACEHOLDER_NAMES = {'STUDENT NAME','YOUR NAME','NAME HERE','TBD','PLACEHOLDER'}
MODES = {'trend_signal','language_regional','johari_contrarian','speculative_futures'}


def words(value):
    return len(str(value or '').split())


def _require_text(data, key, errors, label=None):
    if not str(data.get(key, '')).strip():
        errors.append(f'missing required field: {label or key}')


def _limit(value, maximum, errors, label):
    n = words(value)
    if n > maximum:
        errors.append(f'{label} is too long: {n} words; max {maximum}')


def _range_items(seq, minimum, maximum, errors, label):
    n = len(seq or [])
    if n < minimum or n > maximum:
        errors.append(f'{label} requires {minimum}-{maximum} items; got {n}')


def validate_johari_dense(data, errors):
    frame = data.get('frame') or {}
    if not str(frame.get('headline','')).strip():
        errors.append('johari_contrarian requires frame.headline')
    _limit(frame.get('headline',''), 7, errors, 'frame.headline')
    _limit(frame.get('question',''), 9, errors, 'frame.question')

    _require_text(data, 'summary', errors)
    _limit(data.get('summary'), 80, errors, 'summary')
    _limit(data.get('hero_banner',''), 8, errors, 'hero_banner')

    context = data.get('johari_context') or {}
    if not str(context.get('self','')).strip():
        errors.append('johari_contrarian requires johari_context.self')
    if not str(context.get('others','')).strip():
        errors.append('johari_contrarian requires johari_context.others')

    j = data.get('johari') or {}
    for key in ('arena','blindspot','facade','unknown'):
        items = j.get(key) or []
        _range_items(items, 2, 6, errors, f'johari.{key}')
        for idx, item in enumerate(items):
            _limit(item, 12, errors, f'johari.{key}[{idx}]')
        total = sum(words(x) for x in items)
        if total < 10 or total > 60:
            errors.append(f'johari.{key} must total 10-60 words; got {total}')

    _limit(data.get('movement_note',''), 35, errors, 'movement_note')

    techniques = data.get('contrarian_techniques') or []
    if len(techniques) != 5:
        errors.append(f'johari_contrarian requires exactly 5 contrarian_techniques; got {len(techniques)}')
    for i, row in enumerate(techniques[:5]):
        for k in ('technique','counter_case'):
            if not str(row.get(k,'')).strip():
                errors.append(f'contrarian_techniques[{i}].{k} is required')
        _limit(row.get('technique',''), 4, errors, f'contrarian_techniques[{i}].technique')
        cc = words(row.get('counter_case',''))
        if cc < 8 or cc > 36:
            errors.append(f'contrarian_techniques[{i}].counter_case must be 8-36 words; got {cc}')
        supports = row.get('support_indicators') or []
        falsifiers = row.get('falsifiers') or []
        _range_items(supports, 1, 2, errors, f'contrarian_techniques[{i}].support_indicators')
        _range_items(falsifiers, 1, 2, errors, f'contrarian_techniques[{i}].falsifiers')
        for jdx, value in enumerate(supports):
            _limit(value, 20, errors, f'contrarian_techniques[{i}].support_indicators[{jdx}]')
        for jdx, value in enumerate(falsifiers):
            _limit(value, 20, errors, f'contrarian_techniques[{i}].falsifiers[{jdx}]')

    signals = data.get('evidence_signals') or []
    _range_items(signals, 5, 6, errors, 'evidence_signals')
    for i, sig in enumerate(signals):
        if not str(sig.get('label','')).strip() or not str(sig.get('detail','')).strip():
            errors.append(f'evidence_signals[{i}] requires label and detail')
        if sig.get('status') not in {'support','falsifier','mixed'}:
            errors.append(f'evidence_signals[{i}].status must be support, falsifier, or mixed')
        _limit(sig.get('label',''), 5, errors, f'evidence_signals[{i}].label')
        _limit(sig.get('detail',''), 28, errors, f'evidence_signals[{i}].detail')

    tension = data.get('key_tension') or {}
    for k in ('left','left_note','right','right_note'):
        if not str(tension.get(k,'')).strip():
            errors.append(f'key_tension.{k} is required')
    _limit(tension.get('left',''), 5, errors, 'key_tension.left')
    _limit(tension.get('right',''), 6, errors, 'key_tension.right')
    _limit(tension.get('left_note',''), 24, errors, 'key_tension.left_note')
    _limit(tension.get('right_note',''), 24, errors, 'key_tension.right_note')

    moves = data.get('next_moves') or []
    if len(moves) != 5:
        errors.append(f'johari_contrarian requires exactly 5 next_moves; got {len(moves)}')
    for i, move in enumerate(moves[:5]):
        if not str(move.get('label','')).strip() or not str(move.get('note','')).strip():
            errors.append(f'next_moves[{i}] requires label and note')
        _limit(move.get('label',''), 4, errors, f'next_moves[{i}].label')
        _limit(move.get('note',''), 18, errors, f'next_moves[{i}].note')

    _require_text(data, 'takeaway', errors)
    tw = words(data.get('takeaway',''))
    if tw < 15 or tw > 60:
        errors.append(f'takeaway must be 15-60 words; got {tw}')
    _require_text(data, 'confidence', errors)
    _limit(data.get('confidence',''), 3, errors, 'confidence')

    sources = data.get('sources') or []
    _range_items(sources, 2, 5, errors, 'sources')
    for i, source in enumerate(sources):
        _limit(source, 12, errors, f'sources[{i}]')


def validate_data(data):
    errors = []
    mode = data.get('mode')
    if mode not in MODES:
        errors.append('mode must be one of: ' + ', '.join(sorted(MODES)))
        return errors

    for key in ('title','student_name','date'):
        _require_text(data, key, errors)
    name = str(data.get('student_name','')).strip().upper()
    if name in PLACEHOLDER_NAMES:
        errors.append('student_name is still a placeholder; obtain the explicit student name before rendering')

    if mode == 'trend_signal':
        _require_text(data, 'summary', errors)
        _limit(data.get('summary'), 110, errors, 'summary')
        if len(data.get('more_known') or []) < 2 or len(data.get('less_known') or []) < 2:
            errors.append('trend_signal requires at least 2 more_known and 2 less_known items')
        for seq in ('more_known','less_known'):
            for i, item in enumerate((data.get(seq) or [])[:3]):
                _limit(item, 22, errors, f'{seq}[{i}]')

    elif mode == 'language_regional':
        if len(data.get('explicit_signifiers') or []) < 3 or len(data.get('implicit_signifiers') or []) < 3:
            errors.append('language_regional requires explicit and implicit signifier inventories')
        _limit(data.get('strengths_challenges'), 130, errors, 'strengths_challenges')
        for key in ('region_a','region_b'):
            reg = data.get(key) or {}
            for field in ('name','code','analysis'):
                if not str(reg.get(field,'')).strip():
                    errors.append(f'{key}.{field} is required')
            _limit(reg.get('analysis'), 55, errors, f'{key}.analysis')
        _require_text(data, 'regional_summary', errors)
        _limit(data.get('regional_summary'), 80, errors, 'regional_summary')

    elif mode == 'johari_contrarian':
        validate_johari_dense(data, errors)

    elif mode == 'speculative_futures':
        _require_text(data, 'near_term', errors)
        _require_text(data, 'long_term', errors)
        _limit(data.get('near_term'), 115, errors, 'near_term')
        _limit(data.get('long_term'), 115, errors, 'long_term')

    return errors


def assert_valid(data):
    errors = validate_data(data)
    if errors:
        raise ValueError('\n'.join(errors))
    return True
