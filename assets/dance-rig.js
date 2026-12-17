/* dance-rig.js - jointed dancer, shared figure for the dance courses.
 * Poses come from assets/dance-poses.js (materials/build_rig.py). Same maths as materials/rig.py:
 * hands and ankles are targets, elbows and knees are solved, limb lengths never change.
 * DanceRig.svg(pose) returns SVG markup for a 120 x 160 box. DanceRig.mix(a, b, t) blends two poses. */
(function (root) {
  "use strict";
  var D = root.DANCE_POSES || (typeof require === "function" ? (require("./dance-poses.js"), globalThis.DANCE_POSES) : null), B = D.bones;
  function ik(a, t, l1, l2, s) {
    var dx = t[0] - a[0], dy = t[1] - a[1], d = Math.sqrt(dx * dx + dy * dy) || .001, r = Math.min(d, l1 + l2 - .01);
    var ux = dx / d, uy = dy / d, m = (l1 * l1 - l2 * l2 + r * r) / (2 * r), h = Math.sqrt(Math.max(0, l1 * l1 - m * m));
    return [[a[0] + m * ux - s * h * uy, a[1] + m * uy + s * h * ux], [a[0] + r * ux, a[1] + r * uy]];
  }
  function mix(a, b, t) {
    function m(x, y) { return Array.isArray(x) ? x.map(function (v, i) { return m(v, y[i]); }) : x + (y - x) * t; }
    var o = {};
    ["hip", "hands", "feet", "lean", "head"].forEach(function (k) { o[k] = m(a[k], b[k]); });
    ["k", "e", "shoe", "side"].forEach(function (k) { o[k] = t < .5 ? a[k] : b[k]; });
    return o;
  }
  function svg(p) {
    if (typeof p === "string") p = D.poses[p];
    var r = p.lean * Math.PI / 180, sx = Math.sin(r), sy = -Math.cos(r), sw = p.side ? 3 : B.shoulder, hw = p.side ? 2 : B.hip;
    var sc = [p.hip[0] + sx * B.torso, p.hip[1] + sy * B.torso];
    var sh = [-1, 1].map(function (k) { return [sc[0] + k * sw * Math.cos(r), sc[1] + k * sw * Math.sin(r)]; });
    var hp = [[p.hip[0] - hw, p.hip[1]], [p.hip[0] + hw, p.hip[1]]];
    var arms = [0, 1].map(function (i) { return [sh[i]].concat(ik(sh[i], p.hands[i], B.upper, B.fore, p.e[i])); });
    var legs = [0, 1].map(function (i) { return [hp[i]].concat(ik(hp[i], p.feet[i], B.thigh, B.shin, p.k[i])); });
    function f(q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }
    function limb(a, w, c) { var d = "M" + f(a[0]) + " L" + f(a[1]) + " L" + f(a[2]); return '<path class="dr-o" d="' + d + '" stroke-width="' + (w + 3.4) + '"/><path class="' + c + '" d="' + d + '" stroke-width="' + w + '"/>'; }
    function shoe(i) { var a = legs[i][2], q = p.shoe[i]; return '<path class="dr-shoe" d="M' + (a[0] - 4 * q).toFixed(1) + " " + (a[1] - 3).toFixed(1) + " h" + 8 * q + " q" + 5 * q + " 1 " + 6 * q + " 7 h" + -14 * q + ' z"/>'; }
    function hand(i) { return '<circle class="dr-skin" cx="' + arms[i][2][0].toFixed(1) + '" cy="' + arms[i][2][1].toFixed(1) + '" r="4"/>'; }
    var w = p.side ? 13 : 8, t = "M" + f(sh[0]) + " L" + f(sh[1]) + " L" + f(hp[1]) + " L" + f(hp[0]) + " Z";
    var hx = sc[0] + sx * B.head + p.head[0], hy = sc[1] + sy * B.head + p.head[1], R = B.headR;
    var o = p.side ? limb(arms[0], 7, "dr-top") + hand(0) : "";
    o += limb(legs[0], 9, "dr-leg") + shoe(0) + limb(legs[1], 9, "dr-leg") + shoe(1);
    o += '<path class="dr-o" d="' + t + '" stroke-width="' + (w + 3.4) + '"/><path class="dr-top dr-fill" d="' + t + '" stroke-width="' + w + '"/>';
    o += '<circle class="dr-skin" cx="' + hx.toFixed(1) + '" cy="' + hy.toFixed(1) + '" r="' + R + '"/>';
    o += '<path class="dr-cap" d="M' + (hx - R).toFixed(1) + " " + (hy - 2).toFixed(1) + " A" + R + " " + R + " 0 0 1 " + (hx + R).toFixed(1) + " " + (hy - 2).toFixed(1) + (p.side ? " h7" : "") + ' Z"/>';
    (p.side ? [1] : [0, 1]).forEach(function (i) { o += limb(arms[i], 7, "dr-top") + hand(i); });
    return o;
  }
  root.DanceRig = { svg: svg, mix: mix, poses: D.poses };
  if (typeof module !== "undefined") module.exports = root.DanceRig;
})(typeof window !== "undefined" ? window : globalThis);
