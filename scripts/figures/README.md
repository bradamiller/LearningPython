# Figure generators

Python scripts that draw the course's SVG diagrams and SMIL animations. Each one
writes its SVG(s) into `scripts/figures/out/` (gitignored); nothing here writes into
`static/` directly.

## Running

```bash
cd scripts/figures
python3 m12tri.py              # one figure
for f in [a-z]*.py; do python3 "$f"; done   # everything (frames.py needs an argument)
python3 frames.py out/l2-triangle-tries.svg 0 2 4 6   # contact sheet of frames at those seconds -> out/frames.png (size read from the SVG)
```

Then copy the result to its place under `static/img/`. **If the file is already
deployed, give the new one a new name** and update the lesson's `src` — the browser
caches the old URL (CLAUDE.md §12).

## Shared modules

| File | What it is |
|---|---|
| `_paths.py` | `OUTDIR`, `REPO`, `ROBOT_SRC` (the `#pcXRP` robot symbol is lifted from `static/img/lesson-m2-09/park-turn-left-then-right.svg`) |
| `common.py` | grid helper `G`, `svg()` wrapper, shared `DEFS` and palette |
| `gridanim.py` | robot driving a grid path (Modules 3-5) |
| `floorrun.py`, `bounce.py`, `kpsim.py`, `sim.py` | floor/line simulations for Module 2 |
| `pathanim.py` | robot following an arbitrary path with timed captions; `E()` escapes text |
| `frames.py` | Playwright preview: renders an SVG at chosen times |

SMIL rules learned the hard way: the last `keyTimes` entry must be 1; anything visible
at t=0 needs an animate whose first keyTime is 0 with value 1; `<PlayFigure>` reads
`data-hold` (pause on the final pose) and `data-modes` (one button per timeline
segment) from the SVG root.

## Which script makes which file

"—" means the output is not used on the site (a draft or an alternative). Some
deployed copies carry an extra C2PA `<metadata>` block from delivery; otherwise
they match the generator byte for byte. **Known stale:** the deployed
`lesson-m2-09/sensor-ended-turn.svg` (680x590) was edited after
`m2_sensor_ended_turn.py` (680x560) — reconcile before regenerating it.

| Script | Output | Installed at |
|---|---|---|
| diffdrive.py | motors-curve-arrows.svg | — |
| diffdrive.py | motors-curve-drive.svg | /img/lesson-06/motors-curve-drive.svg |
| diffdrive.py | motors-pivot-arrows.svg | — |
| diffdrive.py | motors-pivot-drive.svg | /img/lesson-06/motors-pivot-drive.svg |
| diffdrive.py | motors-spin-arrows.svg | — |
| diffdrive.py | motors-spin-drive.svg | /img/lesson-06/motors-spin-drive.svg |
| diffdrive.py | motors-straight-arrows.svg | — |
| diffdrive.py | motors-straight-drive.svg | /img/lesson-06/motors-straight-drive.svg |
| b23.py, b24.py | bounce-run.svg | /img/lesson-m2-03/bounce-run.svg |
| b24.py | random-bounce-run.svg | /img/lesson-m2-04/random-bounce-run.svg |
| circles.py | arcade-circles.svg | /img/lesson-06/arcade-circles.svg |
| coords.py | naming-intersections.svg | — (removed from 4-1, 2026-11-08) |
| coords.py, f41.py, f43.py, f44.py, fmap.py, ftrace.py, ftrace2.py, g51.py, g52.py, g53.py, g55.py, g56.py, g59.py, g6.py, grings.py, m31.py, m32.py, m33.py, m34a.py, m34b.py, m3_grid_figures.py, m43.py, m44.py, m49.py, manhattan.py, phone.py, square.py, tuples.py | grid.svg | — |
| m4discuss.py | m4d-42-*.svg, m4d-44-*.svg (4-2 and 4-4 discussion grids) | /img/lesson-m4-discuss/ (pages and decks) |
| dictpic.py | word-dictionary.svg | /img/lesson-m5-02/word-dictionary.svg |
| edge.py | drive-to-line.svg | /img/lesson-m2-02/drive-to-line.svg |
| em.py | earth-moon-mission.svg | /img/lesson-06/earth-moon-mission.svg |
| f41.py | coordinates.svg | — (replaced in 4-1 by coordinate-axes.svg, 2026-11-08) |
| f41axes.py | coordinate-axes.svg | /img/lesson-m4-01/coordinate-axes.svg |
| f43.py | path-list.svg | — |
| f43alias.py | number-vs-list.svg | /img/lesson-m4-02/number-vs-list.svg (right panel lifted from the hand-made two-names-one-list.svg, no longer used, 2026-11-08) |
| f44.py, m44.py | four-loops.svg | /img/lesson-m4-03/four-loops-xy.svg |
| f44step.py | one-step.svg | /img/lesson-m4-03/one-step.svg |
| f44loops.py | appends-to-loops.svg | /img/lesson-m4-03/appends-to-loops.svg |
| f44skip.py | one-x-loop-runs.svg | /img/lesson-m4-03/one-x-loop-runs.svg |
| f45promises.py | three-promises.svg | no longer used (removed 2026-11-10) |
| f47.py | headings.svg | /img/lesson-m4-05/headings-xy.svg |
| f47.py | short-way.svg | — |
| fharness.py | test-harness.svg | — |
| first.py | first-drive.svg | /img/lesson-08/first-drive.svg |
| fmap.py | delivery-overview.svg | /img/lesson-m4-00/delivery-stops-xy.svg (five DELIVERY_STOPS, 2026-11-15) |
| fmap.py | delivery-run.svg | /img/lesson-m4-07/delivery-run-xy.svg |
| fmap.py | told-not-remembered.svg | no longer used (was /img/lesson-m4-04/told-not-remembered-xy.svg, dropped 2026-11-10) |
| fdecomp.py | decomposition.svg, decomposition-1..4.svg | /img/lesson-m4-05/decomposition.svg (page, a `<TreeFigure>` that opens a level per click); scripts/slides/decks/m4/fig/l05-decomp-1..4.svg (deck, one slide per level) |
| fproblem.py | drive-to-destination.svg | /img/lesson-m4-00/drive-to-destination.svg |
| fplan.py | plan-then-drive-points.svg | /img/lesson-m4-00/plan-then-drive-points.svg |
| fpose.py | pose.svg | /img/lesson-m4-06/pose.svg (deck copy: scripts/slides/decks/m4/fig/l06-pose.svg) |
| fpipe.py | two-halves.svg | — |
| fraise.py, fraise2.py | raise.svg | — |
| fraise2.py | raise-spin.svg | — |
| fshort.py | turn-shortcut.svg | /img/lesson-m4-06/turn-shortcut-xy.svg |
| ftrace.py | drive-path-trace.svg | — |
| ftrace2.py | drive-path-loop.svg | /img/lesson-m4-06/drive-path-loop-xy.svg |
| g50.py | blocked-route.svg | /img/lesson-m5-00/blocked-route-xy-v2.svg (static; the page now shows g50anim's animation, the 5-0 deck the older blocked-route-xy.svg) |
| g50anim.py | obstacle-two-planners-v2.svg | /img/lesson-m5-00/obstacle-two-planners-v2.svg (5-0 page, two-button PlayFigure) |
| g50planners.py | planner-and-driver-v2.svg | /img/lesson-m5-00/planner-and-driver-v2.svg (page and the 5-0 deck) |
| g51.py | detour.svg | /img/lesson-m5-01/detour-xy.svg |
| g51.py | graph-3x3.svg | /img/lesson-m5-01/graph-3x3-sides-xy.svg |
| g51.py | graph-blocked.svg | /img/lesson-m5-01/graph-blocked-xy.svg |
| g51discover.py | trap-map-xy.svg | /img/lesson-m5-01/trap-map-xy.svg |
| g51discover.py | trap-map-route-xy.svg | /img/lesson-m5-01/trap-map-route-xy.svg |
| g51discover.py | trap-map-numbered-xy.svg | /img/lesson-m5-01/trap-map-numbered-xy.svg |
| g51discover.py | trap-map-walk-xy.svg | /img/lesson-m5-01/trap-map-walk-xy.svg |
| g51discover.py | compare-grids-xy.svg | /img/lesson-m5-01/compare-grids-xy.svg |
| g51discover.py | compare-grids-diff-xy.svg | /img/lesson-m5-01/compare-grids-diff-xy.svg |
| g51discover.py | sticky-line.svg | /img/lesson-m5-01/sticky-line.svg |
| g51discover.py | front-vs-back-xy.svg | /img/lesson-m5-01/front-vs-back-xy.svg |
| g51discover.py | challenge-cards-xy.svg | /img/lesson-m5-01/challenge-cards-xy.svg |
| g52.py | bounds-checks-caps.svg | /img/lesson-m5-02/bounds-checks-caps-xy.svg |
| g52.py | graph-dict.svg | /img/lesson-m5-02/graph-dict-xy.svg |
| g53.py | bfs-ripple.svg | /img/lesson-m5-03/bfs-ripple-xy.svg |
| g53steps.py | bfs-steps.svg | /img/lesson-m5-03/bfs-steps-xy.svg (StepFigure, one sentence per step; the deck still uses bfs-ripple) |
| g53.py | wall-problem.svg | /img/lesson-m5-03/wall-problem-xy.svg |
| g54.py | append-vs-assign.svg | — |
| g54.py | blocked-list-3.svg | /img/lesson-m5-04/blocked-list-3.svg (Lesson 5-2) |
| g55.py | bfs-vs-dfs-downhill.svg | /img/lesson-m5-05/bfs-vs-dfs-downhill-xy.svg |
| g55.py | code-pencil.svg | — |
| g56.py | path-properties.svg | /img/lesson-m5-06/path-properties-xy.svg |
| g56.py | planner-slot.svg | — |
| g57.py | rangefinder-ahead.svg | /img/lesson-m5-07/rangefinder-ahead-xy-v2.svg |
| g58.py | run1-run2.svg | /img/lesson-m5-08/run1-run2-xy-v2.svg |
| g58.py | until-arrive.svg | — |
| g59.py | capstone-thread.svg | /img/lesson-m5-09/capstone-thread-xy-v2.svg |
| g6.py | break-even.svg | /img/lesson-m6-01/break-even-xy.svg |
| g6.py | closest-vs-oldest.svg | /img/lesson-m6-03/closest-vs-oldest-2.svg |
| g6.py | cost-grid.svg | /img/lesson-m6-03/cost-grid-3.svg |
| g6.py | cost-to-seconds.svg | /img/lesson-m6-04/cost-to-seconds.svg |
| g6.py | floor-vs-graph.svg | /img/lesson-m6-01/floor-vs-graph-xy.svg |
| g6.py | path-cost.svg | /img/lesson-m6-02/path-cost.svg |
| g6.py | slow-road.svg | /img/lesson-m6-00/slow-road-xy.svg |
| g6.py | three-planners.svg | /img/lesson-m6-05/three-planners.svg |
| grings.py | bfs-wave-from-d.svg | /img/lesson-m5-03/bfs-wave-from-d-xy.svg |
| hill.py | effort-vs-speed-hill.svg | /img/lesson-06/effort-vs-speed-on-a-hill.svg |
| kpanim.py | kp-tuning-v2.svg | /img/lesson-m2-05/kp-tuning-v2.svg |
| m12.py | square-goal.svg | /img/lesson-02/square-goal.svg |
| m12steps.py | l2-step1.svg | /img/lesson-02/l2-step1.svg |
| m12steps.py | l2-step2.svg | /img/lesson-02/l2-step2.svg |
| m12steps.py | l2-step3.svg | /img/lesson-02/l2-step3.svg |
| m12tri.py | l2-triangle-tries.svg | /img/lesson-02/l2-triangle-tries.svg |
| m12tri.py | l2-triangle-closes.svg | /img/lesson-02/l2-triangle-closes.svg |
| m2_error_sign.py | error-sign.svg | — |
| m2_four_positions.py | four-positions.svg | — |
| m2_sensor_ended_turn.py | sensor-ended-turn.svg | — |
| m31.py | m3-reach-and-turn.svg | /img/lesson-m3-01/reach-and-turn.svg |
| m32.py | m3-drive-run.svg | /img/lesson-m3-02/drive-run.svg |
| m33.py | m3-l-and-plan.svg | /img/lesson-m3-03/l-and-plan.svg |
| m34a.py | m3-square-buildup.svg | /img/lesson-m3-04/square-buildup.svg |
| m34b.py | m3-extensions.svg | /img/lesson-m3-04/extensions.svg |
| m3_grid_figures.py | l-path.svg | /img/lesson-m3-03/l-path-xy.svg |
| m3_grid_figures.py | square-path.svg | /img/lesson-m3-04/square-path-xy.svg |
| m3_second_track.py | second-track.svg | — |
| m43.py | build-path.svg | /img/lesson-m4-02/build-path.svg |
| m44.py | four-loops-run.svg | /img/lesson-m4-03/four-loops-run.svg |
| m49.py | delivery-drive.svg | /img/lesson-m4-07/delivery-drive.svg |
| m4drive.py | drive-path-steps.svg | /img/lesson-m4-04/drive-path-steps.svg (a `<StepFigure>`) |
| m4drive.py | turn-to-steps.svg | /img/lesson-m4-05/turn-to-steps.svg (a `<StepFigure>`) |
| manhattan.py | manhattan-grid.svg | /img/lesson-m4-00/manhattan-grid.svg |
| manhattan.py | manhattan-xy.svg | /img/lesson-m4-00/manhattan-xy.svg |
| mission.py | final-project-mission.svg | — |
| phone.py | phone-route.svg | /img/lesson-m5-01/phone-route.svg |
| pond.py | pond-ripples.svg (PlayFigure, "Drop the stone") | /img/lesson-m5-01/pond-ripples.svg (5-1 page and deck) |
| square.py | square-run.svg | — |
| toolkit.py | toolkit-by-hand.svg | /img/lesson-m2-07/toolkit-by-hand.svg |
| tuples.py | tuple-on-grid.svg | — (removed from 4-1, 2026-11-08) |
| m28track.py | track-to-cross.svg | /img/lesson-m2-08/track-to-cross.svg |
| m21slide.py | slide-across-tape.svg | /img/lesson-m2-01/slide-across-tape.svg |
| m110nest.py | nest-two-squares.svg | /img/lesson-10/nest-two-squares.svg |
| m15poly.py | polygon-calls.svg | /img/lesson-05/polygon-calls.svg |
| m17map.py | course-map.svg | /img/lesson-07/course-map.svg |
| m13copy.py | copy-paste-vs-function.svg | /img/lesson-03/copy-paste-vs-function.svg |
| fanout.py | fanout-bfs.svg | /img/lesson-m5-03/fanout-bfs-wave.svg |
| fanout.py | fanout-bfs-vs-dijkstra-3.svg | /img/lesson-m6-03/fanout-bfs-vs-dijkstra-3.svg |
| g52downhill.py | bfs-worksheet-steps.svg | /img/lesson-m5-03/bfs-worksheet-steps-xy.svg (StepFigure, 880 wide: wave from D with the worksheet's steps beside it, the step being done bold and highlighted, then the walk downhill; the 5-2 deck shows one slide per step) |
| g55.py | code-pencil-downhill.svg | /img/lesson-m5-05/code-pencil-downhill.svg |

The 5-1 discovery printables (trap map, compare grids, challenge cards, each with a key)
are made by `scripts/printables/lesson_5_1_discovery_printables.py` from the same grid data as
`g51discover.py`, into `static/printables/lesson-5-1-*.pdf`.
