"""Run from repository root with python3. V4.4 static checks, including legacy V4.3 routes."""
import csv
import re
import subprocess
from collections import Counter
from pathlib import Path

D = Path('04_STORYBOARD_SHOTLIST')
P = Path('05_PRODUCTION_PROMPTS')
BASE = '1c13654ae924c730a119e9be57edb3cc0fc410f6'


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
    crop = mode == 'CROP'
    if crop:
        assert c['clip_id'] == 'RR_DG001_SC03_SH13_CROP' and count == 0
        assert int(c['image_stages']) == 0 and not c['intended_internal_cuts_ms']
    assert crop or (native and count in (2, 3)) or (mode == 'SS' and count == 1)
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
    guidance = set()
    if c.get('clip_id') == 'RR_DG001_SC03_CL002':
        assert refs == ['P02'] and props == {'O08'} and 'O08' in text
        guidance = {'O08'}  # tool comparison outside the upload slots
    assert props <= assets and (faces | props) <= (set(refs) | guidance)
    assert {'CROP': crop, 'SS': True, 'MS-1': len(faces) == 1, 'MS-2': len(faces) == 2,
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


def validate_field_log():
    log = Path('06_RENDER_QC/RENDER_LOG.csv')
    history = subprocess.check_output(['git', 'show', BASE + ':' + str(log)])
    assert log.read_bytes().startswith(history)
    rows = read(log)
    field = [r for r in rows if r['prompt_version'] == 'SC03-2512']
    assert len(field) == len({r['take_id'] for r in field}) == 56
    assert len({r['notes'].split()[0] for r in field}) == 56
    report = log.with_name('SC03-FIELD-20261225.md').read_text()
    archive = dict(re.findall(r'^### VE2512-(\w+)\n(.*?)(?=^### |\Z)', report, re.M | re.S))
    assert set(archive) == set('01 02 03 03s 04s 05 06 07 08 08r 09 09r 10 11a 11 13 14 15 16'.split())
    registry = {r['asset_id'] for r in read(D / 'ASSET_REGISTRY.csv')}
    for key, body in archive.items():
        batch = [r for r in field if r['take_id'].startswith('VE2512-' + key + '-')]
        n = 2 if key == '11a' else 3
        assert len(batch) == n and body.count('```text') == n - 1
        assert [r['asset_type'] for r in batch] == ['IMAGE', 'IMAGE', 'VIDEO'][:n]
        assert sum(r['status'] == 'SELECTED FOR TEST' for r in batch[:2]) == n - 2
        entry = report.split('### SH' + key + '\n', 1)[1].split('\n##', 1)[0]
        refs, selected = re.search(r'Ref ([A-Z0-9;-]+) · pilihan (\d)', entry).groups()
        assert set(refs.split(';')) <= registry
        for index, row in enumerate(batch, 1):
            assert row['ref_ids'] == refs and row['notes'].split()[0] in entry
            if index <= 2:
                assert row['status'] == ('SELECTED FOR TEST' if index == int(selected) else 'NOT SELECTED')
            assert row['take_id'] == f'VE2512-{key}-{index}'
            assert row['shot_id'] == 'RR_DG001_SC03_SH' + key[:2]
            assert report.count(row['notes'].split()[0]) == 1
            assert not any(row[k] for k in ('render_seconds', 'usable_seconds', 'motion_qc'))
        if n == 3:
            status = {'08': 'FAILED', '09': 'FAILED', '03': 'REJECT IDENTITY',
                      '03s': 'PREVIEW SAMPLED', '04s': 'PREVIEW SAMPLED', '08r': 'PREVIEW SAMPLED'}
            assert batch[-1]['status'] == status.get(key, 'THUMBNAIL CONFIRMED')
    assert Counter(r['status'] for r in field) == {
        'SELECTED FOR TEST': 18, 'NOT SELECTED': 20, 'THUMBNAIL CONFIRMED': 12,
        'PREVIEW SAMPLED': 3, 'FAILED': 2, 'REJECT IDENTITY': 1}


def validate_sc03(clips, shots):
    scene = P / 'SC03'
    tutorial = (scene / 'Tutorial-SC03.md').read_text()
    primary, appendix = tutorial.split('## Lampiran ·')
    prefix = 'RR_DG001_SC03_'
    expected = ('CL001 CL002 SH03_SS SH04_SS CL005 CL006 CL007 CL008 CL009 '
                'CL010 CL011 SH13_CROP CL013 CL014 CL015').split()
    assert [c['clip_id'] for c in clips] == [prefix + key for key in expected]
    assert [int(c['generation_duration_seconds']) for c in clips] == [
        3, 4, 4, 6, 5, 4, 5, 4, 5, 4, 9, 0, 4, 4, 6]
    assert [c['reference_asset_ids'] for c in clips] == (
        'L01 P02 P01 P02 P03 P03 P01 O12 P01 PS-00 P01 PS-00 P01 O12 P01'.split())
    assert sum(int(c['usable_target_ms']) for c in clips) == 59090
    assert ms(clips[0]['timeline_in']) == 40140 and ms(clips[-1]['timeline_out']) == 99230
    assert ms(shots[2]['planned_out']) == 49278 and ms(shots[10]['planned_out']) == 78506
    assert len(shots) == 16
    assert re.findall(r'^### SH(\d+) ·', primary, re.M) == [f'{i:02}' for i in range(1, 17)]
    assert primary.count('```text') == 30 and appendix.count('```text') == 4
    assert clips[11]['master_image_id'] == clips[9]['master_image_id'] == prefix + 'CL010_OPEN'
    for i, c in enumerate(clips):
        assert c['production_mode'] == ('CROP' if i == 11 else 'SS')
        text = Path(c['production_prompt_path']).read_text()
        assert re.search(r'^PRIMARY · ' + c['clip_id'] + r' ·', text, re.M)
        assert 'Reference 2' not in text and 'HARD CUT' not in text
        assert text.count('```text') == 2
        slot = 'slot 1' if i == 11 else 'Slot 1'
        assert f"{slot} **{c['reference_asset_ids']}** · slot 2 kosong" in text
        assert text.count('PRIMARY · ') == len(c['editorial_shot_ids'].split('|'))
        if i == 11:
            assert c['fallback_mode'] == 'SS' and c['fallback_clip_ids'] == prefix + 'CL012'
            assert 'RR_DG001_SC03_CL012 · SS 4 dtk untuk 3364 ms' in text
        elif i == 10:
            assert c['fallback_mode'] == 'HY'
            assert c['fallback_clip_ids'].split('|') == [prefix + f'SH{k}_SS' for k in (11, 12)]
        else:
            assert c['fallback_mode'] == 'approved still' and not c['fallback_clip_ids']
        for key in c['editorial_shot_ids'].split('|'):
            shot = shots[int(key[-2:]) - 1]
            a, b = (ms(shot[k]) for k in ('planned_in', 'planned_out'))
            card = (scene / (key + '.md')).read_text()
            assert f"Absolut IN → OUT · {shot['planned_in']} → {shot['planned_out']}" in card
            local = re.search(r'Lokal IN → OUT · ([\d:.]+) → ([\d:.]+)', card)
            assert [ms(tc) + 40140 for tc in local.groups()] == [a, b]
            assert f'pakai **{b - a} ms**' in card
            assert all(label in card for label in ('Opening diterima', 'Tolak', 'Pemulihan', 'Bukti sesi', 'Audio'))
            if i == 10:
                seconds = 3 if key.endswith('11') else 6
                assert f'Minta **{seconds} dtk**' in card and seconds * 1000 >= b - a
                metadata, alternate = card[card.index('### SH'):].split('### SH' + key[-2:] + ' · FALLBACK ONLY')
                assert metadata.strip() in text and alternate.strip() in appendix
        section = text[text.index('### SH'):].split('**Jika gagal**')[0].strip()
        assert primary.count(section) == 1, c['clip_id']
    control, video = prompts(scene / (prefix + 'CL003.md'))
    assert 'EXPERIMENTAL ONLY' in control and 'REJECT IDENTITY' in control
    assert video.count('HARD CUT') == 1 and 'PRIMARY' not in control
    guide = (scene / 'PANDUAN.md').read_text()
    assert re.findall(r'^\| \[([A-Z0-9_]+)\]', guide, re.M) == expected


def validate_locked_paths(locked):
    # PR 16 permits only these exact P07 edits inside the locked directories.
    expected = {
        '03_VISUAL_BIBLE/CHARACTER_MASTER_PROMPTS.md': '24ac8dd823938e1122cf65a761b8283529f39ee5',
        '05_PRODUCTION_PROMPTS/SC08/RR_DG001_SC08_SH03.md': 'de844d1a59912555c3795591435139a64215f218',
    }
    changed = subprocess.check_output(
        ['git', 'diff', '--name-only', '--no-renames', BASE, '--', *locked], text=True
    ).splitlines()
    assert set(changed) == set(expected), ('Unexpected or missing locked changes', set(changed) ^ set(expected))
    for path, blob in expected.items():
        actual = subprocess.check_output(['git', 'hash-object', path], text=True).strip()
        assert actual == blob, ('Unexpected change outside the exact P07 revision', path)


if not __debug__:
    raise RuntimeError('Run without -O')


if __name__ == '__main__':
    locked = ['02_EDITORIAL', '03_VISUAL_BIBLE', '06_RENDER_QC/ACTUAL_STATE_LEDGER.csv',
              '00_HANDBOOK/RecapsReads_Production_Handbook_V1.2.md', '07_POST_PRODUCTION/*.csv',
              '07_POST_PRODUCTION/MUSIC_PROMPT_BANK.md', '01_RESEARCH_RIGHTS']
    locked.extend(str(scene) for scene in P.glob('SC??') if scene.name != 'SC03')
    locked.extend(str(D / name) for name in (
        'SCENE_SUMMARY.csv', 'SHOT_LIST.csv', 'AUDIO_TO_SHOT_CONFORM.csv', 'ASSET_REGISTRY.csv', 'CUE_TO_SHOT_MAP.csv'))
    validate_locked_paths(locked)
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
    baseline = subprocess.check_output(['git', 'show', BASE + ':' + str(D / 'GENERATION_CLIPS.csv')])
    def other(data):
        return [r for r in data.splitlines(keepends=True) if not r.startswith(b'SC03,')]

    assert other(baseline) == other((D / 'GENERATION_CLIPS.csv').read_bytes())
    validate_field_log()
    validate_sc03([c for c in clips if c['scene_id'] == 'SC03'],
                  [r for r in shots if r['scene_id'] == 'SC03'])
    cursor = pos = 0
    for c in clips:
        ids = c['editorial_shot_ids'].split('|')
        part = shots[pos:pos + len(ids)]
        assert ids == [r['shot_id'] for r in part], ids
        path = Path(c['production_prompt_path'])
        mode = c['production_mode']
        native = mode.startswith('MS-')
        assert mode in {'CROP', 'SS', 'MS-1', 'MS-2', 'MS-3+', 'MS-P'}
        assert c['timeline_in'] == part[0]['planned_in'] and c['timeline_out'] == part[-1]['planned_out']
        assert ms(c['timeline_in']) == cursor
        total = ms(c['timeline_out']) - cursor
        sec = int(c['generation_duration_seconds'])
        if mode == 'CROP':
            assert sec == int(c['trim_allowance_ms']) == 0
        else:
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
        text, video = prompts(path, restore, max(1, int(c['image_stages'])))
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
                assert card == path and 'PRIMARY' in text
                if mode != 'CROP':
                    assert not c['fallback_clip_ids']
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
    print('SC03: 16 shots / 15 units / 14 SS + 1 crop / 59090 ms. Evidence and tutorial OK.')
    print(len(clips), Counter(c['production_mode'] for c in clips), cursor, 'ms')
    print('Image stages', sum(int(c['image_stages']) for c in clips),
          'HY', len({c['hy_sequence'] for c in clips} - {''}),
          'fallback SS', sum(len(c['fallback_clip_ids'].split('|')) for c in clips if c['fallback_clip_ids']))
