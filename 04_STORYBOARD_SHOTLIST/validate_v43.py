"""Run from repository root with python3. Static checks only."""
import csv
import re
import subprocess
from collections import Counter
from pathlib import Path

D = Path('04_STORYBOARD_SHOTLIST')
P = Path('05_PRODUCTION_PROMPTS')
BASE = '7c023348112f160971d36143e79b8f592c0bebae'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        assert len(set(reader.fieldnames)) == len(reader.fieldnames)
        rows = list(reader)
        assert all(None not in row and None not in row.values() for row in rows), path
        return rows


def ms(value):
    h, m, s, frac = map(int, re.split('[:.]', value))
    return ((h * 60 + m) * 60 + s) * 1000 + frac


def validate_clip(c, text, video, assets, required_faces, required_props, boundaries):
    """Relative ms. Camera beats may subdivide an SH or span an editorial crop."""
    mode = c['production_mode']
    count = int(c['internal_shot_count'])
    native = mode.startswith('MS-')
    assert (native and count in (2, 3)) or (mode == 'SS' and count == 1)
    expected = count - 1 if native else 0
    raw = c['intended_internal_cuts_ms']
    offsets = [int(v) for v in raw.split('|')] if raw else []
    duration = int(c['usable_target_ms'])
    assert duration == int(c['editorial_duration_ms']) > 0
    assert len(offsets) == expected
    points = [0, *offsets, duration]
    assert all(a < b for a, b in zip(points, points[1:]))
    assert len(re.findall(r'\bHARD CUT\b', video)) == expected
    assert len(re.findall(r'\bhard\s+cuts?\b', video, re.I)) == expected
    assert list(boundaries.values())[0][0] == 0 and list(boundaries.values())[-1][1] == duration
    if native:
        assert not re.search(
            r'\b(?:no|without|avoid|never|do not|zero) (?:any |internal |hard |camera )*cut'
            r'|continuous|uninterrupted|single (?:shot|take)|same framing throughout|locked throughout',
            video, re.I)
        # Default cuts coincide with the SH boundaries. Explicit maps permit
        # additional compositions within an SH or a shared camera position.
        ranges = re.findall(r'^\*\*(RR_DG001_SC\d+_SH\d+) · (\d+)–(\d+) ms · (opening|HARD CUT|lanjut)\*\*$', text, re.M)
        assert ranges
        start = 0
        cuts = []
        for shot, a, b, transition in ranges:
            lo, hi = boundaries[shot]
            assert int(a) == start and lo <= start < int(b) <= hi
            assert (transition == 'opening') == (start == 0)
            if transition == 'HARD CUT':
                cuts.append(start)
            start = int(b)
        assert start == duration and cuts == offsets
        assert [*dict.fromkeys(r[0] for r in ranges)] == list(boundaries)

    refs = c['reference_asset_ids'].split('|')
    faces = set(filter(None, c['visible_character_ids'].split('|')))
    props = set(filter(None, c['critical_prop_ids'].split('|')))
    assert set(refs) <= assets and required_faces <= faces and required_props <= props
    assert all(re.fullmatch(r'P\d+', v) for v in faces)
    assert all(re.fullmatch(r'O\d+|PS-\d+', v) for v in props)
    assert {v for v in refs if re.fullmatch(r'P\d+', v)} == faces
    assert faces | props <= set(refs)
    assert {'SS': True, 'MS-1': len(faces) == 1, 'MS-2': len(faces) == 2,
            'MS-3+': len(faces) >= 3, 'MS-P': bool(faces and props)}[mode]

    # Each approved output carries the anchors of its inputs into the next stage.
    stages = re.findall(r'^Stage (\w+) · (.+?) → APPROVED · (.+)$', text, re.M)
    if stages:
        assert len(stages) == int(c['image_stages']) >= 2
        known = {v: {v} for v in refs}
        previous = None
        for name, inputs, evidence in stages:
            slots = inputs.split('|')
            assert name not in known and evidence.strip() and 1 <= len(slots) <= 2
            assert set(slots) <= known.keys() and (not previous or previous in slots)
            known[name] = set().union(*(known[v] for v in slots))
            previous = name
        assert known[previous] == set(refs)
    else:
        assert len(refs) <= 2 and mode != 'MS-3+' and int(c['image_stages']) <= 1
    if mode == 'MS-P':
        assert 'Opening prop · ' + '|'.join(sorted(props)) in text


def prompts(path, restore=False, stages=1):
    text = path.read_text()
    blocks = re.findall(r'```text\n(.*?)\n```', text, re.S)
    assert len(blocks) in ([1] if restore else [2, 3] if stages == 1 else [stages + 1]), path
    for block in blocks:
        assert len(block) > 90 and not re.search(
            r'TODO|TBD|\{\{|\[INSERT|RR_DG001|<[^>]+>', block), path
    for image in blocks[:-1]:
        assert dna in image and 'Reference 1' in image, path
    return text, blocks[-1]


if not __debug__:
    raise RuntimeError('Run without -O')


if __name__ == '__main__':
    locked = ['02_EDITORIAL', '03_VISUAL_BIBLE', '06_RENDER_QC', '07_POST_PRODUCTION']
    locked.extend(str(D / name) for name in (
        'SHOT_LIST.csv', 'AUDIO_TO_SHOT_CONFORM.csv', 'ASSET_REGISTRY.csv', 'CUE_TO_SHOT_MAP.csv'))
    subprocess.run(['git', 'diff', '--exit-code', BASE, '--', *locked], check=True)
    source = subprocess.check_output(['git', 'show', BASE + ':05_PRODUCTION_PROMPTS/SC01/RR_DG001_SC01_SH01.md']).decode()
    dna = re.search(r'Premium cinematic painterly stylized realism\..*?flat 2D illustration\.', source, re.S)[0]
    shots = read(D / 'SHOT_LIST.csv')
    clips = read(D / 'GENERATION_CLIPS.csv')
    tracker = read(D / 'AUDIO_TO_SHOT_CONFORM.csv')
    assets = {row['asset_id'] for row in read(D / 'ASSET_REGISTRY.csv')}
    cues = read(Path('02_EDITORIAL/NARRATION_CUE_SHEET.csv'))
    assert len(shots) == len(tracker) == len({r['shot_id'] for r in shots}) == 125
    assert len(cues) == len({r['cue_id'] for r in cues}) == 28
    assert [r['cue_id'] for r in cues] == list(dict.fromkeys(r['cue_id'] for r in shots))
    assert len({r['scene_id'] for r in shots}) == 10
    assert len({c['clip_id'] for c in clips}) == len(clips)
    assert {p.stem for p in P.glob('SC*/RR_DG001_SC??_SH??.md')} == {r['shot_id'] for r in shots}
    cursor = pos = 0
    for c in clips:
        ids = c['editorial_shot_ids'].split('|')
        part = shots[pos:pos + len(ids)]
        assert ids == [r['shot_id'] for r in part], ids
        path = Path(c['production_prompt_path'])
        mode = c['production_mode']
        native = mode.startswith('MS-')
        assert mode in {'SS', 'MS-1', 'MS-2', 'MS-3+', 'MS-P'}
        assert c['timeline_in'] == part[0]['planned_in'] and c['timeline_out'] == part[-1]['planned_out']
        assert ms(c['timeline_in']) == cursor
        total = ms(c['timeline_out']) - cursor
        sec = int(c['generation_duration_seconds'])
        assert 3 <= sec <= 10 and sec * 1000 - total == int(c['trim_allowance_ms']) >= 0
        assert total == int(c['editorial_duration_ms']) == int(c['usable_target_ms'])
        refs = c['reference_asset_ids'].split('|')
        faces = {r['character_id'] for r in part if r['character_id']}
        props = {v for r in part for v in (r['ref1'], r['ref2']) if v.startswith(('O', 'PS-'))}
        bounds = {r['shot_id']: (ms(r['planned_in']) - cursor, ms(r['planned_out']) - cursor)
                  for r in part}
        restore = ids[0][-7:] in ('09_SH06', '09_SH10')
        state = 'PS-00R' if restore else refs[0] if refs[0].startswith('PS-') else ''
        assert all(r['ref1'] == refs[0] for r in part if r['ref1'].startswith('PS-'))
        assert c['portrait_state_id'] == state and (not restore or refs[0] == 'PS-00')
        text, video = prompts(path, restore, int(c['image_stages']))
        validate_clip(c, text, video, assets, faces, props, bounds)
        assert c['clip_id'] in text and f'{sec} dtk' in text and state in text
        guide = (path.parent / 'PANDUAN.md').read_text()
        lines = [line for line in guide.splitlines() if '](' + path.name + ')' in line]
        assert len(lines) == 1
        fields = [cell.strip() for cell in lines[0].strip('|').split('|')]
        assert fields[1] == ' + '.join(i[-4:] for i in ids)
        assert fields[2:4] == [c['narration_cue_ids'], mode] and int(fields[5]) == sec
        assert fields[6] == (c['intended_internal_cuts_ms'].replace('|', ', ') + ' ms' if native else '—')
        assert all(ref in fields[4] for ref in refs)
        assert all(ref in text for ref in refs)
        assert all(r['ref1'] in refs for r in part)
        # Any additional identity must be explicitly mapped to an opening anchor.
        extras = set(filter(None, c['visible_character_ids'].split('|'))) - faces
        if extras:
            assert native and 'Opening identities · ' + '|'.join(sorted(extras)) in text
        if c['clip_id'] == 'RR_DG001_SC03_CL011':
            assert mode == 'SS' and sec == 9 and total == 8101 and len(ids) == 2
            assert list(bounds.values()) == [(0, 2449), (2449, 8101)]
            assert 'crop' in text and 'frame berikut' in text
        for r in part:
            cue = cues[int(r['cue_id'][-3:]) - 1]
            assert cue['scene_id'] == r['scene_id'] == c['scene_id']
            assert cue['cue_id'] == r['cue_id'] == c['narration_cue_ids']
            assert r['actual_audio_in'] == cue['audio_in'] and r['actual_audio_out'] == cue['audio_out']
            assert all(tracker[pos][key] == r[key] for key in (
                'shot_id', 'cue_id', 'planned_in', 'planned_out', 'narration_phrase'))
            assert r['location'] == c['environment_id'] in assets
            assert r['look_anchor_id'] == c['look_anchor_id'] in assets
            assert {r['ref1'], r['ref2']} <= assets | {''}
            assert ms(r['planned_in']) == cursor < ms(r['planned_out'])
            cursor = ms(r['planned_out'])
            assert r['narration_phrase'] in text and r['shot_id'] in text
            card = path.parent / (r['shot_id'] + '.md')
            if len(ids) > 1 or native:
                fallback, single_video = prompts(card)
                assert 'HARD CUT' not in single_video
                assert 'FALLBACK ONLY' in fallback and c['clip_id'] in fallback
                assert card.name in text and r['shot_id'] + '_SS' in c['fallback_clip_ids']
            else:
                assert card == path and 'PRIMARY' in text and not c['fallback_clip_ids']
            pos += 1
    assert pos == 125 and cursor == 535720
    # Optional cards are validated independently and never counted as primary.
    by_shot = {r['shot_id']: r for r in shots}
    for path in P.glob('SC*/REVIEW_SC*.md'):
        text, video = prompts(path)
        ids = re.findall(r'^\*\*(RR_DG001_SC\d+_SH\d+) ·', text, re.M)
        assert len(ids) == 2 and 'REVIEW ONLY' in text
        first, last = (by_shot[key] for key in ids)
        assert first['planned_out'] == last['planned_in']
        assert first['look_anchor_id'] == last['look_anchor_id']
        start = ms(first['planned_in'])
        end = ms(last['planned_out']) - start
        cut = ms(first['planned_out']) - start
        assert end <= int(re.search(r'\*\*(\d+) dtk', text)[1]) * 1000 <= 10000
        refs = first['ref1'] + '|' + last['ref1']
        assert refs.replace('|', ' / ') in text
        candidate = dict(production_mode='MS-2', internal_shot_count=2, image_stages=1,
                         editorial_duration_ms=end, usable_target_ms=end,
                         reference_asset_ids=refs, visible_character_ids=refs,
                         intended_internal_cuts_ms=str(cut), critical_prop_ids='')
        validate_clip(candidate, text, video, assets, set(refs.split('|')), set(),
                      {ids[0]: (0, cut), ids[1]: (cut, end)})
    for path in Path('.').rglob('*.md'):
        s = path.read_text()
        assert s.count('```') % 2 == 0, path
        for target in re.findall(r'\]\(([^)\n]+)\)', re.sub(r'```.*?```', '', s, flags=re.S)):
            if not target.startswith(('http:', 'https:', '#', 'mailto:')):
                assert (path.parent / target.split('#')[0]).exists(), (path, target)
    print(len(clips), Counter(c['production_mode'] for c in clips), cursor, 'ms')
    print('Image stages', sum(int(c['image_stages']) for c in clips),
          'HY', len({c['hy_sequence'] for c in clips} - {''}),
          'fallback SS', sum(len(c['fallback_clip_ids'].split('|')) for c in clips if c['fallback_clip_ids']))
