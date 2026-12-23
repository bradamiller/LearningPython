/**
 * The robot model behind the driving animations in Lessons 1-5 and 1-6 (DriveSims.js).
 * Plain JavaScript with no React, so it can be tested on its own. cm, seconds
 * and radians; heading 0 = right on screen, positive = counterclockwise.
 *
 * Adapted from the XRP Nano course's driveCore.js, with the XRP's wheel
 * spacing. Top speed and motor lag come from lineFollowCore.js and are
 * estimates.
 */
import {DRIVE, arcade, clamp} from './lineFollowCore';

export {DRIVE, arcade, clamp};

export const newDrive = (x = 0, y = 0, h = 0) => ({x, y, h, vl: 0, vr: 0, t: 0});

// Move for dt seconds with these wheel efforts (-1 to 1).
export function drive(w, dt, left, right) {
  w.vl += ((DRIVE.topSpeed * left - w.vl) * dt) / DRIVE.lag;
  w.vr += ((DRIVE.topSpeed * right - w.vr) * dt) / DRIVE.lag;
  const v = (w.vl + w.vr) / 2;
  const om = (w.vr - w.vl) / DRIVE.trackCm;
  const mid = w.h + (om * dt) / 2;
  w.x += v * Math.cos(mid) * dt;
  w.y -= v * Math.sin(mid) * dt;
  w.h += om * dt;
  w.t += dt;
}

// The move that a pair of wheel efforts makes.
export function moveName(left, right) {
  const e = 0.005;
  const l = Math.abs(left) < e ? 0 : left;
  const r = Math.abs(right) < e ? 0 : right;
  if (!l && !r) return 'stopped';
  if (Math.abs(l - r) < e) return l > 0 ? 'forward' : 'backward';
  if (Math.abs(l + r) < e) return r > 0 ? 'spin-left' : 'spin-right';
  if (!l || !r) return 'pivot';
  if (l > 0 && r > 0) return r > l ? 'curve-left' : 'curve-right';
  if (l < 0 && r < 0) return 'curve-back';
  return r > l ? 'turn-left' : 'turn-right';
}

export const MOVES = {
  stopped: 'Stopped',
  forward: 'Straight forward',
  backward: 'Straight backward',
  'spin-left': 'Spinning in place, to the left',
  'spin-right': 'Spinning in place, to the right',
  pivot: 'Swinging around the stopped wheel',
  'curve-left': 'Curving left',
  'curve-right': 'Curving right',
  'curve-back': 'Curving backward',
  'turn-left': 'Turning left very tightly',
  'turn-right': 'Turning right very tightly',
};

// How far across the circle is (cm), measured from the middle of the robot.
// 0 = spinning in place, Infinity = straight. Arcade's Straight and Turn only
// matter as a ratio: across = wheel spacing * Straight / Turn.
export function circleAcross(left, right) {
  if (Math.abs(right - left) < 0.005) return Infinity;
  return Math.abs((DRIVE.trackCm * (left + right)) / (right - left));
}

// The three circles to match (cm across). Each can be made with the sliders'
// steps of 0.1: Straight is 2, 3 and 5 times Turn. A try within 10% counts.
export const CIRCLES = [
  {name: 'Small', across: 31},
  {name: 'Medium', across: 46.5},
  {name: 'Large', across: 77.5},
];
export const circleMatch = (across) => CIRCLES.findIndex((c) => Math.abs(across - c.across) <= 0.1 * c.across);
