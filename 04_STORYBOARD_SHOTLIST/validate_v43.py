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


def prompts(path, native, restore):
    text = path.read_text()
    blocks = re.findall(r'```text\n(.*?)\n```', text, re.S)
    assert len(blocks) in ([1] if restore else [2, 3]), path
    for block in blocks:
        assert len(block) > 90 and not re.search(
            r'TODO|TBD|\{\{|\[INSERT|RR_DG001|<[^>]+>', block), path
    for image in blocks[:-1]:
        assert dna in image and 'Reference 1' in image, path
    video = blocks[-1]
    assert video.count('HARD CUT') == int(native), path
    if native:
        assert not re.search(r'no cuts?|continuous|uninterrupted|locked throughout', video, re.I), path
    return text


assert __debug__, 'Run without -O'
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
assert len(list(P.glob('SC*/RR*SH*.md'))) == len(shots)
cursor = pos = 0
for c in clips:
    ids = c['editorial_shot_ids'].split('|')
    part = shots[pos:pos + len(ids)]
    assert ids == [r['shot_id'] for r in part], ids
    path = Path(c['production_prompt_path'])
    mode = c['production_mode']
    native = mode.startswith('MS-')
    assert mode in {'SS', 'MS-1', 'MS-2', 'MS-3+', 'MS-P'}
    assert int(c['internal_shot_count']) == (len(ids) if native else 1)
    assert c['timeline_in'] == part[0]['planned_in'] and c['timeline_out'] == part[-1]['planned_out']
    assert ms(c['timeline_in']) == cursor
    total = ms(c['timeline_out']) - cursor
    sec = int(c['generation_duration_seconds'])
    assert 3 <= sec <= 10 and sec * 1000 - total == int(c['trim_allowance_ms']) >= 0
    assert total == int(c['editorial_duration_ms']) == int(c['usable_target_ms'])
    refs = c['reference_asset_ids'].split('|')
    faces = {r['character_id'] for r in part if r['character_id']}
    assert len(refs) <= 2 and faces <= set(refs) <= assets
    assert set(filter(None, c['visible_character_ids'].split('|'))) == faces
    assert set(filter(None, c['critical_prop_ids'].split('|'))) <= set(refs)
    if native:
        assert mode in {'MS-1', 'MS-2'} and len(faces) == int(mode[-1])
    assert c['intended_internal_cuts_ms'] == (str(ms(part[0]['planned_out']) - cursor) if native else '')
    restore = ids[0][-7:] in ('09_SH06', '09_SH10')
    state = 'PS-00R' if restore else refs[0] if refs[0].startswith('PS-') else ''
    assert c['portrait_state_id'] == state and (not restore or refs[0] == 'PS-00')
    text = prompts(path, native, restore)
    assert c['clip_id'] in text and f'{sec} dtk' in text and state in text
    guide = (path.parent / 'PANDUAN.md').read_text()
    lines = [line for line in guide.splitlines() if '](' + path.name + ')' in line]
    assert len(lines) == 1
    fields = [cell.strip() for cell in lines[0].strip('|').split('|')]
    assert fields[1] == ' + '.join(i[-4:] for i in ids)
    assert fields[2:4] == [c['narration_cue_ids'], mode] and int(fields[5]) == sec
    assert fields[6] == (c['intended_internal_cuts_ms'] + ' ms' if native else '—')
    assert all(ref in fields[4] for ref in refs)
    assert all(ref in text for ref in refs)
    assert all(r['ref1'] in refs for r in part)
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
        if len(ids) > 1:
            fallback = prompts(card, False, False)
            assert 'FALLBACK ONLY' in fallback and c['clip_id'] in fallback
            assert card.name in text and r['shot_id'] + '_SS' in c['fallback_clip_ids']
        else:
            assert card == path and 'PRIMARY' in text and not c['fallback_clip_ids']
        pos += 1
assert pos == 125 and cursor == 535720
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
