/**
 * The robot model behind the line-following animations in Lessons 2-5 and 2-6.
 * Plain JavaScript with no React, so it can be tested on its own with node.
 *
 * Adapted from the XRP Nano course's lineFollowCore.js, with the XRP's own
 * sizes and this course's signs:
 *   one sensor:  error = SETPOINT - left    arcade(BASE_EFFORT, -correction)
 *   two sensors: error = left - right        arcade(BASE_EFFORT, correction)
 *
 * Everything is in cm and seconds. The robot's position is the middle of its
 * axle, heading h in radians: 0 = right on screen, positive = counterclockwise
 * (screen y grows down, so y -= v sin h).
 *
 * Sizes come from the course's top-down XRP drawing (#pcXRP in
 * static/img/lesson-m2-09/park-turn-left-then-right.svg): the sensors 8.75 cm
 * ahead of the axle and 1.9 cm apart, so with the line centered each sensor
 * sits on one edge of 3/4 in tape and reads 0.5. Top speed and motor lag are
 * estimates, tuned so KP 0.2, 0.5 and 1.0 drift off, hold, and weave, as
 * Lesson 2-5 says they do.
 */

export const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

export const LS = {
  tapeCm: 1.9, // 3/4 in electrical tape
  spot: 0.35, // cm: how wide a patch each sensor sees (estimate)
  white: 0.2,
  black: 0.8,
  aheadOfAxle: 8.75, // cm, sensors ahead of the center of rotation
  gapCm: 1.9, // cm between the two sensors
};

// The drawing's units: 60 units = 8.75 cm.
export const XRP_UNIT_CM = 8.75 / 60;

// How dark a sensor reads at distCm from the middle of a line halfWidthCm wide:
// how much of its patch is over the tape, softened at the edges.
export function lineValue(distCm, halfWidthCm) {
  const cover = clamp((halfWidthCm + LS.spot - Math.abs(distCm)) / (2 * LS.spot), 0, 1);
  return LS.white + (LS.black - LS.white) * cover;
}

// The setpoint: halfway between white and black, where a sensor sits on the edge.
export const SETPOINT = (LS.white + LS.black) / 2;

export const DRIVE = {
  trackCm: 15.5, // wheel to wheel, XRPLib's default
  topSpeed: 55, // cm/s at effort 1 (estimate)
  lag: 0.15, // s: how long the wheels take to reach a new effort (estimate)
  delay: 0.03, // s: from reading the sensors to the motors acting on it (estimate)
  loopHz: 100, // time.sleep(0.01) in the loop
};

// XRPLib's arcade(): left = straight - turn, right = straight + turn, both
// scaled so the faster wheel gets the larger of straight and turn.
export function arcade(straight, turn) {
  const sum = Math.abs(straight) + Math.abs(turn);
  if (sum === 0) return [0, 0];
  const s = Math.max(Math.abs(straight), Math.abs(turn)) / sum;
  return [(straight - turn) * s, (straight + turn) * s];
}

/* ---------- the track: a taped circle, driven clockwise on screen ---------- */

export const CIRCLE = {cx: 40, cy: 40, r: 30};
export const TRACK_SIZE = {w: 80, h: 80};
export const TRACK_LENGTH = 2 * Math.PI * CIRCLE.r;

// Distance (cm) from a point to the middle of the tape.
export function distToTrack(x, y) {
  return Math.abs(Math.hypot(x - CIRCLE.cx, y - CIRCLE.cy) - CIRCLE.r);
}

// Where each line sensor looks down, for a robot at (x, y, h).
export function sensorPoints(w) {
  const ahead = LS.aheadOfAxle;
  const side = LS.gapCm / 2;
  const c = Math.cos(w.h);
  const s = Math.sin(w.h);
  // forward is (c, -s) on screen; the robot's left is (-s, -c)
  return {
    left: {x: w.x + ahead * c - side * s, y: w.y - ahead * s - side * c},
    right: {x: w.x + ahead * c + side * s, y: w.y - ahead * s + side * c},
  };
}

export function readSensors(w) {
  const p = sensorPoints(w);
  return {
    left: lineValue(distToTrack(p.left.x, p.left.y), LS.tapeCm / 2),
    right: lineValue(distToTrack(p.right.x, p.right.y), LS.tapeCm / 2),
  };
}

/* ---------- the program ---------- */

// The course's two followers. turn is what goes into arcade().
export function controller(mode, reading, kp) {
  if (mode === 'one') {
    const error = SETPOINT - reading.left;
    const correction = error * kp;
    return {error, correction, turn: -correction};
  }
  const error = reading.left - reading.right;
  const correction = error * kp;
  return {error, correction, turn: correction};
}

// A robot at the bottom of the circle, heading left (clockwise on screen).
// Facing left, the robot's left is down the screen, the outside of the circle.
// The sensors are as far apart as the tape is wide, so with the axle's middle
// over the middle of the tape: one sensor: the left sensor sits on the line's
// outside edge; two sensors: one on each edge. Same pose for both.
export function startPose() {
  const {cx, cy, r} = CIRCLE;
  return {x: cx + LS.aheadOfAxle, y: cy + r, h: Math.PI};
}

export function newRobot() {
  const p = startPose();
  const w = {
    x: p.x, y: p.y, h: p.h, vl: 0, vr: 0, el: 0, er: 0, t: 0, nextLoop: 0, queue: [],
    error: 0, correction: 0, turn: 0, reading: {left: LS.white, right: LS.white},
    whiteTime: 0, lost: false, dist: 0,
  };
  w.reading = readSensors(w);
  return w;
}

// Move the robot dt seconds. The program runs at DRIVE.loopHz; between runs
// the wheels keep the last efforts and catch up to them with a short lag.
export function step(w, dt, {mode, kp, straight}) {
  if (w.lost) return w;
  w.t += dt;
  if (w.t >= w.nextLoop) {
    w.nextLoop = w.t + 1 / DRIVE.loopHz;
    w.reading = readSensors(w);
    const c = controller(mode, w.reading, kp);
    w.error = c.error;
    w.correction = c.correction;
    w.turn = c.turn;
    const [l, r] = arcade(straight, c.turn);
    w.queue.push({at: w.t + DRIVE.delay, l, r});
  }
  while (w.queue.length && w.queue[0].at <= w.t) {
    const q = w.queue.shift();
    w.el = q.l;
    w.er = q.r;
  }
  const k = 1 - Math.exp(-dt / DRIVE.lag);
  w.vl += (w.el * DRIVE.topSpeed - w.vl) * k;
  w.vr += (w.er * DRIVE.topSpeed - w.vr) * k;
  const v = (w.vl + w.vr) / 2;
  const om = (w.vr - w.vl) / DRIVE.trackCm;
  w.h += om * dt;
  w.x += v * Math.cos(w.h) * dt;
  w.y -= v * Math.sin(w.h) * dt;
  w.dist += Math.abs(v) * dt;
  // Lost: both sensors well away from the tape for a while, or off the board.
  const p = sensorPoints(w);
  const far = Math.min(distToTrack(p.left.x, p.left.y), distToTrack(p.right.x, p.right.y));
  w.whiteTime = far > LS.tapeCm / 2 + 2 ? w.whiteTime + dt : 0;
  if (w.whiteTime > 0.6 || w.x < -15 || w.y < -15 || w.x > TRACK_SIZE.w + 15 || w.y > TRACK_SIZE.h + 15) w.lost = true;
  return w;
}
