/**
 * The model behind <WallStopSim /> (a proportional stop at a wall).
 *
 * The robot runs this loop, one pass every LOOP seconds:
 *
 *   distance = rangefinder.distance()
 *   error = distance - SETPOINT
 *   effort = KP * error
 *   drivetrain.set_effort(effort, effort)
 *
 * Estimates, not measurements: top speed 55 cm/s at effort 1 (the same as the
 * line-following model), the wheels take about 0.15 s to reach a new effort,
 * one pass of the loop takes about 0.05 s (the rangefinder is the slow part),
 * and an effort smaller than 0.1 doesn't move the robot.
 */
export const WS = {
  setpoint: 20, // cm
  start: 100, // cm from the wall to the rangefinder
  top: 55, // cm/s at effort 1
  lag: 0.15, // s
  loop: 0.05, // s per pass of the loop
  dead: 0.1, // smallest effort that moves the robot
};

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

export function freshWall() {
  return {t: 0, d: WS.start, v: 0, distance: null, error: null, effort: null, motor: 0,
    line: 0, passes: 0, hist: [], flips: 0, lastSign: 0, still: 0, done: false, crashed: false, timeout: false};
}

// The wheels keep doing what the last set_effort() said while the loop runs.
export function physics(w, dt) {
  const e = Math.abs(w.motor) < WS.dead ? 0 : w.motor;
  w.v += ((WS.top * e - w.v) * dt) / WS.lag;
  w.d -= w.v * dt;
  w.t += dt;
  if (w.d <= 1) { w.d = 1; w.v = 0; w.crashed = true; w.done = true; }
  w.still = e === 0 && Math.abs(w.v) < 0.3 ? w.still + dt : 0;
  if (w.still > 0.6) w.done = true;
  if (w.t > 20) { w.done = true; w.timeout = true; }
}

// Runs one line of the loop body (1 to 4) and moves the robot for a quarter of a pass.
export function runLine(w, kp) {
  const line = w.line % 4 + 1;
  w.line = line;
  if (line === 1) w.distance = w.d;
  if (line === 2) w.error = w.distance - WS.setpoint;
  if (line === 3) w.effort = kp * w.error;
  if (line === 4) {
    w.motor = clamp(w.effort, -1, 1);
    const s = Math.abs(w.motor) < WS.dead ? 0 : Math.sign(w.motor);
    if (s && s !== w.lastSign) { if (w.lastSign) w.flips += 1; w.lastSign = s; }
    w.passes += 1;
    w.hist.push(w.d);
    if (w.hist.length > 240) w.hist.shift();
  }
  const n = 10;
  for (let k = 0; k < n && !w.done; k++) physics(w, WS.loop / 4 / n);
}

export function verdict(w) {
  const short = w.d - WS.setpoint;
  if (w.crashed) return {ok: false, text: 'Hit the wall.'};
  if (w.timeout) return {ok: false, text: 'Still rocking back and forth after 20 seconds.'};
  if (w.done && w.flips >= 3) return {ok: false, text: 'Rocked back and forth before it settled.'};
  if (w.done && w.flips >= 1) return {ok: true, text: 'Went past the setpoint, backed up, then stopped.'};
  if (w.done && short > 2) return {ok: false, text: `Stopped ${short.toFixed(0)} cm short: the effort got too small to move the robot.`};
  if (w.done) return {ok: true, text: 'Slowed down and stopped at the setpoint.'};
  if (w.passes > 0 && w.flips >= 3) return {ok: false, text: 'Rocking back and forth past the setpoint.'};
  return null;
}
