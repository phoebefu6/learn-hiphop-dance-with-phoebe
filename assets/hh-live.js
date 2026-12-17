/* hh-live.js - the Groove Lab for learn-hiphop-dance-with-phoebe (session 5)
 *
 * WHAT IS REAL: street dancers and non-dancers bent their knees to a metronome that sped up. Both could stay
 * "down on the beat". "Up on the beat" broke at high tempo and turned into down, on average near 2.8 beats a
 * second (168 bpm) for dancers and 2.1 (126 bpm) for non-dancers (Miura, Kudo and Nakazawa 2013; averages as
 * restated by Miura and colleagues 2016).
 * WHAT IS A MODEL: one dancer is a single number, phase: 0 = lowest on the beat, half a turn = highest on the
 * beat. It follows the Haken-Kelso-Bunz coordination equation with its critical tempo set to those averages.
 * The speed of the drift and the size of the wobble are constructed, so beat counts are illustrative.
 *
 * Each beat:  phase += -( sin(phase) + 2 r sin(2 phase) ) * 3 / 50, fifty times, with r = limit / (4 x tempo)
 *             then a small fixed wobble. A bounce is UP when phase is more than a quarter turn from 0.
 */
(function (root) {
  "use strict";
  var C = { beats: 32, sub: 50, rate: 3, limit: { new: 126, practised: 168 }, wobble: [.06, -.05, .07, -.03, .05, -.06, .04, -.04], ramp: { from: 80, to: 200, step: 20, hold: 8 } };
  var RUNGS = [
    { id: "r1", name: "1 Down, 90", bpm: 90, dir: "down", level: "new", note: "Sink on every beat at 90 beats a minute. This is where most people's knees go without being asked." },
    { id: "r2", name: "2 Up, 90", bpm: 90, dir: "up", level: "new", note: "Same tempo, but now you are tallest on the beat. New dancers can hold it here." },
    { id: "r3", name: "3 Up, 140", bpm: 140, dir: "up", level: "new", note: "Faster. A new dancer sets out going up and the body slides back to down." },
    { id: "r4", name: "4 Up, 140, practised", bpm: 140, dir: "up", level: "practised", note: "Same tempo, years of practice. The up bounce holds." },
    { id: "r5", name: "5 Up, 180, practised", bpm: 180, dir: "up", level: "practised", note: "Faster still. Now the practised dancer slides to down as well." }
  ];
  function wrap(a) { while (a > Math.PI) a -= 2 * Math.PI; while (a <= -Math.PI) a += 2 * Math.PI; return a; }
  function isUp(ph) { return Math.abs(wrap(ph)) > Math.PI / 2; }
  function next(ph, bpm, level, i) {
    var r = C.limit[level] / (4 * bpm);
    for (var k = 0; k < C.sub; k++) ph += -(Math.sin(ph) + 2 * r * Math.sin(2 * ph)) * C.rate / C.sub;
    return ph + C.wobble[i % C.wobble.length];
  }
  function start(dir) { return dir === "up" ? Math.PI - .1 : .1; }
  function run(o) {
    var ph = start(o.dir), phases = [], up = [];
    for (var i = 0; i < C.beats; i++) { phases.push(ph); up.push(isUp(ph)); ph = next(ph, o.bpm, o.level, i); }
    var want = o.dir === "up", held = up.filter(function (u) { return u === want; }).length;
    var flip = up.findIndex(function (u) { return u !== want; });
    return { phases: phases, up: up, held: held, flip: flip < 0 ? null : flip + 1, ms: Math.round(60000 / o.bpm), stable: o.dir === "down" || o.bpm < C.limit[o.level] };
  }
  /* The DJ speeds up, then slows down again. Where does the up bounce break, and does it come back? */
  function ramp(level) {
    var R = C.ramp, up = [], b, ph = start("up"), i = 0, out = [], broke = null, back = null;
    for (b = R.from; b <= R.to; b += R.step) up.push(b);
    up.concat(up.slice(0, -1).reverse()).forEach(function (bpm, n) {
      for (var k = 0; k < R.hold; k++) ph = next(ph, bpm, level, i++);
      var u = isUp(ph); out.push([bpm, u]);
      if (!u && broke === null) broke = bpm;
      if (u && broke !== null && back === null) back = bpm;
    });
    return { steps: out, broke: broke, back: back };
  }
  var HH = { C: C, rungs: RUNGS, run: run, ramp: ramp };
  root.HH = HH;
  if (typeof module !== "undefined") module.exports = HH;

  /* ---------- widget ---------- */
  if (typeof document === "undefined") return;
  var Rig = root.DanceRig;
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }

  function mount(host) {
    var st = { rung: 0, bpm: 90, dir: "down", level: "new", swing: 0, sound: true }, timer = null, raf = 0, ctx = null, t0 = 0, res;
    host.innerHTML = "";
    var bar = el("div", "hh-bar"); host.appendChild(bar);
    RUNGS.forEach(function (r, i) { var b = el("button", "hh-rung", r.name); b.type = "button"; b.addEventListener("click", function () { HH.setRung(i); }); bar.appendChild(b); });
    var note = el("p", "hh-note"); host.appendChild(note);
    var split = el("div", "hh-split"), stage = el("div", "hh-stage"), side = el("div", "hh-side");
    split.appendChild(stage); split.appendChild(side); host.appendChild(split);
    stage.innerHTML = '<svg viewBox="0 0 180 176" role="img" aria-label="A dancer bouncing to the beat"><line class="hh-line" x1="14" x2="166" y1="0" y2="0"/><text class="hh-cap" x="166" y="0" text-anchor="end">highest</text><line class="hh-line" x1="14" x2="166" y1="0" y2="0"/><text class="hh-cap" x="166" y="0" text-anchor="end">lowest</text><path class="hh-floor" d="M14 163 H166"/><g class="hh-man" transform="translate(16 10)"></g></svg>';
    var man = stage.querySelector(".hh-man"), lines = stage.querySelectorAll(".hh-line"), caps = stage.querySelectorAll(".hh-cap");
    [17.5, 36].forEach(function (y, i) { lines[i].setAttribute("y1", y); lines[i].setAttribute("y2", y); caps[i].setAttribute("y", y - 3); });
    var count = el("div", "hh-count"); stage.appendChild(count);
    for (var c = 1; c <= 8; c++) count.appendChild(el("span", null, c));
    var play = el("button", "hh-play", "▶ Play"); play.type = "button"; stage.appendChild(play);

    function field(label, node) { var w = el("div", "hh-field"); w.appendChild(el("span", "hh-lab", label)); w.appendChild(node); side.appendChild(w); }
    var tempo = el("input"); tempo.type = "range"; tempo.min = 60; tempo.max = 200; tempo.step = 5; tempo.setAttribute("aria-label", "Tempo in beats per minute");
    var tv = el("b", "hh-tv"), tw = el("div", "hh-tempo"); tw.appendChild(tempo); tw.appendChild(tv); field("Tempo", tw);
    tempo.addEventListener("input", function () { st.bpm = +tempo.value; own(); });
    function choice(key, opts) {
      var g = el("div", "hh-choice"); g.setAttribute("role", "group");
      opts.forEach(function (o) { var b = el("button", null, o[1]); b.type = "button"; b.dataset.v = o[0]; b.addEventListener("click", function () { st[key] = o[0]; if (key === "swing" || key === "sound") draw(); else own(); }); g.appendChild(b); });
      g.dataset.key = key; return g;
    }
    field("On the beat you are", choice("dir", [["down", "Down"], ["up", "Up"]]));
    field("Dancer", choice("level", [["new", "New"], ["practised", "Practised"]]));
    field("Hi-hats", choice("swing", [[0, "Straight"], [1, "Swung"]]));
    field("Sound", choice("sound", [[true, "On"], [false, "Off"]]));
    var strip = el("div", "hh-strip"); host.appendChild(strip);
    var read = el("div", "hh-read"); host.appendChild(read);
    var say = el("p", "hh-say"); say.setAttribute("aria-live", "polite"); host.appendChild(say);
    var rb = el("button", "hh-ramp", "The DJ speeds up, then slows down"); rb.type = "button"; host.appendChild(rb);
    var rout = el("div", "hh-rout"); host.appendChild(rout);
    rb.addEventListener("click", function () { showRamp(); });
    host.appendChild(el("p", "hh-rail", "The two tempo limits are averages from a study of street dancers and non-dancers. The dancer, the drift and the beat counts are a constructed model. Beats are generated in your browser; no recording is used."));

    function own() { st.rung = -1; draw(); }
    function pose(phase) { var low = (1 + Math.cos(phase)) / 2; man.innerHTML = Rig.svg(Rig.mix(Rig.poses.tall, Rig.poses.down, low)); }
    function draw() {
      res = run(st);
      Array.prototype.forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i === st.rung); });
      note.textContent = st.rung >= 0 ? RUNGS[st.rung].note : "Your own setting.";
      tempo.value = st.bpm; tv.textContent = st.bpm + " bpm";
      side.querySelectorAll(".hh-choice").forEach(function (g) { Array.prototype.forEach.call(g.children, function (b) { var on = b.dataset.v === String(st[g.dataset.key]); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }); });
      strip.innerHTML = "";
      res.up.forEach(function (u, i) { var d = el("span", "hh-b " + (u ? "up" : "down") + (u !== (st.dir === "up") ? " off" : "")); d.title = "Beat " + (i + 1) + ": " + (u ? "up" : "down"); strip.appendChild(d); });
      read.innerHTML = "";
      [["Bounces as planned", res.held + " of 32"], ["First slip", res.flip ? "beat " + res.flip : "none"], ["Time between beats", res.ms + " ms"], ["Up bounce breaks near", C.limit[st.level] + " bpm"]].forEach(function (x) {
        var k = el("div", "hh-stat"); k.appendChild(el("span", "hh-v", x[1])); k.appendChild(el("span", "hh-k", x[0])); read.appendChild(k);
      });
      say.textContent = res.flip ? "The plan was up. From beat " + res.flip + " the body is landing down on the beat instead." :
        st.dir === "down" ? "Down holds. In the study the slide only went one way, from up to down." : "Up holds: this tempo is under the limit for this dancer.";
      if (timer) restart(); else pose(start(st.dir));
    }
    function showRamp() {
      var r = ramp(st.level); rout.innerHTML = "";
      var row = el("div", "hh-steps");
      r.steps.forEach(function (s) { var d = el("span", "hh-step " + (s[1] ? "up" : "down")); d.appendChild(el("b", null, s[0])); d.appendChild(el("i", null, s[1] ? "up" : "down")); row.appendChild(d); });
      rout.appendChild(row);
      rout.appendChild(el("p", "hh-say", "The up bounce breaks at " + r.broke + " bpm. On the way back down " + (r.back ? "it returns at " + r.back + " bpm." : "it never returns by itself, even at " + C.ramp.from + ": this dancer has to choose up again.")));
    }
    /* motion runs on the system clock, so the dancer moves even if audio is slow to start or blocked */
    function now() { return performance.now() / 1000; }
    function hit(kind, t) {
      if (!ctx || ctx.state !== "running" || !st.sound) return;
      t = ctx.currentTime + Math.max(0, t - now());
      var g = ctx.createGain(); g.connect(ctx.destination);
      if (kind === "kick") { var o = ctx.createOscillator(); o.frequency.setValueAtTime(120, t); o.frequency.exponentialRampToValueAtTime(45, t + .12); g.gain.setValueAtTime(.7, t); g.gain.exponentialRampToValueAtTime(.001, t + .22); o.connect(g); o.start(t); o.stop(t + .24); return; }
      var len = kind === "snare" ? .16 : .04, buf = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * len), ctx.sampleRate), d = buf.getChannelData(0);
      for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      var s = ctx.createBufferSource(), f = ctx.createBiquadFilter(); s.buffer = buf; f.type = "highpass"; f.frequency.value = kind === "snare" ? 1200 : 7000;
      g.gain.setValueAtTime(kind === "snare" ? .35 : .1, t); g.gain.exponentialRampToValueAtTime(.001, t + len); s.connect(f); f.connect(g); s.start(t);
    }
    function stop() { clearInterval(timer); timer = null; cancelAnimationFrame(raf); play.textContent = "▶ Play"; Array.prototype.forEach.call(count.children, function (x) { x.classList.remove("on"); }); Array.prototype.forEach.call(strip.children, function (x) { x.classList.remove("now"); }); pose(start(st.dir)); }
    function go() {
      if (!ctx && (root.AudioContext || root.webkitAudioContext)) { try { ctx = new (root.AudioContext || root.webkitAudioContext)(); } catch (e) { ctx = null; } }
      if (ctx && ctx.state === "suspended") ctx.resume();
      var spb = 60 / st.bpm, n = 0; t0 = now() + .15; play.textContent = "■ Stop";
      clearInterval(timer); cancelAnimationFrame(raf);
      timer = setInterval(function () {
        while (n < C.beats * 2 && t0 + n / 2 * spb < now() + .2) {
          var b = Math.floor(n / 2), t = t0 + (b + (n % 2 ? (st.swing ? 2 / 3 : .5) : 0)) * spb;
          hit("hat", t); if (n % 2 === 0) hit(b % 2 ? "snare" : "kick", t);
          n++;
        }
      }, 40);
      (function frame() {
        var x = (now() - t0) / spb;
        if (x >= C.beats) { stop(); return; }
        if (x >= 0) {
          var i = Math.floor(x), a = res.phases[i], z = res.phases[Math.min(i + 1, C.beats - 1)];
          pose(2 * Math.PI * (x - i) + a + (z - a) * (x - i));
          Array.prototype.forEach.call(count.children, function (e, k) { e.classList.toggle("on", k === i % 8); });
          Array.prototype.forEach.call(strip.children, function (e, k) { e.classList.toggle("now", k === i); });
        }
        raf = requestAnimationFrame(frame);
      })();
    }
    function restart() { go(); }
    play.addEventListener("click", function () { if (timer) stop(); else go(); });
    HH.setRung = function (i) { var r = RUNGS[i]; st.rung = i; st.bpm = r.bpm; st.dir = r.dir; st.level = r.level; rout.innerHTML = ""; draw(); };
    draw();
  }
  function boot() { var h = document.getElementById("hh-bench"); if (h) mount(h); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : globalThis);
