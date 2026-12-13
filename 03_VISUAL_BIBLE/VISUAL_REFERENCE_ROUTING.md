# RR_DG001 — VISUAL REFERENCE ROUTING / G3

## 1. Purpose

This document defines how references should be routed in later production, based on RRCH V1.0 and the practical constraints already learned from prior production work.

## 2. Core routing rules

1. **Character master first.** Every main character is established through a single approved 9:16 master portrait before scene generation.
2. **Scene generation uses only necessary references.** Do not flood prompts with too many references.
3. **For single-character scene images:**
   - Ref 1 = approved character master
   - Ref 2 = optional face-free room or prop plate
4. **For two-character scene images:**
   - Ref 1 = approved master of character A
   - Ref 2 = approved master of character B
   - room and lighting continuity described in prompt text
5. **For insert / environment shots:**
   - use approved prop or environment reference only
6. **For portrait inserts:**
   - use approved portrait state image as the primary authority
7. **For motion generation:**
   - active image is the exact opening frame
   - do not assume additional reference slots unless verified on platform

## 3. Asset hierarchy for this project

| Priority | Asset type | Use |
|---|---|---|
| 1 | character masters | identity and style authority |
| 2 | portrait master states | recurring symbolic asset |
| 3 | environment masters | location geometry, mood, lighting |
| 4 | prop inserts | recurring object identity |
| 5 | full-body supplementary character references | only if later required |

## 4. Suggested generation sequence

### Phase 1 — identity lock
1. P01 Dorian master
2. P02 Basil master
3. P03 Henry master
4. P04 Sibyl master
5. P05 James master
6. P06 Alan master
7. P07 Hetty master and the separate P08 servant master for SC09

### Phase 2 — narrative symbol lock
8. PS-00 portrait
9. PS-01 portrait
10. PS-02 portrait
11. PS-03 portrait
12. PS-04 portrait
13. PS-00R uses the exact approved PS-00 artwork, cropped or composited in the editor

### Phase 3 — environment lock
14. L01 Basil studio
15. L03 theatre
16. L04 hidden schoolroom
17. L05 Dorian residence interior
18. L06 foggy London street
19. L08 country estate
20. L09 countryside memory
21. L02 drawing room. Use L05 for the Alan confrontation.

## 5. Continuity cautions

- Do not use corrupted portrait images as facial identity references for living Dorian.
- Do not use room masters containing visible humans as the room plate for single-character shots.
- Avoid building crowd scenes early; use editorial implication first.
- Keep the portrait frame stable by using the approved PS-00 image as a visual continuity authority when designing later states, if the platform supports that workflow.

## 6. Voice-to-visual rhythm note

Sadaltager's approved narration is calm, articulate and restrained. Visual pacing should respect that delivery:
- avoid frantic cutting in shot planning
- give images enough stillness for literary narration
- emphasize expression, objects and symbolic transitions over hyperactive action
