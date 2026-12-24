import React from 'react';

/**
 * TurnToSim: Lesson 4-5 (Turning). Click the next intersection and watch
 * get_desired_heading() and turn_to() work it out.
 *
 * The point it makes: the heading you need comes from WHERE the next
 * intersection is (x went up, so face East), and does not care which way the
 * robot faces now. How many turns it takes does. Students mix the two up
 * ("face East" vs "turn right"), so the compass shows both needles: red is
 * current_heading, green is desired_heading, and the red one steps clockwise
 * a quarter at a time until they match, exactly like the turn_to() loop.
 *
 * Course conventions: (x, y), (0, 0) bottom-left, North up the page.
 * Headings 0 N, 1 E, 2 S, 3 W, clockwise adds 1, (h + 1) % 4 wraps 3 to 0.
 * turn_to() only turns clockwise (East to North is three turns), on purpose.
 *
 *   <TurnToSim />
 */

const VIEW = {w: 680, h: 380};
const N = 4;
const SP = 80;
const X0 = 100;
const Y0 = 62;
const PAD = 30;
const CC = {x: 535, y: 118, r: 54}; // compass
const LETTERS = ['N', 'E', 'S', 'W'];
const NAMES = ['North', 'East', 'South', 'West'];
const T = {aim: 1.6, check: 0.55, turn: 0.7, update: 0.75, ret: 0.8, drive: 0.9, hand: 0.6};

export const XRP_INNER = `<rect x="-59" y="-80" width="8" height="40" fill="#C3C8CD" stroke="#5F666D" stroke-width="1.3"/> <rect x="51" y="-80" width="8" height="40" fill="#C3C8CD" stroke="#5F666D" stroke-width="1.3"/> <rect x="-59" y="-46" width="118" height="75" rx="8" fill="#D3D7DB" fill-opacity="0.92" stroke="#5F666D" stroke-width="1.5"/> <rect x="-50" y="-38" width="100" height="58" rx="4" fill="#E9ECEF" fill-opacity="0.85" stroke="#9AA1A8" stroke-width="0.8"/> <circle cx="-49" cy="-79" r="10" fill="#C3C8CD" stroke="#5F666D" stroke-width="1.3"/> <circle cx="49" cy="-79" r="10" fill="#C3C8CD" stroke="#5F666D" stroke-width="1.3"/> <circle cx="-49" cy="-79" r="4.5" fill="#F1EBDD" stroke="#8A7E62" stroke-width="0.8"/> <circle cx="49" cy="-79" r="4.5" fill="#F1EBDD" stroke="#8A7E62" stroke-width="0.8"/> <rect x="-56" y="-21" width="11" height="42" rx="3.5" fill="#2B2B2B"/> <rect x="45" y="-21" width="11" height="42" rx="3.5" fill="#2B2B2B"/> <line x1="-50.5" y1="-17" x2="-50.5" y2="17" stroke="#6C757D" stroke-width="1"/> <line x1="50.5" y1="-17" x2="50.5" y2="17" stroke="#6C757D" stroke-width="1"/> <rect x="-40" y="-30" width="6" height="12" rx="2" fill="#F05A28"/> <rect x="34" y="-30" width="6" height="12" rx="2" fill="#F05A28"/> <rect x="-24" y="-42" width="48" height="37" rx="2" fill="#D1182C"/> <rect x="-6" y="-41" width="12" height="35" rx="1" fill="#2B2B2B"/> <rect x="-26" y="22" width="15" height="13" rx="1.5" fill="#2B2B2B"/> <rect x="-34" y="24" width="8" height="26" rx="2" fill="#AEB4BA" stroke="#5F666D" stroke-width="1"/> <rect x="-16" y="-58" width="32" height="13" rx="2" fill="#AEB4BA" stroke="#5F666D" stroke-width="1"/> <rect x="-18" y="-65" width="36" height="8" rx="1.5" fill="#B5172A"/> <circle cx="-8" cy="-68" r="5.5" fill="#E4E7EA" stroke="#868E96" stroke-width="1"/> <circle cx="8" cy="-68" r="5.5" fill="#E4E7EA" stroke="#868E96" stroke-width="1"/> <circle cx="-6.5" cy="-60" r="4" fill="#FFD43B" stroke="#142D50" stroke-width="1.4"/> <circle cx="6.5" cy="-60" r="4" fill="#FFD43B" stroke="#142D50" stroke-width="1.4"/> <circle cx="0" cy="0" r="5" fill="#FFFFFF" stroke="#142D50" stroke-width="1.8"/> <circle cx="0" cy="0" r="1.8" fill="#142D50"/>`;

const px = ([x, y]) => [X0 + x * SP, Y0 + (N - 1 - y) * SP];
export const fmtPos = ([x, y]) => `(${x}, ${y})`;
export const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);

// get_desired_heading(), four plain comparisons as in Lesson 4-4
export function desiredHeading([x, y], [nx, ny]) {
  if (ny > y) return 0;
  if (nx > x) return 1;
  if (ny < y) return 2;
  return 3;
}
export function why([x, y], [nx, ny]) {
  if (ny > y) return 'y goes up';
  if (nx > x) return 'x goes up';
  if (ny < y) return 'y goes down';
  return 'x goes down';
}

export function useFrame(fn) {
  const fnRef = React.useRef(fn);
  fnRef.current = fn;
  React.useEffect(() => {
    let id;
    let last = null;
    const tick = (t) => {
      const dt = last === null ? 0 : Math.min(0.05, (t - last) / 1000);
      last = t;
      fnRef.current(dt);
      id = requestAnimationFrame(tick);
    };
    id = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(id);
  }, []);
}

const fresh = () => ({
  pos: [0, 0],
  heading: 0,
  angle: 0, // drawn angle in degrees, keeps growing so turns stay clockwise
  phase: 'idle', // idle | aim | check | turn | update | ret | drive | hand
  t: 0,
  target: null,
  desired: null,
  turns: 0,
  wrap: null, // e.g. "(3 + 1) % 4 = 0" just after an update
  trail: [[0, 0]],
});

export function TurnToSim() {
  const s = React.useRef(fresh()).current;
  const [, setN] = React.useState(0);
  const redraw = () => setN((n) => n + 1);
  const busy = s.phase !== 'idle';

  useFrame((dt) => {
    if (s.phase === 'idle') return;
    s.t += dt;
    const dur = T[s.phase];
    if (s.phase === 'turn' || s.phase === 'hand') s.angle = s.from + 90 * ease(Math.min(1, s.t / dur));
    if (s.t < dur) { redraw(); return; }
    s.t = 0;
    switch (s.phase) {
      case 'aim':
        s.phase = 'check';
        break;
      case 'check':
        s.phase = s.heading === s.desired ? 'ret' : 'turn';
        s.from = s.angle;
        break;
      case 'turn': {
        const old = s.heading;
        s.heading = (s.heading + 1) % 4;
        s.turns += 1;
        s.wrap = `(${old} + 1) % 4 = ${s.heading}`;
        s.phase = 'update';
        break;
      }
      case 'update':
        s.phase = 'check';
        break;
      case 'ret':
        s.phase = 'drive';
        s.start = s.pos;
        break;
      case 'drive':
        s.pos = s.target;
        s.trail = [...s.trail, s.target].slice(-12);
        s.target = null;
        s.desired = null;
        s.wrap = null;
        s.phase = 'idle';
        break;
      case 'hand':
        s.heading = (s.heading + 1) % 4;
        s.phase = 'idle';
        break;
      default:
        s.phase = 'idle';
    }
    redraw();
  });

  const go = (target) => {
    if (busy) return;
    s.target = target;
    s.desired = desiredHeading(s.pos, target);
    s.turns = 0;
    s.wrap = null;
    s.phase = 'aim';
    s.t = 0;
    redraw();
  };
  const byHand = () => {
    if (busy) return;
    s.from = s.angle;
    s.phase = 'hand';
    s.t = 0;
    s.turns = 0;
    s.wrap = null;
    redraw();
  };
  const startOver = () => {
    Object.assign(s, fresh());
    redraw();
  };

  // where the robot is drawn
  let [rx, ry] = px(s.pos);
  if (s.phase === 'drive') {
    const [ax, ay] = px(s.start);
    const [bx, by] = px(s.target);
    const k = ease(Math.min(1, s.t / T.drive));
    rx = ax + (bx - ax) * k;
    ry = ay + (by - ay) * k;
  }

  const [x, y] = s.pos;
  const neighbors = [[x, y + 1], [x + 1, y], [x, y - 1], [x - 1, y]]
    .filter(([a, b]) => a >= 0 && b >= 0 && a < N && b < N);

  const L = (N - 1) * SP;
  const needle = (deg, len) => {
    const r = (deg * Math.PI) / 180;
    return [CC.x + len * Math.sin(r), CC.y - len * Math.cos(r)];
  };
  const [cx1, cy1] = needle(s.angle, CC.r - 10);
  const [gx1, gy1] = s.desired === null ? [0, 0] : needle(s.desired * 90, CC.r - 10);

  // the two lines under the compass
  let line1 = 'Click the next intersection';
  let line2 = '';
  const D = s.desired;
  if (s.phase === 'aim') {
    line1 = `${why(s.pos, s.target)}: face ${NAMES[D]}`;
    line2 = `desired_heading is ${D} (${LETTERS[D]})`;
  } else if (s.phase === 'check' || s.phase === 'turn' || s.phase === 'update') {
    line1 = s.heading === D && s.phase !== 'turn' ? `Facing ${LETTERS[D]}` : `Facing ${LETTERS[s.heading]}, not ${LETTERS[D]}`;
    line2 = s.phase === 'turn' ? 'turn clockwise' : (s.wrap && s.phase === 'update' ? `${LETTERS[(s.heading + 3) % 4]} \u2192 ${LETTERS[s.heading]}` : '');
  } else if (s.phase === 'ret' || s.phase === 'drive') {
    line1 = s.turns === 0 ? `Already facing ${LETTERS[D]}` : `Facing ${LETTERS[D]}`;
    line2 = s.turns === 0 ? 'no turns' : `${s.turns} ${s.turns === 1 ? 'turn' : 'turns'}`;
  } else if (s.phase === 'hand') {
    line1 = 'Turned by hand';
  }

  // which outline line is running
  const on = {aim: 0, check: 2, turn: 3, update: 4, ret: 5, drive: 6}[s.phase];
  const code = [
    ['desired_heading = get_desired_heading(current_position, next_pos)', 0],
    ['current_heading = turn_to(current_heading, desired_heading)', 0],
    ['# while current_heading is not desired_heading:', 1],
    ['# fake_turn_clockwise()', 2],
    ['# current_heading goes up by 1, wrapping 3 back to 0', 2],
    ['# return current_heading', 1],
    ['fake_track_to_intersection()', 0],
  ];

  return (
    <figure className="sim turnSim">
      <div className="sim__stage">
        <svg viewBox={`0 0 ${VIEW.w} ${VIEW.h}`} className="sim__svg" role="img"
             aria-label="A 4 by 4 grid seen from above with the robot on an intersection and a compass beside it. Click a neighboring intersection: the green needle shows the heading the robot needs, worked out from which number in the position changed, and the red needle shows the way it faces now. The robot turns clockwise a quarter turn at a time, adding 1 to its heading and wrapping 3 back to 0, until the needles match, then drives there.">
          <defs>
            <g id="turnSimXRP" strokeLinejoin="round" dangerouslySetInnerHTML={{__html: XRP_INNER}} />
            <marker id="turnSimArrG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2E7D32" /></marker>
            <marker id="turnSimArrR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#D1182C" /></marker>
          </defs>
          <rect x="0" y="0" width={VIEW.w} height={VIEW.h} className="turnSim__bg" />

          {/* the grid */}
          <rect x={X0 - PAD} y={Y0 - PAD} width={L + 2 * PAD} height={L + 2 * PAD} rx="8" className="turnSim__board" />
          {Array.from({length: N}, (_, i) => (
            <g key={i}>
              <rect x={X0 + i * SP - 4.5} y={Y0 - PAD} width="9" height={L + 2 * PAD} className="turnSim__tape" />
              <rect x={X0 - PAD} y={Y0 + i * SP - 4.5} width={L + 2 * PAD} height="9" className="turnSim__tape" />
              <text x={X0 + i * SP} y={Y0 + L + PAD + 18} textAnchor="middle" className="turnSim__ax">{i}</text>
              <text x={X0 - PAD - 12} y={Y0 + (N - 1 - i) * SP + 4} textAnchor="end" className="turnSim__ax">{i}</text>
            </g>
          ))}
          <text x={X0 + L / 2} y={Y0 + L + PAD + 36} textAnchor="middle" className="turnSim__ax turnSim__axName">x &#8594;</text>
          <text x={X0 - PAD - 32} y={Y0 + L / 2} textAnchor="middle" className="turnSim__ax turnSim__axName"
                transform={`rotate(-90 ${X0 - PAD - 32} ${Y0 + L / 2})`}>y &#8594;</text>

          {/* where it has been */}
          {s.trail.length > 1 && (
            <polyline points={s.trail.map((p) => px(p).join(',')).join(' ')} className="turnSim__trail" />
          )}

          {/* the next intersection, and the ones you can click */}
          {s.target && (() => {
            const [tx, ty] = px(s.target);
            return (
              <g>
                <line x1={px(s.pos)[0]} y1={px(s.pos)[1]} x2={tx} y2={ty} className="turnSim__aim" markerEnd="url(#turnSimArrG)" />
                <circle cx={tx} cy={ty} r="13" className="turnSim__target" />
                <text x={tx} y={ty - 20} textAnchor="middle" className="turnSim__tag">{fmtPos(s.target)}</text>
              </g>
            );
          })()}
          {!busy && neighbors.map((n) => {
            const [nx, ny] = px(n);
            return (
              <g key={n.join()} className="turnSim__pick" role="button" tabIndex={0}
                 aria-label={`Drive to ${fmtPos(n)}`}
                 onClick={() => go(n)}
                 onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(n); } }}>
                <circle cx={nx} cy={ny} r="22" className="turnSim__hit" />
                <circle cx={nx} cy={ny} r="11" className="turnSim__ring" />
              </g>
            );
          })}

          {/* the robot: its axle sits on the intersection */}
          <g transform={`translate(${rx} ${ry}) rotate(${s.angle}) scale(0.4)`}>
            <use href="#turnSimXRP" />
          </g>

          {/* the compass: never turns, North is always up the page */}
          <circle cx={CC.x} cy={CC.y} r={CC.r} className="turnSim__dial" />
          {LETTERS.map((l, i) => {
            const [lx, ly] = needle(i * 90, CC.r + 17);
            return (
              <text key={l} x={lx} y={ly + 5} textAnchor="middle"
                    className={'turnSim__dir' + (i === D ? ' is-want' : '') + (i === s.heading && s.phase !== 'turn' && s.phase !== 'hand' ? ' is-now' : '')}>
                {l} {i}
              </text>
            );
          })}
          {D !== null && (
            <line x1={CC.x} y1={CC.y} x2={gx1} y2={gy1} className="turnSim__want" markerEnd="url(#turnSimArrG)" />
          )}
          <line x1={CC.x} y1={CC.y} x2={cx1} y2={cy1} className="turnSim__now" markerEnd="url(#turnSimArrR)" />
          <circle cx={CC.x} cy={CC.y} r="4" className="turnSim__hub" />

          <text x={CC.x} y={CC.y + CC.r + 58} textAnchor="middle" className="turnSim__msg">{line1}</text>
          <text x={CC.x} y={CC.y + CC.r + 82} textAnchor="middle" className="turnSim__msg2">{line2}</text>
          <g transform={`translate(${CC.x - 92} ${CC.y + CC.r + 118})`} className="turnSim__key">
            <line x1="0" y1="0" x2="22" y2="0" className="turnSim__now" />
            <text x="28" y="4">current_heading</text>
            <line x1="0" y1="20" x2="22" y2="20" className="turnSim__want" />
            <text x="28" y="24">desired_heading</text>
          </g>
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">current_heading</div>
          <div className="sim__dashValue">
            <span className={'sim__dashNum' + (s.phase === 'update' ? ' is-hot' : '')}>{s.heading}</span>
            <span className="sim__dashUnit">{NAMES[s.heading]}</span>
          </div>
          <div className="sim__dashTitle">desired_heading</div>
          <div className="sim__dashValue">
            <span className="sim__dashNum turnSim__green">{D === null ? '-' : D}</span>
            <span className="sim__dashUnit">{D === null ? '' : NAMES[D]}</span>
          </div>
          <div className="sim__dashTitle">Quarter turns</div>
          <div className="sim__dashValue">
            <span className="sim__dashNum">{s.turns}</span>
          </div>
        </div>
        <div className="sim__controls">
          <ol className="turnSim__code" aria-label="What runs for each move">
            {code.map(([text, indent], i) => (
              <li key={i} className={(i === on ? 'is-on ' : '') + `turnSim__in${indent}`}>{text}</li>
            ))}
          </ol>
          <div className="sim__buttons">
            <button type="button" className="sim__btn" onClick={byHand} disabled={busy}>&#8635; Turn it by hand</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={startOver}>Start over</button>
          </div>
        </div>
      </div>
    </figure>
  );
}

export default TurnToSim;
