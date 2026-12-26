"""Synthetic mode fixtures plus the real shared-source card. Run with python3 -B."""
from itertools import product
import re
import unittest
from unittest.mock import patch
from pathlib import Path

from validate_v43 import check_identity, check_mapping, select_route, validate_routes
from validate_v43 import D, read, validate_clip, validate_sc03

A, B = 'RR_DG001_SC03_SH06', 'RR_DG001_SC03_SH07'
ASSETS = {'P01', 'P02', 'P03', 'O05'}
STAGES = 'Stage A · P01|P03 → APPROVED · fixture-A\nStage B · A|P02 → APPROVED · fixture-B'


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.routes = read(D / 'CONDITIONAL_ROUTES.csv')
        self.shots = read(D / 'SHOT_LIST.csv')
        self.clips = read(D / 'GENERATION_CLIPS.csv')

    def test_identity(self):
        for example in ('young Dorian', 'age 21', 'blue eyes', 'bearded', 'green dress',
                        'white shirt', 'blond hair', 'thin face', 'pale skin', 'slender build'):
            with self.subTest(example=example), self.assertRaises(AssertionError):
                check_identity(example, 'STYLE', 'fixture')
        check_identity('STYLE. Basil looks left and blinks. Warm daylight.', 'STYLE', 'fixture')

    def test_fin_reference_and_edit_order(self):
        r = self.routes[0]
        self.assertEqual(r['reference_slots'], 'P02|P01')
        self.assertEqual(r['required_faces'], 'P01|P02')
        self.assertEqual(r['cut_ms'], '3628')
        self.assertEqual(r['ss_seconds'], '4|6')
        with self.assertRaises(AssertionError):
            validate_routes([dict(r, reference_slots='P01|P02'), *self.routes[1:]], self.clips, self.shots)

    def test_reference_order(self):
        with self.assertRaises(AssertionError):
            check_mapping('Reference 1 Basil. Reference 2 Dorian.', ['P01', 'P02'])

    def test_exclusive_routes(self):
        self.assertEqual(len(self.routes), 5)
        for route in self.routes:
            faces = route['required_faces'].split('|')
            good = dict.fromkeys(faces, True)
            ms = [route['ms_clip_id']]
            ss = route['ss_clip_ids'].split('|')
            self.assertEqual(select_route(route, {}), [])
            self.assertEqual(select_route(route, good), ms)
            self.assertEqual(select_route(route, good, 'PASS'), ms)
            for face in faces:
                self.assertEqual(select_route(route, {**good, face: False}), ss)
            for reason in ('IDENTITY', 'MOTION', 'TIMING'):
                self.assertEqual(select_route(route, good, reason), ss)

    def test_all_route_combinations(self):
        held = {k for r in self.routes for k in r['base_clip_ids'].split('|')}
        fixed = {c['clip_id']: c['editorial_shot_ids'].split('|') for c in self.clips
                 if c['clip_id'] not in held}
        for flags in product([False, True], repeat=5):
            sources = fixed.copy()
            for route, ok in zip(self.routes, flags):
                selected = select_route(route, dict.fromkeys(route['required_faces'].split('|'), ok))
                ids = route['shot_ids'].split('|')
                self.assertFalse(set(selected).intersection(sources))
                if ok:
                    sources[selected[0]] = ids
                else:
                    sources.update(zip(selected, [[i] for i in ids]))
            self.assertEqual(len(sources), 124 - sum(flags))
            self.assertCountEqual([s for group in sources.values() for s in group],
                                  [s['shot_id'] for s in self.shots])

    def test_missing_fallback(self):
        broken = [dict(self.routes[0], ss_clip_ids=''), *self.routes[1:]]
        with self.assertRaises(AssertionError):
            validate_routes(broken, self.clips, self.shots)

    def test_tutorial_drift(self):
        original = Path.read_text

        def altered(path):
            text = original(path)
            return text.replace('Use Reference 1', 'Incorrect reference') if path.name == 'Tutorial-SC03.md' else text

        with patch.object(Path, 'read_text', altered), self.assertRaises(AssertionError):
            validate_sc03([c for c in self.clips if c['scene_id'] == 'SC03'],
                          [s for s in self.shots if s['scene_id'] == 'SC03'])


class ClipTests(unittest.TestCase):
    def check_clip(self, mode='MS-2', refs='P01|P03', faces='P01|P03', props='',
                   offsets='3000|6000', count=3, extra='', stages=1, video=None):
        native = mode != 'SS'
        cuts = [3000, 6000] if count == 3 else [6000] if native else []
        points = [0, *cuts, 9000]
        text = extra + '\n'
        for i, (a, b) in enumerate(zip(points, points[1:])):
            transition = 'HARD CUT' if i else 'opening'
            text += f"**{A if a < 6000 else B} · {a}–{b} ms · {transition}**\n"
        if video is None:
            video = 'Two-shot. HARD CUT over Dorian to Henry. HARD CUT reverse over Henry to Dorian.' if count == 3 else 'Hold.' if not native else 'Open. HARD CUT to reaction.'
        c = dict(production_mode=mode, internal_shot_count=count, reference_asset_ids=refs,
                 visible_character_ids=faces, critical_prop_ids=props, image_stages=stages,
                 intended_internal_cuts_ms=offsets, usable_target_ms=9000, editorial_duration_ms=9000)
        validate_clip(c, text, video, ASSETS, set(faces.split('|')), set(filter(None, props.split('|'))),
                      {A: (0, 6000), B: (6000, 9000)} if native else {A: (0, 9000)})

    def test_ss(self):
        self.check_clip('SS', 'P01', 'P01', offsets='', count=1)

    def test_ms1(self):
        self.check_clip('MS-1', 'P01', 'P01', offsets='6000', count=2)

    def test_e04(self):
        self.check_clip()

    def test_group(self):
        self.check_clip('MS-3+', 'P01|P03|P02', 'P01|P03|P02', extra=STAGES, stages=2)

    def test_prop(self):
        self.check_clip('MS-P', 'P01|O05', 'P01', 'O05', extra='Opening prop · O05')

    def test_invalid(self):
        for issue, change in {
            'missing cut': dict(video='HARD CUT once.'),
            'extra cut': dict(video='HARD CUT. ' * 3),
            'order': dict(offsets='6000|3000'),
            'endpoint': dict(offsets='3000|9000'),
            'missing offset': dict(offsets='3000'),
            'wrong breakdown': dict(offsets='3001|6000'),
            'identity': dict(refs='P01'),
            'missing prop': dict(mode='MS-P', refs='P01', faces='P01', props='O05', extra='Opening prop · O05'),
            'unanchored prop': dict(mode='MS-P', refs='P01|O05', faces='P01', props='O05'),
            'contradiction': dict(video='HARD CUT. HARD CUT. No cuts.'),
            'three slots': dict(mode='MS-3+', refs='P01|P03|P02', faces='P01|P03|P02',
                                extra=STAGES.replace('A|P02', 'A|P02|P03'), stages=2),
            'no approval': dict(mode='MS-3+', refs='P01|P03|P02', faces='P01|P03|P02',
                                extra=STAGES.replace('APPROVED', 'PENDING'), stages=2),
        }.items():
            with self.subTest(issue=issue), self.assertRaises(AssertionError):
                self.check_clip(**change)

    def test_actual_pilot(self):
        c = next(r for r in read(D / 'GENERATION_CLIPS.csv') if r['clip_id'].endswith('SC06_CL001'))
        text = Path(c['production_prompt_path']).with_name('SC06_E04.md').read_text()
        image, pilot, ots = re.findall(r'\x60{3}text\n(.*?)\n\x60{3}', text, re.S)
        self.assertIn('Reference 2', image)
        self.assertEqual(ots.count('HARD CUT'), 1)
        c.update(internal_shot_count=3, intended_internal_cuts_ms='2400|4812')
        validate_clip(c, text, pilot, ASSETS, {'P01', 'P02'}, set(),
                      dict(zip(c['editorial_shot_ids'].split('|'), [(0, 4812), (4812, 8761)])))

    def test_sc03_variants(self):
        clips = [c for c in read(D / 'GENERATION_CLIPS.csv') if c['scene_id'] == 'SC03']
        shots = [s for s in read(D / 'SHOT_LIST.csv') if s['scene_id'] == 'SC03']
        for i, changes in [(2, dict(clip_id='RR_DG001_SC03_CL003')),
                           (3, dict(generation_duration_seconds='5')),
                           (10, dict(fallback_clip_ids='')),
                           (11, dict(master_image_id='PS-00R')),
                           (11, dict(fallback_clip_ids=''))]:
            with self.subTest(i=i, changes=changes), self.assertRaises(AssertionError):
                changed = clips.copy()
                changed[i] = dict(clips[i], **changes)
                validate_sc03(changed, shots)

    def test_sc03_after_shared_take(self):
        # The single CL011 covers two shots. Following prompts must stay aligned.
        for shot, motion in [(13, 'painted feature'), (14, 'jaw'), (15, 'roses'), (16, 'breath')]:
            path = Path(f'05_PRODUCTION_PROMPTS/SC03/RR_DG001_SC03_SH{shot}.md')
            video = path.read_text().split('```text')[-1]
            self.assertIn(motion, video)
            self.assertNotIn('HARD CUT', video)

    def test_experiment_g(self):
        c = next(r for r in read(D / 'GENERATION_CLIPS.csv') if r['clip_id'].endswith('SC03_CL011'))
        text = Path(c['production_prompt_path']).read_text()
        self.assertEqual([c[k] for k in ('production_mode', 'generation_duration_seconds',
                                         'editorial_duration_ms', 'trim_allowance_ms')], ['SS', '9', '8101', '899'])
        self.assertIn('2449–8101 ms', text)
        self.assertIn('frame berikut', text)
        self.assertEqual(len(c['fallback_clip_ids'].split('|')), 2)
        validate_clip(c, text, text.split('```text')[-1], {'P01', 'L01'}, {'P01'}, set(),
                      dict(zip(c['editorial_shot_ids'].split('|'), [(0, 2449), (2449, 8101)])))


if __name__ == '__main__':
    unittest.main()
