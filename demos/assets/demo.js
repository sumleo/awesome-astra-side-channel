// Shared helpers for the demo scenes.
//
// Each scene draws itself as a pure function of time: one GSAP tween
// runs a clock from 0 to the scene's length and calls the scene's
// draw(t) on every frame. Seeking to any time gives the same picture.
(function () {
  // The language is the project's one variable ("lang": en or zh), set
  // from the Variables panel or with render --variables '{"lang":"zh"}'.
  // Read when the first scene sets up, once the runtime has the values.
  var zh = null;
  function isZh() {
    if (zh === null) {
      var vars = {};
      try { vars = window.__hyperframes.getVariables() || {}; } catch (e) {}
      zh = /^zh/i.test(vars.lang || "");
      if (zh) document.documentElement.lang = "zh-Hans";
    }
    return zh;
  }

  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  // Progress of t through [a, b], clamped to 0..1.
  function seg(t, a, b) { return clamp((t - a) / (b - a)); }
  function lerp(a, b, k) { return a + (b - a) * k; }
  var ease = {
    out: function (k) { return 1 - Math.pow(1 - k, 3); },
    inOut: function (k) { return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; },
    back: function (k) { var c = 1.70158; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); },
  };
  // A small seeded generator, so "random" motion is the same every render.
  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var x = Math.imul(a ^ (a >>> 15), 1 | a);
      x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
      return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
    };
  }

  var ICONS = {
    ok: '<svg viewBox="0 0 16 16"><path d="M3 8.6l3.1 3.1L13 4.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    data: '<svg viewBox="0 0 16 16"><path d="M3.5 13V8.5M8 13V3M12.5 13V6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
    clip: '<svg viewBox="0 0 16 16"><path d="M5 3.2v9.6a.6.6 0 0 0 .9.5l7.7-4.8a.6.6 0 0 0 0-1L5.9 2.7a.6.6 0 0 0-.9.5z" fill="currentColor"/></svg>',
    warn: '<svg viewBox="0 0 16 16"><path d="M8 2.2l6.3 11.1H1.7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 6.6v3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="8" cy="11.5" r="1" fill="currentColor"/></svg>',
    miss: '<svg viewBox="0 0 16 16"><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
  };

  // Put the page language into a scene: Chinese copy lives next to the
  // English in data-zh, and [data-icon] placeholders get their SVG.
  function setup(id) {
    var el = document.getElementById(id);
    if (!el) return null;
    el.querySelectorAll("[data-icon]").forEach(function (node) {
      node.insertAdjacentHTML("afterbegin", ICONS[node.getAttribute("data-icon")] || "");
    });
    if (isZh()) {
      el.querySelectorAll("[data-zh]").forEach(function (node) {
        var icon = node.querySelector(":scope > svg");
        node.textContent = node.getAttribute("data-zh");
        if (icon) node.insertBefore(icon, node.firstChild);
      });
    }
    return el;
  }

  // Fade-and-rise for the answer bubble, stamp for the verdict.
  function rise(el, k) {
    var e = ease.back(k);
    el.style.opacity = clamp(k * 3);
    el.style.transform = "translateY(" + ((1 - e) * 22).toFixed(2) + "px) scale(" + (0.94 + 0.06 * e).toFixed(4) + ")";
  }
  function stamp(el, k) {
    var e = ease.out(k);
    el.style.opacity = clamp(k * 4);
    el.style.transform = "scale(" + (1.28 - 0.28 * e).toFixed(4) + ") rotate(" + ((1 - e) * -4).toFixed(2) + "deg)";
  }

  // Run draw(t) from one paused timeline and register it for the renderer.
  function play(id, seconds, draw) {
    var clock = { t: 0 };
    var tl = gsap.timeline({ paused: true });
    tl.to(clock, { t: seconds, duration: seconds, ease: "none", onUpdate: function () { draw(clock.t); } }, 0);
    draw(0);
    window.__timelines[id] = tl;
    return tl;
  }

  window.DEMO = { isZh: isZh, clamp: clamp, seg: seg, lerp: lerp, ease: ease, rng: rng, setup: setup, rise: rise, stamp: stamp, play: play };
})();
