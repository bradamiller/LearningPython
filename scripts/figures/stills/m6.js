/* Slide stills for Module 6. node scripts/figures/stills/m6.js, then copy the ones
   the decks use into scripts/slides/decks/m6/fig/ */
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');
const {waveSteps} = S.part('waveCore.js');

const read = (f) => fs.readFileSync(path.join(S.OUT, f), 'utf8').trim();
// A slide can't be clicked, so the page's click targets go. noBots leaves only the routes.
const strip = (s) => s.replace(/<g class="turnSim__pick"[\s\S]*?<\/g>/g, '');
// The two routes, brighter than on the page, drawn under S and D and a little apart.
const routes = (s) => {
  const lines = strip(s).match(/<polyline [^>]*waveSim__race[^>]*>(<\/polyline>)?/g);
  const rest = lines.reduce((t, l) => t.replace(l, ''), strip(s));
  const at = rest.search(/<g><circle [^>]*gridSim__mark/);
  const apart = lines.map((l, i) => l.replace('<polyline ', `<polyline transform="translate(${i ? 5 : -5} 0)" style="opacity:1;stroke-width:7" `)).join('');
  return rest.slice(0, at) + apart + rest.slice(at);
};
const noBots = (s) => routes(s).replace(/<g transform="translate\([^)]*\)"><circle r="15"[\s\S]*?<\/g>/g, '');
// Several stills in a row, each with a heading and lines of text under it
function row(file, parts, {w = 400, gap = 40, foot = 0, desc = ''} = {}) {
  let body = '';
  let H = 0;
  parts.forEach(([f, head, lines = []], i) => {
    const x = i * (w + gap);
    const [b, h] = S.place(read(f), x, 44, w);
    body += S.words(x + w / 2, 28, head, {size: 25, anchor: 'middle'}) + b;
    lines.forEach((l, k) => { body += S.words(x + w / 2, 44 + h + 34 + k * 34, l, {size: 24, anchor: 'middle'}); });
    H = Math.max(H, 44 + h + foot);
  });
  S.save(file, parts.length * w + (parts.length - 1) * gap, H, body, desc);
}

/* ---------- 6-0, 6-1, 6-4: the race ---------- */
const race = (file, props, w, t, desc, edit = routes) => S.plain(file, 'RaceSim', props, {ref: [{w, t, run: false}]}, {w: 420, desc, edit});
race('s6-0-race-start.svg', {}, 5, 0, 'Robots A and B at S, (0, 0). D is (0, 3). The road from (0, 1) to (0, 2) winds back and forth.');
race('s6-0-road.svg', {}, 5, 0, 'S is (0, 0) and D is (0, 3). The road from (0, 1) to (0, 2) winds back and forth.', (s) => noBots(s));
race('s6-0-race-end.svg', {}, 5, 5, 'After 5 blocks of time, Robot B is at D. Robot A is still on the winding road.');
race('s6-1-routes.svg', {}, 5, 7, 'Route A goes straight up through the slow segment. Route B goes around through x = 1.', noBots);
race('s6-1-tie.svg', {}, 3, 4, 'The slow segment has a weight of 3. After 4 blocks of time, both robots are one block from D.');
race('s6-4-race-start.svg', {planners: true, slider: true}, 5, 0, 'The BFS robot and the Dijkstra robot at S.');
race('s6-4-race-end.svg', {planners: true, slider: true}, 5, 5, 'With a weight of 5, the Dijkstra robot is at D and the BFS robot is still on the winding road.');

/* ---------- 6-2: the cost of a route ---------- */
const cost = (file, name, p, desc) => S.plain(file, 'CostSim', {}, {ref: [{name, path: p}]}, {w: 420, desc, edit: strip});
const TRIPS = [
  ['One slow road', [[1, 0], [1, 1], [1, 2], [0, 2], [0, 3]]],
  ['The way back', [[0, 2], [1, 2], [1, 1], [1, 0], [0, 0]]],
  ['Two slow roads', [[1, 0], [1, 1], [2, 1], [3, 1], [3, 0]]],
];
TRIPS.forEach(([n, p], i) => {
  cost(`s6-2-trip${i + 1}.svg`, n, [], `${n}: the trip from S to D.`);
  cost(`s6-2-trip${i + 1}-best.svg`, n, p, `${n}: a route that costs 5.`);
});
row('s6-2-trips.svg', TRIPS.map(([n], i) => [`s6-2-trip${i + 1}.svg`, n]), {desc: 'Three trips. One slow road: S (0, 0), D (0, 3), and the road from (0, 1) to (0, 2) costs 5. The way back: the same grid, from (0, 3) to (0, 0). Two slow roads: S (0, 0), D (3, 0); (1, 0) to (2, 0) costs 5 and (2, 0) to (2, 1) costs 4.'});
row('s6-2-trips-best.svg', TRIPS.map(([n], i) => [`s6-2-trip${i + 1}-best.svg`, n, ['1 + 1 + 1 + 1 + 1 = 5']]), {foot: 44, desc: 'A route for each trip that goes around the slow roads and costs 5.'});

/* ---------- 6-3: BFS's rules and Dijkstra's ---------- */
const slow = [[[0, 1], [0, 2], 5]];
const steps = (take, costs) => waveSteps({start: [0, 0], dest: [0, 3], take, costs, slow, stop: true}).filter((e) => e.kind !== 'end' || e.none);
function wave(file, take, costs, i, desc) {
  const all = steps(take, costs);
  const n = i === 'end' ? all.length - 1 : i;
  const e = all[n] || {};
  if (e.kind) console.log(file, n, e.kind, JSON.stringify(e.current || e.at), JSON.stringify(e.numbers));
  S.plain(file, 'StepSim', {choose: 'cost'}, {ref: [{name: 'One slow road', blocked: [], take, costs, i: n, run: false, t: 0}]}, {w: 420, desc, edit: strip});
}
wave('s6-3-start.svg', 'front', false, -1, 'S is (0, 0) and D is (0, 3). The road from (0, 1) to (0, 2) is slow.');
wave('s6-3-bfs.svg', 'front', false, 'end', 'The oldest, counting steps: the path goes straight up the slow road.');
wave('s6-3-six.svg', 'front', true, 6, 'The oldest, counting costs: (0, 1) gets a 6 from the slow road.');
wave('s6-3-seven.svg', 'front', true, 12, '(0, 1) got its turn while it still had a 6, and gave (0, 0) a 7.');
wave('s6-3-four.svg', 'front', true, 18, '(1, 1) then gives (0, 1) a 4. (0, 0) still has its 7.');
wave('s6-3-stuck.svg', 'front', true, 'end', 'The oldest, counting costs: S is a 7, its neighbors are 4 and 4, and the walk is stuck.');
wave('s6-3-dijkstra.svg', 'closest', true, 'end', 'The closest, counting costs: the path goes around, and costs 5.');
wave('s6-3-numbers.svg', 'closest', true, 25, 'The costs, when S is crossed out. (0, 1) is a 4.');
row('s6-3-three-ends.svg', [['s6-3-bfs.svg', 'the oldest + steps', ['Cost 7']], ['s6-3-stuck.svg', 'the oldest + costs', ['Stuck']], ['s6-3-dijkstra.svg', 'the closest + costs', ['Cost 5']]], {foot: 44, desc: 'Three of the four combinations. The oldest and steps: cost 7. The oldest and costs: stuck. The closest and costs: cost 5.'});
row('s6-3-what-went-wrong.svg', [['s6-3-six.svg', '(0, 1) gets a 6'], ['s6-3-seven.svg', 'its turn: (0, 0) gets a 7'], ['s6-3-four.svg', 'later, (0, 1) gets a 4']], {desc: 'The oldest, counting costs, at three moments. (0, 1) gets a 6. It has its turn, and gives (0, 0) a 7. Later (0, 1) gets a 4.'});
