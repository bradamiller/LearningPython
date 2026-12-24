/* Stills for the slides of Lessons 4-4 to 4-6. See lib.js. */
const S = require('./lib.js');

const LEG1 = [[1, 0], [2, 0], [2, 1], [2, 2], [2, 3]];

// 4-4: the path to discuss, then the same path driven
S.grid('s4-4-path.svg', 'PlanSim', {}, {plan: LEG1, phase: 'drive'},
  {desc: 'The robot at (0, 0) facing North, with a planned path: (1, 0), (2, 0), (2, 1), (2, 2), (2, 3).'});
S.grid('s4-4-path-at-1-0.svg', 'PlanSim', {}, {plan: LEG1, phase: 'drive', at: 1, pos: [1, 0], angle: 90},
  {desc: 'The robot at (1, 0) facing East, with the rest of the path ahead.'});
S.grid('s4-4-path-at-2-0.svg', 'PlanSim', {}, {plan: LEG1, phase: 'drive', at: 2, pos: [2, 0], angle: 90},
  {desc: 'The robot at (2, 0) facing East. The path goes North from here.'});
// 4-4: which heading?
S.grid('s4-4-heading.svg', 'HeadingSim', {}, {},
  {desc: 'The robot at (1, 1) facing West, with the four intersections next to it ringed.'});
// 4-4: the second delivery with the pretend turn
S.grid('s4-4-delivery-2.svg', 'DeliverySim', {stub: true}, {done: 33},
  {w: 380, side: 440, shell: 15, size: 16, desc: 'The second delivery, from (2, 3) to (1, 0), beside its printed lines.'});

// 4-5: turning, before the first click and after turning by hand
const turn = {pos: [0, 0], heading: 0, angle: 0, phase: 'idle', t: 0, target: null, desired: null, turns: 0, wrap: null, trail: [[0, 0]]};
S.plain('s4-5-turns-start.svg', 'TurnToSim', {}, {ref: [turn]},
  {desc: 'The robot at (0, 0) facing North, beside a compass.'});
S.plain('s4-5-by-hand.svg', 'TurnToSim', {}, {ref: [{...turn, heading: 1, angle: 90, phase: 'ret', target: [1, 0], desired: 1}]},
  {desc: 'The robot was turned to face East first. Going to (1, 0) now takes no turns.',
    // cairosvg draws the label's white outline over the letters, so leave it out
    edit: (svg) => svg.replace(/class="turnSim__tag"/g, 'class="turnSim__tag" style="stroke:none"')});
S.grid('s4-5-delivery-2.svg', 'DeliverySim', {}, {done: 34},
  {w: 380, side: 440, shell: 17, size: 15, desc: 'The second delivery with real turns: six lines say turning clockwise.'});

// 4-6: what comes next?
S.grid('s4-6-next.svg', 'DeliverySim', {}, {done: 8},
  {w: 380, side: 440, shell: 8, size: 16, desc: 'The robot at (2, 0) facing East. The last printed line says it is moving to (2, 1), heading N.'});
S.grid('s4-6-next-answer.svg', 'DeliverySim', {}, {done: 12},
  {w: 380, side: 440, shell: 8, size: 16, desc: 'The robot turned clockwise three times and drove to (2, 1).'});
